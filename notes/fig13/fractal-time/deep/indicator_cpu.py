# Fig. 13, parting-time fractal: a chaos indicator that needs no gap threshold and no fixed twin distance.
# CPU reference (numba, float64, RK4) for the two forms described in indicator.md:
#   (a) tangent form: the linearised equations integrated with the orbit, tangent vector renormalised every R steps;
#   (b) shadow form:  a second trajectory kept at distance D0, pulled back every R steps.
# Both give the log-growth L(T), the Lyapunov estimate lambda(T) = L/T, the MEGNO Y(T) and its running mean <Y>(T).
#
# Run:  python3 indicator_cpu.py <task> [outdir]
#   tasks: jac    Jacobian against finite differences
#          laws   the update rule on exactly solvable growth laws
#          speed  cost of orbit, orbit + shadow, orbit + tangent
#          kicks  the regular 2 J kick at 0 deg and the wild 25 J kick at 70 deg (series + PNG)
#          line   the 3,072 kicks of cut_z4_h1.npz: lambda(300 units) against t*
#          sample 2,048 kicks at pixel centres of the CPU eye: verdicts at 10 ... 1000 units
#          all    everything above in that order
import numpy as np, numba as nb, math, sys, os, time, json

# ------------------------------------------------------------------ parameters (all tunable)
M_ROD, L_ROD, G_ACC = 1.0, 1.0, 9.8                  # kg, m, m/s^2: two equal uniform rods
A = 4.0/3.0*M_ROD*L_ROD**2                           # kg m^2
B = 1.0/3.0*M_ROD*L_ROD**2
C = 1.0/2.0*M_ROD*L_ROD**2
U1 = 1.5*M_ROD*G_ACC*L_ROD                           # J  (14.7)
U2 = 0.5*M_ROD*G_ACC*L_ROD                           # J  (4.9)
H = 0.05/120                                         # s, RK4 step of the map
UNIT = math.sqrt(L_ROD/G_ACC)                        # s, natural unit 0.319438 s
R_RENORM = 120                                       # steps between renormalisations: 120*H = 0.05 s
D0_SHADOW = 1e-8                                     # distance at which the shadow is kept
TWIN_OFFSET, THRESHOLD = 1e-4, 0.1                   # the map's twin (only used to cross-check t*)
CHECK_UNITS = (10.0, 30.0, 100.0, 300.0, 1000.0)     # checkpoints in natural units
LEVELS = (1e3, 1e5, 1e7)                             # growth factors whose first passage is stored
NTHREADS = 3
SCRATCH = '/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad/deep'
OUT = os.path.join(SCRATCH, 'indicator')
LINE_FILE = os.path.join(SCRATCH, 'cut_z4_h1.npz')
EYE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cpu-run-2dec', 'data', 'eye_tstar_s.npz')

# ------------------------------------------------------------------ right-hand side and its Jacobian
@nb.njit(inline='always')
def deriv(a, b, p, q):
    """f(x) for x = (theta1, theta2, p1, p2). 4 trig calls."""
    d = a - b; c = math.cos(d); s = math.sin(d); inv = 1.0/(A*B - C*C*c*c)
    w1 = (B*p - C*c*q)*inv; w2 = (A*q - C*c*p)*inv; e = C*w1*w2*s
    return w1, w2, -e - U1*math.sin(a), e - U2*math.sin(b)

@nb.njit(inline='always')
def deriv_tan(a, b, p, q, va, vb, vp, vq):
    """f(x) and J(x) v together. 6 trig calls: the 4 of f plus cos(a), cos(b)."""
    d = a - b; c = math.cos(d); s = math.sin(d); inv = 1.0/(A*B - C*C*c*c)
    w1 = (B*p - C*c*q)*inv; w2 = (A*q - C*c*p)*inv; e = C*w1*w2*s
    Dp = 2.0*C*C*c*s                                  # d(det)/d(delta)
    w1d = (C*s*q - w1*Dp)*inv                         # d w1 / d delta
    w2d = (C*s*p - w2*Dp)*inv                         # d w2 / d delta
    ed = C*((w1d*w2 + w1*w2d)*s + w1*w2*c)            # d e  / d delta
    vd = va - vb
    s2 = ed*vd + w1d*vp + w2d*vq                      # de/dp1 = w1d, de/dp2 = w2d (Hessian symmetry)
    return (w1, w2, -e - U1*math.sin(a), e - U2*math.sin(b),
            w1d*vd + (B*vp - C*c*vq)*inv, w2d*vd + (A*vq - C*c*vp)*inv,
            -s2 - U1*math.cos(a)*va, s2 - U2*math.cos(b)*vb)

