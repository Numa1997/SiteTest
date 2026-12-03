# Long watches on the CPU: how the gap between a kick and its twin grows when the motion is regular (shear) and when it is
# chaotic, and what the stored arrays already say. Companion of longwatch.md; every number in that note names its command.
#
#   python3 longwatch_cpu.py nt                      N(T) from the stored arrays (CPU eye, A1 eye at three thresholds), the delays
#                                                    between thresholds, fits with a floor
#   python3 longwatch_cpu.py sample                  choose the kicks (calm centre, far out, random eye), seeded
#   python3 longwatch_cpu.py triple KIND EPS D0 UNITS [nowrap]   base + twin at EPS + twin at D0: gaps and second-order remainder
#   python3 longwatch_cpu.py growth KIND D0 UNITS [nowrap]       base + twin at D0: gap record
#   python3 longwatch_cpu.py kappa                   fit the growth laws from the stored records, predict shear parting times
#   python3 longwatch_cpu.py verify [V1 V2 V3 V4]    integrate a small sample to its predicted shear parting time
#   python3 longwatch_cpu.py chaos                   random eye kicks at offsets 1e-4, 1e-6, 1e-8: the shift of t*
#   python3 longwatch_cpu.py pilot UNITS LO HI       random eye kicks LO..HI watched UNITS units (a small E1)
#   python3 longwatch_cpu.py pilottan LO HI          the not-parted pilot kicks LO..HI again with a twin at 1e-7 (regular or chaotic?)
#   python3 longwatch_cpu.py pilotsum                N(T) of the pilot and the verdicts
#   python3 longwatch_cpu.py megno                   mean MEGNO of regular sample kicks for a theta1 twin and for a p1 twin
#
# KIND: th1 (twin has theta1 = D0, the map's twin), th2, p1 (twin has p1 + D0), p2.
# Model, step and definitions are those of the map (cut.py, cpu-run-2dec/README.md): two equal uniform rods, m = 1 kg, l = 1 m,
# g = 9.8 m/s^2, RK4 at h = 0.05/120 s, gap = Euclidean distance in (theta1, theta2, p1, p2), natural unit sqrt(l/g).
#
# The run of 3 December 2026 (4 shared CPU cores; the longest single command took 74 s), in this order:
#   sample
#   triple th1 1e-7 D0 1000          for D0 = 1e-3, 1e-2, 3e-3, 1e-4
#   growth p1 D0 1000                for D0 = 1e-6, 1e-4, 1e-8;  growth p2 1e-6 1000;  growth th1 D0 1000 for D0 = 1e-8, 1e-6, 1e-4
#   growth th1 1e-8 1000 nowrap;  growth p1 1e-8 1000 nowrap;  growth th1 1e-4 1000 nowrap
#   kappa;  verify;  chaos
#   pilot 3000 LO HI                 for 0 250, 250 500, 500 750, 750 1000
#   pilottan LO HI                   for 0 200, 200 400, 400 600
#   nt;  pilotsum;  megno
# Arrays and JSON results go to the scratch folder OUT, not to the repository.
import numpy as np, numba as nb, math, json, sys, time, os

A, B, C, U1, U2 = 4/3, 1/3, 1/2, 14.7, 4.9
H = 0.05/120
UNIT = math.sqrt(1/9.8)                      # 0.319438 s
S = '/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad'
OUT = S + '/deep/longwatch'
REPO = os.path.dirname(os.path.abspath(__file__))
def _r2_eye(path):
    """The CPU run's eye now lives in R2 (cpu-run-2dec/r2-index.json); fetch it once to this path and check its SHA-256."""
    import os, hashlib, json, urllib.request
    if os.path.exists(path): return path
    idx = json.load(open(os.path.join(os.path.dirname(path), '..', 'r2-index.json')))
    row = [r for r in idx['files'] if r['file'] == 'data/eye_tstar_s.npz'][0]; os.makedirs(os.path.dirname(path), exist_ok=True)
    req = urllib.request.Request('https://phyeinusul.com' + row['url'], headers={'User-Agent': 'Mozilla/5.0 (fig13 notes)'})  # Cloudflare refuses Python's default agent
    open(path, 'wb').write(urllib.request.urlopen(req, timeout=300).read())
    assert hashlib.sha256(open(path, 'rb').read()).hexdigest() == row['sha256'], 'R2 copy does not match the index'
    return path
CPU_EYE = _r2_eye(REPO + '/../cpu-run-2dec/data/eye_tstar_s.npz')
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


