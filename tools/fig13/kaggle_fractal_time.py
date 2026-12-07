# Fig. 13 (Phyein Usul): the divergence-time fractal of the double pendulum's kick plane, on a GPU.
# Generalised from tools/fig13/kaggle_fractal.py of github.com/Numa1997/SiteTest (left untouched): the same pendulum, kick, twin and
# RK4 step, numba-CUDA, float64, checked against the same code on the processor.
#
# The pendulum: two equal uniform rods (m = 1 kg, l = 1 m), g = 9.8 m/s^2, absolute angles from the downward vertical.
# A kick (p1, p2) is given while it hangs still: start (theta1, theta2, p1, p2) = (0, 0, p1, p2). The twin: the same kick, theta1 + 1e-4.
# Two numbers per kick, from one integration up to T_MAX = 100 sqrt(l/g):
#   t* (parting time): the first time the gap d = sqrt(dtheta1^2 + dtheta2^2 + dp1^2 + dp2^2) (no cap) reaches THRESHOLD;
#   t_flip (Heyl's measure): the first time |theta1| or |theta2| of the kicked pendulum (not its twin) reaches pi.
# Both are stored in seconds, -1 meaning "not within T_MAX". A pair stops being integrated once both are known.
# On a GPU this saves time only where all 32 kicks of a warp (neighbouring pixels) are done; the run logs where each tile stopped.
import os, sys, json, time, math, threading
from datetime import datetime, timezone, timedelta
import numpy as np

# ------------------------------------------------------------------ parameters (all here, all tunable)
SMOKE = os.environ.get('FIG13_SMOKE') == '1'          # tiny sizes, for a test without a GPU (NUMBA_ENABLE_CUDASIM=1)
OUT = os.environ.get('FIG13_OUT', '/kaggle/working')
PAR = dict(m=1.0, l=1.0, g=9.8,
           h=0.05 / 120,                     # RK4 step, s (as kaggle_fractal.py)
           twin_dtheta1=1e-4,                # the twin's offset in theta1, rad
           threshold=0.1,                    # the gap that counts as "parted"
           t_max_natural=100.0,              # watch, in units of sqrt(l/g)
           flip_angle=math.pi,               # |theta| that counts as a flip
           P=20.0, aspect=16 / 9,            # the whole map: |p2| <= P, |p1| <= P * aspect (kg m^2/s)
           map_px=(1920, 1080), eye_px=(3840, 2160), eye_half=(14.4, 8.1), zoom_px=(1920, 1080),
           zoom_centres=[[2.046805, 3.987946], [5.440555, 2.019196], [5.420502917, 2.04028975], [5.404650052, 2.027496781],
                         [5.405337715, 2.027240434], [5.405156135, 2.027106665]],
           zoom_widths=[8.0, 1.0, 1 / 8, 1 / 64, 1 / 512, 1 / 4096],
           check_kicks=(32, 32), budget_s=6.0 * 3600, chunk_steps=2000, tile=1 << 21)
if SMOKE: PAR.update(t_max_natural=0.6, map_px=(32, 18), eye_px=(32, 18), zoom_px=(32, 18), zoom_widths=[8.0, 1.0],
                     zoom_centres=PAR['zoom_centres'][:2], check_kicks=(8, 8), chunk_steps=50)
os.makedirs(OUT, exist_ok=True)
T0 = time.time()
BERLIN = timezone(timedelta(hours=1))                     # CET, valid until 28 March 2027
def log(msg):
    line = f'[{datetime.now(BERLIN):%Y-%m-%d %H:%M:%S} Berlin | {time.time() - T0:8.1f} s] {msg}'; print(line, flush=True)
    with open(os.path.join(OUT, 'progress.log'), 'a') as f: f.write(line + '\n')

from numba import cuda, njit, prange
if not cuda.is_available(): raise SystemExit('No GPU visible: stopping (this run is meant for a GPU).')
NGPU = len(cuda.gpus) if not SMOKE else 1
for i in range(NGPU):
    try: nm = cuda.gpus[i].name; nm = nm.decode() if isinstance(nm, bytes) else str(nm)
    except Exception as e: nm = 'name not readable (' + type(e).__name__ + ')'
    log(f'GPU {i}: {nm}')
import numba; log(f'numba {numba.__version__}, numpy {np.__version__}, python {sys.version.split()[0]}')