@nb.njit
def jacobian(a, b, p, q):
    """The 4 x 4 matrix J, column by column, from deriv_tan (used only by the finite-difference check)."""
    J = np.zeros((4, 4))
    for k in range(4):
        v = np.zeros(4); v[k] = 1.0
        r = deriv_tan(a, b, p, q, v[0], v[1], v[2], v[3])
        J[0, k] = r[4]; J[1, k] = r[5]; J[2, k] = r[6]; J[3, k] = r[7]
    return J

@nb.njit
def fvec(x):
    r = deriv(x[0], x[1], x[2], x[3]); return np.array([r[0], r[1], r[2], r[3]])

@nb.njit(inline='always')
def rk4(a, b, p, q, h):
    k1a, k1b, k1p, k1q = deriv(a, b, p, q)
    k2a, k2b, k2p, k2q = deriv(a + .5*h*k1a, b + .5*h*k1b, p + .5*h*k1p, q + .5*h*k1q)
    k3a, k3b, k3p, k3q = deriv(a + .5*h*k2a, b + .5*h*k2b, p + .5*h*k2p, q + .5*h*k2q)
    k4a, k4b, k4p, k4q = deriv(a + h*k3a, b + h*k3b, p + h*k3p, q + h*k3q)
    return (a + h/6*(k1a + 2*k2a + 2*k3a + k4a), b + h/6*(k1b + 2*k2b + 2*k3b + k4b),
            p + h/6*(k1p + 2*k2p + 2*k3p + k4p), q + h/6*(k1q + 2*k2q + 2*k3q + k4q))

@nb.njit(inline='always')
def rk4_tan(a, b, p, q, va, vb, vp, vq, h):
    """One RK4 step of the orbit and of the tangent vector. The tangent part is the exact derivative of the RK4 map."""
    k1 = deriv_tan(a, b, p, q, va, vb, vp, vq)
    hh = .5*h
    k2 = deriv_tan(a + hh*k1[0], b + hh*k1[1], p + hh*k1[2], q + hh*k1[3],
                   va + hh*k1[4], vb + hh*k1[5], vp + hh*k1[6], vq + hh*k1[7])
    k3 = deriv_tan(a + hh*k2[0], b + hh*k2[1], p + hh*k2[2], q + hh*k2[3],
                   va + hh*k2[4], vb + hh*k2[5], vp + hh*k2[6], vq + hh*k2[7])
    k4 = deriv_tan(a + h*k3[0], b + h*k3[1], p + h*k3[2], q + h*k3[3],
                   va + h*k3[4], vb + h*k3[5], vp + h*k3[6], vq + h*k3[7])
    w = h/6
    return (a + w*(k1[0] + 2*k2[0] + 2*k3[0] + k4[0]), b + w*(k1[1] + 2*k2[1] + 2*k3[1] + k4[1]),
            p + w*(k1[2] + 2*k2[2] + 2*k3[2] + k4[2]), q + w*(k1[3] + 2*k2[3] + 2*k3[3] + k4[3]),
            va + w*(k1[4] + 2*k2[4] + 2*k3[4] + k4[4]), vb + w*(k1[5] + 2*k2[5] + 2*k3[5] + k4[5]),
            vp + w*(k1[6] + 2*k2[6] + 2*k3[6] + k4[6]), vq + w*(k1[7] + 2*k2[7] + 2*k3[7] + k4[7]))

@nb.njit(inline='always')
def energy(a, b, p, q):
    c = math.cos(a - b)
    return (B*p*p - 2*C*c*p*q + A*q*q)/(2*(A*B - C*C*c*c)) - U1*math.cos(a) - U2*math.cos(b)

