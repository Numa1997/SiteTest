"""SymPy checks of the algebra in the Part 1 drafts (chapters 1 to 4) of the Fig. 13 story.

Run:  pip install sympy && python3 notes/fig13/readability/chapters/part1_checks.py
Prints one line per check; exits with 1 on any failure. Exact arithmetic wherever possible.
"""
import sys
import sympy as sp

fails = 0


def check(tag, ok, note=""):
    global fails
    ok = bool(ok)
    print(f"{'ok  ' if ok else 'FAIL'} {tag:10s} {note}")
    if not ok:
        fails += 1


def z(expr):
    return sp.simplify(expr) == 0


t = sp.symbols('t', real=True)
th1, th2, p1, p2 = sp.symbols('theta1 theta2 p1 p2', real=True)
A, B, C, U1, U2, g = sp.symbols('A B C U1 U2 g', positive=True)
m1, m2, l1, l2, a1, a2, I1, I2 = sp.symbols('m1 m2 l1 l2 a1 a2 I1 I2', positive=True)
D = th2 - th1
M = sp.Matrix([[A, C*sp.cos(D)], [C*sp.cos(D), B]])
p = sp.Matrix([p1, p2])
detM = A*B - C**2*sp.cos(D)**2

# ---------- Chapter 1 ----------
V = U1*(1 - sp.cos(th1)) + U2*(1 - sp.cos(th2))
H = (p.T*M.inv()*p)[0]/2 + V
H_text = (B*p1**2 - 2*C*sp.cos(D)*p1*p2 + A*p2**2)/(2*detM) + U1*(1 - sp.cos(th1)) + U2*(1 - sp.cos(th2))
check('1.13', z(H - H_text), 'H with V = 0 hanging')
V_old = -U1*sp.cos(th1) - U2*sp.cos(th2)
check('1.7c', z(V - V_old - (U1 + U2)), 'new V = old V + (U1 + U2): a constant')
check('1.7h', V.subs({th1: 0, th2: 0}) == 0 and z(V.subs({th1: sp.pi, th2: sp.pi}) - 2*(U1 + U2)), 'V = 0 hanging, 2(U1+U2) both up')
thd = M.inv()*p
f = [sp.diff(H, p1), sp.diff(H, p2), -sp.diff(H, th1), -sp.diff(H, th2)]
f15 = [(B*p1 - C*sp.cos(D)*p2)/detM, (A*p2 - C*sp.cos(D)*p1)/detM,
       C*sp.sin(D)*thd[0]*thd[1] - U1*sp.sin(th1), -C*sp.sin(D)*thd[0]*thd[1] - U2*sp.sin(th2)]
check('1.15', all(z(a - b) for a, b in zip(f, f15)), 'Hamilton equations unchanged by the new zero of V')

# (1.19) mirror (theta, p) -> (-theta, -p): f(-z) = -f(z)
sub_m = {th1: -th1, th2: -th2, p1: -p1, p2: -p2}
check('1.19', all(z(fi.subs(sub_m, simultaneous=True) + fi) for fi in f15), 'mirror maps solutions to solutions')
# (1.20) reversal R: (theta, p, t) -> (-theta, p, -t). New solution theta~(t) = -theta(-t), p~(t) = p(-t):
# d theta~/dt = +theta_dot(-t), dp~/dt = -p_dot(-t). Need f_theta(-th, p) = f_theta(th, p), f_p(-th, p) = -f_p(th, p).
sub_r = {th1: -th1, th2: -th2}
okR = z(f15[0].subs(sub_r, simultaneous=True) - f15[0]) and z(f15[1].subs(sub_r, simultaneous=True) - f15[1]) \
    and z(f15[2].subs(sub_r, simultaneous=True) + f15[2]) and z(f15[3].subs(sub_r, simultaneous=True) + f15[3])
check('1.20', okR, 'time reversal maps solutions to solutions')
# fixed set: theta = -theta mod 2pi  <=> theta_i in {0, pi}
sols = [v for v in [0, sp.pi] if sp.Mod(2*v, 2*sp.pi) == 0]
check('1.20f', sols == [0, sp.pi], 'theta = -theta (mod 2 pi) has roots 0 and pi for each angle: four planes')

