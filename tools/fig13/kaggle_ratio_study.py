# Fig. 13 (Phyein Usul): the double pendulum's momentum sheet, generalised to any two uniform rods, with the divergence time.
# Same step and twin as tools/fig13/kaggle_fractal.py of github.com/Numa1997/SiteTest, but every physical parameter is free:
# rods (m1, l1) and (m2, l2), gravity g. Each pixel is a strike (p1, p2) given to the pendulum hanging still, plus a twin whose upper
# rod starts turned by dtheta. RK4, h = 0.05/120 s, float64.
# Two outputs per strike, from one integration:
#   d_mean: the mean over the first 16000 steps (6.67 s) of the 4-D gap in (theta1, theta2, p1, p2), capped at 1 (the published map);
#   tstar[j]: the first time the 4-D gap reaches THR[j] (seconds), or -1 if it never does within T_MAX = 100 sqrt(l1/g).
# A strike stops being integrated once every threshold is passed and the 6.67 s average is complete.
#
# Mass matrix and potential (absolute angles from the downward vertical, uniform rods):
#   M11 = l1^2 (m1 + 3 m2) / 3,  M22 = l2^2 m2 / 3,  M12 = (1/2) l1 l2 m2 cos(theta1 - theta2)
#   V   = -(g/2) [ l1 (m1 + 2 m2) cos theta1 + l2 m2 cos theta2 ]
# For m1 = m2 = 1 kg, l1 = l2 = 1 m these are 4/3, 1/3, 1/2 and U1 = 14.7, U2 = 4.9: the constants of kaggle_fractal.py.
import os, sys, json, time, math, threading
from datetime import datetime, timezone, timedelta
import numpy as np

# ------------------------------------------------------------------ parameters (all here)
SMOKE = os.environ.get('FIG13_SMOKE') == '1'
OUT = os.environ.get('FIG13_OUT', '/kaggle/working')
PAR = dict(m1=1.0, m2=1.0, l1=1.0, l2=1.0, g=9.8, h=0.05 / 120, twin_dtheta1=1e-4, cap=1.0,
           thresholds=[0.01, 0.1, 1.0], t_max_natural=100.0, mean_steps=16000,
           P=20.0, aspect=16 / 9,
           check_px=(1280, 720) if not SMOKE else (32, 18),
           sheet_px=(3840, 2160) if not SMOKE else (32, 18),
           zoom_px=(1920, 1080) if not SMOKE else (32, 18),
           zoom_centres=[[2.046805, 3.987946], [5.440555, 2.019196], [5.420502917, 2.04028975], [5.404650052, 2.027496781],
                         [5.405337715, 2.027240434], [5.405156135, 2.027106665]],
           zoom_widths=[8.0, 1.0, 1 / 8, 1 / 64, 1 / 512, 1 / 4096],
           eye_px=(3840, 2160) if not SMOKE else (32, 18), eye_half=(14.4, 8.1),
           budget_s=10.0 * 3600, chunk_steps=2000 if not SMOKE else 50, tile=1 << 21)
if SMOKE: PAR.update(t_max_natural=0.5, mean_steps=200, zoom_widths=[8.0, 1.0])
os.makedirs(OUT, exist_ok=True)
T0 = time.time()
BERLIN = timezone(timedelta(hours=1))                     # CET, valid until 29 March 2027
def log(msg):
    line = f'[{datetime.now(BERLIN):%H:%M:%S} Berlin | {time.time() - T0:8.1f} s] {msg}'; print(line, flush=True)
    with open(os.path.join(OUT, 'progress.log'), 'a') as f: f.write(line + '\n')

from numba import cuda, njit, prange
if not cuda.is_available(): raise SystemExit('No GPU visible: stopping (this run is meant for a GPU).')
NGPU = len(cuda.gpus) if not SMOKE else 1
for i in range(NGPU):
    try: nm = cuda.gpus[i].name; nm = nm.decode() if isinstance(nm, bytes) else str(nm)
    except Exception as e: nm = 'name not readable (' + type(e).__name__ + ')'
    log(f'GPU {i}: {nm}')
import numba; log(f'numba {numba.__version__}, numpy {np.__version__}, python {sys.version.split()[0]}')