# ------------------------------------------------------------------ the update rule (the part a GPU thread carries)
@nb.njit(inline='always')
def megno_update(j, g, Lsum, W, Msum, Yprev):
    """Sample j (1, 2, ...) has just ended; g = ln(growth of the gap during it).
    Lsum = ln(delta_j/delta_0);  W = sum (i - 1/2) g_i;  Y_j = 2 W / j;  Msum = sum of trapezoids of Y;  <Y>_j = Msum / j.
    Returns Lsum, W, Msum, Y_j."""
    Lsum += g
    W += (j - 0.5)*g
    Y = 2.0*W/j
    Msum += 0.5*(Yprev + Y)
    return Lsum, W, Msum, Y

@nb.njit
def series_from_growth(g):
    """The rule applied to a given list of log-growths; returns L, Y, <Y> after each sample."""
    n = g.size; Ls = np.zeros(n); Ys = np.zeros(n); Ms = np.zeros(n)
    Lsum = 0.0; W = 0.0; Msum = 0.0; Y = 0.0
    for j in range(1, n + 1):
        Lsum, W, Msum, Y = megno_update(j, g[j-1], Lsum, W, Msum, Y)
        Ls[j-1] = Lsum; Ys[j-1] = Y; Ms[j-1] = Msum/j
    return Ls, Ys, Ms

# ------------------------------------------------------------------ one kick, full series (tangent and shadow on the same orbit)
@nb.njit
def kick_series(p1, p2, h, nsamp, R, d0):
    """Returns per sample (every R steps): t, [L, Y, <Y>] tangent, [L, Y, <Y>] shadow, energy, max(|theta1|, |theta2|)."""
    out = np.zeros((nsamp, 9))
    a, b, p, q = 0.0, 0.0, p1, p2
    va, vb, vp, vq = 1.0, 0.0, 0.0, 0.0
    a2, b2, p2s, q2 = d0, 0.0, p1, p2
    Lt = Wt = Mt = Yt = 0.0; Ls = Ws = Ms = Ys = 0.0
    for j in range(1, nsamp + 1):
        for k in range(R):
            a2, b2, p2s, q2 = rk4(a2, b2, p2s, q2, h)
            a, b, p, q, va, vb, vp, vq = rk4_tan(a, b, p, q, va, vb, vp, vq, h)
        r = math.sqrt(va*va + vb*vb + vp*vp + vq*vq)
        Lt, Wt, Mt, Yt = megno_update(j, math.log(r), Lt, Wt, Mt, Yt)
        va /= r; vb /= r; vp /= r; vq /= r
        da = a2 - a; db = b2 - b; dp = p2s - p; dq = q2 - q
        r = math.sqrt(da*da + db*db + dp*dp + dq*dq)
        Ls, Ws, Ms, Ys = megno_update(j, math.log(r/d0), Ls, Ws, Ms, Ys)
        f = d0/r; a2 = a + da*f; b2 = b + db*f; p2s = p + dp*f; q2 = q + dq*f
        out[j-1, 0] = j*R*h
        out[j-1, 1] = Lt; out[j-1, 2] = Yt; out[j-1, 3] = Mt/j
        out[j-1, 4] = Ls; out[j-1, 5] = Ys; out[j-1, 6] = Ms/j
        out[j-1, 7] = energy(a, b, p, q); out[j-1, 8] = max(abs(a), abs(b))
    return out

