# Long watches on the CPU: how the gap between a kick and its twin grows when the motion is regular (shear) and when it is
# chaotic, and what the stored arrays already say. Companion of longwatch.md; every number in that note names its command.
#
#   python3 longwatch_cpu.py nt                      N(T) from the stored arrays (CPU eye, A1 eye at three thresholds)
#   python3 longwatch_cpu.py sample                  choose the kicks (calm centre, far out, random eye), seeded
#   python3 longwatch_cpu.py triple KIND EPS D0 UNITS [nowrap]   base + twin at EPS + twin at D0: gaps and second-order remainder
#   python3 longwatch_cpu.py growth KIND D0 UNITS [nowrap]       base + twin at D0: gap record
#   python3 longwatch_cpu.py kappa                   fit the growth laws from the stored records, predict parting times
#   python3 longwatch_cpu.py verify                  integrate a small sample to its predicted shear parting time
#   python3 longwatch_cpu.py chaos                   random eye kicks at offsets 1e-4, 1e-6, 1e-8: the shift of t*
#   python3 longwatch_cpu.py pilot UNITS LO HI       random eye kicks LO..HI watched UNITS units (a small E1)
#   python3 longwatch_cpu.py pilotsum                N(T) and the gap maxima of the pilot
#
# KIND: th1 (twin has theta1 = D0, the map's twin), th2, p1 (twin has p1 + D0), p2.
# Model, step and definitions are those of the map (cut.py, cpu-run-2dec/README.md): two equal uniform rods, m = 1 kg, l = 1 m,
# g = 9.8 m/s^2, RK4 at h = 0.05/120 s, gap = Euclidean distance in (theta1, theta2, p1, p2), natural unit sqrt(l/g).
import numpy as np, numba as nb, math, json, sys, time, os

