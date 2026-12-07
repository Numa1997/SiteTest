# Fig. 13 (Phyein Usul): the parting-time fractal, the deep computation, on Kaggle's two T4 GPUs.
# Built on tools/fig13/kaggle_fractal_time.py (left untouched): the same pendulum, kick, twin and RK4 step, numba-CUDA, float64.
#
# The pendulum: two equal uniform rods (m = 1 kg, l = 1 m), g = 9.8 m/s^2, absolute angles from the downward vertical.
# A kick (p1, p2) is given while it hangs still: start (theta1, theta2, p1, p2) = (0, 0, p1, p2). The twin: the same kick, theta1 + 1e-4.
# The gap d = sqrt(dtheta1^2 + dtheta2^2 + dp1^2 + dp2^2), not capped. For every kick this run stores
#   tsteps[c]: the first step at which d reached threshold c (-1 = not within the watch); t* = tsteps * h;
#   gapmax[j]: the largest d seen up to checkpoint j of the watch (or up to the step where the kick stopped, if earlier).
# What is new against kaggle_fractal_time.py, and why:
#   1. A kick stops once it has passed the last threshold, and finished kicks are taken off the GPU (compaction), so the GPU only
#      works on kicks that have not parted yet. Before, a kick was only skipped when all 32 kicks of its warp were finished.
#   2. Tiles are at most half a job, so both GPUs always work (before, a 1920 x 1080 window was one tile on one GPU).
#   3. The watch is a parameter of each job. 3 December 2026: a line of 3,072 kicks through a "never" stripe of A1's zoom 4 all
#      parted between 22 s and 84 s; the 31.94 s watch had cut the scale (notes/fig13/fractal-time/deep/state.md, finding 1).
#   4. step_mult: a job may use a multiple of the map's step h = 0.05/120 s. On that line, 2h changed t* by more than 0.01 s for
#      0.07 % of the kicks (4h: 0.62 %). Pictures may use 2h; measurements use h. Every output file names its step.
import os, sys, json, time, math, threading, zlib, base64
from datetime import datetime, timezone, timedelta
import numpy as np

# ------------------------------------------------------------------ parameters (all here, all tunable)
SMOKE = os.environ.get('FIG13_SMOKE') == '1'          # tiny sizes, for a test without a GPU (NUMBA_ENABLE_CUDASIM=1)
OUT = os.environ.get('FIG13_OUT', '/kaggle/working')
PHYS = dict(m=1.0, l=1.0, g=9.8,
            h=0.05 / 120,                    # the map's RK4 step, s
            twin_dtheta1=1e-4)               # the twin's offset in theta1, rad
VERSION = 'v3'                                # which job list below this notebook version runs (the launcher sets this line)
RUN = dict(commit=os.environ.get('FIG13_COMMIT', 'see notes/fig13/fractal-time/deep/state.md'),
           budget_s=3.5 * 3600,              # no job starts if half its worst case would pass this
           chunk_steps=2000,                 # steps per kernel call
           tile=1 << 21,                     # most kicks per tile (and never more than half a job)
           compact_below=0.8,                # take finished kicks off the GPU when fewer than this share is still running
           check_px=(32, 32), check_half=(35.5555555556, 20.0),      # GPU against processor: 1,024 kicks over the whole map
           check_thresholds=[0.01, 0.1, 1.0], check_watch_units=100.0, check_checkpoints=[10, 30],
           e0_min_identical=0.99)            # stop the run if fewer E0 kicks than this agree with the stored CPU run
