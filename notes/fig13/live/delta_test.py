# Variant "delta": the main motion s keeps its state in float64 (browser: a float32 pair), forces in float32;
# the twin is carried as delta = twin - main, in float32, and its forces f(s + delta) - f(s) are computed without subtracting
# nearly equal numbers:  sin(x + d) - sin x = 2 cos(x + d/2) sin(d/2),  cos(x + d) - cos x = -2 sin(x + d/2) sin(d/2),
# and the quotients and products by the telescoping rules  N'/D' - N/D = (dN D - N dD)/(D D'),  x'y'z' - xyz = dx y z + x' dy z + x' y' dz.
# Every RK4 stage of the twin is the main stage plus delta's stage, so the scheme is the same RK4 on (s, s + delta).
import math, json, sys
import numpy as np, numba as nb
import os
FM = os.environ.get('FM', 'f32'); FD = os.environ.get('FD', 'f32')
f32 = np.float32 if FD == 'f32' else np.float64; GM = np.float32 if FM == 'f32' else np.float64; A = f32(4 / 3); B = f32(1 / 3); C = f32(0.5); U1 = f32(14.7); U2 = f32(4.9); TWO = f32(2); HALF = f32(0.5)
@nb.njit(inline='always')
def f(a, b, p, q):
    d = a - b; c = math.cos(d); s = math.sin(d); det = A * B - C * C * c * c
    w1 = (B * p - C * c * q) / det; w2 = (A * q - C * c * p) / det; e = C * w1 * w2 * s
    return w1, w2, -e - U1 * math.sin(a), e - U2 * math.sin(b)
AM = GM(4 / 3); BM = GM(1 / 3); CM = GM(0.5); U1M = GM(14.7); U2M = GM(4.9)
@nb.njit(inline='always')
def fm(a, b, p, q):
    d = a - b; c = math.cos(d); s = math.sin(d); det = AM * BM - CM * CM * c * c
    w1 = (BM * p - CM * c * q) / det; w2 = (AM * q - CM * c * p) / det; e = CM * w1 * w2 * s
    return w1, w2, -e - U1M * math.sin(a), e - U2M * math.sin(b)
@nb.njit(inline='always')
def df(a, b, p, q, da, db, dp, dq):                    # f(s + delta) - f(s), all float32, no cancellation
    d = a - b; dd = da - db; c = math.cos(d); s = math.sin(d); sh = math.sin(HALF * dd)
    dc = -TWO * math.sin(d + HALF * dd) * sh; ds = TWO * math.cos(d + HALF * dd) * sh
    det = A * B - C * C * c * c; ddet = -C * C * dc * (TWO * c + dc); det2 = det + ddet
    n1 = B * p - C * c * q; dn1 = B * dp - C * (dc * q + c * dq + dc * dq)
    n2 = A * q - C * c * p; dn2 = A * dq - C * (dc * p + c * dp + dc * dp)
    w1 = n1 / det; w2 = n2 / det; dw1 = (dn1 * det - n1 * ddet) / (det * det2); dw2 = (dn2 * det - n2 * ddet) / (det * det2)
    de = C * (dw1 * w2 * s + (w1 + dw1) * dw2 * s + (w1 + dw1) * (w2 + dw2) * ds)
    dsa = TWO * math.cos(a + HALF * da) * math.sin(HALF * da); dsb = TWO * math.cos(b + HALF * db) * math.sin(HALF * db)
    return dw1, dw2, -de - U1 * dsa, de - U2 * dsb
