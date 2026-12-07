# Experiment 3 (4 December 2026): the itinerary of every kick. Which rod goes over the top first, in which direction, and which next?
# Idea from Kaheman, Bramburger, Kutz, Brunton, "Saddle transport and chaos in the double pendulum" (arXiv:2209.10132): the stable
# manifolds ("tubes") of the periodic orbits around the two saddles Down-Up (lower rod balanced upright) and Up-Down are surfaces that
# separate motions that pass over a saddle from motions that turn back. They cut the plane of kicks in curves. The itinerary changes
# exactly on those curves, so its map draws them.
#   python3 itinerary.py OUT.npz NX NY T_SECONDS [C1 C2 WIDTH]
import sys, math, json, time
import numpy as np, numba as nb
A, B, C, U1, U2 = 4/3, 1/3, 1/2, 14.7, 4.9; H = 2 * 0.05 / 120
@nb.njit(inline='always')
def deriv(a, b, p, q):
    d = a - b; c = math.cos(d); sn = math.sin(d); det = A*B - C*C*c*c
    w1 = (B*p - C*c*q)/det; w2 = (A*q - C*c*p)/det; e = C*w1*w2*sn
    return w1, w2, -e - U1*math.sin(a), e - U2*math.sin(b)
@nb.njit(inline='always')
def rk4(a, b, p, q, h):
    k1a, k1b, k1p, k1q = deriv(a, b, p, q)
    k2a, k2b, k2p, k2q = deriv(a + .5*h*k1a, b + .5*h*k1b, p + .5*h*k1p, q + .5*h*k1q)
    k3a, k3b, k3p, k3q = deriv(a + .5*h*k2a, b + .5*h*k2b, p + .5*h*k2p, q + .5*h*k2q)
    k4a, k4b, k4p, k4q = deriv(a + h*k3a, b + h*k3b, p + h*k3p, q + h*k3q)
    return (a + h/6*(k1a + 2*k2a + 2*k3a + k4a), b + h/6*(k1b + 2*k2b + 2*k3b + k4b),
            p + h/6*(k1p + 2*k2p + 2*k3p + k4p), q + h/6*(k1q + 2*k2q + 2*k3q + k4q))
@nb.njit(parallel=True)
def run(P1, P2, h, nmax, NEV):
    """Events: a rod's angle crosses an odd multiple of pi. Code 1 = upper rod forward (+), 2 = upper backward, 3 = lower forward, 4 = lower backward."""
    n = P1.size; ev = np.zeros((n, NEV), np.int8); tv = -np.ones((n, NEV), np.float32)
    for i in nb.prange(n):
        a, b, p, q = 0.0, 0.0, P1[i], P2[i]; k = 0
        ka = math.floor((a + math.pi) / (2 * math.pi)); kb = math.floor((b + math.pi) / (2 * math.pi))
        for s in range(1, nmax + 1):
            a, b, p, q = rk4(a, b, p, q, h)
            na = math.floor((a + math.pi) / (2 * math.pi)); nb_ = math.floor((b + math.pi) / (2 * math.pi))
            if na != ka and k < NEV: ev[i, k] = 1 if na > ka else 2; tv[i, k] = s * h; k += 1; ka = na
            if nb_ != kb and k < NEV: ev[i, k] = 3 if nb_ > kb else 4; tv[i, k] = s * h; k += 1; kb = nb_
            if k >= NEV: break
    return ev, tv
out, NX, NY, T = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
c1, c2, w = (float(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7])) if len(sys.argv) > 7 else (0.0, 0.0, 28.8); hgt = w * NY / NX
p1 = c1 + ((np.arange(NX) + .5) / NX - .5) * w; p2 = c2 + (.5 - (np.arange(NY) + .5) / NY) * hgt; G1, G2 = np.meshgrid(p1, p2)
t0 = time.time(); ev, tv = run(G1.ravel(), G2.ravel(), H, int(T / H), 3)
ev = ev.reshape(NY, NX, 3); tv = tv.reshape(NY, NX, 3); np.savez_compressed(out, ev=ev, tv=tv, centre=[c1, c2], width=w, T=T, h=H)
first = ev[..., 0]; print(json.dumps(dict(seconds=round(time.time() - t0, 1), grid=[NX, NY], T=T,
      first_event_share={n: float((first == k).mean()) for k, n in enumerate(['none', 'upper +', 'upper −', 'lower +', 'lower −'])})))
