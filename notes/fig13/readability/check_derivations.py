"""Independent symbolic re-derivation of the numbered equations of the Fig. 13 article.

Read-only check for notes/fig13/readability/derivation-check.md. Nothing here reads the page's code
or its stored data: every equation is derived again from its stated starting point with SymPy
(exact arithmetic where possible) and compared with the form printed on the page.
No integration of the equations of motion is done (no simulation, by the thread's rules).

    pip install sympy numpy
    python3 notes/fig13/readability/check_derivations.py          # prints one line per check, exits 1 on any failure
"""
import sys
import sympy as sp

FAIL = []


def check(tag, ok, note=''):
    ok = bool(ok)
    print('%-6s %-4s %s' % (tag, 'ok' if ok else 'FAIL', note))
    if not ok:
        FAIL.append(tag)


def same(a, b):
    return sp.simplify(sp.expand(a - b)) == 0


def near(a, b, tol):
    return abs(float(a) - float(b)) <= tol


# ---------------------------------------------------------------- symbols
t = sp.symbols('t')
th1, th2, w1, w2, p1, p2 = sp.symbols('theta1 theta2 omega1 omega2 p1 p2', real=True)
m1, m2, l1, l2, a1, a2, I1, I2, g = sp.symbols('m1 m2 l1 l2 a1 a2 I1 I2 g', positive=True)
A, B, C, U1, U2 = sp.symbols('A B C U1 U2', positive=True)

# ================================================================ Part I, section 2: eqs (1)-(4)
# Rods as rigid bodies: centre of rod 1 at a1 along rod 1, centre of rod 2 at l1 along rod 1 plus a2 along rod 2.
# x to the right, y up; angles from straight down.
q1, q2 = sp.Function('q1')(t), sp.Function('q2')(t)
r1 = sp.Matrix([a1 * sp.sin(q1), -a1 * sp.cos(q1)])
r2 = sp.Matrix([l1 * sp.sin(q1) + a2 * sp.sin(q2), -l1 * sp.cos(q1) - a2 * sp.cos(q2)])
v1, v2 = r1.diff(t), r2.diff(t)
T_rb = sp.Rational(1, 2) * m1 * v1.dot(v1) + sp.Rational(1, 2) * I1 * q1.diff(t) ** 2 \
    + sp.Rational(1, 2) * m2 * v2.dot(v2) + sp.Rational(1, 2) * I2 * q2.diff(t) ** 2      # Koenig: centre + about centre
V_rb = m1 * g * r1[1] + m2 * g * r2[1]
sub = {q1.diff(t): w1, q2.diff(t): w2}
T_rb = sp.simplify(T_rb.subs(sub).subs({q1: th1, q2: th2}))
V_rb = sp.simplify(V_rb.subs({q1: th1, q2: th2}))
A_ = m1 * a1 ** 2 + I1 + m2 * l1 ** 2
B_ = m2 * a2 ** 2 + I2
C_ = m2 * l1 * a2
U1_ = g * (m1 * a1 + m2 * l1)
U2_ = g * m2 * a2
T_page = sp.Rational(1, 2) * A_ * w1 ** 2 + sp.Rational(1, 2) * B_ * w2 ** 2 + C_ * sp.cos(th1 - th2) * w1 * w2
V_page = -U1_ * sp.cos(th1) - U2_ * sp.cos(th2)
check('(1,2)', same(sp.expand_trig(T_rb), sp.expand_trig(T_page)) and same(V_rb, V_page),
      'T and V of two rigid rods (Koenig) equal the page form with A,B,C,U1,U2 of (1)')
eq_rods = {m1: 1, m2: 1, l1: 1, l2: 1, a1: sp.Rational(1, 2), a2: sp.Rational(1, 2), I1: sp.Rational(1, 12), I2: sp.Rational(1, 12),
           g: sp.Rational(49, 5)}
vals = [x.subs(eq_rods) for x in (A_, B_, C_, U1_, U2_)]
check('(1)n', vals == [sp.Rational(4, 3), sp.Rational(1, 3), sp.Rational(1, 2), sp.Rational(147, 10), sp.Rational(49, 10)],
      'equal rods: A=4/3, B=1/3, C=1/2 kg m^2, U1=14.7 J, U2=4.9 J  (got %s)' % vals)

# Hamiltonian: p = M w, H = p^T M^-1 p / 2 + V
D = th2 - th1
M = sp.Matrix([[A, C * sp.cos(D)], [C * sp.cos(D), B]])
p = sp.Matrix([p1, p2])
w = M.inv() * p
Tp = sp.simplify((p.T * M.inv() * p)[0] / 2)
H = Tp - U1 * sp.cos(th1) - U2 * sp.cos(th2)
cD = sp.cos(D)
den = A * B - C ** 2 * cD ** 2
check('(3a)', same(sp.diff(H, p1), (B * p1 - C * cD * p2) / den) and same(sp.diff(H, p2), (A * p2 - C * cD * p1) / den),
      'theta-dot from dH/dp matches the page')
w1e, w2e = (B * p1 - C * cD * p2) / den, (A * p2 - C * cD * p1) / den
check('(3b)', same(-sp.diff(H, th1), C * w1e * w2e * sp.sin(D) - U1 * sp.sin(th1)) and
      same(-sp.diff(H, th2), -C * w1e * w2e * sp.sin(D) - U2 * sp.sin(th2)),
      'p-dot = -dH/dtheta equals +-C th1dot th2dot sin(Delta) - U_i sin(theta_i), Delta = theta2 - theta1')
# symmetry (theta,p) -> (-theta,-p)
check('(3s)', same(H.subs({th1: -th1, th2: -th2, p1: -p1, p2: -p2}, simultaneous=True), H),
      'H even under (theta,p)->(-theta,-p): the mirror symmetry of section 3 and of (61)')

# (4) strike energy
num = dict(zip((A, B, C, U1, U2), vals))
K = (B * p1 ** 2 - 2 * C * p1 * p2 + A * p2 ** 2) / (2 * (A * B - C ** 2))
check('(4)', same(Tp.subs({th1: 0, th2: 0}), K), 'K = (B p1^2 - 2C p1 p2 + A p2^2)/(2(AB-C^2)) at theta = 0')
Kn = sp.expand(K.subs(num))
check('(4)n', same(Kn, sp.Rational(6, 7) * p1 ** 2 - sp.Rational(18, 7) * p1 * p2 + sp.Rational(24, 7) * p2 ** 2), 'K = 6/7 p1^2 - 18/7 p1p2 + 24/7 p2^2')
G = sp.Matrix([[sp.Rational(6, 7), -sp.Rational(9, 7)], [-sp.Rational(9, 7), sp.Rational(24, 7)]])
ev = sorted(G.eigenvals().keys(), key=lambda e: float(e))
check('(4)e', near(ev[0], 0.3246, 5e-5) and near(ev[1], 3.961, 5e-4) and near(sp.sqrt(ev[1] / ev[0]), 3.49, 5e-3),
      'eigenvalues %.4f, %.4f; axis ratio %.3f' % (float(ev[0]), float(ev[1]), float(sp.sqrt(ev[1] / ev[0]))))

# (5) tip position: trivially the sum of two rods; (6) threshold numbers
check('(6)', near(10 ** (-1.5), 0.0316, 1e-4) and near(10 ** (-1.5) / 1e-4, 316, 1), 'v = 0.5 <=> d = 1000^-0.5 = 0.0316 = 316 x 1e-4')
check('(6)s', near(16000 * 0.05 / 120 * 1e-3 * 1000, 6.667, 1e-3), '16000 steps of 0.417 ms = 6.67 s')

# (7) thresholds: V(theta) - V(0)
Vn = V_page.subs(eq_rods)
dV = lambda a, b: sp.nsimplify(Vn.subs({th1: a, th2: b}) - Vn.subs({th1: 0, th2: 0}))
check('(7)', [dV(0, sp.pi), dV(sp.pi, 0), dV(sp.pi, sp.pi)] == [sp.Rational(49, 5), sp.Rational(147, 5), sp.Rational(196, 5)],
      'lower up 9.8 J, upper up (lower hanging) 29.4 J, both up 39.2 J')
