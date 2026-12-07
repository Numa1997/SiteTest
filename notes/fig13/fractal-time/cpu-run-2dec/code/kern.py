# Parting-time map of the Fig. 13 double pendulum: for each kick (p1, p2) from hanging still, a twin with theta1 + 1e-4 rad,
# both stepped with RK4 (h = 0.05/120 s, the map's step); t* = first time the 4-D gap |(dth1, dth2, dp1, dp2)| reaches THR.
# Kicks that never part within TMAX get t* = inf. Equations letter for letter as public/scripts/fig13-sheet-worker.js.
import numpy as np, numba as nb, math, sys, time
A, B, C, U1, U2 = 4/3, 1/3, 1/2, 14.7, 4.9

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

@nb.njit(parallel=True, fastmath=False)
def parting(P1, P2, h, nmax, thr, off):
    n = P1.size; out = np.full(n, np.inf); steps = 0
    for i in nb.prange(n):
        a, b, p, q = 0.0, 0.0, P1[i], P2[i]
        a2, b2, p2, q2 = off, 0.0, P1[i], P2[i]
        thr2 = thr*thr
        for k in range(1, nmax + 1):
            a, b, p, q = rk4(a, b, p, q, h); a2, b2, p2, q2 = rk4(a2, b2, p2, q2, h)
            g = (a2-a)**2 + (b2-b)**2 + (p2-p)**2 + (q2-q)**2
            if g >= thr2:
                out[i] = k*h; break
    return out

def grid(c1, c2, w, hgt, nx, ny):
    x = c1 + (np.arange(nx) + .5)/nx*w - w/2; y = c2 + hgt/2 - (np.arange(ny) + .5)/ny*hgt
    X, Y = np.meshgrid(x, y); return X.ravel(), Y.ravel()

H = 0.05/120; UNIT = math.sqrt(1/9.8); TMAX = 100*UNIT; NMAX = int(round(TMAX/H)); THR = 0.1; OFF = 1e-4
if __name__ == '__main__':
    name, c1, c2, w, hgt, nx, ny = sys.argv[1], *map(float, sys.argv[2:6]), int(sys.argv[6]), int(sys.argv[7])
    P1, P2 = grid(c1, c2, w, hgt, nx, ny); t0 = time.time()
    T = parting(P1, P2, H, NMAX, THR, OFF)
    np.savez(f'{name}.npz', T=T.reshape(ny, nx), c1=c1, c2=c2, w=w, h=hgt, H=H, TMAX=TMAX, THR=THR, OFF=OFF)
    print(f'{name}: {nx}x{ny} in {time.time()-t0:.0f} s; never parted {np.isinf(T).mean()*100:.1f} %')
