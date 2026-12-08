# Fig. 13, film "The eye, straight, in time": the parting times of the straightened eye out to 600 J, every kick watched 2000 s.
# Kaggle GPU (two T4), numba-CUDA, float64, RK4; the physics, kick, twin, step and gap test of tools/fig13/kaggle_fractal_deep.py:
#   start (theta1, theta2, p1, p2) = (0, 0, p1, p2); the twin has theta1 + 1e-4 rad; step h = 2 x 0.05/120 s; t* = first step at which
#   the 4-D gap (both angles, both momenta) reaches 0.1, times h.
# Two sets of kicks (built in the Claude container by tools/fig13/eye_time/eyetime_launch.py, stored in R2 as packed bit masks):
#   'eye'  : kicks of the stored 4K eye (run v4, 3840 x 2160, p1 in +-14.4, p2 in +-8.1) that the film shows and that had not parted
#            within 958.315 s (eye_t_full.npy). They are run again from the start to 2000 s. None may part within 958.315 s.
#   'wide' : pixels of the straightened view 1536 x 1536, spin X and fold Y in +-sqrt(600), with energy X^2 + Y^2 <= 600 J, that lie outside
#            the stored eye window. One fresh kick at each pixel centre; p from X = (p1 + p2)/sqrt(2 Is), Y = sqrt(mu/2)(w2 - w1), w = M^-1 p.
# Checks: GPU = processor (numba, same arithmetic) on 256 kicks to 300 s; 512 kicks of the stored eye that parted, recomputed on the GPU,
# must part at exactly their stored step.
# Kicks are run in order of rising energy, in tiles shared by the GPUs; after each tile the arrays are saved, so a stop at the time budget
# leaves every lower-energy kick finished. Outputs: ET_eye_tsteps.npy, ET_wide_tsteps.npy (int32, -1 = not parted within the watch,
# -2 = not computed), ET.json (grids, checks, timing), progress.log.
# Smoke test: FIG13_SMOKE=1 NUMBA_ENABLE_CUDASIM=1 FIG13_OUT=dir python3 kaggle_eyetime.py
import os, sys, json, math, time, threading, zlib, base64
import numpy as np
SMOKE = os.environ.get('FIG13_SMOKE') == '1'
OUT = os.environ.get('FIG13_OUT', '/kaggle/working'); os.makedirs(OUT, exist_ok=True)
VERSION = 'eyetime1'
INPUTS = dict(url='@@URL@@', sha256='@@SHA@@')                 # the masks, in R2 (written by eyetime_launch.py)
PHYS = dict(m=1.0, l=1.0, g=9.8, h=0.05 / 120, twin_dtheta1=1e-4)
RUN = dict(eye_px=[3840, 2160], eye_width=28.8, wide_N=1536, wide_Kmax=600.0, watch_s=2000.0, step_mult=2, thr=0.1, tile=65536,
           chunk_steps=4000, compact_below=0.6, budget_s=6.6 * 3600, check_n=256, check_watch_s=300.0, stored_watch_steps=1149978)
if SMOKE: RUN.update(watch_s=3.0, tile=200, chunk_steps=300, check_n=16, check_watch_s=1.0)
T0 = time.time()
def now(): return time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(time.time() + 3600)) + ' Berlin'
def log(msg):
    line = f'[{now()} | {time.time() - T0:8.1f} s] {msg}'; print(line, flush=True)
    with open(os.path.join(OUT, 'progress.log'), 'a') as f: f.write(line + '\n')