# ------------------------------------------------------------------ many kicks, values at checkpoints only
@nb.njit(parallel=True)
def run_many(P1, P2, h, R, jcheck, d0, levels, do_shadow, do_twin, twin_off, thr):
    """For every kick: at each checkpoint sample jcheck[c] the triple (L, Y, <Y>) of the tangent form and, if asked, of the
    shadow form; the first step at which the tangent growth exp(L) reaches each level; the twin's parting step (if asked);
    the largest |angle| reached."""
    n = P1.size; nc = jcheck.size; nl = levels.size; jmax = jcheck[nc-1]
    T = np.zeros((n, nc, 3)); S = np.zeros((n, nc, 3))
    FP = -np.ones((n, nl), np.int64); TS = -np.ones(n, np.int64); AMAX = np.zeros(n)
    for i in nb.prange(n):
        a, b, p, q = 0.0, 0.0, P1[i], P2[i]
        va, vb, vp, vq = 1.0, 0.0, 0.0, 0.0
        a2, b2, p2s, q2 = d0, 0.0, P1[i], P2[i]
        a3, b3, p3, q3 = twin_off, 0.0, P1[i], P2[i]
        Lt = Wt = Mt = Yt = 0.0; Ls = Ws = Ms = Ys = 0.0
        c = 0; lv = 0; amax = 0.0; twin_on = do_twin
        lim2 = levels[0]*levels[0]                       # |v|^2 at which the next level is reached (v has norm 1 after a renormalisation)
        for j in range(1, jmax + 1):
            for k in range(R):
                a, b, p, q, va, vb, vp, vq = rk4_tan(a, b, p, q, va, vb, vp, vq, h)
                if lv < nl:
                    r2 = va*va + vb*vb + vp*vp + vq*vq
                    while lv < nl and r2 >= lim2:
                        FP[i, lv] = (j - 1)*R + k + 1; lv += 1
                        if lv < nl: lim2 = (levels[lv]*math.exp(-Lt))**2
                if do_shadow:
                    a2, b2, p2s, q2 = rk4(a2, b2, p2s, q2, h)
                if twin_on:
                    a3, b3, p3, q3 = rk4(a3, b3, p3, q3, h)
                    if (a3-a)**2 + (b3-b)**2 + (p3-p)**2 + (q3-q)**2 >= thr*thr:
                        TS[i] = (j - 1)*R + k + 1; twin_on = False
            r = math.sqrt(va*va + vb*vb + vp*vp + vq*vq)
            Lt, Wt, Mt, Yt = megno_update(j, math.log(r), Lt, Wt, Mt, Yt)
            va /= r; vb /= r; vp /= r; vq /= r
            if lv < nl: lim2 = (levels[lv]*math.exp(-Lt))**2
            if do_shadow:
                da = a2 - a; db = b2 - b; dp = p2s - p; dq = q2 - q
                r = math.sqrt(da*da + db*db + dp*dp + dq*dq)
                Ls, Ws, Ms, Ys = megno_update(j, math.log(r/d0), Ls, Ws, Ms, Ys)
                f = d0/r; a2 = a + da*f; b2 = b + db*f; p2s = p + dp*f; q2 = q + dq*f
            amax = max(amax, abs(a), abs(b))
            if j == jcheck[c]:
                T[i, c, 0] = Lt; T[i, c, 1] = Yt; T[i, c, 2] = Mt/j
                S[i, c, 0] = Ls; S[i, c, 1] = Ys; S[i, c, 2] = Ms/j
                c += 1
        AMAX[i] = amax
    return T, S, FP, TS, AMAX

@nb.njit(parallel=True)
def run_cost(P1, P2, h, nsteps, mode):
    """Timing only. mode 0: orbit; 1: orbit + second trajectory; 2: orbit + tangent vector."""
    n = P1.size; acc = np.zeros(n)
    for i in nb.prange(n):
        a, b, p, q = 0.0, 0.0, P1[i], P2[i]; a2, b2, p2s, q2 = 1e-8, 0.0, P1[i], P2[i]; va, vb, vp, vq = 1.0, 0.0, 0.0, 0.0
        for k in range(nsteps):
            if mode == 2:
                a, b, p, q, va, vb, vp, vq = rk4_tan(a, b, p, q, va, vb, vp, vq, h)
                if k % 120 == 119:
                    r = math.sqrt(va*va + vb*vb + vp*vp + vq*vq); va /= r; vb /= r; vp /= r; vq /= r
            else:
                a, b, p, q = rk4(a, b, p, q, h)
                if mode == 1: a2, b2, p2s, q2 = rk4(a2, b2, p2s, q2, h)
        acc[i] = a + a2 + va
    return acc

# ------------------------------------------------------------------ helpers
def kick_energy(p1, p2):
    """Energy the kick gives at rest position (theta = 0): K = (B p1^2 - 2 C p1 p2 + A p2^2)/(2 (A B - C^2))."""
    return (B*p1*p1 - 2*C*p1*p2 + A*p2*p2)/(2*(A*B - C*C))

def kick(E, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg)); r = math.sqrt(E/kick_energy(c, s)); return r*c, r*s

def checkpoints(units=CHECK_UNITS, h=H, R=R_RENORM):
    j = np.array([int(round(u*UNIT/(R*h))) for u in units], np.int64); return j, j*R*h

def li2(z):
    from scipy.special import spence
    return spence(1.0 - z)

def save(name, obj):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), 'w') as f: json.dump(obj, f, indent=1)

