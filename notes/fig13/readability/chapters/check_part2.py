"""SymPy checks of every equation, number and problem answer in the Part 2 drafts (chapters 5 to 8).

Read-only: no integration of the equations of motion, no data. Each line prints a tag, ok/FAIL and what was checked;
the script exits with 1 on any failure.

    pip install sympy
    python3 notes/fig13/readability/chapters/check_part2.py
"""
import sys
import sympy as sp

FAIL = []


def check(tag, ok, note=''):
    ok = bool(ok)
    print('%-8s %-4s %s' % (tag, 'ok' if ok else 'FAIL', note))
    if not ok:
        FAIL.append(tag)


def same(a, b):
    return sp.simplify(sp.expand(a - b)) == 0


def near(a, b, tol):
    return abs(float(a) - float(b)) <= tol


R = sp.Rational
A, B, C = R(4, 3), R(1, 3), R(1, 2)            # equal rods, kg m^2 (1.5)
U1, U2 = R(147, 10), R(49, 10)                  # J (1.7)
M0 = sp.Matrix([[A, C], [C, B]])
M0i = M0.inv()
detM0 = M0.det()
G = M0i / 2
p1, p2 = sp.symbols('p1 p2', real=True)
pv = sp.Matrix([p1, p2])
K = sp.expand((pv.T * G * pv)[0])
Aa, Bb, Cc = sp.symbols('A B C', positive=True)

# ------------------------------------------------------------------ chapter 5
v = lambda dbar: sp.log(1000 * dbar) / sp.log(1000)
check('5.4', near(sp.solve(sp.Eq(v(sp.Symbol('d', positive=True)), R(1, 2)))[0], 1 / sp.sqrt(1000), 1e-12)
      and near(1 / sp.sqrt(1000), 0.0316, 5e-5), 'v = 1/2  <=>  dbar = 1/sqrt(1000) = 0.0316')
check('5.8', near(sp.log(1000), 6.91, 5e-3), 'ln 1000 = 6.908')
s = sp.Symbol('s', positive=True)
d0, tw = R(1, 10 ** 4), R(20, 3)
dbar = d0 / (s * tw) * (sp.exp(s * tw) - 1)
x = sp.Symbol('x')
check('5.9', same(sp.integrate(d0 * sp.exp(s * x), (x, 0, tw)) / tw, dbar), 'time mean of d0 e^{s t} over t_w')
sig = sp.nsolve(dbar - 1 / sp.sqrt(1000), s, 1.2)
check('5.10', near(sig, 1.17, 5e-3) and near(sig * tw, 7.81, 5e-3) and near(sp.log(1000) / sig, 5.9, 0.05)
      and near(d0 * sp.exp(sig * tw), 0.25, 5e-3), 'sigma = %.4f /s, sigma t_w = %.3f, t* = %.3f s, d(t_w) = %.3f'
      % (sig, sig * tw, sp.log(1000) / sig, d0 * sp.exp(sig * tw)))
check('5.7lin', near(2 * (1 / sp.sqrt(1000) / d0 - 1), 630, 3), 'linear gap: d0(1 + t_w/2t_g) = 0.0316 needs d(t_w)/d0 ~ 630')
check('5.lim', same(sp.limit(dbar, s, 0), d0), 'sigma -> 0: dbar -> d0')
check('5.sm', near(sp.log(1000) / R(1, 2), 13.8, 0.05), 'sigma = 0.5/s parts after ~14 s')
check('5.bur', near(0.6 / sig, 0.5, 0.02), 'burst factor e^0.6 near the border is ~0.5 s')
check('5.pr1', near(sp.log(1000) / R(6, 5), 5.76, 5e-3) and near(sp.exp(R(6, 5)), 3.32, 5e-3), 'problem 1')
check('5.pr2', near(sp.Float(1000) ** R(1, 3) / 1000, 0.01, 1e-9) and near(sp.Float(1000) ** R(2, 3) / 1000, 0.1, 1e-9), 'problem 2')
tt = sp.Symbol('t', positive=True)
check('5.pr3', near(sp.solve(sp.Eq(R(1, 100) * sp.exp(tt), R(99995, 100000) * sp.exp(-tt)), tt)[0], 2.30, 5e-3), 'problem 3')
check('5.pr4', near(sp.log(10) / 2, 1.15, 5e-3), 'problem 4')
check('5.6sm', near(sp.log(10) / 1, 2.3, 5e-2), 'units: factor 10 at sigma = 1/s moves t* by 2.3 s')

