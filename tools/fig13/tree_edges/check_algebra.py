# Fig. 13 tree edges: every formula of the high-energy argument, re-derived with computer algebra (sympy). Prints PASS/FAIL per step.
import sympy as sp
m, l, g = 1, 1, sp.Rational(98, 10)
q1, q2, w1, w2, p1, p2, X, Y, psi, L, E = sp.symbols('q1 q2 w1 w2 p1 p2 X Y psi L E', real=True)
def ok(name, expr): print(('PASS' if sp.simplify(expr) == 0 else 'FAIL'), name)
# Step 1. Kinetic energy of two equal uniform rods from first principles (centres of mass + spin about them), absolute angles.
a = sp.Rational(1, 2); Icm = sp.Rational(1, 12)
x1, y1 = a * sp.sin(q1), -a * sp.cos(q1); x2, y2 = sp.sin(q1) + a * sp.sin(q2), -sp.cos(q1) - a * sp.cos(q2)
t = sp.symbols('t'); Q1, Q2 = sp.Function('Q1')(t), sp.Function('Q2')(t)
def vel2(x, y):
    xs, ys = x.subs({q1: Q1, q2: Q2}), y.subs({q1: Q1, q2: Q2})
    return (sp.diff(xs, t) ** 2 + sp.diff(ys, t) ** 2).subs({sp.diff(Q1, t): w1, sp.diff(Q2, t): w2, Q1: q1, Q2: q2})
