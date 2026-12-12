"""Symbolic and arithmetic checks for the Part 4 drafts (chapters 12, 13, 14) of the Fig. 13 story.

No integration and no stored data: every check is algebra on the model of chapter 1, or arithmetic on numbers the live page
states. Run:  python3 notes/fig13/readability/chapters/check_part4.py   (exits 1 on any failure)
"""
import sys
import sympy as sp
import numpy as np

fails = 0


def check(tag, ok, note):
    global fails
    print(('  ok  ' if ok else 'FAIL  ') + tag.ljust(10) + note)
    if not ok:
        fails += 1


def near(a, b, tol):
    return abs(float(a) - float(b)) <= tol


# ---------------------------------------------------------------- the model of chapter 1, any rods
A, B, C, U1, U2, g = sp.symbols('A B C U1 U2 g', positive=True)
th1, th2, p1, p2, tau = sp.symbols('theta1 theta2 p1 p2 tau', real=True)
D = th2 - th1
detM = A * B - C ** 2 * sp.cos(D) ** 2
T = (B * p1 ** 2 - 2 * C * sp.cos(D) * p1 * p2 + A * p2 ** 2) / (2 * detM)
V = U1 * (1 - sp.cos(th1)) + U2 * (1 - sp.cos(th2))          # zero with both rods hanging (notation.md section 3)
H = T + V
w1, w2 = sp.diff(H, p1), sp.diff(H, p2)                       # angular speeds
f = sp.Matrix([w1, w2, -sp.diff(H, th1) + tau, -sp.diff(H, th2)])   # (1.15) with the motor torque on p1
eq = {A: sp.Rational(4, 3), B: sp.Rational(1, 3), C: sp.Rational(1, 2), U1: sp.Rational(147, 10), U2: sp.Rational(49, 10)}

# ---------------------------------------------------------------- chapter 12
# 12a: (theta1, L) and (Delta, p2) are canonical pairs: p1 dth1 + p2 dth2 = L dth1 + p2 dDelta
dth1, dth2 = sp.symbols('dth1 dth2')
L = p1 + p2
check('12a', sp.simplify(p1 * dth1 + p2 * dth2 - (L * dth1 + p2 * (dth2 - dth1))) == 0, 'p.dtheta = L dtheta1 + p2 dDelta')

# 12b: at fixed energy and pose, dp2/dp1 = -w1/w2, so rho = 1 + dp2/dp1 = Delta-dot / theta2-dot
dp2dp1 = -sp.diff(H, p1) / sp.diff(H, p2)                     # implicit differentiation of H = E at fixed theta
rho = 1 + dp2dp1
check('12b', sp.simplify(rho - (w2 - w1) / w2) == 0, 'rho = 1 + dp2/dp1 = (w2 - w1)/w2 = Delta-dot/theta2-dot (any rods, any pose)')

# 12c: equal rods, hanging, p = (3, 1): rho = 4; butterfly strike: rho
M0inv = sp.Rational(36, 7) * sp.Matrix([[sp.Rational(1, 3), -sp.Rational(1, 2)], [-sp.Rational(1, 2), sp.Rational(4, 3)]])
def speeds(a, b):
    v = M0inv * sp.Matrix([a, b]); return v[0], v[1]
a1, a2 = speeds(3, 1)
check('12c', sp.simplify((a2 - a1) / a2) == 4, 'rho = 4 at p = (3, 1) hanging (speeds %s, %s rad/s)' % (a1, a2))
pb = (sp.Float('3.557313'), sp.Float('12.211005'))
b1, b2 = speeds(*pb)
rho_b = (b2 - b1) / b2
check('12c-B', near(rho_b, 1.339, 5e-4), 'butterfly strike: rho = %.4f' % rho_b)

