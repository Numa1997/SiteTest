# Fig. 13 (Phyein Usul): the data of the combined film "One pendulum, one minute, one ruler" (ellipse + dome + islands), on a Kaggle CPU notebook.
# One source: topology_film.json of run fig-13-topology v3 (R2, index notes/fig13/runs/r2/topology-40J.json), fetched and checked by SHA-256.
# It holds both kicks' paths (exact 40 J ring points, phi 80.86 and 21.09 deg, RK4 step 0.05/60 s, rows every 0.01 s for 60 s), the strobe dots of
# 290 motions, their twin rates, the curvature grid and the geodesic check. This script derives from it, and stores, every number the film
# shows (storyboard notes/fig13/collection/islands-film/STORYBOARD.md, verification VERIFICATION.md): the page only reads.
# New computation here: (a) symbolic checks of the algebra (momenta, Jacobi metric, what p1 + p2 and p2 are); (b) the curvature re-derived
# independently and compared with the stored K along the paths; (c) one bottom-island motion integrated for 60 s with the same RK4 and step.
# v3 (7 Dec, section 5b): bent paths measured on the ruler, fans of neighbouring motions, the swing's own portrait, for the reworked film.
# Outputs: islands_combined.json (the film's data) and checks.json. Machine: two uniform rods, m = 1 kg, l = 1 m, g = 9.8 m/s^2.
import os, sys, json, math, time, hashlib, urllib.request
import numpy as np
import sympy as sp
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid

OUT = os.environ.get('FIG13_OUT', '/kaggle/working'); os.makedirs(OUT, exist_ok=True)
SRC = os.environ.get('FIG13_SRC')                                     # a local copy of topology_film.json for the smoke test
URL = 'https://phyeinusul.com/r2/data/fig13/fractal-time/2026-12-06/topology-40J/topology_film.json'
SHA = '898befbfe037176f'                                              # first 16 hex digits of its SHA-256 (index topology-40J.json)
A, B, C, U1, U2, E = 4 / 3, 1 / 3, 1 / 2, 14.7, 4.9, 40.0
h = 0.05 / 60
T0 = time.time()
CHK = {}
def log(m): print(f'[{time.time() - T0:7.1f} s] {m}', flush=True)
def check(name, ok, value): CHK[name] = dict(ok=bool(ok), value=value); log(f'{"PASS" if ok else "FAIL"} {name}: {value}')

