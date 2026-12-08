# Fig. 13 (Phyein Usul): parameter sweeps of the parting-time maps on the GPU, for animations.
# For each frame (one pendulum shape) it computes, for every start of a grid, t* = the first time the twin (upper rod + 1e-4 rad) is 0.1
# away in the 4-D gap; RK4, float64, numba-CUDA, both GPUs. Two kinds of grid:
#   'kick'  : start hanging straight, momenta from spin/fold axes X, Y (energy K = X^2 + Y^2), window |X| <= R*16/9, |Y| <= R, R = sqrt(kfac E_top)
#   'angle' : start at rest, angles theta1 across, theta2 up, both in [-pi, pi]
# Machine: two uniform rods, m1 = 1 kg, l1 = 1 m, m2 = mu kg, l2 = lam m, g = 9.8 m/s^2:
#   A = m1 l1^2/3 + m2 l1^2, B = m2 l2^2/3, C = m2 l1 l2/2, U1 = g (m1 l1/2 + m2 l1), U2 = g m2 l2/2, E_top = 2 U1 + 2 U2.
# At mu = lam = 1 this is the published machine (A, B, C = 4/3, 1/3, 1/2; U1, U2 = 14.7, 4.9).
# Outputs: S_<sweep>_<kind>_<k>.npy float32 (H, W) t* in seconds (-1 = not within the watch), S_<sweep>.json (every frame's parameters,
# grids, timings, checks), progress.log, timing.json. A GPU-against-processor check on 256 starts of the first frame of each kind.
# Smoke test: FIG13_SMOKE=1 NUMBA_ENABLE_CUDASIM=1 FIG13_OUT=dir python3 kaggle_sweep.py
import os, sys, json, math, time, threading
import numpy as np
SMOKE = os.environ.get('FIG13_SMOKE') == '1'
OUT = os.environ.get('FIG13_OUT', '/kaggle/working'); os.makedirs(OUT, exist_ok=True)
SWEEP = 'lam48'                                   # the launcher sets this line
SWEEPS = {
    'lam48': dict(note='length ratio lam = l2/l1 from 1/4 to 4 (48 frames, log-spaced), equal masses', mu=[1.0] * 48,
                  lam=[float(x) for x in np.geomspace(0.25, 4.0, 48)], kinds=['kick', 'angle']),
    'mu48': dict(note='mass ratio mu = m2/m1 from 1/4 to 4 (48 frames, log-spaced), equal lengths', mu=[float(x) for x in np.geomspace(0.25, 4.0, 48)],
                 lam=[1.0] * 48, kinds=['kick', 'angle']),
}
# Task C (7 December 2026, run card notes/fig13/collection/films/runcard-curves.md): the shape changes along a curve s -> (mu(s), lam(s)).
SWEEPS['cdiag48'] = dict(note='curve: mu = lam = s, s from 1/4 to 4 (48 frames, log-spaced): the lower rod grows in length and mass together',
                         mu=[float(x) for x in np.geomspace(0.25, 4.0, 48)], lam=[float(x) for x in np.geomspace(0.25, 4.0, 48)], kinds=['kick'])
SWEEPS['canti48'] = dict(note='curve: mu = s, lam = 1/s, s from 1/4 to 4 (48 frames, log-spaced): a short heavy lower rod turns into a long light one',
                         mu=[float(x) for x in np.geomspace(0.25, 4.0, 48)], lam=[float(x) for x in 1.0 / np.geomspace(0.25, 4.0, 48)], kinds=['kick'])
