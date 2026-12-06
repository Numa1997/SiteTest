# Fig. 13 (Phyein Usul): the topology of stable and chaotic motions at one energy, on a Kaggle CPU notebook (numba, float64).
# Same pendulum as every Fig. 13 run: two equal uniform rods, m = 1 kg, l = 1 m, g = 9.8; absolute angles from the downward vertical;
# mass matrix M = [[A, C cos(th1 - th2)], [C cos(th1 - th2), B]], A = 4/3, B = 1/3, C = 1/2; V = U1 (1 - cos th1) + U2 (1 - cos th2), U1 = 14.7, U2 = 4.9.
# 1. Poincare section th1 = 0 (mod 2 pi) crossed with w1 > 0, drawn in (th2, p2): a regular motion lives on an invariant torus and cuts it in closed
#    curves; a chaotic one sprays points over the chaotic sea. Orbits start ON the section (th1 = 0, a grid of th2, p2; p1 from the energy, w1 > 0),
#    plus the films' calm and wild kicks (40 J, phi 80.86 and 21.09 deg). Each orbit gets its largest Lyapunov exponent (twin 1e-8, renormalised).
# 2. The Jacobi metric g_J = 2 (E - V) M on the angle torus: at fixed energy E the physical paths are exactly its geodesics (Maupertuis-Jacobi).
#    Gaussian curvature K from sympy (R_1212 / det g), checked against an independent finite-difference Brioschi formula. Along every orbit:
#    mean K and the share of time with K < 0, set against its Lyapunov exponent (negative curvature spreads neighbouring geodesics apart).
# 3. Validation: the geodesic of g_J launched from the calm kick, re-timed by dt = ds / (2 (E - V)), must retrace the physical path.
import os, sys, json, math, time
import numpy as np
OUT = os.environ.get('FIG13_OUT', '/kaggle/working'); os.makedirs(OUT, exist_ok=True)
SMOKE = os.environ.get('FIG13_SMOKE') == '1'
P = dict(E=40.0, h=0.05 / 60, T_orbit=600.0, n_th2=24, n_p2=12, lyap_d0=1e-8, lyap_every=120, K_grid=1024, geo_T=10.0, path_T=60.0, path_every=12)
if SMOKE: P.update(T_orbit=20.0, n_th2=4, n_p2=3, K_grid=128, geo_T=3.0, path_T=5.0)
A, B, C = 4 / 3, 1 / 3, 1 / 2; U1, U2 = 14.7, 4.9; T0 = time.time()
def log(m): print(f'[{time.time() - T0:8.1f} s] {m}', flush=True)
import numba
from numba import njit, prange

@njit(inline='always')
def deriv(q1, q2, p1, p2):
    d = q1 - q2; cs = math.cos(d); sn = math.sin(d); det = A * B - C * C * cs * cs
    w1 = (B * p1 - C * cs * p2) / det; w2 = (A * p2 - C * cs * p1) / det; e = C * w1 * w2 * sn
    return w1, w2, -e - U1 * math.sin(q1), e - U2 * math.sin(q2)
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
    cs = math.cos(q1 - q2); det = A * B - C * C * cs * cs
    return 0.5 * (B * p1 * p1 - 2 * C * cs * p1 * p2 + A * p2 * p2) / det + U1 * (1 - math.cos(q1)) + U2 * (1 - math.cos(q2))
@njit(inline='always')
def wrap(x): return (x + math.pi) % (2 * math.pi) - math.pi
@njit(inline='always')
def Kat(Kg, q1, q2):
    n = Kg.shape[0]; x = (wrap(q1) + math.pi) / (2 * math.pi) * n; y = (wrap(q2) + math.pi) / (2 * math.pi) * n
    i0 = int(math.floor(x)) % n; j0 = int(math.floor(y)) % n; fx = x - math.floor(x); fy = y - math.floor(y); i1 = (i0 + 1) % n; j1 = (j0 + 1) % n
    return (1 - fx) * (1 - fy) * Kg[i0, j0] + fx * (1 - fy) * Kg[i1, j0] + (1 - fx) * fy * Kg[i0, j1] + fx * fy * Kg[i1, j1]