m1, m2, l1, l2, g = PAR['m1'], PAR['m2'], PAR['l1'], PAR['l2'], PAR['g']
A = l1 * l1 * (m1 + 3 * m2) / 3; B = l2 * l2 * m2 / 3; C = 0.5 * l1 * l2 * m2
U1 = 0.5 * g * l1 * (m1 + 2 * m2); U2 = 0.5 * g * l2 * m2
h = PAR['h']; T_MAX = PAR['t_max_natural'] * math.sqrt(l1 / g); NSTEP = int(math.ceil(T_MAX / h)); MEAN = PAR['mean_steps']
TH0, TH1, TH2 = PAR['thresholds']
PAR.update(A=A, B=B, C=C, U1=U1, U2=U2, T_MAX_s=T_MAX, steps_total=NSTEP)
json.dump(PAR, open(os.path.join(OUT, 'params.json'), 'w'), indent=1)
log(f'A={A:.6f} B={B:.6f} C={C:.6f} U1={U1:.4f} U2={U2:.4f}; watch {T_MAX:.4f} s = {NSTEP} steps; thresholds {PAR["thresholds"]}')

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
def advance(Q, S, TS, k0, nsteps, h, cap, mean_steps):
    # Q[i]: state of pendulum and twin; S[i]: sum of capped gaps over the first mean_steps; TS[i, j]: first step index at which
    # the gap reaches threshold j (-1 = not yet). k0: number of steps already done.
    i = cuda.grid(1)
    if i < Q.shape[0]:
        t0 = TS[i, 0]; t1 = TS[i, 1]; t2 = TS[i, 2]
        if t2 >= 0 and k0 >= mean_steps: return
        q1 = Q[i, 0]; q2 = Q[i, 1]; p1 = Q[i, 2]; p2 = Q[i, 3]; r1 = Q[i, 4]; r2 = Q[i, 5]; s1 = Q[i, 6]; s2 = Q[i, 7]; acc = S[i]
        k = k0
        for _ in range(nsteps):
            if t2 >= 0 and k >= mean_steps: break
            q1, q2, p1, p2 = rk4(q1, q2, p1, p2, h); r1, r2, s1, s2 = rk4(r1, r2, s1, s2, h); k += 1
            d = math.sqrt((q1 - r1) ** 2 + (q2 - r2) ** 2 + (p1 - s1) ** 2 + (p2 - s2) ** 2)
            if k <= mean_steps: acc += d if d < cap else cap
            if t0 < 0 and d >= TH0: t0 = k
            if t1 < 0 and d >= TH1: t1 = k
            if t2 < 0 and d >= TH2: t2 = k
        Q[i, 0] = q1; Q[i, 1] = q2; Q[i, 2] = p1; Q[i, 3] = p2; Q[i, 4] = r1; Q[i, 5] = r2; Q[i, 6] = s1; Q[i, 7] = s2; S[i] = acc
        TS[i, 0] = t0; TS[i, 1] = t1; TS[i, 2] = t2