from numba import cuda, njit, prange
import numba
NGPU = 1 if SMOKE else len(cuda.gpus)
m, l, g = PHYS['m'], PHYS['l'], PHYS['g']
a_ = l / 2; I_ = m * l ** 2 / 12
A = m * a_ ** 2 + I_ + m * l ** 2; B = m * a_ ** 2 + I_; C = m * l * a_       # exactly the expressions of kaggle_fractal_deep.py
U1 = g * (m * a_ + m * l); U2 = g * m * a_
H = PHYS['h'] * RUN['step_mult']; DTH = PHYS['twin_dtheta1']; THR2 = RUN['thr'] ** 2
NSTEP = int(math.ceil(RUN['watch_s'] / H))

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
def advance(Q, TS, k0, nsteps, h, thr2):
    i = cuda.grid(1)
    if i >= Q.shape[0] or TS[i] >= 0: return
    q1 = Q[i, 0]; q2 = Q[i, 1]; p1 = Q[i, 2]; p2 = Q[i, 3]; r1 = Q[i, 4]; r2 = Q[i, 5]; s1 = Q[i, 6]; s2 = Q[i, 7]; k = k0
    for _ in range(nsteps):
        q1, q2, p1, p2 = rk4(q1, q2, p1, p2, h); r1, r2, s1, s2 = rk4(r1, r2, s1, s2, h); k += 1
        if (q1 - r1) ** 2 + (q2 - r2) ** 2 + (p1 - s1) ** 2 + (p2 - s2) ** 2 >= thr2:
            TS[i] = k; break
    Q[i, 0] = q1; Q[i, 1] = q2; Q[i, 2] = p1; Q[i, 3] = p2; Q[i, 4] = r1; Q[i, 5] = r2; Q[i, 6] = s1; Q[i, 7] = s2