# ------------------------------------------------------------------ tasks
def task_jac():
    """Analytic Jacobian against a 4th-order central difference, at 2,000 random states."""
    rng = np.random.default_rng(1); worst = 0.0; worst_el = 0.0; hs = 1e-3
    for it in range(2000):
        x = np.array([rng.uniform(-50, 50), rng.uniform(-50, 50), rng.uniform(-15, 15), rng.uniform(-15, 15)])
        J = jacobian(*x); F = np.zeros((4, 4))
        for k in range(4):
            e = np.zeros(4); e[k] = hs
            F[:, k] = (-fvec(x + 2*e) + 8*fvec(x + e) - 8*fvec(x - e) + fvec(x - 2*e))/(12*hs)
        scale = np.abs(J).max()
        worst = max(worst, np.abs(F - J).max()/scale)
        big = np.abs(J) > 1e-3*scale
        worst_el = max(worst_el, (np.abs(F - J)[big]/np.abs(J)[big]).max())
    # Hamiltonian structure: Omega^T J must be symmetric
    Om = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0.]])
    S = Om.T @ J
    res = dict(states=2000, fd_step=hs, worst_error_over_largest_element=worst, worst_elementwise_relative_error=worst_el,
               hessian_asymmetry_last_state=float(np.abs(S - S.T).max()))
    print('jac', res); save('jac.json', res); return res

def task_laws():
    """The update rule on growth laws with known Y and <Y>."""
    res = {}
    for tau, name in ((H, 'every step (h)'), (R_RENORM*H, 'every 120 steps (0.05 s)')):
        n = int(round(300*UNIT/tau)); t = tau*np.arange(0, n + 1); T = t[-1]
        # (1) delta = exp(lam t): Y = lam T, <Y> = lam T / 2
        lam = 0.7; L, Y, Ym = series_from_growth(np.diff(lam*t))
        r1 = dict(Y=Y[-1], Y_exact=lam*T, Ymean=Ym[-1], Ymean_exact=lam*T/2)
        # (2) delta = 1 + s t: Y = 2 - 2 ln(1 + sT)/(sT), <Y> = 2 + 2 Li2(-sT)/(sT)
        r2 = {}
        for s in (0.1, 3.0, 1000.0):
            L, Y, Ym = series_from_growth(np.diff(np.log1p(s*t)))
            r2[str(s)] = dict(Y=Y[-1], Y_exact=2 - 2*math.log1p(s*T)/(s*T), Ymean=Ym[-1], Ymean_exact=2 + 2*float(li2(-s*T))/(s*T))
        # (3) delta proportional to t (from the first sample on): Y -> 2, <Y> -> 2
        g = np.zeros(n); g[1:] = np.diff(np.log(t[1:])); L, Y, Ym = series_from_growth(g)
        r3 = dict(Y=Y[-1], Ymean=Ym[-1], note='delta = t for t >= tau; exact limit 2 for both; approach as ln(T/tau)/(T/tau)')
        # (4) delta = t^2: <Y> -> 4 ; (5) the paper's two-rate example: Y = (a1 + 3 a2) T / 4
        g = np.zeros(n); g[1:] = np.diff(2*np.log(t[1:])); L, Y4, Ym4 = series_from_growth(g)
        a1, a2 = 0.2, 1.0; rate = np.where(t[1:] <= T/2 + 1e-12, a1, a2); L, Y5, Ym5 = series_from_growth(rate*tau)
        res[name] = dict(samples=n, T_s=T, exponential=r1, linear_1_plus_st=r2, linear_t=r3,
                         quadratic=dict(Y=Y4[-1], Ymean=Ym4[-1], exact_limit=4.0),
                         two_rates=dict(Y=Y5[-1], Y_exact=(a1 + 3*a2)*T/4, lam=L[-1]/T, lam_exact=(a1 + a2)/2))
    print(json.dumps(res, indent=1)); save('laws.json', res); return res

def task_speed():
    nb.set_num_threads(1); P1 = np.full(8, 3.0) + 0.01*np.arange(8); P2 = np.full(8, 2.0); n = 200000
    run_cost(P1, P2, H, 10, 0); run_cost(P1, P2, H, 10, 1); run_cost(P1, P2, H, 10, 2); res = {}
    for mode, name in ((0, 'orbit'), (1, 'orbit+second trajectory'), (2, 'orbit+tangent')):
        best = 1e9
        for rep in range(3):
            t = time.time(); run_cost(P1, P2, H, n, mode); best = min(best, time.time() - t)
        res[name] = best/(8*n)*1e9
    res['unit'] = 'ns per step, one core, best of 3'
    res['tangent_cost_in_trajectories'] = (res['orbit+tangent'] - res['orbit'])/(res['orbit+second trajectory'] - res['orbit'])
    nb.set_num_threads(NTHREADS); print('speed', res); save('speed.json', res); return res

