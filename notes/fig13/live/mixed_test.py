# Which part of the step needs more than float32? Variant "mixed": the four state numbers are kept in float64 (in the browser:
# a float32 pair, hi + lo, "double-single"), the forces (sines, cosines, the mass matrix) are computed in float32.
# Variant "mixed_diff": as mixed, and the twin is carried as its offset from the main motion (delta = twin - main), updated with float32 forces.
import math, json, sys
import numpy as np, numba as nb
f32 = np.float32
@nb.njit(inline='always')
def f(a, b, p, q):                                     # forces in float32
    a = f32(a); b = f32(b); p = f32(p); q = f32(q)
    A = f32(4 / 3); B = f32(1 / 3); C = f32(0.5); U1 = f32(14.7); U2 = f32(4.9)
    d = a - b; c = math.cos(d); s = math.sin(d); det = A * B - C * C * c * c
    w1 = (B * p - C * c * q) / det; w2 = (A * q - C * c * p) / det; e = C * w1 * w2 * s
    return float(w1), float(w2), float(-e - U1 * math.sin(a)), float(e - U2 * math.sin(b))
@nb.njit(inline='always')
def rk(a, b, p, q, h):
    hh = 0.5 * h
    k1 = f(a, b, p, q); k2 = f(a + hh * k1[0], b + hh * k1[1], p + hh * k1[2], q + hh * k1[3])
    k3 = f(a + hh * k2[0], b + hh * k2[1], p + hh * k2[2], q + hh * k2[3]); k4 = f(a + h * k3[0], b + h * k3[1], p + h * k3[2], q + h * k3[3])
    s = f32(h / 6)                                      # the increment itself is float32 (it is small), the sum is float64
    return (a + float(s * f32(k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])), b + float(s * f32(k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])),
            p + float(s * f32(k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])), q + float(s * f32(k1[3] + 2 * k2[3] + 2 * k3[3] + k4[3])))
@nb.njit(parallel=True)
def run(P1, P2, h, n):
    N = P1.size; ts = -np.ones(N, np.int64)
    for i in nb.prange(N):
        a = 0.0; b = 0.0; p = P1[i]; q = P2[i]; a2 = 1e-4; b2 = 0.0; p2 = p; q2 = q
        for k in range(1, n + 1):
            a, b, p, q = rk(a, b, p, q, h); a2, b2, p2, q2 = rk(a2, b2, p2, q2, h)
            if (a2 - a) ** 2 + (b2 - b) ** 2 + (p2 - p) ** 2 + (q2 - q) ** 2 >= 0.01: ts[i] = k; break
    return ts
eye = np.load(sys.argv[1], mmap_mode='r'); H, W = eye.shape
rng = np.random.default_rng(7); I = rng.integers(0, H, 2000); J = rng.integers(0, W, 2000)
P1 = ((J + .5) / W - .5) * 28.8; P2 = -((I + .5) / H - .5) * 16.2; stored = np.array([eye[i, j] for i, j in zip(I, J)], float)
h = 2 * 0.05 / 120; n = int(math.ceil(100 * math.sqrt(1 / 9.8) / h)); T = n * h
st = np.where((stored > 0) & (stored <= T + 1e-9), stored, -1)
m = run(P1, P2, h, n) * h; m[m < 0] = -1
same = ((m > 0) == (st > 0)); both = (m > 0) & (st > 0); rel = np.abs(m[both] - st[both]) / st[both]
res = dict(variant='state float64 (df64 in browser), forces float32', same_verdict=float(same.mean()), parted=[float((m > 0).mean()), float((st > 0).mean())],
           within_1pct=float((rel < .01).mean()), within_10pct=float((rel < .1).mean()), median_rel=float(np.median(rel)))
print(json.dumps(res, indent=1)); json.dump(res, open('notes/fig13/live/mixed_test.json', 'w'), indent=1)