@nb.njit(inline='always')
def F(x): return f32(x)
@nb.njit(inline='always')
def G(x): return GM(x)
@nb.njit(parallel=True)
def run(P1, P2, h, n, mode):
    N = P1.size; ts = -np.ones(N, np.int64); hh = 0.5 * h; h6 = F(h / 6); hf = F(h); hhf = F(hh)
    for i in nb.prange(N):
        a = 0.0; b = 0.0; p = P1[i]; q = P2[i]; da = F(1e-4); db = F(0); dp = F(0); dq = F(0)
        for k in range(1, n + 1):
            # stage 1
            k1 = fm(G(a), G(b), G(p), G(q)); l1 = df(F(a), F(b), F(p), F(q), da, db, dp, dq)
            a2 = a + hh * k1[0]; b2 = b + hh * k1[1]; p2 = p + hh * k1[2]; q2 = q + hh * k1[3]
            e2 = (da + hhf * l1[0], db + hhf * l1[1], dp + hhf * l1[2], dq + hhf * l1[3])
            k2 = fm(G(a2), G(b2), G(p2), G(q2)); l2 = df(F(a2), F(b2), F(p2), F(q2), e2[0], e2[1], e2[2], e2[3])
            a3 = a + hh * k2[0]; b3 = b + hh * k2[1]; p3 = p + hh * k2[2]; q3 = q + hh * k2[3]
            e3 = (da + hhf * l2[0], db + hhf * l2[1], dp + hhf * l2[2], dq + hhf * l2[3])
            k3 = fm(G(a3), G(b3), G(p3), G(q3)); l3 = df(F(a3), F(b3), F(p3), F(q3), e3[0], e3[1], e3[2], e3[3])
            a4 = a + h * k3[0]; b4 = b + h * k3[1]; p4 = p + h * k3[2]; q4 = q + h * k3[3]
            e4 = (da + hf * l3[0], db + hf * l3[1], dp + hf * l3[2], dq + hf * l3[3])
            k4 = fm(G(a4), G(b4), G(p4), G(q4)); l4 = df(F(a4), F(b4), F(p4), F(q4), e4[0], e4[1], e4[2], e4[3])
            a += float(GM(h / 6) * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])); b += float(GM(h / 6) * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]))
            p += float(GM(h / 6) * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])); q += float(GM(h / 6) * (k1[3] + 2 * k2[3] + 2 * k3[3] + k4[3]))
            da += h6 * (l1[0] + TWO * l2[0] + TWO * l3[0] + l4[0]); db += h6 * (l1[1] + TWO * l2[1] + TWO * l3[1] + l4[1])
            dp += h6 * (l1[2] + TWO * l2[2] + TWO * l3[2] + l4[2]); dq += h6 * (l1[3] + TWO * l2[3] + TWO * l3[3] + l4[3])
            if da * da + db * db + dp * dp + dq * dq >= F(0.01): ts[i] = k; break
    return ts
eye = np.load(sys.argv[1], mmap_mode='r'); H, W = eye.shape
cx, cy, wd, units, tag = float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6] + f'_main{FM}_delta{FD}'; ht = wd * H / W
rng = np.random.default_rng(7); I = rng.integers(0, H, 2000); J = rng.integers(0, W, 2000)
P1 = cx + ((J + .5) / W - .5) * wd; P2 = cy - ((I + .5) / H - .5) * ht; stored = np.array([eye[i, j] for i, j in zip(I, J)], float)
h = 2 * 0.05 / 120; n = int(math.ceil(units * math.sqrt(1 / 9.8) / h)); T = n * h
st = np.where((stored > 0) & (stored <= T + 1e-9), stored, -1)
m = run(P1, P2, h, n, 0) * h; m[m < 0] = -1
same = ((m > 0) == (st > 0)); both = (m > 0) & (st > 0); rel = np.abs(m[both] - st[both]) / st[both]
res = dict(window=tag, centre=[cx, cy], width=wd, watch_s=T, n=2000,
           variant='main state float64 (browser: float32 pair) with float32 forces; twin carried as delta in float32 with cancellation-free difference forces',
           same_verdict=float(same.mean()), parted=[float((m > 0).mean()), float((st > 0).mean())], identical_step=float((np.abs(m[both] - st[both]) < h / 2).mean()),
           within_1pct=float((rel < .01).mean()), within_10pct=float((rel < .1).mean()), median_rel=float(np.median(rel)),
           disagree=[[float(x), float(y)] for x, y in zip(st[~same][:20], m[~same][:20])])
print(json.dumps(res, indent=1)); json.dump(res, open(f'notes/fig13/live/delta_test_{tag}.json', 'w'), indent=1)
