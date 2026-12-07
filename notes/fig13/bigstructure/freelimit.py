# Fig. 13, big-space session (5 December 2026): the gravity-free limit of the double pendulum (the limit of very hard kicks).
# With g = 0 the total angular momentum p1 + p2 is kept as well as the energy, so the motion is regular. The relative angle
# psi = theta1 - theta2 either swings (stays bounded) or turns over and over; the border between the two is a separatrix.
# Question: at which spin/fold angles phi does a kick lie on that separatrix? Prediction to test: the trunks of the energy stack.
import math, numpy as np
A, B, C = 4 / 3, 1 / 3, 1 / 2
def deriv(q1, q2, p1, p2):
    d = q1 - q2; cs = math.cos(d); sn = math.sin(d); det = A * B - C * C * cs * cs
    w1 = (B * p1 - C * cs * p2) / det; w2 = (A * p2 - C * cs * p1) / det; e = C * w1 * w2 * sn
    return w1, w2, -e, e
def psimax(phi, E=1.0, T=60.0, h=1e-3):
    X = math.sqrt(E) * math.cos(phi); Y = math.sqrt(E) * math.sin(phi)
    y = [0.0, 0.0, (11 * X - math.sqrt(7) * Y) / (4 * math.sqrt(3)), (5 * X + math.sqrt(7) * Y) / (4 * math.sqrt(3))]; m = 0.0
    for _ in range(int(T / h)):
        k1 = deriv(*y); k2 = deriv(*[a + .5 * h * b for a, b in zip(y, k1)]); k3 = deriv(*[a + .5 * h * b for a, b in zip(y, k2)]); k4 = deriv(*[a + h * b for a, b in zip(y, k3)])
        y = [a + h / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(y, k1, k2, k3, k4)]; m = max(m, abs(y[0] - y[1]))
        if m > 7: break
    return m
ph = np.radians(np.arange(0, 181, 1.0)); mm = np.array([psimax(p) for p in ph])
turn = mm > math.pi; edges = np.flatnonzero(turn[1:] != turn[:-1])
print('psi turns over for phi (deg) in:', [(float(np.degrees(ph[a])), float(np.degrees(ph[a + 1]))) for a in edges])
# analytic: the fold energy Y^2 must lift psi over its barrier. With L = p1 + p2 kept, E = L^2 / (2 I(psi)) + (relative part); at psi = pi the
# moment of inertia about the pivot is I(pi) = A + B - 2C, at psi = 0 it is I(0) = A + B + 2C. Separatrix: X^2 * I(0) / I(pi) = E.
I0, Ipi = A + B + 2 * C, A + B - 2 * C; print('analytic separatrix: cos^2(phi) = I(pi)/I(0) =', Ipi / I0, '-> phi =', math.degrees(math.acos(math.sqrt(Ipi / I0))), 'and', 180 - math.degrees(math.acos(math.sqrt(Ipi / I0))), 'deg')
