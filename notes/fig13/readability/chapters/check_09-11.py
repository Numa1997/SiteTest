"""Symbolic checks for the drafts of chapters 9, 10 and 11 (part 3 of the Fig. 13 story).

Algebra only: no integration of the motion, no data. Every line prints PASS or FAIL and the
script exits with 1 on any failure. Run: python3 notes/fig13/readability/chapters/check_09-11.py
"""
import sys
import sympy as sp

fails = 0


def check(tag, ok, note):
    global fails
    ok = bool(ok)
    fails += (not ok)
    print(('PASS ' if ok else 'FAIL ') + tag.ljust(10) + ' ' + note)


def near(a, b, tol):
    return abs(float(a) - float(b)) <= tol


A, B, C, U1, U2 = sp.symbols('A B C U1 U2', positive=True)
th1, De, th1d, Ded, c = sp.symbols('theta1 Delta theta1dot Deltadot c', real=True)
co = sp.cos(De)

# ---------------- chapter 9 ----------------
# (9.2) T in (theta1, Delta)
th2d = th1d + Ded
T = sp.Rational(1, 2) * A * th1d**2 + sp.Rational(1, 2) * B * th2d**2 + C * co * th1d * th2d
I = A + B + 2 * C * co
T29 = sp.Rational(1, 2) * (I * th1d**2 + 2 * (B + C * co) * th1d * Ded + B * Ded**2)
check('9.2', sp.simplify(T - T29) == 0, 'T = 1/2[I(D) th1d^2 + 2(B + C cosD) th1d Dd + B Dd^2]')
# (9.3) L = dT/dth1d = p1 + p2
p1 = A * th1d + C * co * th2d
p2 = C * co * th1d + B * th2d
L = sp.diff(T29, th1d)
check('9.3', sp.simplify(L - (p1 + p2)) == 0, 'dT/d(theta1dot) at fixed Delta = p1 + p2 = L')
# (9.4) completing the square
Ib = (A * B - C**2 * co**2) / I
E94 = L**2 / (2 * I) + sp.Rational(1, 2) * Ib * Ded**2
check('9.4', sp.simplify(T29 - E94) == 0, 'T = L^2/2I(D) + 1/2 I_b(D) Dd^2 with I_b(D) = det M(D)/I(D)')
check('9.4b', sp.expand(B * I - (B + C * co)**2 - (A * B - C**2 * co**2)) == 0, 'B I - (B + C c)^2 = AB - C^2 c^2')
# I(pi) = e^T M(pi) e
Mpi = sp.Matrix([[A, -C], [-C, B]])
e = sp.Matrix([1, 1])
check('9.If', sp.simplify((e.T * Mpi * e)[0] - (A + B - 2 * C)) == 0, 'I_f = e^T M(pi) e = A + B - 2C')

# equal rods
Ae, Be, Ce = sp.Rational(4, 3), sp.Rational(1, 3), sp.Rational(1, 2)
Is, If = Ae + Be + 2 * Ce, Ae + Be - 2 * Ce
check('9.Is', Is == sp.Rational(8, 3) and If == sp.Rational(2, 3), 'I_s = 8/3, I_f = 2/3, ratio 4')
q1, q2 = sp.symbols('p1 p2', real=True)
K = sp.Rational(6, 7) * q1**2 - sp.Rational(18, 7) * q1 * q2 + sp.Rational(24, 7) * q2**2
fold = sp.expand(28 * (K - (q1 + q2)**2 / (2 * If)))
check('9.6', sp.expand(fold - (3 * q1**2 - 114 * q1 * q2 + 75 * q2**2)) == 0,
      '28(K - L^2/2I_f) = 3p1^2 - 114 p1p2 + 75 p2^2')
r = sp.symbols('r')
roots = sp.solve(3 * r**2 - 114 * r + 75, r)
check('9.7', set(sp.simplify(x) for x in roots) == {19 - 4 * sp.sqrt(21), 19 + 4 * sp.sqrt(21)},
      'lines p1 = (19 -/+ 4 sqrt21) p2')
check('9.7n', near(19 - 4 * sp.sqrt(21), 0.6697, 5e-5) and near(19 + 4 * sp.sqrt(21), 37.330, 5e-4),
      '0.6697 and 37.330')