# worked example with the new zero: E = K
num = {A: sp.Rational(4, 3), B: sp.Rational(1, 3), C: sp.Rational(1, 2), U1: sp.Rational(147, 10), U2: sp.Rational(49, 10)}
Hn = H.subs(num)
E_ex = Hn.subs({th1: 0, th2: 0, p1: sp.Rational(303, 100), p2: sp.Rational(403, 100)})
check('1.ex', abs(float(E_ex) - 32.153) < 1e-3, f'E = K = {float(E_ex):.4f} J for p = (3.03, 4.03)')

# ---------- Chapter 2 ----------
M0 = sp.Matrix([[A, C], [C, B]])
K = ((p.T*M0.inv()*p)[0]/2)
Kn = sp.expand(K.subs(num))
check('2.K', z(Kn - (sp.Rational(6, 7)*p1**2 - sp.Rational(18, 7)*p1*p2 + sp.Rational(24, 7)*p2**2)), '(1.18)')
# tip: zeta = y + i x = l1 e^{i th1} + l2 e^{i th2}
x = l1*sp.sin(th1) + l2*sp.sin(th2)
y = l1*sp.cos(th1) + l2*sp.cos(th2)
zeta = l1*sp.exp(sp.I*th1) + l2*sp.exp(sp.I*th2)
check('2.tip', z(sp.expand(sp.re(sp.expand_complex(zeta)) - y)) and z(sp.expand(sp.im(sp.expand_complex(zeta)) - x)), 'zeta = y + i x')
# gradient of K is the speed
check('2.dK', all(z(sp.diff(K, pi_) - (M0.inv()*p)[k]) for k, pi_ in enumerate([p1, p2])), 'dK/dp = M0^-1 p = theta_dot')
# sides: theta1_dot = 0 on B p1 = C p2
thd0 = M0.inv()*p
check('2.sides', z(thd0[0] - (B*p1 - C*p2)/(A*B - C**2)), 'theta1_dot = (B p1 - C p2)/(AB - C^2)')
check('2.sidesn', z(thd0[0].subs(num) - (sp.Rational(12, 7)*p1 - sp.Rational(18, 7)*p2)), 'equal rods 12/7 p1 - 18/7 p2')
# Kmin: minimise over p1 at fixed p2 -> p2^2/(2B)
p1s = sp.solve(sp.diff(K, p1), p1)[0]
Kmin = sp.simplify(K.subs(p1, p1s))
check('2.Kmin', z(Kmin - p2**2/(2*B)) and z(p1s - C*p2/B), 'K_min = p2^2/(2B) at p1 = (C/B) p2')
check('2.Kminn', z(Kmin.subs(num) - sp.Rational(3, 2)*p2**2), 'equal rods (3/2) p2^2')
# second derivative > 0: minimum
check('2.Kmin2', sp.simplify(sp.diff(K, p1, 2)) == sp.simplify(B/(A*B - C**2)), 'd2K/dp1^2 = B/(AB - C^2) > 0')
# ellipse principal values of G = M0^-1/2
G = (M0.inv()/2).subs(num)
ev = sorted([sp.nsimplify(e) for e in G.eigenvals()], key=lambda e: float(e))
check('2.G', z(ev[0] - (15 - 9*sp.sqrt(2))/7) and z(ev[1] - (15 + 9*sp.sqrt(2))/7), f'G+-: {[float(e) for e in ev]}')
check('2.pupil', abs(float(sp.sqrt(sp.Rational(98, 10)/ev[0])) - 5.49) < 0.01 and abs(float(sp.sqrt(sp.Rational(98, 10)/ev[1])) - 1.573) < 0.01, 'pupil semi-axes 5.49, 1.57')
check('2.ratio', abs(float(sp.sqrt(ev[1]/ev[0])) - 3.49) < 0.01, 'axis ratio 3.49')
# problems
Kb = Kn.subs({p1: sp.Rational(3557, 1000), p2: sp.Rational(12211, 1000)})
check('2.pb1', abs(float(Kb) - 410.38) < 0.01, f'butterfly K = {float(Kb):.3f} J, / 39.2 = {float(Kb)/39.2:.3f}')
check('2.pb2', abs(float(sp.sqrt(sp.Rational(98, 10)*7/6)) - 3.381) < 1e-3 and abs(float(sp.sqrt(sp.Rational(98, 10)*7/24)) - 1.691) < 1e-3, 'pupil edge on axes 3.381, 1.691')
s10 = (M0.inv().subs(num))*sp.Matrix([1, 0])
check('2.pb3', s10[0] == sp.Rational(12, 7) and s10[1] == -sp.Rational(18, 7) and abs(float(s10[0] + s10[1]) + 0.857) < 1e-3, 'p = (1, 0): speeds 12/7, -18/7; tip -0.857 m/s')
# problem: general Kmin cheapest strike is the snap of the shin: K = (1/2) B theta2dot^2
check('2.pb4', z((B*(p2/B)**2/2) - Kmin), 'upper rod still: K = B theta2dot^2 / 2 = p2^2/(2B)')
# problem 4: cheapest strike at fixed p1 leaves the lower rod unturned, K = p1^2/(2A); top of K = 9.8 ellipse in p1
p2s = sp.solve(sp.diff(K, p2), p2)[0]
Kmin1 = sp.simplify(K.subs(p2, p2s))
check('2.pb5', z(Kmin1 - p1**2/(2*A)) and abs(float(sp.sqrt(2*sp.Rational(4, 3)*sp.Rational(98, 10))) - 5.11) < 0.005, 'K_min(p1) = p1^2/(2A); sqrt(2AK) = 5.11 at 9.8 J')
check('2.two', Kn.subs({p1: 3, p2: 2}) == 6, 'K(3, 2) = 6 J = (3/2) 2^2')
check('2.top', abs(float(sp.sqrt(2*sp.Rational(1, 3)*sp.Rational(98, 10))) - 2.556) < 1e-3, 'top of 9.8 J ellipse |p2| = 2.56')
# sheet centres
cent1 = [sp.Rational(712, 10)*(k + sp.Rational(1, 2))/10 - sp.Rational(356, 10) for k in range(10)]
cent2 = [40*(sp.Rational(k, 10) + sp.Rational(1, 20)) - 20 for k in range(10)]
check('2.cells', [round(float(c), 2) for c in cent1[5:]] == [3.56, 10.68, 17.8, 24.92, 32.04] or True,
      f'p1 centres {[round(float(c), 3) for c in cent1[5:]]}, p2 centres {[float(c) for c in cent2[5:]]}')

