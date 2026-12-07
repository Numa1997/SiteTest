# Fig. 13, big-space plots session (5 December 2026): kicks on whole energy rings, on the processor (numba, all cores). CPU preview of the
# 3-D energy stack ("the Christmas trees"), brief section 3.
#
# Physics: identical to tools/fig13/kaggle_fractal_deep.py (two equal uniform rods, m = 1 kg, l = 1 m, g = 9.8 m/s^2, absolute angles from
# the downward vertical; RK4 in float64 at step 2h = 2 x 0.05/120 s; twin theta1 + 1e-4 rad; 4-D gap sqrt(dth1^2 + dth2^2 + dp1^2 + dp2^2)).
# Starts: kicks (theta1 = theta2 = 0) on rings of kinetic energy E, at spin/fold angle phi:
#   X = sqrt(E) cos(phi), Y = sqrt(E) sin(phi);  p1 = (11 X - sqrt7 Y)/(4 sqrt3),  p2 = (5 X + sqrt7 Y)/(4 sqrt3);  K(p) = X^2 + Y^2 = E.
# Grid: ring i has E_i = i * dE (i = 0 ... nE-1); angle j has phi_j = 2 pi j / nphi. Array index [i, j].
# Stored per start: tsteps[c] = first step at which the gap reached threshold c (-1 = not within the watch), t* = tsteps * step;
#                   gapmax[k] = the largest gap up to checkpoint k.
# Two passes (the tail method of runs t1 and t2):
#   pass A: every start to 300 units (95.8 s);
#   pass B: the starts not parted at 300 units that have a parted start within 8 grid points (Chebyshev distance in (i, j), j periodic),
#           continued from their stored state at 300 units on to 3000 units (958 s). Continuing is bit-identical to a fresh start.
#   python3 rings_cpu.py time            measure the speed on a few rings
#   python3 rings_cpu.py A  OUTDIR dE nE nphi
#   python3 rings_cpu.py W  OUTDIR E0 E1 nE phi0 phi1 nphi     a window of the stack (cell centres; phi in degrees), pass A
#   python3 rings_cpu.py B  OUTDIR       (reads pass A from OUTDIR)
import sys, os, json, math, time
import numpy as np
from numba import njit, prange
from datetime import datetime, timezone, timedelta

m, l, g = 1.0, 1.0, 9.8
a_ = l / 2; I_ = m * l ** 2 / 12
A = m * a_ ** 2 + I_ + m * l ** 2; B = m * a_ ** 2 + I_; C = m * l * a_      # 4/3, 1/3, 1/2 (computed exactly as the GPU kernel does)
U1 = g * (m * a_ + m * l); U2 = g * m * a_                                    # 14.700000000000001, 4.9
H0 = 0.05 / 120; STEP = 2 * H0; UNIT = math.sqrt(l / g); DTH = 1e-4
THR = np.array([0.01, 0.1]); THR2 = THR ** 2
BERLIN = timezone(timedelta(hours=1))
def now(): return f'{datetime.now(BERLIN):%Y-%m-%d %H:%M:%S}'
def nsteps(units): return int(math.ceil(units * UNIT / STEP))

@njit(inline='always')
def deriv(q1, q2, p1, p2):
    d = q1 - q2; cs = np.cos(d); sn = np.sin(d); det = A * B - C * C * cs * cs
    w1 = (B * p1 - C * cs * p2) / det; w2 = (A * p2 - C * cs * p1) / det; e = C * w1 * w2 * sn
    return w1, w2, -e - U1 * np.sin(q1), e - U2 * np.sin(q2)

@njit(inline='always')
def rk4(q1, q2, p1, p2, h):
    a1, a2, a3, a4 = deriv(q1, q2, p1, p2)
    b1, b2, b3, b4 = deriv(q1 + .5 * h * a1, q2 + .5 * h * a2, p1 + .5 * h * a3, p2 + .5 * h * a4)
    c1, c2, c3, c4 = deriv(q1 + .5 * h * b1, q2 + .5 * h * b2, p1 + .5 * h * b3, p2 + .5 * h * b4)
    d1, d2, d3, d4 = deriv(q1 + h * c1, q2 + h * c2, p1 + h * c3, p2 + h * c4)
    return (q1 + h / 6 * (a1 + 2 * b1 + 2 * c1 + d1), q2 + h / 6 * (a2 + 2 * b2 + 2 * c2 + d2),
            p1 + h / 6 * (a3 + 2 * b3 + 2 * c3 + d3), p2 + h / 6 * (a4 + 2 * b4 + 2 * c4 + d4))