# Shape grid (8 December 2026, thread "Fix the shape slider"; Numa: fill the (mu, lam) plane for the two-bar slider): 17 x 17 shapes,
# mu = 2^(i/4 - 2), lam = 2^(j/4 - 2), i, j = 0..16 (1/4 to 4 in factors of 2^(1/4)), kick maps 480 x 270 (a quarter of the pixels of the
# curves), the same watch (100 units = 31.9 s), step, twin and threshold as the four curves, so the 192 curve maps stay valid beside it.
# Order: the 81 shapes of the 9 x 9 sub-grid (even i, j) first, then the other 208, so a stop at the time budget still leaves an even grid.
# Every kick not parted within the watch keeps its final state (pendulum and twin, 8 float64) in S_grid17_state_KKK.npz, so a longer watch
# can continue from there instead of starting again.
_G17 = [(i, j) for i in range(0, 17, 2) for j in range(0, 17, 2)] + [(i, j) for i in range(17) for j in range(17) if i % 2 or j % 2]
SWEEPS['grid17'] = dict(note='grid: mu = 2^(i/4-2), lam = 2^(j/4-2), i, j = 0..16 (17 x 17 = 289 shapes, 9 x 9 sub-grid first), kick maps 480 x 270',
                        mu=[2.0 ** (i / 4 - 2) for i, j in _G17], lam=[2.0 ** (j / 4 - 2) for i, j in _G17], ij=_G17, kinds=['kick'], keep_state=True)
SWEEPS['one'] = dict(note='mu = lam = 1 exactly (the published machine), the frame the films start from', mu=[1.0], lam=[1.0], kinds=['kick', 'angle'])
RUN = dict(px_kick=[960, 540], px_angle=[720, 720], kfac=4.0, watch_units=100.0, h0=0.05 / 120, step_mult=2, thr=0.1, twin=1e-4, chunk=4000,
           budget_s=4.0 * 3600, check_n=256)
if SWEEP == 'grid17': RUN.update(px_kick=[480, 270], budget_s=5400.0)   # budget: the quota left after the eye run's worst case, with margin
if SMOKE: RUN.update(px_kick=[32, 18], px_angle=[24, 24], watch_units=6.0, chunk=500, check_n=16)
if SMOKE:
    for v in SWEEPS.values():
        st = 47 if len(v['mu']) == 48 else 100
        v['mu'] = v['mu'][::st]; v['lam'] = v['lam'][::st]
        if 'ij' in v: v['ij'] = v['ij'][::st]
G = 9.8; T0 = time.time()
def now(): return time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(time.time() + 3600)) + ' Berlin'
def log(m):
    line = f'[{now()} | {time.time() - T0:8.1f} s] {m}'; print(line, flush=True)
    with open(os.path.join(OUT, 'progress.log'), 'a') as f: f.write(line + '\n')
from numba import cuda, njit, prange
import numba
NGPU = 1 if SMOKE else len(cuda.gpus)

def machine(mu, lam):
    m1, l1, m2, l2 = 1.0, 1.0, mu, lam
    A = m1 * l1 ** 2 / 3 + m2 * l1 ** 2; B = m2 * l2 ** 2 / 3; C = m2 * l1 * l2 / 2; U1 = G * (m1 * l1 / 2 + m2 * l1); U2 = G * m2 * l2 / 2
    return dict(A=A, B=B, C=C, U1=U1, U2=U2, E_top=2 * U1 + 2 * U2)

def grid(kind, P):
    if kind == 'angle':
        W, H = RUN['px_angle']; t1 = -math.pi + (np.arange(W) + .5) / W * 2 * math.pi; t2 = math.pi - (np.arange(H) + .5) / H * 2 * math.pi
        T1, T2 = np.meshgrid(t1, t2); z = np.zeros(T1.size)
        return T1.ravel(), T2.ravel(), z, z.copy(), dict(theta1=[-math.pi, math.pi], theta2=[-math.pi, math.pi], px=[W, H])
    W, H = RUN['px_kick']; A, B, C = P['A'], P['B'], P['C']; Is = A + B + 2 * C; muf = (A * B - C * C) / Is; R = math.sqrt(RUN['kfac'] * P['E_top'])
    X = (np.arange(W) + .5) / W * 2 - 1; X = X * R * 16 / 9; Y = R - (np.arange(H) + .5) / H * 2 * R; GX, GY = np.meshgrid(X, Y)
    # X = (p1 + p2)/sqrt(2 Is), Y = sqrt(muf/2) (w2 - w1), w = M0^-1 p at theta = 0  ->  solve the 2 x 2 linear system for p
    det = A * B - C * C; Mi = np.array([[B, -C], [-C, A]]) / det; row = Mi[1] - Mi[0]
    L = np.array([[1.0, 1.0], [row[0], row[1]]]); rhs = np.stack([GX.ravel() * math.sqrt(2 * Is), GY.ravel() * math.sqrt(2 / muf)])
    p = np.linalg.solve(L, rhs); z = np.zeros(GX.size)
    return z, z.copy(), p[0], p[1], dict(X=[-R * 16 / 9, R * 16 / 9], Y=[-R, R], R=R, px=[W, H], axes='spin X = (p1+p2)/sqrt(2 Is), fold Y = sqrt(mu_f/2)(w2-w1); K = X^2 + Y^2 (J)')