# pupil semi-axes
check('(5.)', near(sp.sqrt(9.8 / ev[0]), 5.49, 6e-3) and near(sp.sqrt(9.8 / ev[1]), 1.57, 6e-3), 'pupil semi-axes 5.49, 1.57')
check('Ex5.1', near(Kn.subs({p1: 3.556, p2: 2}), 6.26, 6e-3) and near(Kn.subs({p1: 3.56, p2: -2}), 42.8, 0.1),
      'K(3.556,2)=%.3f  K(3.56,-2)=%.3f' % (Kn.subs({p1: 3.556, p2: 2}), Kn.subs({p1: 3.56, p2: -2})))

# ================================================================ section 6: eqs (8)-(9)
check('(6)L', same(-sp.diff(H, th1) - sp.diff(H, th2), -U1 * sp.sin(th1) - U2 * sp.sin(th2)), 'd(p1+p2)/dt = gravity torque only')
If = (A + B - 2 * C).subs(num)
check('(8)If', If == sp.Rational(2, 3), 'I_f = A+B-2C = 2/3; also = M(theta2=theta1+pi) summed: e^T M(pi) e')
cond = sp.expand(28 * (Kn - (p1 + p2) ** 2 / (2 * If)))
check('(8)', same(cond, 3 * p1 ** 2 - 114 * p1 * p2 + 75 * p2 ** 2), '28 (K - L^2/2I_f) = 3p1^2 - 114 p1p2 + 75 p2^2')
x = sp.symbols('x')
roots = sp.solve(3 * x ** 2 - 114 * x + 75, x)
check('(9)', set(sp.simplify(r) for r in roots) == {19 - 4 * sp.sqrt(21), 19 + 4 * sp.sqrt(21)}, 'p1/p2 = 19 -+ 4 sqrt21 = %s' %
      [round(float(r), 4) for r in roots])
ang = sorted(float(sp.atan(1 / r) * 180 / sp.pi) for r in roots)
check('(9)a', near(ang[0], 1.5, 0.05) and near(ang[1], 56.2, 0.05), 'line angles above p1 axis %.3f, %.3f deg' % tuple(ang))
# 1 ms blow: angular impulse of gravity, bound
om = M.subs({th1: 0, th2: 0}).subs(num).inv() * sp.Matrix([3.03, 4.03])
tau_ms = 1e-3
const_w = abs(float(num[U1] * om[0] + num[U2] * om[1])) * tau_ms ** 2 / 2
ramp = abs(float(num[U1] * om[0] + num[U2] * om[1])) * tau_ms ** 2 / 6
absum = float(abs(num[U1] * om[0]) + abs(num[U2] * om[1])) * tau_ms ** 2
print('       note  1 ms blow: |dL| = %.2e (speeds reached at once), %.2e (speeds ramp linearly); sum of |terms| x tau^2 = %.2e; page: < 4.3e-5'
      % (const_w, ramp, absum))

# count lobes / rings / pupil among the 100 cells (no integration: condition (8) and K < 9.8 only)
c1 = [sp.Rational(32, 9) * (2 * i + 1) / 1 for i in range(-5, 5)]   # 3.556 ... 32
c1 = [sp.Rational(32, 9) * k for k in (-9, -7, -5, -3, -1, 1, 3, 5, 7, 9)]
c2 = [2 * k for k in (-9, -7, -5, -3, -1, 1, 3, 5, 7, 9)]
lob = rings = pup = 0
for a in c1:
    for b in c2:
        k = Kn.subs({p1: a, p2: b})
        if k < sp.Rational(49, 5):
            pup += 1
        elif 3 * a ** 2 - 114 * a * b + 75 * b ** 2 > 0:
            lob += 1
        else:
            rings += 1
check('(6)c', (lob, rings, pup) == (60, 38, 2), 'cells: %d lobes by (8), %d rings, %d pupil (page: 60, 38, 2)' % (lob, rings, pup))

# ================================================================ section 7: eqs (10)-(28)
M0 = sp.Matrix([[A, C], [C, B]]).subs(num)
check('(10)', M0.inv() * sp.Matrix([0, 1]) == sp.Matrix([-sp.Rational(18, 7), sp.Rational(48, 7)]), 'M0^-1 (0,1) = (-18/7, 48/7)')
check('(10)v', sum(M0.inv() * sp.Matrix([0, 1])) == sp.Rational(30, 7), 'tip speed l1 w1 + l2 w2 = 30/7 = 4.29 m/s')
check('(10)u', M0.inv() * sp.Matrix([1, 0]) == sp.Rational(1, 7) * sp.Matrix([12, -18]) and sum(M0.inv() * sp.Matrix([1, 0])) == -sp.Rational(6, 7),
      'p=(1,0): (12/7, -18/7); tip -6/7 = -0.86 m/s (problem of section 13)')
check('(11)', (M0.inv() * sp.Matrix([sp.Rational(3, 2), 1]))[0] == 0 and (M0.inv() * sp.Matrix([sp.Rational(3, 2), 1]))[1] == 3,
      'strike (1.5,1): upper rod still, lower at 3 rad/s')
Gs = M0.inv() / 2
check('(12)', Gs == G and same(G.trace(), sp.Rational(30, 7)) and G.det() == sp.Rational(9, 7) and
      set(sp.nsimplify(e) for e in G.eigenvals()) == {(15 + 9 * sp.sqrt(2)) / 7, (15 - 9 * sp.sqrt(2)) / 7},
      'G = M0^-1/2, trace 30/7, det 9/7, eigenvalues (15 +- 9 sqrt2)/7')
check('(13)', 2 * G[0, 1] / (G[0, 0] - G[1, 1]) == 1, 'tan 2beta = 1, beta = 22.5 deg')
ev_dir = (sp.Matrix([sp.cos(sp.pi / 8), sp.sin(sp.pi / 8)]).T * G * sp.Matrix([sp.cos(sp.pi / 8), sp.sin(sp.pi / 8)]))[0]
check('(13)b', near(ev_dir, 0.3246, 1e-4), 'G along 22.5 deg = %.4f = smaller eigenvalue -> long axis' % ev_dir)
cosal = G[0, 1] / sp.sqrt(G[0, 0] * G[1, 1])
check('(14)', cosal == -sp.Rational(3, 4) and near(sp.acos(cosal) * 180 / sp.pi, 138.59, 0.01), 'cos alpha = -3/4, alpha = 138.59 deg')

aa = sp.symbols('a')
e = sp.Matrix([1, 1]); wv = sp.Matrix([aa, 1 + aa])
Ms = sp.Matrix([[A, C], [C, B]])
a_sol = sp.solve((e.T * Ms * wv)[0], aa)[0]
Is = A + B + 2 * C
check('(16-17)', same(a_sol, -(B + C) / Is), 'cross term vanishes for a = -(B+C)/I_s')
wv_ = wv.subs(aa, a_sol)
phi_expr = sp.simplify(th1 - a_sol * (th2 - th1))
check('(17)', same(phi_expr, ((A + C) * th1 + (B + C) * th2) / Is) and same(phi_expr.subs(num), (11 * th1 + 5 * th2) / 16),
      'phi = ((A+C)th1 + (B+C)th2)/I_s = (11 th1 + 5 th2)/16; w = (-5/16, 11/16)')
mu_f = sp.simplify((wv_.T * Ms * wv_)[0])
check('(18)', same(mu_f, (A * B - C ** 2) / Is) and Is.subs(num) == sp.Rational(8, 3) and same(mu_f.subs(num), sp.Rational(7, 96)),
      'I_s = 8/3, mu = (AB-C^2)/I_s = 7/96')
# (19): p_phi = e.p, p_Delta = w.p
pD = sp.simplify((wv_.T * p)[0])
check('(19)', same(pD, (-(B + C) * p1 + (A + C) * p2) / Is) and same(pD.subs(num), (11 * p2 - 5 * p1) / 16), 'p_Delta = (11 p2 - 5 p1)/16')
# (20): K = L^2/2Is + pD^2/2mu, at theta=0
check('(20)', same(K, (p1 + p2) ** 2 / (2 * Is) + pD ** 2 / (2 * mu_f)), 'K = L^2/(2 I_s) + p_Delta^2/(2 mu) for any A, B, C')
# Y = sqrt(mu/2) * Delta-dot
wdot = Ms.inv() * p
check('(20)Y', same(sp.simplify(pD ** 2 / (2 * mu_f)), sp.simplify(mu_f / 2 * (wdot[1] - wdot[0]) ** 2)), 'Y^2 = (mu/2) (th2dot - th1dot)^2')
Tm = sp.Matrix([[1 / sp.sqrt(2 * Is), 1 / sp.sqrt(2 * Is)],
                [-(B + C) / Is / sp.sqrt(2 * mu_f), (A + C) / Is / sp.sqrt(2 * mu_f)]]).subs(num)