check('9.7a', near(sp.atan(1 / (19 - 4 * sp.sqrt(21))) * 180 / sp.pi, 56.19, 5e-3)
      and near(sp.atan(1 / (19 + 4 * sp.sqrt(21))) * 180 / sp.pi, 1.534, 5e-4),
      'angles above the p1 axis 56.19 deg and 1.534 deg (0.9807 and 0.0268 rad)')
check('9.7s', 3 * 0 - 0 + 75 > 0 and 3 - 114 + 75 < 0, 'p = (0,1) folds, p = (1,1) does not')
# straightening map (21) and the angle chi of the two lines
s3, s21 = sp.sqrt(3), sp.sqrt(21)
Tm = sp.Matrix([[s3 / 4, s3 / 4], [-5 * s21 / 28, 11 * s21 / 28]])
check('9.T', sp.simplify(Tm.T * Tm - sp.Matrix([[sp.Rational(6, 7), -sp.Rational(9, 7)],
                                                 [-sp.Rational(9, 7), sp.Rational(24, 7)]])) == sp.zeros(2),
      'T^T T = G, so K = X^2 + Y^2')
for rr, want in [(19 - 4 * s21, 60), (19 + 4 * s21, -60)]:
    X, Y = Tm * sp.Matrix([rr, 1])
    ang = sp.atan2(sp.simplify(Y), sp.simplify(X)) * 180 / sp.pi
    check('9.8', sp.simplify(sp.tan(sp.atan2(Y, X)) - sp.sqrt(3) * sp.sign(want)) == 0 and near(ang, want, 1e-9),
          'line p1 = %.4f p2 is at chi = %+d deg exactly' % (float(rr), want))
# chi condition: E > (I_s/I_f) X^2  <=>  cos^2 chi < I_f/I_s
chi = sp.symbols('chi')
check('9.9', sp.simplify(sp.Rational(1, 4) - sp.cos(sp.pi / 3)**2) == 0, 'cos^2 60 deg = 1/4 = I_f/I_s')

# blow bound (Example of section 1.11: theta-dot = (-5.17, 19.84) rad/s)
U1e, U2e = 14.7, 4.9
w1, w2, tb = 5.17, 19.84, 1e-3
S = U1e * w1 + U2e * w2
check('9.blow', near(S * tb**2 / 4, 4.33e-5, 5e-7), 'constant-force bound (U1|w1| + U2|w2|) t_b^2/4 = %.3g' % (S * tb**2 / 4))
check('9.blow2', near(S * tb**2 / 2, 8.66e-5, 5e-7), 'impulse-at-once bound t_b^2/2 = %.3g' % (S * tb**2 / 2))
check('9.blow3', near((U1e * (-w1) + U2e * w2) * tb**2 / 2, 1.06e-5, 5e-8),
      'impulse at once, signed: %.3g (check-note.md: 1.06e-5)' % ((U1e * (-w1) + U2e * w2) * tb**2 / 2))
check('9.blow4', near((U1e * (-w1) + U2e * w2) * tb**2 / 6, 3.5e-6, 5e-8),
      'constant force, signed: %.3g (check-note.md: 3.5e-6)' % ((U1e * (-w1) + U2e * w2) * tb**2 / 6))
# the strike's speeds
M0 = sp.Matrix([[Ae, Ce], [Ce, Be]])
w = M0.inv() * sp.Matrix([3.03, 4.03])
check('9.w', near(w[0], -5.17, 5e-3) and near(w[1], 19.84, 5e-3), 'speeds of the strike (3.03, 4.03): (-5.17, 19.84) rad/s')

# Example 9.1
Tinv = Tm.inv()
for chid, pexp, ratio in [(55, (3.781, 4.596), 3.04), (65, (2.055, 4.118), 5.60)]:
    cr = sp.pi * chid / 180
    XY = sp.Matrix([sp.sqrt(40) * sp.cos(cr), sp.sqrt(40) * sp.sin(cr)])
    pp = Tinv * XY
    check('Ex9.1', near(pp[0], pexp[0], 5e-4) and near(pp[1], pexp[1], 5e-4) and near(1 / sp.cos(cr)**2, ratio, 5e-3),
          'chi = %d: X = %.3f, Y = %.3f, p = (%.3f, %.3f), E/X^2 = %.2f' % (chid, XY[0], XY[1], pp[0], pp[1], 1 / sp.cos(cr)**2))