T = sp.simplify(sp.Rational(1, 2) * (vel2(x1, y1) + vel2(x2, y2)) + sp.Rational(1, 2) * Icm * (w1 ** 2 + w2 ** 2))
A, B, C = sp.Rational(4, 3), sp.Rational(1, 3), sp.Rational(1, 2)
ok('1  T = (A w1^2 + 2 C cos(q1-q2) w1 w2 + B w2^2)/2 with A=4/3, B=1/3, C=1/2', T - (A * w1 ** 2 + 2 * C * sp.cos(q1 - q2) * w1 * w2 + B * w2 ** 2) / 2)
V = sp.simplify(g * (y1 + y2) + g * (a + 1 + a))                     # zero when hanging
ok('1b V = U1 (1-cos q1) + U2 (1-cos q2), U1 = 14.7, U2 = 4.9; both rods up: 39.2 J', V - (sp.Rational(147, 10) * (1 - sp.cos(q1)) + sp.Rational(49, 10) * (1 - sp.cos(q2))))
ok('1c V(pi, pi) = 39.2', V.subs({q1: sp.pi, q2: sp.pi}) - sp.Rational(392, 10))
# Step 2. Momenta and the Hamiltonian's kinetic part.
M = sp.Matrix([[A, C * sp.cos(psi)], [C * sp.cos(psi), B]]); pv = sp.Matrix([p1, p2])
K = sp.simplify((pv.T * M.inv() * pv)[0] / 2)
ok('2  kick at psi=0: K = (6/7) p1^2 - (18/7) p1 p2 + (24/7) p2^2', K.subs(psi, 0) - (sp.Rational(6, 7) * p1 ** 2 - sp.Rational(18, 7) * p1 * p2 + sp.Rational(24, 7) * p2 ** 2))
# Step 3. Ring coordinates.
P1 = (11 * X - sp.sqrt(7) * Y) / (4 * sp.sqrt(3)); P2 = (5 * X + sp.sqrt(7) * Y) / (4 * sp.sqrt(3))
ok('3  K(p(X,Y)) = X^2 + Y^2', K.subs(psi, 0).subs({p1: P1, p2: P2}) - (X ** 2 + Y ** 2))
ok('3b L = p1 + p2 = 4 X / sqrt 3', P1 + P2 - 4 * X / sp.sqrt(3))
# Step 4. Without gravity L is conserved: H depends on q1, q2 only through q1 - q2, so dL/dt = -dH/dq1 - dH/dq2 = 0.
Hfree = K.subs(psi, q1 - q2)
ok('4  dH/dq1 + dH/dq2 = 0 without gravity', sp.diff(Hfree, q1) + sp.diff(Hfree, q2))
# Step 5. Least kinetic energy at fixed elbow angle and fixed L is rigid turning: L^2 / (2 I(psi)), I = A + B + 2 C cos psi.
lam = sp.symbols('lam'); Tw = (sp.Matrix([w1, w2]).T * M * sp.Matrix([w1, w2]))[0] / 2
Lw = (sp.Matrix([1, 1]).T * M * sp.Matrix([w1, w2]))[0]
sol = sp.solve([sp.diff(Tw - lam * (Lw - L), w1), sp.diff(Tw - lam * (Lw - L), w2), Lw - L], [w1, w2, lam], dict=True)[0]
ok('5  minimiser is rigid: w1 = w2', sol[w1] - sol[w2])
I = A + B + 2 * C * sp.cos(psi)
ok('5b T_min = L^2 / (2 (5/3 + cos psi))', Tw.subs(sol) - L ** 2 / (2 * (sp.Rational(5, 3) + sp.cos(psi))))
# Step 5c. Exact split: T = L^2/(2I) + (det M / I) (psi')^2 / 2, psi' = w1 - w2.
ok('5c T = L^2/(2I) + (det/I)(w1-w2)^2/2', Tw - (Lw ** 2 / (2 * I) + (M.det() / I) * (w1 - w2) ** 2 / 2))
# Step 6. Barrier at the fold, and the edge on the ring.
Veff = L ** 2 / (2 * I)
ok('6  V_eff(0) = 3 L^2/16, V_eff(pi) = 3 L^2/4', (Veff.subs(psi, 0) - 3 * L ** 2 / 16) ** 2 + (Veff.subs(psi, sp.pi) - 3 * L ** 2 / 4) ** 2)
ok('6b E - 3L^2/4 on the ring = Y^2 - 3 X^2 (zero at tan phi = +-sqrt 3, i.e. 60, 120, 240, 300 deg)', (X ** 2 + Y ** 2) - sp.Rational(3, 4) * (4 * X / sp.sqrt(3)) ** 2 - (Y ** 2 - 3 * X ** 2))
# Step 7. Rates at the fold: escape rate lambda of the elbow and turning rate Omega of the folded stick, both proportional to L.
mu = sp.simplify(M.det() / I); lam2 = sp.simplify(-sp.diff(Veff, psi, 2).subs(psi, sp.pi) / mu.subs(psi, sp.pi))
ok('7  lambda^2 = 27 L^2 / 7', lam2 - sp.Rational(27, 7) * L ** 2)
Om = L / I.subs(psi, sp.pi)
ok('7b Omega = 3 L / 2; Omega / lambda = sqrt(7/12) = 0.764 (no energy in it)', (Om / sp.sqrt(lam2)) ** 2 - sp.Rational(7, 12))
# Step 8. Area of the kick plane between two rings: X = sqrt(E) cos phi, Y = sqrt(E) sin phi -> dX dY = (1/2) dE dphi -> pi dE per ring.
Ee, ph = sp.symbols('Ee ph', positive=True); J = sp.Matrix([sp.sqrt(Ee) * sp.cos(ph), sp.sqrt(Ee) * sp.sin(ph)]).jacobian([Ee, ph]).det()
ok('8  Jacobian dX dY / (dE dphi) = 1/2', J - sp.Rational(1, 2))
# Step 9. Offset from the edge, w = (E - 3L^2/4)/E = 1 - 4 cos^2 phi; slope at 60 deg.
wexpr = 1 - 4 * sp.cos(ph) ** 2
ok('9  dw/dphi at 60 deg = 2 sqrt 3 = 3.46 per radian', sp.diff(wexpr, ph).subs(ph, sp.pi / 3) - 2 * sp.sqrt(3))
