# Experiment 5 (5 December 2026): the map over starting ANGLES. The pendulum is held at (theta1, theta2) and let go (p1 = p2 = 0);
# colour = the same parting time t* as the kick map (twin: theta1 + 1e-4 rad, gap 0.1, RK4, step 2h). This is the other natural slice of the
# 4-D phase space: the kick map is the plane theta = 0, this one is the plane p = 0 (Heyl's "double pendulum fractal" uses it with flip times).
#   python3 angle_map.py OUT.npz N UNITS
import sys, math, json, time
import numpy as np, numba as nb
A, B, C, U1, U2 = 4/3, 1/3, 1/2, 14.7, 4.9; H = 2 * 0.05 / 120; UNIT = math.sqrt(1 / 9.8)
@nb.njit(inline='always')
def deriv(a, b, p, q):
    d = a - b; c = math.cos(d); sn = math.sin(d); det = A*B - C*C*c*c
    w1 = (B*p - C*c*q)/det; w2 = (A*q - C*c*p)/det; e = C*w1*w2*sn
    return w1, w2, -e - U1*math.sin(a), e - U2*math.sin(b)
@nb.njit(inline='always')
def rk4(a, b, p, q, h):
    k1a, k1b, k1p, k1q = deriv(a, b, p, q)
    k2a, k2b, k2p, k2q = deriv(a + .5*h*k1a, b + .5*h*k1b, p + .5*h*k1p, q + .5*h*k1q)
    k3a, k3b, k3p, k3q = deriv(a + .5*h*k2a, b + .5*h*k2b, p + .5*h*k2p, q + .5*h*k2q)
    k4a, k4b, k4p, k4q = deriv(a + h*k3a, b + h*k3b, p + h*k3p, q + h*k3q)
    return (a + h/6*(k1a + 2*k2a + 2*k3a + k4a), b + h/6*(k1b + 2*k2b + 2*k3b + k4b),
            p + h/6*(k1p + 2*k2p + 2*k3p + k4p), q + h/6*(k1q + 2*k2q + 2*k3q + k4q))
@nb.njit(parallel=True)
def run(T1, T2, h, nmax, thr):
    n = T1.size; ts = -np.ones(n, np.int64); hit = np.full(n, 1e9, np.float32)      # hit: the closest the motion comes to hanging straight
    for i in nb.prange(n):
        a, b, p, q = T1[i], T2[i], 0.0, 0.0; a2, b2, p2, q2 = T1[i] + 1e-4, T2[i], 0.0, 0.0; m = 1e9
        for k in range(1, nmax + 1):
            a, b, p, q = rk4(a, b, p, q, h); a2, b2, p2, q2 = rk4(a2, b2, p2, q2, h)
            da = math.sin(a / 2); db = math.sin(b / 2); d0 = da * da + db * db                 # 0 exactly when both rods hang straight (any lap)
            if d0 < m: m = d0
            if (a2-a)**2 + (b2-b)**2 + (p2-p)**2 + (q2-q)**2 >= thr*thr: ts[i] = k; break
        hit[i] = 2 * math.sqrt(m)
    return ts, hit
out, N, units = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
th = -math.pi + (np.arange(N) + .5) / N * 2 * math.pi; G1, G2 = np.meshgrid(th, th[::-1]); nmax = int(math.ceil(units * UNIT / H))
t0 = time.time(); ts, hit = run(G1.ravel(), G2.ravel(), H, nmax, 0.1)
E = U1 * (1 - np.cos(G1)) + U2 * (1 - np.cos(G2))
np.savez_compressed(out, tstar_s=np.where(ts >= 0, ts * H, -1.0).astype(np.float32).reshape(N, N), closest_to_hanging=hit.reshape(N, N), E=E.astype(np.float32), theta=th, watch_s=nmax * H)
print(json.dumps(dict(seconds=round(time.time() - t0, 1), N=N, watch_s=nmax * H, parted=float((ts >= 0).mean()))))
