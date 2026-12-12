"""Symbolic checks of the algebra in chapters 15, 16, 17 and appendix A (Part 5 of the Fig. 13 readability rewrite).
Run: python3 P5-check.py > P5-check.out.txt   (SymPy and NumPy only; reads no data, runs no integration)."""
import sympy as sp
import numpy as np

ok_all = True
def check(name, cond, note=''):
    global ok_all
    ok_all &= bool(cond)
    print(f"{'PASS' if cond else 'FAIL'}  {name}" + (f"  ({note})" if note else ''))

A, B, C = sp.Rational(4, 3), sp.Rational(1, 3), sp.Rational(1, 2)
U1, U2 = sp.Rational(147, 10), sp.Rational(49, 10)
t1, t2, p1, p2, E, D = sp.symbols('theta1 theta2 p1 p2 E Delta', real=True)

def H_of(t1, t2, p1, p2):
    c = sp.cos(t2 - t1); det = A * B - C**2 * c**2
    return (B * p1**2 - 2 * C * c * p1 * p2 + A * p2**2) / (2 * det) + U1 * (1 - sp.cos(t1)) + U2 * (1 - sp.cos(t2))
H = H_of(t1, t2, p1, p2)

# ---------------- chapter 15
s2000 = sp.Rational(6, 100)
tail = lambda t: s2000 / (1 + sp.log(sp.Rational(t, 2000), 10))
check('15.6 tail at 2000 s joins (15.5)', sp.simplify(tail(2000) - s2000) == 0)
check('15.6 tail at 20 000 s = 0.03', sp.simplify(tail(20000) - sp.Rational(3, 100)) == 0)
check('15.6 tail at 200 000 s = 0.02', sp.simplify(tail(200000) - sp.Rational(2, 100)) == 0)
tt = sp.symbols('t', positive=True)
check('15.6 tail falls with t', sp.simplify(sp.diff(s2000 / (1 + sp.log(tt / 2000, 10)), tt)).subs(tt, 5000) < 0)
check('15 problem 2: tail = 0.015 at 2 000 000 s', sp.simplify(tail(2000000) - sp.Rational(15, 1000)) == 0)
# cold read P5: the stored rule (R2 fig13-scale-v2.json) pos = 0.06 + 0.94 (1 - 0.7 crowd - 0.3 even)
cr, ev = sp.symbols('crowd even', nonnegative=True)
pos155 = sp.Rational(6, 100) + sp.Rational(94, 100) * (1 - (sp.Rational(7, 10) * cr + sp.Rational(3, 10) * ev))
check('15.5 pos = 1 at 0.3 s (crowd = even = 0)', pos155.subs({cr: 0, ev: 0}) == 1)
check('15.5 pos = 0.06 at 2000 s (crowd = even = 1), joins the tail', sp.simplify(pos155.subs({cr: 1, ev: 1}) - tail(2000)) == 0)
evf = lambda t: sp.log(sp.Rational(t * 10, 3)) / sp.log(sp.Rational(20000, 3))
check('15.5 even = 0 at 0.3 s and 1 at 2000 s', sp.simplify(evf(sp.Rational(3, 10))) == 0 and sp.simplify(evf(2000) - 1) == 0)
check('15.5 bar shares 0.3-2000 s add to 1 - 0.06', abs(4.87 + 53.41 + 22.16 + 10.11 + 3.42 - 94) < 0.05)
check('15.5 100 s of 3900 s is 2.6 % of an even-in-t bar', abs(100 / 3900 - 0.0256) < 1e-4)

# ---------------- chapter 16
c = sp.cos(t2); detM = A * B - C**2 * c**2
Ek = sp.symbols('E_k', positive=True)
Dq = (C * c * p2)**2 - B * (A * p2**2 - 2 * detM * Ek)
check('16.4 discriminant = det M (2B E_k - p2^2)', sp.simplify(Dq - detM * (2 * B * Ek - p2**2)) == 0)
for sgn in (1, -1):
    root = (C * c * p2 + sgn * sp.sqrt(Dq)) / B
    Hleaf = (B * root**2 - 2 * C * c * root * p2 + A * p2**2) / (2 * detM)
    check(f'16.2 root {sgn:+d} lies on the leaf (motion energy = E_k)', sp.simplify(Hleaf - Ek) == 0)
    w1 = (B * root - C * c * p2) / detM
    check(f'16.5 root {sgn:+d}: theta1dot = {sgn:+d} sqrt((2B E_k - p2^2)/det M)',
          sp.simplify(w1**2 - (2 * B * Ek - p2**2) / detM) == 0 and sp.sign(w1.subs({t2: 0.3, p2: 1.0, Ek: 20})) == sgn)