cr = sp.pi * 55 / 180
Iturn = Is * sp.cos(cr)**2
cosD = Iturn - sp.Rational(5, 3)
check('Ex9.1b', near(Iturn, 0.877, 5e-4) and near(cosD, -0.789, 5e-4) and near(sp.acos(cosD) * 180 / sp.pi, 142.1, 0.05),
      'turning bend: I = %.3f, cos D = %.3f, D = %.1f deg' % (Iturn, cosD, sp.acos(cosD) * 180 / sp.pi))
# 55 deg strike is on the no-fold side of (9.6)
pp55 = Tinv * sp.Matrix([sp.sqrt(40) * sp.cos(cr), sp.sqrt(40) * sp.sin(cr)])
check('Ex9.1c', float(3 * pp55[0]**2 - 114 * pp55[0] * pp55[1] + 75 * pp55[1]**2) < 0, '55 deg strike fails (9.6): a ring')
# bend speed at the fold for the 65 deg strike (problem 9.2)
Ibpi = (Ae * Be - Ce**2) / If
check('9.Ibpi', Ibpi == sp.Rational(7, 24), 'I_b(pi) = 7/24 kg m^2 for equal rods')
c65 = sp.cos(sp.pi * 65 / 180)
spare = 40 - 4 * 40 * c65**2
Dd = sp.sqrt(2 * spare / Ibpi)
check('Pr9.2', near(spare, 11.42, 5e-3) and near(Dd, 8.85, 5e-3), 'spare energy at the fold %.2f J, bend speed %.2f rad/s' % (spare, Dd))
# Example 7.1 strike direction chi
XY = Tm * sp.Matrix([3.03, 4.03])
check('9.ex71', near(sp.atan2(XY[1], XY[0]) * 180 / sp.pi, 57.4, 0.05), 'strike (3.03, 4.03) at chi = %.2f deg' % (sp.atan2(XY[1], XY[0]) * 180 / sp.pi))
# separatrix: hilltop near Delta = pi
x = sp.symbols('x')
Ix = sp.series((A + B + 2 * C * sp.cos(sp.pi + x)), x, 0, 3).removeO()
check('9.hill', sp.simplify(Ix - (A + B - 2 * C + C * x**2)) == 0, 'I(pi + x) = I_f + C x^2 + O(x^4)')
Lsym = sp.symbols('L', positive=True)
floor = sp.series(Lsym**2 / (2 * (A + B - 2 * C + C * x**2)), x, 0, 3).removeO()
If_s = A + B - 2 * C
check('9.hill2', sp.simplify(floor - (Lsym**2 / (2 * If_s) - Lsym**2 * C * x**2 / (2 * If_s**2))) == 0,
      'floor L^2/2I = L^2/2I_f - (L^2 C/2I_f^2) x^2 + O(x^4)')
check('9.rate', sp.sqrt(Ce / Ibpi) == sp.sqrt(sp.Rational(12, 7)) and near(sp.sqrt(sp.Rational(12, 7)) / If, 1.964, 5e-4),
      'rate (|L|/I_f) sqrt(C/I_b(pi)) = %.3f |L| per kg m^2/s for equal rods' % (sp.sqrt(sp.Rational(12, 7)) / If))
# gravity's push at the fold turns at the spin rate L/I_f; ratio to the hilltop rate is free of L (and so of E)
check('9.ratio', sp.sqrt(Ibpi / Ce) == sp.sqrt(sp.Rational(7, 12)) and near(sp.sqrt(sp.Rational(7, 12)), 0.7638, 1e-4),
      'push frequency / hilltop rate = sqrt(I_b(pi)/C) = %.4f for equal rods, the same at every energy' % sp.sqrt(sp.Rational(7, 12)))