# 12d: hanging, the energy is quadratic in p2; its two roots are symmetric about (C/A) p1, where theta2-dot = 0
q = sp.symbols('q')
Kq = T.subs({th1: 0, th2: 0, p2: q})
roots = sp.solve(sp.Eq(Kq, T.subs({th1: 0, th2: 0})), q)
check('12d', any(sp.simplify(r - (2 * C / A * p1 - p2)) == 0 for r in roots), 'second root p2\' = 2(C/A)p1 - p2: symmetric about (C/A)p1')
w2_0 = sp.simplify(w2.subs({th1: 0, th2: 0}))
check('12e', sp.simplify(w2_0 - A * (p2 - C / A * p1) / (A * B - C ** 2)) == 0, 'theta2-dot hanging = A (p2 - (C/A) p1)/(AB - C^2): opposite signs on the two roots')
check('12e-eq', sp.Rational(1, 2) / sp.Rational(4, 3) == sp.Rational(3, 8), 'equal rods: C/A = 3/8, so p2\' = (3/4)p1 - p2')

# 12f: a 2x2 matrix of determinant 1 has eigenvalues from Lambda^2 - tr Lambda + 1 = 0
lam, tr = sp.symbols('Lambda tr')
Mx = sp.Matrix([[sp.Symbol('m11'), sp.Symbol('m12')], [sp.Symbol('m21'), sp.Symbol('m22')]])
cp = Mx.charpoly(lam).as_expr()
check('12f', sp.simplify(cp - (lam ** 2 - Mx.trace() * lam + Mx.det())) == 0, 'char. polynomial = Lambda^2 - tr Lambda + det')
Lp = sp.Float('1.01977'); Lm = sp.Float('0.98062')
check('12g', near(Lp + 1 / Lp, 2.00038, 1e-5), 'butterfly: Lambda+ + 1/Lambda+ = %.5f' % (Lp + 1 / Lp))
check('12h', near(Lp * Lm, 1.0, 2e-5), 'Lambda+ Lambda- = %.6f (page (56))' % (Lp * Lm))
L01 = sp.nsolve(lam + 1 / lam - 2.01, lam, 1.2)
check('12i', near(L01, 1.105, 3e-4), 'trace within 0.01 of 2 <=> Lambda+ < %.4f: growth under about 10 %% a lap is invisible to the test' % L01)
Lneg = (-14.8 - sp.sqrt(14.8 ** 2 - 4)) / 2
check('12j', near(Lneg, -14.73, 0.01), 'tr = -14.8: Lambda = %.3f and %.4f (flips side and grows 14.7 times per return)' % (Lneg, 1 / Lneg))
ang = sp.acos(sp.Float(0.98)) * 180 / sp.pi
check('12k', near(ang, 11.48, 0.01), 'tr = 1.96: Lambda = exp(+-i %.2f deg), turn per return of the closed orbit' % ang)
efold = 1 / sp.log(Lp)
laps = sp.log(10 ** 5) / sp.log(Lp)
check('12l', near(efold, 51.1, 0.1) and near(laps, 588, 1) and near(laps * 2.659405 / 60, 26.1, 0.1),
      'e-folding %.1f laps; 1e-6 -> 0.1 in %.0f laps = %.1f min' % (efold, laps, laps * 2.659405 / 60))
check('12m', near((Lp - 1) * 100, 1.977, 1e-3) and near((1 - Lm) * 100, 1.938, 1e-3),
      'Lambda+ grows %.3f %% a lap; Lambda- shrinks %.3f %% (page: "shrinks by the same factor": 1/Lambda+)' % ((Lp - 1) * 100, (1 - Lm) * 100))

# 12n: symplectic pairing: for a random symplectic 4x4 matrix the eigenvalues come as Lambda, 1/Lambda
rng = np.random.default_rng(0)
Om = np.block([[np.zeros((2, 2)), np.eye(2)], [-np.eye(2), np.zeros((2, 2))]])
S = rng.normal(size=(4, 4)); S = S + S.T
from scipy.linalg import expm
Jm = expm(Om @ S * 0.3)
ev = np.linalg.eigvals(Jm)
check('12n', np.allclose(Jm.T @ Om @ Jm, Om) and np.allclose(np.sort_complex(ev), np.sort_complex(1 / ev)),
      'random symplectic matrix: J^T w J = w and its eigenvalue set equals its inverse set')