@cuda.jit(device=True, inline=True)
def deriv(a, b, p, q, A, B, C, U1, U2):
    d = a - b; c = math.cos(d); sn = math.sin(d); det = A * B - C * C * c * c
    w1 = (B * p - C * c * q) / det; w2 = (A * q - C * c * p) / det; e = C * w1 * w2 * sn
    return w1, w2, -e - U1 * math.sin(a), e - U2 * math.sin(b)

@cuda.jit(device=True, inline=True)
def rk4(a, b, p, q, h, A, B, C, U1, U2):
    k1a, k1b, k1p, k1q = deriv(a, b, p, q, A, B, C, U1, U2)
    k2a, k2b, k2p, k2q = deriv(a + .5 * h * k1a, b + .5 * h * k1b, p + .5 * h * k1p, q + .5 * h * k1q, A, B, C, U1, U2)
    k3a, k3b, k3p, k3q = deriv(a + .5 * h * k2a, b + .5 * h * k2b, p + .5 * h * k2p, q + .5 * h * k2q, A, B, C, U1, U2)
    k4a, k4b, k4p, k4q = deriv(a + h * k3a, b + h * k3b, p + h * k3p, q + h * k3q, A, B, C, U1, U2)
    return (a + h / 6 * (k1a + 2 * k2a + 2 * k3a + k4a), b + h / 6 * (k1b + 2 * k2b + 2 * k3b + k4b),
            p + h / 6 * (k1p + 2 * k2p + 2 * k3p + k4p), q + h / 6 * (k1q + 2 * k2q + 2 * k3q + k4q))

@cuda.jit
def advance(Q, TS, k0, nsteps, h, thr2, A, B, C, U1, U2):
    i = cuda.grid(1)
    if i >= Q.shape[0] or TS[i] >= 0: return
    a = Q[i, 0]; b = Q[i, 1]; p = Q[i, 2]; q = Q[i, 3]; a2 = Q[i, 4]; b2 = Q[i, 5]; p2 = Q[i, 6]; q2 = Q[i, 7]
    for k in range(1, nsteps + 1):
        a, b, p, q = rk4(a, b, p, q, h, A, B, C, U1, U2); a2, b2, p2, q2 = rk4(a2, b2, p2, q2, h, A, B, C, U1, U2)
        if (a2 - a) ** 2 + (b2 - b) ** 2 + (p2 - p) ** 2 + (q2 - q) ** 2 >= thr2: TS[i] = k0 + k; break
    Q[i, 0] = a; Q[i, 1] = b; Q[i, 2] = p; Q[i, 3] = q; Q[i, 4] = a2; Q[i, 5] = b2; Q[i, 6] = p2; Q[i, 7] = q2

