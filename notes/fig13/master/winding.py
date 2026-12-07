# Experiment 4 (4 December 2026): what fills the black? For every kick, the mean turning rates of the two rods over T seconds,
# W1 = (theta1(T) - theta1(0)) / T and W2 likewise (rad/s). On an invariant torus these converge to its two frequencies (for rods that
# rotate) or to 0 (for a rod that only swings). Their ratio is the torus's winding number; where it locks to a fraction there is a resonance.
#   python3 winding.py OUT.npz NX NY T_SECONDS
import sys, math, json, time
import numpy as np, numba as nb
A, B, C, U1, U2 = 4/3, 1/3, 1/2, 14.7, 4.9; H = 2 * 0.05 / 120
@nb.njit(inline='always')
def deriv(a, b, p, q):
    d = a - b; c = math.cos(d); sn = math.sin(d); det = A*B - C*C*c*c
    w1 = (B*p - C*c*q)/det; w2 = (A*q - C*c*p)/det; e = C*w1*w2*sn
    return w1, w2, -e - U1*math.sin(a), e - U2*math.sin(b)
@nb.njit(parallel=True)
def run(P1, P2, h, n):
    N = P1.size; W = np.zeros((N, 4), np.float32)          # W1, W2 over the whole watch, and over its first half (to see convergence)
    for i in nb.prange(N):
        a, b, p, q = 0.0, 0.0, P1[i], P2[i]
        for s in range(1, n + 1):
            k1a, k1b, k1p, k1q = deriv(a, b, p, q)
            k2a, k2b, k2p, k2q = deriv(a + .5*h*k1a, b + .5*h*k1b, p + .5*h*k1p, q + .5*h*k1q)
            k3a, k3b, k3p, k3q = deriv(a + .5*h*k2a, b + .5*h*k2b, p + .5*h*k2p, q + .5*h*k2q)
            k4a, k4b, k4p, k4q = deriv(a + h*k3a, b + h*k3b, p + h*k3p, q + h*k3q)
            a += h/6*(k1a + 2*k2a + 2*k3a + k4a); b += h/6*(k1b + 2*k2b + 2*k3b + k4b); p += h/6*(k1p + 2*k2p + 2*k3p + k4p); q += h/6*(k1q + 2*k2q + 2*k3q + k4q)
            if s == n // 2: W[i, 2] = a / (s * h); W[i, 3] = b / (s * h)
        W[i, 0] = a / (n * h); W[i, 1] = b / (n * h)
    return W
out, NX, NY, T = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); w = 28.8; hgt = w * NY / NX
p1 = ((np.arange(NX) + .5) / NX - .5) * w; p2 = (.5 - (np.arange(NY) + .5) / NY) * hgt; G1, G2 = np.meshgrid(p1, p2)
t0 = time.time(); W = run(G1.ravel(), G2.ravel(), H, int(T / H)).reshape(NY, NX, 4); np.savez_compressed(out, W=W, T=T, h=H, width=w)
print(json.dumps(dict(seconds=round(time.time() - t0, 1), grid=[NX, NY], T=T)))