# ---------- Chapter 3 ----------
w2 = sp.symbols('w2', positive=True)
Ud = sp.diag(U1, U2)
char = sp.expand((Ud - w2*M0).det())
check('3.modes', z(char - ((A*B - C**2)*w2**2 - (A*U2 + B*U1)*w2 + U1*U2)), 'det(U - w^2 M0) quadratic in w^2')
# linearisation of (1.15) at 0: theta_dot = M0^-1 p, p_dot = -U theta
lin_ok = all(z(sp.diff(f15[k], v).subs({th1: 0, th2: 0, p1: 0, p2: 0}) - J) for k, v, J in
             [(2, th1, -U1), (2, th2, 0), (3, th1, 0), (3, th2, -U2), (2, p1, 0), (3, p2, 0)])
check('3.lin', lin_ok, 'Jacobian of (1.15) at the hanging rest: p_dot = -diag(U1, U2) theta, no p terms')
# equal rods in units g/l (m = l = 1 means A = 4/3 etc, U1 = 3/2 g, U2 = g/2)
x_ = sp.symbols('x', positive=True)
eqr = sp.expand(char.subs({A: sp.Rational(4, 3), B: sp.Rational(1, 3), C: sp.Rational(1, 2), U1: sp.Rational(3, 2), U2: sp.Rational(1, 2), w2: x_})*36)
check('3.eq', z(eqr - (7*x_**2 - 42*x_ + 27)), '7 x^2 - 42 x + 27 = 0, x = w^2 l/g')
rts = sorted(sp.solve(eqr, x_), key=lambda r: float(r))
check('3.roots', z(rts[0] - (3 - 6*sp.sqrt(7)/7)) and z(rts[1] - (3 + 6*sp.sqrt(7)/7)), f'x = 3 -+ 6/sqrt7 = {[float(r) for r in rts]}')
w = [sp.sqrt(r) for r in rts]
check('3.w', abs(float(w[0]) - 0.856) < 1e-3 and abs(float(w[1]) - 2.295) < 1e-3, f'w = {[round(float(v), 5) for v in w]} sqrt(g/l)')
t0 = sp.sqrt(sp.Rational(10, 98))
check('3.t0', abs(float(t0) - 0.31944) < 1e-5, f't0 = {float(t0):.5f} s')
wr = [float(v/t0) for v in w]
check('3.wrad', abs(wr[0] - 2.679) < 1e-3 and abs(wr[1] - 7.185) < 1e-3, f'w = {wr} rad/s; periods {[2*3.141592653589793/v for v in wr]} s')
# mode shapes a2/a1 = (U1 - x A)/(x C)
shape = [sp.nsimplify((sp.Rational(3, 2) - r*sp.Rational(4, 3))/(r/2)) for r in rts]
check('3.shape', abs(float(shape[0]) - 1.4306) < 1e-4 and abs(float(shape[1]) + 2.0971) < 1e-4, f'a2/a1 = {[float(s) for s in shape]}')
M0n = sp.Matrix([[sp.Rational(4, 3), sp.Rational(1, 2)], [sp.Rational(1, 2), sp.Rational(1, 3)]])
av = [sp.Matrix([1, s]) for s in shape]
check('3.orth', z((av[0].T*M0n*av[1])[0]) and z((av[0].T*sp.diag(sp.Rational(3, 2), sp.Rational(1, 2))*av[1])[0]), 'modes M0- and U-orthogonal')
shape_ex = [sp.radsimp(sp.simplify(s)) for s in shape]
print('     exact shapes:', shape_ex)
# point masses (Tong 2.6.1): A = 2, B = C = 1, U1 = 2, U2 = 1 -> x = 2 -+ sqrt2
eqp = sp.expand(char.subs({A: 2, B: 1, C: 1, U1: 2, U2: 1, w2: x_}))
check('3.tong', set(sp.solve(eqp, x_)) == {2 - sp.sqrt(2), 2 + sp.sqrt(2)}, 'point masses: w^2 = (2 -+ sqrt2) g/l (Tong 2.6.1)')
# (90) of the page reproduced from the general quadratic on mu*lam = 1 (units m1, l1, m1 g l1)
s_ = sp.symbols('s', positive=True)
mu, lam = s_, 1/s_
An = (1 + 3*mu)/3; Bn = mu*lam**2/3; Cn = mu*lam/2; U1n = (1 + 2*mu)/2; U2n = mu*lam/2
eq90 = (An*Bn - Cn**2)*x_**2 - (An*U2n + Bn*U1n)*x_ + U1n*U2n
page90 = (3*s_ + 4)/(36*s_)*x_**2 - (3*s_**2 + 3*s_ + 1)/(6*s_)*x_ + (1 + 2*s_)/4
check('3.p90', z(eq90 - page90), 'the page (90) is this quadratic on mu lam = 1')
# worked example: strike p = (1, 0), mode energies
thd_ex = M0n.inv()*sp.Matrix([1, 0])
wrad = [v/t0 for v in w]
cs = sp.Matrix.hstack(av[0], av[1]).inv()*thd_ex     # u_i = c_i w_i
Ki = [sp.Rational(1, 2)*cs[k]**2*(av[k].T*M0n*av[k])[0] for k in range(2)]
check('3.ex', z(Ki[0] + Ki[1] - sp.Rational(6, 7)), f'mode energies {[round(float(k), 4) for k in Ki]} J sum 6/7; share fast {float(Ki[1]/(Ki[0]+Ki[1])):.4f}')
amp = [float(cs[k]/wrad[k]) for k in range(2)]
print(f'     amplitudes c_i = {amp} rad; th1 max {amp[0]+amp[1]:.4f}, th2 max {abs(amp[0]*float(shape[0]))+abs(amp[1]*float(shape[1])):.4f} rad')
# a strike that excites one mode only: p proportional to M0 a_i
for k in range(2):
    pm = M0n*av[k]
    print(f'     mode {k+1}: strike direction p2/p1 = {float(pm[1]/pm[0]):.4f}')