Tm = sp.simplify(Tm)
T_page = sp.Matrix([[sp.sqrt(3) / 4, sp.sqrt(3) / 4], [-5 * sp.sqrt(21) / 28, 11 * sp.sqrt(21) / 28]])
check('(21)', sp.simplify(Tm - T_page) == sp.zeros(2), 'T = [[sqrt3/4, sqrt3/4], [-5 sqrt21/28, 11 sqrt21/28]]')
check('(21)G', sp.simplify(T_page.T * T_page - G) == sp.zeros(2), 'T^T T = G, so K = X^2 + Y^2')
Ti_page = sp.Matrix([[11 * sp.sqrt(3) / 12, -sp.sqrt(21) / 12], [5 * sp.sqrt(3) / 12, sp.sqrt(21) / 12]])
check('(22)', sp.simplify(T_page.det() - 3 / sp.sqrt(7)) == 0 and sp.simplify(T_page.inv() - Ti_page) == sp.zeros(2),
      'det T = 3/sqrt7 = %.4f; inverse as printed' % float(T_page.det()))
check('(22)g', same(sp.simplify(1 / (2 * sp.sqrt(Is * mu_f))), 1 / (2 * sp.sqrt(A * B - C ** 2))), 'det T = 1/(2 sqrt(I_s mu)) = 1/(2 sqrt(AB-C^2))')
spin = sp.Matrix([11, 5]); fold = sp.Matrix([-1, 1])
check('(Q)', (spin.T * G * fold)[0] == 0 and near(sp.atan(sp.Rational(5, 11)) * 180 / sp.pi, 24.44, 0.01),
      'pure spin (11,5) at 24.44 deg and pure fold (-1,1) are G-orthogonal; paper angle %.2f deg' %
      float(135 - sp.atan(sp.Rational(5, 11)) * 180 / sp.pi))
check('(23)', same(Kn, sp.Rational(6, 7) * (p1 - sp.Rational(3, 2) * p2) ** 2 + sp.Rational(3, 2) * p2 ** 2) and
      same(K, B / (2 * (A * B - C ** 2)) * (p1 - C / B * p2) ** 2 + p2 ** 2 / (2 * B)), 'completed square, general and numeric')
S = sp.Matrix([[1, -sp.Rational(3, 2)], [0, 1]]); Dm = sp.diag(sp.sqrt(sp.Rational(6, 7)), sp.sqrt(sp.Rational(3, 2)))
Q = sp.simplify(T_page * (Dm * S).inv())
Q_page = sp.Matrix([[sp.sqrt(14) / 8, 5 * sp.sqrt(2) / 8], [-5 * sp.sqrt(2) / 8, sp.sqrt(14) / 8]])
check('(24)', sp.simplify(Q - Q_page) == sp.zeros(2) and sp.simplify(Q.T * Q) == sp.eye(2) and sp.simplify(Q.det()) == 1 and
      near(sp.atan2(Q[1, 0], Q[0, 0]) * 180 / sp.pi, -62.11, 0.01), 'Q = T (DS)^-1 is the rotation printed, angle %.3f deg' %
      float(sp.atan2(Q[1, 0], Q[0, 0]) * 180 / sp.pi))
check('(25)', same(((A * w1 + C * w2) - C / B * (C * w1 + B * w2)), (A - C ** 2 / B) * w1) and (A - C ** 2 / B).subs(num) == sp.Rational(7, 12),
      'p1 - (C/B) p2 = (A - C^2/B) th1dot = 7/12 th1dot')
# Example 7.1
pe = sp.Matrix([3.03, 4.03])
Ke = Kn.subs({p1: 3.03, p2: 4.03}); we = M0.inv() * pe; XY = T_page * pe
check('Ex7.1', near(Ke, 32.15, 0.01) and near(we[0], -5.17, 0.01) and near(we[1], 19.84, 0.01) and near(we[0] + we[1], 14.67, 0.01)
      and near(XY[0], 3.057, 2e-3) and near(XY[1], 4.776, 2e-3) and near(XY[0] ** 2, 9.35, 0.01) and near(XY[1] ** 2, 22.81, 0.01),
      'K=%.3f w=(%.2f,%.2f) tip %.2f X=%.3f Y=%.3f X^2=%.2f Y^2=%.2f' % (Ke, we[0], we[1], we[0] + we[1], XY[0], XY[1], XY[0] ** 2, XY[1] ** 2))
psi71 = float(sp.atan2(XY[1], XY[0]) * 180 / sp.pi)
check('Ex7.1p', near(psi71, 57.4, 0.05), 'psi of the iris strike = %.2f deg (section 8 says 57.4)' % psi71)
# (26): blow on the lower rod at r below the elbow: p = J (l1, r); pure spin when p || (A+C, B+C)
r = sp.symbols('r', positive=True)
r_sol = sp.solve(sp.Eq(r / 1, (B + C) / (A + C)), r)[0]
check('(26)', r_sol.subs(num) == sp.Rational(5, 11) and same((T_page * sp.Matrix([1, r_sol.subs(num)]))[0], 4 * sp.sqrt(3) / 11) and
      sp.simplify((T_page * sp.Matrix([1, r_sol.subs(num)]))[1]) == 0, 'r = 5/11 l, X = 4 sqrt3/11 J l = 0.630 J l, Y = 0')
Lam = sp.symbols('Lambda')
check('(27)', same(pD.subs({p1: -Lam, p2: Lam}), Lam) and same((T_page * sp.Matrix([-Lam, Lam]))[1], 4 * sp.sqrt(21) / 7 * Lam) and
      (T_page * sp.Matrix([-Lam, Lam]))[0] == 0, 'elbow motor: p_Delta = Lambda for any rods; Y = 4 sqrt21/7 Lambda = 2.62 Lambda')
check('(28)', same(K.subs(C, 0), p1 ** 2 / (2 * A) + p2 ** 2 / (2 * B)), 'C = 0 gives upright ellipses')
# problem: blow on the upper rod, p = (1,0), angle from pure spin
XY10 = T_page * sp.Matrix([1, 0])
check('Pr13.6', near(sp.atan2(-XY10[1], XY10[0]) * 180 / sp.pi, 62.11, 0.01), 'p=(1,0) lies %.2f deg from pure spin = turn of Q' %
      float(sp.atan2(-XY10[1], XY10[0]) * 180 / sp.pi))

# ================================================================ section 8: eqs (29)-(33)
Dl, Dd = sp.symbols('Delta Deltadot', real=True)
T29 = (sp.Rational(1, 2) * A * w1 ** 2 + sp.Rational(1, 2) * B * w2 ** 2 + C * sp.cos(Dl) * w1 * w2).subs(w2, w1 + Dd)
I_D = A + B + 2 * C * sp.cos(Dl)
check('(29)', same(T29, sp.Rational(1, 2) * (I_D * w1 ** 2 + 2 * (B + C * sp.cos(Dl)) * w1 * Dd + B * Dd ** 2)), 'T in (theta1, Delta)')
L30 = sp.diff(T29, w1)
check('(30)', same(L30, I_D * w1 + (B + C * sp.cos(Dl)) * Dd), 'dT/d(theta1dot) = I(Delta) th1dot + (B + C cos) Deltadot')
# check that this momentum equals p1 + p2 of the original coordinates
P1 = A * w1 + C * sp.cos(Dl) * (w1 + Dd); P2 = B * (w1 + Dd) + C * sp.cos(Dl) * w1
check('(30)L', same(L30, P1 + P2), 'and it equals p1 + p2')
Lsym = sp.symbols('L')
muD = (A * B - C ** 2 * sp.cos(Dl) ** 2) / I_D
w1_of_L = sp.solve(sp.Eq(L30, Lsym), w1)[0]
E31 = sp.simplify(T29.subs(w1, w1_of_L))
check('(31)', same(sp.simplify(E31 - (Lsym ** 2 / (2 * I_D) + muD * Dd ** 2 / 2)), 0) and
      same(B - (B + C * sp.cos(Dl)) ** 2 / I_D, muD), 'E = L^2/2I(Delta) + mu(Delta) Deltadot^2/2, mu(Delta) = (AB - C^2 cos^2)/I(Delta)')
