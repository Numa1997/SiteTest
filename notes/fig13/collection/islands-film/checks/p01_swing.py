"""Point 1 of the combined-film verification (7 Dec 2026): why the island's neighbours do not part.
Reads tools/fig13/gift/topology_film.json (R2: notes/fig13/runs/r2/topology-40J.json), rows t, th1, th2, p1, p2, K, lnJ, ln_twin every 0.01 s.
1. Curvature K along each path (in (J s)^-2, the Jacobi arc length s in J s), and the same stiffness in time units K (ds/dt)^2, ds/dt = 2T.
2. The rhythm of that stiffness: share of its variance in its four strongest spectral lines.
3. Floquet test of J'' + K(s) J = 0 over one turn of the lower rod (calm path): |trace| < 2 means bounded.
4. Largest stretch of the swing over t = 1..59 s, against the stored twin rates.
Run: python3 notes/fig13/collection/islands-film/checks/p01_swing.py tools/fig13/gift/topology_film.json   (about 1 min CPU)"""
import sys, json
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid

d = json.load(open(sys.argv[1]))
A, B, C = 4 / 3, 1 / 3, 1 / 2


def run(Ks, s0, s1, h=0.002):
    """fundamental matrix of J'' + K(s) J = 0 from s0 to s1 (RK4)"""
    Y = np.eye(2); ss = s0
    f = lambda ss, y: np.array([y[1], -Ks(ss) * y[0]])
    for _ in range(int((s1 - s0) / h)):
        for j in range(2):
            y = Y[:, j]; k1 = f(ss, y); k2 = f(ss + h / 2, y + h / 2 * k1); k3 = f(ss + h / 2, y + h / 2 * k2); k4 = f(ss + h, y + h * k3)
            Y[:, j] = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        ss += h
    return Y


for k in ('calm', 'wild'):
    S = np.array(d[k]['series']); t, th1, th2, p1, p2, K = S[:, :6].T
    c = np.cos(th1 - th2); det = A * B - (C * c) ** 2
    T = (B * p1 ** 2 - 2 * C * c * p1 * p2 + A * p2 ** 2) / (2 * det)          # motion energy, J
    kt = K * (2 * T) ** 2                                                     # stiffness per second squared
    print(f'{k}: K mean {K.mean():.4f} sd {K.std():.4f} (J s)^-2, share K<0 {(K < 0).mean():.3f}; T {T.min():.1f}..{T.max():.1f} J;'
          f' K(2T)^2 mean {kt.mean():.1f} sd {kt.std():.1f} s^-2 (min {kt.min():.1f}, max {kt.max():.1f})')
    x = kt - kt.mean(); F = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2; f = np.fft.rfftfreq(len(x), t[1] - t[0])
    peaks = []
    for i in np.argsort(F)[::-1]:
        if all(abs(f[i] - q) > 0.1 for q in peaks): peaks.append(f[i])
        if len(peaks) == 4: break
    share = sum(F[np.abs(f - q) < 0.05].sum() for q in peaks) / F.sum()
    print(f'  rhythm: strongest lines {[round(q, 3) for q in peaks]} Hz hold {share:.3f} of the variance')
    s = cumulative_trapezoid(2 * T, t, initial=0); Ks = CubicSpline(s, K)
    if k == 'calm':
        turn = (np.unwrap(th2)[-1] - np.unwrap(th2)[0]) / (2 * np.pi) / t[-1]
        Ps = np.interp(1 + 1 / turn, t, s) - np.interp(1, t, s)
        for t0 in (1.0, 20.0, 40.0):
            s0 = np.interp(t0, t, s); M = run(Ks, s0, s0 + Ps)
            print(f'  Floquet over one turn ({turn:.3f} turns/s, {Ps:.2f} J s of arc) from t = {t0:g} s: trace {np.trace(M):.3f}, det {np.linalg.det(M):.4f}')
    M = run(Ks, s[100], s[-100]); sv = np.linalg.svd(M, compute_uv=False)
    print(f'  largest stretch over t = 1..59 s: ln {np.log(sv[0]):.2f} (per second {np.log(sv[0]) / 58:.4f}); stored twin rate {d["checks"]["film_%s_twin_rate" % k]:.4f}')