m, l, g = PAR['m'], PAR['l'], PAR['g']
a_ = l / 2; I_ = m * l ** 2 / 12
A = m * a_ ** 2 + I_ + m * l ** 2; B = m * a_ ** 2 + I_; C = m * l * a_       # mass matrix [[A, C cos], [C cos, B]] = 4/3, 1/3, 1/2
U1 = g * (m * a_ + m * l); U2 = g * m * a_                                     # 14.7 and 4.9 N m
h = PAR['h']; UNIT = math.sqrt(l / g); T_MAX = PAR['t_max_natural'] * UNIT; NSTEP = int(math.ceil(T_MAX / h))
THR = PAR['threshold']; FLIP = PAR['flip_angle']
PAR.update(unit_s=UNIT, T_MAX_s=T_MAX, steps=NSTEP)
json.dump(PAR, open(os.path.join(OUT, 'params.json'), 'w'), indent=1)
log(f'unit sqrt(l/g) = {UNIT:.6f} s, T_MAX = {T_MAX:.4f} s = {NSTEP} steps of {h:.6e} s; threshold {THR}, flip at {FLIP:.6f} rad')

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
def advance(Q, TS, k0, nsteps, h):
    # Q[i]: kicked pendulum and twin (8 numbers). TS[i, 0]: step at which the gap first reached THR; TS[i, 1]: step of the first flip.
    i = cuda.grid(1)
    if i < Q.shape[0]:
        ts = TS[i, 0]; tf = TS[i, 1]
        if ts >= 0 and tf >= 0: return
        q1 = Q[i, 0]; q2 = Q[i, 1]; p1 = Q[i, 2]; p2 = Q[i, 3]; r1 = Q[i, 4]; r2 = Q[i, 5]; s1 = Q[i, 6]; s2 = Q[i, 7]
        k = k0
        for _ in range(nsteps):
            if ts >= 0 and tf >= 0: break
            q1, q2, p1, p2 = rk4(q1, q2, p1, p2, h); r1, r2, s1, s2 = rk4(r1, r2, s1, s2, h); k += 1
            if ts < 0:
                if (q1 - r1) ** 2 + (q2 - r2) ** 2 + (p1 - s1) ** 2 + (p2 - s2) ** 2 >= THR * THR: ts = k
            if tf < 0:
                if abs(q1) >= FLIP or abs(q2) >= FLIP: tf = k
        Q[i, 0] = q1; Q[i, 1] = q2; Q[i, 2] = p1; Q[i, 3] = p2; Q[i, 4] = r1; Q[i, 5] = r2; Q[i, 6] = s1; Q[i, 7] = s2
        TS[i, 0] = ts; TS[i, 1] = tf

