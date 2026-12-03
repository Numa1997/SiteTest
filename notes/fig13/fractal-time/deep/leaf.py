# The "missing leaf": the plane of kicks is one slice of the pendulum's 4-D phase space. This script computes the larger picture
# the kick plane is cut from: at one energy E, the Poincare section theta1 = 0 (upper rod hanging straight down, turning the same
# way as the kick), coordinates (theta2, p2), with p1 fixed by the energy. Each point is coloured by the same t* as the kick map
# (twin: theta1 + 1e-4 rad, threshold 0.1, RK4, step 2h). The kicks of energy E are the line theta2 = 0 of this section.
#   python3 leaf.py check BORDER2_TSTEPS.npy BORDER2.json N        same kernel on N stored kicks: must give the stored parting steps
#   python3 leaf.py section OUT.npz E_J NX NY UNITS                 the section, NX x NY points, watched UNITS natural units
import sys, json, math, time
import numpy as np, numba as nb
A, B, C, U1, U2 = 4/3, 1/3, 1/2, 14.7, 4.9
H0 = 0.05/120; UNIT = math.sqrt(1/9.8)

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
def run(T2, P1, P2, h, nmax, thr):
    """Start (0, theta2, p1, p2), twin (1e-4, theta2, p1, p2). Returns the first step at which the 4-D gap reaches thr (-1 = never)."""
    n = P1.size; ts = -np.ones(n, np.int64)
    for i in nb.prange(n):
        if not np.isfinite(P1[i]): continue
        a, b, p, q = 0.0, T2[i], P1[i], P2[i]; a2, b2, p2, q2 = 1e-4, T2[i], P1[i], P2[i]
        for k in range(1, nmax + 1):
            a, b, p, q = rk4(a, b, p, q, h); a2, b2, p2, q2 = rk4(a2, b2, p2, q2, h)
            if (a2-a)**2 + (b2-b)**2 + (p2-p)**2 + (q2-q)**2 >= thr*thr: ts[i] = k; break
    return ts

def energy(t1, t2, p1, p2):
    """Energy above the rest position, J: K + U + 19.6, K = p.Minv(theta).p / 2."""
    c = np.cos(t1 - t2); det = A*B - (C*c)**2
    K = 0.5*(B*p1**2 - 2*C*c*p1*p2 + A*p2**2)/det
    return K - U1*np.cos(t1) - U2*np.cos(t2) + U1 + U2

def p1_on_section(E, t2, p2, branch):
    """p1 with theta1 = 0 and energy E; branch = sign of omega1 = (B p1 - C cos(t2) p2)/det. NaN where the energy does not reach."""
    c = np.cos(t2); det = A*B - (C*c)**2; Ek = E - (U2 - U2*np.cos(t2))         # kinetic energy left at theta1 = 0
    # B p1^2 - 2 C c p2 p1 + (A p2^2 - 2 det Ek) = 0
    disc = (C*c*p2)**2 - B*(A*p2**2 - 2*det*Ek)
    r = np.sqrt(np.where(disc >= 0, disc, np.nan))
    return (C*c*p2 + branch*r)/B                    # omega1 = (B p1 - C c p2)/det = branch * r / det