# the site refuses Python's default user agent (HTTP 403, 7 Dec 2026), so send one as kaggle_film_render.py does
raw = open(SRC, 'rb').read() if SRC else urllib.request.urlopen(urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0 (fig13 film data)'}), timeout=300).read()
check('source_sha256', hashlib.sha256(raw).hexdigest().startswith(SHA), hashlib.sha256(raw).hexdigest()[:16])
D = json.loads(raw)

# ------------------------------------------------------------------ 1. the algebra, symbolically
t1, t2, w1, w2, uu = sp.symbols('theta1 theta2 omega1 omega2 u', real=True)
SA, SB, SC, SU1, SU2 = sp.Rational(4, 3), sp.Rational(1, 3), sp.Rational(1, 2), sp.Rational(147, 10), sp.Rational(49, 10)
Ms = sp.Matrix([[SA, SC * sp.cos(t1 - t2)], [SC * sp.cos(t1 - t2), SB]]); w = sp.Matrix([w1, w2])
Ts = (w.T * Ms * w)[0] / 2; Vs = SU1 * (1 - sp.cos(t1)) + SU2 * (1 - sp.cos(t2)); Ls = Ts - Vs
ps = sp.Matrix([sp.diff(Ls, w1), sp.diff(Ls, w2)])
check('alg_p_equals_M_omega', sp.simplify(ps - Ms * w) == sp.zeros(2, 1), 'p = dL/domega = M omega')
check('alg_T_from_p', sp.simplify(Ts - (ps.T * Ms.inv() * ps)[0] / 2) == 0, 'T = p^T M^-1 p / 2')
check('alg_p_dot_omega', sp.simplify((ps.T * w)[0] - 2 * Ts) == 0, 'p . omega = 2T')
check('alg_maupertuis', sp.simplify((ps.T * w)[0] - sp.sqrt(2 * Ts) * sp.sqrt((w.T * Ms * w)[0])) == 0, 'p . omega = sqrt(2T) sqrt(omega^T M omega)')
check('alg_ellipse_is_jacobi_unit_circle', sp.simplify((ps.T * (Ms.inv() / (2 * Ts)) * ps)[0]) == 1, 'p^T g_J^-1 p = 1 with g_J = 2(E - V) M, E - V = T')
# the rods as matter: unit mass per unit length, u from 0 to 1 along each rod; z-component of r x v
e1 = sp.Matrix([sp.sin(t1), -sp.cos(t1)]); e2 = sp.Matrix([sp.sin(t2), -sp.cos(t2)])
def vel(r): return sp.Matrix([sp.diff(r[0], t1) * w1 + sp.diff(r[0], t2) * w2, sp.diff(r[1], t1) * w1 + sp.diff(r[1], t2) * w2])
def cross(r, v): return r[0] * v[1] - r[1] * v[0]
r_up = uu * e1; r_lo = e1 + uu * e2
L_pivot = sp.integrate(cross(r_up, vel(r_up)), (uu, 0, 1)) + sp.integrate(cross(r_lo, vel(r_lo)), (uu, 0, 1))
L_elbow = sp.integrate(cross(r_lo - e1, vel(r_lo)), (uu, 0, 1))
check('meaning_p1_plus_p2', sp.simplify(L_pivot - (ps[0] + ps[1])) == 0, 'p1 + p2 = angular momentum of both rods about the pivot')
check('meaning_p2', sp.simplify(L_elbow - ps[1]) == 0, 'p2 = angular momentum of the lower rod about the elbow (true velocities)')
Ts_lag = sp.integrate((vel(r_up).T * vel(r_up))[0] / 2, (uu, 0, 1)) + sp.integrate((vel(r_lo).T * vel(r_lo))[0] / 2, (uu, 0, 1))
check('mass_matrix_from_rods', sp.simplify(Ts_lag - Ts) == 0, 'M = [[4/3, cos/2], [cos/2, 1/3]] from two uniform rods')
check('highest_V', abs(float(2 * SU1 + 2 * SU2) - 39.2) < 1e-12, f'{float(2 * SU1 + 2 * SU2)} J < 40 J')
detM = sp.simplify(Ms.det())
CHK_detM = (float(SA * SB - SC ** 2), float(SA * SB))
check('det_M_range', abs(CHK_detM[0] - 7 / 36) < 1e-12 and abs(CHK_detM[1] - 4 / 9) < 1e-12, f'{detM}: {CHK_detM[0]:.6f} (in line) .. {CHK_detM[1]:.6f} (right angle)')
tilt = math.degrees(0.5 * math.atan2(2 * C, A - B))
check('ellipse_tilt_bound_deg', abs(tilt - 22.5) < 1e-12, tilt)

# ------------------------------------------------------------------ 2. curvature, re-derived independently of the topology run
u, v, Es = sp.symbols('u v E', real=True)
fac = 2 * (Es - (SU1 * (1 - sp.cos(u)) + SU2 * (1 - sp.cos(v))))
gJ = sp.Matrix([[fac * SA, fac * SC * sp.cos(u - v)], [fac * SC * sp.cos(u - v), fac * SB]])
# Brioschi formula for K of a 2-D metric E du^2 + 2F du dv + G dv^2
Eg, Fg, Gg = gJ[0, 0], gJ[0, 1], gJ[1, 1]
Eu, Ev, Fu, Fv, Gu, Gv = [sp.diff(a, b) for a, b in ((Eg, u), (Eg, v), (Fg, u), (Fg, v), (Gg, u), (Gg, v))]
M1 = sp.Matrix([[-sp.diff(Eg, v, 2) / 2 + sp.diff(Fg, u, v) - sp.diff(Gg, u, 2) / 2, Eu / 2, Fu - Ev / 2], [Fv - Gu / 2, Eg, Fg], [Gv / 2, Fg, Gg]])
M2 = sp.Matrix([[0, Ev / 2, Gu / 2], [Ev / 2, Eg, Fg], [Gu / 2, Fg, Gg]])
Kb = (M1.det() - M2.det()) / (Eg * Gg - Fg ** 2) ** 2
Kn = sp.lambdify((u, v, Es), Kb, 'numpy')
n = 1024; gr = -np.pi + 2 * np.pi * np.arange(n) / n; G1, G2 = np.meshgrid(gr, gr, indexing='ij'); Kgrid = Kn(G1, G2, E)
check('K_range', True, f'{Kgrid.min():.3f} .. {Kgrid.max():.4f} (J s)^-2 on a 1024^2 grid')
check('K_saddle_share', True, f'{(Kgrid < 0).mean():.4f} of the torus has K < 0 (stored by the topology run: {D["checks"]["share_Kneg_torus"]:.4f})')
check('K_grid_vs_stored', np.allclose(Kgrid[::4, ::4], np.array(D['K_grid_256']), rtol=2e-3, atol=2e-5),
      f'largest difference {np.abs(Kgrid[::4, ::4] - np.array(D["K_grid_256"])).max():.2e}')

# ------------------------------------------------------------------ 3. the two kicks: one path each, every derived column stored
def kick(phi_deg):
    f = math.radians(phi_deg); X = math.sqrt(E) * math.cos(f); Y = math.sqrt(E) * math.sin(f)
    return np.array([(11 * X - math.sqrt(7) * Y) / (4 * math.sqrt(3)), (5 * X + math.sqrt(7) * Y) / (4 * math.sqrt(3))])
def phi_of(p1, p2):
    X = math.sqrt(3) / 4 * (p1 + p2); Y = math.sqrt(3 / 7) / 4 * (11 * p2 - 5 * p1); return math.degrees(math.atan2(Y, X)) % 360, X * X + Y * Y
SF = np.array([[math.sqrt(3) / 4, math.sqrt(3) / 4], [-5 * math.sqrt(3 / 7) / 4, 11 * math.sqrt(3 / 7) / 4]])
def Sroot(c):
    det = A * B - (C * c) ** 2; a = B / (2 * det); b = -C * c / (2 * det); d = A / (2 * det); s = math.sqrt(a * d - b * b); t = math.sqrt(a + d + 2 * s)
    return np.array([[(a + s) / t, b / t], [b / t, (d + s) / t]])
R = SF @ np.linalg.inv(Sroot(1.0))
check('dome_R_orthogonal', np.abs(R.T @ R - np.eye(2)).max() < 1e-12, f'{np.abs(R.T @ R - np.eye(2)).max():.1e}')
FILM = dict(physics=dict(A=A, B=B, C=C, U1=U1, U2=U2, E=E, h=h, R=R.tolist()), kicks={}, series_cols=
            't th1 th2 p1 p2 V T X Y Z area_ratio tilt_deg K stiffness_t lnJ ln_twin'.split())
SER = {}
for name, phi in (('calm', 80.86), ('wild', 21.09)):
    S = np.array(D[name]['series']); t, q1, q2, p1, p2, K, lnJ, lnT = S.T
    check(f'{name}_start_is_ring_point', np.abs(S[0, 3:5] - kick(phi)).max() < 1e-6, f'start p {S[0, 3:5].round(6).tolist()}, kick(40 J, {phi}) {kick(phi).round(6).tolist()}')
    ph, Kk = phi_of(*S[0, 3:5]); FILM['kicks'][name] = dict(phi_deg=phi, phi_recomputed=ph, kick_energy=Kk, p=S[0, 3:5].tolist())
    c = np.cos(q1 - q2); det = A * B - (C * c) ** 2
    T = (B * p1 ** 2 - 2 * C * c * p1 * p2 + A * p2 ** 2) / (2 * det); V = U1 * (1 - np.cos(q1)) + U2 * (1 - np.cos(q2))
    check(f'{name}_energy_drift_60s', np.abs(T + V - E).max() < 1e-3, f'{np.abs(T + V - E).max():.2e} J')
    XY = np.array([R @ Sroot(ci) @ np.array([a1, a2]) for ci, a1, a2 in zip(c, p1, p2)]); Z = np.sqrt(V)
    check(f'{name}_dome_X2_Y2_equals_T', np.abs((XY ** 2).sum(1) - T).max() < 1e-9, f'{np.abs((XY ** 2).sum(1) - T).max():.1e} J')
    area = (E - V) * np.sqrt(det) / (E * math.sqrt(A * B - C * C))
    tl = np.degrees(0.5 * np.arctan2(2 * C * c, A - B))
    Kre = Kn(q1, q2, E)
    check(f'{name}_K_rederived_vs_stored', np.abs(Kre - K).max() < 2e-3 * max(1.0, np.abs(K).max()), f'largest |K - stored| {np.abs(Kre - K).max():.2e}')
    kt = K * (2 * T) ** 2
    wrapa = lambda a: (a + np.pi) % (2 * np.pi) - np.pi
    SER[name] = np.column_stack([t, wrapa(q1), wrapa(q2), p1, p2, V, T, XY[:, 0], XY[:, 1], Z, area, tl, K, kt, lnJ, lnT])
    k = FILM['kicks'][name]
    k.update(area_min=float(area.min()), area_max=float(area.max()), area_share_above_1=float((area > 1).mean()), V_max=float(V.max()), T_min=float(T.min()),
             tilt_min=float(tl.min()), tilt_max=float(tl.max()), K_mean=float(K.mean()), K_sd=float(K.std()), K_saddle_share=float((K < 0).mean()),
             stiffness_min=float(kt.min()), stiffness_max=float(kt.max()), stiffness_sd=float(kt.std()),
             upper_rod_turns=float((np.unwrap(q1)[-1] - q1[0]) / (2 * np.pi)), lower_rod_turns=float((np.unwrap(q2)[-1] - q2[0]) / (2 * np.pi)),
             upper_rod_max_deg=float(np.degrees(np.abs(wrapa(q1)).max())))
    # dome coverage after the full minute: 12 equal-area height bands x 24 sectors (as the dome film)
    r = math.sqrt(E); band = np.minimum(11, np.floor(12 * Z / r)).astype(int); sector = (np.floor(24 * (np.arctan2(XY[:, 1], XY[:, 0]) + np.pi) / (2 * np.pi)) % 24).astype(int)
    k['dome_cover_60s'] = len(set((band * 24 + sector).tolist())) / 288
    # rhythm of the swing's stiffness and the Floquet test (point 1)
    x = kt - kt.mean(); F = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2; fr = np.fft.rfftfreq(len(x), t[1] - t[0]); peaks = []
    for i in np.argsort(F)[::-1]:
        if all(abs(fr[i] - q) > 0.1 for q in peaks): peaks.append(float(fr[i]))
        if len(peaks) == 4: break
    k.update(rhythm_lines_hz=peaks, rhythm_share=float(sum(F[np.abs(fr - q) < 0.05].sum() for q in peaks) / F.sum()))
    s = cumulative_trapezoid(2 * T, t, initial=0); Ks = CubicSpline(s, K)
    def run(s0, s1, hs=0.002):
        Y = np.eye(2); ss = s0; f = lambda ss, y: np.array([y[1], -Ks(ss) * y[0]])
        for _ in range(int((s1 - s0) / hs)):
            for j in range(2):
                y = Y[:, j]; k1 = f(ss, y); k2 = f(ss + hs / 2, y + hs / 2 * k1); k3 = f(ss + hs / 2, y + hs / 2 * k2); k4 = f(ss + hs, y + hs * k3)
                Y[:, j] = y + hs / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            ss += hs
        return Y
    if name == 'calm':
        turn = abs(k['lower_rod_turns']) / t[-1]; k['lower_rod_turn_rate'] = turn
        Ps = np.interp(1 + 1 / turn, t, s) - np.interp(1, t, s); tr = []
        for t0 in (1.0, 20.0, 40.0):
            s0 = np.interp(t0, t, s); tr.append(float(np.trace(run(s0, s0 + Ps))))
        k.update(floquet_turn_arc=float(Ps), floquet_traces=tr)
        check('calm_floquet_bounded', all(abs(x) < 2 for x in tr), f'one-turn traces {[round(x, 3) for x in tr]}')
    Mw = run(s[100], s[-100]); k['swing_ln_stretch_1_59s'] = float(np.log(np.linalg.svd(Mw, compute_uv=False)[0]))
    k.update(twin_ln_max=float(lnT.max()), twin_ln_end=float(lnT[-1]), swing_ln_max=float(lnJ.max()), twin_rate=D['checks'][f'film_{name}_twin_rate'],
             action_rel_spread=D['checks'][f'film_{name}_action_rel_spread'])
    log(f'{name}: ' + json.dumps({a: (round(b, 4) if isinstance(b, float) else b) for a, b in k.items() if not isinstance(b, list)}))
check('calm_rhythm_regular_wild_not', FILM['kicks']['calm']['rhythm_share'] > 0.9 and FILM['kicks']['wild']['rhythm_share'] < 0.5,
      f"calm {FILM['kicks']['calm']['rhythm_share']:.3f}, wild {FILM['kicks']['wild']['rhythm_share']:.3f}")

# ------------------------------------------------------------------ 4. the strobe: 290 motions, two islands
o = D['orbits']; lam = np.array(o['lyapunov']); hits = [np.array(x) for x in o['hits']]; starts = np.array(o['starts'])
reg = lam < 0.1; isA = np.array([reg[i] and len(hits[i]) and (hits[i][:, 1] > 0).all() for i in range(len(lam))])
isB = np.array([reg[i] and len(hits[i]) and (hits[i][:, 1] < 0).all() for i in range(len(lam))])
n_kick = int(((np.abs(starts[:, 0]) < 1e-12) & (np.abs(starts[:, 1]) < 1e-12)).sum())
check('motions_count', n_kick == 2 and len(lam) == 290, f'{n_kick} kicks from hanging + {len(lam) - n_kick} started on the strobe; {int(reg.sum())} island, {int((~reg).sum())} sea; island A {int(isA.sum())}, B {int(isB.sum())}, other islands {int((reg & ~isA & ~isB).sum())}')
def nn_slope(H):
    """nearest-neighbour distance against the number of dots: slope 1 for a curve, 0.5 for an area (on the wrapped strip)"""
    ns = [n for n in (25, 50, 100, 200, len(H)) if n <= len(H)]; ds = []
    for n in ns:
        P = H[:n]; dx = np.abs(P[:, None, 0] - P[None, :, 0]); dx = np.minimum(dx, 2 * np.pi - dx); d = np.hypot(dx, P[:, None, 1] - P[None, :, 1]); np.fill_diagonal(d, np.inf)
        ds.append(np.median(d.min(1)))
    return float(-np.polyfit(np.log(ns), np.log(ds), 1)[0])
sl = [nn_slope(hits[0]), nn_slope(hits[1])]
check('curve_test', sl[0] > 0.85 and sl[1] < 0.65, f'calm slope {sl[0]:.3f}, wild {sl[1]:.3f} (curve 1, area 0.5)')
hc = hits[0]; dev = np.degrees(np.abs(((hc[:, 0] - np.pi) + np.pi) % (2 * np.pi) - np.pi)).max()
FILM['strobe'] = dict(lyapunov=lam.tolist(), island=reg.tolist(), isA=isA.tolist(), isB=isB.tolist(), hits=[x.round(4).tolist() for x in hits],
                      n_kicks=n_kick, slope_calm=sl[0], slope_wild=sl[1], calm_upright_dev_deg=float(dev), calm_p2_mid=float((hc[:, 1].min() + hc[:, 1].max()) / 2),
                      jlc_ratio_median_sea=D['checks']['jlc_vs_lyapunov_chaotic_median_ratio'], jlc_corr_sea=D['checks']['jlc_vs_lyapunov_chaotic_corr'],
                      lyapunov_jlc=o['lyapunov_jlc'], K_saddle_share_island_median=D['checks']['share_Kneg_regular_median'], K_saddle_share_sea_median=D['checks']['share_Kneg_chaotic_median'])
check('calm_loop_upright', dev < 5, f'lower rod within {dev:.2f} deg of straight up at every calm strobe dot')

# ------------------------------------------------------------------ 5. one bottom-island motion, 60 s, the same RK4 and step
def deriv(y):
    q1, q2, p1, p2 = y; d = q1 - q2; cs = math.cos(d); sn = math.sin(d); det = A * B - C * C * cs * cs
    a = (B * p1 - C * cs * p2) / det; b = (A * p2 - C * cs * p1) / det; e = C * a * b * sn
    return np.array([a, b, -e - U1 * math.sin(q1), e - U2 * math.sin(q2)])
def rk4(y):
    k1 = deriv(y); k2 = deriv(y + h / 2 * k1); k3 = deriv(y + h / 2 * k2); k4 = deriv(y + h * k3); return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
iB = [i for i in np.flatnonzero(isB)]; iB = sorted(iB, key=lambda i: lam[i])[len(iB) // 2]           # the median-rate bottom-island motion
y = starts[iB].astype(float); rows = []; nsteps = int(round(60 / h)); every = int(round(0.01 / h))
for kk in range(nsteps + 1):
    if kk % every == 0:
        q1, q2, p1, p2 = y; cs = math.cos(q1 - q2); det = A * B - C * C * cs * cs
        w1_ = (B * p1 - C * cs * p2) / det; w2_ = (A * p2 - C * cs * p1) / det
        rows.append([kk * h, q1, q2, p1, p2, w1_, w2_])
    if kk < nsteps: y = rk4(y)
Bs = np.array(rows); turnsB = (Bs[-1, 2] - Bs[0, 2]) / (2 * np.pi)
FILM['bottom_island'] = dict(index=int(iB), start=starts[iB].tolist(), lyapunov=float(lam[iB]), cols='t th1 th2 p1 p2 w1 w2'.split(),
                             series=Bs[:, :5].round(6).tolist(), lower_rod_turns_60s=float(turnsB), w2_positive_share=float((Bs[:, 6] > 0).mean()),
                             upper_rod_max_deg=float(np.degrees(np.abs((Bs[:, 1] + np.pi) % (2 * np.pi) - np.pi).max())))
check('bottom_island_spins_backwards', turnsB < -10 and (Bs[:, 6] > 0).mean() == 0, f'lower rod {turnsB:.1f} turns in 60 s ({turnsB / 60:.2f} /s), omega2 > 0 in {(Bs[:, 6] > 0).mean():.3f} of samples')
calmk = FILM['kicks']['calm']
check('top_island_spins_forward', calmk['lower_rod_turns'] > 10, f"calm kick: lower rod {calmk['lower_rod_turns']:.1f} turns in 60 s; upper rod within {calmk['upper_rod_max_deg']:.1f} deg")

# ------------------------------------------------------------------ 5b. (v3, 7 Dec) the ruler worked through: bent paths, fans, the swing's portrait
def jlen(th):
    """length of a polyline of poses on the ruler ds^2 = 2(E - V) dth^T M dth (midpoint rule), in J s"""
    m = (th[1:] + th[:-1]) / 2; dth = th[1:] - th[:-1]; cc = np.cos(m[:, 0] - m[:, 1]); VV = U1 * (1 - np.cos(m[:, 0])) + U2 * (1 - np.cos(m[:, 1]))
    return float(np.sum(np.sqrt(2 * (E - VV) * (A * dth[:, 0] ** 2 + 2 * C * cc * dth[:, 0] * dth[:, 1] + B * dth[:, 1] ** 2))))
RAW = {k: np.array(D[k]['series']) for k in ('calm', 'wild')}
TB0, TB1 = 1.0, 1.2
Xc = RAW['calm']; k0, k1 = int(round(TB0 * 100)), int(round(TB1 * 100)); tb = Xc[k0:k1 + 1, 0]; thb = np.unwrap(Xc[:, 1:3], axis=0)[k0:k1 + 1]
csb = CubicSpline(tb, thb); tt = np.linspace(TB0, TB1, 2001); Pb = csb(tt); ub = (tt - TB0) / (TB1 - TB0)
cb = np.cos(Xc[k0:k1 + 1, 1] - Xc[k0:k1 + 1, 2]); detb = A * B - (C * cb) ** 2
Tb = (B * Xc[k0:k1 + 1, 3] ** 2 - 2 * C * cb * Xc[k0:k1 + 1, 3] * Xc[k0:k1 + 1, 4] + A * Xc[k0:k1 + 1, 4] ** 2) / (2 * detb)
Lreal = jlen(Pb); Lact = float(np.trapezoid(2 * Tb, tb)) if hasattr(np, 'trapezoid') else float(np.trapz(2 * Tb, tb))
eps = np.linspace(-0.25, 0.25, 41); bump = np.sin(np.pi * ub)[:, None]
L1 = [jlen(Pb + e * bump * np.array([1.0, 0.0])) for e in eps]; L2 = [jlen(Pb + e * bump * np.array([0.0, 1.0])) for e in eps]
rng = np.random.default_rng(7); worst = 1e9
for _ in range(300):
    a = rng.normal(size=(3, 2)) * 0.05; bend = sum(np.sin((j + 1) * np.pi * ub)[:, None] * a[j] for j in range(3)); worst = min(worst, jlen(Pb + bend) - Lreal)
check('ruler_length_equals_action', abs(Lreal - Lact) < 2e-3 * Lact, f'length on the ruler {Lreal:.4f} J s, sum of 2T dt {Lact:.4f} J s (stretch t = {TB0}..{TB1} s of the calm path)')
check('real_path_is_shortest_on_stretch', min(L1) >= Lreal - 1e-9 and min(L2) >= Lreal - 1e-9 and int(np.argmin(L1)) == 20 and int(np.argmin(L2)) == 20 and worst > 0,
      f'41 bends each way: none shorter; 300 random three-wave bends: smallest excess {worst:.2e} J s')
FILM['bend'] = dict(t0=TB0, t1=TB1, path=Pb[::20].round(6).tolist(), u=ub[::20].round(6).tolist(), eps=eps.round(6).tolist(), L_th1=L1, L_th2=L2, L_real=Lreal, L_action=Lact,
                    random_bends=300, random_smallest_excess=float(worst))

def Msqrt(c):
    a, b, d_ = A, C * c, B; s_ = math.sqrt(a * d_ - b * b); t_ = math.sqrt(a + d_ + 2 * s_); return np.array([[(a + s_) / t_, b / t_], [b / t_, (d_ + s_) / t_]])
FILM['fan'] = {}
for name, TF, dstep in (('calm', 1.0, 0.03), ('wild', 1.0, 0.03)):
    r = RAW[name][int(round(TF * 100))]; q = r[1:3].copy(); cq = math.cos(q[0] - q[1]); Mh = Msqrt(cq); u0 = np.linalg.solve(Mh, r[3:5])
    Vq = U1 * (1 - math.cos(q[0])) + U2 * (1 - math.cos(q[1])); u0 *= math.sqrt(2 * (E - Vq)) / np.linalg.norm(u0)          # exactly on the 40 J shell
    paths = []; nst = int(round(6.0 / h)); ev = int(round(0.01 / h))
    for j in range(-4, 5):
        dl = j * dstep; Rr = np.array([[math.cos(dl), -math.sin(dl)], [math.sin(dl), math.cos(dl)]]); pj = Mh @ (Rr @ u0); y = np.array([q[0], q[1], pj[0], pj[1]]); rows_ = []
        for kk in range(nst + 1):
            if kk % ev == 0: rows_.append([y[0], y[1]])
            if kk < nst: y = rk4(y)
        paths.append(np.array(rows_))
    P_ = np.array(paths); gap = np.sqrt(((P_ - P_[4]) ** 2).sum(-1)).max(0)                                           # largest plain distance of any neighbour from the middle path
    # ribbon: how far the neighbours' curves lie from the middle CURVE (nearest point, wrapped angles), whatever the time along it
    wr = lambda a: (a + np.pi) % (2 * np.pi) - np.pi; mid = P_[4]; rib = 0.0
    for j in (0, 8):
        for pt in P_[j][::5]: rib = max(rib, float(np.sqrt((wr(mid - pt) ** 2).sum(-1)).min()))
    FILM['fan'][name] = dict(t_start=TF, step_rad=dstep, n=9, every_s=0.01, paths=P_.round(5).tolist(), gap_at_s={str(x): float(gap[int(x * 100)]) for x in (0.5, 1, 2, 3, 4, 6)}, ribbon_rad=rib)
    log(f'fan {name}: largest gap from the middle path ' + json.dumps(FILM['fan'][name]['gap_at_s']))
check('fan_calm_ribbon_narrow', FILM['fan']['calm']['ribbon_rad'] < 0.3, f"outer neighbours' curves stay within {FILM['fan']['calm']['ribbon_rad']:.3f} rad of the middle curve over 6 s (wild: {FILM['fan']['wild']['ribbon_rad']:.3f})")
check('fan_calm_stays_wild_spreads', FILM['fan']['calm']['gap_at_s']['6'] < 1.5 and FILM['fan']['wild']['gap_at_s']['6'] > 3.0,
      f"largest gap after 6 s: calm {FILM['fan']['calm']['gap_at_s']['6']:.2f} rad, wild {FILM['fan']['wild']['gap_at_s']['6']:.2f} rad (unwrapped angles)")

FILM['swing'] = {}
for name, tmax in (('calm', 60.0), ('wild', 8.0)):
    X_ = RAW[name]; t_, q1_, q2_, p1_, p2_, K_ = X_[:, :6].T; c_ = np.cos(q1_ - q2_); det_ = A * B - (C * c_) ** 2
    T_ = (B * p1_ ** 2 - 2 * C * c_ * p1_ * p2_ + A * p2_ ** 2) / (2 * det_); s_ = cumulative_trapezoid(2 * T_, t_, initial=0); Ksp = CubicSpline(s_, K_)
    n_ = int(round(tmax * 100)); J, Jp = 1.0, 0.0; out_ = [[0.0, 1.0, 0.0]]
    for k in range(n_):
        ds_ = s_[k + 1] - s_[k]; m_ = max(2, int(math.ceil(ds_ / 0.002))); hs_ = ds_ / m_; g_ = Ksp(s_[k] + hs_ / 2 * np.arange(2 * m_ + 1))
        for i in range(m_):
            ka, kb, kc = g_[2 * i], g_[2 * i + 1], g_[2 * i + 2]
            a1, b1 = Jp, -ka * J; a2, b2 = Jp + hs_ / 2 * b1, -kb * (J + hs_ / 2 * a1); a3, b3 = Jp + hs_ / 2 * b2, -kb * (J + hs_ / 2 * a2); a4, b4 = Jp + hs_ * b3, -kc * (J + hs_ * a3)
            J += hs_ / 6 * (a1 + 2 * a2 + 2 * a3 + a4); Jp += hs_ / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
        out_.append([float(t_[k + 1]), J, Jp])
    O_ = np.array(out_); sw = dict(cols=['t', 'J', 'dJ/ds'], series=O_.tolist(), J_abs_max=float(np.abs(O_[:, 1]).max()), Jp_abs_max=float(np.abs(O_[:, 2]).max()))
    if name == 'calm':
        th2u = np.unwrap(q2_); turns_ = (th2u[:n_ + 1] - th2u[0]) / (2 * np.pi); nt_ = int(abs(turns_[-1])); sg = 1.0 if turns_[-1] > 0 else -1.0
        tk = np.interp(np.arange(1, nt_ + 1), sg * turns_, t_[:n_ + 1]); sw['per_turn'] = np.column_stack([tk, np.interp(tk, O_[:, 0], O_[:, 1]), np.interp(tk, O_[:, 0], O_[:, 2])]).tolist()
        tr_ = FILM['kicks']['calm']['floquet_traces']; sw['turn_angle_deg'] = [float(np.degrees(np.arccos(x / 2))) for x in tr_]
        check('calm_swing_bounded_60s', sw['J_abs_max'] < 20, f"largest |J| over 60 s {sw['J_abs_max']:.2f} (start 1); gap turns {sw['turn_angle_deg'][0]:.1f} deg per lower-rod turn")
    else:
        check('wild_swing_grows', sw['J_abs_max'] > 1e3, f"largest |J| within 8 s {sw['J_abs_max']:.3g} (start 1)")
    FILM['swing'][name] = sw

# ------------------------------------------------------------------ 6. Jacobi pieces and save
FILM['jacobi'] = dict(geodesic_calm=D['geodesic_calm'], geodesic_gap_rad=D['checks']['geodesic_vs_physical_path_max_rad'], K_grid_256=np.round(Kgrid[::4, ::4], 6).tolist(),
                      K_min=float(Kgrid.min()), K_max=float(Kgrid.max()), K_saddle_share=float((Kgrid < 0).mean()))
FILM['series'] = {k: np.round(v, 6).tolist() for k, v in SER.items()}
FILM['checks'] = CHK
json.dump(FILM, open(f'{OUT}/islands_combined.json', 'w'))
json.dump(dict(checks=CHK, passed=sum(c['ok'] for c in CHK.values()), total=len(CHK), seconds=time.time() - T0), open(f'{OUT}/checks.json', 'w'), indent=1)
log(f'{sum(c["ok"] for c in CHK.values())} / {len(CHK)} checks pass; islands_combined.json {os.path.getsize(f"{OUT}/islands_combined.json") / 1e6:.1f} MB')