def task_kicks(units=1000.0):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    eye = np.load(EYE_FILE); ts = eye['tstar_s']; res = {}
    kicks = {'regular_2J_0deg': kick(2.0, 0.0), 'wild_25J_70deg': kick(25.0, 70.0)}
    nsamp = int(round(units*UNIT/(R_RENORM*H)))
    fig, ax = plt.subplots(2, 2, figsize=(12, 7.5), dpi=130)
    for col, (name, (p1, p2)) in enumerate(kicks.items()):
        i = int(math.floor((p1/28.8 + .5)*480)); jrow = int(math.floor((.5 - p2/16.2)*270))
        # twin parting time of this exact kick, as the map defines it
        Tt, St, FP, TS, AM = run_many(np.array([p1]), np.array([p2]), H, R_RENORM, np.array([int(round(100*UNIT/(R_RENORM*H)))]),
                                      D0_SHADOW, np.array(LEVELS), False, True, TWIN_OFFSET, THRESHOLD)
        o = kick_series(p1, p2, H, nsamp, R_RENORM, D0_SHADOW)
        o1 = kick_series(p1, p2, H, min(nsamp*R_RENORM, int(round(100*UNIT/H))), 1, D0_SHADOW)     # sampled every step, 100 units
        t = o[:, 0]; n100 = int(round(100*UNIT/(R_RENORM*H)))
        r = dict(p1=p1, p2=p2, kick_energy_J=kick_energy(p1, p2), eye_pixel=[i, jrow], eye_tstar_s=float(ts[jrow, i]),
                 twin_tstar_s_100units=float(TS[0]*H) if TS[0] >= 0 else -1.0,
                 first_passage_s={str(l): (float(FP[0, k]*H) if FP[0, k] >= 0 else -1.0) for k, l in enumerate(LEVELS)},
                 energy_drift_J=float(np.abs(o[:, 7] - o[0, 7]).max()), max_angle_rad=float(o[:, 8].max()), checkpoints={})
        for u in CHECK_UNITS:
            j = int(round(u*UNIT/(R_RENORM*H)))
            if j <= nsamp:
                r['checkpoints'][str(u)] = dict(t_s=float(t[j-1]),
                    tangent=dict(lam_per_s=float(o[j-1, 1]/t[j-1]), Y=float(o[j-1, 2]), Ymean=float(o[j-1, 3])),
                    shadow=dict(lam_per_s=float(o[j-1, 4]/t[j-1]), Y=float(o[j-1, 5]), Ymean=float(o[j-1, 6])))
        # quadrature: sampled every 120 steps against every step, at 100 units
        j1 = o1.shape[0]
        r['R120_minus_R1_at_100units'] = dict(L=float(o[n100-1, 1] - o1[n100*R_RENORM-1, 1]), Y=float(o[n100-1, 2] - o1[n100*R_RENORM-1, 2]),
                                              Ymean=float(o[n100-1, 3] - o1[n100*R_RENORM-1, 3]),
                                              shadow_Y=float(o[n100-1, 5] - o1[n100*R_RENORM-1, 5]))
        r['shadow_minus_tangent_max'] = dict(L=float(np.abs(o[:, 4] - o[:, 1]).max()), Ymean=float(np.abs(o[:, 6] - o[:, 3]).max()),
                                             L_first_100units=float(np.abs(o[:n100, 4] - o[:n100, 1]).max()))
        res[name] = r
        np.save(os.path.join(OUT, f'series_{name}.npy'), o.astype(np.float64))
        a0, a1 = ax[0, col], ax[1, col]
        a0.plot(t, o[:, 3], color='#1f4e79', lw=1.8, label='<Y>, tangent form'); a0.plot(t, o[:, 6], color='#c8502a', lw=1.0, ls='--', label='<Y>, shadow form (1e-8)')
        a0.plot(t, o[:, 2], color='#1f4e79', lw=0.5, alpha=0.35, label='Y, tangent form')
        a0.set_xscale('log'); a0.set_ylabel('MEGNO'); a0.grid(alpha=.25)
        if col == 0: a0.axhline(2, color='k', lw=.6, ls=':'); a0.set_ylim(-0.5, 3.5)
        else: a0.set_yscale('log'); a0.plot(t, 0.5*o[-1, 1]/t[-1]*t, color='k', lw=.6, ls=':', label='lambda(T) t / 2')
        a0.set_title(f'{name}:  p1 = {p1:.4f}, p2 = {p2:.4f} kg m^2/s'); a0.legend(fontsize=8)
        a1.plot(t, o[:, 1]/t, color='#1f4e79', lw=1.8, label='lambda(t) = L/t, tangent form'); a1.plot(t, o[:, 4]/t, color='#c8502a', lw=1.0, ls='--', label='lambda(t), shadow form')
        a1.plot(t, 2*o[:, 3]/t, color='#3a7d44', lw=1.0, label='2 <Y>/t')
        a1.plot(t, np.log(t/t[0])/t, color='k', lw=.6, ls=':', label='ln(t/0.05 s)/t  (linear growth)')
        a1.set_xscale('log'); a1.set_yscale('log'); a1.set_xlabel('time t (s)'); a1.set_ylabel('1/s'); a1.grid(alpha=.25); a1.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, 'kicks_megno_lambda.png')); plt.close(fig)
    print(json.dumps(res, indent=1)); save('kicks.json', res); return res