@nb.njit(parallel=True)
def megno_pairs(Z0, Z1, h, nmax):
    """MEGNO of a twin that is never rescaled (only valid while its gap stays small): with g_k the gap after step k,
    Y(t_n) = (2/t_n) sum_k ln(g_k/g_(k-1)) t_k, and <Y>(t_n) = (1/n) sum_k Y(t_k). Returns Y and <Y> at the end, and max g."""
    n = Z0.shape[0]; out = np.zeros((n, 3))
    for i in nb.prange(n):
        a, b, p, q = Z0[i, 0], Z0[i, 1], Z0[i, 2], Z0[i, 3]
        a2, b2, p2, q2 = Z1[i, 0], Z1[i, 1], Z1[i, 2], Z1[i, 3]
        g0 = math.sqrt((a2-a)**2 + (b2-b)**2 + (p2-p)**2 + (q2-q)**2); acc = 0.0; sy = 0.0; y = 0.0; gm = g0
        for k in range(1, nmax + 1):
            a, b, p, q = rk4(a, b, p, q, h); a2, b2, p2, q2 = rk4(a2, b2, p2, q2, h)
            g = math.sqrt((a2-a)**2 + (b2-b)**2 + (p2-p)**2 + (q2-q)**2)
            acc += math.log(g/g0)*k; g0 = g; y = 2.0*acc/k; sy += y
            if g > gm: gm = g
            if a > PI: a -= TWO_PI; a2 -= TWO_PI
            elif a < -PI: a += TWO_PI; a2 += TWO_PI
            if b > PI: b -= TWO_PI; b2 -= TWO_PI
            elif b < -PI: b += TWO_PI; b2 += TWO_PI
        out[i, 0] = y; out[i, 1] = sy/nmax; out[i, 2] = gm
    return out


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



# ------------------------------------------------------------------------------------------------------------- kappa
W_ENV = 32                                   # records per envelope window: 32 x 0.5 s = 16 s