A, B, C, U1, U2 = 4/3, 1/3, 1/2, 14.7, 4.9
H = 0.05/120
UNIT = math.sqrt(1/9.8)                      # 0.319438 s
S = '/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad'
OUT = S + '/deep/longwatch'
REPO = os.path.dirname(os.path.abspath(__file__))
CPU_EYE = REPO + '/../cpu-run-2dec/data/eye_tstar_s.npz'
A1_EYE = S + '/kA1/eye_tstar.npy'
THR = np.array([0.01, 0.1, 1.0])
PI = math.pi; TWO_PI = 2*math.pi
EYE_W, EYE_H = 28.8, 16.2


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
def pairs(Z0, Z1, h, nmax, thr, every, stop, wrap):
    """Integrate the pairs (Z0[i], Z1[i]). Returns the first step at which the gap reaches each threshold (-1 = never) and,
    for each record window of `every` steps, the largest gap seen in it (0 after the pair was stopped at gap >= stop).
    wrap: after each step bring the first member's angles back into (-pi, pi] and move the second member by the same
    2 pi, so the gap is unchanged (both subtractions are exact in float64) while the angles stay small. Without it a
    spinning rod's angle grows to thousands of radians and its rounding error grows with it (longwatch.md, section 5)."""
    n = Z0.shape[0]; nrec = nmax // every
    ts = -np.ones((n, thr.size), np.int64); G = np.zeros((n, nrec), np.float64)
    for i in nb.prange(n):
        a, b, p, q = Z0[i, 0], Z0[i, 1], Z0[i, 2], Z0[i, 3]
        a2, b2, p2, q2 = Z1[i, 0], Z1[i, 1], Z1[i, 2], Z1[i, 3]
        gm = 0.0
        for k in range(1, nmax + 1):
            a, b, p, q = rk4(a, b, p, q, h); a2, b2, p2, q2 = rk4(a2, b2, p2, q2, h)
            g = math.sqrt((a2-a)**2 + (b2-b)**2 + (p2-p)**2 + (q2-q)**2)
            for j in range(thr.size):
                if ts[i, j] < 0 and g >= thr[j]: ts[i, j] = k
            if g > gm: gm = g
            if k % every == 0:
                G[i, k // every - 1] = gm; gm = 0.0
            if g >= stop: break
            if wrap:
                if a > PI: a -= TWO_PI; a2 -= TWO_PI
                elif a < -PI: a += TWO_PI; a2 += TWO_PI
                if b > PI: b -= TWO_PI; b2 -= TWO_PI
                elif b < -PI: b += TWO_PI; b2 += TWO_PI
    return ts, G


@nb.njit(parallel=True)
def triple(Z0, Z1, Z2, ratio, h, nmax, every, wrap):
    """Base Z0, a twin Z1 at a very small offset eps, a twin Z2 at the offset d0; ratio = d0/eps.
    Per record window the largest of: g1 = |Z1 - Z0|, g2 = |Z2 - Z0|, and the remainder
    r = |(Z2 - Z0) - ratio (Z1 - Z0)|, the part of the big twin's gap that is not d0 times the first-order response."""
    n = Z0.shape[0]; nrec = nmax // every
    G = np.zeros((n, 3, nrec), np.float64)
    for i in nb.prange(n):
        a, b, p, q = Z0[i, 0], Z0[i, 1], Z0[i, 2], Z0[i, 3]
        a1, b1, p1, q1 = Z1[i, 0], Z1[i, 1], Z1[i, 2], Z1[i, 3]
        a2, b2, p2, q2 = Z2[i, 0], Z2[i, 1], Z2[i, 2], Z2[i, 3]
        m1 = 0.0; m2 = 0.0; m3 = 0.0
        for k in range(1, nmax + 1):
            a, b, p, q = rk4(a, b, p, q, h); a1, b1, p1, q1 = rk4(a1, b1, p1, q1, h); a2, b2, p2, q2 = rk4(a2, b2, p2, q2, h)
            xa = a1 - a; xb = b1 - b; xp = p1 - p; xq = q1 - q
            ya = a2 - a; yb = b2 - b; yp = p2 - p; yq = q2 - q
            g1 = math.sqrt(xa*xa + xb*xb + xp*xp + xq*xq); g2 = math.sqrt(ya*ya + yb*yb + yp*yp + yq*yq)
            ra = ya - ratio*xa; rb = yb - ratio*xb; rp = yp - ratio*xp; rq = yq - ratio*xq
            r = math.sqrt(ra*ra + rb*rb + rp*rp + rq*rq)
            if g1 > m1: m1 = g1
            if g2 > m2: m2 = g2
            if r > m3: m3 = r
            if k % every == 0:
                j = k // every - 1; G[i, 0, j] = m1; G[i, 1, j] = m2; G[i, 2, j] = m3; m1 = 0.0; m2 = 0.0; m3 = 0.0
            if wrap:
                if a > PI: a -= TWO_PI; a1 -= TWO_PI; a2 -= TWO_PI
                elif a < -PI: a += TWO_PI; a1 += TWO_PI; a2 += TWO_PI
                if b > PI: b -= TWO_PI; b1 -= TWO_PI; b2 -= TWO_PI
                elif b < -PI: b += TWO_PI; b1 += TWO_PI; b2 += TWO_PI
    return G


def kick_energy(p1, p2):
    """Kinetic energy the kick gives the hanging pendulum, J (H at theta = 0 plus U1 + U2)."""
    return (B*p1*p1 - 2*C*p1*p2 + A*p2*p2)/(2*(A*B - C*C))


def offset(P1, P2, kind, d0):
    n = P1.size; Z = np.zeros((n, 4)); Z[:, 2] = P1; Z[:, 3] = P2
    Z[:, {'th1': 0, 'th2': 1, 'p1': 2, 'p2': 3}[kind]] += d0
    return Z


# ---------------------------------------------------------------------------------------------------------------- nt
def cmd_nt():
    res = {}
    Tg = np.array([3, 5, 7, 10, 15, 20, 30, 40, 50, 60, 70, 80, 90, 100.0])
    z = np.load(CPU_EYE); t = z['tstar_s']; tw = float(z['t_max_s'])
    print('CPU eye', t.shape, 'watch', tw, 's =', tw/UNIT, 'units; never', (t < 0).mean())
    res['cpu_eye_thr0.1'] = {f'{T:g}': float(((t < 0) | (t > T*UNIT)).mean()) for T in Tg}
    e = np.load(A1_EYE, mmap_mode='r')
    t3 = [np.asarray(e[..., j]) for j in range(3)]
    print('A1 eye', e.shape)
    print(' T units |  N thr 0.01   N thr 0.1    N thr 1    | CPU eye thr 0.1')
    for T in Tg:
        row = [float(((t3[j] < 0) | (t3[j] > T*UNIT)).mean()) for j in range(3)]
        for j in range(3): res.setdefault(f'a1_eye_thr{THR[j]:g}', {})[f'{T:g}'] = row[j]
        print(f'{T:7g} | {row[0]:.6f}   {row[1]:.6f}   {row[2]:.6f} | {res["cpu_eye_thr0.1"][f"{T:g}"]:.6f}')
    # local slope of N(T), -d ln N / d ln T, between neighbouring watches (threshold 0.1)
    N = np.array([res['a1_eye_thr0.1'][f'{T:g}'] for T in Tg])
    print('threshold 0.1, -d ln N/d ln T between neighbours:', np.round(-np.diff(np.log(N))/np.diff(np.log(Tg)), 3))
    # the watch at which each threshold's N reaches a given level: the horizontal shift between the three curves
    Tf = np.arange(3, 100.01, 0.25)
    Nf = [np.array([((t3[j] < 0) | (t3[j] > T*UNIT)).mean() for T in Tf]) for j in range(3)]
    print(' level N | watch (units) at thr 0.01, 0.1, 1 | ratios T(0.1)/T(0.01), T(1)/T(0.1)')
    res['level_crossing'] = []
    for lev in [0.95, 0.9, 0.8, 0.7, 0.65, 0.63]:
        Tc = [float(np.interp(-lev, -Nf[j], Tf)) if Nf[j].min() < lev else float('nan') for j in range(3)]
        res['level_crossing'].append([lev] + Tc)
        print(f'  {lev:.2f}  | {Tc[0]:7.2f} {Tc[1]:7.2f} {Tc[2]:7.2f} | {Tc[1]/Tc[0]:.3f} {Tc[2]/Tc[1]:.3f}')
    # the delays between thresholds, pixel by pixel
    a, b, c = t3
    ok = (a > 0) & (b > 0) & (c > 0)
    d12 = (b - a)[ok]; d23 = (c - b)[ok]; r12 = (b/a)[ok]; r23 = (c/b)[ok]
    q = [5, 25, 50, 75, 95]
    print('pixels with all three partings:', ok.mean())
    print('delay t(0.1)-t(0.01) s, percentiles', q, np.round(np.percentile(d12, q), 3))
    print('delay t(1)-t(0.1)   s, percentiles', q, np.round(np.percentile(d23, q), 3))
    print('ratio t(0.1)/t(0.01), percentiles', q, np.round(np.percentile(r12, q), 3), ' exponential from the start: ln(1e3)/ln(1e2) = 1.5')
    print('ratio t(1)/t(0.1),   percentiles', q, np.round(np.percentile(r23, q), 3), ' exponential from the start: ln(1e4)/ln(1e3) = 1.3333')
    res['delays'] = {'share_all_three': float(ok.mean()),
                     'd12_s_pct': dict(zip(map(str, q), map(float, np.percentile(d12, q)))),
                     'd23_s_pct': dict(zip(map(str, q), map(float, np.percentile(d23, q)))),
                     'r12_pct': dict(zip(map(str, q), map(float, np.percentile(r12, q)))),
                     'r23_pct': dict(zip(map(str, q), map(float, np.percentile(r23, q))))}
    # a shear parting would show both ratios near 10 (99/kappa, 999/kappa, 9999/kappa).
    sh = (r12 > 7) & (r12 < 13) & (r23 > 7) & (r23 < 13)
    f2 = (a > 0) & (b > 0)
    sh1 = f2 & ((b/np.where(a > 0, a, 1)) > 7) & ((b/np.where(a > 0, a, 1)) < 13)
    print('pixels with both ratios in 7..13:', int(sh.sum()), 'of', int(ok.sum()), '; with t(0.1)/t(0.01) in 7..13:',
          int(sh1.sum()), 'of', int(f2.sum()))
    res['shear_like'] = {'both_ratios_7_13': int(sh.sum()), 'first_ratio_7_13': int(sh1.sum()),
                         'pixels_all_three': int(ok.sum()), 'pixels_first_two': int(f2.sum())}
    print('crossed 0.01 not 0.1:', float(((a > 0) & (b < 0)).mean()), ' crossed 0.1 not 1:', float(((b > 0) & (c < 0)).mean()),
          ' crossed none:', float((a < 0).mean()))
    res['stalled'] = {'crossed_0.01_not_0.1': float(((a > 0) & (b < 0)).mean()), 'crossed_0.1_not_1': float(((b > 0) & (c < 0)).mean()),
                      'crossed_none': float((a < 0).mean())}
    # the median delay as a function of t(0.1): one lambda for all kicks would give the same delay in every row
    edges = np.array([0, 2, 4, 6, 8, 12, 16, 24, 31.95])*1.0
    tb = b[ok]
    print(' t(0.1) bin s | share | median delay 0.01->0.1 | median delay 0.1->1 | median t(0.1)/t(0.01) | median t(1)/t(0.1)')
    res['delay_by_tstar'] = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = (tb >= lo) & (tb < hi)
        row = [lo, hi, float(m.mean()), float(np.median(d12[m])), float(np.median(d23[m])), float(np.median(r12[m])), float(np.median(r23[m]))]
        res['delay_by_tstar'].append(row)
        print(f' {lo:5.1f}-{hi:5.2f} | {row[2]:.4f} | {row[3]:.3f} | {row[4]:.3f} | {row[5]:.3f} | {row[6]:.3f}')
    # fits of N(T) = c T^-g + Ninf and c exp(-T/tau) + Ninf on the 100-unit record, threshold 0.1 (A1 eye)
    from scipy.optimize import least_squares
    Tf = np.arange(10, 100.5, 1.0)
    Nf = np.array([((b < 0) | (b > T*UNIT)).mean() for T in Tf])
    def fit(form, lo, hi):
        m = (Tf >= lo) & (Tf <= hi)
        if form == 'pow':
            f = lambda x: x[0]*Tf[m]**(-x[1]) + x[2] - Nf[m]; x0 = [1, 1, .5]
        else:
            f = lambda x: x[0]*np.exp(-Tf[m]/x[1]) + x[2] - Nf[m]; x0 = [.5, 20, .5]
        r = least_squares(f, x0)
        return [float(v) for v in r.x], float(np.sqrt(np.mean(r.fun**2)))
    res['fits'] = {}
    for lo, hi in [(10, 100), (10, 50), (20, 100), (30, 100), (50, 100)]:
        for form in ['pow', 'exp']:
            x, rms = fit(form, lo, hi)
            res['fits'][f'{form}_{lo}_{hi}'] = {'c': x[0], 'gamma_or_tau': x[1], 'Ninf': x[2], 'rms': rms}
            print(f'fit {form} on {lo}-{hi} units: c {x[0]:.4f}, {"gamma" if form == "pow" else "tau"} {x[1]:.4f}, Ninf {x[2]:.4f}, rms {rms:.2e}')
    json.dump(res, open(OUT + '/nt.json', 'w'), indent=1)


# ------------------------------------------------------------------------------------------------------------ sample
def a1_never(p1, p2, e):
    """True if A1's eye pixel that holds the kick (p1, p2) is stored as never parting at threshold 0.1."""
    Hh, W = e.shape[:2]
    i = int((p1/EYE_W + .5)*W); j = int((.5 - p2/EYE_H)*Hh)
    return 0 <= i < W and 0 <= j < Hh and e[j, i, 1] < 0


def cmd_sample():
    rng = np.random.default_rng(20261203)
    e = np.load(A1_EYE, mmap_mode='r')
    # calm centre: 200 kicks uniform in the ellipse "kick energy < 9.8 J", whatever A1 stored for them
    c = []
    while len(c) < 200:
        p1, p2 = rng.uniform(-5.2, 5.2), rng.uniform(-2.6, 2.6)      # the ellipse reaches |p1| = 5.11, |p2| = 2.56
        if kick_energy(p1, p2) < 9.8: c.append((p1, p2))
    # far out: 100 kicks uniform in the eye rectangle with 12 <= |p| <= 14 whose A1 pixel is stored as never parting
    f = []; tried = 0
    while len(f) < 100:
        p1, p2 = rng.uniform(-14.4, 14.4), rng.uniform(-8.1, 8.1)
        if 12 <= math.hypot(p1, p2) <= 14:
            tried += 1
            if a1_never(p1, p2, e): f.append((p1, p2))
    # random eye: 2000 kicks uniform in the eye rectangle (used by `chaos` and `pilot`)
    x = np.column_stack([rng.uniform(-14.4, 14.4, 2000), rng.uniform(-8.1, 8.1, 2000)])
    c = np.array(c); f = np.array(f)
    np.savez(OUT + '/sample.npz', centre=c, far=f, eye=x)
    cn = np.array([a1_never(p1, p2, e) for p1, p2 in c]); xn = np.array([a1_never(p1, p2, e) for p1, p2 in x])
    print('centre', c.shape, 'energy J', kick_energy(c[:, 0], c[:, 1]).min(), kick_energy(c[:, 0], c[:, 1]).max(), 'A1 never:', cn.sum())
    print('far', f.shape, 'energy J', kick_energy(f[:, 0], f[:, 1]).min(), kick_energy(f[:, 0], f[:, 1]).max(), '; accepted', len(f), 'of', tried, 'in the ring')
    print('eye', x.shape, 'A1 never share', xn.mean())


def sample_kicks():
    z = np.load(OUT + '/sample.npz'); P = np.vstack([z['centre'], z['far']])
    return P[:, 0].copy(), P[:, 1].copy(), np.r_[np.zeros(len(z['centre']), int), np.ones(len(z['far']), int)]


# ------------------------------------------------------------------------------------------------- triple and growth
def fname(cmd, kind, a, b=None, tag=''):
    return f'{OUT}/{cmd}_{kind}_{a:g}' + (f'_{b:g}' if b is not None else '') + (f'_{tag}' if tag else '') + '.npz'


def cmd_triple(kind, eps, d0, units, tag=''):
    P1, P2, grp = sample_kicks()
    nmax = int(math.ceil(units*UNIT/H)); every = 1200           # one record per 0.5 s
    t = time.time()
    G = triple(offset(P1, P2, kind, 0.0), offset(P1, P2, kind, eps), offset(P1, P2, kind, d0), d0/eps, H, nmax, every, tag != 'nowrap')
    f = fname('triple', kind, eps, d0, tag)
    np.savez_compressed(f, P1=P1, P2=P2, grp=grp, G=G, eps=eps, d0=d0, kind=kind, rec_dt=every*H, units=units)
    print(f, f'{time.time()-t:.0f} s')


def cmd_growth(kind, d0, units, tag=''):
    P1, P2, grp = sample_kicks()
    nmax = int(math.ceil(units*UNIT/H)); every = 1200
    t = time.time(); ts, G = pairs(offset(P1, P2, kind, 0.0), offset(P1, P2, kind, d0), H, nmax, THR, every, 1e9, tag != 'nowrap')
    f = fname('growth', kind, d0, None, tag)
    np.savez_compressed(f, P1=P1, P2=P2, grp=grp, ts=ts, G=G, d0=d0, kind=kind, rec_dt=every*H, units=units)
    print(f, f'{time.time()-t:.0f} s')


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'nt': cmd_nt()
    elif cmd == 'sample': cmd_sample()
    elif cmd == 'triple': cmd_triple(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), *(sys.argv[6:7]))
    elif cmd == 'growth': cmd_growth(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), *(sys.argv[5:6]))
    else: raise SystemExit('unknown command ' + cmd)