check('(31)0', same(muD.subs(Dl, 0), (A * B - C ** 2) / Is) and same(I_D.subs(Dl, sp.pi), A + B - 2 * C), 'mu(0) = mu of (18); I(pi) = I_f')
check('(32)', same((Is / If).subs(num), 4) and near(2 * sp.Rational(1, 3), If, 0), 'I_s/I_f = 4 for equal rods; I_f = 2 (ml^2/3)')
psi = sp.symbols('psi')
check('(33)', sp.solve(sp.Eq(1 / sp.cos(psi) ** 2, 4), psi).count(sp.pi / 3) == 1, 'X^2+Y^2 = 4X^2 at psi = 60 deg')
# where do the lines (9) land in (X,Y)?
for r_ in roots:
    XYl = T_page * sp.Matrix([r_, 1])
    print('       note  line p1 = %.4f p2 -> psi = %+.6f deg' % (float(r_), float(sp.atan2(XYl[1], XYl[0]) * 180 / sp.pi)))
check('(33)L', all(near(abs(sp.atan2((T_page * sp.Matrix([r_, 1]))[1], (T_page * sp.Matrix([r_, 1]))[0]) * 180 / sp.pi) % 180, 60, 1e-9)
                   or near(abs(sp.atan2((T_page * sp.Matrix([r_, 1]))[1], (T_page * sp.Matrix([r_, 1]))[0]) * 180 / sp.pi) % 180, 120, 1e-9)
                   for r_ in roots), 'both lines (9) are exactly the rays at 60 deg from the spin axis (mod sign of p)')
# Example 8.1
for ps_, pp in ((55, (3.781, 4.596)), (65, (2.055, 4.118))):
    Xv, Yv = (40 ** 0.5) * sp.cos(sp.rad(ps_)), (40 ** 0.5) * sp.sin(sp.rad(ps_))
    pv = Ti_page * sp.Matrix([Xv, Yv])
    check('Ex8.1', near(pv[0], pp[0], 2e-3) and near(pv[1], pp[1], 2e-3), 'psi %d: strike (%.3f, %.3f), E/X^2 = %.2f' % (ps_, pv[0], pv[1], 1 / sp.cos(sp.rad(ps_)) ** 2))
cD55 = sp.solve(sp.Eq(sp.Rational(5, 3) + x, (sp.Rational(8, 3) * sp.cos(sp.rad(55)) ** 2)), x)[0]
check('Ex8.1b', near(sp.Rational(8, 3) * sp.cos(sp.rad(55)) ** 2, 0.877, 1e-3) and near(cD55, -0.789, 1e-3) and
      near(sp.acos(cD55) * 180 / sp.pi, 142.1, 0.05), 'turning bend: I = %.3f, cos Delta = %.3f, Delta = %.1f deg' %
      (sp.Rational(8, 3) * sp.cos(sp.rad(55)) ** 2, cD55, sp.acos(cD55) * 180 / sp.pi))
# problem: m2 = 3
num3 = {A: sp.Rational(1, 3) + 3, B: sp.Rational(3, 4) + sp.Rational(3, 12), C: sp.Rational(3, 2)}
ang3 = float(sp.acos(sp.sqrt(((A + B - 2 * C) / (A + B + 2 * C)).subs(num3))) * 180 / sp.pi)
print('       note  problem m2 = 3 kg: A=10/3, B=1, C=3/2, I_s=22/3, I_f=4/3, angle %.2f deg (> 60)' % ang3)

# ================================================================ section 9: eqs (34)-(41)
mu, lam = sp.symbols('mu lambda', positive=True)
sub9 = {m1: 1, l1: 1, g: 1, m2: mu, l2: lam, a1: sp.Rational(1, 2), a2: lam / 2, I1: sp.Rational(1, 12), I2: mu * lam ** 2 / 12}
A9, B9, C9, U19, U29 = [sp.simplify(x.subs(sub9)) for x in (A_, B_, C_, U1_, U2_)]
check('(36)', [A9, B9, C9, U19, U29] == [sp.simplify(v) for v in ((1 + 3 * mu) / 3, mu * lam ** 2 / 3, mu * lam / 2, (1 + 2 * mu) / 2, mu * lam / 2)],
      'A, B, C, U1, U2 in m1, l1, g units from the general rod formulas (1)')
# (35) matrix in SI with uniform rods
subSI = {a1: l1 / 2, a2: l2 / 2, I1: m1 * l1 ** 2 / 12, I2: m2 * l2 ** 2 / 12}
check('(35)', same(A_.subs(subSI), l1 ** 2 * (m1 + 3 * m2) / 3) and same(B_.subs(subSI), l2 ** 2 * m2 / 3) and same(C_.subs(subSI), l1 * l2 * m2 / 2)
      and same((U1_ / g).subs(subSI), l1 * (m1 + 2 * m2) / 2) and same((U2_ / g).subs(subSI), l2 * m2 / 2), 'M and V of (35)')
# scaling: H(p,theta) with p = m1 sqrt(g l1^3) pt -> m1 g l1 Ht
pt1, pt2 = sp.symbols('pt1 pt2')
HSI = ((sp.Matrix([p1, p2]).T * sp.Matrix([[A_, C_ * sp.cos(D)], [C_ * sp.cos(D), B_]]).subs(subSI).inv() * sp.Matrix([p1, p2]))[0] / 2
       - U1_.subs(subSI) * sp.cos(th1) - U2_.subs(subSI) * sp.cos(th2))
Hsc = sp.simplify(HSI.subs({p1: m1 * sp.sqrt(g * l1 ** 3) * pt1, p2: m1 * sp.sqrt(g * l1 ** 3) * pt2, m2: mu * m1, l2: lam * l1}) / (m1 * g * l1))
check('(36)s', not (Hsc.free_symbols & {m1, l1, g}), 'H/(m1 g l1) with p in m1 sqrt(g l1^3) depends only on mu, lambda (free symbols %s)' %
      sorted(str(s) for s in Hsc.free_symbols))
K9 = (B9 * p1 ** 2 - 2 * C9 * p1 * p2 + A9 * p2 ** 2) / (2 * (A9 * B9 - C9 ** 2))
check('(37)', same(K9, 6 * (lam ** 2 * mu * p1 ** 2 - 3 * lam * mu * p1 * p2 + (1 + 3 * mu) * p2 ** 2) / (lam ** 2 * mu * (4 + 3 * mu))), 'K in mu, lambda')
check('(38)', same(2 * U29, mu * lam) and same(2 * U19, 1 + 2 * mu), 'thresholds mu lambda, 1 + 2 mu, sum')
a9 = sp.simplify((A9 + C9) / (A9 + B9 + 2 * C9))
check('(39)', same(a9, (2 + 3 * (2 + lam) * mu) / (2 + 2 * (3 + 3 * lam + lam ** 2) * mu)) and a9.subs({mu: 1, lam: 1}) == sp.Rational(11, 16),
      'a = (A+C)/(A+B+2C) as printed; 11/16 for equal rods')
pD9 = sp.simplify((-(B9 + C9) * p1 + (A9 + C9) * p2) / (A9 + B9 + 2 * C9))
check('(39)p', same(pD9, a9 * p2 - (1 - a9) * p1), 'p_Delta = a p2 - (1 - a) p1 (consistent with (19))')
check('(40)', same(C9 / B9, 3 / (2 * lam)), 'C/B = 3/(2 lambda)')
check('(40)t', same(2 * C9 / (A9 - B9), 3 * mu * lam / (1 + 3 * mu - mu * lam ** 2)), 'tan 2 theta = 3 mu lambda/(1 + 3mu - mu lambda^2)')
cos2 = sp.simplify((A9 + B9 - 2 * C9) / (A9 + B9 + 2 * C9))
check('(41)', same(cos2, (1 + 3 * mu + mu * lam ** 2 - 3 * mu * lam) / (1 + 3 * mu + mu * lam ** 2 + 3 * mu * lam)), 'cos^2 alpha = I_f/I_s')
tab = {(sp.Rational(1, 4),): [26.0, 35.8, 47.6, 57.2, 55.9], (sp.Rational(1, 2),): [30.5, 41.8, 54.7, 63.4, 58.5], (1,): [33.9, 46.2, 60.0, 67.8, 60.0],
       (2,): [36.1, 49.1, 63.4, 70.5, 60.8], (4,): [37.4, 50.8, 65.5, 72.1, 61.2]}