check('16.2 is (1.13) at theta1 = 0', sp.simplify(H.subs(t1, 0) - ((B * p1**2 - 2 * C * c * p1 * p2 + A * p2**2) / (2 * detM) + U2 * (1 - c))) == 0)
K = H.subs({t1: 0, t2: 0})
check('16.6 theta1dot at theta = 0 is 12/7 p1 - 18/7 p2', sp.simplify(sp.diff(K, p1) - (sp.Rational(12, 7) * p1 - sp.Rational(18, 7) * p2)) == 0)
check('16.7 K_min = 3/2 p2^2 at p1 = 3/2 p2', sp.simplify(K.subs(p1, sp.Rational(3, 2) * p2) - sp.Rational(3, 2) * p2**2) == 0)
check('16 problem 1: K - K_min = 6/7 (p1 - 3/2 p2)^2', sp.simplify(K - sp.Rational(3, 2) * p2**2 - sp.Rational(6, 7) * (p1 - sp.Rational(3, 2) * p2)**2) == 0)
r = sp.Rational(3, 2) * p2 + sp.Rational(7, 12) * sp.sqrt(sp.Rational(24, 7) * E - sp.Rational(36, 7) * p2**2)
check('16.4 wall roots p1 = 3/2 p2 +- 7/12 sqrt(24/7 E - 36/7 p2^2) have energy E', sp.simplify(K.subs(p1, r) - E) == 0)
check('16.9 worked example energy 91.06 J', abs(float(K.subs({p1: 1.5 * 4 - (7 / 12) * np.sqrt(24 / 7 * 91.06 - 36 / 7 * 16), p2: 4})) - 91.06) < 1e-9)
check('16 problem 4: |p2| <= 7.36 at theta2 = pi', abs(np.sqrt(2 / 3 * (91.06 - 9.8)) - 7.36) < 0.005)
check('16.9 H even in the angles', sp.simplify(H_of(-t1, -t2, p1, p2) - H) == 0)
# reversal: x(t) solution => (-theta(-t), p(-t)) solution, i.e. f_theta(-th, p) = f_theta(th, p), f_p(-th, p) = -f_p(th, p)
fth = [sp.diff(H, p1), sp.diff(H, p2)]; fp = [-sp.diff(H, t1), -sp.diff(H, t2)]
sub = {t1: -t1, t2: -t2}
check('16.10 reversal: angle equations', all(sp.simplify(f.subs(sub, simultaneous=True) - f) == 0 for f in fth))
check('16.10 reversal: momentum equations', all(sp.simplify(f.subs(sub, simultaneous=True) + f) == 0 for f in fp))
# fixed set: -theta = theta mod 2 pi  <=>  theta in {0, pi}
grid = np.linspace(0, 2 * np.pi, 7201)[:-1]
fixed = grid[np.isclose(np.cos(grid), np.cos(-grid)) & np.isclose(np.sin(grid), np.sin(-grid))]
check('16.11 fixed angles of theta -> -theta are exactly 0 and pi (four planes for two angles)', np.allclose(fixed, [0, np.pi]), str(fixed.round(6)))
# the mirror (1.19) flips theta1dot
check('16.3 mirror (1.19) flips theta1dot and keeps H', sp.simplify(fth[0].subs({t1: -t1, t2: -t2, p1: -p1, p2: -p2}, simultaneous=True) + fth[0]) == 0
      and sp.simplify(H_of(-t1, -t2, -p1, -p2) - H) == 0)

# cold read P5, chapter 16
w1mid = sp.sqrt(2 * B * sp.Rational(9106, 100) / (A * B - C**2))
check('16.4 mid-line |theta1dot| at 91.06 J = sqrt(312) = 17.7 rad/s; 0.04 J moves p1 by 0.0023', abs(float(w1mid) - 17.67) < 0.01 and abs(0.04 / float(w1mid) - 0.00226) < 1e-5)
p1s, p2s, Es = sp.symbols('p1s p2s Es', real=True)
Kq = sp.Rational(6, 7) * p1s**2 - sp.Rational(18, 7) * p1s * p2s + sp.Rational(24, 7) * p2s**2
roots = sp.solve(sp.Eq(Kq, Es), p1s)
w1 = lambda q1, q2: sp.Rational(12, 7) * q1 - sp.Rational(18, 7) * q2
check('16.4 fold: the two roots at (p2, E) have opposite theta1dot; mirror of one root lands at (-p2, E) on the other branch',
      sp.simplify(w1(roots[0], p2s) + w1(roots[1], p2s)) == 0 and sp.simplify(Kq.subs({p1s: -roots[0], p2s: -p2s}, simultaneous=True) - Es) == 0
      and sp.simplify(w1(-roots[0], -p2s) + w1(roots[0], p2s)) == 0)