def fit_line(x, y, nboot=2000, seed=3):
    """y = a + b x by least squares; standard errors from the residuals and from a bootstrap over kicks."""
    X = np.vstack([np.ones_like(x), x]).T; coef, *_ = np.linalg.lstsq(X, y, rcond=None); res = y - X @ coef
    cov = np.linalg.inv(X.T @ X)*res.var(ddof=2); rng = np.random.default_rng(seed); bs = np.zeros((nboot, 2))
    for k in range(nboot):
        idx = rng.integers(0, x.size, x.size); bs[k], *_ = np.linalg.lstsq(X[idx], y[idx], rcond=None)
    return dict(a=float(coef[0]), b=float(coef[1]), a_se=float(math.sqrt(cov[0, 0])), b_se=float(math.sqrt(cov[1, 1])),
                a_boot_se=float(bs[:, 0].std()), b_boot_se=float(bs[:, 1].std()), rms_residual=float(res.std(ddof=2)),
                r=float(np.corrcoef(x, y)[0, 1]), n=int(x.size))

def task_line():
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    d = np.load(LINE_FILE); P1, P2, ts = d['P1'], d['P2'], d['tstar_s']; jc, tc = checkpoints((10.0, 30.0, 100.0, 300.0))
    t0 = time.time(); T, S, FP, TS, AM = run_many(P1, P2, H, R_RENORM, jc, D0_SHADOW, np.array(LEVELS), True, False, TWIN_OFFSET, THRESHOLD)
    wall = time.time() - t0; np.savez(os.path.join(OUT, 'line.npz'), P1=P1, P2=P2, tstar_s=ts, T=T, S=S, FP=FP, AMAX=AM, t_check=tc)
    lam_t = T[:, 3, 0]/tc[3]; lam_s = S[:, 3, 0]/tc[3]; lam_y = 2*T[:, 3, 2]/tc[3]; K = math.log(THRESHOLD/TWIN_OFFSET)
    fp = FP[:, 0]*H
    res = dict(kicks=int(P1.size), wall_s=wall, t_check_s=tc.tolist(), ln_ratio=K,
               tstar_s=dict(min=float(ts.min()), median=float(np.median(ts)), max=float(ts.max())),
               lam300_tangent=dict(min=float(lam_t.min()), median=float(np.median(lam_t)), max=float(lam_t.max())),
               Ymean300_tangent=dict(min=float(T[:, 3, 2].min()), median=float(np.median(T[:, 3, 2])), max=float(T[:, 3, 2].max())),
               Ymean_by_checkpoint={str(u): dict(min=float(T[:, c, 2].min()), q05=float(np.quantile(T[:, c, 2], .05)), median=float(np.median(T[:, c, 2])),
                                                 max=float(T[:, c, 2].max())) for c, u in enumerate((10, 30, 100, 300))},
               shadow_vs_tangent=dict(lam300_abs_diff_max=float(np.abs(lam_s - lam_t).max()), lam300_abs_diff_median=float(np.median(np.abs(lam_s - lam_t))),
                                      lam300_rel_diff_median=float(np.median(np.abs(lam_s - lam_t)/lam_t)),
                                      lam10_abs_diff_max=float(np.abs(S[:, 0, 0] - T[:, 0, 0]).max()/tc[0]),
                                      Ymean300_abs_diff_median=float(np.median(np.abs(S[:, 3, 2] - T[:, 3, 2]))),
                                      Ymean300_abs_diff_max=float(np.abs(S[:, 3, 2] - T[:, 3, 2]).max())),
               max_angle_rad=float(AM.max()),
               first_passage_1e3_vs_twin=dict(all_found=bool((FP[:, 0] >= 0).all()), diff_s_median=float(np.median(fp - ts)),
                                              diff_s_abs_max=float(np.abs(fp - ts).max()), share_within_1_step=float((np.abs(fp - ts) <= 1.5*H).mean()),
                                              share_within_0p05_s=float((np.abs(fp - ts) <= 0.05).mean())),
               fit_tstar_vs_K_over_lam300_tangent=fit_line(K/lam_t, ts), fit_tstar_vs_K_over_lam300_shadow=fit_line(K/lam_s, ts),
               fit_tstar_vs_K_over_2Ymean_over_T=fit_line(K/lam_y, ts))
    # the same relation with the growth rate measured up to the parting itself: lambda* = L(t*)/t* is ln(1000)/t* if the twin is linear
    fig, ax = plt.subplots(1, 2, figsize=(12, 5), dpi=130)
    x = K/lam_t; f = res['fit_tstar_vs_K_over_lam300_tangent']
    ax[0].scatter(x, ts, s=3, color='#1f4e79', alpha=.5); xx = np.linspace(x.min(), x.max(), 10)
    ax[0].plot(xx, f['a'] + f['b']*xx, color='#c8502a', lw=1.5, label=f"t* = {f['a']:.1f} + {f['b']:.2f} x   (r = {f['r']:.2f})")
    ax[0].plot(xx, xx, color='k', lw=.6, ls=':', label='t* = x')
    ax[0].set_xlabel('x = 6.908 / lambda(T = 300 units)  (s), tangent form'); ax[0].set_ylabel('t* of the twin (s)'); ax[0].legend(); ax[0].grid(alpha=.25)
    ax[1].scatter(ts, fp - ts, s=3, color='#1f4e79', alpha=.5); ax[1].set_xlabel('t* of the twin (s)')
    ax[1].set_ylabel('first time tangent growth = 1000, minus t* (s)'); ax[1].grid(alpha=.25)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, 'line_tstar_vs_lambda.png')); plt.close(fig)
    print(json.dumps(res, indent=1)); save('line.json', res); return res