@njit(parallel=True)
def orbits(S, nstep, h, d0, every, Kg, maxhit):
    """S (n, 4) starts. Returns section hits (n, maxhit, 3: th2, p2, t), hit counts, Lyapunov exponent, largest |dE|, mean K, share K < 0."""
    n = S.shape[0]; H = np.full((n, maxhit, 3), np.nan); nh = np.zeros(n, np.int64); lam = np.zeros(n); dEmax = np.zeros(n); Km = np.zeros(n); Kneg = np.zeros(n)
    for i in prange(n):
        q1, q2, p1, p2 = S[i, 0], S[i, 1], S[i, 2], S[i, 3]; E0 = energy(q1, q2, p1, p2)
        r1, r2, s1, s2 = q1 + d0, q2, p1, p2; acc = 0.0; ks = 0.0; kn = 0.0; cnt = 0; prev = wrap(q1)
        for k in range(1, nstep + 1):
            nq1, nq2, np1, np2 = rk4(q1, q2, p1, p2, h); r1, r2, s1, s2 = rk4(r1, r2, s1, s2, h)
            cur = wrap(nq1)
            if prev < 0.0 and cur >= 0.0 and cur - prev < 1.0 and nh[i] < maxhit:          # th1 crosses 0 upward (not the wrap at +-pi)
                w = -prev / (cur - prev); m = nh[i]
                H[i, m, 0] = wrap(q2 + w * (nq2 - q2)); H[i, m, 1] = p2 + w * (np2 - p2); H[i, m, 2] = (k - 1 + w) * h; nh[i] += 1
            q1, q2, p1, p2 = nq1, nq2, np1, np2; prev = cur
            if k % every == 0:
                dd = math.sqrt((r1 - q1) ** 2 + (r2 - q2) ** 2 + (s1 - p1) ** 2 + (s2 - p2) ** 2); acc += math.log(dd / d0)
                r1 = q1 + (r1 - q1) * d0 / dd; r2 = q2 + (r2 - q2) * d0 / dd; s1 = p1 + (s1 - p1) * d0 / dd; s2 = p2 + (s2 - p2) * d0 / dd
                kv = Kat(Kg, q1, q2); ks += kv; kn += 1.0 if kv < 0 else 0.0; cnt += 1
                dE = abs(energy(q1, q2, p1, p2) - E0)
                if dE > dEmax[i]: dEmax[i] = dE
        lam[i] = acc / (nstep * h); Km[i] = ks / max(cnt, 1); Kneg[i] = kn / max(cnt, 1)
    return H, nh, lam, dEmax, Km, Kneg

@njit
def path(s, nstep, h, every):
    q1, q2, p1, p2 = s[0], s[1], s[2], s[3]; out = np.empty((nstep // every + 1, 5)); out[0] = (0.0, q1, q2, p1, p2); m = 1
    for k in range(1, nstep + 1):
        q1, q2, p1, p2 = rk4(q1, q2, p1, p2, h)
        if k % every == 0: out[m] = (k * h, q1, q2, p1, p2); m += 1
    return out[:m]

def kick(E, phi_deg):
    f = math.radians(phi_deg); X = math.sqrt(E) * math.cos(f); Y = math.sqrt(E) * math.sin(f)
    return np.array([0.0, 0.0, (11 * X - math.sqrt(7) * Y) / (4 * math.sqrt(3)), (5 * X + math.sqrt(7) * Y) / (4 * math.sqrt(3))])

def section_starts(E, n2, np2):
    """th1 = 0, th2 on a grid, p2 across the reachable range, p1 from the energy on the branch w1 > 0."""
    out = []
    for t2 in -math.pi + (np.arange(n2) + 0.5) * 2 * math.pi / n2:
        c = math.cos(t2); det = A * B - (C * c) ** 2; Ek = E - U2 * (1 - c)
        pmax = math.sqrt(2 * det * Ek / (A - C * C * c * c / B)) * 0.999                     # disc >= 0  <=>  |p2| <= pmax
        for p2 in np.linspace(-pmax, pmax, np2 + 2)[1:-1]:
            disc = (C * c * p2) ** 2 - B * (A * p2 * p2 - 2 * det * Ek)
            if disc <= 0: continue
            p1 = (C * c * p2 + math.sqrt(disc)) / B; out.append([0.0, t2, p1, p2])
    return np.array(out)

# ------------------------------------------------------------------ 2. Jacobi metric curvature (sympy), checked by finite differences
import sympy as sp
u, v, Es = sp.symbols('u v E', real=True)
Vs = U1 * (1 - sp.cos(u)) + U2 * (1 - sp.cos(v)); fac = 2 * (Es - Vs)
g = sp.Matrix([[fac * A, fac * C * sp.cos(u - v)], [fac * C * sp.cos(u - v), fac * B]]); X = [u, v]; gi = g.inv()
Gam = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) for d in range(2)) / 2 for c in range(2)] for b in range(2)] for a in range(2)]
def Riem(a, b, c, d):        # R^a_{bcd}
    return sp.diff(Gam[a][b][d], X[c]) - sp.diff(Gam[a][b][c], X[d]) + sum(Gam[a][c][e] * Gam[e][b][d] - Gam[a][d][e] * Gam[e][b][c] for e in range(2))