# ------------------------------------------------------------------ chapter 6
check('6.1', 2 * U2 == R(98, 10) and 2 * U1 == R(294, 10) and 2 * (U1 + U2) == R(392, 10), '9.8, 29.4, 39.2 J')
th1, th2 = sp.symbols('theta1 theta2', real=True)
V = U1 * (1 - sp.cos(th1)) + U2 * (1 - sp.cos(th2))
check('6.1min', V.subs({th1: 0, th2: sp.pi}) == 2 * U2 and V.subs({th1: sp.pi, th2: 0}) == 2 * U1
      and V.subs({th1: sp.pi, th2: sp.pi}) == 2 * (U1 + U2), 'V at the three poses, V = 0 hanging')
check('6.ell', near(sp.sqrt(R(98, 10)), 3.130, 1e-3) and near(sp.sqrt(R(294, 10) / R(98, 10)), 1.732, 1e-3), 'ellipse scale 1 : 1.73 : 2')
Kn = lambda a, b: K.subs({p1: a, p2: b})
check('6.ex1', near(Kn(R(3556, 1000), 2), 6.26, 5e-3) and near(Kn(-R(3556, 1000), -2), 6.26, 5e-3), 'Example: 6.26 J')
check('6.ex2', near(Kn(R(3556, 1000), -2), 42.84, 5e-3) and near(Kn(-R(3556, 1000), 2), 42.84, 5e-3), 'mirror partners 42.84 J')
check('6.ex3', near(R(6, 7) * R(3556, 1000) ** 2, 10.84, 5e-3) and near(R(18, 7) * R(3556, 1000) * 2, 18.29, 5e-3)
      and near(R(24, 7) * 4, 13.71, 5e-3), 'the three terms')
check('6.pr1', near(sp.sqrt(R(98, 10) * 7 / 6), 3.38, 5e-3) and near(sp.sqrt(R(98, 10) * 7 / 24), 1.69, 5e-3) and A == 4 * B,
      'problem 1: axis crossings, A = 4B')
check('6.pr3', all(near(a, b, 1e-9) for a, b in zip([2 * R(98, 10) * 1, 2 * 2 * R(98, 10), 2 * 3 * R(98, 10)], [R(196, 10), R(392, 10), R(588, 10)])), 'problem 3: point masses 19.6, 39.2, 58.8 J')
check('6.pr4', near(Kn(R(3556, 1000), -2) - Kn(R(3556, 1000), 2), 2 * R(18, 7) * R(3556, 1000) * 2, 1e-9), 'problem 4')

# ------------------------------------------------------------------ chapter 7
check('7.0', detM0 == R(7, 36) and M0i == R(36, 7) * sp.Matrix([[R(1, 3), -R(1, 2)], [-R(1, 2), R(4, 3)]]), 'det M0, M0^-1')
w01 = M0i * sp.Matrix([0, 1])
check('7.1', w01 == sp.Matrix([-R(18, 7), R(48, 7)]) and near(w01[0], -2.57, 5e-3) and near(w01[0] + w01[1], 4.29, 5e-3),
      'twist of the lower rod: (-18/7, 48/7); elbow -2.57, tip +4.29 m/s')