# ---------------- chapter 17
Mm = sp.Matrix([[A, C * sp.cos(D)], [C * sp.cos(D), B]])
check('17.3 det M = 4/9 - 1/4 cos^2 Delta', sp.simplify(Mm.det() - (sp.Rational(4, 9) - sp.cos(D)**2 / 4)) == 0)
dvals = [float((sp.Rational(4, 9) - sp.cos(x)**2 / 4)) for x in np.linspace(0, np.pi, 721)]
check('17.3 det M range 0.194 .. 0.444', abs(min(dvals) - 7 / 36) < 1e-12 and abs(max(dvals) - 4 / 9) < 1e-9, f'{min(dvals):.4f} .. {max(dvals):.4f}')
q1, q2, cc = sp.symbols('q1 q2 c', positive=True)
check('17.3 ellipse area pi c / sqrt(det Q)', sp.simplify(sp.pi * sp.sqrt(cc / q1) * sp.sqrt(cc / q2) - sp.pi * cc / sp.sqrt(q1 * q2)) == 0)
# tilt: rotate M by beta, off-diagonal zero when tan 2 beta = 2 b / (a - d)
a_, b_, d_, be = sp.symbols('a b d beta', real=True)
Rb = sp.Matrix([[sp.cos(be), -sp.sin(be)], [sp.sin(be), sp.cos(be)]])
off = sp.simplify((Rb.T * sp.Matrix([[a_, b_], [b_, d_]]) * Rb)[0, 1])
check('17.2 tilt: off-diagonal = b cos 2beta - (a - d)/2 sin 2beta', sp.simplify(off - (b_ * sp.cos(2 * be) - (a_ - d_) / 2 * sp.sin(2 * be))) == 0)
check('17.2 equal rods: tan 2 beta = cos Delta, max 22.5 deg', sp.simplify(2 * C / (A - B) - 1) == 0 and abs(np.degrees(np.arctan(1) / 2) - 22.5) < 1e-12)
# matrix square root and Rot0
M0 = np.array([[4 / 3, 0.5], [0.5, 1 / 3]])
w, O = np.linalg.eigh(M0); Mmh = O @ np.diag(w**-0.5) @ O.T; Mh = O @ np.diag(w**0.5) @ O.T
check('17.2 M^-1/2 M^-1/2 = M^-1', np.allclose(Mmh @ Mmh, np.linalg.inv(M0)))
SF = np.array([[np.sqrt(3) / 4, np.sqrt(3) / 4], [-5 * np.sqrt(3 / 7) / 4, 11 * np.sqrt(3 / 7) / 4]])   # T of chapter 8, from kaggle_islands_film_data.py
check('17.2 T^T T = M0^-1 / 2', np.allclose(SF.T @ SF, np.linalg.inv(M0) / 2))
Rot0 = np.sqrt(2) * SF @ Mh
ang = np.degrees(np.arctan2(Rot0[1, 0], Rot0[0, 0]))
check('17.2 Rot0 orthogonal, det +1', np.allclose(Rot0.T @ Rot0, np.eye(2)) and abs(np.linalg.det(Rot0) - 1) < 1e-12)
check('17.2 Rot0 angle -29.26 deg', abs(ang + 29.26) < 0.005, f'{ang:.4f} deg')
check('17.2 Rot0 equals the stored matrix', np.allclose(Rot0, [[0.872393415569622, 0.4888043867139168], [-0.488804386713917, 0.8723934155696221]], atol=1e-12))
# dome: Xt^2 + Yt^2 = T at any pose
for Dv in (0.0, 0.7, 2.0, np.pi):
    Mv = np.array([[4 / 3, 0.5 * np.cos(Dv)], [0.5 * np.cos(Dv), 1 / 3]]); wv, Ov = np.linalg.eigh(Mv); Sv = Ov @ np.diag(wv**-0.5) @ Ov.T / np.sqrt(2)
    pv = np.array([1.3, -2.1]); XY = Rot0 @ Sv @ pv
    check(f'17.4 dome X~^2 + Y~^2 = T at Delta = {Dv:.2f}', abs(XY @ XY - 0.5 * pv @ np.linalg.inv(Mv) @ pv) < 1e-12)
