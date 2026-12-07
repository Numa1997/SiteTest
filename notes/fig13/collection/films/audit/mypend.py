# Independent integrator for the audit (written from my own derivation, 7 Dec 2026).
# Two uniform rods m=1, l=1: T = 1/2 [ (4/3) w1^2 + (1/3) w2^2 + cos(t1-t2) w1 w2 ], V = -g (1.5 cos t1 + 0.5 cos t2).
# p = M w, M = [[4/3, c/2], [c/2, 1/3]], c = cos(t1 - t2).  dp1/dt = -(1/2) sin(t1-t2) w1 w2 - 1.5 g sin t1,
# dp2/dt = +(1/2) sin(t1-t2) w1 w2 - 0.5 g sin t2.
import numpy as np, numba as nb
G = 9.8
@nb.njit(inline='always')
def f(t1, t2, p1, p2):
    c = np.cos(t1 - t2); s = np.sin(t1 - t2)
    m11 = 4.0 / 3.0; m22 = 1.0 / 3.0; m12 = 0.5 * c
    det = m11 * m22 - m12 * m12
    w1 = (m22 * p1 - m12 * p2) / det; w2 = (m11 * p2 - m12 * p1) / det
    q = 0.5 * s * w1 * w2
    return w1, w2, -q - 1.5 * G * np.sin(t1), q - 0.5 * G * np.sin(t2)
@nb.njit(inline='always')
def step(x0, x1, x2, x3, h):
    a0, a1, a2, a3 = f(x0, x1, x2, x3)
    b0, b1, b2, b3 = f(x0 + h/2*a0, x1 + h/2*a1, x2 + h/2*a2, x3 + h/2*a3)
    c0, c1, c2, c3 = f(x0 + h/2*b0, x1 + h/2*b1, x2 + h/2*b2, x3 + h/2*b3)
    d0, d1, d2, d3 = f(x0 + h*c0, x1 + h*c1, x2 + h*c2, x3 + h*c3)
    return (x0 + h/6*(a0+2*b0+2*c0+d0), x1 + h/6*(a1+2*b1+2*c1+d1), x2 + h/6*(a2+2*b2+2*c2+d2), x3 + h/6*(a3+2*b3+2*c3+d3))
@nb.njit(parallel=True)
def parting(T1, T2, P1, P2, h, nmax, thr):
    """first step k at which the gap to the twin (theta1 + 1e-4) reaches thr; -1 if not within nmax steps."""
    n = P1.size; out = -np.ones(n, np.int64)
    for i in nb.prange(n):
        a0 = T1[i]; a1 = T2[i]; a2 = P1[i]; a3 = P2[i]; b0 = T1[i] + 1e-4; b1 = T2[i]; b2 = P1[i]; b3 = P2[i]
        for k in range(1, nmax + 1):
            a0, a1, a2, a3 = step(a0, a1, a2, a3, h); b0, b1, b2, b3 = step(b0, b1, b2, b3, h)
            if (a0-b0)**2 + (a1-b1)**2 + (a2-b2)**2 + (a3-b3)**2 >= thr*thr:
                out[i] = k; break
    return out
def energy(t1, t2, p1, p2):
    c = np.cos(t1 - t2); M = np.array([[4/3, c/2], [c/2, 1/3]]); w = np.linalg.solve(M, [p1, p2])
    return 0.5 * np.dot([p1, p2], w) - G * (1.5*np.cos(t1) + 0.5*np.cos(t2)) + 2*G
