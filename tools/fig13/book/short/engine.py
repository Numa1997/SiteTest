"""The double pendulum of the Fig. 13 story, equal uniform rods (1 kg, 1 m, g = 9.8 m/s^2), vectorised over many strikes.
Equations (1.15) of the story; fourth-order Runge-Kutta. Used only to draw the book's own vector figures."""
import numpy as np

A, B, C = 4 / 3, 1 / 3, 1 / 2          # kg m^2  (1.5)
U1, U2 = 14.7, 4.9                     # J       (1.7)


def rhs(z, g=1.0, a=A, b=B, c=C, u1=U1, u2=U2):
    t1, t2, p1, p2 = z
    D = t2 - t1; cd = np.cos(D); det = a * b - c * c * cd * cd
    w1 = (b * p1 - c * cd * p2) / det
    w2 = (a * p2 - c * cd * p1) / det
    s = c * np.sin(D) * w1 * w2
    return np.array([w1, w2, s - g * u1 * np.sin(t1), -s - g * u2 * np.sin(t2)])


def run(p1, p2, T, dt=1 / 2000, every=1, g=1.0, th=(0.0, 0.0), **kw):
    """States sampled every `every` steps: array (n_samples, 4, N)."""
    p1 = np.atleast_1d(np.asarray(p1, float)); p2 = np.atleast_1d(np.asarray(p2, float))
    z = np.array([np.full_like(p1, th[0]), np.full_like(p1, th[1]), p1, p2])
    n = int(round(T / dt)); out = [z.copy()]
    for k in range(n):
        k1 = rhs(z, g, **kw); k2 = rhs(z + dt / 2 * k1, g, **kw); k3 = rhs(z + dt / 2 * k2, g, **kw); k4 = rhs(z + dt * k3, g, **kw)
        z = z + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if (k + 1) % every == 0: out.append(z.copy())
    return np.array(out)


def energy(z, g=1.0):
    t1, t2, p1, p2 = z
    cd = np.cos(t2 - t1); det = A * B - C * C * cd * cd
    return (B * p1 ** 2 - 2 * C * cd * p1 * p2 + A * p2 ** 2) / (2 * det) + g * (U1 * (1 - np.cos(t1)) + U2 * (1 - np.cos(t2)))


def tip(z):
    """x to the right, h upward (metres), from (2.2)."""
    t1, t2 = z[..., 0, :], z[..., 1, :]
    return np.sin(t1) + np.sin(t2), -(np.cos(t1) + np.cos(t2))


def K(p1, p2):
    return 6 / 7 * p1 ** 2 - 18 / 7 * p1 * p2 + 24 / 7 * p2 ** 2   # (1.18)