def main():
    a = sys.argv[1:]
    if a[0] == 'check':
        ts = np.load(a[1])[:, -1]; meta = json.load(open(a[2])); n = int(a[3])
        W, H = meta['px']; c = meta['centre']; w = meta['width']; hgt = w*H/W
        idx = np.load(a[1].replace('_tsteps', '_index')).astype(np.int64)
        pick = np.random.default_rng(5).choice(idx.size, n, replace=False); j, i = np.divmod(idx[pick], W)
        P1 = c[0] + ((i + .5)/W - .5)*w; P2 = c[1] + (.5 - (j + .5)/H)*hgt
        h = meta['step_s']; t0 = time.time()
        got = run(np.zeros(n), P1, P2, h, int(meta['watch_steps']), 0.1)
        want = ts[pick]; d = np.abs(got - want)
        print(json.dumps(dict(kicks=n, identical=float((got == want).mean()), max_step_diff=int(d.max()),
                              never_both=int(((got < 0) & (want < 0)).sum()), seconds=round(time.time() - t0, 1))))
    elif a[0] == 'section':
        out, E, NX, NY, units = a[1], float(a[2]), int(a[3]), int(a[4]), float(a[5]); branch = float(a[6]) if len(a) > 6 else -1.0
        t2 = -np.pi + (np.arange(NX) + .5)/NX*2*np.pi
        # p2 range: where some theta2 has a real p1
        pp = np.linspace(-40, 40, 8001); ok = np.zeros_like(pp, bool)
        for tt in np.linspace(-np.pi, np.pi, 361): ok |= np.isfinite(p1_on_section(E, tt, pp, branch))
        lo, hi = pp[ok].min(), pp[ok].max(); p2 = hi - (np.arange(NY) + .5)/NY*(hi - lo)
        T2, P2 = np.meshgrid(t2, p2); P1 = p1_on_section(E, T2, P2, branch)
        h = 2*H0; nmax = int(math.ceil(units*UNIT/h)); t0 = time.time()
        ts = run(T2.ravel(), P1.ravel(), P2.ravel(), h, nmax, 0.1).reshape(T2.shape)
        Echk = energy(0*T2, T2, P1, P2); fin = np.isfinite(P1)
        np.savez(out, tstar_s=np.where(ts >= 0, ts*h, -1.0).astype(np.float32), allowed=fin, theta2=t2, p2=p2, P1=P1, E=E, branch=branch,
                 h=h, watch_s=nmax*h, energy_err=float(np.nanmax(np.abs(Echk[fin] - E))))
        print(json.dumps(dict(out=out, E=E, grid=[NX, NY], p2_range=[float(lo), float(hi)], allowed=float(fin.mean()),
                              parted=float((ts[fin] >= 0).mean()), energy_err=float(np.nanmax(np.abs(Echk[fin] - E))), seconds=round(time.time() - t0, 1))))
if __name__ == '__main__': main()

def paint_sheet(run_dir, name, out_png, watch_units=None, mark=None):
    """Paint a Kaggle sheet job (F_<name>_{index,tsteps}.npy + .json) on the fixed scale of tools/fig13/watch_scale.py.
    Unreachable points grey; the kick line theta2 = 0 marked by two white ticks at top and bottom only (never over the data).
    Returns the t* array (s, -1 = not parted, NaN = unreachable) and a read-back report (alpha first, then colour)."""
    import os, sys
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'tools', 'fig13'))
    import watch_scale as S
    from PIL import Image
    m = json.load(open(os.path.join(run_dir, name + '.json'))); W, H = m['px']
    idx = np.load(os.path.join(run_dir, name + '_index.npy')).astype(np.int64); ts = np.load(os.path.join(run_dir, name + '_tsteps.npy'))[:, -1]
    t = np.full(W * H, np.nan); t[idx] = np.where(ts >= 0, ts * m['step_s'], -1.0); t = t.reshape(H, W)
    ws = (watch_units or m['watch_units']) * UNIT
    rgb = S.colour(np.nan_to_num(t, nan=-1.0), ws).astype(np.uint8); rgb[np.isnan(t)] = (70, 70, 78)
    Image.fromarray(rgb).save(out_png)
    a = np.asarray(Image.open(out_png).convert('RGBA')); reach = ~np.isnan(t)
    want = S.colour(t[reach], ws).astype(np.uint8)
    rep = dict(opaque=bool((a[..., 3] == 255).all()), reachable=int(reach.sum()),
               identical=float((a[..., :3][reach] == want).all(-1).mean()),
               black_share=float((a[..., :3][reach] == 0).all(-1).mean()), not_parted_share=float(((t[reach] < 0) | (t[reach] > ws * (1 + 1e-9))).mean()))
    return t, rep
