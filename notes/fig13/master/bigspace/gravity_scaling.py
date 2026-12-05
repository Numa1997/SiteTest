# Gravity is a unit, not a new direction (5 December 2026). With g' = s g every potential term scales by s. With t' = t / sqrt(s),
# p' = p sqrt(s) and angles unchanged, Hamilton's equations of the g'-pendulum are those of the g-pendulum. Check: the same kicks at
# s = 1/4, 1, 4, with p and the step h scaled (h' = h / sqrt(s); sqrt(1/4) and sqrt(4) are powers of 2, so every product is exact in
# floating point), compare the angles after the same number of steps bit for bit. Also: the parting time t* uses the gap
# sqrt(dth^2 + dp^2), which adds radians to kg m^2/s; at g' the momentum part weighs sqrt(s) times more, so t* is NOT exactly invariant
# unless the gap is measured in natural units. Shown by comparing t* with the raw gap and with the gap on angles only.
import json, math
import numpy as np, numba as nb
def make(U1, U2):
    A, B, C = 4/3, 1/3, 1/2
    @nb.njit(parallel=True)
    def run(P1, P2, h, n, thr, angles_only):
        N = P1.size; out = np.zeros((N, 2)); ts = -np.ones(N, np.int64)
        for i in nb.prange(N):
            s = np.array([0.0, 0.0, P1[i], P2[i]]); r = np.array([1e-4, 0.0, P1[i], P2[i]])
            for k in range(1, n + 1):
                for x in (s, r):
                    k1 = np.empty(4); k2 = np.empty(4); k3 = np.empty(4); k4 = np.empty(4)
                    for st in range(4):
                        y = x.copy()
                        if st == 1: y += 0.5*h*k1
                        elif st == 2: y += 0.5*h*k2
                        elif st == 3: y += h*k3
                        d = y[0] - y[1]; c = math.cos(d); sn = math.sin(d); det = A*B - C*C*c*c
                        w1 = (B*y[2] - C*c*y[3])/det; w2 = (A*y[3] - C*c*y[2])/det; e = C*w1*w2*sn
                        kk = np.array([w1, w2, -e - U1*math.sin(y[0]), e - U2*math.sin(y[1])])
                        if st == 0: k1 = kk
                        elif st == 1: k2 = kk
                        elif st == 2: k3 = kk
                        else: k4 = kk
                    x += h/6*(k1 + 2*k2 + 2*k3 + k4)
                g2 = (s[0]-r[0])**2 + (s[1]-r[1])**2 + (0.0 if angles_only else (s[2]-r[2])**2 + (s[3]-r[3])**2)
                if ts[i] < 0 and g2 >= thr*thr: ts[i] = k
                if k == 2000: out[i, 0] = s[0]; out[i, 1] = s[1]
        return out, ts
    return run
rng = np.random.default_rng(5); n = 200; P1 = rng.uniform(-14.4, 14.4, n); P2 = rng.uniform(-8.1, 8.1, n)
h = 2 * 0.05 / 120; nmax = int(math.ceil(100 * math.sqrt(1 / 9.8) / h)); R = {}
for s in (0.25, 1.0, 4.0):
    run = make(14.7 * s, 4.9 * s); q = math.sqrt(s)
    ang, ts_raw = run(P1 * q, P2 * q, h / q, nmax, 0.1, False); _, ts_ang = run(P1 * q, P2 * q, h / q, nmax, 0.1, True)
    R[s] = (ang, ts_raw, ts_ang)
a1, r1, g1 = R[1.0]; out = {}
for s in (0.25, 4.0):
    a, r, g = R[s]
    out[f'g x {s}'] = dict(angles_after_2000_steps_bit_identical=float((a == a1).all(1).mean()), angles_max_diff=float(np.abs(a - a1).max()),
                           tstar_raw_gap_identical_steps=float((r == r1).mean()), tstar_angle_gap_identical_steps=float((g == g1).mean()))
print(json.dumps(dict(kicks=n, steps=nmax, results=out), indent=1))
