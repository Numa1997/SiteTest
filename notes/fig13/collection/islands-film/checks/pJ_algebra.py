"""The Jacobi metric of the Fig. 13 double pendulum, step by step, checked symbolically (sympy). Run: python3 pJ_algebra.py
Machine: two uniform rods, m = 1 kg, l = 1 m, g = 9.8 m/s^2: M = [[A, C cos(th1-th2)], [C cos(th1-th2), B]], A = 4/3, B = 1/3, C = 1/2 kg m^2;
V = U1 (1 - cos th1) + U2 (1 - cos th2), U1 = 14.7 J, U2 = 4.9 J."""
import sympy as sp
t1, t2, w1, w2 = sp.symbols('theta1 theta2 omega1 omega2', real=True)
A, B, C, U1, U2 = sp.Rational(4, 3), sp.Rational(1, 3), sp.Rational(1, 2), sp.Rational(147, 10), sp.Rational(49, 10)
M = sp.Matrix([[A, C * sp.cos(t1 - t2)], [C * sp.cos(t1 - t2), B]]); w = sp.Matrix([w1, w2])
T = (w.T * M * w)[0] / 2; V = U1 * (1 - sp.cos(t1)) + U2 * (1 - sp.cos(t2)); L = T - V
p = sp.Matrix([sp.diff(L, w1), sp.diff(L, w2)])
print('1. momenta p = dL/dw = M w:', sp.simplify(p - M * w) == sp.zeros(2, 1))
print('2. motion energy T = p^T M^-1 p / 2:', sp.simplify(T - (p.T * M.inv() * p)[0] / 2) == 0)
print('3. p . w = 2T (so the abbreviated action p . dq = 2T dt):', sp.simplify((p.T * w)[0] - 2 * T) == 0)
print('4. p . w = sqrt(2T) sqrt(w^T M w):', sp.simplify((p.T * w)[0] - sp.sqrt(2 * T) * sp.sqrt((w.T * M * w)[0])) == 0)
print('   => on the shell T = E - V: p . dq = sqrt(2(E-V) dq^T M dq) = ds_J, with ds_J^2 = 2(E - V) dq^T M dq (Maupertuis: real paths make')
print('      the integral of ds_J stationary, i.e. they are geodesics of g_J = 2(E - V) M), and ds_J = 2T dt, so dt = ds_J / (2(E - V)).')
print('5. the momentum ellipse p^T M^-1 p = 2(E - V) is p^T g_J^-1 p = 1, the unit circle of the Jacobi metric:',
      sp.simplify((p.T * (M.inv() / (2 * T)) * p)[0]) == 1)
print('6. det M =', sp.simplify(M.det()), ': from', A * B - C ** 2, '(rods in line) to', A * B, '(at right angles)')
print('7. highest V =', 2 * U1 + 2 * U2, 'J < 40 J, so g_J never vanishes at 40 J: every pose is reachable')