# crossing time of the hilltop: int dx / sqrt(k^2 x^2 + a) = asinh(k x / sqrt a)/k
k_, a_, x0 = sp.symbols('k a x0', positive=True)
check('9.log', sp.simplify(sp.diff(sp.asinh(k_ * x / sp.sqrt(a_)) / k_, x) - 1 / sp.sqrt(k_**2 * x**2 + a_)) == 0,
      'd/dx asinh(kx/sqrt a)/k = 1/sqrt(k^2x^2 + a): crossing time ~ (1/k) ln(1/a)')
# point masses, problem 9.1
Ap, Bp, Cp = 2, 1, 1
check('Pr9.1', near(sp.acos(sp.sqrt(sp.Rational(Ap + Bp - 2 * Cp, Ap + Bp + 2 * Cp))) * 180 / sp.pi, 63.43, 5e-3),
      'two equal point masses: I_s = 5, I_f = 1, chi_s = 63.43 deg')
# epsilon
check('9.eps', near(39.2 / 196, 0.2, 1e-12) and near(39.2 / 600, 0.0653, 5e-5), 'eps = 39.2 J/E: 0.2 at 196 J, 0.065 at 600 J')

# ---------------- chapter 10 ----------------
m1, m2, l1, l2, g = sp.symbols('m1 m2 l1 l2 g', positive=True)
mu, lam = sp.symbols('mu lambda', positive=True)
Ag = m1 * (l1 / 2)**2 + m1 * l1**2 / 12 + m2 * l1**2
Bg = m2 * (l2 / 2)**2 + m2 * l2**2 / 12
Cg = m2 * l1 * l2 / 2
U1g = g * (m1 * l1 / 2 + m2 * l1)
U2g = g * m2 * l2 / 2
check('10.1', sp.simplify(Ag - l1**2 * (m1 + 3 * m2) / 3) == 0 and sp.simplify(Bg - m2 * l2**2 / 3) == 0
      and sp.simplify(U1g - g * l1 * (m1 + 2 * m2) / 2) == 0, 'uniform rods: A, B, C, U1, U2')
sub = {m2: mu * m1, l2: lam * l1}
Ad = sp.simplify(Ag.subs(sub) / (m1 * l1**2)); Bd = sp.simplify(Bg.subs(sub) / (m1 * l1**2))
Cd = sp.simplify(Cg.subs(sub) / (m1 * l1**2))
U1d = sp.simplify(U1g.subs(sub) / (m1 * g * l1)); U2d = sp.simplify(U2g.subs(sub) / (m1 * g * l1))
check('10.4', sp.simplify(Ad - (1 + 3 * mu) / 3) == 0 and sp.simplify(Bd - mu * lam**2 / 3) == 0
      and sp.simplify(Cd - mu * lam / 2) == 0 and sp.simplify(U1d - (1 + 2 * mu) / 2) == 0
      and sp.simplify(U2d - mu * lam / 2) == 0, '(36): A, B, C, U1, U2 in units m1 l1^2 and m1 g l1')
# the units: H = m1 g l1 Htilde and Hamilton's equations keep their form
t0 = sp.sqrt(l1 / g)
check('10.2', sp.simplify((m1 * l1**2 / t0)**2 / (m1 * l1**2) - m1 * g * l1) == 0,
      '(momentum unit)^2/(inertia unit) = m1 g l1: both terms of H scale alike')
check('10.3', sp.simplify((m1 * g * l1) / (m1 * l1**2 / t0) - 1 / t0) == 0
      and sp.simplify((m1 * g * l1) / ((m1 * l1**2 / t0) / t0)) == 1,
      'dtheta/dt and dp/dt pick up the same factors as dH/dp and dH/dtheta')
# (37)
detd = sp.factor(Ad * Bd - Cd**2)
check('10.det', sp.simplify(detd - mu * lam**2 * (4 + 3 * mu) / 36) == 0, 'AB - C^2 = mu lam^2 (4 + 3 mu)/36')
Kd = (Bd * q1**2 - 2 * Cd * q1 * q2 + Ad * q2**2) / (2 * detd)
K37 = 6 * (lam**2 * mu * q1**2 - 3 * lam * mu * q1 * q2 + (1 + 3 * mu) * q2**2) / (lam**2 * mu * (4 + 3 * mu))
check('10.5', sp.simplify(Kd - K37) == 0 and sp.simplify(K37.subs({mu: 1, lam: 1}) - K) == 0, '(37) and its equal-rod value')
# (38)
check('10.6', sp.simplify(2 * U2d - mu * lam) == 0 and sp.simplify(2 * (U1d + U2d) - (1 + 2 * mu + mu * lam)) == 0,
      '(38) thresholds mu lam, 1 + 2mu, 1 + 2mu + mu lam')