def envelope(X, w=W_ENV):
    """Largest value in consecutive windows of w records."""
    m = (X.shape[1]//w)*w
    return X[:, :m].reshape(X.shape[0], -1, w).max(2)


def line_fit(E, rec_dt, w=W_ENV, skip=2):
    """Least-squares straight line through the envelope values against the window end-times (a growing gap has its
    largest value at the end of the window), the first `skip` windows left out. Returns intercept, slope (per second)
    and R^2 for every kick."""
    tm = (np.arange(E.shape[1]) + 1.0)*w*rec_dt
    X = np.column_stack([np.ones(E.shape[1] - skip), tm[skip:]])
    Y = E[:, skip:].T
    coef, *_ = np.linalg.lstsq(X, Y, rcond=None)
    res = Y - X @ coef
    return coef[0], coef[1], 1 - res.var(0)/np.maximum(Y.var(0), 1e-300)


def pct(x, q=(5, 25, 50, 75, 95)): return [float(v) for v in np.percentile(x, q)] if np.size(x) else []


def cmd_kappa():
    res = {}; names = ['centre', 'far']
    z = np.load(fname('triple', 'th1', 1e-7, 1e-3)); grp = z['grp']; dt = float(z['rec_dt']); P1 = z['P1']; P2 = z['P2']
    T = z['G'].shape[2]*dt
    # A. first-order response of the map's twin (theta1 offset, eps = 1e-7): bounded for regular motion
    F1 = z['G'][:, 0]/1e-7; E1 = envelope(F1); bth = F1.max(1); late = E1[:, -5:].max(1)/E1[:, :5].max(1)
    reg = (bth < 30) & (late < 1.2); cha = bth >= 1e3
    print(f'A. theta1 twin at 1e-7, {T:.0f} s: growth factor F = gap/offset; regular if max F < 30 and late/early envelope < 1.2')
    for g in (0, 1):
        m = grp == g
        res[f'A_{names[g]}'] = {'n': int(m.sum()), 'regular': int((reg & m).sum()), 'chaotic_F>=1e3': int((cha & m).sum()),
                                'unclear': int((m & ~reg & ~cha).sum()), 'maxF_regular_pct': pct(bth[reg & m]),
                                'late_over_early_regular_pct': pct(late[reg & m]), 'maxF_regular_max': float(bth[reg & m].max())}
        print(f'   {names[g]}:', res[f'A_{names[g]}'])
    # B. generic shear: momentum offsets
    K = {}
    for kind, d0 in [('p1', 1e-6), ('p1', 1e-4), ('p1', 1e-8), ('p2', 1e-6)]:
        y = np.load(fname('growth', kind, d0)); b, k, r2 = line_fit(envelope(y['G']/d0), dt); K[(kind, d0)] = (b, k, r2)
    bp, kp, r2p = K[('p1', 1e-6)]
    print('B. p1 twin at 1e-6: envelope of F fitted by b + kappa t; kappa in 1/s')
    for g in (0, 1):
        m = reg & (grp == g)
        res[f'B_{names[g]}'] = {'kappa_p1_pct': pct(kp[m]), 'kappa_p1_min_max': [float(kp[m].min()), float(kp[m].max())],
                                'b_p1_pct': pct(bp[m]), 'R2_pct': pct(r2p[m]),
                                'kappa_ratio_1e-4_over_1e-6_pct': pct(K[('p1', 1e-4)][1][m]/kp[m]),
                                'kappa_ratio_1e-8_over_1e-6_pct': pct(K[('p1', 1e-8)][1][m]/kp[m]),
                                'kappa_p2_pct': pct(K[('p2', 1e-6)][1][m])}
        print(f'   {names[g]}:', res[f'B_{names[g]}'])
    # C. the theta1 twin has no such term: slope of its first-order envelope in units of kappa_p1
    b1, s1, _ = line_fit(E1, dt)
    for g in (0, 1):
        m = reg & (grp == g)
        res[f'C_{names[g]}'] = {'slope_theta1_over_kappa_p1_pct': pct(s1[m]/kp[m]), 'abs_slope_theta1_pct': pct(np.abs(s1[m]))}
        print(f'C. {names[g]}: first-order slope of the theta1 twin / kappa_p1:', res[f'C_{names[g]}'])
    # D. second order: remainder/d0^2 = a + c t
    Cc = {}
    for d0 in (1e-2, 3e-3, 1e-3, 1e-4):
        y = np.load(fname('triple', 'th1', 1e-7, d0)); a, c, r2 = line_fit(envelope(y['G'][:, 2]/d0**2), dt); Cc[d0] = (a, c, r2)
        if d0 == 1e-2: sdir = line_fit(envelope(y['G'][:, 1]/d0), dt)[1]
    c = Cc[1e-3][1]
    print('D. theta1 twin: remainder/d0^2 fitted by a + c t; c in 1/(s rad)')
    for g in (0, 1):
        m = reg & (grp == g)
        res[f'D_{names[g]}'] = {'c_pct': pct(c[m]), 'c_min_max': [float(c[m].min()), float(c[m].max())], 'R2_pct': pct(Cc[1e-3][2][m]),
                                'c_ratio_1e-2': pct(Cc[1e-2][1][m]/c[m]), 'c_ratio_3e-3': pct(Cc[3e-3][1][m]/c[m]),
                                'c_ratio_1e-4': pct(Cc[1e-4][1][m]/c[m]),
                                'gap_slope_at_1e-2_over_c_d0_pct': pct(sdir[m]/(c[m]*1e-2))}
        print(f'   {names[g]}:', res[f'D_{names[g]}'])
    # E. predicted shear parting times, seconds: theta1 twin (thr - b d0)/(c d0^2); p1 twin (thr/d0 - b)/kappa
    print('E. predicted shear parting time; watches of 300, 1000, 3000 units are', [round(u*UNIT, 1) for u in (300, 1000, 3000)], 's')
    for g in (0, 1):
        m = reg & (grp == g); r = {}
        for thr in (0.01, 0.1, 1.0):
            for d0 in (1e-4, 1e-6, 1e-8):
                tt = (thr - bth[m]*d0)/(c[m]*d0*d0); tp = (thr/d0 - bp[m])/kp[m]
                r[f'theta1_thr{thr:g}_d0{d0:g}'] = {'t_s_pct': pct(tt), 't_s_min': float(tt.min()),
                                                    'n_within_300_1000_3000_units': [int((tt < u*UNIT).sum()) for u in (300, 1000, 3000)]}
                r[f'p1_thr{thr:g}_d0{d0:g}'] = {'t_s_pct': pct(tp), 't_s_min': float(tp.min()),
                                                'n_within_300_1000_3000_units': [int((tp < u*UNIT).sum()) for u in (300, 1000, 3000)]}
        res[f'E_{names[g]}'] = r; res[f'E_{names[g]}']['n'] = int(m.sum())
        for tw, thr, d0 in [('theta1', 0.1, 1e-4), ('theta1', 0.01, 1e-4), ('theta1', 1.0, 1e-4), ('theta1', 0.1, 1e-6), ('theta1', 0.1, 1e-8),
                            ('p1', 0.1, 1e-4), ('p1', 0.1, 1e-6), ('p1', 0.1, 1e-8)]:
            k = f'{tw}_thr{thr:g}_d0{d0:g}'
            print(f'   {names[g]} (n = {m.sum()}) {k}:', r[k])
    # F. rounding: the same pairs with and without bringing the angles back into (-pi, pi]
    print('F. growth factor at the end of the watch (largest in the last 16 s), without wrapping / with wrapping')
    for kind, d0 in [('th1', 1e-8), ('p1', 1e-8), ('th1', 1e-4)]:
        yw = np.load(fname('growth', kind, d0)); yn = np.load(fname('growth', kind, d0, None, 'nowrap'))
        ew = envelope(yw['G']/d0)[:, -1]; en = envelope(yn['G']/d0)[:, -1]
        D = np.abs(yn['G'] - yw['G']); dif = D.max(1)
        at = {u: D[:, int(u*UNIT/dt) - 9:int(u*UNIT/dt)].max(1) for u in (100, 300, 1000)}      # largest difference in the last 4.5 s before the watch u
        for g in (0, 1):
            m = reg & (grp == g)
            med = [float(np.median(at[u][m])) for u in (100, 300, 1000)]
            res[f'F_{kind}_{d0:g}_{names[g]}'] = {'end_factor_wrap_pct': pct(ew[m]), 'end_factor_nowrap_pct': pct(en[m]),
                                                 'ratio_nowrap_over_wrap_pct': pct(en[m]/ew[m]), 'max_abs_gap_difference_pct': pct(dif[m]),
                                                 'abs_gap_difference_median_at_100_300_1000_units': med,
                                                 'abs_gap_difference_95pct_at_100_300_1000_units': [float(np.percentile(at[u][m], 95)) for u in (100, 300, 1000)],
                                                 'loglog_slope_100_to_1000_units': float(np.log(med[2]/med[0])/np.log(10)) if med[0] > 0 else None}
            print(f'   {kind} {d0:g} {names[g]}:', res[f'F_{kind}_{d0:g}_{names[g]}'])
    # G. the chaotic sample kicks: when the 1e-7 twin has grown 1000 times (what the map's twin needs to part), against A1's verdict
    e = np.load(A1_EYE, mmap_mode='r'); a1n = np.array([a1_never(p1, p2, e) for p1, p2 in zip(P1, P2)])
    first = np.array([(np.argmax(f >= 1e3) + 1)*dt if (f >= 1e3).any() else np.inf for f in F1])/UNIT
    print('G. time (units) at which the 1e-7 twin has grown 1000 times, for the kicks A1 stored as never (watch 100 units)')
    for g in (0, 1):
        m = (grp == g) & a1n; f = first[m]
        res[f'G_{names[g]}'] = {'a1_never': int(m.sum()), 'regular': int((reg & m).sum()), 'chaotic': int((cha & m).sum()), 'unclear': int((m & ~reg & ~cha).sum()),
                                'grown_1000x_by_100_300_1000_units': [int((f <= u).sum()) for u in (100, 300, 1000)],
                                'times_units_sorted': [float(v) for v in np.sort(f[np.isfinite(f)])]}
        print(f'   {names[g]}:', res[f'G_{names[g]}'])
    # H. what the map's twin (1e-4) shows on regular kicks at the end of this watch, and the model's envelope at longer watches
    y = np.load(fname('triple', 'th1', 1e-7, 1e-4)); Fend = envelope(y['G'][:, 1]/1e-4)[:, -1]
    for g in (0, 1):
        m = reg & (grp == g)
        res[f'H_{names[g]}'] = {'measured_growth_factor_at_1000_units_pct': pct(Fend[m]), 'measured_max': float(Fend[m].max()),
                                'model_b_plus_c_d0_t_at_300_1000_3000_units_median': [float(np.median(bth[m] + c[m]*1e-4*u*UNIT)) for u in (300, 1000, 3000)],
                                'model_at_3000_units_max': float((bth[m] + c[m]*1e-4*3000*UNIT).max())}
        print(f'H. {names[g]}: the 1e-4 twin on regular kicks:', res[f'H_{names[g]}'])
    np.savez(OUT + '/kappa.npz', P1=P1, P2=P2, grp=grp, reg=reg, cha=cha, bth=bth, c=c, kp=kp, bp=bp, energy=kick_energy(P1, P2))
    json.dump(res, open(OUT + '/kappa.json', 'w'), indent=1)


# ------------------------------------------------------------------------------------------------------------ verify
def run_to(P1, P2, kind, d0, thr, cap_s):
    """First time (s) the gap of the pair reaches each threshold, watched cap_s seconds, stopped at the last threshold."""
    nmax = int(math.ceil(cap_s/H))
    ts, _ = pairs(offset(P1, P2, kind, 0.0), offset(P1, P2, kind, d0), H, nmax, np.asarray(thr, float), nmax + 1, float(max(thr)), True)
    return np.where(ts >= 0, ts*H, np.nan)


def cmd_verify(parts=('V1', 'V2', 'V3', 'V4')):
    k = np.load(OUT + '/kappa.npz'); P1, P2, grp, reg, bth, c, kp, bp = (k[n] for n in ['P1', 'P2', 'grp', 'reg', 'bth', 'c', 'kp', 'bp'])
    res = json.load(open(OUT + '/verify.json')) if os.path.exists(OUT + '/verify.json') else {}
    rng = np.random.default_rng(7)
    def one(name, idx, kind, d0, thr, cap_s, pred):
        t0 = time.time(); tm = run_to(P1[idx], P2[idx], kind, d0, thr, cap_s)
        r = {'n': int(idx.size), 'kind': kind, 'd0': d0, 'thr': list(thr), 'cap_s': cap_s, 'kicks': idx.tolist(),
             'pred_s': pred.tolist(), 'meas_s': tm.tolist(), 'cpu_s': time.time() - t0}
        for j, th in enumerate(thr):
            ok = ~np.isnan(tm[:, j]); q = tm[ok, j]/pred[ok, j]
            r[f'reached_thr{th:g}'] = int(ok.sum())
            if ok.any(): r[f'meas_over_pred_thr{th:g}_pct'] = pct(q); r[f'meas_over_pred_thr{th:g}_min_max'] = [float(q.min()), float(q.max())]
        res[name] = r
        print(name, {a: b for a, b in r.items() if a not in ('kicks', 'pred_s', 'meas_s')})
        return tm
    thr = (0.01, 0.1); tt = {}
    far = np.where(reg & (grp == 1) & (c > 150))[0]
    cen = np.where(reg & (grp == 0) & (c > 1.0) & (c < 4.0))[0]; cen = np.sort(rng.choice(cen, 24, replace=False))
    if 'V1' in parts:
        # V1. the map's own twin (theta1, 1e-4) on the far regular kicks with the largest c
        idx = np.where(reg & (grp == 1))[0]; idx = idx[np.argsort(-c[idx])][:8]
        pred = np.column_stack([(th - bth[idx]*1e-4)/(c[idx]*1e-8) for th in thr])
        one('V1_far_theta1_1e-4', idx, 'th1', 1e-4, thr, 1.4*pred.max(), pred)
    if 'V2' in parts:
        # V2. far regular kicks, theta1 twin at 1e-3 and at 1e-3/sqrt(10): the time should grow tenfold
        for d0 in (1e-3, 1e-3/math.sqrt(10)):
            pred = np.column_stack([(th - bth[far]*d0)/(c[far]*d0*d0) for th in thr])
            tt[d0] = one(f'V2_far_theta1_{d0:.4g}', far, 'th1', d0, thr, 1.5*pred.max(), pred)
        q = tt[1e-3/math.sqrt(10)][:, 1]/tt[1e-3][:, 1]; q = q[~np.isnan(q)]
        res['V2_time_ratio_thr0.1'] = {'n': int(q.size), 'pct': pct(q), 'expect_second_order': 10.0, 'expect_first_order': math.sqrt(10)}
        print('V2 ratio of parting times, offset smaller by sqrt(10):', res['V2_time_ratio_thr0.1'])
    if 'V3' in parts:
        # V3. centre regular kicks, theta1 twin at 1e-2 and 1e-2/sqrt(10)
        for d0 in (1e-2, 1e-2/math.sqrt(10)):
            pred = np.column_stack([(th - bth[cen]*d0)/(c[cen]*d0*d0) for th in thr])
            tt[d0] = one(f'V3_centre_theta1_{d0:.4g}', cen, 'th1', d0, thr, 1.5*np.nanmax(pred), pred)
        q = tt[1e-2/math.sqrt(10)][:, 1]/tt[1e-2][:, 1]; q = q[~np.isnan(q)]
        res['V3_time_ratio_thr0.1'] = {'n': int(q.size), 'pct': pct(q), 'expect_second_order_no_first_order_part': 10.0}
        print('V3 ratio of parting times, offset smaller by sqrt(10):', res['V3_time_ratio_thr0.1'])
    if 'V4' in parts:
        # V4. momentum twin (p1) at 1e-4 and 1e-5 on regular kicks of both groups: the time should grow tenfold.
        # Only kicks whose predicted time at 1e-5 is below 2500 s and whose bounded part b d0 is below a tenth of the threshold.
        sel = np.r_[cen, far[::3]]
        predb = (0.1/1e-5 - bp[sel])/kp[sel]; sel = sel[(predb < 2500) & (bp[sel]*1e-4 < 0.01)]
        for d0 in (1e-4, 1e-5):
            pred = np.column_stack([(th/d0 - bp[sel])/kp[sel] for th in thr])
            tt[d0] = one(f'V4_p1_{d0:g}', sel, 'p1', d0, thr, 1.5*pred.max(), pred)
        q = tt[1e-5][:, 1]/tt[1e-4][:, 1]; q = q[~np.isnan(q)]
        res['V4_time_ratio_thr0.1'] = {'n': int(q.size), 'pct': pct(q), 'expect_first_order_pct': pct((1e4 - bp[sel])/(1e3 - bp[sel]))}
        print('V4 ratio of parting times, offset smaller by 10:', res['V4_time_ratio_thr0.1'])
    json.dump(res, open(OUT + '/verify.json', 'w'), indent=1)


# ------------------------------------------------------------------------------------------------------------- chaos
def cmd_chaos(units=300.0, n=1000):
    """Random eye kicks with the map's twin at three offsets: how t* moves when the offset shrinks."""
    P = np.load(OUT + '/sample.npz')['eye'][:n]; P1 = P[:, 0].copy(); P2 = P[:, 1].copy()
    nmax = int(math.ceil(units*UNIT/H)); out = {}
    for d0 in (1e-4, 1e-6, 1e-8):
        t0 = time.time(); ts, _ = pairs(offset(P1, P2, 'th1', 0.0), offset(P1, P2, 'th1', d0), H, nmax, THR, nmax + 1, 10.0, True)
        out[d0] = np.where(ts >= 0, ts*H, np.nan); print(f'offset {d0:g}: {time.time()-t0:.0f} s, parted at 0.1 within {units:g} units:', int((ts[:, 1] >= 0).sum()), 'of', n)
    np.savez(OUT + '/chaos.npz', P1=P1, P2=P2, t4=out[1e-4], t6=out[1e-6], t8=out[1e-8], units=units)
    a, b, c = out[1e-4], out[1e-6], out[1e-8]
    ok = ~np.isnan(a[:, 1]) & ~np.isnan(b[:, 1]) & ~np.isnan(c[:, 1]) & ~np.isnan(a[:, 2]) & ~np.isnan(a[:, 0])
    res = {'n': n, 'units': units, 'parted_at_all_three_offsets': int(ok.sum())}
    t = a[ok, 1]; s1 = b[ok, 1] - a[ok, 1]; s2 = c[ok, 1] - b[ok, 1]
    dec = (a[ok, 2] - a[ok, 0])/2                      # time per decade of gap, from the thresholds 0.01 and 1 of the 1e-4 twin
    res['shift_1e-4_to_1e-6_s_pct'] = pct(s1); res['shift_1e-6_to_1e-8_s_pct'] = pct(s2)
    res['ratio_t6_over_t4_pct'] = pct(b[ok, 1]/t); res['ratio_t8_over_t4_pct'] = pct(c[ok, 1]/t)
    res['expect_exponential_from_start'] = {'t6/t4': 5/3, 't8/t4': 7/3}
    res['expect_shear_theta1_twin'] = {'t6/t4': 1e4, 't8/t4': 1e8}; res['expect_shear_momentum_twin'] = {'t6/t4': 1e2, 't8/t4': 1e4}
    res['shift1_over_two_decade_times_pct'] = pct(s1/(2*dec)); res['shift2_over_shift1_pct'] = pct(s2/s1)
    res['shift1_over_two_thirds_tstar_pct'] = pct(s1/(2*t/3))
    lam = math.log(100)/s1
    res['lambda_from_shift_1_per_s_pct'] = pct(lam); res['lambda_from_tstar_1_per_s_pct'] = pct(math.log(1000)/t)
    res['corr_shift1_tstar'] = float(np.corrcoef(s1, t)[0, 1]); res['corr_shift1_two_decades'] = float(np.corrcoef(s1, 2*dec)[0, 1])
    res['negative_shifts'] = [int((s1 < 0).sum()), int((s2 < 0).sum())]
    for k, v in res.items(): print(' ', k, v)
    json.dump(res, open(OUT + '/chaos.json', 'w'), indent=1)


# ------------------------------------------------------------------------------------------------------------- pilot
def cmd_pilot(units, lo, hi):
    """A small E1: the random eye kicks lo..hi with the map's twin (theta1 = 1e-4), watched `units` units, angles wrapped."""
    P = np.load(OUT + '/sample.npz')['eye'][lo:hi]; P1 = P[:, 0].copy(); P2 = P[:, 1].copy()
    nmax = int(math.ceil(units*UNIT/H)); every = 2400          # one record per 1 s
    t0 = time.time(); ts, G = pairs(offset(P1, P2, 'th1', 0.0), offset(P1, P2, 'th1', 1e-4), H, nmax, THR, every, 10.0, True)
    np.savez_compressed(f'{OUT}/pilot_{units:g}_{lo}_{hi}.npz', P1=P1, P2=P2, ts=ts, G=G.astype(np.float32), units=units, rec_dt=every*H)
    print(f'pilot {lo}..{hi}, {units:g} units: {time.time()-t0:.0f} s; not parted at 0.1:', int((ts[:, 1] < 0).sum()), 'of', hi - lo)


def pilot_load():
    import glob
    fs = sorted(glob.glob(OUT + '/pilot_*.npz'), key=lambda f: int(f.split('_')[-2]))
    Z = [np.load(f) for f in fs]
    return (fs, float(Z[0]['units']), float(Z[0]['rec_dt']), np.vstack([z['ts'] for z in Z]), np.vstack([z['G'] for z in Z]),
            np.concatenate([z['P1'] for z in Z]), np.concatenate([z['P2'] for z in Z]))


def cmd_pilottan(lo, hi):
    """For the pilot kicks that have not parted at 0.1 by the end of the watch: the same watch again with a twin at
    theta1 = 1e-7, stopped when its gap has grown 10^4 times. Bounded growth means regular motion (kappa, part A).
    lo, hi count within the list of not-parted kicks."""
    fs, units, dt, ts, G, P1, P2 = pilot_load()
    idx = np.where(ts[:, 1] < 0)[0][lo:hi]
    nmax = int(math.ceil(units*UNIT/H)); every = 2400
    t0 = time.time(); tt, Gt = pairs(offset(P1[idx], P2[idx], 'th1', 0.0), offset(P1[idx], P2[idx], 'th1', 1e-7), H, nmax,
                                     np.array([1e-5, 1e-4, 1e-3]), every, 1e-3, True)
    np.savez_compressed(f'{OUT}/pilottan_{lo}_{hi}.npz', idx=idx, ts=tt, G=Gt.astype(np.float32), rec_dt=every*H)
    print(f'pilottan {lo}..{hi} ({idx.size} kicks): {time.time()-t0:.0f} s; growth 10^4 reached by', int((tt[:, 2] >= 0).sum()))


def cmd_pilotsum():
    import glob
    fs, units, dt, ts, G, P1, P2 = pilot_load()
    n = ts.shape[0]; t = np.where(ts >= 0, ts*H, np.inf)
    res = {'n': n, 'units': units, 'files': [os.path.basename(f) for f in fs]}
    e = np.load(A1_EYE, mmap_mode='r'); a1 = np.array([a1_never(p1, p2, e) for p1, p2 in zip(P1, P2)])
    res['a1_pixel_never'] = int(a1.sum()); res['pilot_never_at_100'] = int((t[:, 1] > 100*UNIT).sum())
    res['a1_never_and_pilot_never_at_100'] = int((a1 & (t[:, 1] > 100*UNIT)).sum())
    print(f'{n} kicks; A1 pixel never: {a1.sum()}; this run not parted at 100 units: {res["pilot_never_at_100"]}; both: {res["a1_never_and_pilot_never_at_100"]}')
    Tg = [10, 30, 100, 300, 1000, 2000, 3000]; Tg = [T for T in Tg if T <= units]
    print(' T units | N at thr 0.01, 0.1, 1 (share not parted; +- is the binomial standard error)')
    res['N'] = {}
    for T in Tg:
        row = [float((t[:, j] > T*UNIT).mean()) for j in range(3)]; se = [math.sqrt(x*(1-x)/n) for x in row]
        res['N'][str(T)] = {'N': row, 'se': se}
        print(f' {T:6g} | ' + '  '.join(f'{x:.4f} +- {s:.4f}' for x, s in zip(row, se)))
    for j, th in enumerate(THR):
        late = np.sort(t[(t[:, j] > 100*UNIT) & np.isfinite(t[:, j]), j])/UNIT
        res[f'late_partings_units_thr{th:g}'] = [float(v) for v in late]
        print(f'thr {th:g}: partings later than 100 units: {late.size}; in (100,300], (300,1000], (1000,{units:g}]:',
              int((late <= 300).sum()), int(((late > 300) & (late <= 1000)).sum()), int((late > 1000).sum()))
    # the 100-unit record of A1's eye carried on with the pilot: N_A1(100) times the pilot's survival from 100 units on
    if os.path.exists(OUT + '/nt.json'):
        nt = json.load(open(OUT + '/nt.json')); n100 = int((t[:, 1] > 100*UNIT).sum()); NA = nt['a1_eye_thr0.1']['100']
        print(' T units | pilot survivors of the', n100, 'not parted at 100 | A1 N(100) x survival | power fit 30-100 | exponential fit 30-100')
        res['carried_on'] = {}
        for T in [T for T in (300, 1000, 3000) if T <= units]:
            k = int((t[:, 1] > T*UNIT).sum()); sv = k/n100; se = math.sqrt(sv*(1 - sv)/n100)
            fp = nt['fits']['pow_30_100']; fe = nt['fits']['exp_30_100']
            pw = fp['c']*T**(-fp['gamma_or_tau']) + fp['Ninf']; ex = fe['c']*math.exp(-T/fe['gamma_or_tau']) + fe['Ninf']
            res['carried_on'][str(T)] = {'survivors': k, 'survival': sv, 'se': se, 'N': NA*sv, 'N_se': NA*se, 'power_fit': pw, 'exp_fit': ex}
            print(f' {T:6g} | {k:4d}  {sv:.4f} +- {se:.4f} | {NA*sv:.4f} +- {NA*se:.4f} | {pw:.4f} | {ex:.4f}')
    # the kicks that have not parted at 0.1 by the end: the largest gap of the map's twin, and the verdict of the 1e-7 twin
    nv = np.where(~np.isfinite(t[:, 1]))[0]; F = G[nv]/1e-4; mx = F.max(1)
    edges = [0, 10, 30, 100, 300, 1000]
    res['not_parted'] = {'n': int(nv.size), 'max_growth_of_1e-4_twin_hist_edges': edges,
                         'max_growth_of_1e-4_twin_hist': [int(((mx >= a) & (mx < b)).sum()) for a, b in zip(edges[:-1], edges[1:])],
                         'crossed_0.01': int(np.isfinite(t[nv, 0]).sum())}
    print('not parted at 0.1 by the end:', res['not_parted'])
    verdict = np.full(n, '', dtype=object); verdict[np.isfinite(t[:, 1])] = 'parted'
    tf = sorted(glob.glob(OUT + '/pilottan_*.npz'), key=lambda f: int(f.split('_')[-2]))
    if tf:
        Zt = [np.load(f) for f in tf]; idx = np.concatenate([z['idx'] for z in Zt]); Gt = np.vstack([z['G'] for z in Zt]); tt = np.vstack([z['ts'] for z in Zt])
        Ft = Gt/1e-7; w = max(1, int(round(16/dt))); Ev = envelope(Ft, w); k5 = max(1, Ev.shape[1]//10)
        mxt = Ft.max(1); late = Ev[:, -k5:].max(1)/Ev[:, :k5].max(1)
        grown = tt[:, 2] >= 0; flat = ~grown & (late < 1.2); small = flat & (mxt < 30); big = flat & (mxt >= 30); rising = ~grown & ~flat
        verdict[idx[grown]] = 'chaotic'; verdict[idx[small]] = 'regular'; verdict[idx[big]] = 'regular, large response'; verdict[idx[rising]] = 'rising'
        se = lambda k: math.sqrt(k/n*(1 - k/n)/n)
        res['tangent'] = {'n': int(idx.size), 'rule': 'F = gap/1e-7; flat: largest F in the last tenth of the watch < 1.2 x largest F in the first tenth',
                          'flat_F<30': int(small.sum()), 'flat_F>=30': int(big.sum()), 'rising': int(rising.sum()), 'grew_1e4': int(grown.sum()),
                          'flat_F<30_maxF_pct': pct(mxt[small]), 'flat_F<30_late_over_early_pct': pct(late[small]),
                          'flat_F>=30_maxF': [float(v) for v in np.sort(mxt[big])], 'flat_F>=30_late_over_early_min_max': [float(late[big].min()), float(late[big].max())] if big.any() else [],
                          'rising_maxF': [float(v) for v in mxt[rising]], 'rising_late_over_early': [float(v) for v in late[rising]],
                          'rising_energy_J': [float(v) for v in kick_energy(P1[idx[rising]], P2[idx[rising]])],
                          'time_to_1e4_units_pct': pct(tt[grown, 2]*H/UNIT),
                          'share_of_all_flat_F<30': [float(small.sum()/n), se(small.sum())], 'share_of_all_flat': [float(flat.sum()/n), se(flat.sum())],
                          'share_of_all_rising': [float(rising.sum()/n), se(rising.sum())]}
        print('twin at 1e-7 on the not-parted kicks:', res['tangent'])
        x01 = np.isfinite(t[idx, 0]); en_i = kick_energy(P1[idx], P2[idx])
        res['crossed_0.01_not_0.1'] = [{'p1': float(P1[i]), 'p2': float(P2[i]), 'energy_J': float(e_), 't001_units': float(t[i, 0]/UNIT), 'verdict': v_,
                                        'maxF_1e-7_twin': float(mf), 'late_over_early': float(lt)}
                                       for i, e_, v_, mf, lt in zip(idx[x01], en_i[x01], verdict[idx[x01]], mxt[x01], late[x01])]
        for r in res['crossed_0.01_not_0.1']: print('   crossed 0.01 but not 0.1:', r)
        # the 1e-4 twin's largest gap, by verdict
        mm = dict(zip(nv, mx))
        for v in ('regular', 'regular, large response', 'rising', 'chaotic'):
            a = np.array([mm[i] for i in idx[[verdict[j] == v for j in idx]]])
            if a.size: res[f'max_growth_1e-4_twin_{v}_pct'] = pct(a); print(f'   largest growth factor of the 1e-4 twin, {v} ({a.size}):', pct(a), 'max', float(a.max()))
    en = kick_energy(P1, P2); res['by_energy'] = []
    print(' kick energy J | kicks | not parted at 100 | at the end | flat F<30 | flat F>=30 | rising | grew 1e4')
    for lo, hi in [(0, 9.8), (9.8, 39.2), (39.2, 80), (80, 160), (160, 400), (400, 2000)]:
        m = (en >= lo) & (en < hi)
        row = [lo, hi, int(m.sum()), int((t[m, 1] > 100*UNIT).sum()), int((~np.isfinite(t[m, 1])).sum())] + [int((verdict[m] == v).sum()) for v in ('regular', 'regular, large response', 'rising', 'chaotic')]
        res['by_energy'].append(row); print(f' {lo:6.1f}-{hi:6.1f} | ' + ' | '.join(f'{v:4d}' for v in row[2:]))
    np.savez(OUT + '/pilotverdict.npz', P1=P1, P2=P2, t=t, verdict=verdict.astype(str))
    json.dump(res, open(OUT + '/pilot.json', 'w'), indent=1)


# ------------------------------------------------------------------------------------------------------------- megno
def cmd_megno(units=300.0):
    """The mean MEGNO <Y> of regular sample kicks for two start directions of the twin: theta1 (the map's twin, no shear at
    first order) and p1 (shear). Definition as quoted in HANDOFF-FABLE.md, E2; no rescaling, so only for regular kicks."""
    k = np.load(OUT + '/kappa.npz'); reg, grp = k['reg'], k['grp']; res = {'units': units}
    nmax = int(math.ceil(units*UNIT/H))
    for g, name in ((0, 'centre'), (1, 'far')):
        idx = np.where(reg & (grp == g))[0][:60]; P1 = k['P1'][idx]; P2 = k['P2'][idx]
        for kind, d0 in (('th1', 1e-7), ('p1', 1e-8)):
            o = megno_pairs(offset(P1, P2, kind, 0.0), offset(P1, P2, kind, d0), H, nmax)
            res[f'{name}_{kind}'] = {'n': int(idx.size), 'offset': d0, 'mean_Y_pct': pct(o[:, 1]), 'Y_end_pct': pct(o[:, 0]), 'largest_gap': float(o[:, 2].max())}
            print(f'{name}, twin {kind} at {d0:g}, {units:g} units:', res[f'{name}_{kind}'])
    json.dump(res, open(OUT + '/megno.json', 'w'), indent=1)

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'nt': cmd_nt()
    elif cmd == 'sample': cmd_sample()
    elif cmd == 'triple': cmd_triple(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), *(sys.argv[6:7]))
    elif cmd == 'growth': cmd_growth(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), *(sys.argv[5:6]))
    elif cmd == 'kappa': cmd_kappa()
    elif cmd == 'verify': cmd_verify(tuple(sys.argv[2:]) or ('V1', 'V2', 'V3', 'V4'))
    elif cmd == 'chaos': cmd_chaos()
    elif cmd == 'pilot': cmd_pilot(float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif cmd == 'pilottan': cmd_pilottan(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == 'pilotsum': cmd_pilotsum()
    elif cmd == 'megno': cmd_megno()
    else: raise SystemExit('unknown command ' + cmd)
