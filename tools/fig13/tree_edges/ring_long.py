# Fig. 13 tree edges: LONG watches of one energy ring, in chunks, with the full state saved after every chunk, so a run can be
# continued later instead of restarted (Numa, 7 Dec 2026: "save the runs").
# Same physics and parting test as r1 / ring_cpu.py: equal rods 1 kg 1 m, g 9.8; kick (0,0,p1,p2); twin theta1 + 1e-4; gap over
# (q1, q2, p1, p2), thresholds 0.01 and 0.1 (absolute, as r1). Watch in SECONDS. Every start is followed (tail_all).
# Step: 0.05/120 s (half of r1's) up to 600 J, times sqrt(600/E) above.
# Usage: python3 ring_long.py E_J nphi chunk_s n_chunks OUTDIR      (re-running the same command continues from the last chunk)
# OUTDIR/chunk_XXX.npz: state (n, 8) after the chunk, ts (n, 2) global step of reaching 0.01 / 0.1 (-1 never), drift, t_end_s.
# OUTDIR/progress.jsonl: one line per chunk: time, share parted at 0.1 so far, energy drift.
import sys, os, glob, math, time, json
os.environ['TZ'] = 'Europe/Berlin'; time.tzset()
import numpy as np
from numba import njit, prange
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ring_cpu import rk4, energy

@njit(parallel=True)
def advance(S, TS, k0, nsteps, h, thr2):
    n = S.shape[0]; K = thr2.size
    for i in prange(n):
        if TS[i, K - 1] >= 0: continue
        q1, q2, p1, p2, r1, r2, s1, s2 = S[i, 0], S[i, 1], S[i, 2], S[i, 3], S[i, 4], S[i, 5], S[i, 6], S[i, 7]
        lev = 0
        while lev < K and TS[i, lev] >= 0: lev += 1
        for k in range(k0 + 1, k0 + nsteps + 1):
            q1, q2, p1, p2 = rk4(q1, q2, p1, p2, h); r1, r2, s1, s2 = rk4(r1, r2, s1, s2, h)
            g2 = (q1 - r1) ** 2 + (q2 - r2) ** 2 + (p1 - s1) ** 2 + (p2 - s2) ** 2
            while lev < K and g2 >= thr2[lev]:
                TS[i, lev] = k; lev += 1
            if lev == K: break
        S[i, 0], S[i, 1], S[i, 2], S[i, 3], S[i, 4], S[i, 5], S[i, 6], S[i, 7] = q1, q2, p1, p2, r1, r2, s1, s2

@njit(parallel=True)
def drifts(S, E0):
    out = np.zeros(S.shape[0])
    for i in prange(S.shape[0]): out[i] = abs(energy(S[i, 0], S[i, 1], S[i, 2], S[i, 3]) - E0[i]) / E0[i]
    return out

E = float(sys.argv[1]); nphi = int(sys.argv[2]); chunk_s = float(sys.argv[3]); nchunks = int(sys.argv[4]); O = sys.argv[5]
os.makedirs(O, exist_ok=True)
h = 0.05 / 120 * (math.sqrt(600 / E) if E > 600 else 1.0); nst = int(round(chunk_s / h))
phi = 2 * np.pi * np.arange(nphi) / nphi; X = math.sqrt(E) * np.cos(phi); Y = math.sqrt(E) * np.sin(phi)
P1 = (11 * X - math.sqrt(7) * Y) / (4 * math.sqrt(3)); P2 = (5 * X + math.sqrt(7) * Y) / (4 * math.sqrt(3))
E0 = np.array([energy(0.0, 0.0, a, b) for a, b in zip(P1, P2)])
done = sorted(f for f in glob.glob(f'{O}/chunk_*.npz') if not f.endswith('_ts.npz'))
if done:
    z = np.load(done[-1]); S = z['state'].copy(); TS = z['ts'].copy(); c0 = int(z['chunk']) + 1
else:
    S = np.zeros((nphi, 8)); S[:, 2] = P1; S[:, 3] = P2; S[:, 4] = 1e-4; S[:, 6] = P1; S[:, 7] = P2; TS = -np.ones((nphi, 2), np.int64); c0 = 0
    json.dump(dict(E=E, nphi=nphi, h_s=h, chunk_s=chunk_s, steps_per_chunk=nst, thresholds=[0.01, 0.1], twin_dtheta1=1e-4,
                   note='phi_j = 2 pi j / nphi; kick X = sqrt(E) cos phi, Y = sqrt(E) sin phi; t* = ts * h_s'), open(f'{O}/params.json', 'w'), indent=1)
thr2 = np.array([0.01, 0.1]) ** 2
for c in range(c0, nchunks):
    t = time.time(); advance(S, TS, c * nst, nst, h, thr2); dr = drifts(S, E0)
    np.savez(f'{O}/chunk_{c:03d}.npz', state=S, ts=TS, drift=dr, chunk=c, t_end_s=(c + 1) * nst * h, h=h, E=E, phi=phi)
    for old in sorted(f for f in glob.glob(f'{O}/chunk_*.npz') if not f.endswith('_ts.npz'))[:-1]:
        z = np.load(old); np.savez(old.replace('.npz', '_ts.npz'), ts=z['ts'], t_end_s=z['t_end_s']); os.remove(old)   # keep only the last full state
    pt = TS[:, 1] >= 0
    line = dict(E=E, chunk=c, t_end_s=round((c + 1) * nst * h, 1), parted=int(pt.sum()), share=float(pt.mean()),
                drift_median=float(np.median(dr)), drift_max=float(dr.max()), seconds=round(time.time() - t, 1), at=time.strftime('%H:%M:%S Berlin', time.localtime(time.time())))
    open(f'{O}/progress.jsonl', 'a').write(json.dumps(line) + '\n'); print(json.dumps(line), flush=True)