# Jobs, done in the order given. kind 'window': a grid of px[0] x px[1] kicks, centre and width in kg m^2/s (height = width * px[1] / px[0]).
# kind 'nest': windows of the given widths, the first at 'centre', each next one centred on the most mixed block of the one before
# (mixed_centre below). PIC: what every picture job shares.
PIC = dict(px=[3840, 2160], watch_units=300.0, step_mult=2, thresholds=[0.01, 0.1], checkpoints=[10, 30, 100, 300])
VERSIONS = {
    's1': dict(note='s1: the leaf, the sheet theta1 = 0 at the energy of border window 2, 3840 x 2160, watched to 1000 units', jobs=[
        dict(kind='check'),
        dict(kind='sheet', exp='L1', name='sheet_E91_4k', E=91.06026670154392, branch=-1.0, px=[3840, 2160], watch_units=1000.0, step_mult=2,
             thresholds=[0.01, 0.1], checkpoints=[300])]),
    'v3': dict(note='v3: checks, E0, and A1 zoom 4 again at 3840 x 2160 with a watch of 300 units', jobs=[
        dict(kind='check'), dict(kind='e0'),
        dict(kind='window', exp='E5', name='zoom4long', centre=[5.404650052, 2.027496781], width=1 / 64, **PIC)]),
    'v4': dict(note='v4: the eye at 3840 x 2160 with a watch of 300 units', jobs=[
        dict(kind='check'),
        dict(kind='window', exp='E5', name='eye4k', centre=[0.0, 0.0], width=28.8, **PIC)]),
    'v5': dict(note='v5: three nested windows on the border of the eye, from the most mixed block of the v4 eye at 300 units (10.28625, 7.48875)', jobs=[
        dict(kind='check'),
        dict(kind='nest', exp='E5', name='border', centre=[10.28625, 7.48875], widths=[1.0, 1 / 8, 1 / 64], **PIC)]),
    't2': dict(note='t2: border windows 3 and 2, every second kick of each direction that had not parted at 300 units, watched to 3000 units', jobs=[
        dict(kind='check'),
        dict(kind='mask', mask='b3', exp='E1', name='border3_tail3000', centre=[9.98546875, 7.6834765625], width=1 / 64, px=[3840, 2160],
             watch_units=3000.0, step_mult=2, thresholds=[0.01, 0.1], checkpoints=[300, 1000]),
        dict(kind='mask', mask='b2', exp='E1', name='border2_tail3000', centre=[9.93078125, 7.695520833333333], width=1 / 8, px=[3840, 2160],
             watch_units=3000.0, step_mult=2, thresholds=[0.01, 0.1], checkpoints=[300, 1000])]),
    'r1': dict(note='r1: the energy stack of kicks (the Christmas trees): whole energy rings 0 to 200 J every 0.1 J, then 200.5 to 600 J every 0.5 J, x 2048 spin/fold angles, 300 units, then the tail (not parted at 300 units, a parted start within 8 grid points) to 3000 units', jobs=[
        dict(kind='check'),
        dict(kind='rings', exp='R1', name='rings200', E0=0.0, dE=0.1, nE=2001, nphi=2048, watch_units=300.0, tail_units=3000.0, tail_R=8,
             step_mult=2, thresholds=[0.01, 0.1], checkpoints=[10, 30, 100, 300], tail_checkpoints=[1000]),
        dict(kind='rings', exp='R1', name='rings600', E0=200.5, dE=0.5, nE=800, nphi=2048, watch_units=300.0, tail_units=3000.0, tail_R=8,
             step_mult=2, thresholds=[0.01, 0.1], checkpoints=[10, 30, 100, 300], tail_checkpoints=[1000])]),
    'z1': dict(note='z1: zoom 1 into the energy stack, the fingers left of the 60 degree trunk: E 85 ... 135 J (1200 rows of 1/24 J, cell centres) x phi 38 ... 58 deg (1920 columns), 300 units, then the tail (a parted start within 8 grid points) to 3000 units; three times finer on each axis than the CPU zoom 1', jobs=[
        dict(kind='check'),
        dict(kind='rings', exp='Z1', name='zoom1', E0=85.0 + 50.0 / 2400, dE=50.0 / 1200, nE=1200, nphi=1920, phi_deg=[38.0, 58.0], watch_units=300.0,
             tail_units=3000.0, tail_R=8, step_mult=2, thresholds=[0.01, 0.1], checkpoints=[10, 30, 100, 300], tail_checkpoints=[1000])]),
    'z2': dict(note='z2: zoom 2, the most mixed block of zoom 1 (E 101.6667 ... 111.6667 J x phi 41.3333 ... 45.3333 deg) at 8 times the resolution of z1: 1920 rows x 3072 columns, 300 units, then the tail to 3000 units', jobs=[
        dict(kind='check'),
        dict(kind='rings', exp='Z2', name='zoom2', E0=101.6666666667 + 10.0 / 3840, dE=10.0 / 1920, nE=1920, nphi=3072, phi_deg=[41.3333333333, 45.3333333333],
             watch_units=300.0, tail_units=3000.0, tail_R=8, step_mult=2, thresholds=[0.01, 0.1], checkpoints=[10, 30, 100, 300], tail_checkpoints=[1000])]),
    'z3': dict(note='z3: zoom 3, the right edge of the calm island of the tree (the black Christmas tree), E 25 ... 36 J x phi 88.5 ... 97.5 deg, 1100 rows x 1800 columns; 300 units, then EVERY start not parted followed to 3000 units; the fractal test f(k) is stored in the B json', jobs=[
        dict(kind='check'),
        dict(kind='rings', exp='Z3', name='zoom3', E0=25.0 + 11.0 / 2200, dE=11.0 / 1100, nE=1100, nphi=1800, phi_deg=[88.5, 97.5], watch_units=300.0,
             tail_units=3000.0, tail_R=8, tail_all=True, step_mult=2, thresholds=[0.01, 0.1], checkpoints=[10, 30, 100, 300], tail_checkpoints=[1000])]),
    'z4': dict(note='z4: zoom 4, ten times finer than z3 on both axes, inside the most mixed 110 x 180 block of z3 (z3 rows 715-824, columns 1170-1349): E 32.155 ... 33.254 J every 0.001 J x phi 94.3525 ... 95.252 deg every 0.0005 deg (cell centres), 1100 rows x 1800 columns; every 10th row and column falls on a z3 start; 300 units, then EVERY start not parted followed to 3000 units', jobs=[
        dict(kind='check'),
        dict(kind='rings', exp='Z4', name='zoom4', E0=32.155, dE=0.001, nE=1100, nphi=1800, phi_deg=[94.35225, 95.25225], watch_units=300.0,
             tail_units=3000.0, tail_R=8, tail_all=True, step_mult=2, thresholds=[0.01, 0.1], checkpoints=[10, 30, 100, 300], tail_checkpoints=[1000])]),
    'w1': dict(note='w1: the right edge of the 60 degree trunk of the energy stack (asked by the mother session): E 100 ... 150 J (540 rows) x phi 64.5 ... 67.5 deg (960 columns), cell centres; 300 units, then EVERY start not parted followed to 3000 units; f(k) stored in the B json', jobs=[
        dict(kind='check'),
        dict(kind='rings', exp='W1', name='trunkedge', E0=100.0 + 50.0 / 1080, dE=50.0 / 540, nE=540, nphi=960, phi_deg=[64.5, 67.5], watch_units=300.0,
             tail_units=3000.0, tail_R=8, tail_all=True, step_mult=2, thresholds=[0.01, 0.1], checkpoints=[10, 30, 100, 300], tail_checkpoints=[1000])]),
    # f*: the full tails (7 December 2026, Numa: "redo all computations on Kaggle"). Runs t1 and r1 followed to 3000 units only the starts
    # within 8 grid points of a parted start; every other start not parted at 300 units was never watched past 300 units but was shown black.
    # These jobs follow exactly those starts (the mask, built by tools/fig13/kaggle_tails_launch.py from the stored arrays) from the start
    # again to 3000 units, with the same physics, step and thresholds as t1 and r1. Run card: notes/fig13/collection/films/runcard-full-tails.md.
    'f-eye1': dict(note='f-eye1: the eye, first half (by flat index) of the starts not parted at 300 units that t1 did not follow, to 3000 units', jobs=[
        dict(kind='check'),
        dict(kind='mask', exp='F1', name='eye4k_fulltail_a', centre=[0.0, 0.0], width=28.8, px=[3840, 2160], watch_units=3000.0, step_mult=2,
             thresholds=[0.01, 0.1], checkpoints=[300, 1000])]),
    'f-eye2': dict(note='f-eye2: the eye, second half (by flat index) of the starts not parted at 300 units that t1 did not follow, to 3000 units', jobs=[
        dict(kind='check'),
        dict(kind='mask', exp='F1', name='eye4k_fulltail_b', centre=[0.0, 0.0], width=28.8, px=[3840, 2160], watch_units=3000.0, step_mult=2,
             thresholds=[0.01, 0.1], checkpoints=[300, 1000])]),
    'f-r200': dict(note='f-r200: the rings 0-200 J of r1, the starts not parted at 300 units that r1 pass B did not follow, to 3000 units', jobs=[
        dict(kind='check'),
        dict(kind='ringsmask', exp='F2', name='rings200_fulltail', E0=0.0, dE=0.1, nE=2001, nphi=2048, watch_units=3000.0, step_mult=2,
             thresholds=[0.01, 0.1], checkpoints=[300, 1000])]),
    't1': dict(note='t1: the eye, watched to 3000 units, only the kicks of v4 not parted at 300 units with a parted kick within 8 pixels', jobs=[
        dict(kind='check'),
        dict(kind='mask', exp='E1', name='eye4k_tail3000', centre=[0.0, 0.0], width=28.8, px=[3840, 2160], watch_units=3000.0, step_mult=2,
             thresholds=[0.01, 0.1], checkpoints=[300, 1000])]),
}
# The kicks of a 'mask' job: np.packbits of a boolean (H, W) array, zlib + base64; job['mask'] names the entry ('tail' by default).
MASK_B64 = '@@MASK_B64@@'
MASKS = {'tail': MASK_B64, 'b2': '@@MASK_B2@@', 'b3': '@@MASK_B3@@'}
RUN['note'] = VERSIONS[VERSION]['note']; JOBS = VERSIONS[VERSION]['jobs']
if os.environ.get('FIG13_JOBS'): JOBS = json.loads(os.environ['FIG13_JOBS'])
if SMOKE: RUN.update(chunk_steps=40, tile=300, check_half=(3.0, 1.7), check_thresholds=[1.0002e-4, 1.02e-4, 2.6e-4], check_watch_units=0.6, check_checkpoints=[0.11, 0.33])
# E0: 4,096 kicks of the CPU run's eye (R2 data/fig13/fractal-time/2026-12-03/cpu-run-2dec/data/eye_tstar_s.npz, index notes/fig13/fractal-time/cpu-run-2dec/r2-index.json: centre (0, 0), 28.8 x 16.2,
# 480 x 270, threshold 0.1, watch 100 units, step h), flat index (j * 129600) // 4096 for j = 0 ... 4095, and its stored t* as steps
# (int32, -1 = never), zlib + base64. Written by tools/fig13/measure_fractal_deep.py e0pack.
E0_GRID = dict(centre=[0.0, 0.0], width=28.8, px=[480, 270], n=4096)
E0_EXPECTED_B64 = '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'