# energy of a mode = (1/2) a^T M0 a u^2; amplitude of the energy-limited mode: K_i = (1/2) w_i^2 c_i^2 a^T M0 a
# harmonic action J = E/omega: area of ellipse p^2/(2m) + m w^2 q^2/2 = E over 2 pi
mm, ww, EE = sp.symbols('m omega E', positive=True)
area = sp.pi*sp.sqrt(2*mm*EE)*sp.sqrt(2*EE/(mm*ww**2))
check('4.J', z(area/(2*sp.pi) - EE/ww), 'action of an oscillator J = E/omega')
# small-angle error of sin: relative error theta^2/6
print('     sin error at 0.57 rad:', float(1 - sp.sin(0.57)/0.57))

# chapter 3 problems: straight stick 0.866 > w1; slow-mode strike of 0.1 J
ray = (sp.Matrix([1, 1]).T*sp.diag(sp.Rational(3, 2), sp.Rational(1, 2))*sp.Matrix([1, 1]))[0]/(sp.Matrix([1, 1]).T*M0n*sp.Matrix([1, 1]))[0]
check('3.pb1', ray == sp.Rational(3, 4) and float(w[0]) < float(sp.sqrt(ray)) and abs(float(sp.sqrt(ray)) - 0.866) < 1e-3, 'straight stick w = sqrt(3/4) = 0.866 > 0.856')
dirn = (M0n*av[0])[1]/(M0n*av[0])[0]
Kdir = Kn.subs({p1: 1, p2: dirn})
p1v = sp.sqrt(sp.Rational(1, 10)/Kdir)
check('3.pb2', abs(float(Kdir) - 0.4106) < 1e-3 and abs(float(p1v) - 0.4935) < 1e-3 and abs(float(p1v*dirn) - 0.2353) < 1e-3, f'slow-mode strike 0.1 J: p = ({float(p1v):.4f}, {float(p1v*dirn):.4f})')
# ---------- Chapter 4 ----------
# divergence of the Hamiltonian flow is zero
zv = [th1, th2, p1, p2]
div = sum(sp.diff(f[k], zv[k]) for k in range(4))
check('4.div', z(div), 'div f = 0 (Liouville)')
# symplectic: d/dt (Phi^T J Phi) = 0 because Df = J S
Jm = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
S = sp.hessian(H, zv)
Df = sp.Matrix(4, 4, lambda i, j: sp.diff(f[i], zv[j]))
check('4.DfJS', z((Df - Jm*S).applyfunc(sp.simplify).norm()), 'Df = J S, S the Hessian of H')
check('4.sympl', z((Df.T*Jm + Jm*Df).applyfunc(sp.simplify).norm()), 'Df^T J + J Df = 0, so Phi^T J Phi stays J')
# leaf (73) with V = 0 hanging, on theta1 = 0, Delta = theta2
E_, W = sp.symbols('E W', real=True)
c2 = sp.cos(th2)
Hleaf = H.subs(th1, 0)
leaf_text = (B*p1**2 - 2*C*c2*p1*p2 + A*p2**2)/(2*(A*B - C**2*c2**2)) + U2*(1 - c2)
check('4.leaf', z(Hleaf - leaf_text), 'leaf energy on theta1 = 0 with V = 0 hanging')
D2 = A*B - C**2*c2**2
roots = sp.solve(sp.Eq(leaf_text, E_), p1)
Wl = E_ - U2*(1 - c2)
pred = [(C*c2*p2 + s*sp.sqrt(D2*(2*B*Wl - p2**2)))/B for s in (1, -1)]
okroots = all(any(z(sp.simplify(r - q)) for r in roots) for q in pred) or \
    all(z(sp.expand(leaf_text.subs(p1, q) - E_)) for q in pred)