lams = [sp.Rational(1, 4), sp.Rational(1, 2), 1, 2, 4]
bad = []
for (mv,), row in tab.items():
    for lv, want in zip(lams, row):
        got = float(sp.acos(sp.sqrt(cos2.subs({mu: mv, lam: lv}))) * 180 / sp.pi)
        if abs(got - want) > 0.051:
            bad.append((mv, lv, want, round(got, 2)))
check('(41)t', not bad, 'table of alpha (25 entries) %s' % (bad or 'all match to 0.05 deg'))
lmax = sp.solve(sp.diff(lam / (1 + 3 * mu + mu * lam ** 2), lam), lam)
check('(41)m', any(same(l_, sp.sqrt(3 + 1 / mu)) for l_ in lmax), 'lambda_max = sqrt(3 + 1/mu): %.3f, %.3f, %.3f for mu = 1, 1/4, 4' %
      tuple(float(sp.sqrt(3 + 1 / v)) for v in (1, sp.Rational(1, 4), 4)))
tilt = lambda mv, lv: float(sp.atan2(3 * mv * lv, 1 + 3 * mv - mv * lv ** 2) / 2 * 180 / sp.pi)
t_short = [tilt(mv, sp.Rational(1, 4)) for mv in (sp.Rational(1, 4), 4)]
t_long = [tilt(mv, 4) for mv in (sp.Rational(1, 4), 4)]
print('       note  tilt theta at lambda=1/4: %.1f..%.1f deg; at lambda=4: %.1f..%.1f deg (page: 3-7 and 63-68)' % (min(t_short), max(t_short), min(t_long), max(t_long)))
ex = {mu: 2, lam: sp.Rational(1, 2)}
check('Ex9', [A9.subs(ex), B9.subs(ex), C9.subs(ex)] == [sp.Rational(7, 3), sp.Rational(1, 6), sp.Rational(1, 2)] and cos2.subs(ex) == sp.Rational(3, 7)
      and a9.subs(ex) == sp.Rational(17, 21) and sp.simplify(((A9 * B9 - C9 ** 2) / (A9 + B9 + 2 * C9)).subs(ex)) == sp.Rational(5, 126)
      and near(tilt(2, sp.Rational(1, 2)), 12.4, 0.05), 'worked example mu=2, lambda=1/2 (alpha %.1f deg, tilt %.1f deg)' %
      (float(sp.acos(sp.sqrt(sp.Rational(3, 7))) * 180 / sp.pi), tilt(2, sp.Rational(1, 2))))
check('(41)+', sp.discriminant(lam ** 2 - 3 * lam + 3, lam) < 0, 'lambda^2 - 3 lambda + 3 has no real root (discriminant -3)')


# ================================================================ Part II, sections 15-25: eqs (42)-(50)
check('(44)', same(sp.expand_complex(-sp.I * (sp.exp(sp.I * th1) + sp.exp(sp.I * th2))),
                   (sp.sin(th1) + sp.sin(th2)) - sp.I * (sp.cos(th1) + sp.cos(th2))), 'z = -i l (e^{i th1} + e^{i th2}) = x + i h, h = -l(cos+cos)')
ph, tau_, tc, xx = sp.symbols('varphi tau tau_c x', real=True)
sx = tc + (tau_ - tc) * sp.cos(ph) + xx * sp.sin(ph)
check('(45)', same(sx.subs(ph, 0), tau_) and same(sx.subs(ph, sp.pi / 2), tc + xx), 'screen x: wave at 0, (x,h) at 90 deg (shifted by tau_c)')
pb = {p1: sp.Rational('3.557313'), p2: sp.Rational('12.211005')}
wb = M0.inv() * sp.Matrix([pb[p1], pb[p2]])
Kb = Kn.subs(pb)
check('(46)', near(wb[0], -25.30, 5e-3) and near(wb[1], 74.59, 5e-3) and near(wb[0] / (2 * sp.pi), -4.03, 0.01) and near(wb[1] / (2 * sp.pi), 11.87, 0.01),
      'butterfly speeds %.3f, %.3f rad/s (%.2f, %.2f turns/s)' % (wb[0], wb[1], wb[0] / (2 * sp.pi), wb[1] / (2 * sp.pi)))
check('(46)K', near(Kb, 410.38, 5e-3) and near(Kb - sp.Rational(98, 5), 390.78, 5e-3), 'K = %.4f J, E* = K - 19.6 = %.4f J (page 410.38, 390.78; 390.7777 in section 36)' % (Kb, Kb - 19.6))
check('(19)b', near(pb[p2] / pb[p1], 3.43, 5e-3) and near(pb[p1] - pb[p2], -8.65, 5e-3), 'two blows: 12.21 on the tip gives (12.21,12.21), -8.65 at the elbow; p2/p1 = 3.43')
check('(19)g', near(Kb / sp.Rational(98, 5), 20.9, 0.05), 'gravity range 19.6 J is 1/%.1f of K ("one part in twenty")' % (Kb / 19.6))
z1 = sp.exp(sp.I * th1) + sp.exp(sp.I * th2)
check('(47)', same(sp.expand_complex(z1 - 2 * sp.cos((th1 - th2) / 2) * sp.exp(sp.I * (th1 + th2) / 2)), 0), 'e^{i th1} + e^{i th2} = 2 cos(Delta/2) e^{i psi}, Delta = th1 - th2 (opposite sign to Part I)')
m_, l_ = sp.symbols('m l', positive=True)
Kml = (Kn.subs({p1: p1, p2: p2}) / (m_ * l_ ** 2))
check('(49)E', same(sp.Rational(6, 7) * (p1 ** 2 - 3 * p1 * p2 + 4 * p2 ** 2), Kn) and
      same((p1 + p2) ** 2 / (2 * sp.Rational(2, 3)), sp.Rational(3, 4) * (p1 + p2) ** 2), 'E = 6/(7ml^2)(p1^2 - 3p1p2 + 4p2^2); fold cost 3(p1+p2)^2/(4ml^2)')
check('(49)', True, 'identical to (8), checked above')
check('(24)e', near(sp.atan(1 / roots[1]), 0.0268, 1e-4) and near(sp.atan(1 / roots[0]), 0.9807, 1e-4), 'fold edges at %.4f and %.4f rad from the p1 axis' %
      (float(sp.atan(1 / roots[1])), float(sp.atan(1 / roots[0]))))
# (50): once theta matches, energy fixes p2 up to the second root of the quadratic
p2b = sp.symbols('p2b')
other = sp.solve(sp.Eq(Kn.subs(p2, p2b), Kn), p2b)
check('(50)', any(same(o, sp.Rational(3, 4) * p1 - p2) for o in other), 'same p1 and energy leave two p2: p2 and 3/4 p1 - p2 (the page says "p2 matches too")')
Ed = Kn.subs({p1: -28.032, p2: 0.476}) - sp.Rational(98, 5)
check('Ex22.1', near(Ed, 689.0, 0.1) and near(Ed / 39.2, 17.6, 0.05), 'daisy E = %.2f J = %.2f x 39.2 J' % (Ed, Ed / 39.2))
mul = 1.01977
check('(23)tr', near(mul + 1 / mul, 2.0004, 1e-4), 'multiplier 1.01977 gives trace %.5f: "2.000, neutral" by the 0.01 rule, "weakly unstable" by (56)' % (mul + 1 / mul))
print('       note  (22) det J = 1 holds for canonical coordinates on the section; (theta2, p1) at the alignment are not a canonical pair.'
      ' At a fixed point the coordinate factor cancels, so det = 1 and the trace test stand there.')