# (39) weight 1 + u = (A + C)/I_s
Isd = Ad + Bd + 2 * Cd; Ifd = Ad + Bd - 2 * Cd
onepu = (Ad + Cd) / Isd
check('10.7', sp.simplify(onepu - (2 + 3 * (2 + lam) * mu) / (2 + 2 * (3 + 3 * lam + lam**2) * mu)) == 0
      and onepu.subs({mu: 1, lam: 1}) == sp.Rational(11, 16), '(39): 1 + u = (A + C)/I_s, 11/16 for equal rods')
# p_Delta = (1+u) p2 + u p1 = ((A+C) p2 - (B+C) p1)/I_s
u = -(Bd + Cd) / Isd
check('10.7b', sp.simplify((1 + u) - onepu) == 0, 'u = -(B + C)/I_s and 1 + u = (A + C)/I_s agree')
check('10.8', sp.simplify(Cd / Bd - 3 / (2 * lam)) == 0, '(40) shear C/B = 3/(2 lam)')
# tilt: rotate a symmetric matrix [[a,b],[b,c]] by beta: off-diagonal = (c-a) s c + b (c^2 - s^2)
a_, b_, c_, be = sp.symbols('a b c beta', real=True)
Rm = sp.Matrix([[sp.cos(be), -sp.sin(be)], [sp.sin(be), sp.cos(be)]])
Mq = sp.Matrix([[a_, b_], [b_, c_]])
off = sp.simplify((Rm.T * Mq * Rm)[0, 1])
check('10.9', sp.simplify(off - (sp.Rational(1, 2) * (c_ - a_) * sp.sin(2 * be) + b_ * sp.cos(2 * be))) == 0,
      'off-diagonal after a turn by beta: 1/2 (c - a) sin 2beta + b cos 2beta')
# for G = [[B, -C], [-C, A]]/(2 det): tan 2beta = 2b/(a - c) = 2C/(A - B)
check('10.9b', sp.simplify((2 * (-C)) / (B - A) - 2 * C / (A - B)) == 0, 'G gives tan 2beta = 2C/(A - B)')
tan2b = sp.simplify(2 * Cd / (Ad - Bd))
check('10.10', sp.simplify(tan2b - 3 * mu * lam / (1 + 3 * mu - mu * lam**2)) == 0 and tan2b.subs({mu: 1, lam: 1}) == 1,
      'tan 2beta = 3 mu lam/(1 + 3mu - mu lam^2); 22.5 deg for equal rods')
# m(beta) along (cos, sin) for M0 is largest at the angle with sin 2beta > 0 when C > 0
mb = A * sp.cos(be)**2 + 2 * C * sp.sin(be) * sp.cos(be) + B * sp.sin(be)**2
check('10.10b', sp.simplify(mb - ((A + B) / 2 + (A - B) / 2 * sp.cos(2 * be) + C * sp.sin(2 * be))) == 0,
      'p-direction inertia m(beta) = (A+B)/2 + (A-B)/2 cos 2beta + C sin 2beta')
def tilt_deg(mv, lv):
    t = 3 * mv * lv / (1 + 3 * mv - mv * lv**2)
    twob = sp.atan2(3 * mv * lv, 1 + 3 * mv - mv * lv**2)
    return float(twob * 90 / sp.pi)
mus = [sp.Rational(1, 4), sp.Rational(1, 2), 1, 2, 4]
tq = [tilt_deg(m_, sp.Rational(1, 4)) for m_ in mus]
t4 = [tilt_deg(m_, 4) for m_ in mus]
check('10.11', 2.5 < min(tq) and max(tq) < 7.5, 'lam = 1/4: tilt from %.1f to %.1f deg over mu 1/4..4' % (min(tq), max(tq)))
check('10.11b', 62.5 < min(t4) and max(t4) < 68.5, 'lam = 4: tilt from %.1f to %.1f deg over mu 1/4..4' % (min(t4), max(t4)))
# (41)
cos2 = sp.simplify(Ifd / Isd)
check('10.12', sp.simplify(cos2 - (1 + 3 * mu + mu * lam**2 - 3 * mu * lam) / (1 + 3 * mu + mu * lam**2 + 3 * mu * lam)) == 0,
      '(41) cos^2 chi_s = I_f/I_s')
