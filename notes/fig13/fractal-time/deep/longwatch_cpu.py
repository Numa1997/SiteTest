# Long watches on the CPU: how the gap between a kick and its twin grows when the motion is regular (shear) and when it is
# chaotic, and what the stored arrays already say. Companion of longwatch.md; every number in that note names its command.
#
#   python3 longwatch_cpu.py nt                      N(T) from the stored arrays (CPU eye, A1 eye at three thresholds)
#   python3 longwatch_cpu.py sample                  choose the kicks (calm centre, far out, chaotic), seeded
#   python3 longwatch_cpu.py growth KIND D0 UNITS    gap record for every sample kick; KIND = th1 | p1 | pm (twin pair +-D0)
#   python3 longwatch_cpu.py kappa                   fit the growth laws from the stored records, predict parting times
#   python3 longwatch_cpu.py verify                  integrate a small sample to its predicted shear parting time
#   python3 longwatch_cpu.py chaos                   chaotic kicks at offsets 1e-4, 1e-6, 1e-8: the shift of t*
#   python3 longwatch_cpu.py pilot UNITS N           N random kicks of the eye watched UNITS units (a small E1)
#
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
    spinning rod's angle grows to thousands of radians and its rounding error (one unit in the last place of a number near
    10^4 is 1.8e-12) acts as a random kick that the shear then amplifies; see longwatch.md, section 4."""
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


def kick_energy(p1, p2):
    """Kinetic energy the kick gives the hanging pendulum, J (derived: H at theta = 0 plus U1 + U2)."""
    return (B*p1*p1 - 2*C*p1*p2 + A*p2*p2)/(2*(A*B - C*C))


def states(P1, P2, kind, d0):
    """The pair of start states. th1: twin has theta1 = d0 (the map's twin). p1: twin has p1 + d0.
    pm: the two members are the twins theta1 = +d0 and theta1 = -d0 (mirror images of each other)."""
    n = P1.size; Z0 = np.zeros((n, 4)); Z1 = np.zeros((n, 4))
    Z0[:, 2] = P1; Z0[:, 3] = P2; Z1[:, 2] = P1; Z1[:, 3] = P2
    if kind == 'th1': Z1[:, 0] = d0
    elif kind == 'th2': Z1[:, 1] = d0
    elif kind == 'p1': Z1[:, 2] = P1 + d0
    elif kind == 'p2': Z1[:, 3] = P2 + d0
    elif kind == 'pm': Z0[:, 0] = -d0; Z1[:, 0] = d0
    else: raise ValueError(kind)
    return Z0, Z1


def gap0(kind, d0): return 2*d0 if kind == 'pm' else d0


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
    # local slope of the decaying part, d ln N / d ln T, between neighbouring watches (threshold 0.1)
    N = np.array([res['a1_eye_thr0.1'][f'{T:g}'] for T in Tg])
    print('threshold 0.1, -d ln N/d ln T between neighbours:', np.round(-np.diff(np.log(N))/np.diff(np.log(Tg)), 3))
    # the delays between thresholds, pixel by pixel
    a, b, c = t3
    ok = (a > 0) & (b > 0) & (c > 0)
    d12 = (b - a)[ok]; d23 = (c - b)[ok]; r12 = (b/a)[ok]; r23 = (c/b)[ok]
    q = [5, 25, 50, 75, 95]
    print('pixels with all three partings:', ok.mean())
    print('delay t(0.1)-t(0.01) s, percentiles', q, np.round(np.percentile(d12, q), 3))
    print('delay t(1)-t(0.1)   s, percentiles', q, np.round(np.percentile(d23, q), 3))
    print('ratio t(0.1)/t(0.01), percentiles', q, np.round(np.percentile(r12, q), 3))
    print('ratio t(1)/t(0.1),   percentiles', q, np.round(np.percentile(r23, q), 3))
    res['delays'] = {'share_all_three': float(ok.mean()),
                     'd12_s_pct': dict(zip(map(str, q), map(float, np.percentile(d12, q)))),
                     'd23_s_pct': dict(zip(map(str, q), map(float, np.percentile(d23, q)))),
                     'r12_pct': dict(zip(map(str, q), map(float, np.percentile(r12, q)))),
                     'r23_pct': dict(zip(map(str, q), map(float, np.percentile(r23, q))))}
    # a shear parting would show both ratios near 10 (99/kappa, 999/kappa, 9999/kappa). The watch allows it only if
    # t(0.01) <= watch/100. Count the pixels that look like it.
    sh = (r12 > 7) & (r12 < 13) & (r23 > 7) & (r23 < 13)
    sh1 = ((b/a) > 7) & ((b/a) < 13) & (a > 0) & (b > 0)
    print('pixels with both ratios in 7..13:', int(sh.sum()), 'of', int(ok.sum()), '; with t(0.1)/t(0.01) in 7..13:',
          int(sh1.sum()), 'of', int(((a > 0) & (b > 0)).sum()))
    res['shear_like'] = {'both_ratios_7_13': int(sh.sum()), 'first_ratio_7_13': int(sh1.sum()),
                         'pixels_all_three': int(ok.sum()), 'pixels_first_two': int(((a > 0) & (b > 0)).sum())}
    # partings by order: how many pixels crossed 0.01 but not 0.1, and 0.1 but not 1, within the watch
    print('crossed 0.01 not 0.1:', float(((a > 0) & (b < 0)).mean()), ' crossed 0.1 not 1:', float(((b > 0) & (c < 0)).mean()))
    res['stalled'] = {'crossed_0.01_not_0.1': float(((a > 0) & (b < 0)).mean()), 'crossed_0.1_not_1': float(((b > 0) & (c < 0)).mean())}
    # the median delay as a function of t(0.1): exponential growth gives ln(10)/lambda whatever t* is
    edges = np.array([0, 2, 4, 6, 8, 12, 16, 24, 31.95])*1.0
    tb = b[ok]
    print(' t(0.1) bin s | share | median delay 0.01->0.1 | median delay 0.1->1 | median t(0.1)/t(0.01)')
    res['delay_by_tstar'] = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = (tb >= lo) & (tb < hi)
        row = [lo, hi, float(m.mean()), float(np.median(d12[m])), float(np.median(d23[m])), float(np.median(r12[m]))]
        res['delay_by_tstar'].append(row)
        print(f' {lo:5.1f}-{hi:5.2f} | {row[2]:.4f} | {row[3]:.3f} | {row[4]:.3f} | {row[5]:.3f}')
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
    for lo, hi in [(10, 100), (10, 50), (20, 100), (30, 100)]:
        for form in ['pow', 'exp']:
            x, rms = fit(form, lo, hi)
            res['fits'][f'{form}_{lo}_{hi}'] = {'c': x[0], 'gamma_or_tau': x[1], 'Ninf': x[2], 'rms': rms}
            print(f'fit {form} on {lo}-{hi} units: c {x[0]:.4f}, {"gamma" if form == "pow" else "tau"} {x[1]:.4f}, Ninf {x[2]:.4f}, rms {rms:.2e}')
    json.dump(res, open(OUT + '/nt.json', 'w'), indent=1)


# ------------------------------------------------------------------------------------------------------------ sample
def cmd_sample():
    rng = np.random.default_rng(20261203)
    # calm centre: 200 kicks uniform in the ellipse "kick energy < 9.8 J"
    c = []
    while len(c) < 200:
        p1, p2 = rng.uniform(-3, 3), rng.uniform(-2, 2)
        if kick_energy(p1, p2) < 9.8: c.append((p1, p2))
    # far out: 100 kicks uniform in the eye rectangle with 12 <= |p| <= 14, 100 more among those that A1 stored as never
    f = []
    while len(f) < 100:
        p1, p2 = rng.uniform(-14.4, 14.4), rng.uniform(-8.1, 8.1)
        if 12 <= math.hypot(p1, p2) <= 14: f.append((p1, p2))
    # chaotic: 1000 kicks uniform in the eye rectangle (those that part are used by `chaos`)
    x = np.column_stack([rng.uniform(-14.4, 14.4, 1000), rng.uniform(-8.1, 8.1, 1000)])
    np.savez(OUT + '/sample.npz', centre=np.array(c), far=np.array(f), eye=x)
    c = np.array(c); f = np.array(f)
    print('centre', c.shape, 'energy', kick_energy(c[:, 0], c[:, 1]).min(), kick_energy(c[:, 0], c[:, 1]).max())
    print('far', f.shape, 'energy', kick_energy(f[:, 0], f[:, 1]).min(), kick_energy(f[:, 0], f[:, 1]).max())


def sample_kicks():
    z = np.load(OUT + '/sample.npz'); P = np.vstack([z['centre'], z['far']])
    return P[:, 0].copy(), P[:, 1].copy(), np.r_[np.zeros(len(z['centre']), int), np.ones(len(z['far']), int)]


# ------------------------------------------------------------------------------------------------------------ growth
def cmd_growth(kind, d0, units, tag=''):
    """tag 'nowrap' switches the angle wrapping off (the map's own kernels do not wrap)."""
    P1, P2, grp = sample_kicks()
    Z0, Z1 = states(P1, P2, kind, d0)
    nmax = int(math.ceil(units*UNIT/H)); every = 1200           # one record per 0.5 s
    t = time.time(); ts, G = pairs(Z0, Z1, H, nmax, THR, every, 1e9, tag != 'nowrap')
    f = f'{OUT}/{"nowrap/" if tag == "nowrap" else ""}growth_{kind}_{d0:g}_{units:g}.npz'
    np.savez_compressed(f, P1=P1, P2=P2, grp=grp, ts=ts, G=G.astype(np.float32), d0=gap0(kind, d0), kind=kind, rec_dt=every*H, units=units)
    print(f, f'{time.time()-t:.0f} s', 'max growth factor: median', np.median(G.max(1))/gap0(kind, d0))


# ------------------------------------------------------------------------------------------------------------- kappa
def envelope_fit(G, d0, rec_dt, win_s=16.0, skip=0.1):
    """Growth factor F(t) = gap/d0. Take its largest value in windows of win_s seconds, fit a straight line to those maxima
    against the window mid-time (least squares, the first `skip` share of the watch left out). Returns intercept b, slope s (1/s)."""
    w = int(round(win_s/rec_dt)); n = (G.shape[1]//w)*w
    M = G[:, :n].reshape(G.shape[0], -1, w).max(2)/d0
    tm = (np.arange(M.shape[1]) + .5)*w*rec_dt
    k0 = int(skip*M.shape[1]); X = np.column_stack([np.ones(M.shape[1]-k0), tm[k0:]])
    coef, *_ = np.linalg.lstsq(X, M[:, k0:].T, rcond=None)
    res = M[:, k0:].T - X @ coef
    return coef[0], coef[1], res.std(0), M, tm


def load(kind, d0, units, tag=''):
    return np.load(f'{OUT}/{"nowrap/" if tag == "nowrap" else ""}growth_{kind}_{d0:g}_{units:g}.npz')


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'nt': cmd_nt()
    elif cmd == 'sample': cmd_sample()
    elif cmd == 'growth': cmd_growth(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), *(sys.argv[5:6]))
    else: raise SystemExit('unknown command ' + cmd)