R1212 = sum(g[0, a] * Riem(a, 1, 0, 1) for a in range(2)); Ksym = R1212 / g.det()
Kf = sp.lambdify((u, v, Es), Ksym, 'numpy'); Gf = sp.lambdify((u, v, Es), Gam, 'numpy'); gf = sp.lambdify((u, v, Es), g, 'numpy')
log('curvature formula built')
def K_fd(a, b, E, h=1e-3):
    """independent: Brioschi's formula with central finite differences of the metric components E_, F_, G_"""
    def comp(x, y): m = np.array(gf(x, y, E), float); return m[0, 0], m[0, 1], m[1, 1]
    def d(fun, i, x, y, k):
        e = [0, 0]; e[k] = h; return (fun(x + e[0], y + e[1])[i] - fun(x - e[0], y - e[1])[i]) / (2 * h)
    def dd(i, x, y, k, l):
        e1 = [0, 0]; e1[k] = h; e2 = [0, 0]; e2[l] = h
        f = lambda s1, s2: comp(x + s1 * e1[0] + s2 * e2[0], y + s1 * e1[1] + s2 * e2[1])[i]
        return (f(1, 1) - f(1, -1) - f(-1, 1) + f(-1, -1)) / (4 * h * h)     # second difference over (2h)^2
    Ee, Fe, Ge = comp(a, b)
    Eu, Ev = d(comp, 0, a, b, 0), d(comp, 0, a, b, 1); Fu, Fv = d(comp, 1, a, b, 0), d(comp, 1, a, b, 1); Gu, Gv = d(comp, 2, a, b, 0), d(comp, 2, a, b, 1)
    Evv, Guu, Fuv = dd(0, a, b, 1, 1), dd(2, a, b, 0, 0), dd(1, a, b, 0, 1)
    M1 = np.array([[-Evv / 2 + Fuv - Guu / 2, Eu / 2, Fu - Ev / 2], [Fv - Gu / 2, Ee, Fe], [Gv / 2, Fe, Ge]])
    M2 = np.array([[0, Ev / 2, Gu / 2], [Ev / 2, Ee, Fe], [Gu / 2, Fe, Ge]])
    return (np.linalg.det(M1) - np.linalg.det(M2)) / (Ee * Ge - Fe * Fe) ** 2
E = P['E']; n = P['K_grid']; th = -math.pi + np.arange(n) * 2 * math.pi / n
U_, V_ = np.meshgrid(th, th, indexing='ij'); Kg = np.array(Kf(U_, V_, E), float); assert np.isfinite(Kg).all()
rng = np.random.default_rng(5); pts = rng.uniform(-math.pi, math.pi, (40, 2))
kfd = np.array([K_fd(a, b, E) for a, b in pts]); ksy = np.array([float(Kf(a, b, E)) for a, b in pts]); rel = float(np.max(np.abs(kfd - ksy) / np.maximum(np.abs(ksy), 1e-3)))
log(f'curvature grid {n} x {n}: K from {Kg.min():.4g} to {Kg.max():.4g}; share of the torus with K < 0: {(Kg < 0).mean():.3f}; symbolic vs finite differences, 40 points: largest relative gap {rel:.2e}')
CHECKS = {'curvature_symbolic_vs_finite_difference_rel': rel}