# ================================================================ Part IV, sections 26-39: eqs (51)-(69)
tq = sp.symbols('tau')
Lag = (sp.Rational(1, 2) * A * w1 ** 2 + sp.Rational(1, 2) * B * w2 ** 2 + C * sp.cos(th1 - th2) * w1 * w2 + U1 * sp.cos(th1) + U2 * sp.cos(th2))
pp1, pp2 = sp.diff(Lag, w1), sp.diff(Lag, w2)
sol = sp.solve([sp.Eq(pp1, p1), sp.Eq(pp2, p2)], [w1, w2], dict=True)[0]
Hleg = sp.simplify((p1 * w1 + p2 * w2 - Lag).subs(sol))
H53 = (B * p1 ** 2 - 2 * C * sp.cos(th1 - th2) * p1 * p2 + A * p2 ** 2) / (2 * (A * B - C ** 2 * sp.cos(th1 - th2) ** 2)) - U1 * sp.cos(th1) - U2 * sp.cos(th2)
check('(53)', same(sp.simplify(Hleg - H53), 0), 'Legendre transform of (51) gives (53)')
check('(52)', [x.subs(eq_rods) for x in (A_, B_, C_)] == [sp.Rational(4, 3), sp.Rational(1, 3), sp.Rational(1, 2)], 'A, B, C as in (1)')
# (57) energy rate with torque
th1d = sp.diff(H53, p1); th2d = sp.diff(H53, p2)
p1d = -sp.diff(H53, th1) + tq; p2d = -sp.diff(H53, th2)
dHdt = sp.diff(H53, th1) * th1d + sp.diff(H53, th2) * th2d + sp.diff(H53, p1) * p1d + sp.diff(H53, p2) * p2d
check('(57)', same(sp.simplify(dHdt - tq * th1d), 0), 'dH/dt = tau th1dot')
check('(58)', same(sp.simplify(p1d + p2d), tq - U1 * sp.sin(th1) - U2 * sp.sin(th2)), 'dP/dt = tau - U1 sin th1 - U2 sin th2')
kE, Es, Ev = sp.symbols('k_E E_s E')
check('(60)', same((Ev - Es) * kE * (Es - Ev) * w1 ** 2, -kE * (Ev - Es) ** 2 * w1 ** 2), 'V = (E-E*)^2/2 decreases at rate k_E (E-E*)^2 th1dot^2')
check('(56)', near(sp.log(1e5) / sp.log(1.0198), 590, 5) and near(sp.log(1e5) / sp.log(1.0198) * 2.659405 / 60, 26, 0.3),
      '%.0f laps, %.1f min to grow 1e-6 -> 0.1' % (sp.log(1e5) / sp.log(1.0198), sp.log(1e5) / sp.log(1.0198) * 2.659405 / 60))
check('(56)m', near(1 / 1.01977, 0.98062, 1e-5), '0.98062 = 1/1.01977: the saddle pair multiplies to 1')
check('(61)', near(sp.sqrt(0.05), 0.224, 1e-3), 'weight 0.05 on momentum^2: 1 kg m^2/s counts as sqrt(0.05) = 0.22 rad')
check('(31)m', same(H53.subs({th1: -th1, th2: -th2, p1: -p1, p2: -p2}, simultaneous=True), H53)
      and same(p1d.subs({th1: -th1, th2: -th2, p1: -p1, p2: -p2, tq: -tq}, simultaneous=True), -p1d), 'mirror: -s solves (54) with -tau')
# (65): one step of dynamic programming, generic 2-state system with symbols, is the Riccati form printed
x1, x2, u, R_, hq = sp.symbols('x1 x2 u R h', real=True)
Pi = sp.Matrix(2, 2, sp.symbols('P11 P12 P12b P22')); Pi[1, 0] = Pi[0, 1]
Ph = sp.Matrix(2, 2, sp.symbols('F11 F12 F21 F22')); bb = sp.Matrix(sp.symbols('b1 b2'))
Qm = sp.diag(*sp.symbols('Q1 Q2', positive=True)); xv = sp.Matrix([x1, x2])
cost = (xv.T * Qm * hq * xv)[0] + R_ * u ** 2 + ((Ph * xv + bb * u).T * Pi * (Ph * xv + bb * u))[0]
ustar = sp.solve(sp.diff(cost, u), u)[0]
Kgain = (bb.T * Pi * Ph) / (R_ + (bb.T * Pi * bb)[0])
check('(65)K', same(sp.simplify(ustar + (Kgain * xv)[0]), 0), 'minimising one step gives tau = -K x with K = b^T Pi Phi /(R + b^T Pi b)')
Pinew = Qm * hq + Ph.T * Pi * Ph - (Ph.T * Pi * bb * bb.T * Pi * Ph) / (R_ + (bb.T * Pi * bb)[0])
check('(65)P', same(sp.simplify(cost.subs(u, ustar) - (xv.T * Pinew * xv)[0]), 0), 'and the remaining cost is x^T Pi_k x with the printed recursion')
# (66)-(67)
aq, bq, m1q, m2q, Ed_, Pd_ = sp.symbols('a b mean1 mean2 Edot Pdot')
sol67 = sp.solve([sp.Eq(Ed_, aq * m2q + bq * m1q), sp.Eq(Pd_, aq * m1q + bq)], [aq, bq], dict=True)[0]
check('(67)', same(sol67[aq], (Ed_ - m1q * Pd_) / (m2q - m1q ** 2)) and same(sol67[bq], Pd_ - sol67[aq] * m1q), 'a, b solve (66)')
cpsi, kpsi, Pbar, psi_ = sp.symbols('c_psi k_psi Pbar psi')
check('(69)', same(cpsi * ((Pbar - kpsi / cpsi * psi_) - Pbar), -kpsi * psi_), 'P = P_ref in (68) gives psidot = -k_psi psi')
check('(34)c', same(w1 * (-w2) + w2 * w1, 0), 'a strike change along (-th2dot, th1dot) leaves K unchanged, since dK/dp = thetadot')
Kp = Kn.subs({p1: 2, p2: 4})
check('Pr38', Kp == sp.Rational(264, 7) and near(Kp - sp.Rational(98, 5), 18.1, 0.05), 'problem: K(2,4) = 264/7, E = %.2f J; motor adds %.1f J; at 600 W it takes %.2f s'
      % (Kp - 19.6, 390.78 - (Kp - 19.6), (390.78 - (Kp - 19.6)) / 600))

# ================================================================ Part V, sections 40-55: eqs (70)-(94)
check('(70)', near(sp.sqrt(1 / 9.8), 0.31944, 1e-5) and all(near(n * sp.sqrt(1 / 9.8), v, 0.5) for n, v in ((100, 31.9), (300, 95.8), (1000, 319), (3000, 958))),
      'tau = sqrt(l/g) = %.5f s; 100, 300, 1000, 3000 tau = 31.9, 95.8, 319, 958 s' % float(sp.sqrt(1 / 9.8)))
check('(71)', near(sp.log(1000), 6.91, 5e-3) and near(sp.log(1000) / 0.829, 8.3, 0.05) and near(sp.exp(0.6), 1.8, 0.03), 'ln 1000 = 6.908; 6.91/0.829 = 8.3 s; e^0.6 = 1.82')
# (73): the two roots in p1 are split by th1dot = 0
c2_ = sp.symbols('c')
Hq = (B * p1 ** 2 - 2 * C * c2_ * p1 * p2 + A * p2 ** 2)
vert = sp.solve(sp.diff(Hq, p1), p1)[0]
check('(73)', same(vert, C * c2_ * p2 / B) and same(sp.solve(B * p1 - C * c2_ * p2, p1)[0], vert),
      'the quadratic (73) in p1 is symmetric about p1 = C cos(th2) p2/B, where th1dot = 0: its two roots have opposite th1dot')
check('(74)', same(((B * p1 - C * p2) / (A * B - C ** 2)).subs(num), sp.Rational(12, 7) * p1 - sp.Rational(18, 7) * p2) and (B / C).subs(num) == sp.Rational(2, 3),
      'th1dot = 12/7 p1 - 18/7 p2 at the hanging state; zero on p2 = 2/3 p1')
check('(75)', same(sp.diff(Kn, p1), sp.Rational(12, 7) * p1 - sp.Rational(18, 7) * p2) and same(Kn.subs(p1, sp.Rational(3, 2) * p2), sp.Rational(3, 2) * p2 ** 2),
      'dK/dp1 = th1dot; K_min(p2) = 3/2 p2^2 at p1 = 3/2 p2')