check('10.12b', sp.discriminant(lam**2 - 3 * lam + 3, lam) == -3, 'lam^2 - 3 lam + 3 has discriminant -3: no real root')
table = {('1/4', '1/4'): 26.0, ('1/4', '1/2'): 35.8, ('1/4', '1'): 47.6, ('1/4', '2'): 57.2, ('1/4', '4'): 55.9,
         ('1/2', '1/4'): 30.5, ('1/2', '1/2'): 41.8, ('1/2', '1'): 54.7, ('1/2', '2'): 63.4, ('1/2', '4'): 58.5,
         ('1', '1/4'): 33.9, ('1', '1/2'): 46.2, ('1', '1'): 60.0, ('1', '2'): 67.8, ('1', '4'): 60.0,
         ('2', '1/4'): 36.1, ('2', '1/2'): 49.1, ('2', '1'): 63.4, ('2', '2'): 70.5, ('2', '4'): 60.8,
         ('4', '1/4'): 37.4, ('4', '1/2'): 50.8, ('4', '1'): 65.5, ('4', '2'): 72.1, ('4', '4'): 61.2}
bad = []
for (ms, ls), want in table.items():
    v = float(sp.acos(sp.sqrt(cos2.subs({mu: sp.Rational(ms), lam: sp.Rational(ls)}))) * 180 / sp.pi)
    if abs(v - want) > 0.051:
        bad.append((ms, ls, v, want))
check('10.13', not bad, 'all 25 table entries of chi_s agree to 0.05 deg' + ('' if not bad else ' ' + str(bad)))
# lambda_max
rr_ = 3 * mu * lam / (1 + 3 * mu + mu * lam**2)
dr = sp.factor(sp.diff(rr_, lam))
check('10.14', sp.simplify(dr - 3 * mu * (1 + 3 * mu - mu * lam**2) / (1 + 3 * mu + mu * lam**2)**2) == 0,
      'd/dlam [3 mu lam/(1 + 3mu + mu lam^2)] = 3mu(1 + 3mu - mu lam^2)/(...)^2')
lmax = sp.sqrt(3 + 1 / mu)
check('10.14b', sp.simplify((1 + 3 * mu - mu * lam**2).subs(lam, lmax)) == 0 and sp.simplify((Ad - Bd).subs(lam, lmax)) == 0,
      'lam_max = sqrt(3 + 1/mu); at lam_max A = B, so the tilt is 45 deg')
check('10.14c', near(lmax.subs(mu, 1), 2, 1e-12) and near(lmax.subs(mu, sp.Rational(1, 4)), 2.65, 5e-3)
      and near(lmax.subs(mu, 4), 1.80, 5e-3), 'lam_max = 2, 2.65, 1.80 for mu = 1, 1/4, 4')
cmax = sp.simplify(cos2.subs(lam, lmax))
check('10.14d', sp.simplify(cmax - (2 * lmax - 3) / (2 * lmax + 3)) == 0
      and near(sp.acos(sp.sqrt(cmax.subs(mu, 1))) * 180 / sp.pi, 67.79, 5e-3),
      'at lam_max cos^2 chi_s = (2 lam_max - 3)/(2 lam_max + 3); 67.79 deg for equal masses')
check('10.15', sp.solve(sp.Eq(mu * lam, 1 + 2 * mu), lam) == [2 + 1 / mu] and (4 * 4, 1 + 2 * 4) == (16, 9),
      'mu lam > 1 + 2 mu once lam > 2 + 1/mu; 16 and 9 at mu = lam = 4')