M0g = sp.Matrix([[Aa, Cc], [Cc, Bb]])
check('7.1g', same((M0g.inv() * sp.Matrix([0, 1]))[0], -Cc / (Aa * Bb - Cc ** 2)), 'general: -C/(AB - C^2)')
w10 = M0i * sp.Matrix([1, 0])
check('7.1b', w10 == sp.Matrix([R(12, 7), -R(18, 7)]), 'twist of the upper rod: (12/7, -18/7)')
check('7.2', (M0i * sp.Matrix([R(3, 2), 1]))[0] == 0 and (M0i * sp.Matrix([R(3, 2), 1]))[1] == 3, 'strike (1.5, 1): upper still, lower 3 rad/s')
check('7.3', G == sp.Matrix([[R(6, 7), -R(9, 7)], [-R(9, 7), R(24, 7)]]), 'G')
b, g11, g12, g22 = sp.symbols('beta g11 g12 g22', real=True)
Rb = sp.Matrix([[sp.cos(b), -sp.sin(b)], [sp.sin(b), sp.cos(b)]])
off = (Rb.T * sp.Matrix([[g11, g12], [g12, g22]]) * Rb)[0, 1]
check('7.4a', same(sp.expand_trig(off), sp.expand_trig(g12 * sp.cos(2 * b) - (g11 - g22) / 2 * sp.sin(2 * b))), 'off-diagonal after a turn')
check('7.4', same(2 * G[0, 1] / (G[0, 0] - G[1, 1]), 1) and same(2 * C / (A - B), 1), 'tan 2beta = 1, = 2C/(A-B)')
Gg = M0g.inv() / 2
check('7.4g', same(2 * Gg[0, 1] / (Gg[0, 0] - Gg[1, 1]), 2 * Cc / (Aa - Bb)), 'general tan 2beta = 2C/(A-B)')
ev = sorted(G.eigenvals().keys(), key=lambda e: float(e))
check('7.5', same(ev[0], (15 - 9 * sp.sqrt(2)) / 7) and same(ev[1], (15 + 9 * sp.sqrt(2)) / 7)
      and near(ev[0], 0.3246, 5e-5) and near(ev[1], 3.961, 5e-4), 'G+- = (15 +- 9 sqrt2)/7')
check('7.5d', G.det() == R(9, 7) and G.det() == 1 / (4 * detM0) and G.trace() == R(30, 7), 'det G = 9/7 = 1/(4 det M0), trace 30/7')
u225 = sp.Matrix([sp.cos(sp.pi / 8), sp.sin(sp.pi / 8)])
check('7.6', same((u225.T * G * u225)[0], ev[0]) and near(sp.sqrt(ev[1] / ev[0]), 3.49, 5e-3), 'long axis at 22.5 deg, ratio 3.49')
check('7.6p', near(sp.sqrt(R(98, 10) / ev[0]), 5.49, 5e-3) and near(sp.sqrt(R(98, 10) / ev[1]), 1.57, 5e-3), 'pupil semi-axes')
check('7.7', same(G[0, 1] / sp.sqrt(G[0, 0] * G[1, 1]), -R(3, 4)) and same(-C / sp.sqrt(A * B), -R(3, 4))
      and near(sp.acos(-R(3, 4)) * 180 / sp.pi, 138.6, 0.05), 'cos eta = -3/4, 138.6 deg')
check('7.8', same(K, R(6, 7) * (p1 - R(3, 2) * p2) ** 2 + R(3, 2) * p2 ** 2), 'K = 6/7 (p1 - 3/2 p2)^2 + 3/2 p2^2')
Kg = sp.expand((pv.T * Gg * pv)[0])
check('7.8g', same(Kg, Bb / (2 * (Aa * Bb - Cc ** 2)) * (p1 - Cc / Bb * p2) ** 2 + p2 ** 2 / (2 * Bb)), 'general completed square')
w1, w2 = sp.symbols('w1 w2')
check('7.25', same((A * w1 + C * w2) - C / B * (C * w1 + B * w2), R(7, 12) * w1), 'p1 - (C/B) p2 = (7/12) theta1dot')
check('7.chk', near(Kn(R(303, 100), R(403, 100)), 32.15, 5e-3)
      and near(R(6, 7) * (R(303, 100) - R(3, 2) * R(403, 100)) ** 2 + R(3, 2) * R(403, 100) ** 2, 32.15, 5e-3), 'K(3.03, 4.03) both ways')