os.makedirs(OUT, exist_ok=True)
T0 = time.time()
BERLIN = timezone(timedelta(hours=1))                     # CET, valid until 28 March 2027
def now(): return f'{datetime.now(BERLIN):%Y-%m-%d %H:%M:%S}'
_loglock = threading.Lock()
def log(msg):
    line = f'[{now()} Berlin | {time.time() - T0:8.1f} s] {msg}'
    with _loglock:
        print(line, flush=True)
        with open(os.path.join(OUT, 'progress.log'), 'a') as f: f.write(line + '\n')

import numba
from numba import cuda, njit, prange
if not cuda.is_available(): raise SystemExit('No GPU visible: stopping (this run is meant for a GPU).')
NGPU = len(cuda.gpus) if not SMOKE else 1
for i in range(NGPU):
    try: nm = cuda.gpus[i].name; nm = nm.decode() if isinstance(nm, bytes) else str(nm)
    except Exception as e: nm = 'name not readable (' + type(e).__name__ + ')'
    log(f'GPU {i}: {nm}')
log(f'numba {numba.__version__}, numpy {np.__version__}, python {sys.version.split()[0]}; {RUN["note"]}')

m, l, g = PHYS['m'], PHYS['l'], PHYS['g']
a_ = l / 2; I_ = m * l ** 2 / 12
A = m * a_ ** 2 + I_ + m * l ** 2; B = m * a_ ** 2 + I_; C = m * l * a_       # mass matrix [[A, C cos], [C cos, B]] = 4/3, 1/3, 1/2
U1 = g * (m * a_ + m * l); U2 = g * m * a_                                     # 14.7 and 4.9 N m
H0 = PHYS['h']; UNIT = math.sqrt(l / g); DTH = PHYS['twin_dtheta1']
KMAX = 4                                                                       # most thresholds per job

# ------------------------------------------------------------------ the kernel
@cuda.jit(device=True, inline=True)
def deriv(q1, q2, p1, p2):
    d = q1 - q2; cs = math.cos(d); sn = math.sin(d); det = A * B - C * C * cs * cs
    w1 = (B * p1 - C * cs * p2) / det; w2 = (A * p2 - C * cs * p1) / det; e = C * w1 * w2 * sn
    return w1, w2, -e - U1 * math.sin(q1), e - U2 * math.sin(q2)

@cuda.jit(device=True, inline=True)
def rk4(q1, q2, p1, p2, h):
    a1, a2, a3, a4 = deriv(q1, q2, p1, p2)
    b1, b2, b3, b4 = deriv(q1 + .5 * h * a1, q2 + .5 * h * a2, p1 + .5 * h * a3, p2 + .5 * h * a4)
    c1, c2, c3, c4 = deriv(q1 + .5 * h * b1, q2 + .5 * h * b2, p1 + .5 * h * b3, p2 + .5 * h * b4)
    d1, d2, d3, d4 = deriv(q1 + h * c1, q2 + h * c2, p1 + h * c3, p2 + h * c4)
    return (q1 + h / 6 * (a1 + 2 * b1 + 2 * c1 + d1), q2 + h / 6 * (a2 + 2 * b2 + 2 * c2 + d2),
            p1 + h / 6 * (a3 + 2 * b3 + 2 * c3 + d3), p2 + h / 6 * (a4 + 2 * b4 + 2 * c4 + d4))

@cuda.jit
def advance(Q, TS, GX, thr2, k0, nsteps, h):
    # Q[i]: kicked pendulum and twin (8 numbers). TS[i, c]: step at which the gap first reached threshold c (-1: not yet).
    # GX[i]: largest squared gap so far. thr2: squared thresholds, ascending. A kick stops for good at the last threshold.
    i = cuda.grid(1)
    if i < Q.shape[0]:
        K = thr2.shape[0]
        if TS[i, K - 1] >= 0: return
        th = cuda.local.array(KMAX, numba.float64)
        lev = 0
        for c in range(K):
            th[c] = thr2[c]
            if TS[i, c] >= 0: lev = c + 1
        q1 = Q[i, 0]; q2 = Q[i, 1]; p1 = Q[i, 2]; p2 = Q[i, 3]; r1 = Q[i, 4]; r2 = Q[i, 5]; s1 = Q[i, 6]; s2 = Q[i, 7]
        gx = GX[i]; k = k0
        for _ in range(nsteps):
            q1, q2, p1, p2 = rk4(q1, q2, p1, p2, h); r1, r2, s1, s2 = rk4(r1, r2, s1, s2, h); k += 1
            g2 = (q1 - r1) ** 2 + (q2 - r2) ** 2 + (p1 - s1) ** 2 + (p2 - s2) ** 2
            if g2 > gx: gx = g2
            while lev < K and g2 >= th[lev]:
                TS[i, lev] = k; lev += 1
            if lev == K: break
        Q[i, 0] = q1; Q[i, 1] = q2; Q[i, 2] = p1; Q[i, 3] = p2; Q[i, 4] = r1; Q[i, 5] = r2; Q[i, 6] = s1; Q[i, 7] = s2
        GX[i] = gx

def bounds(nstep, cps):
    """Step counts at which the host looks at the GPU: every chunk, every checkpoint, the end."""
    b = set(range(RUN['chunk_steps'], nstep, RUN['chunk_steps'])) | set(c for c in cps if c <= nstep) | {nstep}
    return sorted(b)