def gpu_tile(P1, P2, nstep):
    """t* steps (int64, -1 = not within nstep) for kicks (P1, P2) on the current GPU; finished kicks leave the GPU."""
    n = P1.size; Q = np.zeros((n, 8)); Q[:, 2] = P1; Q[:, 3] = P2; Q[:, 4] = DTH; Q[:, 6] = P1; Q[:, 7] = P2
    TS = np.full(n, -1, np.int64); idx = np.arange(n); dQ = cuda.to_device(Q); dT = cuda.to_device(TS.copy()); k = 0
    while k < nstep:
        mm = min(RUN['chunk_steps'], nstep - k)
        advance[(idx.size + 255) // 256, 256](dQ, dT, k, mm, H, THR2); cuda.synchronize(); k += mm
        ts = dT.copy_to_host(); act = ts < 0
        if not act.any() or k >= nstep: TS[idx] = ts; return TS
        if act.mean() < RUN['compact_below']:
            TS[idx[~act]] = ts[~act]; keep = np.flatnonzero(act); Qh = dQ.copy_to_host()[keep]; idx = idx[keep]
            dQ = cuda.to_device(Qh); dT = cuda.to_device(np.full(keep.size, -1, np.int64))
    return TS

@njit(parallel=True)
def cpu_run(P1, P2, nstep, h, thr2, A, B, C, U1, U2, twin):
    n = P1.size; TS = -np.ones(n, np.int64)
    for i in prange(n):
        s = np.zeros(8); s[2] = P1[i]; s[3] = P2[i]; s[4] = twin; s[6] = P1[i]; s[7] = P2[i]
        k1 = np.empty(4); k2 = np.empty(4); k3 = np.empty(4); k4 = np.empty(4); y = np.empty(4)
        for k in range(1, nstep + 1):
            for o in (0, 4):
                for st in range(4):
                    if st == 0:
                        for c in range(4): y[c] = s[o + c]
                    elif st == 1:
                        for c in range(4): y[c] = s[o + c] + .5 * h * k1[c]
                    elif st == 2:
                        for c in range(4): y[c] = s[o + c] + .5 * h * k2[c]
                    else:
                        for c in range(4): y[c] = s[o + c] + h * k3[c]
                    d = y[0] - y[1]; cs = math.cos(d); sn = math.sin(d); det = A * B - C * C * cs * cs
                    w1 = (B * y[2] - C * cs * y[3]) / det; w2 = (A * y[3] - C * cs * y[2]) / det; e = C * w1 * w2 * sn
                    kk = k1 if st == 0 else (k2 if st == 1 else (k3 if st == 2 else k4))
                    kk[0] = w1; kk[1] = w2; kk[2] = -e - U1 * math.sin(y[0]); kk[3] = e - U2 * math.sin(y[1])
                for c in range(4): s[o + c] = s[o + c] + h / 6 * (k1[c] + 2 * k2[c] + 2 * k3[c] + k4[c])
            if (s[0] - s[4]) ** 2 + (s[1] - s[5]) ** 2 + (s[2] - s[6]) ** 2 + (s[3] - s[7]) ** 2 >= thr2:
                TS[i] = k; break
    return TS

import hashlib, urllib.request, io
if SMOKE and os.path.exists(INPUTS['url']): RAW = open(INPUTS['url'], 'rb').read()
else: RAW = urllib.request.urlopen(urllib.request.Request(INPUTS['url'], headers={'User-Agent': 'Mozilla/5.0 (fig13 data job)'}), timeout=900).read()
assert hashlib.sha256(RAW).hexdigest() == INPUTS['sha256'], 'inputs: checksum differs'
INP = np.load(io.BytesIO(RAW))
def unpack(key, n): return np.unpackbits(INP[key])[:n].astype(bool)
# ------------------------------------------------------------------ the kicks
EW, EH = RUN['eye_px']; EWD = RUN['eye_width']; EHT = EWD * EH / EW
ep1 = ((np.arange(EW) + .5) / EW - .5) * EWD; ep2 = (.5 - (np.arange(EH) + .5) / EH) * EHT          # kaggle_fractal_deep.py grid(), centre (0, 0)
EP1, EP2 = [x.ravel() for x in np.meshgrid(ep1, ep2)]
eye_sel = np.flatnonzero(unpack('eye', EW * EH))
Mi = np.linalg.inv(np.array([[A, C], [C, B]])); Is = A + B + 2 * C; mu = (A * B - C * C) / Is
TM = np.vstack([np.array([1.0, 1.0]) / math.sqrt(2 * Is), math.sqrt(mu / 2) * (Mi[1] - Mi[0])]); TI = np.linalg.inv(TM)
NW = RUN['wide_N']; RW = math.sqrt(RUN['wide_Kmax']); xs = -RW + (np.arange(NW) + .5) / NW * 2 * RW
GX, GY = [x.ravel() for x in np.meshgrid(xs, -xs)]                                            # row 0 = largest fold Y
wide_sel = np.flatnonzero(unpack('wide', NW * NW))
WP1 = TI[0, 0] * GX + TI[0, 1] * GY; WP2 = TI[1, 0] * GX + TI[1, 1] * GY
P1 = np.concatenate([EP1[eye_sel], WP1[wide_sel]]); P2 = np.concatenate([EP2[eye_sel], WP2[wide_sel]]); NE = eye_sel.size
Kall = 0.5 * (Mi[0, 0] * P1 ** 2 + 2 * Mi[0, 1] * P1 * P2 + Mi[1, 1] * P2 ** 2)
order = np.argsort(Kall, kind='stable'); TSALL = np.full(P1.size, -2, np.int64)
meta = dict(version=VERSION, physics=PHYS, run=RUN, step_s=H, watch_steps=NSTEP, watch_s=NSTEP * H, kicks_eye=int(NE), kicks_wide=int(wide_sel.size),
            T=TM.tolist(), eye_grid='p = ((i + 1/2)/N - 1/2) * extent, row 0 = largest p2 (as run v4)', wide_grid=f'X, Y = -R + (i + 1/2)/N * 2R, R = sqrt({RUN["wide_Kmax"]:g}), row 0 = largest Y',
            checks={}, tiles=[])
if SMOKE:
    keep = np.sort(np.concatenate([order[:300], order[-300:]])); P1, P2, Kall = P1[keep], P2[keep], Kall[keep]; NE = int((keep < NE).sum())
    eye_sel, wide_sel = eye_sel[keep[keep < eye_sel.size]], wide_sel[keep[keep >= eye_sel.size] - eye_sel.size]; order = np.argsort(Kall, kind='stable'); TSALL = np.full(P1.size, -2, np.int64)
log(f'{VERSION}: {NE} eye kicks + {P1.size - NE} wide kicks, energy {Kall.min():.3f} to {Kall.max():.3f} J; watch {NSTEP} steps of {H:.6e} s = {NSTEP * H:.3f} s; {NGPU} GPU(s)')
for i in range(NGPU):
    try: log(f'GPU {i}: {cuda.gpus[i].name}')
    except Exception: pass
def save():
    np.save(os.path.join(OUT, 'ET_eye_tsteps.npy'), TSALL[:NE].astype(np.int32)); np.save(os.path.join(OUT, 'ET_wide_tsteps.npy'), TSALL[NE:].astype(np.int32))
    np.save(os.path.join(OUT, 'ET_eye_index.npy'), eye_sel.astype(np.int32)); np.save(os.path.join(OUT, 'ET_wide_index.npy'), wide_sel.astype(np.int32))
    json.dump(meta, open(os.path.join(OUT, 'ET.json'), 'w'), indent=1)
# ------------------------------------------------------------------ checks before the run
rng = np.random.default_rng(5); sel = rng.choice(P1.size, RUN['check_n'], replace=False); nck = int(math.ceil(RUN['check_watch_s'] / H))
if not SMOKE: cuda.select_device(0)
t = time.time(); tg = gpu_tile(P1[sel], P2[sel], nck); tg_s = time.time() - t
t = time.time(); tc = cpu_run(P1[sel], P2[sel], nck, H, THR2, A, B, C, U1, U2, DTH); tc_s = time.time() - t
meta['checks']['gpu_cpu'] = dict(kicks=int(sel.size), watch_steps=nck, identical=float((tg == tc).mean()), max_step_diff=int(np.abs(tg - tc).max()), parted=float((tc >= 0).mean()), gpu_s=tg_s, cpu_s=tc_s)
log(f"check GPU = processor: {json.dumps(meta['checks']['gpu_cpu'])}")
cidx, cstep = INP['check_idx'].astype(np.int64), INP['check_step'].astype(np.int64)
if SMOKE: cidx, cstep = cidx[:8], cstep[:8]
tg = gpu_tile(EP1[cidx], EP2[cidx], int(cstep.max()) + 1)
meta['checks']['stored_eye'] = dict(kicks=int(cidx.size), identical=float((tg == cstep).mean()), max_step_diff=int(np.abs(tg - cstep).max()), max_stored_step=int(cstep.max()))
log(f"check stored eye kicks recomputed: {json.dumps(meta['checks']['stored_eye'])}")
if not SMOKE and (meta['checks']['gpu_cpu']['identical'] < 1.0 or meta['checks']['stored_eye']['identical'] < 1.0):
    save(); raise SystemExit('a check failed; nothing run')
save()
# ------------------------------------------------------------------ the run, by rising energy
tiles = [order[a:a + RUN['tile']] for a in range(0, order.size, RUN['tile'])]; lock = threading.Lock(); err = []; done = [0]
def worker(dev):
    try:
        if not SMOKE: cuda.select_device(dev)
        while True:
            with lock:
                if not tiles: return
                if time.time() - T0 > RUN['budget_s']: log('time budget reached: no new tile'); meta['stopped_at_budget'] = True; tiles.clear(); return
                ix = tiles.pop(0)
            t = time.time(); ts = gpu_tile(P1[ix], P2[ix], NSTEP); s = time.time() - t
            with lock:
                TSALL[ix] = ts; done[0] += ix.size
                rec = dict(gpu=dev, kicks=int(ix.size), K=[float(Kall[ix].min()), float(Kall[ix].max())], parted=float((ts >= 0).mean()), seconds=s)
                meta['tiles'].append(rec); meta['done_kicks'] = done[0]; meta['elapsed_s'] = time.time() - T0; save()
            log(f"tile K {rec['K'][0]:.2f}-{rec['K'][1]:.2f} J on GPU {dev}: parted {rec['parted']:.4f}, {s:.0f} s; {done[0]}/{P1.size} kicks")
    except Exception:
        import traceback; err.append(traceback.format_exc()); log(err[-1])
th = [threading.Thread(target=worker, args=(d,)) for d in range(NGPU)]
for x in th: x.start()
for x in th: x.join()
e = TSALL[:NE]; meta['checks']['eye_none_within_stored'] = dict(rerun=int((e != -2).sum()), parted_within_958s=int(((e >= 0) & (e <= RUN['stored_watch_steps'])).sum()))
meta['total_s'] = time.time() - T0; meta['finished'] = bool((TSALL != -2).all()); save()
log(f"done: {json.dumps(meta['checks']['eye_none_within_stored'])}; finished {meta['finished']}; {meta['total_s']:.0f} s")
if err: raise SystemExit('a worker failed')