# 12o: an energy change of a closed orbit gives the Jordan block: Phi (dz_E) = dz_E - (dt_lap/dE) dE f
#      checked on the plain pendulum's small-swing-free example: harmonic oscillator has dt_lap/dE = 0 -> no block;
#      the rotor theta-dot = p/I, period 2 pi I/p: a lap at fixed time shifts theta by -(2 pi I / p^2) dp * (p/I) ... sign check
Ir, pr, dp = sp.symbols('I_r p_r dp', positive=True)
tlap = 2 * sp.pi * Ir / pr
shift = (pr + dp) / Ir * tlap - 2 * sp.pi                     # extra angle after one lap of the reference period
check('12o', sp.simplify(sp.series(shift, dp, 0, 2).removeO() - (2 * sp.pi / pr) * dp) == 0 and
      sp.simplify(-sp.diff(tlap, pr) * dp * pr / Ir - (2 * sp.pi / pr) * dp) == 0,
      'free rotor: a momentum change dp shifts the angle after one lap by -(dt_lap/dp) dp x speed: the Jordan block')

# ---------------------------------------------------------------- chapter 13
check('13a', near(b1, -25.30, 0.005) and near(b2, 74.59, 0.005), 'butterfly speeds %.3f, %.3f rad/s ((46))' % (b1, b2))
Kb = (pb[0] * b1 + pb[1] * b2) / 2
Kb2 = sp.Rational(6, 7) * pb[0] ** 2 - sp.Rational(18, 7) * pb[0] * pb[1] + sp.Rational(24, 7) * pb[1] ** 2
check('13b', near(Kb, 410.38, 0.01) and near(Kb2, Kb, 1e-9), 'K = %.3f J by 1/2 p.theta-dot and by (1.18); with V = 0 hanging E_B = K' % Kb)
check('13c', near(Kb - 19.6, 390.78, 0.01), 'the page\'s 390.78 J is the same energy counted from V = -19.6 J hanging')
check('13d', near(pb[1] - 8.653692, pb[0], 1e-6) and near(pb[1] / pb[0], 3.433, 1e-3),
      'two blows: lower-rod end 12.211005 N s gives (12.211005, 12.211005); elbow -8.653692 N s gives (-8.653692, 0); p2/p1 = %.3f' % (pb[1] / pb[0]))
check('13e', near(b1 / (2 * sp.pi), -4.03, 0.01) and near(b2 / (2 * sp.pi), 11.87, 0.01), 'turns a second: %.2f, %.2f' % (b1 / (2 * sp.pi), b2 / (2 * sp.pi)))
check('13f', near(39.2 / Kb, 0.0955, 1e-4), 'V spans 0..39.2 J: at most %.1f %% of the 410.38 J moves between T and V' % (100 * 39.2 / Kb))

# 13g: pin force. sum m_i r_ci'' = (U1/g)(th1'' e1' - th1'^2 e1) + (U2/g)(th2'' e2' - th2'^2 e2)
m1, m2, a1s, a2s, l1 = sp.symbols('m1 m2 a1 a2 l1', positive=True)
t = sp.symbols('t')
q1, q2 = sp.Function('q1')(t), sp.Function('q2')(t)
e = lambda th: sp.Matrix([sp.sin(th), sp.cos(th)])
ep = lambda th: sp.Matrix([sp.cos(th), -sp.sin(th)])
rc1 = a1s * e(q1); rc2 = l1 * e(q1) + a2s * e(q2)
acc = m1 * sp.diff(rc1, t, 2) + m2 * sp.diff(rc2, t, 2)
U1g, U2g = m1 * a1s + m2 * l1, m2 * a2s
form = U1g * (sp.diff(q1, t, 2) * ep(q1) - sp.diff(q1, t) ** 2 * e(q1)) + U2g * (sp.diff(q2, t, 2) * ep(q2) - sp.diff(q2, t) ** 2 * e(q2))
check('13g', sp.simplify(acc - form) == sp.zeros(2, 1), 'm1 r_c1\'\' + m2 r_c2\'\' = (U1/g)(th1\'\' e1\' - th1\'^2 e1) + (U2/g)(th2\'\' e2\' - th2\'^2 e2)')