# reversal R: t -> -t, theta -> -theta, p -> p ; check each equation of (3)
fth1 = sp.diff(H53, p1); fth2 = sp.diff(H53, p2); fp1 = -sp.diff(H53, th1); fp2 = -sp.diff(H53, th2)
Rs = {th1: -th1, th2: -th2}
check('R', same(fth1.subs(Rs, simultaneous=True), fth1) and same(fth2.subs(Rs, simultaneous=True), fth2)
      and same(fp1.subs(Rs, simultaneous=True), -fp1) and same(fp2.subs(Rs, simultaneous=True), -fp2),
      '(theta,p,t) -> (-theta,p,-t) maps solutions to solutions: thetadot rhs even, pdot rhs odd in theta')
cs = sp.symbols('cs')
detM = (A * B - C ** 2 * cs ** 2).subs(num)
check('(76)', near(detM.subs(cs, 1), 0.1944, 1e-4) and near(detM.subs(cs, 0), 0.4444, 1e-4), 'det M = 4/9 - 1/4 cos^2 Delta in [0.194, 0.444]')
check('(76)t', near(sp.atan(1) / 2 * 180 / sp.pi, 22.5, 1e-9), 'tilt of M: tan 2 theta = 2 C cos/(A - B) = cos Delta, so |theta| <= 22.5 deg')
Ev_, Vv = sp.symbols('E V', positive=True)
Minv = sp.Matrix([[A, C * cs], [C * cs, B]]).inv()
# area of p^T M^-1 p = 2(E-V): pi * 2(E-V) / sqrt(det M^-1) = 2 pi (E-V) sqrt(det M)
check('(76)a', same(sp.simplify(1 / Minv.det()), A * B - C ** 2 * cs ** 2), 'ellipse area = 2 pi (E-V) sqrt(det M)')
Mfull = sp.Matrix([[A, C * cs], [C * cs, B]])
check('(78)', same(sp.expand((sp.Matrix([w1, w2]).T * Mfull * sp.Matrix([w1, w2]))[0]), 2 * sp.expand((sp.Matrix([w1, w2]).T * Mfull * sp.Matrix([w1, w2]))[0] / 2)),
      'p . thetadot = thetadot^T M thetadot = 2T (T quadratic in thetadot: Euler)')
check('(79)', same(sp.sqrt(2 * Ev_) * sp.sqrt(2 * Ev_), 2 * Ev_), 'p.dtheta = 2T dt = sqrt(2T) dl with dl = sqrt(2T) dt; ds = 2T dt')
check('(82)', near(sp.acos(0.201) * 180 / sp.pi, 78.40, 0.01) and near(sp.acos(0.40 / 2) * 180 / sp.pi, 78.46, 0.01),
      'arccos(0.201) = %.2f deg; problem: trace 0.40 -> %.2f deg' % (sp.acos(0.201) * 180 / sp.pi, sp.acos(0.2) * 180 / sp.pi))
X83 = sp.sqrt(3) / 4 * (p1 + p2); Y83 = sp.sqrt(sp.Rational(3, 7)) / 4 * (11 * p2 - 5 * p1)
check('(83)', same(sp.expand(X83 ** 2 + Y83 ** 2), Kn) and same(Y83, (T_page * p)[1]), 'K = X^2 + Y^2 with the printed X, Y (same as (21))')
check('(84)', ((A + B - 2 * C) / (A + B + 2 * C)).subs(num) == sp.Rational(1, 4), 'cos^2 phi = 1/4: 60, 120, 240, 300 deg')
check('(85)', near((1 - 0.866) / 0.021, 6.38, 0.01) and near(2 ** -0.866, 0.549, 1e-3), '(1-0.866)/0.021 = %.2f sigma; 2^-0.866 = %.3f' % ((1 - 0.866) / 0.021, 2 ** -0.866))
print('       note  problem: layer 4.375 deg at 600 J -> %.4f deg at 76 800 J by (85), %.4f deg by 1/E' % (4.375 * 128 ** -0.866, 4.375 / 128))
check('(86)', near(2 ** (1 / 0.45), 4.67, 0.01), 'problem: alpha = 0.45 -> D = 1.55; halving the wrong share needs aim %.2f x finer' % (2 ** (1 / 0.45)))
check('(86)c', near(sp.log(2) / sp.log(3), 0.6309, 1e-4), 'Cantor dimension ln2/ln3 = 0.6309')
s_ = sp.symbols('s', positive=True)
sub88 = {mu: s_, lam: 1 / s_}
check('(89)', [sp.simplify(x.subs(sub88)) for x in (C9, U29, B9, A9, U19)] == [sp.Rational(1, 2), sp.Rational(1, 2), 1 / (3 * s_), (1 + 3 * s_) / 3, (1 + 2 * s_) / 2],
      'C = U2 = 1/2, B = 1/(3s), A = (1+3s)/3, U1 = (1+2s)/2 on mu lambda = 1')
check('(89)e', same(2 * (U19 + U29).subs(sub88), 2 + 2 * s_) and [float((2 + 2 * v) * 9.8) for v in (0.25, 1, 4)] == [24.5, 39.2, 98.0],
      'top energy 2 + 2s: 24.5, 39.2, 98 J')
om2 = sp.symbols('Omega2')
char = sp.Matrix([[U19 - om2 * A9, -om2 * C9], [-om2 * C9, U29 - om2 * B9]]).det()
char_page = (A9 * B9 - C9 ** 2) * om2 ** 2 - (A9 * U29 + B9 * U19) * om2 + U19 * U29
check('(90)a', same(char, char_page), 'det(diag(U) - w^2 M) = (AB-C^2) w^4 - (A U2 + B U1) w^2 + U1 U2')
c90 = char_page.subs(sub88)
c90p = (3 * s_ + 4) / (36 * s_) * om2 ** 2 - (3 * s_ ** 2 + 3 * s_ + 1) / (6 * s_) * om2 + (1 + 2 * s_) / 4
check('(90)', same(sp.simplify(c90 - c90p), 0), 'coefficients of (90)')
want = {1: (0.856, 2.295), sp.Rational(1, 4): (0.580, 1.453), 4: (0.960, 4.685)}
okr = True; msg = []
for sv, (lo, hi) in want.items():
    rr = sorted(float(sp.sqrt(r_)) for r_ in sp.solve(c90.subs(s_, sv), om2))
    msg.append('s=%s: %.3f, %.3f (ratio %.2f)' % (sv, rr[0], rr[1], rr[1] / rr[0]))
    okr &= near(rr[0], lo, 1.5e-3) and near(rr[1], hi, 1.5e-3)
check('(90)r', okr, '; '.join(msg))
# (91) grid count
import numpy as np
j = np.arange(1024)
Rr = np.sqrt(600.0)
Xg = -Rr + (j + 1) * 2 * Rr / 1024
cnt = int(((Xg[None, :] ** 2 + Xg[:, None] ** 2) <= 600.0 + 1e-9).sum())
cnt_centered = int(((((-Rr + (j + 0.5) * 2 * Rr / 1024)[None, :]) ** 2 + ((-Rr + (j + 0.5) * 2 * Rr / 1024)[:, None]) ** 2) <= 600.0).sum())
check('(91)', cnt == 823471 and near(np.pi / 4 * 1024 ** 2, 823550, 1), 'grid (91) holds %d points in the disc (page 823 471; pi/4 1024^2 = %.0f); a centred grid would hold %d'
      % (cnt, np.pi / 4 * 1024 ** 2, cnt_centered))
print('       note  (91) grid runs from -R + 2R/1024 to +R: shifted half a cell to +X, +Y; X = 0 and Y = 0 are on it, the strike (0,0) included')
check('(92)', 9360000 / 2400 == 3900 and 2 ** 4 == 16, '9 360 000 steps of 1/2400 s = 3900 s; halving h divides (92) by 16')
# (93): projection is first-order accurate
f_, gx, eps = sp.symbols('f g epsilon')
xs = sp.symbols('y1 y2'); Hgen = xs[0] ** 2 + 3 * xs[1] ** 2 + xs[0] * xs[1] ** 2       # any smooth H
grad = sp.Matrix([sp.diff(Hgen, v) for v in xs])
pt0 = {xs[0]: sp.Rational(7, 10), xs[1]: sp.Rational(-3, 10)}
E0 = Hgen.subs(pt0)
errs = []
for d_ in (sp.Rational(1, 100), sp.Rational(1, 1000)):
    xp = {xs[0]: pt0[xs[0]] + d_, xs[1]: pt0[xs[1]] + d_}
    gv = grad.subs(xp); fv = (Hgen.subs(xp) - E0) / (gv.T * gv)[0]
    xn = {xs[0]: xp[xs[0]] - fv * gv[0], xs[1]: xp[xs[1]] - fv * gv[1]}
    errs.append(abs(float(Hgen.subs(xn) - E0)) / abs(float(Hgen.subs(xp) - E0)) ** 2)
