# Fig. 13 tree edges: one energy ring of kicks on the processor (numba, float64), same physics as tools/fig13/kaggle_fractal_deep.py
# (r1): equal uniform rods m = 1 kg, l = 1 m, g = 9.8 m/s^2; kick (0, 0, p1, p2); twin theta1 + 1e-4 rad; gap d over (q1, q2, p1, p2);
# thresholds 0.01 and 0.1; RK4 with step h = step_mult * 0.05/120 s. EVERY start is followed for the whole watch (tail_all).
# Usage: python3 ring_cpu.py E_J nphi watch_units step_mult out.npz [phi_stride] [pscale]
# pscale: momentum gaps are divided by pscale before the threshold test (pscale = sqrt(E/600) keeps the gap relative to the
# momentum scale, p ~ sqrt E; pscale = 1 is r1's absolute gap).
# Stores per start: step at which d reached each threshold (-1 never), the energy drift |H_end - H_0| / H_0 of the kicked pendulum.
import sys, math, time, json
import numpy as np
from numba import njit, prange
m, l, g = 1.0, 1.0, 9.8
a_ = l / 2; I_ = m * l ** 2 / 12
A = m * a_ ** 2 + I_ + m * l ** 2; B = m * a_ ** 2 + I_; C = m * l * a_
U1 = g * (m * a_ + m * l); U2 = g * m * a_
H0 = 0.05 / 120; UNIT = math.sqrt(l / g); DTH = 1e-4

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
@njit(inline='always')
def energy(q1, q2, p1, p2):
    cs = np.cos(q1 - q2); det = A * B - C * C * cs * cs
    T = (B * p1 * p1 - 2 * C * cs * p1 * p2 + A * p2 * p2) / (2 * det)
    return T + U1 * (1 - np.cos(q1)) + U2 * (1 - np.cos(q2))
@njit(parallel=True)
def run(P1, P2, nstep, h, thr2, ps):
    n = P1.size; K = thr2.size; TS = -np.ones((n, K), np.int64); DR = np.zeros(n)
    for i in prange(n):
        q1 = 0.0; q2 = 0.0; p1 = P1[i]; p2 = P2[i]; r1 = DTH; r2 = 0.0; s1 = P1[i]; s2 = P2[i]; lev = 0
        e0 = energy(q1, q2, p1, p2)
        for k in range(1, nstep + 1):
            q1, q2, p1, p2 = rk4(q1, q2, p1, p2, h); r1, r2, s1, s2 = rk4(r1, r2, s1, s2, h)
            g2 = (q1 - r1) ** 2 + (q2 - r2) ** 2 + ((p1 - s1) ** 2 + (p2 - s2) ** 2) / (ps * ps)
            while lev < K and g2 >= thr2[lev]:
                TS[i, lev] = k; lev += 1
            if lev == K: break
        DR[i] = abs(energy(q1, q2, p1, p2) - e0) / e0
    return TS, DR

def ring(E, nphi, stride=1):
    phi = 2 * np.pi * np.arange(0, nphi, stride) / nphi
    X = math.sqrt(E) * np.cos(phi); Y = math.sqrt(E) * np.sin(phi)
    return phi, (11 * X - math.sqrt(7) * Y) / (4 * math.sqrt(3)), (5 * X + math.sqrt(7) * Y) / (4 * math.sqrt(3))

if __name__ == '__main__':
    E = float(sys.argv[1]); nphi = int(sys.argv[2]); wu = float(sys.argv[3]); sm = float(sys.argv[4]); out = sys.argv[5]
    stride = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    ps = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
    phi, P1, P2 = ring(E, nphi, stride); h = H0 * sm; nstep = int(math.ceil(wu * UNIT / h))
    t = time.time(); TS, DR = run(P1, P2, nstep, h, np.array([0.01, 0.1]) ** 2, ps); secs = time.time() - t
    np.savez(out, phi=phi, ts=TS, drift=DR, h=h, nstep=nstep, E=E, watch_units=wu, pscale=ps)
    pt = TS[:, 1] >= 0
    print(json.dumps(dict(E=E, pscale=ps, starts=int(P1.size), h_s=h, watch_s=nstep * h, parted=int(pt.sum()), share=float(pt.mean()),
                          drift_max=float(DR.max()), drift_median=float(np.median(DR)), seconds=round(secs, 1))))