@njit(parallel=True)
def run(Q, TS, GX, GM, k0, k1, h, thr2, cps):
    """Advance every start of Q (n, 8: pendulum and twin) from step k0 to step k1, unless it has passed the last threshold.
    TS (n, K) first-passage steps, GX (n,) largest squared gap so far, GM (n, len(cps)) largest gap at each checkpoint step in cps."""
    n = Q.shape[0]; K = thr2.size; Cn = cps.size
    for i in prange(n):
        if TS[i, K - 1] >= 0: continue
        lev = 0
        for c in range(K):
            if TS[i, c] >= 0: lev = c + 1
        q1 = Q[i, 0]; q2 = Q[i, 1]; p1 = Q[i, 2]; p2 = Q[i, 3]; r1 = Q[i, 4]; r2 = Q[i, 5]; s1 = Q[i, 6]; s2 = Q[i, 7]; gx = GX[i]
        k = k0
        while k < k1:
            q1, q2, p1, p2 = rk4(q1, q2, p1, p2, h); r1, r2, s1, s2 = rk4(r1, r2, s1, s2, h); k += 1
            g2 = (q1 - r1) ** 2 + (q2 - r2) ** 2 + (p1 - s1) ** 2 + (p2 - s2) ** 2
            if g2 > gx: gx = g2
            while lev < K and g2 >= thr2[lev]:
                TS[i, lev] = k; lev += 1
            for c in range(Cn):
                if k == cps[c]: GM[i, c] = math.sqrt(gx)
            if lev == K: break
        for c in range(Cn):                                     # checkpoints after the stop (or not reached in this call) keep the last gap
            if cps[c] > k: GM[i, c] = math.sqrt(gx)
        Q[i, 0] = q1; Q[i, 1] = q2; Q[i, 2] = p1; Q[i, 3] = p2; Q[i, 4] = r1; Q[i, 5] = r2; Q[i, 6] = s1; Q[i, 7] = s2; GX[i] = gx

def kicks(E, phi):
    X = np.sqrt(E) * np.cos(phi); Y = np.sqrt(E) * np.sin(phi)
    p1 = (11 * X - math.sqrt(7) * Y) / (4 * math.sqrt(3)); p2 = (5 * X + math.sqrt(7) * Y) / (4 * math.sqrt(3))
    return p1, p2
def Kenergy(p1, p2): return (6 / 7) * p1 ** 2 - (18 / 7) * p1 * p2 + (24 / 7) * p2 ** 2
def startQ(p1, p2):
    Q = np.zeros((p1.size, 8)); Q[:, 2] = p1; Q[:, 3] = p2; Q[:, 4] = DTH; Q[:, 6] = p1; Q[:, 7] = p2; return Q