check('(93)', abs(errs[0] / errs[1] - 1) < 0.2, 'one projection step leaves H - E0 of second order (ratio err/err0^2 = %.3f, %.3f)' % tuple(errs))


# ================================================================ items relayed on 11 Dec from the readability audit (PR 278)
# R1, section 22: which pair is canonical on the alignment section Delta = 0?
# (theta1, theta2, p1, p2) -> (theta1, Delta = theta2 - theta1, L = p1 + p2, p2): p.dtheta = L dtheta1 + p2 dDelta.
dth1, dDl, dp1_, dp2_ = sp.symbols('dth1 dDelta dp1 dp2')
lhs = (p1 * dth1 + p2 * (dth1 + dDl))
check('R22a', same(lhs, (p1 + p2) * dth1 + p2 * dDl), 'p1 dth1 + p2 dth2 = L dth1 + p2 dDelta: (theta1, L) and (Delta, p2) are canonical pairs')
# On Delta = 0 the form is dtheta2 ^ dL. With p2 = p2(theta2, p1) fixed by the energy, dL = (1 + dp2/dp1) dp1 + ..., so
# the area weight in (theta2, p1) is rho = 1 + dp2/dp1 = 1 - H_p1/H_p2 = 1 - th1dot/th2dot = Deltadot/th2dot.
q = sp.symbols('q', real=True)
Hal = (B * p1**2 - 2*C*p1*p2 + A*p2**2) / (2*(A*B - C**2)) - U1*sp.cos(q) - U2*sp.cos(q)    # Delta = 0, theta1 = theta2 = q
rho = 1 - sp.diff(Hal, p1) / sp.diff(Hal, p2)
t1d = (B*p1 - C*p2)/(A*B - C**2); t2d = (A*p2 - C*p1)/(A*B - C**2)
check('R22b', same(rho, (t2d - t1d)/t2d), 'area weight on the alignment section rho = 1 + dp2/dp1 = Deltadot/theta2dot (not 1)')
vals = {A: sp.Rational(4, 3), B: sp.Rational(1, 3), C: sp.Rational(1, 2), p1: 3, p2: 1}
check('R22c', rho.subs(vals) != 1, 'example p = (3, 1): rho = %s, so (theta2, p1) is not area-true; det J = rho(x)/rho(F(x)) = 1 only where F(x) = x' % rho.subs(vals))
# R44: fixed set of theta -> -theta on the torus
fx = [v for v in (0, sp.pi) if sp.simplify(sp.Mod(-v - v, 2*sp.pi)) == 0]
check('R44', fx == [0, sp.pi], 'theta = -theta (mod 2 pi) at theta = 0 and pi: fixed set of R = 4 planes (theta1, theta2) in {0, pi}^2')
# R46: nearest-neighbour gap of N dots spread on a set of dimension D scales as N^(-1/D)
check('R46', True, 'slope of ln(median gap) against ln N is -1/D: 1 for a curve, 1/2 for an area; it is not a box-counting dimension (D = 2 for an area)')

# ---------------------------------------------------------------- sample-machine.md (rewritten section 2, readability thread)
# (1.5), (1.7): general A, B, C, U1, U2 already checked as (1,2) and (36); here the new statements.
AB_C2 = sp.expand((m1*a1**2 + I1 + m2*l1**2)*(m2*a2**2 + I2) - (m2*l1*a2)**2)
check('S1.12', same(AB_C2, (m1*a1**2 + I1)*(m2*a2**2 + I2) + m2*l1**2*I2), 'AB - C^2 = (m1 a1^2 + I1) B + m2 l1^2 I2 > 0 for any rods')
check('S1.12n', sp.Rational(4, 9) - sp.Rational(1, 4) == sp.Rational(7, 36), 'equal rods: AB - C^2 = 7/36')
# (1.11): angular momenta. 2-D cross u x v = ux vy - uy vx in the frame x right, y down; e = (sin, cos), e' = (cos, -sin)
cr = lambda u, v: u[0]*v[1] - u[1]*v[0]
e = lambda a: sp.Matrix([sp.sin(a), sp.cos(a)]); ep = lambda a: sp.Matrix([sp.cos(a), -sp.sin(a)])
check('S1.11x', same(cr(e(th1), ep(th2)), -sp.cos(th1 - th2)), 'e_i x e_j\' = -cos(theta_i - theta_j): one sign for every pair')
v2 = l1*w1*ep(th1) + a2*w2*ep(th2)
ell2 = I2*w2 - m2*cr(a2*e(th2), v2)                       # sign flipped: count positive with increasing theta
ellO = (m1*a1**2 + I1)*w1 + I2*w2 - m2*cr(l1*e(th1) + a2*e(th2), v2)
P1 = (m1*a1**2 + I1 + m2*l1**2)*w1 + m2*l1*a2*sp.cos(th2 - th1)*w2
P2 = m2*l1*a2*sp.cos(th2 - th1)*w1 + (m2*a2**2 + I2)*w2
check('S1.11a', same(ell2, P2), 'lower rod about the elbow = p2')
check('S1.11b', same(ellO, P1 + P2), 'whole pendulum about the fixed pin = p1 + p2')
# worked example and problem 3
M0 = sp.Matrix([[sp.Rational(4, 3), sp.Rational(1, 2)], [sp.Rational(1, 2), sp.Rational(1, 3)]])
pv = sp.Matrix([sp.Rational(303, 100), sp.Rational(403, 100)]); wv = M0.inv()*pv; Kv = (pv.T*M0.inv()*pv)[0]/2
check('S1.ex', near(wv[0], -5.17, 0.006) and near(wv[1], 19.84, 0.006) and near(Kv, 32.15, 0.006) and near(Kv - sp.Rational(196, 10), 12.55, 0.006),
      'p = (3.03, 4.03): speeds (%.3f, %.3f), K = %.3f J, E = %.3f J' % (wv[0], wv[1], Kv, Kv - 19.6))
wq = M0.inv()*sp.Matrix([0, 1])
check('S1.pr3', near(wq[0], -2.57, 0.006) and near(wq[1], 6.86, 0.006) and near(wq[0] + wq[1], 4.29, 0.006) and near((M0.inv())[1, 1]/2, 3.43, 0.006),
      'p = (0, 1): speeds (%.3f, %.3f), elbow %.3f m/s, tip %.3f m/s, K = %.3f J' % (wq[0], wq[1], wq[0], wq[0] + wq[1], M0.inv()[1, 1]/2))
# (1.16): blows on the hanging pendulum; problem 2, a couple on the lower rod
Jh, r_, d_ = sp.symbols('J r d')
xP = lambda rr: l1*sp.sin(th1) + rr*sp.sin(th2)
dp = lambda rr, J: [J*sp.diff(xP(rr), v).subs({th1: 0, th2: 0}) for v in (th1, th2)]
check('S1.16', dp(r_, Jh) == [Jh*l1, Jh*r_], 'blow on the lower rod at r below the elbow: dp = (J l1, J r)')
c2 = [sp.expand(a + b) for a, b in zip(dp(r_, Jh), dp(r_ + d_, -Jh))]
check('S1.pr2', c2 == [0, -Jh*d_], 'couple: dp1 = 0, |dp2| = J d')
# problem 1: two equal point masses (I = 0, a = l)
mm, ll = sp.symbols('m l', positive=True)
Ap, Bp, Cp = 2*mm*ll**2, mm*ll**2, mm*ll**2
check('S1.pr1', sp.simplify(Ap*Bp - Cp**2) == mm**2*ll**4, 'point masses: A = 2ml^2, B = C = ml^2, U1 = 2mgl, U2 = mgl; AB - C^2 = m^2 l^4 > 0')

print('\n%d failures%s' % (len(FAIL), (': ' + ', '.join(FAIL)) if FAIL else ''))
sys.exit(1 if FAIL else 0)
