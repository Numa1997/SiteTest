# Can a browser GPU (32-bit floats only; WebGPU has no float64) compute the parting-time map?
# 2,000 pixels of the stored eye (float64 GPU run v4/t1, 3840 x 2160, centre 0, 28.8 x 16.2 kg m^2/s) recomputed in float64 and float32,
# same RK4 step (2 x 0.05/120 s), same twin (theta1 + 1e-4 rad), same threshold (0.1 in the 4-D gap).
import math, json, sys
import numpy as np, numba as nb
EYE = sys.argv[1]
def make(dt):
    @nb.njit(inline='always')
    def f(a, b, p, q):
        A = dt(4 / 3); B = dt(1 / 3); C = dt(0.5); U1 = dt(14.7); U2 = dt(4.9)
        d = a - b; c = math.cos(d); s = math.sin(d); det = A * B - C * C * c * c
        w1 = (B * p - C * c * q) / det; w2 = (A * q - C * c * p) / det; e = C * w1 * w2 * s
        return w1, w2, -e - U1 * math.sin(a), e - U2 * math.sin(b)
    @nb.njit(inline='always')
    def rk(a, b, p, q, h):
        hh = dt(0.5) * h
        k1 = f(a, b, p, q); k2 = f(a + hh * k1[0], b + hh * k1[1], p + hh * k1[2], q + hh * k1[3])
        k3 = f(a + hh * k2[0], b + hh * k2[1], p + hh * k2[2], q + hh * k2[3]); k4 = f(a + h * k3[0], b + h * k3[1], p + h * k3[2], q + h * k3[3])
        s = h / dt(6)
        return (a + s * (k1[0] + dt(2) * k2[0] + dt(2) * k3[0] + k4[0]), b + s * (k1[1] + dt(2) * k2[1] + dt(2) * k3[1] + k4[1]),
                p + s * (k1[2] + dt(2) * k2[2] + dt(2) * k3[2] + k4[2]), q + s * (k1[3] + dt(2) * k2[3] + dt(2) * k3[3] + k4[3]))
    @nb.njit(parallel=True)
    def run(P1, P2, h0, n):
        N = P1.size; ts = -np.ones(N, np.int64); h = dt(h0); thr2 = dt(0.01)
        for i in nb.prange(N):
            a = dt(0); b = dt(0); p = dt(P1[i]); q = dt(P2[i]); a2 = dt(1e-4); b2 = dt(0); p2 = p; q2 = q
            for k in range(1, n + 1):
                a, b, p, q = rk(a, b, p, q, h); a2, b2, p2, q2 = rk(a2, b2, p2, q2, h)
                if (a2 - a) ** 2 + (b2 - b) ** 2 + (p2 - p) ** 2 + (q2 - q) ** 2 >= thr2: ts[i] = k; break
        return ts
    return run
r64 = make(np.float64); r32 = make(np.float32)
eye = np.load(EYE, mmap_mode='r'); H, W = eye.shape
rng = np.random.default_rng(7); I = rng.integers(0, H, 2000); J = rng.integers(0, W, 2000)
P1 = ((J + .5) / W - .5) * 28.8; P2 = -((I + .5) / H - .5) * 16.2; stored = np.array([eye[i, j] for i, j in zip(I, J)], float)
h = 2 * 0.05 / 120; units = 100; n = int(math.ceil(units * math.sqrt(1 / 9.8) / h)); T = n * h
a = r64(P1, P2, h, n) * h; b = r32(P1, P2, h, n) * h; a[a < 0] = -1; b[b < 0] = -1
st = np.where((stored > 0) & (stored <= T + 1e-9), stored, -1)
def cmp(x, y):
    same = ((x > 0) == (y > 0)); both = (x > 0) & (y > 0); rel = np.abs(x[both] - y[both]) / y[both]
    return dict(same_verdict=float(same.mean()), parted_share=[float((x > 0).mean()), float((y > 0).mean())], identical=float((np.abs(x[both] - y[both]) < 1e-6).mean()),
                within_1pct=float((rel < .01).mean()), within_10pct=float((rel < .1).mean()), median_rel=float(np.median(rel)))
res = dict(watch_s=T, n=2000, f64_vs_stored=cmp(a, st), f32_vs_f64=cmp(b, a))
print(json.dumps(res, indent=1)); json.dump(res, open('notes/fig13/live/precision_test.json', 'w'), indent=1)