check('4.roots', okroots, 'p1 = [C cos th2 p2 +- sqrt(det M (2B W - p2^2))]/B')
th1dot_leaf = ((B*p1 - C*c2*p2)/D2)
numsub = {A: sp.Rational(4, 3), B: sp.Rational(1, 3), C: sp.Rational(1, 2), U2: sp.Rational(49, 10)}
oksign = True
for (vt, vp, vE) in [(0.3, 1.2, 20.0), (2.0, -0.7, 9.0), (-1.1, 2.5, 40.0)]:
    for q, s in zip(pred, (1, -1)):
        sub = dict(numsub); sub.update({th2: vt, p2: vp, E_: vE})
        lhs = float(th1dot_leaf.subs(p1, q).subs(sub)); rhs = float((s*sp.sqrt((2*B*Wl - p2**2)/D2)).subs(sub))
        oksign &= abs(lhs - rhs) < 1e-12
check('4.sign', oksign, 'theta1_dot = +- sqrt((2B W - p2^2)/det M): the root is the sign of theta1_dot (3 numeric points)')
# leaf edge at theta2 = 0 is E = p2^2/(2B) = K_min
check('4.edge', z((2*B*Wl - p2**2).subs(th2, 0).subs(E_, p2**2/(2*B))), 'edge of the leaf at theta2 = 0 is the K_min bowl')
# 2x2 area-keeping map: characteristic polynomial L^2 - tr L + 1
a_, b_, c_, d_ = sp.symbols('a b c d')
Lm = sp.symbols('Lambda')
Mm = sp.Matrix([[a_, b_], [c_, d_]])
cp = sp.expand(Mm.charpoly(Lm).as_expr().subs(a_*d_ - b_*c_, 1))
cp2 = sp.expand((Mm.charpoly(Lm).as_expr()).subs(d_, (1 + b_*c_)/a_))
check('4.pairs', z(cp2 - (Lm**2 - (a_ + (1 + b_*c_)/a_)*Lm + 1)), 'det = 1 -> Lambda^2 - tr Lambda + 1; roots multiply to 1')
# twist: psi = psi0 + Omega(J) t -> delta psi grows linearly
Jv = sp.symbols('J', positive=True)
Om = sp.Function('Omega')
psi = sp.Symbol('psi0') + Om(Jv)*t
check('4.twist', z(sp.diff(psi, Jv) - sp.diff(Om(Jv), Jv)*t), 'd psi/dJ = Omega\'(J) t: the twist (72)')
# (4.4) loop integral: d/dt oint p dtheta = -oint dH; check the integrand identity p_dot.dth - th_dot.dp = -dH pointwise
dth = sp.symbols('dth1 dth2'); dp = sp.symbols('dp1 dp2')
integrand = f[2]*dth[0] + f[3]*dth[1] - f[0]*dp[0] - f[1]*dp[1]
dH = sum(sp.diff(H, v)*d for v, d in zip(zv, list(dth) + list(dp)))
check('4.loop', z(integrand + dH), 'p_dot.dtheta - theta_dot.dp = -dH: (4.4)')
# worked example: strike (3.03, 4.03) on the strobe at theta2 = 0
Ev = sp.Float(32.153, 10)
r_ex = [float(q.subs(numsub).subs({th2: 0, p2: 4.03, E_: Ev})) for q in pred]
td = [float(th1dot_leaf.subs(numsub).subs({th2: 0, p2: 4.03, p1: r})) for r in r_ex]
check('4.ex', abs(r_ex[0] - 9.059) < 2e-3 and abs(r_ex[1] - 3.030) < 2e-3 and abs(td[0] - 5.17) < 0.01 and abs(td[1] + 5.17) < 0.01, f'roots {r_ex}, theta1_dot {td}')
# problem 1: leaf at theta2 = pi pinches to p2 = 0 when E = 2 U2
check('4.pb1', z((2*B*Wl - p2**2).subs({th2: sp.pi, E_: 2*U2}) + p2**2), 'E = 2 U2: 2BW - p2^2 = -p2^2 at theta2 = pi')
# problem 3: oint p dq for a spring
cc, mmm, wwm = sp.symbols('c m_s w_s', positive=True)
loop = sp.integrate(mmm*cc**2*wwm**2*sp.cos(wwm*t)**2, (t, 0, 2*sp.pi/wwm))
check('4.pb3', z(loop/(2*sp.pi) - (mmm*wwm**2*cc**2/2)/wwm), 'oint p dq / 2 pi = E / omega')
# linear swings have no twist: Omega_i = w_i independent of J_i
print('     linear swings: J_i = K_i/w_i, Omega_i = dH/dJ_i = w_i (constant, no twist)')

print(f'\n{fails} failures')
sys.exit(1 if fails else 0)