check('7.pr1', near(w10[0] + w10[1], -0.857, 5e-4), 'problem 1: tip -0.857 m/s')
check('7.pr2', (M0i * sp.Matrix([8, 3]))[1] == 0 and near(sp.atan(R(3, 8)) * 180 / sp.pi, 20.6, 0.05), 'problem 2: p2 = 3/8 p1, 20.6 deg')
A3 = R(1, 4) + R(1, 12) + 3; B3 = 3 * (R(1, 4) + R(1, 12)); C3 = R(3, 2)
check('7.pr3', A3 == R(10, 3) and B3 == 1 and same(2 * C3 / (A3 - B3), R(9, 7)) and near(sp.atan(R(9, 7)) / 2 * 180 / sp.pi, 26.1, 0.05),
      'problem 3: m2 = 3 kg, beta = 26.1 deg')
u1125 = sp.Matrix([sp.cos(5 * sp.pi / 8), sp.sin(5 * sp.pi / 8)])
check('7.pr4', same((u1125.T * G * u1125)[0], ev[1]), 'problem 4: 112.5 deg gives G+')

# ------------------------------------------------------------------ chapter 8
u = sp.Symbol('u')
ns = sp.Matrix([1, 1])
nb = sp.Matrix([u, 1 + u])
cross = (ns.T * M0g * nb)[0]
usol = sp.solve(cross, u)[0]
Is = Aa + Bb + 2 * Cc
check('8.3', same(usol, -(Bb + Cc) / Is), 'u = -(B+C)/I_s')
phi = th1 - usol * (th2 - th1)
check('8.3p', same(phi, ((Aa + Cc) * th1 + (Bb + Cc) * th2) / Is), 'phi = [(A+C)th1 + (B+C)th2]/I_s')
nbs = nb.subs(u, usol)
check('8.3n', same(nbs[0].subs({Aa: A, Bb: B, Cc: C}), -R(5, 16)) and same(nbs[1].subs({Aa: A, Bb: B, Cc: C}), R(11, 16)),
      'n_b = (-5/16, 11/16)')
Ib = sp.simplify((nbs.T * M0g * nbs)[0])
check('8.4', same(Ib, (Aa * Bb - Cc ** 2) / Is) and same(Ib.subs({Aa: A, Bb: B, Cc: C}), R(7, 96))
      and same(Is.subs({Aa: A, Bb: B, Cc: C}), R(8, 3)), 'I_b = det M0/I_s = 7/96, I_s = 8/3')
check('8.4x', same(sp.expand(Aa * (Bb + Cc) ** 2 - 2 * Cc * (Bb + Cc) * (Aa + Cc) + Bb * (Aa + Cc) ** 2),
                   sp.expand((Aa * Bb - Cc ** 2) * Is)), 'numerator = (AB - C^2) I_s')
W = sp.Matrix.hstack(ns, nbs)
check('8.4w', sp.simplify(W.det()) == 1 and same(sp.simplify((W.T * M0g * W)[0, 1]), 0), 'det W = 1, W^T M0 W diagonal')
pphi = (W.T * pv)
check('8.5', same(pphi[0], p1 + p2) and same(pphi[1].subs({Aa: A, Bb: B, Cc: C}), (11 * p2 - 5 * p1) / 16), 'L, p_Delta')
T = sp.Matrix([[1 / sp.sqrt(2 * R(8, 3)), 1 / sp.sqrt(2 * R(8, 3))],
               [-R(5, 16) / sp.sqrt(2 * R(7, 96)), R(11, 16) / sp.sqrt(2 * R(7, 96))]])