def gpu_run(P1, P2, nstep, tag):
    """Returns d_mean (n,) and the first-passage step indices (n, 3) for the strikes (P1, P2)."""
    n = P1.size; dm = np.empty(n); ts = np.empty((n, 3), np.int64)
    tiles = [(a, min(n, a + PAR['tile'])) for a in range(0, n, PAR['tile'])]; lock = threading.Lock(); done = [0]; err = []
    mean_n = min(MEAN, nstep)
    def work(dev):
        try:
            if not SMOKE: cuda.select_device(dev)
            while True:
                with lock:
                    if not tiles: break
                    a, b = tiles.pop(0)
                Q = np.zeros((b - a, 8)); Q[:, 2] = P1[a:b]; Q[:, 3] = P2[a:b]; Q[:, 4] = PAR['twin_dtheta1']; Q[:, 6] = P1[a:b]; Q[:, 7] = P2[a:b]
                dQ = cuda.to_device(Q); dS = cuda.to_device(np.zeros(b - a)); dT = cuda.to_device(-np.ones((b - a, 3), np.int64)); k = 0
                while k < nstep:
                    c = min(nstep - k, PAR['chunk_steps']); advance[(b - a + 255) // 256, 256](dQ, dS, dT, k, c, h, PAR['cap'], mean_n); cuda.synchronize(); k += c
                    if k >= mean_n and k % (10 * PAR['chunk_steps']) == 0:
                        T = dT.copy_to_host()
                        if (T[:, 2] >= 0).all(): break                    # every strike of the tile has parted fully: nothing left to do
                dm[a:b] = dS.copy_to_host() / mean_n; ts[a:b] = dT.copy_to_host()
                with lock: done[0] += b - a; log(f'{tag}: {done[0]}/{n} strikes ({100 * done[0] / n:.0f} %), tile stopped at step {k} of {nstep}')
        except Exception as e: err.append(repr(e))
    th = [threading.Thread(target=work, args=(d,)) for d in range(NGPU)]
    for t in th: t.start()
    for t in th: t.join()
    if err: raise RuntimeError(err[0])
    return dm, ts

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
def cpu_run(P1, P2, nstep, h, dth, cap, mean_n, th0, th1, th2):
    dm = np.empty(P1.size); ts = -np.ones((P1.size, 3), np.int64)
    for i in prange(P1.size):
        q1 = 0.0; q2 = 0.0; p1 = P1[i]; p2 = P2[i]; r1 = dth; r2 = 0.0; s1 = P1[i]; s2 = P2[i]; acc = 0.0; t0 = -1; t1 = -1; t2 = -1
        for k in range(1, nstep + 1):
            if t2 >= 0 and k - 1 >= mean_n: break
            q1, q2, p1, p2 = rk4_c(q1, q2, p1, p2, h); r1, r2, s1, s2 = rk4_c(r1, r2, s1, s2, h)
            d = np.sqrt((q1 - r1) ** 2 + (q2 - r2) ** 2 + (p1 - s1) ** 2 + (p2 - s2) ** 2)
            if k <= mean_n: acc += min(d, cap)
            if t0 < 0 and d >= th0: t0 = k
            if t1 < 0 and d >= th1: t1 = k
            if t2 < 0 and d >= th2: t2 = k
        dm[i] = acc / mean_n; ts[i, 0] = t0; ts[i, 1] = t1; ts[i, 2] = t2
    return dm, ts

def grid(c1, c2, hw, hh, W, H):
    p1 = c1 + ((np.arange(W) + .5) / W - .5) * 2 * hw; p2 = c2 + (.5 - (np.arange(H) + .5) / H) * 2 * hh
    P1, P2 = np.meshgrid(p1, p2); return P1.ravel(), P2.ravel()
def bright(d): return np.clip(np.log(1000 * np.maximum(d, 1e-12)) / np.log(1000), 0, 1)
RES, TIM = {}, {'devices': NGPU, 'precision': 'float64'}
def save(name, dm, ts, W, H, meta, with_t=True):
    np.save(os.path.join(OUT, name + '_dmean.npy'), dm.reshape(H, W).astype(np.float32))
    r = dict(meta, W=W, H=H, chaotic_share_v05=float((bright(dm) > .5).mean()))
    if with_t:
        tsec = np.where(ts >= 0, ts * h, -1.0).astype(np.float32).reshape(H, W, 3); np.save(os.path.join(OUT, name + '_tstar.npy'), tsec)
        for j, th in enumerate(PAR['thresholds']):
            t = tsec[..., j]; ok = t >= 0
            r[f'thr{th:g}'] = dict(never_share=float((~ok).mean()), median_s=float(np.median(t[ok])) if ok.any() else None,
                                   parted_by_6_67s=float(((t >= 0) & (t <= 6.67)).mean()), parted_by_13_34s=float(((t >= 0) & (t <= 13.34)).mean()))
    RES[name] = r; json.dump(RES, open(os.path.join(OUT, 'results.json'), 'w'), indent=1); log(f'saved {name}: {json.dumps(r)[:400]}')

# ------------------------------------------------------------------ 1. check: GPU against processor, full watch, 1024 strikes
P1, P2 = grid(0, 0, PAR['P'] * PAR['aspect'], PAR['P'], 32, 32)
gpu_run(P1[:256], P2[:256], 200, 'compile')
t = time.time(); gd, gt = gpu_run(P1, P2, NSTEP, 'check'); tg = time.time() - t
t = time.time(); cd, ct = cpu_run(P1, P2, NSTEP, h, PAR['twin_dtheta1'], PAR['cap'], min(MEAN, NSTEP), TH0, TH1, TH2); tc = time.time() - t
TIM['check'] = dict(strikes=1024, max_abs_diff_dmean=float(np.abs(gd - cd).max()), tstar_identical_share=[float((gt[:, j] == ct[:, j]).mean()) for j in range(3)],
                    tstar_max_step_diff=[int(np.abs(gt[:, j] - ct[:, j]).max()) for j in range(3)], gpu_s=tg, cpu_s=tc)
log(f"check: {json.dumps(TIM['check'])}")

P1, P2 = grid(0, 0, PAR['P'] * PAR['aspect'], PAR['P'], 1024, 1024)
if not SMOKE:
    t = time.time(); gpu_run(P1, P2, 2000, 'speed'); dt = time.time() - t; SPEED = 1024 * 1024 * 2000 * 2 / dt
else: SPEED = 1e6
TIM['pendulum_steps_per_second'] = SPEED; log(f'speed: {SPEED:.4e} pendulum steps a second on {NGPU} GPU(s)')
def worst(W, H, n): return W * H * n * 2 / SPEED
def fits(sec): return (time.time() - T0) + sec < PAR['budget_s']

# ------------------------------------------------------------------ 2. V: the published map again (1280 x 720, 6.67 s), for the pixel check
W, H = PAR['check_px']; P1, P2 = grid(0, 0, PAR['P'] * PAR['aspect'], PAR['P'], W, H); t = time.time()
dm, ts = gpu_run(P1, P2, min(MEAN, NSTEP), 'V published map'); save('check1280', dm, ts, W, H, dict(centre=[0, 0], half=[PAR['P'] * PAR['aspect'], PAR['P']]), with_t=False)
TIM['V_s'] = time.time() - t

# ------------------------------------------------------------------ 3. A: the whole sheet with divergence times
W, H = PAR['sheet_px']; est = worst(W, H, NSTEP); log(f'A sheet {W}x{H}: worst case {est / 60:.1f} min')
while not fits(est) and W > 960: W, H = W // 2, H // 2; est = worst(W, H, NSTEP); log(f'A reduced to {W}x{H}')
t = time.time(); P1, P2 = grid(0, 0, PAR['P'] * PAR['aspect'], PAR['P'], W, H); dm, ts = gpu_run(P1, P2, NSTEP, 'A sheet')
save('sheet', dm, ts, W, H, dict(centre=[0, 0], half=[PAR['P'] * PAR['aspect'], PAR['P']])); TIM['A_s'] = time.time() - t

# ------------------------------------------------------------------ 4. Z: the six published zoom windows, with divergence times
W, H = PAR['zoom_px']
for lv, (cc, width) in enumerate(zip(PAR['zoom_centres'], PAR['zoom_widths'])):
    est = worst(W, H, NSTEP)
    if not fits(min(est, 0.75 * est) + 60): log(f'zoom {lv} skipped: would pass the time budget'); break
    hw, hh = width / 2, width / 2 * H / W; t = time.time(); P1, P2 = grid(cc[0], cc[1], hw, hh, W, H); dm, ts = gpu_run(P1, P2, NSTEP, f'Z{lv} width {width:g}')
    save(f'zoom{lv}', dm, ts, W, H, dict(centre=list(cc), half=[hw, hh])); TIM[f'Z{lv}_s'] = time.time() - t

# ------------------------------------------------------------------ 5. B: the eye
W, H = PAR['eye_px']; est = worst(W, H, NSTEP)
while not fits(0.6 * est + 60) and W > 960: W, H = W // 2, H // 2; est = worst(W, H, NSTEP)
if fits(0.6 * est + 60):
    t = time.time(); P1, P2 = grid(0, 0, PAR['eye_half'][0], PAR['eye_half'][1], W, H); dm, ts = gpu_run(P1, P2, NSTEP, 'B eye')
    save('eye', dm, ts, W, H, dict(centre=[0, 0], half=list(PAR['eye_half']))); TIM['B_s'] = time.time() - t
else: log('B skipped: no time left in the budget')
TIM['total_s'] = time.time() - T0; json.dump(TIM, open(os.path.join(OUT, 'timing.json'), 'w'), indent=1); log('done')