# ------------------------------------------------------------------ 1. section + Lyapunov + curvature along every orbit
S = section_starts(E, P['n_th2'], P['n_p2']); calm, wild = kick(E, 80.86), kick(E, 21.09); S = np.vstack([calm, wild, S])
nstep = int(round(P['T_orbit'] / P['h'])); maxhit = int(P['T_orbit'] / 0.3) + 10
log(f'{S.shape[0]} orbits (calm, wild, {S.shape[0] - 2} started on the section) x {P["T_orbit"]:g} s = {nstep} steps each')
Es0 = np.array([energy(*s) for s in S]); orbits(S[:2], 200, P['h'], P['lyap_d0'], P['lyap_every'], Kg, 10)       # compile
t = time.time(); Hh, nh, lam, dEmax, Km, Kneg = orbits(S, nstep, P['h'], P['lyap_d0'], P['lyap_every'], Kg, maxhit); log(f'orbits done in {time.time() - t:.0f} s')
CHECKS.update(start_energy_spread_J=float(np.abs(Es0 - E).max()), largest_energy_drift_J=float(dEmax.max()), hits_min=int(nh.min()), hits_median=int(np.median(nh)))
log(f'energy of the starts within {CHECKS["start_energy_spread_J"]:.2e} J of {E}; largest drift over {P["T_orbit"]:g} s: {CHECKS["largest_energy_drift_J"]:.2e} J; section hits per orbit min {nh.min()}, median {int(np.median(nh))}')
log(f'Lyapunov exponent (1/s): calm {lam[0]:.4f}, wild {lam[1]:.4f}; all orbits from {lam.min():.4f} to {lam.max():.4f}')
# convergence check of the exponent: the same orbits over half the time
lam_half = orbits(S, nstep // 2, P['h'], P['lyap_d0'], P['lyap_every'], Kg, 4)[2]; CHECKS['lyapunov_half_time_vs_full_median_abs_diff'] = float(np.median(np.abs(lam_half - lam)))

# ------------------------------------------------------------------ 3. geodesic of g_J from the calm kick against the physical path
from scipy.integrate import solve_ivp
def geo_rhs(s, y):
    q = y[:2]; qd = y[2:]; G = np.array(Gf(q[0], q[1], E), float)
    return np.r_[qd, [-sum(G[a, b, c] * qd[b] * qd[c] for b in range(2) for c in range(2)) for a in range(2)]]
q0 = calm[:2]; cs = math.cos(q0[0] - q0[1]); M0 = np.array([[A, C * cs], [C * cs, B]]); qdot = np.linalg.solve(M0, calm[2:])
gJ0 = np.array(gf(q0[0], q0[1], E), float); vdir = qdot / math.sqrt(qdot @ gJ0 @ qdot)                       # unit speed in g_J
Lmax = 2 * (E + 0.0) * P['geo_T'] * 1.2
sol = solve_ivp(lambda s, y: np.r_[geo_rhs(s, y[:4]), 1 / (2 * (E - (U1 * (1 - math.cos(y[0])) + U2 * (1 - math.cos(y[1])))))],
                (0, Lmax), np.r_[q0, vdir, 0.0], method='DOP853', rtol=1e-11, atol=1e-12, dense_output=True,
                events=lambda s, y: y[4] - P['geo_T'])
sg = np.linspace(0, sol.t[-1], 4000); Yg = sol.sol(sg); tg = Yg[4]; ok = tg <= P['geo_T']
ph = path(calm, int(round(P['geo_T'] / P['h'])), P['h'], 1); tp = ph[:, 0]
q1i = np.interp(tg[ok], tp, ph[:, 1]); q2i = np.interp(tg[ok], tp, ph[:, 2])
gap = float(np.max(np.hypot(Yg[0][ok] - q1i, Yg[1][ok] - q2i)))
speed = np.array([float(Yg[2:4, k] @ np.array(gf(Yg[0, k], Yg[1, k], E), float) @ Yg[2:4, k]) for k in range(0, 4000, 200)])
CHECKS.update(geodesic_vs_physical_path_max_rad=gap, geodesic_over_s=P['geo_T'], geodesic_unit_speed_max_dev=float(np.abs(speed - 1).max()))
log(f'geodesic of the Jacobi metric vs the physical path of the calm kick over {P["geo_T"]:g} s: largest gap {gap:.2e} rad; unit speed kept to {CHECKS["geodesic_unit_speed_max_dev"]:.1e}')

# ------------------------------------------------------------------ outputs
pc = path(calm, int(round(P['path_T'] / P['h'])), P['h'], P['path_every']); pw = path(wild, int(round(P['path_T'] / P['h'])), P['h'], P['path_every'])
np.save(f'{OUT}/K_grid.npy', Kg.astype(np.float32)); np.save(f'{OUT}/section_hits.npy', Hh.astype(np.float32)); np.save(f'{OUT}/starts.npy', S)
np.save(f'{OUT}/path_calm.npy', pc); np.save(f'{OUT}/path_wild.npy', pw)
step = max(1, n // 256); Ks = Kg[::step, ::step]
data = dict(params=P, physics=dict(A=A, B=B, C=C, U1=U1, U2=U2), checks=CHECKS, starts=S.tolist(), lyapunov=lam.tolist(), lyapunov_half_time=lam_half.tolist(),
            mean_K=Km.tolist(), share_K_negative=Kneg.tolist(), hits=[Hh[i, :nh[i], :2].round(5).tolist() for i in range(S.shape[0])],
            K_grid_256=Ks.round(6).tolist(), K_grid_axis='K[i, j] at th1 = -pi + i*2pi/n, th2 = -pi + j*2pi/n', calm_path=pc[:, :3].round(5).tolist(), wild_path=pw[:, :3].round(5).tolist(),
            labels=['calm kick phi 80.86', 'wild kick phi 21.09'] + ['section start'] * (S.shape[0] - 2))
json.dump(data, open(f'{OUT}/topology_40J.json', 'w'))
corr = float(np.corrcoef(Kneg, lam)[0, 1]); CHECKS['corr_share_Kneg_vs_lyapunov'] = corr
log(f'correlation of the share of time with K < 0 and the Lyapunov exponent over {S.shape[0]} orbits: {corr:.3f}')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 3, figsize=(21, 7))
order = np.argsort(lam)
for i in order:
    hh = Hh[i, :nh[i]]; ax[0].scatter(hh[:, 0], hh[:, 1], s=1.2, color=plt.cm.inferno(min(lam[i] / max(lam.max(), 1e-9), 1) * 0.85 + 0.1) if lam[i] > 0.05 else '#8ce6ff', lw=0)
ax[0].set_xlabel('θ₂ when the upper rod passes straight down (rad)'); ax[0].set_ylabel('p₂ (kg m²/s)'); ax[0].set_title(f'Poincaré section at {E:g} J: blue = regular (λ ≤ 0.05/s), warm = chaotic')
im = ax[1].imshow(Kg.T, origin='lower', extent=[-math.pi, math.pi, -math.pi, math.pi], cmap='RdBu', vmin=-np.abs(Kg).max(), vmax=np.abs(Kg).max())
ax[1].plot(wrap(pw[:, 1]), wrap(pw[:, 2]), ',', color='#ff9d51'); ax[1].plot(wrap(pc[:, 1]), wrap(pc[:, 2]), ',', color='k')
ax[1].set_xlabel('θ₁'); ax[1].set_ylabel('θ₂'); ax[1].set_title('curvature K of the Jacobi metric (red < 0); paths: calm black, wild orange'); plt.colorbar(im, ax=ax[1])
ax[2].scatter(Kneg, lam, s=10, c=lam, cmap='inferno'); ax[2].set_xlabel('share of time on negative curvature'); ax[2].set_ylabel('Lyapunov exponent (1/s)'); ax[2].set_title(f'curvature vs chaos, r = {corr:.2f}')
fig.tight_layout(); fig.savefig(f'{OUT}/topology_40J.png', dpi=90)
json.dump(dict(params=P, checks=CHECKS, total_s=time.time() - T0), open(f'{OUT}/checks.json', 'w'), indent=1)
log('done ' + json.dumps(CHECKS))
