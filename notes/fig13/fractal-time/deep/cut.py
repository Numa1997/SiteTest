# One line of kicks across the stripes of A1's zoom 4, 256 kicks per pixel, watched 3 times longer than A1 (300 units),
# at the map's step h and at h/2. Stores the parting step and the gap's running record.
import numpy as np, numba as nb, math, json, sys, time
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
@nb.njit(parallel=True)
def run(P1, P2, h, nmax, thr, off, nrec, every):
    n = P1.size; ts = -np.ones(n, np.int64); G = np.zeros((n, nrec), np.float32)
    for i in nb.prange(n):
        a, b, p, q = 0.0, 0.0, P1[i], P2[i]; a2, b2, p2, q2 = off, 0.0, P1[i], P2[i]
        for k in range(1, nmax + 1):
            a, b, p, q = rk4(a, b, p, q, h); a2, b2, p2, q2 = rk4(a2, b2, p2, q2, h)
            g = math.sqrt((a2-a)**2 + (b2-b)**2 + (p2-p)**2 + (q2-q)**2)
            if ts[i] < 0 and g >= thr: ts[i] = k
            if k % every == 0: G[i, k // every - 1] = g
            if g >= 10.0: break
    return ts, G
H = 0.05/120; UNIT = math.sqrt(1/9.8)
if __name__ == '__main__':
    out, x0, y0, x1, y1, n, units, div = sys.argv[1], *map(float, sys.argv[2:6]), int(sys.argv[6]), float(sys.argv[7]), int(sys.argv[8])
    s = (np.arange(n) + .5)/n; P1 = x0 + s*(x1 - x0); P2 = y0 + s*(y1 - y0); h = H/div; nmax = int(math.ceil(units*UNIT/h)); every = 1200*div
    t = time.time(); ts, G = run(P1, P2, h, nmax, 0.1, 1e-4, nmax//every, every)
    np.savez(out, P1=P1, P2=P2, tstar_s=np.where(ts >= 0, ts*h, -1.0), G=G, h=h, units=units, rec_dt=every*h)
    print(out, n, 'kicks', units, 'units, h/', div, f'{time.time()-t:.0f} s', 'not parted', (ts < 0).mean())