def gpu_run(P1, P2, nstep, tag):
    """First-passage steps (n, 2): [parting, flip], -1 = not within nstep. Tiles shared between the GPUs."""
    n = P1.size; out = np.empty((n, 2), np.int64); tiles = [(a, min(n, a + PAR['tile'])) for a in range(0, n, PAR['tile'])]
    lock = threading.Lock(); done = [0]; err = []; work_done = [0]
    def work(dev):
        try:
            if not SMOKE: cuda.select_device(dev)
            while True:
                with lock:
                    if not tiles: break
                    a, b = tiles.pop(0)
                Q = np.zeros((b - a, 8)); Q[:, 2] = P1[a:b]; Q[:, 3] = P2[a:b]; Q[:, 4] = PAR['twin_dtheta1']; Q[:, 6] = P1[a:b]; Q[:, 7] = P2[a:b]
                dQ = cuda.to_device(Q); dT = cuda.to_device(-np.ones((b - a, 2), np.int64)); k = 0
                while k < nstep:
                    c = min(nstep - k, PAR['chunk_steps']); advance[(b - a + 255) // 256, 256](dQ, dT, k, c, h); cuda.synchronize(); k += c
                    if k % (10 * PAR['chunk_steps']) == 0 and (dT.copy_to_host() >= 0).all(): break
                out[a:b] = dT.copy_to_host()
                with lock: done[0] += b - a; work_done[0] += (b - a) * k; log(f'{tag}: {done[0]}/{n} kicks ({100 * done[0] / n:.0f} %); tile stopped at step {k} of {nstep}')
        except Exception as e: err.append(repr(e))
    th = [threading.Thread(target=work, args=(d,)) for d in range(NGPU)]
    for t in th: t.start()
    for t in th: t.join()
    if err: raise RuntimeError(err[0])
    return out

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
def cpu_run(P1, P2, nstep, h, dth, thr, flip):
    out = -np.ones((P1.size, 2), np.int64)
    for i in prange(P1.size):
        q1 = 0.0; q2 = 0.0; p1 = P1[i]; p2 = P2[i]; r1 = dth; r2 = 0.0; s1 = P1[i]; s2 = P2[i]; ts = -1; tf = -1
        for k in range(1, nstep + 1):
            if ts >= 0 and tf >= 0: break
            q1, q2, p1, p2 = rk4_c(q1, q2, p1, p2, h); r1, r2, s1, s2 = rk4_c(r1, r2, s1, s2, h)
            if ts < 0 and (q1 - r1) ** 2 + (q2 - r2) ** 2 + (p1 - s1) ** 2 + (p2 - s2) ** 2 >= thr * thr: ts = k
            if tf < 0 and (abs(q1) >= flip or abs(q2) >= flip): tf = k
        out[i, 0] = ts; out[i, 1] = tf
    return out

def grid(c1, c2, hw, hh, W, H):
    p1 = c1 + ((np.arange(W) + .5) / W - .5) * 2 * hw; p2 = c2 + (.5 - (np.arange(H) + .5) / H) * 2 * hh
    P1, P2 = np.meshgrid(p1, p2); return P1.ravel(), P2.ravel()
RES, TIM = {}, {'devices': NGPU, 'precision': 'float64'}
def save(name, st, W, H, meta, secs):
    sec = np.where(st >= 0, st * h, -1.0).reshape(H, W, 2)
    np.save(os.path.join(OUT, name + '_tstar_s.npy'), sec[..., 0].astype(np.float32))
    np.save(os.path.join(OUT, name + '_tflip_s.npy'), sec[..., 1].astype(np.float32))
    t, f = sec[..., 0], sec[..., 1]; r = dict(meta, W=W, H=H, run_s=secs)
    for lab, x in (('tstar', t), ('tflip', f)):
        ok = x >= 0
        r[lab] = dict(never_share=float((~ok).mean()), median_s=float(np.median(x[ok])) if ok.any() else None,
                      within_units={str(u): float(((x >= 0) & (x <= u * UNIT + 1e-12)).mean()) for u in (10, 30, 100)})
    RES[name] = r; json.dump(RES, open(os.path.join(OUT, 'results.json'), 'w'), indent=1)
    log(f'saved {name}: never parts {r["tstar"]["never_share"]:.4f}, never flips {r["tflip"]["never_share"]:.4f}, {secs:.0f} s')

# ------------------------------------------------------------------ 1. check (GPU against processor) and speed
P1, P2 = grid(0, 0, PAR['P'] * PAR['aspect'], PAR['P'], *PAR['check_kicks'])
gpu_run(P1[:64], P2[:64], 100, 'compile')
t = time.time(); gs = gpu_run(P1, P2, NSTEP, 'check'); tg = time.time() - t
t = time.time(); cs_ = cpu_run(P1, P2, NSTEP, h, PAR['twin_dtheta1'], THR, FLIP); tc = time.time() - t
TIM['check'] = dict(kicks=int(P1.size), identical_share=[float((gs[:, j] == cs_[:, j]).mean()) for j in range(2)],
                    max_step_diff=[int(np.abs(gs[:, j] - cs_[:, j]).max()) for j in range(2)], gpu_s=tg, cpu_s=tc)
log(f"check: {json.dumps(TIM['check'])}")
if not SMOKE:
    P1, P2 = grid(0, 0, PAR['P'] * PAR['aspect'], PAR['P'], 1024, 1024); t = time.time()
    Q = np.zeros((P1.size, 8)); Q[:, 2] = P1; Q[:, 3] = P2; Q[:, 4] = PAR['twin_dtheta1']; Q[:, 6] = P1; Q[:, 7] = P2
    dQ = cuda.to_device(Q); dT = cuda.to_device(np.full((P1.size, 2), -1, np.int64))
    t = time.time(); advance[(P1.size + 255) // 256, 256](dQ, dT, 0, 2000, h); cuda.synchronize(); SPEED = P1.size * 2000 * 2 / (time.time() - t)
    log(f'speed on one GPU, no early stop: {SPEED:.4e} pendulum steps a second; {NGPU} GPUs give about {NGPU * SPEED:.4e}')
    SPEED *= NGPU
else: SPEED = 1e6
TIM['pendulum_steps_per_second'] = SPEED
def worst(W, H): return W * H * 2 * NSTEP / SPEED
def fits(sec): return (time.time() - T0) + sec < PAR['budget_s']

def window(name, c, half, W, H):
    est = worst(W, H); log(f'{name}: {W}x{H}, worst case {est / 60:.1f} min')
    if not fits(0.5 * est): log(f'{name} skipped: would pass the time budget'); return
    t = time.time(); P1, P2 = grid(c[0], c[1], half[0], half[1], W, H); st = gpu_run(P1, P2, NSTEP, name)
    secs = time.time() - t; save(name, st, W, H, dict(centre=list(c), half=list(half), worst_case_s=est), secs)
    TIM[name + '_s'] = secs; TIM[name + '_saving'] = 1 - secs / est; json.dump(TIM, open(os.path.join(OUT, 'timing.json'), 'w'), indent=1)

# ------------------------------------------------------------------ 2. the whole map, 3. the zooms, 4. the eye
window('map', (0, 0), (PAR['P'] * PAR['aspect'], PAR['P']), *PAR['map_px'])
for lv, (c, w) in enumerate(zip(PAR['zoom_centres'], PAR['zoom_widths'])):
    W, H = PAR['zoom_px']; window(f'zoom{lv}', c, (w / 2, w / 2 * H / W), W, H)
window('eye', (0, 0), PAR['eye_half'], *PAR['eye_px'])
TIM['total_s'] = time.time() - T0; json.dump(TIM, open(os.path.join(OUT, 'timing.json'), 'w'), indent=1); log('done')