# 13h: hanging, theta-double-dot = 0 for any momenta (the momenta do not change and M^-1 is stationary in Delta)
th_dd = [sp.diff(w, th1) * w1 + sp.diff(w, th2) * w2 + sp.diff(w, p1) * f[2] + sp.diff(w, p2) * f[3] for w in (w1, w2)]
check('13h', all(sp.simplify(x.subs({th1: 0, th2: 0, tau: 0})) == 0 for x in th_dd), 'hanging: th1\'\' = th2\'\' = 0 for every strike')
pull = 9.8 * 2 + sp.Rational(3, 2) * b1 ** 2 + sp.Rational(1, 2) * b2 ** 2
check('13i', near(pull, 3761, 1.0), 'pull on the pin at the strike instant, equal rods: %.0f N straight down' % pull)

# ---------------------------------------------------------------- chapter 14
Hdot = sum(sp.diff(H, v) * fv for v, fv in zip((th1, th2, p1, p2), f))
check('14a', sp.simplify(Hdot - tau * w1) == 0, 'dH/dt = tau theta1-dot along (1.15) with the motor ((57))')
check('14b', sp.simplify(f[2] + f[3] - (tau - U1 * sp.sin(th1) - U2 * sp.sin(th2))) == 0, 'dL/dt = tau - U1 sin th1 - U2 sin th2 ((58))')
mir = {th1: -th1, th2: -th2, p1: -p1, p2: -p2, tau: -tau}
check('14c', all(sp.simplify(f[i].subs(mir, simultaneous=True) + f[i]) == 0 for i in range(4)) and sp.simplify(H.subs(mir, simultaneous=True) - H) == 0,
      'H(-z) = H(z) and the right sides are odd: -z(t) is a motion for -tau(t) (mirror butterfly)')
GE, E, EB, w1s = sp.symbols('Gamma_E E E_B w1', real=True)
Edot = GE * (EB - E) * w1s ** 2
check('14d', sp.simplify((E - EB) * Edot + GE * (E - EB) ** 2 * w1s ** 2) == 0, 'd/dt (1/2)(E - E_B)^2 = -Gamma_E (E - E_B)^2 theta1-dot^2 ((60))')
check('14e', near(sp.sqrt(0.05), 0.2236, 1e-4), 'weight 0.05 counts 1 kg m^2/s of momentum as %.3f rad of angle' % sp.sqrt(0.05))

# 14f: least effort to move the end-of-lap state by dz: effort sum tau_n^2 dt = dz^T (sum g g^T / dt)^-1 dz
Gs = sp.Matrix(sp.symbols('g0:6')).reshape(2, 3)               # 3 steps, 2-component state (enough for the identity)
dt_, z0, z1 = sp.symbols('dt z0 z1', positive=True)
taus = sp.symbols('u0:3'); lm = sp.symbols('lm0:2')
Lag = dt_ * sum(u ** 2 for u in taus) - sum(lm[i] * (sum(Gs[i, n] * taus[n] for n in range(3)) - (z0, z1)[i]) for i in range(2))
sol = sp.solve([sp.diff(Lag, v) for v in list(taus) + list(lm)], list(taus) + list(lm), dict=True)[0]
effort = sp.simplify(dt_ * sum(sol[u] ** 2 for u in taus))
Wd = (Gs * Gs.T) / dt_
zz = sp.Matrix([z0, z1])
check('14f', sp.simplify(effort - (zz.T * Wd.inv() * zz)[0]) == 0, 'least effort = dz^T (sum g_n g_n^T / dt)^-1 dz (Lagrange multipliers)')