# chapter 17 worked example
pc = (-0.789485, 3.109599); Kc = 6 / 7 * pc[0]**2 - 18 / 7 * pc[0] * pc[1] + 24 / 7 * pc[1]**2
Xc, Yc = np.sqrt(3) / 4 * (pc[0] + pc[1]), np.sqrt(3 / 7) / 4 * (11 * pc[1] - 5 * pc[0])
check('17.7 calm strike: K = 40 J, chi = 80.86 deg', abs(Kc - 40) < 1e-4 and abs(np.degrees(np.arctan2(Yc, Xc)) - 80.86) < 1e-4)
# Jacobi variation (17.11): with N = W, dL_J/dtheta' = M theta', dL_J/dtheta = dLagr/dtheta
w1_, w2_ = sp.symbols('w1 w2', real=True)
Mt = sp.Matrix([[A, C * sp.cos(t1 - t2)], [C * sp.cos(t1 - t2), B]]); thd = sp.Matrix([w1_, w2_])
V = U1 * (1 - sp.cos(t1)) + U2 * (1 - sp.cos(t2)); W = 2 * (E - V); N = (thd.T * Mt * thd)[0]
LJ = sp.sqrt(W * N); Lag = N / 2 - V
onshell = {E: N / 2 + V}            # N = W  <=>  E = N/2 + V (energy law)
# sqrt(W N) at W = N is sqrt(N^2) = N only for N > 0, which SymPy cannot assume here; so evaluate at random states
rng = np.random.default_rng(1); pv_ = Mt * thd
d1 = [sp.diff(LJ, w) for w in (w1_, w2_)]; d2 = [sp.diff(LJ, q) for q in (t1, t2)]
e1 = e2 = 0.0
for _ in range(20):
    vals = {t1: rng.uniform(-3, 3), t2: rng.uniform(-3, 3), w1_: rng.uniform(-5, 5), w2_: rng.uniform(-5, 5)}
    vals[E] = float((N / 2 + V).subs(vals))                 # put the path on the energy shell, N = W
    e1 = max(e1, max(abs(float(d1[i].subs(vals) - pv_[i].subs(vals))) for i in range(2)))
    e2 = max(e2, max(abs(float(d2[i].subs(vals) - sp.diff(Lag, q).subs(vals))) for i, q in enumerate((t1, t2))))
check("17.11 dL_J/dtheta' = p on the energy shell (20 random states)", e1 < 1e-12, f'largest difference {e1:.1e}')
check('17.11 dL_J/dtheta = dL/dtheta on the energy shell (20 random states)', e2 < 1e-12, f'largest difference {e2:.1e}')
check('17.7 p.dtheta = sqrt(2T) sqrt(dtheta^T M dtheta)', sp.simplify(sp.sqrt(N) * sp.sqrt(N) - N) == 0)
# Hill: Wronskian constant, eigenvalues
s_ = sp.symbols('s'); kap = sp.Function('kappa')(s_); xa, xb = sp.Function('xa')(s_), sp.Function('xb')(s_)
Wr = xa * xb.diff(s_) - xa.diff(s_) * xb
dW = sp.simplify(Wr.diff(s_).subs({xa.diff(s_, 2): -kap * xa, xb.diff(s_, 2): -kap * xb}))
check('17.13 Wronskian is constant, det Phi = 1', dW == 0)
tr = sp.symbols('tr', real=True); L = sp.symbols('Lambda')
roots = sp.solve(L**2 - tr * L + 1, L)
check('17.14 eigenvalues: product 1, sum tr', sp.simplify(roots[0] * roots[1] - 1) == 0 and sp.simplify(roots[0] + roots[1] - tr) == 0)
angs = [np.degrees(np.arccos(x / 2)) for x in (0.4016849467781418, 0.42722037576047645, 0.39890160345028947)]
check('17.14 turn per beat from the stored traces', np.allclose(angs, [78.41377110143141, 77.66599714776105, 78.49515474216228]), ', '.join(f'{a:.2f}' for a in angs))
check('17.14 arccos(0.201) = 78.40 deg', abs(np.degrees(np.arccos(0.201)) - 78.40) < 0.01)
check('17.3 nearest-neighbour slope: curve 1, area 1/2', all(abs(-np.polyfit(np.log([25, 50, 100, 200]), np.log([n**(-1 / Dd) for n in (25, 50, 100, 200)]), 1)[0] - 1 / Dd) < 1e-12 for Dd in (1, 2)))
check('17 problem 4: D = 2', abs(np.log(0.04 / 0.02) / np.log(400 / 100) - 0.5) < 1e-12)
check('17.5 twin height energy U1 (1 - cos 1e-4) ~ 7e-8 J', abs(14.7 * (1 - np.cos(1e-4)) - 7.35e-8) < 1e-10)
check('17.5 beat 163 turns per minute = 2.716 /s', abs(162.97532015010037 / 60 - 2.7162553358350063) < 1e-12)
# cold read P5
w1c = sp.Rational(12, 7) * sp.Rational(-789485, 10**6) - sp.Rational(18, 7) * sp.Rational(3109599, 10**6)
check('17.3 calm strike leaves theta1dot = -9.35 rad/s (branch theta1dot < 0)', abs(float(w1c) + 9.35) < 5e-3, f'{float(w1c):.3f}')
check('17.5 calm twin gap at most e^1.540 = 4.7, at the end e^0.382 = 1.5', abs(np.exp(1.539886) - 4.66) < 0.01 and abs(np.exp(0.382124) - 1.47) < 0.01)
check('17.5 calm worst swing stretch e^2.273 = 9.7 over 58 s', abs(np.exp(2.2726477214746836) - 9.7) < 0.05)
check('17.5 wild: first 8 s ln(1098)/8 = 0.88 /s; 1-59 s 78.70/58 = 1.36 /s; ratio to twins 1.03',
      abs(np.log(1098.2221663906096) / 8 - 0.876) < 1e-3 and abs(78.70136203382724 / 58 - 1.357) < 1e-3 and abs(78.70136203382724 / 58 / 1.3238185045653577 - 1.025) < 1e-3)
