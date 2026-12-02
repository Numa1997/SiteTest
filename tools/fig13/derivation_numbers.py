"""Every number stated in the Fig. 13 lecture notes on the eye (notes/fig13/derivation/straightening.md), computed in one place.

Run:  python3 tools/fig13/derivation_numbers.py [OUT.json]
Exact values come from SymPy; each check raises if it fails. The figures script (derivation_figs.py) reads the JSON it writes.
Model: two uniform rods, mass m and length l each, hanging from a pin; angles from straight down; g the gravity.
"""
import json, math, sys
import sympy as sp

m, l, g = sp.symbols('m l g', positive=True)
NUM = {m: 1, l: 1, g: sp.Rational(49, 5)}          # 1 kg, 1 m, 9.8 m/s^2

# --- the machine: mass matrix at the hanging position, potential energy
A = sp.Rational(4, 3) * m * l**2                   # upper rod about the pin, carrying the lower rod's mass at its end
B = sp.Rational(1, 3) * m * l**2                   # lower rod about the elbow
C = sp.Rational(1, 2) * m * l**2                   # the tie: m * l * (l/2)
U1, U2 = sp.Rational(3, 2) * m * g * l, sp.Rational(1, 2) * m * g * l
M0 = sp.Matrix([[A, C], [C, B]])
detM0 = sp.simplify(M0.det())
Minv = sp.simplify(M0.inv())
p1, p2 = sp.symbols('p1 p2', real=True)
p = sp.Matrix([p1, p2])
K = sp.expand(sp.simplify((p.T * Minv * p)[0] / 2))
n = lambda e: e.subs(NUM)
f = lambda e: float(n(e))

out = {}
out['A,B,C'] = [str(n(A)), str(n(B)), str(n(C))]
out['U1,U2'] = [f(U1), f(U2)]
out['thresholds'] = [f(2 * U2), f(2 * U1), f(2 * (U1 + U2))]
out['detM0'] = str(n(detM0))
out['Minv'] = [[str(n(x)) for x in Minv.row(i)] for i in range(2)]
out['K'] = str(n(K))

# --- the tie: pushes on one rod
w_lower = n(Minv * sp.Matrix([0, 1])); w_upper = n(Minv * sp.Matrix([1, 0]))
out['omega for p=(0,1)'] = [str(w_lower[0]), str(w_lower[1]), float(w_lower[0]), float(w_lower[1])]
out['omega for p=(1,0)'] = [str(w_upper[0]), str(w_upper[1]), float(w_upper[0]), float(w_upper[1])]
still = sp.solve(sp.Eq((Minv * p)[0], 0), p1)[0]
out['upper rod still: p1 ='] = str(sp.simplify(still))          # (C/B) p2
assert sp.simplify(still - C / B * p2) == 0

# --- geometry of K: tilt, axis ratio, angle between the p axes measured by energy
G = n(Minv / 2)
lam = sorted([float(x) for x in G.eigenvals()])
tilt = 0.5 * math.degrees(math.atan2(2 * float(G[0, 1]), float(G[0, 0] - G[1, 1])))
alpha = math.degrees(math.acos(float(G[0, 1]) / math.sqrt(float(G[0, 0] * G[1, 1]))))
out['G eigenvalues'] = lam; out['tilt deg (long axis from p1 axis)'] = 90 + tilt if tilt < 0 else tilt
out['axis ratio'] = math.sqrt(lam[1] / lam[0]); out['angle between p axes by energy'] = alpha

# --- the change of angles: phi (inertia-weighted mean), Delta (elbow)
Is = A + B + 2 * C; If = A + B - 2 * C
Jac = sp.Matrix([[1, -(B + C) / Is], [1, (A + C) / Is]])       # theta = Jac * (phi, Delta)
assert sp.simplify(Jac.det()) == 1
Mnew = sp.simplify(Jac.T * M0 * Jac)
mu = sp.simplify(Mnew[1, 1])
assert sp.simplify(Mnew[0, 1]) == 0 and sp.simplify(Mnew[0, 0] - Is) == 0 and sp.simplify(mu - detM0 / Is) == 0
pnew = sp.simplify(Jac.T * p)                                  # momenta of phi and Delta
out['phi'] = str(n((A + C) / Is)) + ' theta1 + ' + str(n((B + C) / Is)) + ' theta2'
out['Is, If, mu'] = [str(n(Is)), str(n(If)), str(n(mu))]
out['p_phi, p_Delta'] = [str(n(pnew[0])), str(n(pnew[1]))]
X = pnew[0] / sp.sqrt(2 * Is); Y = pnew[1] / sp.sqrt(2 * mu)
assert sp.simplify(X**2 + Y**2 - K) == 0
T = sp.Matrix([[sp.diff(X, p1), sp.diff(X, p2)], [sp.diff(Y, p1), sp.diff(Y, p2)]])
Tn = sp.simplify(n(T)); Tinv = sp.simplify(Tn.inv())
out['T exact'] = [[str(x) for x in Tn.row(i)] for i in range(2)]
out['T'] = [[round(float(x), 4) for x in Tn.row(i)] for i in range(2)]
out['T inverse'] = [[round(float(x), 4) for x in Tinv.row(i)] for i in range(2)]
out['T inverse exact'] = [[str(x) for x in Tinv.row(i)] for i in range(2)]
detT = sp.simplify(Tn.det()); assert sp.simplify(detT - 1 / (2 * sp.sqrt(n(detM0)))) == 0
out['det T'] = [str(detT), float(detT)]
# spin and fold axes drawn in the old plane
spin_dir = n(M0 * sp.Matrix([1, 1])); fold_dir = n(M0 * Jac[:, 1])
out['spin axis direction'] = [str(spin_dir[0]), str(spin_dir[1]), math.degrees(math.atan2(float(spin_dir[1]), float(spin_dir[0])))]
out['fold axis direction'] = [str(fold_dir[0]), str(fold_dir[1]), math.degrees(math.atan2(float(fold_dir[1]), float(fold_dir[0])))]

