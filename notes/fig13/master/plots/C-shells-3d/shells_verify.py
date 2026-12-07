# Skeptic check of plot set C: independent re-integration (own numba RK4 at half the step, crossings by cubic Hermite + bisection,
# own thickness with a k-d tree) of every start in shells_runs.json, compared with what shells_compute.py stored.
import json, math, sys, time
import numpy as np
from numba import njit
from scipy.spatial import cKDTree
SCR = '/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad'
OUT = SCR + '/plots/C-shells-3d'
A, B, C, U1, U2 = 4 / 3, 1 / 3, 1 / 2, 14.7, 4.9

@njit
def f(s, o):
    d = s[0] - s[1]; c = math.cos(d); det = A * B - C * C * c * c
    w1 = (B * s[2] - C * c * s[3]) / det; w2 = (A * s[3] - C * c * s[2]) / det; e = C * w1 * w2 * math.sin(d)
    o[0] = w1; o[1] = w2; o[2] = -e - U1 * math.sin(s[0]); o[3] = e - U2 * math.sin(s[1])

@njit
def step(s, h, out, k1, k2, k3, k4, t):
    f(s, k1)
    for i in range(4): t[i] = s[i] + h / 2 * k1[i]
    f(t, k2)
    for i in range(4): t[i] = s[i] + h / 2 * k2[i]
    f(t, k3)
    for i in range(4): t[i] = s[i] + h * k3[i]
    f(t, k4)
    for i in range(4): out[i] = s[i] + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i])

@njit
def En(s):
    c = math.cos(s[0] - s[1]); det = A * B - (C * c) ** 2
    return 0.5 * (B * s[2] ** 2 - 2 * C * c * s[2] * s[3] + A * s[3] ** 2) / det + U1 * (1 - math.cos(s[0])) + U2 * (1 - math.cos(s[1]))

@njit
def run(s0, T, h, maxc):
    n = int(round(T / h)); s = s0.copy(); z = s0.copy(); z[0] += 1e-4
    ns = np.empty(4); k1 = np.empty(4); k2 = np.empty(4); k3 = np.empty(4); k4 = np.empty(4); tmp = np.empty(4)
    d0 = np.empty(4); d1 = np.empty(4); hs = np.empty(4)
    cr = np.empty((maxc, 3)); nc = 0; tstar = -1.0; E0 = En(s0); emax = 0.0
    for k in range(n):
        step(s, h, ns, k1, k2, k3, k4, tmp)
        # crossing of sin(th1) = 0 downward with cos(th1) > 0 inside this step: cubic Hermite in time, bisection
        if math.sin(s[0]) > 0 and math.sin(ns[0]) <= 0 and math.cos(ns[0]) > 0:
            f(s, d0); f(ns, d1); lo = 0.0; hi = 1.0
            for it in range(60):
                m = 0.5 * (lo + hi)
                h00 = 2 * m ** 3 - 3 * m ** 2 + 1; h10 = m ** 3 - 2 * m ** 2 + m; h01 = -2 * m ** 3 + 3 * m ** 2; h11 = m ** 3 - m ** 2
                for i in range(4): hs[i] = h00 * s[i] + h10 * h * d0[i] + h01 * ns[i] + h11 * h * d1[i]
                if math.sin(hs[0]) > 0: lo = m
                else: hi = m
            if nc < maxc:
                cr[nc, 0] = (k + lo) * h; cr[nc, 1] = hs[1] - 2 * math.pi * math.floor((hs[1] + math.pi) / (2 * math.pi)); cr[nc, 2] = hs[3]; nc += 1
        for i in range(4): s[i] = ns[i]
        de = abs(En(s) - E0)
        if de > emax: emax = de
        if tstar < 0:
            step(z, h, ns, k1, k2, k3, k4, tmp)
            for i in range(4): z[i] = ns[i]
            g = math.sqrt((z[0] - s[0]) ** 2 + (z[1] - s[1]) ** 2 + (z[2] - s[2]) ** 2 + (z[3] - s[3]) ** 2)
            if g >= 0.1: tstar = (k + 1) * h
    return cr[:nc], tstar, emax

def thick(th2, p2, E, k=8):
    x = np.asarray(th2) / np.pi; y = np.asarray(p2) / math.sqrt(2 * B * E)
    if len(x) < k + 2: return float('nan')
    # periodic in x with period 2: tile three copies, query the k+1 nearest of each original dot
    X = np.r_[x - 2, x, x + 2]; Y = np.r_[y, y, y]; tr = cKDTree(np.c_[X, Y])
    _, idx = tr.query(np.c_[x, y], k + 1); r = []
    for i in range(len(x)):
        P = np.c_[X[idx[i]], Y[idx[i]]]; P = P - P.mean(0); w = np.linalg.eigvalsh(P.T @ P / len(P)); r.append(math.sqrt(max(w[0], 0) / w[1]))
    return float(np.median(r))

if __name__ == '__main__':
    META = json.load(open(OUT + '/shells_runs.json'))['runs']
    sel = sys.argv[1] if len(sys.argv) > 1 else 'all'
    H = 1 / 4800
    run(np.array([0, 0, 1.0, 1.0]), 1.0, H, 10)
    res = []
    t0 = time.time()
    for m in META:
        if sel != 'all' and m['group'] != sel: continue
        T = 3000.0 if m['group'] == 'long' else 300.0
        cr, ts, em = run(np.array(m['start']), T, H, 5000)
        res.append(dict(i=m['i'], group=m['group'], label=m['label'], n=len(cr), tstar=ts, emax=em, thick=thick(cr[:, 1], cr[:, 2], m['E_target']),
                        n_stored=m['n_strobe'], tstar_stored=m['t_star_s'], emax_stored=m['energy_drift_max_J']))
        np.save(f'{SCR}/verifyC/cr{m["i"]}.npy', cr)
    json.dump(res, open(f'{SCR}/verifyC/verify_{sel}.json', 'w'), indent=0)
    print('done', len(res), round(time.time() - t0, 1), 's')