tq = sp.symbols('t', real=True); sfun = sp.Function('s')(tq); xi = sp.Function('xi')
xs = sp.Symbol('xs')
print('     chain rule:', sp.diff(xi(sfun), tq, 2))
# in t: xi_tt = xi_ss sdot^2 + xi_s sddot, so xi_ss = (xi_tt - xi_s sddot)/sdot^2: the extra term -(sddot/sdot) xi_t
sd, sdd, xt, xtt, kap = sp.symbols('sd sdd xt xtt kappa')
xss = (xtt - (xt / sd) * sdd) / sd**2
check('17.5 Jacobi equation in t: xi_tt - (sddot/sdot) xi_t + kappa sdot^2 xi = 0', sp.simplify(sp.expand((xss + kap * xs) * sd**2) - (xtt - sdd / sd * xt + kap * sd**2 * xs)) == 0)
Mm = sp.Matrix([[A, C * sp.cos(D)], [C * sp.cos(D), B]]); vv = sp.Matrix(sp.symbols('v1 v2', real=True)); Vv = sp.Symbol('V')
pv = Mm * vv; Tv = (vv.T * Mm * vv)[0] / 2
check('17.4 dual measure: p^T M^-1 p / (2 (E - V)) = 1 on the shell E - V = T', sp.simplify((pv.T * Mm.inv() * pv)[0] / (2 * Tv) - 1) == 0)

# ---------------- appendix A
h = sp.symbols('h', positive=True)
check('A.2 halving the step divides t h^4 by 16', sp.simplify((tt * h**4) / (tt * (h / 2)**4)) == 16)
check('A problem 3: RK4 weights integrate t^2 exactly', sp.simplify(h / 6 * (0 + 2 * (h / 2)**2 + 2 * (h / 2)**2 + h**2) - h**3 / 3) == 0)
check('A problem 2: steps', 958 * 1200 == 1149600 and 3900 * 2400 == 9360000)
check('A.3 controller step T/2400 = 1.108 ms', abs(2.659405430607505 / 2400 * 1e3 - 1.108) < 5e-4 and abs(2.659405430607505 / 2400 / 4 * 1e3 - 0.277) < 5e-4)
Kcorner = sp.Rational(6, 7) * 32**2 - sp.Rational(18, 7) * (-32) * 18 + sp.Rational(24, 7) * 18**2
check('A.4 corner strike (-32, 18) has K = 3469.7 J (page: 3450)', abs(float(Kcorner) - 3469.71) < 0.01, f'{float(Kcorner):.2f} J; 0.14/K = {0.14 / float(Kcorner):.2e}')
check('A.4 1/9600 s is a quarter of the run step 1/2400 s and an eighth of 1/1200 s', sp.Rational(1, 9600) * 4 == sp.Rational(1, 2400) and sp.Rational(1, 9600) * 8 == sp.Rational(1, 1200))

print('\nALL PASS' if ok_all else '\nSOME CHECKS FAILED')