# worked example mu = 2, lam = 1/2
sw = {mu: 2, lam: sp.Rational(1, 2)}
ok = (Ad.subs(sw) == sp.Rational(7, 3) and Bd.subs(sw) == sp.Rational(1, 6) and Cd.subs(sw) == sp.Rational(1, 2)
      and Isd.subs(sw) == sp.Rational(7, 2) and Ifd.subs(sw) == sp.Rational(3, 2) and cos2.subs(sw) == sp.Rational(3, 7)
      and onepu.subs(sw) == sp.Rational(17, 21) and sp.simplify(((Ad * Bd - Cd**2) / Isd).subs(sw)) == sp.Rational(5, 126))
check('Ex10.1', ok and near(sp.acos(sp.sqrt(sp.Rational(3, 7))) * 180 / sp.pi, 49.1, 0.05)
      and near(tilt_deg(2, sp.Rational(1, 2)), 12.4, 0.05), 'worked example mu = 2, lam = 1/2')
# curve mu lam = 1
cv = {lam: 1 / mu}
ok = (sp.simplify(Cd.subs(cv) - sp.Rational(1, 2)) == 0 and sp.simplify(U2d.subs(cv) - sp.Rational(1, 2)) == 0
      and sp.simplify(Bd.subs(cv) - 1 / (3 * mu)) == 0 and sp.simplify(2 * (U1d + U2d).subs(cv) - (2 + 2 * mu)) == 0)
check('10.16', ok, '(89) on mu lam = 1: C = U2 = 1/2, B = 1/(3mu), top energy 2 + 2mu')
check('10.16b', near(9.8 * 2.5, 24.5, 1e-9) and near(9.8 * 10, 98, 1e-9) and near(sp.Rational(3, 2) / 4, 0.375, 1e-12),
      'top energy 24.5 J and 98 J; shear 0.375 to 6')
W = sp.symbols('W', positive=True)  # W = omega^2
modes = (Ad * Bd - Cd**2) * W**2 - (Ad * U2d + Bd * U1d) * W + U1d * U2d
m90 = (3 * mu + 4) / (36 * mu) * W**2 - (3 * mu**2 + 3 * mu + 1) / (6 * mu) * W + (1 + 2 * mu) / 4
check('10.17', sp.simplify(modes.subs(cv) - m90) == 0, '(90) normal-mode equation on the curve')
for mv, lo, hi in [(1, 0.856, 2.295), (sp.Rational(1, 4), 0.580, 1.453), (4, 0.960, 4.685)]:
    ws = sorted(float(sp.sqrt(x)) for x in sp.solve(m90.subs(mu, mv), W))
    check('10.17r', near(ws[0], lo, 5e-4) and near(ws[1], hi, 5e-4),
          'mu = %s: omega = %.3f, %.3f (ratio %.2f) in 1/t0' % (mv, ws[0], ws[1], ws[1] / ws[0]))

# ---------------- chapter 11 ----------------
tb_, Db = sp.symbols('thetabar Delta', real=True)
lsym = sp.symbols('l', positive=True)
lhs = lsym * sp.exp(sp.I * (tb_ - Db / 2)) + lsym * sp.exp(sp.I * (tb_ + Db / 2))
rhs = 2 * lsym * sp.cos(Db / 2) * sp.exp(sp.I * tb_)
check('11.1', sp.simplify(sp.expand_complex(lhs - rhs)) == 0, 'l e^{i th1} + l e^{i th2} = 2l cos(D/2) e^{i thbar}')
t1, t2 = sp.symbols('theta1 theta2', real=True)
zt = l1 * sp.exp(sp.I * t1) + l2 * sp.exp(sp.I * t2)
mod2 = sp.simplify(sp.expand_complex(zt * sp.conjugate(zt)))
check('11.2', sp.simplify(mod2 - (l1**2 + l2**2 + 2 * l1 * l2 * sp.cos(t2 - t1))) == 0, '|zeta|^2 = l1^2 + l2^2 + 2 l1 l2 cos D')
n = sp.symbols('n', integer=True)
check('11.3', sp.simplify(sp.cos(sp.pi * n) * sp.exp(-sp.I * sp.pi * n) - 1) == 0,
      'at alignment D = 2 pi n the lobe tip points along theta2')