def task_sample(n=2048, seed=7):
    """Kicks at random pixel centres of the CPU eye (480 x 270, 28.8 x 16.2 kg m^2/s): tangent form to 1000 units."""
    eye = np.load(EYE_FILE); ts = eye['tstar_s']; rng = np.random.default_rng(seed)
    ii = rng.integers(0, 480, n); jj = rng.integers(0, 270, n)
    P1 = ((ii + .5)/480 - .5)*28.8; P2 = (.5 - (jj + .5)/270)*16.2; jc, tc = checkpoints()
    t0 = time.time(); T, S, FP, TS, AM = run_many(P1, P2, H, R_RENORM, jc, D0_SHADOW, np.array(LEVELS), False, False, TWIN_OFFSET, THRESHOLD)
    wall = time.time() - t0
    np.savez(os.path.join(OUT, 'sample.npz'), P1=P1, P2=P2, eye_tstar_s=ts[jj, ii], T=T, FP=FP, AMAX=AM, t_check=tc)
    print('sample', n, 'kicks', f'{wall:.0f} s'); return wall

if __name__ == '__main__':
    task = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if len(sys.argv) > 2: OUT = sys.argv[2]
    os.makedirs(OUT, exist_ok=True); nb.set_num_threads(NTHREADS)
    todo = ['jac', 'laws', 'speed', 'kicks', 'line', 'sample'] if task == 'all' else [task]
    for name in todo: globals()['task_' + name]()