# --- three moves: shear, stretch, turn
S = sp.Matrix([[1, -C / B], [0, 1]])
# complete the square in K: the shear removes the cross term, the stretch makes the two weights 1
Kcs = (p1 - C / B * p2)**2 * B / (2 * detM0) + p2**2 / (2 * B)
assert sp.simplify(Kcs - K) == 0
Dm = sp.diag(sp.sqrt(B / (2 * detM0)), 1 / sp.sqrt(2 * B))
Q = sp.simplify(n(T * (Dm * S).inv()))
assert sp.simplify(Q.T * Q - sp.eye(2)) == sp.zeros(2) and sp.simplify(Q.det() - 1) == 0
out['shear amount C/B'] = str(n(C / B))
out['stretch'] = [str(n(Dm[0, 0])), str(n(Dm[1, 1])), float(n(Dm[0, 0])), float(n(Dm[1, 1]))]
out['turn deg'] = math.degrees(math.atan2(float(Q[1, 0]), float(Q[0, 0])))
out['p1 - (C/B) p2 = (A - C^2/B) w1, A - C^2/B ='] = str(n(A - C**2 / B))

# --- the striking machine
s_spin = sp.simplify(l * Is / (A + C))
out['hammer for pure spin, distance below pin'] = [str(n(s_spin)), float(n(s_spin))]
J1, J2 = (l, s_spin - l)                                        # generalised impulse of a unit horizontal blow at depth s > l
assert sp.simplify(Y.subs({p1: J1, p2: J2})) == 0
assert sp.simplify(X.subs({p1: -1, p2: 1})) == 0                # elbow motor: equal and opposite angular impulses, any rods
# the elbow motor is pure fold for every double pendulum: its impulse (-1, 1) has no total angular momentum, and X is p1 + p2 scaled
assert (sp.Matrix([1, 1]).T * sp.Matrix([-1, 1]))[0] == 0

# --- gravity: the strike is too short for it, and at the hanging position its torque is zero
for name, pp in (('iris strike', (3.03, 4.03)), ('pupil strike', (3.53, 1.97)), ('butterfly strike', (3.557312977, 12.211005484))):
    out['K of ' + name] = f(K.subs({p1: pp[0], p2: pp[1]}))
w_iris = [float(x) for x in n(Minv * sp.Matrix([3.03, 4.03]))]
tau = 1e-3                                                      # a 1 ms blow
# while the blow lasts the angles grow at most like (w/2) t (they start at 0), so gravity's torque about the pin, (mgl/2)(3 sin th1 + sin th2),
# integrates to at most (mgl/2)(3|w1| + |w2|) tau^2 / 4 over the blow
out['iris omega'] = w_iris
out['gravity impulse during a 1 ms blow, bound'] = f(m * g * l / 2) * (3 * abs(w_iris[0]) + abs(w_iris[1])) * tau**2 / 4
out['largest torque of gravity about the pin (both rods horizontal)'] = f(m * g * l / 2 * 4)

# --- gravity off, any elbow angle: barrier, 60 degrees, the two lines
De = sp.symbols('Delta', real=True)
I_D = A + B + 2 * C * sp.cos(De)
mu_D = sp.simplify((A * B - C**2 * sp.cos(De)**2) / I_D)
t1d, dd, L = sp.symbols('thetadot1 Deltadot L', real=True)
MD = sp.Matrix([[A, C * sp.cos(De)], [C * sp.cos(De), B]])
th = sp.Matrix([t1d, t1d + dd])
Tkin = sp.expand((th.T * MD * th)[0] / 2)
Lmom = sp.simplify(sp.diff(Tkin, t1d))                          # momentum of theta1 at fixed Delta = total angular momentum
t1sol = sp.solve(sp.Eq(Lmom, L), t1d)[0]
Erouth = sp.simplify(Tkin.subs(t1d, t1sol))
assert sp.simplify(Erouth - (L**2 / (2 * I_D) + mu_D * dd**2 / 2)) == 0
out['I(Delta) at fold'] = str(n(If)); out['Is/If'] = str(n(Is / If))
out['fold-through angle from spin axis deg'] = math.degrees(math.acos(math.sqrt(float(n(If / Is)))))
border = sp.expand(n(K - (p1 + p2)**2 / (2 * If)))          # > 0: the elbow folds through (gravity off)
roots = sp.solve(sp.Eq(border.subs(p2, 1), 0), p1)
out['streak lines p1 = c p2, c ='] = [str(sp.nsimplify(r)) for r in roots] + [float(r) for r in roots]
out['streak lines, angle above p1 axis deg'] = [math.degrees(math.atan2(1, float(r))) for r in roots]
out['border, times 14 (equal rods)'] = str(sp.expand(border * 14))

# --- the machine with no tie: lower rod hung from its middle
A0, B0, C0 = sp.Rational(4, 3) * m * l**2, m * l**2 / 12, 0
out['no-tie machine A,B,C'] = [str(n(A0)), str(n(B0)), str(C0)]

json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else '/dev/stdout', 'w'), indent=1, ensure_ascii=False)
print() if len(sys.argv) < 2 else print('wrote', sys.argv[1])