def gpu_frame(T1, T2, P1, P2, P, nstep, h, state=False):
    n = T1.size; Q = np.zeros((n, 8)); Q[:, 0] = T1; Q[:, 1] = T2; Q[:, 2] = P1; Q[:, 3] = P2; Q[:, 4] = T1 + RUN['twin']; Q[:, 5] = T2; Q[:, 6] = P1; Q[:, 7] = P2
    TS = np.full(n, -1, np.int64); idx = np.arange(n); dQ = cuda.to_device(Q); dT = cuda.to_device(TS); k = 0
    while k < nstep:
        m = min(RUN['chunk'], nstep - k)
        advance[(idx.size + 255) // 256, 256](dQ, dT, k, m, h, RUN['thr'] ** 2, P['A'], P['B'], P['C'], P['U1'], P['U2']); cuda.synchronize(); k += m
        ts = dT.copy_to_host(); act = ts < 0
        if not act.any(): TS[idx] = ts; idx = idx[:0]; break
        if act.mean() < 0.6:                                           # take finished starts off the GPU
            TS[idx[~act]] = ts[~act]; keep = np.flatnonzero(act); Qh = dQ.copy_to_host()[keep]; idx = idx[keep]
            dQ = cuda.to_device(Qh); dT = cuda.to_device(np.full(keep.size, -1, np.int64))
    else:
        TS[idx] = dT.copy_to_host()
    if not state: return TS
    Qe = dQ.copy_to_host() if idx.size else np.zeros((0, 8)); left = TS[idx] < 0 if idx.size else np.zeros(0, bool)
    return TS, idx[left].astype(np.int32), Qe[:idx.size][left]

@njit(parallel=True)
def cpu_frame(T1, T2, P1, P2, nstep, h, thr2, A, B, C, U1, U2, twin):
    n = T1.size; TS = -np.ones(n, np.int64)
    for i in prange(n):
        a = T1[i]; b = T2[i]; p = P1[i]; q = P2[i]; a2 = a + twin; b2 = b; p2 = p; q2 = q
        for k in range(1, nstep + 1):
            for w in range(2):
                x0 = a if w == 0 else a2; y0 = b if w == 0 else b2; u0 = p if w == 0 else p2; v0 = q if w == 0 else q2
                ka = np.empty(4); kb = np.empty(4); kp = np.empty(4); kq = np.empty(4)
                for st in range(4):
                    if st == 0: x, y, u, v = x0, y0, u0, v0
                    else:
                        fr = 0.5 if st < 3 else 1.0
                        x = x0 + fr * h * ka[st - 1]; y = y0 + fr * h * kb[st - 1]; u = u0 + fr * h * kp[st - 1]; v = v0 + fr * h * kq[st - 1]
                    d = x - y; c = math.cos(d); sn = math.sin(d); det = A * B - C * C * c * c
                    w1 = (B * u - C * c * v) / det; w2 = (A * v - C * c * u) / det; e = C * w1 * w2 * sn
                    ka[st] = w1; kb[st] = w2; kp[st] = -e - U1 * math.sin(x); kq[st] = e - U2 * math.sin(y)
                x1 = x0 + h / 6 * (ka[0] + 2 * ka[1] + 2 * ka[2] + ka[3]); y1 = y0 + h / 6 * (kb[0] + 2 * kb[1] + 2 * kb[2] + kb[3])
                u1 = u0 + h / 6 * (kp[0] + 2 * kp[1] + 2 * kp[2] + kp[3]); v1 = v0 + h / 6 * (kq[0] + 2 * kq[1] + 2 * kq[2] + kq[3])
                if w == 0: a, b, p, q = x1, y1, u1, v1
                else: a2, b2, p2, q2 = x1, y1, u1, v1
            if (a2 - a) ** 2 + (b2 - b) ** 2 + (p2 - p) ** 2 + (q2 - q) ** 2 >= thr2: TS[i] = k; break
    return TS

def main():
    sw = SWEEPS[SWEEP]; h = RUN['h0'] * RUN['step_mult']; nstep = int(math.ceil(RUN['watch_units'] * math.sqrt(1 / G) / h))
    log(f'sweep {SWEEP}: {sw["note"]}; {NGPU} GPU(s); watch {RUN["watch_units"]:g} units = {nstep} steps of {h:.6e} s')
    for i in range(NGPU if not SMOKE else 1):
        try: log(f'GPU {i}: {cuda.gpus[i].name}')
        except Exception: pass
    jobs = [(k, kind) for kind in sw['kinds'] for k in range(len(sw['lam']))]; meta = dict(sweep=SWEEP, note=sw['note'], RUN=RUN, g=G, frames=[], checks={})
    lock = threading.Lock(); err = []
    # GPU against processor, first frame of each kind
    for kind in sw['kinds']:
        P = machine(sw['mu'][0], sw['lam'][0]); T1, T2, P1, P2, gm = grid(kind, P); rng = np.random.default_rng(3); sel = rng.choice(T1.size, RUN['check_n'], replace=False)
        if not SMOKE: cuda.select_device(0)
        tg = gpu_frame(T1[sel], T2[sel], P1[sel], P2[sel], P, nstep, h)
        tc = cpu_frame(T1[sel], T2[sel], P1[sel], P2[sel], nstep, h, RUN['thr'] ** 2, P['A'], P['B'], P['C'], P['U1'], P['U2'], RUN['twin'])
        meta['checks'][kind] = dict(starts=int(sel.size), identical=float((tg == tc).mean()), max_step_diff=int(np.abs(tg - tc).max()), parted=float((tc >= 0).mean()))
        log(f'check {kind}: {json.dumps(meta["checks"][kind])}')
    def worker(dev):
        try:
            if not SMOKE: cuda.select_device(dev)
            while True:
                with lock:
                    if not jobs: return
                    if time.time() - T0 > RUN['budget_s']: log('time budget reached; stopping'); jobs.clear(); return
                    k, kind = jobs.pop(0)
                P = machine(sw['mu'][k], sw['lam'][k]); T1, T2, P1, P2, gm = grid(kind, P); t = time.time()
                if sw.get('keep_state'):
                    TS, sidx, sQ = gpu_frame(T1, T2, P1, P2, P, nstep, h, state=True)
                    np.savez(os.path.join(OUT, f'S_{SWEEP}_state_{k:03d}.npz'), idx=sidx, Q=sQ, steps=np.int64(nstep), h=np.float64(h))
                else: TS = gpu_frame(T1, T2, P1, P2, P, nstep, h)
                W, H = gm['px']
                tstar = np.where(TS >= 0, TS * h, -1.0).astype(np.float32).reshape(H, W); name = f'S_{SWEEP}_{kind}_{k:03d}.npy' if 'ij' in sw else f'S_{SWEEP}_{kind}_{k:02d}.npy'
                np.save(os.path.join(OUT, name), tstar)
                rec = dict(file=name, kind=kind, k=k, mu=sw['mu'][k], lam=sw['lam'][k], **({'ij': sw['ij'][k]} if 'ij' in sw else {}), **P, grid=gm, parted=float((TS >= 0).mean()), seconds=time.time() - t, gpu=dev)
                with lock:
                    meta['frames'].append(rec); json.dump(meta, open(os.path.join(OUT, f'S_{SWEEP}.json'), 'w'), indent=1)
                log(f'{name}: mu {rec["mu"]:.4f} lam {rec["lam"]:.4f}, parted {rec["parted"]:.4f}, {rec["seconds"]:.0f} s on GPU {dev}')
        except Exception:
            import traceback; err.append(traceback.format_exc()); log(err[-1])
    th = [threading.Thread(target=worker, args=(d,)) for d in range(NGPU)]
    for t in th: t.start()
    for t in th: t.join()
    meta['frames'].sort(key=lambda r: (r['kind'], r['k'])); meta['total_s'] = time.time() - T0
    json.dump(meta, open(os.path.join(OUT, f'S_{SWEEP}.json'), 'w'), indent=1)
    json.dump(dict(devices=NGPU, total_s=meta['total_s'], frames=len(meta['frames'])), open(os.path.join(OUT, 'timing.json'), 'w'))
    if err: raise SystemExit('a worker failed')
    log(f'done: {len(meta["frames"])} frames')
main()