T_page = sp.Matrix([[sp.sqrt(3) / 4, sp.sqrt(3) / 4], [-5 * sp.sqrt(21) / 28, 11 * sp.sqrt(21) / 28]])
check('8.7', sp.simplify(T - T_page) == sp.zeros(2) and near(T[1, 0], -0.8183, 5e-5) and near(T[1, 1], 1.8003, 5e-5)
      and near(T[0, 0], 0.4330, 5e-5), 'T entries')
check('8.6', sp.simplify(T.T * T - G) == sp.zeros(2), 'T^T T = G, so K = X^2 + Y^2')
check('8.6g', same(sp.expand(((pphi[0]) ** 2 / (2 * Is) + pphi[1] ** 2 / (2 * Ib)) - Kg), 0), 'K = L^2/2I_s + p_D^2/2I_b, any rods')
Ti_page = sp.Matrix([[11 * sp.sqrt(3) / 12, -sp.sqrt(21) / 12], [5 * sp.sqrt(3) / 12, sp.sqrt(21) / 12]])
check('8.8', same(T.det(), 3 / sp.sqrt(7)) and near(T.det(), 1.134, 5e-4) and sp.simplify(T.inv() - Ti_page) == sp.zeros(2),
      'det T = 3/sqrt7, inverse')
check('8.8n', near(Ti_page[0, 0], 1.5877, 5e-5) and near(Ti_page[0, 1], -0.3819, 5e-5) and near(Ti_page[1, 0], 0.7217, 5e-5), 'inverse numbers')
check('8.8s', (M0 * ns) == sp.Matrix([R(11, 6), R(5, 6)]) and near(sp.atan(R(5, 11)) * 180 / sp.pi, 24.4, 0.05)
      and (sp.Matrix([[11, 5]]) * G * sp.Matrix([-1, 1]))[0] == 0 and (G * sp.Matrix([-1, 1])) == sp.Matrix([-R(15, 7), R(33, 7)]),
      'pure spin (11,5) at 24.4 deg, G-orthogonal to pure fold (-1,1)')
check('8.8L', same((T * sp.Matrix([11, 5]))[1], 0) and same((T * sp.Matrix([-1, 1]))[0], 0), 'Y = 0 on pure spin, X = 0 on pure fold')
S = sp.Matrix([[1, -R(3, 2)], [0, 1]])
Dg = sp.diag(sp.sqrt(R(6, 7)), sp.sqrt(R(3, 2)))
check('8.9a', sp.simplify((Dg * S).T * (Dg * S) - G) == sp.zeros(2), '(diag S)^T (diag S) = G')
Rot = sp.simplify(T * (Dg * S).inv())
Rot_page = sp.Matrix([[sp.sqrt(14) / 8, 5 * sp.sqrt(2) / 8], [-5 * sp.sqrt(2) / 8, sp.sqrt(14) / 8]])
check('8.9', sp.simplify(Rot - Rot_page) == sp.zeros(2) and sp.simplify(Rot.T * Rot) == sp.eye(2) and sp.simplify(Rot.det()) == 1
      and near(sp.atan2(Rot[1, 0], Rot[0, 0]) * 180 / sp.pi, -62.11, 0.01), 'Rot orthogonal, det +1, angle -62.11 deg')
check('8.9d', same(T.det() / (Dg.det() * S.det()), 1) and same(Dg.det(), sp.sqrt(R(9, 7))), 'det Rot = (3/sqrt7)/sqrt(9/7)')
pex = sp.Matrix([R(303, 100), R(403, 100)])
XY = T * pex
L_ex = pex[0] + pex[1]
pD_ex = (11 * pex[1] - 5 * pex[0]) / 16
check('8.10a', near(L_ex, 7.06, 1e-9) and near(pD_ex, 1.824, 5e-4) and near(L_ex ** 2 / (2 * R(8, 3)), 9.35, 5e-3)
      and near(pD_ex ** 2 / (2 * R(7, 96)), 22.81, 5e-3), 'Example: L, p_D, X^2, Y^2')