def gpu_run(P1, P2, nstep, h, thr, cps, tag, T2=None):
    """For kicks (P1, P2): TS (n, K) int32 first-passage steps, GM (n, C) float32 largest gap up to each checkpoint step in cps.
    Returns TS, GM, work (pendulum steps really integrated). Tiles are shared between the GPUs; finished kicks leave the GPU."""
    assert 1 <= len(thr) <= KMAX and list(thr) == sorted(thr) and len(set(cps)) == len(cps)
    n = P1.size; K = len(thr); Cn = len(cps); TS = np.full((n, K), -1, np.int32); GM = np.zeros((n, Cn), np.float32)
    tile = max(1, min(RUN['tile'], -(-n // NGPU))); tiles = [(a, min(n, a + tile)) for a in range(0, n, tile)]
    lock = threading.Lock(); done = [0]; work = [0]; err = []; bnd = bounds(nstep, cps); thr2 = np.array(thr, np.float64) ** 2
    def run_tile(a, b, dthr2):
        idx = np.arange(a, b); Q = np.zeros((b - a, 8)); Q[:, 2] = P1[a:b]; Q[:, 3] = P2[a:b]; Q[:, 4] = DTH; Q[:, 6] = P1[a:b]; Q[:, 7] = P2[a:b]
        if T2 is not None: Q[:, 1] = T2[a:b]; Q[:, 5] = T2[a:b]                     # start with the lower rod at theta2 (sheet jobs)
        dQ = cuda.to_device(Q); dT = cuda.to_device(np.full((b - a, K), -1, np.int32)); dG = cuda.to_device(np.zeros(b - a)); k = 0; ci = 0; w = 0
        for nb in bnd:
            advance[(idx.size + 255) // 256, 256](dQ, dT, dG, dthr2, k, nb - k, h); cuda.synchronize(); w += 2 * idx.size * (nb - k); k = nb
            ts = dT.copy_to_host(); act = ts[:, K - 1] < 0; na = int(act.sum()); gx = None
            if ci < Cn and k == cps[ci]:
                gx = dG.copy_to_host(); GM[idx, ci] = np.sqrt(gx); ci += 1
            last = (na == 0) or (k == nstep)
            if last or na < RUN['compact_below'] * idx.size:
                if gx is None: gx = dG.copy_to_host()
                fin = slice(None) if last else ~act
                TS[idx[fin]] = ts[fin]
                if ci < Cn: GM[idx[fin], ci:] = np.sqrt(gx[fin])[:, None]
                if last: break
                keep = np.flatnonzero(act); Qh = dQ.copy_to_host()[keep]
                dQ = cuda.to_device(Qh); dT = cuda.to_device(np.ascontiguousarray(ts[keep])); dG = cuda.to_device(np.ascontiguousarray(gx[keep])); idx = idx[keep]
        return k, w
    def worker(dev):
        try:
            if not SMOKE: cuda.select_device(dev)
            dthr2 = cuda.to_device(thr2)
            while True:
                with lock:
                    if not tiles: break
                    a, b = tiles.pop(0)
                t = time.time(); k, w = run_tile(a, b, dthr2)
                with lock: done[0] += b - a; work[0] += w
                log(f'{tag}: GPU {dev} finished a tile of {b - a} kicks at step {k} of {nstep} in {time.time() - t:.0f} s '
                    f'({w / max(time.time() - t, 1e-9):.3e} pendulum steps a second); {done[0]}/{n} kicks ({100 * done[0] / n:.0f} %)')
        except Exception as e:
            import traceback; err.append(traceback.format_exc())
            with lock: tiles.clear()
    th = [threading.Thread(target=worker, args=(d,)) for d in range(NGPU)]
    for t in th: t.start()
    for t in th: t.join()
    if err: raise RuntimeError(err[0])
    return TS, GM, work[0]

# ------------------------------------------------------------------ the same on the processor, for the check
@njit(inline='always')
def deriv_c(q1, q2, p1, p2):
    d = q1 - q2; cs = np.cos(d); sn = np.sin(d); det = A * B - C * C * cs * cs
    w1 = (B * p1 - C * cs * p2) / det; w2 = (A * p2 - C * cs * p1) / det; e = C * w1 * w2 * sn
    return w1, w2, -e - U1 * np.sin(q1), e - U2 * np.sin(q2)
@njit(inline='always')
def rk4_c(q1, q2, p1, p2, h):
    a1, a2, a3, a4 = deriv_c(q1, q2, p1, p2)
    b1, b2, b3, b4 = deriv_c(q1 + .5 * h * a1, q2 + .5 * h * a2, p1 + .5 * h * a3, p2 + .5 * h * a4)
    c1, c2, c3, c4 = deriv_c(q1 + .5 * h * b1, q2 + .5 * h * b2, p1 + .5 * h * b3, p2 + .5 * h * b4)
    d1, d2, d3, d4 = deriv_c(q1 + h * c1, q2 + h * c2, p1 + h * c3, p2 + h * c4)
    return (q1 + h / 6 * (a1 + 2 * b1 + 2 * c1 + d1), q2 + h / 6 * (a2 + 2 * b2 + 2 * c2 + d2),
            p1 + h / 6 * (a3 + 2 * b3 + 2 * c3 + d3), p2 + h / 6 * (a4 + 2 * b4 + 2 * c4 + d4))
@njit(parallel=True)
def cpu_run(P1, P2, nstep, h, dth, thr2, cps, T2):
    n = P1.size; K = thr2.size; Cn = cps.size; TS = -np.ones((n, K), np.int32); GM = np.zeros((n, Cn), np.float32)
    for i in prange(n):
        q1 = 0.0; q2 = T2[i]; p1 = P1[i]; p2 = P2[i]; r1 = dth; r2 = T2[i]; s1 = P1[i]; s2 = P2[i]; lev = 0; gx = 0.0; ci = 0
        for k in range(1, nstep + 1):
            q1, q2, p1, p2 = rk4_c(q1, q2, p1, p2, h); r1, r2, s1, s2 = rk4_c(r1, r2, s1, s2, h)
            g2 = (q1 - r1) ** 2 + (q2 - r2) ** 2 + (p1 - s1) ** 2 + (p2 - s2) ** 2
            if g2 > gx: gx = g2
            while lev < K and g2 >= thr2[lev]:
                TS[i, lev] = k; lev += 1
            if ci < Cn and k == cps[ci]:
                GM[i, ci] = np.sqrt(gx); ci += 1
            if lev == K: break
        for c in range(ci, Cn): GM[i, c] = np.sqrt(gx)
    return TS, GM

# ------------------------------------------------------------------ grids, plans, saving
def grid(c, width, W, Hh):
    height = width * Hh / W
    p1 = c[0] + ((np.arange(W) + .5) / W - .5) * width; p2 = c[1] + (.5 - (np.arange(Hh) + .5) / Hh) * height
    P1, P2 = np.meshgrid(p1, p2); return P1.ravel(), P2.ravel()
def plan(job):
    """Step, number of steps and checkpoint steps of a job."""
    sm = int(job.get('step_mult', 1)); h = H0 * sm; nstep = int(math.ceil(job['watch_units'] * UNIT / h))
    cu = sorted(set(u for u in job.get('checkpoints', []) if u < job['watch_units'])) + [job['watch_units']]
    cps = [min(nstep, int(math.ceil(u * UNIT / h))) for u in cu]
    return h, nstep, cu, cps
SPEED = [2.6e8 * NGPU]                                                        # pendulum steps a second; measured in the check
TIM = {'devices': NGPU, 'precision': 'float64', 'jobs': {}}
def save_json(name, obj): json.dump(obj, open(os.path.join(OUT, name), 'w'), indent=1)

def job_check(job):
    W, Hh = RUN['check_px']; P1, P2 = grid((0, 0), 2 * RUN['check_half'][0], W, Hh)
    P2 = np.repeat((.5 - (np.arange(Hh) + .5) / Hh) * 2 * RUN['check_half'][1], W)       # the whole map is 16:9, the sample square
    j = dict(watch_units=RUN['check_watch_units'], step_mult=1, checkpoints=RUN['check_checkpoints'])
    h, nstep, cu, cps = plan(j); thr = RUN['check_thresholds']
    gpu_run(P1[:64], P2[:64], 100, h, thr, [100], 'compile')
    t = time.time(); TS, GM, w = gpu_run(P1, P2, nstep, h, thr, cps, 'check'); tg = time.time() - t
    t = time.time(); TC, GC = cpu_run(P1, P2, nstep, h, DTH, np.array(thr) ** 2, np.array(cps, np.int64), np.zeros(P1.size)); tc = time.time() - t
    rel = np.abs(GM - GC) / np.maximum(GC, 1e-30)
    r = dict(kicks=int(P1.size), thresholds=thr, parted_share=[float((TC[:, c] >= 0).mean()) for c in range(3)], identical_share=[float((TS[:, c] == TC[:, c]).mean()) for c in range(3)],
             max_step_diff=[int(np.abs(TS[:, c] - TC[:, c]).max()) for c in range(3)], gapmax_largest_relative_diff=float(rel.max()),
             gpu_s=tg, cpu_s=tc)
    TIM['check'] = r; log(f'check: {json.dumps(r)}')
    if min(r['identical_share']) < 1.0 and not SMOKE: log('check: the GPU and the processor do not agree on every kick (differences listed above)')
    if not SMOKE:                                                             # speed with nothing stopping: every device at once
        P1, P2 = grid((0, 0), 0.02, 1024 * NGPU, 1024)                        # the eye's calm centre: nothing parts in 4,000 steps
        t = time.time(); _, _, w = gpu_run(P1, P2, 4000, H0, [0.1], [4000], 'speed'); SPEED[0] = w / (time.time() - t)
        log(f'speed, {NGPU} GPU(s) together, nothing stopping: {SPEED[0]:.4e} pendulum steps a second')
    TIM['pendulum_steps_per_second'] = SPEED[0]

def job_e0(job):
    exp = np.frombuffer(zlib.decompress(base64.b64decode(E0_EXPECTED_B64)), np.int32); n = E0_GRID['n']; W, Hh = E0_GRID['px']
    P1, P2 = grid(E0_GRID['centre'], E0_GRID['width'], W, Hh); idx = (np.arange(n, dtype=np.int64) * (W * Hh)) // n
    if SMOKE: idx = idx[:64]; exp = exp[:64]
    h, nstep, cu, cps = plan(dict(watch_units=0.6 if SMOKE else 100.0, step_mult=1))
    TS, GM, w = gpu_run(P1[idx], P2[idx], nstep, h, [0.1], cps, 'E0'); got = TS[:, 0]
    if SMOKE: exp = np.where((exp >= 0) & (exp <= nstep), exp, -1)
    d = np.abs(got - exp); both = (got >= 0) & (exp >= 0)
    r = dict(kicks=int(idx.size), identical_share=float((got == exp).mean()), verdict_differs=int(((got >= 0) != (exp >= 0)).sum()),
             largest_step_difference_where_both_part=int(d[both].max()) if both.any() else 0,
             never_share_gpu=float((got < 0).mean()), never_share_cpu_run=float((exp < 0).mean()))
    TIM['E0'] = r; save_json('F_E0_cpu_eye_sample.json', dict(r, grid=E0_GRID, index_rule='(j * 129600) // 4096', when=now()))
    np.save(os.path.join(OUT, 'F_E0_cpu_eye_sample_tsteps.npy'), got); log(f'E0: {json.dumps(r)}')
    if r['identical_share'] < RUN['e0_min_identical'] and not SMOKE: raise SystemExit('E0 failed: this kernel and the stored CPU run disagree. Stopping.')

def job_window(job):
    W, Hh = job['px']; h, nstep, cu, cps = plan(job); thr = job['thresholds']; name = f"F_{job['exp']}_{job['name']}"
    worst = W * Hh * 2 * nstep / SPEED[0]
    log(f"{name}: {W} x {Hh} kicks, watch {job['watch_units']:g} units = {nstep} steps of {h:.6e} s, worst case {worst / 60:.1f} min")
    if (time.time() - T0) + 0.5 * worst > RUN['budget_s']: log(f'{name} skipped: half its worst case would pass the time budget'); return
    start = now(); t = time.time(); P1, P2 = grid(job['centre'], job['width'], W, Hh)
    TS, GM, w = gpu_run(P1, P2, nstep, h, thr, cps, name); secs = time.time() - t
    TS = TS.reshape(Hh, W, len(thr)); GM = GM.reshape(Hh, W, len(cps))
    np.save(os.path.join(OUT, name + '_tsteps.npy'), TS); np.save(os.path.join(OUT, name + '_gapmax.npy'), GM)
    tl = TS[..., -1]; ok = tl >= 0
    meta = dict(file_tsteps=name + '_tsteps.npy', file_gapmax=name + '_gapmax.npy', experiment=job['exp'], window=job['name'],
                centre=job['centre'], width=job['width'], height=job['width'] * Hh / W, px=[W, Hh],
                row0='largest p2', col0='smallest p1', pixel_centre='p = centre + ((i + 1/2)/N - 1/2) * extent',
                physics=PHYS, step_mult=int(job.get('step_mult', 1)), step_s=h, unit_s=UNIT, watch_units=job['watch_units'], watch_steps=nstep,
                watch_s=nstep * h, thresholds=thr, checkpoints_units=cu, checkpoints_steps=cps,
                tsteps='int32 (H, W, K): first step at which the gap reached threshold k, -1 = not within the watch; t* = tsteps * step_s',
                gapmax='float32 (H, W, C): largest gap up to checkpoint c, or up to the step where the kick stopped, if earlier',
                notebook='numakoudsie/fig-13-fractal-time', note=RUN['note'], commit=RUN['commit'], start_berlin=start, end_berlin=now(),
                run_s=secs, worst_case_s=worst, pendulum_steps=int(w), pendulum_steps_per_second=w / secs,
                not_parted_share_at_last_threshold=float((~ok).mean()),
                median_t_s=float(np.median(tl[ok]) * h) if ok.any() else None,
                parted_within_units={str(u): float(((tl >= 0) & (tl <= c)).mean()) for u, c in zip(cu, cps)})
    save_json(name + '.json', meta); TIM['jobs'][name] = dict(run_s=secs, worst_case_s=worst, speed=w / secs)
    log(f"saved {name}: not parted within the watch {meta['not_parted_share_at_last_threshold']:.5f}, median t* {meta['median_t_s']} s, "
        f"{secs:.0f} s of a worst case of {worst:.0f} s")
    return TS

def job_mask(job):
    """Only the kicks of the window where MASK is true; the rest stay -1 (not computed). Same files as a window job."""
    W, Hh = job['px']; h, nstep, cu, cps = plan(job); thr = job['thresholds']; name = f"F_{job['exp']}_{job['name']}"
    mask = np.unpackbits(np.frombuffer(zlib.decompress(base64.b64decode(MASKS[job.get('mask', 'tail')])), np.uint8))[:W * Hh].astype(bool)
    sel = np.flatnonzero(mask); P1, P2 = grid(job['centre'], job['width'], W, Hh); worst = sel.size * 2 * nstep / SPEED[0]
    if (time.time() - T0) + 0.5 * worst > RUN['budget_s']: log(f'{name} skipped: half its worst case would pass the time budget'); return
    log(f"{name}: {sel.size} kicks of a {W} x {Hh} grid, watch {job['watch_units']:g} units = {nstep} steps of {h:.6e} s, worst case {worst / 60:.1f} min")
    start = now(); t = time.time(); TS, GM, w = gpu_run(P1[sel], P2[sel], nstep, h, thr, cps, name); secs = time.time() - t
    np.save(os.path.join(OUT, name + '_index.npy'), sel.astype(np.int32)); np.save(os.path.join(OUT, name + '_tsteps.npy'), TS); np.save(os.path.join(OUT, name + '_gapmax.npy'), GM)
    tl = TS[:, -1]; ok = tl >= 0
    meta = dict(files=[name + s for s in ('_index.npy', '_tsteps.npy', '_gapmax.npy')], experiment=job['exp'], window=job['name'], centre=job['centre'],
                width=job['width'], px=[W, Hh], index='flat index row * W + col of each computed kick (row 0 = largest p2)', kicks=int(sel.size),
                physics=PHYS, step_s=h, watch_units=job['watch_units'], watch_steps=nstep, watch_s=nstep * h, thresholds=thr,
                checkpoints_units=cu, checkpoints_steps=cps, tsteps='int32 (n, K), -1 = not within the watch', gapmax='float32 (n, C)',
                notebook=RUN.get('notebook', ''), note=RUN['note'], start_berlin=start, end_berlin=now(), run_s=secs, worst_case_s=worst,
                not_parted_share=float((~ok).mean()), parted_within_units={f'{u:g}': float(((tl >= 0) & (tl <= c)).mean()) for u, c in zip(cu, cps)})
    save_json(name + '.json', meta); log(f"saved {name}: of {sel.size} kicks, not parted within the watch {meta['not_parted_share']:.4f}; {secs:.0f} s of a worst case of {worst:.0f} s")

def ring_kicks(E0, dE, nE, nphi, phi_deg=None):
    """Kicks on whole energy rings: ring i has E_i = E0 + i dE, angle j has phi_j = 2 pi j / nphi; X = sqrt(E) cos(phi), Y = sqrt(E) sin(phi)
    on the spin/fold axes; p1 = (11 X - sqrt7 Y)/(4 sqrt3), p2 = (5 X + sqrt7 Y)/(4 sqrt3), so that K(p) = X^2 + Y^2 = E. Flat index i * nphi + j."""
    E = E0 + dE * np.arange(nE); phi = 2 * np.pi * np.arange(nphi) / nphi
    if phi_deg is not None: phi = np.radians(phi_deg[0] + (np.arange(nphi) + .5) * (phi_deg[1] - phi_deg[0]) / nphi)   # a window: cell centres, not periodic
    EE, PP = np.meshgrid(E, phi, indexing='ij'); EE = EE.ravel(); PP = PP.ravel()
    X = np.sqrt(EE) * np.cos(PP); Y = np.sqrt(EE) * np.sin(PP)
    P1 = (11 * X - math.sqrt(7) * Y) / (4 * math.sqrt(3)); P2 = (5 * X + math.sqrt(7) * Y) / (4 * math.sqrt(3))
    K = (6 / 7) * P1 ** 2 - (18 / 7) * P1 * P2 + (24 / 7) * P2 ** 2; rel = float((np.abs(K - EE) / np.maximum(EE, 1.0)).max())
    return E, phi, P1, P2, rel

def tail_select(parted, R, periodic=True):
    """Starts not parted with a parted start within R grid points (Chebyshev distance on the (ring, angle) grid; the angle is periodic
    for whole rings, padded with 'not parted' for a window)."""
    nE, nphi = parted.shape; near = np.zeros_like(parted); pad = np.zeros((nE + 2 * R, nphi + 2 * R), bool); pad[R:R + nE, R:R + nphi] = parted
    if periodic: pad[R:R + nE, :R] = parted[:, -R:]; pad[R:R + nE, R + nphi:] = parted[:, :R]
    for di in range(-R, R + 1):
        for dj in range(-R, R + 1): near |= pad[R + di:R + di + nE, R + dj:R + dj + nphi]
    return (~parted) & near

def job_ringsmask(job):
    """Only the ring starts where MASK is true (flat index i * nphi + j), from the start to watch_units. Same files as a mask job."""
    name = f"F_{job['exp']}_{job['name']}"; thr = job['thresholds']; nE, nphi = job['nE'], job['nphi']
    E, phi, P1, P2, rel = ring_kicks(job['E0'], job['dE'], nE, nphi, job.get('phi_deg'))
    if rel > 1e-12: raise SystemExit(f'{name}: K(p) differs from E by {rel:.3e} (relative): stopping')
    mask = np.unpackbits(np.frombuffer(zlib.decompress(base64.b64decode(MASKS[job.get('mask', 'tail')])), np.uint8))[:nE * nphi].astype(bool)
    sel = np.flatnonzero(mask); h, nstep, cu, cps = plan(job); worst = sel.size * 2 * nstep / SPEED[0]
    if (time.time() - T0) + 0.5 * worst > RUN['budget_s']: log(f'{name} skipped: half its worst case would pass the time budget'); return
    log(f"{name}: {sel.size} of {nE} x {nphi} ring starts, watch {job['watch_units']:g} units = {nstep} steps of {h:.6e} s, worst case {worst / 60:.1f} min")
    start = now(); t = time.time(); TS, GM, w = gpu_run(P1[sel], P2[sel], nstep, h, thr, cps, name); secs = time.time() - t
    np.save(os.path.join(OUT, name + '_index.npy'), sel.astype(np.int32)); np.save(os.path.join(OUT, name + '_tsteps.npy'), TS); np.save(os.path.join(OUT, name + '_gapmax.npy'), GM)
    tl = TS[:, -1]; ok = tl >= 0
    meta = dict(files=[name + s for s in ('_index.npy', '_tsteps.npy', '_gapmax.npy')], experiment=job['exp'], window=job['name'], kind='rings mask',
                E0_J=job['E0'], dE_J=job['dE'], nE=nE, nphi=nphi, K_equals_E_relative=rel, index='flat index i * nphi + j of each computed start',
                kicks=int(sel.size), physics=PHYS, step_s=h, watch_units=job['watch_units'], watch_steps=nstep, watch_s=nstep * h, thresholds=thr,
                checkpoints_units=cu, checkpoints_steps=cps, tsteps='int32 (n, K), -1 = not within the watch', gapmax='float32 (n, C)',
                notebook=RUN.get('notebook', ''), note=RUN['note'], start_berlin=start, end_berlin=now(), run_s=secs, worst_case_s=worst,
                pendulum_steps=int(w), not_parted_share=float((~ok).mean()),
                parted_within_units={f'{u:g}': float(((tl >= 0) & (tl <= c)).mean()) for u, c in zip(cu, cps)})
    save_json(name + '.json', meta); log(f"saved {name}: of {sel.size} starts, not parted within the watch {meta['not_parted_share']:.4f}; {secs:.0f} s")

def job_rings(job):
    """The energy stack of kicks. Pass A: every start to watch_units. Pass B (the tail of runs t1 and t2): the starts not parted at the last
    threshold within watch_units that have a parted start within tail_R grid points, from the start again, to tail_units."""
    name = f"F_{job['exp']}_{job['name']}"; thr = job['thresholds']; nE, nphi = job['nE'], job['nphi']
    E, phi, P1, P2, rel = ring_kicks(job['E0'], job['dE'], nE, nphi, job.get('phi_deg'))
    if rel > 1e-12: raise SystemExit(f'{name}: K(p) differs from E by {rel:.3e} (relative): stopping')
    h, nstep, cu, cps = plan(job); n = P1.size; worst = n * 2 * nstep / SPEED[0]
    log(f"{name}: {nE} rings ({E[0]:g} ... {E[-1]:g} J) x {nphi} angles = {n} starts; K(p) = E to {rel:.2e}; pass A {job['watch_units']:g} units = {nstep} steps "
        f"of {h:.6e} s, worst case {worst / 60:.1f} min")
    if (time.time() - T0) + 0.5 * worst > RUN['budget_s']: log(f'{name} skipped: half its worst case would pass the time budget'); return
    start = now(); t = time.time(); TS, GM, w = gpu_run(P1, P2, nstep, h, thr, cps, name + ' pass A'); secs = time.time() - t
    TS = TS.reshape(nE, nphi, len(thr)); GM = GM.reshape(nE, nphi, len(cps))
    np.save(os.path.join(OUT, name + '_E.npy'), E); np.save(os.path.join(OUT, name + '_phi.npy'), phi)
    np.save(os.path.join(OUT, name + '_A_tsteps.npy'), TS); np.save(os.path.join(OUT, name + '_A_gapmax.npy'), GM)
    parted = TS[..., -1] >= 0
    metaA = dict(experiment=job['exp'], window=job['name'], kind='rings', E0_J=job['E0'], dE_J=job['dE'], nE=nE, nphi=nphi, K_equals_E_relative=rel,
                 phi_window_deg=job.get('phi_deg'), grid='[i, j]: E_i = E0 + i dE, phi_j = 2 pi j / nphi (window: phi_j = phi0 + (j + 1/2)(phi1 - phi0)/nphi); X = sqrt(E) cos(phi), Y = sqrt(E) sin(phi); p1 = (11X - sqrt7 Y)/(4 sqrt3), p2 = (5X + sqrt7 Y)/(4 sqrt3)',
                 physics=PHYS, step_s=h, watch_units=job['watch_units'], watch_steps=nstep, watch_s=nstep * h, thresholds=thr, checkpoints_units=cu,
                 checkpoints_steps=cps, notebook=RUN.get('notebook', ''), note=RUN['note'], commit=RUN['commit'], start_berlin=start, end_berlin=now(),
                 run_s=secs, worst_case_s=worst, pendulum_steps=int(w), parted_share=float(parted.mean()),
                 parted_share_by_ring=[float(x) for x in parted.mean(1)])
    save_json(name + '_A.json', metaA); TIM['jobs'][name + '_A'] = dict(run_s=secs, worst_case_s=worst, speed=w / secs)
    log(f"saved {name} pass A: parted within {job['watch_units']:g} units {metaA['parted_share']:.4f}; {secs:.0f} s of a worst case of {worst:.0f} s")
    # tail_all: follow every start not parted (no neighbourhood rule)
    sel = (~parted) if job.get('tail_all') else tail_select(parted, int(job['tail_R']), job.get('phi_deg') is None)
    idx = np.flatnonzero(sel.ravel())
    jb = dict(job, watch_units=job['tail_units'], checkpoints=job.get('tail_checkpoints', [])); hb, nb, cub, cpsb = plan(jb); worstb = idx.size * 2 * nb / SPEED[0]
    log(f"{name} pass B: {idx.size} starts not parted with a parted start within {job['tail_R']} grid points (of {int((~parted).sum())} not parted), "
        f"{job['tail_units']:g} units = {nb} steps, worst case {worstb / 60:.1f} min")
    np.save(os.path.join(OUT, name + '_B_index.npy'), idx.astype(np.int32))
    if (time.time() - T0) + 0.5 * worstb > RUN['budget_s']: log(f'{name} pass B skipped: half its worst case would pass the time budget'); return
    if idx.size == 0: log(f'{name} pass B: no tail starts'); return
    start = now(); t = time.time(); TB, GB, wb = gpu_run(P1[idx], P2[idx], nb, hb, thr, cpsb, name + ' pass B'); secs = time.time() - t
    np.save(os.path.join(OUT, name + '_B_tsteps.npy'), TB); np.save(os.path.join(OUT, name + '_B_gapmax.npy'), GB)
    agree = TB[:, -1]; first = TS.reshape(-1, len(thr))[idx]
    same_lower = float((first[:, 0] == TB[:, 0]).mean())                        # the lower threshold may already have been passed in pass A
    T = np.where(parted, TS[..., -1] * h, -1.0).ravel(); T[idx] = np.where(TB[:, -1] >= 0, TB[:, -1] * hb, -1.0)
    np.save(os.path.join(OUT, name + '_tstar_s.npy'), T.reshape(nE, nphi).astype(np.float32))
    metaB = dict(experiment=job['exp'], window=job['name'], kind='rings tail', tail_R=job['tail_R'], starts=int(idx.size), step_s=hb, watch_units=job['tail_units'],
                 watch_steps=nb, watch_s=nb * hb, thresholds=thr, checkpoints_units=cub, checkpoints_steps=cpsb, start_berlin=start, end_berlin=now(), run_s=secs,
                 worst_case_s=worstb, pendulum_steps=int(wb), parted_in_tail=int((agree >= 0).sum()), lower_threshold_step_same_as_pass_A=same_lower,
                 tail_parted_within_pass_A_watch=int(((agree >= 0) & (agree * hb <= nstep * h * (1 + 1e-12))).sum()),          # must be 0: pass A said not parted

                 tstar='F_..._tstar_s.npy float32 (nE, nphi): t* in s at the last threshold; -1 = not parted within its watch (tail starts: tail_units; others: watch_units)')
    # Fractal test (Grebogi, McDonald, Ott, Yorke 1983; skill fractal-measurement section 5): f(k) = share of starts whose verdict 'parted within
    # its watch' differs from the start k grid steps away (along phi, along E). For a smooth border f ~ k^1; f ~ k^alpha with alpha < 1 means a
    # fractal border of box dimension 2 - alpha. The fit range must be read off the stored f(k), not assumed.
    Tm = T.reshape(nE, nphi); vd = Tm >= 0; unc = {}
    for k in (1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128):
        if k < nphi and k < nE: unc[str(k)] = dict(phi=float((vd[:, k:] != vd[:, :-k]).mean()), E=float((vd[k:, :] != vd[:-k, :]).mean()))
    metaB['uncertainty_fraction_by_grid_step'] = unc
    save_json(name + '_B.json', metaB); TIM['jobs'][name + '_B'] = dict(run_s=secs, worst_case_s=worstb, speed=wb / max(secs, 1e-9))
    log(f"saved {name} pass B: {metaB['parted_in_tail']} of {idx.size} parted by {job['tail_units']:g} units; lower threshold same step as pass A: {same_lower:.4f}; {secs:.0f} s")

def mixed_centre(notyet, centre, width, shrink):
    """Centre of the most mixed block of a window: the block has the footprint of the next window (1/shrink of this one);
    score = (share of border pixels in the block) x (1 - |2 x share not parted - 1|); a border pixel differs from its left or upper
    neighbour in the verdict 'parted within the watch'. Returns (centre, score, border share, not-parted share)."""
    Hh, W = notyet.shape; bw = max(2, int(round(W / shrink))); bh = max(2, int(round(Hh / shrink))); height = width * Hh / W
    bd = np.zeros(notyet.shape, bool); bd[:, 1:] |= notyet[:, 1:] != notyet[:, :-1]; bd[1:, :] |= notyet[1:, :] != notyet[:-1, :]
    def box(x):
        c = np.zeros((Hh + 1, W + 1)); c[1:, 1:] = np.cumsum(np.cumsum(x, 0, dtype=np.float64), 1)
        return (c[bh:, bw:] - c[:-bh, bw:] - c[bh:, :-bw] + c[:-bh, :-bw]) / (bw * bh)
    b = box(bd); nv = box(notyet); sc = b * (1 - np.abs(2 * nv - 1)); j, i = np.unravel_index(int(sc.argmax()), sc.shape)
    c = [centre[0] + ((i + bw / 2) / W - .5) * width, centre[1] + (.5 - (j + bh / 2) / Hh) * height]
    return c, float(sc[j, i]), float(b[j, i]), float(nv[j, i])

def job_nest(job):
    c = list(job['centre']); ws = job['widths']; chosen = []
    for lv, w in enumerate(ws):
        sub = dict(job, kind='window', name=f"{job['name']}{lv + 1}", centre=c, width=w); TS = job_window(sub)
        if TS is None: break
        if lv + 1 < len(ws):
            c, sc, b, nv = mixed_centre(TS[..., -1] < 0, c, w, w / ws[lv + 1]); chosen.append(dict(level=lv + 2, centre=c, score=sc, border_share=b, not_parted_share=nv))
            log(f"{job['name']}{lv + 2}: centre {c[0]:.12g}, {c[1]:.12g} (most mixed block of the window before: score {sc:.3f}, border share {b:.3f}, not parted {nv:.3f})")
            save_json(f"F_{job['exp']}_{job['name']}_centres.json", dict(rule=mixed_centre.__doc__, first_centre=job['centre'], widths=ws, chosen=chosen))

def sheet_grid(E, branch, W, Hh):
    """The Poincare section theta1 = 0 at energy E (J above rest): theta2 across [-pi, pi], p2 up over the reachable range, p1 from the
    energy with sign(omega1) = branch. Returns T2, P1, P2 (flat, row 0 = largest p2) and the reachable mask (notes/fig13/fractal-time/deep/leaf.md)."""
    def p1_of(t2, p2):
        c = np.cos(t2); det = A * B - (C * c) ** 2; Ek = E - U2 * (1 - np.cos(t2))
        disc = (C * c * p2) ** 2 - B * (A * p2 ** 2 - 2 * det * Ek)
        with np.errstate(invalid='ignore'): return (C * c * p2 + branch * np.sqrt(np.where(disc >= 0, disc, np.nan))) / B
    pp = np.linspace(-60, 60, 24001); ok = np.zeros(pp.size, bool)
    for tt in np.linspace(-np.pi, np.pi, 721): ok |= np.isfinite(p1_of(tt, pp))
    lo, hi = pp[ok].min() - 0.005, pp[ok].max() + 0.005
    t2 = -np.pi + (np.arange(W) + .5) / W * 2 * np.pi; p2 = hi - (np.arange(Hh) + .5) / Hh * (hi - lo)
    T2, P2 = np.meshgrid(t2, p2); P1 = p1_of(T2, P2); return T2.ravel(), P1.ravel(), P2.ravel(), np.isfinite(P1.ravel()), (float(lo), float(hi))

def job_sheet(job):
    """t* on the sheet theta1 = 0 at one energy: the leaf of phase space the kicks of that energy are the line theta2 = 0 of."""
    W, Hh = job['px']; h, nstep, cu, cps = plan(job); thr = job['thresholds']; name = f"F_{job['exp']}_{job['name']}"
    T2, P1, P2, ok, (lo, hi) = sheet_grid(job['E'], job['branch'], W, Hh); sel = np.flatnonzero(ok)
    if SMOKE: sel = sel[:: max(1, sel.size // 256)]
    log(f"{name}: {sel.size} of {W * Hh} points reachable at E = {job['E']:.6f} J, p2 {lo:.4f} to {hi:.4f}, watch {job['watch_units']:g} units = {nstep} steps")
    start = now(); t = time.time(); TS, GM, w = gpu_run(P1[sel], P2[sel], nstep, h, thr, cps, name, T2=T2[sel]); secs = time.time() - t
    np.save(os.path.join(OUT, name + '_index.npy'), sel.astype(np.int32)); np.save(os.path.join(OUT, name + '_tsteps.npy'), TS); np.save(os.path.join(OUT, name + '_gapmax.npy'), GM)
    rng = np.random.default_rng(7); k = rng.choice(sel.size, min(512, sel.size), replace=False)     # GPU against processor on the sheet
    TC, _ = cpu_run(P1[sel][k], P2[sel][k], nstep, h, DTH, np.array(thr) ** 2, np.array(cps, np.int64), T2[sel][k])
    chk = dict(points=int(k.size), identical_share=[float((TS[k, c] == TC[:, c]).mean()) for c in range(len(thr))],
               max_step_diff=[int(np.abs(TS[k, c] - TC[:, c]).max()) for c in range(len(thr))])
    tl = TS[:, -1]
    meta = dict(files=[name + s for s in ('_index.npy', '_tsteps.npy', '_gapmax.npy')], experiment=job['exp'], window=job['name'], kind='sheet',
                E_J=job['E'], branch=job['branch'], px=[W, Hh], theta2_range=[-math.pi, math.pi], p2_range=[lo, hi],
                index='flat index row * W + col of each reachable point; row 0 = largest p2, col 0 = theta2 near -pi; theta1 = 0, p1 from E',
                kicks=int(sel.size), physics=PHYS, step_s=h, watch_units=job['watch_units'], watch_steps=nstep, watch_s=nstep * h, thresholds=thr,
                checkpoints_units=cu, checkpoints_steps=cps, notebook=RUN.get('notebook', ''), note=RUN['note'], start_berlin=start, end_berlin=now(),
                run_s=secs, gpu_vs_cpu=chk, not_parted_share=float((tl < 0).mean()))
    save_json(name + '.json', meta); log(f"saved {name}: not parted {meta['not_parted_share']:.4f}; {secs:.0f} s; GPU vs processor {json.dumps(chk)}")

# ------------------------------------------------------------------ run
save_json('params.json', dict(PHYS=PHYS, RUN=RUN, VERSION=VERSION, JOBS=JOBS, unit_s=UNIT))
for job in JOBS:
    {'check': job_check, 'e0': job_e0, 'window': job_window, 'nest': job_nest, 'mask': job_mask, 'sheet': job_sheet, 'rings': job_rings, 'ringsmask': job_ringsmask}[job['kind']](job)
    TIM['total_s'] = time.time() - T0; save_json('timing.json', TIM)
log('done')