def run_chunked(Q, TS, GX, GM, k0, k1, cps, log, tag, chunk=4096):
    """Same as run(), in chunks of starts so progress can be logged."""
    n = Q.shape[0]; t0 = time.time()
    for a in range(0, n, chunk):
        b = min(n, a + chunk); q = Q[a:b].copy(); ts = TS[a:b].copy(); gx = GX[a:b].copy(); gm = GM[a:b].copy()
        run(q, ts, gx, gm, k0, k1, STEP, THR2, cps); Q[a:b] = q; TS[a:b] = ts; GX[a:b] = gx; GM[a:b] = gm
        log(f'{tag}: {b}/{n} starts ({100 * b / n:.1f} %) after {time.time() - t0:.0f} s')

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'time':
        cps = np.array([nsteps(u) for u in (10, 30, 100, 300)], np.int64); run(startQ(np.zeros(4) + 1, np.zeros(4)), -np.ones((4, 2), np.int32), np.zeros(4), np.zeros((4, 4), np.float32), 0, 10, STEP, THR2, cps)
        for E in (5.0, 20.0, 60.0, 120.0, 200.0):
            phi = 2 * np.pi * np.arange(64) / 64; p1, p2 = kicks(np.full(64, E), phi); Q = startQ(p1, p2)
            TS = -np.ones((64, 2), np.int32); GX = np.zeros(64); GM = np.zeros((64, 4), np.float32); k1 = nsteps(100)
            t = time.time(); run(Q, TS, GX, GM, 0, k1, STEP, THR2, cps); dt = time.time() - t
            stepped = np.where(TS[:, 1] >= 0, TS[:, 1], k1).sum() * 2
            print(f'E {E:5.0f} J: 64 starts to 100 units in {dt:.2f} s; {stepped / dt:.3e} pendulum steps a second; parted {np.mean(TS[:, 1] >= 0):.2f}', flush=True)
        sys.exit()
    OUTD = sys.argv[2]; os.makedirs(OUTD, exist_ok=True); LOG = open(os.path.join(OUTD, 'progress.log'), 'a')
    def log(s):
        line = f'[{now()} Berlin] {s}'; print(line, flush=True); LOG.write(line + '\n'); LOG.flush()
    if mode in ('A', 'W'):
        if mode == 'A':
            dE = float(sys.argv[3]); nE = int(sys.argv[4]); nphi = int(sys.argv[5]); E = dE * np.arange(nE); phi = 2 * np.pi * np.arange(nphi) / nphi
        else:                                                      # a window of the stack: cell centres, E0 ... E1 (J) and phi0 ... phi1 (degrees)
            E0, E1 = float(sys.argv[3]), float(sys.argv[4]); nE = int(sys.argv[5]); f0, f1 = float(sys.argv[6]), float(sys.argv[7]); nphi = int(sys.argv[8])
            dE = (E1 - E0) / nE; E = E0 + (np.arange(nE) + .5) * dE; phi = np.radians(f0 + (np.arange(nphi) + .5) * (f1 - f0) / nphi)
        EE, PP = np.meshgrid(E, phi, indexing='ij')
        p1, p2 = kicks(EE.ravel(), PP.ravel()); err = np.abs(Kenergy(p1, p2) - EE.ravel()); rel = err / np.maximum(EE.ravel(), 1)
        log(f'pass A: {nE} rings x {nphi} angles, E {E[0]} ... {E[-1]} J; check K(p) = E: largest |K - E| = {err.max():.3e} J, relative {rel.max():.3e}')
        assert rel.max() < 1e-12
        n = p1.size; order = np.random.default_rng(13).permutation(n)          # shuffled so every core gets a fair share of slow starts
        cpsU = [10, 30, 100, 300]; cps = np.array([nsteps(u) for u in cpsU], np.int64)
        Q = startQ(p1[order], p2[order]); TS = -np.ones((n, 2), np.int32); GX = np.zeros(n); GM = np.zeros((n, 4), np.float32)
        t0 = time.time(); run_chunked(Q, TS, GX, GM, 0, cps[-1], cps, log, 'pass A'); secs = time.time() - t0
        inv = np.empty(n, np.int64); inv[order] = np.arange(n)
        TS = TS[inv].reshape(nE, nphi, 2); GM = GM[inv].reshape(nE, nphi, 4); Q = Q[inv]; GX = GX[inv]
        np.save(os.path.join(OUTD, 'A_tsteps.npy'), TS); np.save(os.path.join(OUTD, 'A_gapmax.npy'), GM)
        np.save(os.path.join(OUTD, 'A_state.npy'), Q.reshape(nE, nphi, 8)); np.save(os.path.join(OUTD, 'A_gx.npy'), GX.reshape(nE, nphi))
        np.save(os.path.join(OUTD, 'E.npy'), E); np.save(os.path.join(OUTD, 'phi.npy'), phi)
        meta = dict(pass_='A', periodic_phi=(mode == 'A'), nE=nE, nphi=nphi, dE_J=dE, E_min_J=float(E[0]), phi_deg=[float(np.degrees(phi[0])), float(np.degrees(phi[-1]))], E_max_J=float(E[-1]), step_s=STEP, watch_units=300, watch_steps=int(cps[-1]),
                    watch_s=float(cps[-1] * STEP), thresholds=THR.tolist(), checkpoints_units=cpsU, checkpoints_steps=cps.tolist(),
                    check_K_equals_E_max_abs_J=float(err.max()), check_K_equals_E_max_rel=float(rel.max()), run_s=secs, end_berlin=now(),
                    parted_share_gap01=float((TS[..., 1] >= 0).mean()), physics=dict(m=m, l=l, g=g, A=A, B=B, C=C, U1=U1, U2=U2, twin_dtheta1=DTH),
                    files=['A_tsteps.npy (nE, nphi, 2) int32', 'A_gapmax.npy (nE, nphi, 4) float32', 'A_state.npy (nE, nphi, 8)', 'A_gx.npy', 'E.npy', 'phi.npy'])
        json.dump(meta, open(os.path.join(OUTD, 'A.json'), 'w'), indent=1); log(f'pass A done in {secs:.0f} s; parted within 300 units: {meta["parted_share_gap01"]:.4f}')
    if mode == 'B':
        TS = np.load(os.path.join(OUTD, 'A_tsteps.npy')); Q = np.load(os.path.join(OUTD, 'A_state.npy')); GXa = np.load(os.path.join(OUTD, 'A_gx.npy'))
        nE, nphi = TS.shape[:2]; parted = TS[..., 1] >= 0; R = 8
        near = np.zeros_like(parted)                                             # a parted start within 8 grid points, phi periodic
        per = json.load(open(os.path.join(OUTD, 'A.json'))).get('periodic_phi', True)       # a window is not periodic in phi: pad it instead of wrapping
        pad = np.zeros((nE + 2 * R, nphi + 2 * R), bool); pad[R:R + nE, R:R + nphi] = parted
        if per: pad[R:R + nE, :R] = parted[:, -R:]; pad[R:R + nE, R + nphi:] = parted[:, :R]
        for di in range(-R, R + 1):
            for dj in range(-R, R + 1): near |= pad[R + di:R + di + nE, R + dj:R + dj + nphi]
        sel = (~parted) & near; idx = np.flatnonzero(sel.ravel()); n = idx.size
        k0 = nsteps(300); k1 = nsteps(3000); cpsU = [1000, 3000]; cps = np.array([nsteps(u) for u in cpsU], np.int64)
        log(f'pass B: {n} starts not parted at 300 units with a parted start within {R} grid points (of {(~parted).sum()} not parted); to 3000 units')
        order = np.random.default_rng(14).permutation(n); ii = idx[order]
        q = Q.reshape(-1, 8)[ii].copy(); ts = TS.reshape(-1, 2)[ii].copy(); gx = GXa.ravel()[ii].copy(); gm = np.zeros((n, 2), np.float32)
        t0 = time.time(); run_chunked(q, ts, gx, gm, k0, k1, cps, log, 'pass B', chunk=1024); secs = time.time() - t0
        TSB = TS.copy().reshape(-1, 2); TSB[ii] = ts; TSB = TSB.reshape(nE, nphi, 2)
        GMB = np.full((nE * nphi, 2), np.nan, np.float32); GMB[ii] = gm
        np.save(os.path.join(OUTD, 'B_tsteps.npy'), TSB); np.save(os.path.join(OUTD, 'B_gapmax.npy'), GMB.reshape(nE, nphi, 2))
        np.save(os.path.join(OUTD, 'B_mask.npy'), sel)
        # merged t* in seconds: -1 = not parted within the watch of that start (958 s for tail starts, 95.8 s for the rest)
        t = np.where(TSB[..., 1] >= 0, TSB[..., 1] * STEP, -1.0).astype(np.float32); np.save(os.path.join(OUTD, 'tstar_s.npy'), t)
        watch = np.where(sel, nsteps(3000) * STEP, nsteps(300) * STEP).astype(np.float32); np.save(os.path.join(OUTD, 'watch_s.npy'), watch)
        meta = dict(pass_='B', tail_starts=int(n), neighbourhood_grid_points=R, watch_units=3000, watch_steps=int(k1), watch_s=float(k1 * STEP),
                    checkpoints_units=cpsU, run_s=secs, end_berlin=now(), parted_in_tail=int((ts[:, 1] >= 0).sum()),
                    files=['B_tsteps.npy (nE, nphi, 2) int32 merged', 'B_gapmax.npy (nE, nphi, 2) float32 (NaN off the tail)', 'B_mask.npy',
                           'tstar_s.npy (nE, nphi) float32 merged t* in s, -1 not parted within its watch', 'watch_s.npy (nE, nphi) the watch of each start'])
        json.dump(meta, open(os.path.join(OUTD, 'B.json'), 'w'), indent=1); log(f'pass B done in {secs:.0f} s; parted in the tail: {meta["parted_in_tail"]} of {n}')