# time scaling with g = 0: Euler-Lagrange residuals scale by c^2
q1t, q2t, v1, v2, a1, a2 = sp.symbols('q1 q2 v1 v2 a1 a2', real=True)
cD = sp.cos(q2t - q1t)
Lg0 = sp.Rational(1, 2) * A * v1**2 + sp.Rational(1, 2) * B * v2**2 + C * cD * v1 * v2
def EL(Lag):
    out = []
    for q, v in [(q1t, v1), (q2t, v2)]:
        dLdv = sp.diff(Lag, v)
        ddt = sum(sp.diff(dLdv, qq) * vv for qq, vv in [(q1t, v1), (q2t, v2)]) \
            + sum(sp.diff(dLdv, vv) * aa for vv, aa in [(v1, a1), (v2, a2)])
        out.append(ddt - sp.diff(Lag, q))
    return out
R = EL(Lg0)
Rs = [r_.subs({v1: c * v1, v2: c * v2, a1: c**2 * a1, a2: c**2 * a2}, simultaneous=True) for r_ in R]
check('11.4', all(sp.simplify(Rs[i] - c**2 * R[i]) == 0 for i in range(2)),
      'g = 0: EL residual at (theta, c thetadot, c^2 thetaddot) = c^2 x residual, so theta(ct) is a motion')
Lg = Lg0 + U1 * sp.cos(q1t) + U2 * sp.cos(q2t)
R2 = EL(Lg)
Rs2 = [r_.subs({v1: c * v1, v2: c * v2, a1: c**2 * a1, a2: c**2 * a2}, simultaneous=True) for r_ in R2]
check('11.4g', any(sp.simplify(Rs2[i] - c**2 * R2[i]) != 0 for i in range(2)), 'with gravity the scaling fails')
# delta quadrature: the integrand of the theta1 advance is independent of the strike's size
Ks, chis = sp.symbols('K chi', positive=True)
Isy, Ib0 = sp.symbols('I_s I_b0', positive=True)
Lstr = sp.sqrt(2 * Isy * Ks) * sp.cos(chis)
Ddot = sp.sqrt(2 * (Ks - Lstr**2 / (2 * I)) / Ib)
integrand = Lstr / (I * Ddot)
check('11.5', sp.simplify(integrand - integrand.subs(Ks, 4 * Ks)) == 0,
      'L/(I(D) Ddot(D)) does not change when K is multiplied by 4: delta depends on chi only')
check('11.5b', sp.simplify((L - (B + C * co) * Ded) / I - th1d) == 0, 'theta1dot = [L - (B + C cos D) Ddot]/I(D) from (9.3)')

# Example 9.1, second route: L, X^2 = 3L^2/16 and K from (1.18) for the 55 deg strike
p1v, p2v = 3.781, 4.596
Lv = p1v + p2v; X2v = 3 * Lv**2 / 16
Kv = 6/7*p1v**2 - 18/7*p1v*p2v + 24/7*p2v**2
check('Ex9.1d', near(Lv, 8.377, 1e-3) and near(X2v, 13.16, 5e-3) and near(Kv, 40.0, 0.02) and near(40/X2v, 3.04, 5e-3),
      'second route: L = %.3f, X^2 = %.2f J, K = %.2f J, E/X^2 = %.3f' % (Lv, X2v, Kv, 40/X2v))
# Chapter 11: nearest approach of the tip for the 55 deg strike of Example 9.1 (equal rods, l = 1 m)
import math
Dmax = math.acos(-0.789)
rmin = 2 * math.cos(Dmax / 2)
check('11.6', near(math.degrees(Dmax), 142.1, 0.05) and near(rmin, 0.649, 1e-3),
      'ring of the 55 deg strike: |zeta| >= 2 cos(142.1/2) = %.3f m' % rmin)
# delta = int theta2dot dt over one turn of Delta = 2 pi + int (theta1dot/Deltadot) dDelta
Dl, Ll, Il, Bl, Cl, Ddl = sp.symbols('Delta L I B C Ddot')
th1d = (Ll - (Bl + Cl*sp.cos(Dl))*Ddl) / Il
check('11.7', sp.simplify((th1d + Ddl)/Ddl - (1 + Ll/(Il*Ddl) - (Bl + Cl*sp.cos(Dl))/Il)) == 0,
      'theta2dot/Deltadot = 1 + L/(I Ddot) - (B + C cos D)/I')
print('\n%d failures' % fails)
sys.exit(1 if fails else 0)