# 14g: one dynamic-programming step: minimising over tau gives the Riccati update and the gain (65)
n = 2
Phs = sp.Matrix(n, n, sp.symbols('f0:4')); bs = sp.Matrix(n, 1, sp.symbols('b0:2'))
P11, P12, P22 = sp.symbols('P11 P12 P22'); Pn = sp.Matrix([[P11, P12], [P12, P22]])
W11, W22, wt, x0, x1, u = sp.symbols('W11 W22 w_tau x0 x1 u', positive=True)
Wq = sp.diag(W11, W22)
x = sp.Matrix([x0, x1])
cost = (x.T * Wq * x)[0] + wt * u ** 2 + ((Phs * x + bs * u).T * Pn * (Phs * x + bs * u))[0]
ustar = sp.solve(sp.diff(cost, u), u)[0]
den = wt + (bs.T * Pn * bs)[0]
Gain = (bs.T * Pn * Phs) / den
check('14g', sp.simplify(ustar + (Gain * x)[0]) == 0, 'tau* = -Gamma_n dz with Gamma_n = b^T Pi Phi / (w_tau + b^T Pi b)')
Pnew = Wq + Phs.T * Pn * Phs - (Phs.T * Pn * bs) * (bs.T * Pn * Phs) / den
check('14h', sp.simplify(cost.subs(u, ustar) - (x.T * Pnew * x)[0]) == 0, 'cost at tau* = dz^T Pi_n dz with the Riccati update (65): the cost to go stays quadratic')

# 14i: the lock: solve (66) for (alpha0, alpha1); the denominator is the variance of theta1-dot
al0, al1, m1d, m2d, Ed, Ld = sp.symbols('alpha0 alpha1 m1 m2 Edot Ldot')   # m1 = <th1'>, m2 = <th1'^2>
s = sp.solve([sp.Eq(Ed, al0 * m2d + al1 * m1d), sp.Eq(Ld, al0 * m1d + al1)], [al0, al1])
check('14i', sp.simplify(s[al0] - (Ed - m1d * Ld) / (m2d - m1d ** 2)) == 0 and sp.simplify(s[al1] - (Ld - s[al0] * m1d)) == 0, '(67) solves (66)')
ys = sp.symbols('y0:3', real=True)
mean = sum(ys) / 3
check('14j', sp.expand(sum(y ** 2 for y in ys) / 3 - mean ** 2 - sum((y - mean) ** 2 for y in ys) / 3) == 0, '<y^2> - <y>^2 = <(y - <y>)^2> >= 0: zero only for an even turn')
Psi0, GPsi, aPsi, Lbar, Psi_t = sp.symbols('Psi0 Gamma_Psi alpha_Psi Lbar Psi')
Lref = Lbar - GPsi / aPsi * Psi_t
check('14k', sp.simplify(aPsi * (Lref - Lbar) + GPsi * Psi_t) == 0, 'L_ref = Lbar - (Gamma_Psi/alpha_Psi) Psi gives Psi-dot = -Gamma_Psi Psi; time constant 1/0.8 s = 1.25 s')
check('14l', sp.simplify((w1 * (-w2) + w2 * w1)) == 0, 'a strike change along (-theta2-dot, theta1-dot) keeps K to first order (dK = theta-dot . dp)')
check('14m', all(near(a + 19.6, b, 1e-9) for a, b in [(60, 79.6), (262, 281.6), (970, 989.6), (768, 787.6), (669, 688.6), (313, 332.6), (506, 525.6), (689.0, 708.6)]),
      'page energies (old zero) + 19.6 J = energies with V = 0 hanging')
dtc = 2.659405 / 2400
check('14n', near(dtc * 1000, 1.108, 1e-3), 'control step t_lap/2400 = %.4f ms' % (dtc * 1000))

print('\n%d failure(s)' % fails)
sys.exit(1 if fails else 0)
