# Fig. 13 tree edges: largest Lyapunov exponent of each kick in a window of a ring (Benettin's method, numba, float64).
# Same machine and scaling as window_cpu.py: step h*sqrt(600/E) (h = 0.05/120 s), watch 3000*sqrt(600/E) units (same number of turns
# as 958 s at 600 J), momentum part of the distance divided by s = sqrt(E/600).
# Angles are wrapped near zero at every renormalisation (without it, angles of 20 000 rad lose the digits of a 1e-8 difference
# and regular motions show a false exponent: measured 7 Dec 2026, notes/fig13/tree-edges/derivation.md section 9).
# A twin starts d0 = 1e-8 away (upper rod turned); every K steps the distance d is measured, log(d/d0) is added up and the twin is
# pulled back along the same direction to d0. lambda(t) = sum / t, in 1/s. Stored at half and at the full watch.
# Chaos: lambda stays at a positive value, lambda(full)/lambda(half) about 1. Regular motion (even drifting twins): lambda falls like
# ln(t)/t, ratio about 0.5. Also stored: lambda in units of the turning rate, lambda / sqrt(E/600), comparable across energies.
# Usage: python3 lyap_cpu.py E_J phi_lo_deg phi_hi_deg n out.npz
import sys, math, time, json
import numpy as np
from numba import njit, prange
from ring_cpu import rk4, energy, H0, UNIT

@njit(parallel=True)
def lyap(P1, P2, nstep, h, ps, K, d0):
    n = P1.size; LH = np.zeros(n); LF = np.zeros(n); DR = np.zeros(n); half = (nstep // K // 2) * K
    for i in prange(n):
        q1 = 0.0; q2 = 0.0; p1 = P1[i]; p2 = P2[i]; r1 = d0; r2 = 0.0; s1 = p1; s2 = p2; acc = 0.0
        e0 = energy(q1, q2, p1, p2)
        for k in range(1, nstep + 1):
            q1, q2, p1, p2 = rk4(q1, q2, p1, p2, h); r1, r2, s1, s2 = rk4(r1, r2, s1, s2, h)
            if k % K == 0:
                # keep angles near zero: the same whole turns are taken off the kick and its twin, so their difference keeps its digits
                w = 2 * math.pi * math.floor(q1 / (2 * math.pi) + .5); q1 -= w; r1 -= w
                w = 2 * math.pi * math.floor(q2 / (2 * math.pi) + .5); q2 -= w; r2 -= w
                a = r1 - q1; b = r2 - q2; c = (s1 - p1) / ps; d = (s2 - p2) / ps
                dist = math.sqrt(a * a + b * b + c * c + d * d); acc += math.log(dist / d0); f = d0 / dist
                r1 = q1 + a * f; r2 = q2 + b * f; s1 = p1 + c * f * ps; s2 = p2 + d * f * ps
                if k == half: LH[i] = acc / (k * h)
        LF[i] = acc / ((nstep // K) * K * h); DR[i] = abs(energy(q1, q2, p1, p2) - e0) / e0
    return LH, LF, DR

if __name__ == '__main__':
    E = float(sys.argv[1]); lo = float(sys.argv[2]); hi = float(sys.argv[3]); n = int(sys.argv[4]); out = sys.argv[5]
    f = math.sqrt(600 / E); h = H0 * f; nstep = int(math.ceil(3000 * f * UNIT / h)); ps = 1 / f; K = 200; d0 = 1e-8
    phi = np.radians(lo + (np.arange(n) + .5) * (hi - lo) / n)
    X = math.sqrt(E) * np.cos(phi); Y = math.sqrt(E) * np.sin(phi)
    P1 = (11 * X - math.sqrt(7) * Y) / (4 * math.sqrt(3)); P2 = (5 * X + math.sqrt(7) * Y) / (4 * math.sqrt(3))
    t = time.time(); LH, LF, DR = lyap(P1, P2, nstep, h, ps, K, d0); secs = time.time() - t
    np.savez(out, phi=phi, lam_half=LH, lam_full=LF, drift=DR, h=h, nstep=nstep, E=E, pscale=ps, K=K, d0=d0, lo=lo, hi=hi)
    sc = LF / ps
    print(json.dumps(dict(E=E, window_deg=[lo, hi], starts=n, watch_s=nstep * h, lam_scaled_pct=[float(x) for x in np.percentile(sc, [10, 50, 90, 99])],
                          drift_max=float(DR.max()), seconds=round(secs, 1))), flush=True)