check('8.10b', near(XY[0], 3.057, 5e-4) and near(XY[1], 4.776, 5e-4) and near(sp.atan2(XY[1], XY[0]) * 180 / sp.pi, 57.4, 0.05)
      and near((M0i * pex)[0], -5.17, 5e-3) and near(sum(M0i * pex), 14.67, 5e-3), 'Example: X, Y, 57.4 deg, speeds')
r = R(5, 11)
check('8.10', (M0i * sp.Matrix([1, r]))[0] == (M0i * sp.Matrix([1, r]))[1] == R(36, 7) * R(7, 66)
      and same((1 + r) / sp.sqrt(2 * R(8, 3)), 4 * sp.sqrt(3) / 11) and near(4 * sp.sqrt(3) / 11, 0.630, 5e-4)
      and same((T * sp.Matrix([1, r]))[1], 0), 'hammer at r = 5/11 l: pure spin, X = 0.630 J l')
ell = sp.Symbol('ell')
pm = sp.Matrix([-ell, ell])
check('8.11', same((W.T * pm)[1].subs({Aa: A, Bb: B, Cc: C}), ell) and same((T * pm)[0], 0)
      and same((T * pm)[1], 4 * sp.sqrt(21) / 7 * ell) and near(4 * sp.sqrt(21) / 7, 2.62, 5e-3), 'motor: X = 0, Y = 2.62 ell')
check('8.11g', same((W.T * pm)[1], ell), 'motor: p_Delta = ell for any rods')
check('8.12', same(sp.expand((pv.T * sp.Matrix([[Aa, 0], [0, Bb]]).inv() * pv)[0] / 2), p1 ** 2 / (2 * Aa) + p2 ** 2 / (2 * Bb)), 'C = 0 energy')
check('8.chkd', same(sp.sqrt(3) / 4 * 11 * sp.sqrt(21) / 28 + sp.sqrt(3) / 4 * 5 * sp.sqrt(21) / 28, 3 / sp.sqrt(7)), 'det T by hand')
check('8.chkC', same(usol.subs(Cc, 0), -Bb / (Aa + Bb)) and same(Ib.subs(Cc, 0), Aa * Bb / (Aa + Bb)), 'no tie: u, I_b')
check('8.pr1', near(sp.atan2(-T[1, 0], T[0, 0]) * 180 / sp.pi, 62.11, 0.01) and S * sp.Matrix([1, 0]) == sp.Matrix([1, 0]),
      'problem 1: (1,0) at 62.11 deg; shear keeps the p1 axis')
check('8.pr2', nbs.subs({Aa: A, Bb: B, Cc: C}) == sp.Matrix([-R(5, 16), R(11, 16)]), 'problem 2: 5 : 11')
Ap, Bp, Cp = 2, 1, 1
check('8.pr3', same(usol.subs({Aa: Ap, Bb: Bp, Cc: Cp}), -R(2, 5)) and Is.subs({Aa: Ap, Bb: Bp, Cc: Cp}) == 5
      and same(Ib.subs({Aa: Ap, Bb: Bp, Cc: Cp}), R(1, 5)) and R(Bp + Cp, Ap + Cp) == R(2, 3), 'problem 3: point masses')
check('8.pr4', R(3, 16) + R(75, 112) == R(6, 7) and R(3, 16) - R(165, 112) == -R(9, 7) and R(3, 16) + R(363, 112) == R(24, 7),
      'problem 4: T^T T = G by entries')

print('\n%d failures' % len(FAIL) + (': ' + ', '.join(FAIL) if FAIL else ''))
sys.exit(1 if FAIL else 0)
