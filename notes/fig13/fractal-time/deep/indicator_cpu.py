# Fig. 13, parting-time fractal: a chaos indicator that needs no gap threshold and no fixed twin distance.
# CPU reference (numba, float64, RK4) for the two forms derived in indicator.md:
#   (a) tangent form: the linearised equations integrated with the orbit, tangent vector renormalised every R steps;
#   (b) shadow form:  a second trajectory kept at distance D0, pulled back every R steps.
# Both give the log-growth L(T), the Lyapunov estimate lambda(T) = L/T, the MEGNO Y(T) and its running mean <Y>(T).
# Two tangent vectors are carried at once (they share the Jacobian): v starts along theta1 (the map's twin direction),
# u starts along p1. The note explains why the two give different limits for regular kicks (0 and 2).
#
# Run:  python3 indicator_cpu.py <task> [args]
#   jac        Jacobian against finite differences and against the complex-step derivative
#   laws       the update rule on exactly solvable growth laws
#   speed      cost per step of: orbit, orbit + second trajectory, orbit + one tangent, orbit + two tangents
#   kicks      the regular 2 J kick at 0 deg and the wild 25 J kick at 70 deg (series, JSON, PNG)
#   line       the 3,072 kicks of cut_z4_h1.npz: lambda(300 units) against t*
#   sample B   batch B (0 or 1) of 1,024 kicks at pixel centres of the CPU eye, both tangents, to 1000 units
#   shadowset  512 of the sample kicks again with the shadow form, to 1000 units
#   long       the borderline kicks of the sample and 192 others, to 3000 units (the reference verdict)
#   shadow     the cancellation test: one spinning regular kick, shadow variants against the tangent form
#   classify   the rule, its error rates, the comparison of the two forms on the sample (JSON, PNG)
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
V0 = (1.0, 0.0, 0.0, 0.0)                            # first tangent vector: along theta1
U0 = (0.0, 0.0, 1.0, 0.0)                            # second tangent vector: along p1
CUT_V, CUT_U = 1.0, 4.0                              # rule: chaotic if <Y> of v > CUT_V (or <Y> of u > CUT_U)
NTHREADS = 3
SCRATCH = '/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad/deep'
OUT = os.path.join(SCRATCH, 'indicator')
LINE_FILE = os.path.join(SCRATCH, 'cut_z4_h1.npz')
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
EYE_FILE = _r2_eye(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cpu-run-2dec', 'data', 'eye_tstar_s.npz'))
EYE_W, EYE_H, EYE_NX, EYE_NY = 28.8, 16.2, 480, 270  # the CPU eye: window in kg m^2/s and its grid
BLUE, ORANGE, AQUA, INK, GREY = '#257de0', '#f47230', '#00b894', '#191919', '#8a8a8a'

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

@nb.njit(inline='always')
def deriv_tan2(a, b, p, q, va, vb, vp, vq, ua, ub, up, uq):
    """f(x), J(x) v and J(x) u. Still 6 trig calls: the second vector costs arithmetic only."""
    d = a - b; c = math.cos(d); s = math.sin(d); inv = 1.0/(A*B - C*C*c*c)
    w1 = (B*p - C*c*q)*inv; w2 = (A*q - C*c*p)*inv; e = C*w1*w2*s
    Dp = 2.0*C*C*c*s
    w1d = (C*s*q - w1*Dp)*inv; w2d = (C*s*p - w2*Dp)*inv
    ed = C*((w1d*w2 + w1*w2d)*s + w1*w2*c)
    m11 = B*inv; m12 = -C*c*inv; m22 = A*inv; ca = U1*math.cos(a); cb = U2*math.cos(b)
    vd = va - vb; sv = ed*vd + w1d*vp + w2d*vq
    ud = ua - ub; su = ed*ud + w1d*up + w2d*uq
    return (w1, w2, -e - U1*math.sin(a), e - U2*math.sin(b),
            w1d*vd + m11*vp + m12*vq, w2d*vd + m12*vp + m22*vq, -sv - ca*va, sv - cb*vb,
            w1d*ud + m11*up + m12*uq, w2d*ud + m12*up + m22*uq, -su - ca*ua, su - cb*ub)

@nb.njit
def jacobian(a, b, p, q):
    """The 4 x 4 matrix J, column by column, from deriv_tan (used only by the checks)."""
    J = np.zeros((4, 4))
    for k in range(4):
        v = np.zeros(4); v[k] = 1.0
        r = deriv_tan(a, b, p, q, v[0], v[1], v[2], v[3])
        J[0, k] = r[4]; J[1, k] = r[5]; J[2, k] = r[6]; J[3, k] = r[7]
    return J

@nb.njit
def fvec(x):
    r = deriv(x[0], x[1], x[2], x[3]); return np.array([r[0], r[1], r[2], r[3]])

def f_generic(x):
    """The same right-hand side in plain numpy, valid for complex arguments (for the complex-step derivative)."""
    a, b, p, q = x; d = a - b; c = np.cos(d); s = np.sin(d); inv = 1.0/(A*B - C*C*c*c)
    w1 = (B*p - C*c*q)*inv; w2 = (A*q - C*c*p)*inv; e = C*w1*w2*s
    return np.array([w1, w2, -e - U1*np.sin(a), e - U2*np.sin(b)])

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
    """One RK4 step of the orbit and of one tangent vector. The tangent part is the exact derivative of the RK4 map."""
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
def rk4_tan2(x, h):
    """One RK4 step of the 12 numbers x = (orbit, v, u)."""
    k1 = deriv_tan2(x[0], x[1], x[2], x[3], x[4], x[5], x[6], x[7], x[8], x[9], x[10], x[11])
    hh = .5*h
    k2 = deriv_tan2(x[0] + hh*k1[0], x[1] + hh*k1[1], x[2] + hh*k1[2], x[3] + hh*k1[3], x[4] + hh*k1[4], x[5] + hh*k1[5],
                    x[6] + hh*k1[6], x[7] + hh*k1[7], x[8] + hh*k1[8], x[9] + hh*k1[9], x[10] + hh*k1[10], x[11] + hh*k1[11])
    k3 = deriv_tan2(x[0] + hh*k2[0], x[1] + hh*k2[1], x[2] + hh*k2[2], x[3] + hh*k2[3], x[4] + hh*k2[4], x[5] + hh*k2[5],
                    x[6] + hh*k2[6], x[7] + hh*k2[7], x[8] + hh*k2[8], x[9] + hh*k2[9], x[10] + hh*k2[10], x[11] + hh*k2[11])
    k4 = deriv_tan2(x[0] + h*k3[0], x[1] + h*k3[1], x[2] + h*k3[2], x[3] + h*k3[3], x[4] + h*k3[4], x[5] + h*k3[5],
                    x[6] + h*k3[6], x[7] + h*k3[7], x[8] + h*k3[8], x[9] + h*k3[9], x[10] + h*k3[10], x[11] + h*k3[11])
    w = h/6
    return (x[0] + w*(k1[0] + 2*k2[0] + 2*k3[0] + k4[0]), x[1] + w*(k1[1] + 2*k2[1] + 2*k3[1] + k4[1]),
            x[2] + w*(k1[2] + 2*k2[2] + 2*k3[2] + k4[2]), x[3] + w*(k1[3] + 2*k2[3] + 2*k3[3] + k4[3]),
            x[4] + w*(k1[4] + 2*k2[4] + 2*k3[4] + k4[4]), x[5] + w*(k1[5] + 2*k2[5] + 2*k3[5] + k4[5]),
            x[6] + w*(k1[6] + 2*k2[6] + 2*k3[6] + k4[6]), x[7] + w*(k1[7] + 2*k2[7] + 2*k3[7] + k4[7]),
            x[8] + w*(k1[8] + 2*k2[8] + 2*k3[8] + k4[8]), x[9] + w*(k1[9] + 2*k2[9] + 2*k3[9] + k4[9]),
            x[10] + w*(k1[10] + 2*k2[10] + 2*k3[10] + k4[10]), x[11] + w*(k1[11] + 2*k2[11] + 2*k3[11] + k4[11]))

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

# ------------------------------------------------------------------ one kick, full series
@nb.njit
def kick_series(p1, p2, h, nsamp, R, d0, v0, u0):
    """Per sample (every R steps): t, [L, Y, <Y>] of v, of u, of the shadow, the energy, max(|theta1|, |theta2|)."""
    out = np.zeros((nsamp, 12))
    x = (0.0, 0.0, p1, p2, v0[0], v0[1], v0[2], v0[3], u0[0], u0[1], u0[2], u0[3])
    a2, b2, p2s, q2 = d0, 0.0, p1, p2
    Lv = Wv = Mv = Yv = 0.0; Lu = Wu = Mu = Yu = 0.0; Ls = Ws = Ms = Ys = 0.0
    for j in range(1, nsamp + 1):
        for k in range(R):
            a2, b2, p2s, q2 = rk4(a2, b2, p2s, q2, h)
            x = rk4_tan2(x, h)
        a, b, p, q, va, vb, vp, vq, ua, ub, up, uq = x
        r = math.sqrt(va*va + vb*vb + vp*vp + vq*vq)
        Lv, Wv, Mv, Yv = megno_update(j, math.log(r), Lv, Wv, Mv, Yv)
        va /= r; vb /= r; vp /= r; vq /= r
        r = math.sqrt(ua*ua + ub*ub + up*up + uq*uq)
        Lu, Wu, Mu, Yu = megno_update(j, math.log(r), Lu, Wu, Mu, Yu)
        ua /= r; ub /= r; up /= r; uq /= r
        x = (a, b, p, q, va, vb, vp, vq, ua, ub, up, uq)
        da = a2 - a; db = b2 - b; dp = p2s - p; dq = q2 - q
        r = math.sqrt(da*da + db*db + dp*dp + dq*dq)
        Ls, Ws, Ms, Ys = megno_update(j, math.log(r/d0), Ls, Ws, Ms, Ys)
        f = d0/r; a2 = a + da*f; b2 = b + db*f; p2s = p + dp*f; q2 = q + dq*f
        o = out[j-1]
        o[0] = j*R*h; o[1] = Lv; o[2] = Yv; o[3] = Mv/j; o[4] = Lu; o[5] = Yu; o[6] = Mu/j
        o[7] = Ls; o[8] = Ys; o[9] = Ms/j; o[10] = energy(a, b, p, q); o[11] = max(abs(a), abs(b))
    return out

# ------------------------------------------------------------------ many kicks, values at checkpoints only
@nb.njit(parallel=True)
def run_many(P1, P2, h, R, jcheck, v0, u0, d0, wrap, levels, do_shadow, do_twin, twin_off, thr):
    """For every kick, at each checkpoint sample jcheck[c]:
       TV[i, c] = (L, Y, <Y>, largest L so far) of the tangent vector v;  TU[i, c] = (L, Y, <Y>) of u;
       S[i, c]  = (L, Y, <Y>) of the shadow (if asked; wrap = True takes the same whole turns off both trajectories
                  at every pull-back).
       FP[i, l] = first step at which the growth of v reaches levels[l];  TS[i] = the twin's parting step (if asked);
       AMAX[i]  = largest |angle| reached (whole turns included)."""
    n = P1.size; nc = jcheck.size; nl = levels.size; jmax = jcheck[nc-1]; twopi = 2.0*math.pi
    TV = np.zeros((n, nc, 4)); TU = np.zeros((n, nc, 3)); S = np.zeros((n, nc, 3))
    FP = -np.ones((n, nl), np.int64); TS = -np.ones(n, np.int64); AMAX = np.zeros(n)
    for i in nb.prange(n):
        x = (0.0, 0.0, P1[i], P2[i], v0[0], v0[1], v0[2], v0[3], u0[0], u0[1], u0[2], u0[3])
        a2, b2, p2s, q2 = d0, 0.0, P1[i], P2[i]
        a3, b3, p3, q3 = twin_off, 0.0, P1[i], P2[i]
        Lv = Wv = Mv = Yv = 0.0; Lu = Wu = Mu = Yu = 0.0; Ls = Ws = Ms = Ys = 0.0
        c = 0; lv = 0; amax = 0.0; lmax = 0.0; twin_on = do_twin; turns_a = 0.0; turns_b = 0.0
        lim2 = levels[0]*levels[0]                       # |v|^2 at which the next level is reached (|v| = 1 after a renormalisation)
        for j in range(1, jmax + 1):
            for k in range(R):
                x = rk4_tan2(x, h)
                if lv < nl:
                    r2 = x[4]*x[4] + x[5]*x[5] + x[6]*x[6] + x[7]*x[7]
                    while lv < nl and r2 >= lim2:
                        FP[i, lv] = (j - 1)*R + k + 1; lv += 1
                        if lv < nl: lim2 = (levels[lv]*math.exp(-Lv))**2
                if do_shadow:
                    a2, b2, p2s, q2 = rk4(a2, b2, p2s, q2, h)
                if twin_on:
                    a3, b3, p3, q3 = rk4(a3, b3, p3, q3, h)
                    if (a3-x[0])**2 + (b3-x[1])**2 + (p3-x[2])**2 + (q3-x[3])**2 >= thr*thr:
                        TS[i] = (j - 1)*R + k + 1; twin_on = False
            a, b, p, q, va, vb, vp, vq, ua, ub, up, uq = x
            r = math.sqrt(va*va + vb*vb + vp*vp + vq*vq)
            Lv, Wv, Mv, Yv = megno_update(j, math.log(r), Lv, Wv, Mv, Yv)
            va /= r; vb /= r; vp /= r; vq /= r
            if Lv > lmax: lmax = Lv
            if lv < nl: lim2 = (levels[lv]*math.exp(-Lv))**2
            r = math.sqrt(ua*ua + ub*ub + up*up + uq*uq)
            Lu, Wu, Mu, Yu = megno_update(j, math.log(r), Lu, Wu, Mu, Yu)
            ua /= r; ub /= r; up /= r; uq /= r
            if do_shadow:
                da = a2 - a; db = b2 - b; dp = p2s - p; dq = q2 - q
                r = math.sqrt(da*da + db*db + dp*dp + dq*dq)
                Ls, Ws, Ms, Ys = megno_update(j, math.log(r/d0), Ls, Ws, Ms, Ys)
                f = d0/r
                if wrap:                                 # the same whole turns off the orbit and its shadow
                    ka = twopi*math.floor(a/twopi + 0.5); kb = twopi*math.floor(b/twopi + 0.5)
                    a -= ka; b -= kb; turns_a += ka; turns_b += kb
                a2 = a + da*f; b2 = b + db*f; p2s = p + dp*f; q2 = q + dq*f
            x = (a, b, p, q, va, vb, vp, vq, ua, ub, up, uq)
            amax = max(amax, abs(a + turns_a), abs(b + turns_b))
            if j == jcheck[c]:
                TV[i, c, 0] = Lv; TV[i, c, 1] = Yv; TV[i, c, 2] = Mv/j; TV[i, c, 3] = lmax
                TU[i, c, 0] = Lu; TU[i, c, 1] = Yu; TU[i, c, 2] = Mu/j
                S[i, c, 0] = Ls; S[i, c, 1] = Ys; S[i, c, 2] = Ms/j
                c += 1
        AMAX[i] = amax
    return TV, TU, S, FP, TS, AMAX

@nb.njit(parallel=True)
def run_cost(P1, P2, h, nsteps, mode):
    """Timing only. mode 0: orbit; 1: orbit + second trajectory; 2: orbit + one tangent; 3: orbit + two tangents."""
    n = P1.size; acc = np.zeros(n)
    for i in nb.prange(n):
        a, b, p, q = 0.0, 0.0, P1[i], P2[i]; a2, b2, p2s, q2 = 1e-8, 0.0, P1[i], P2[i]; va, vb, vp, vq = 1.0, 0.0, 0.0, 0.0
        x = (0.0, 0.0, P1[i], P2[i], 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0)
        for k in range(nsteps):
            if mode == 3:
                x = rk4_tan2(x, h)
                if k % 120 == 119:
                    r = math.sqrt(x[4]*x[4] + x[5]*x[5] + x[6]*x[6] + x[7]*x[7]); s = math.sqrt(x[8]*x[8] + x[9]*x[9] + x[10]*x[10] + x[11]*x[11])
                    x = (x[0], x[1], x[2], x[3], x[4]/r, x[5]/r, x[6]/r, x[7]/r, x[8]/s, x[9]/s, x[10]/s, x[11]/s)
            elif mode == 2:
                a, b, p, q, va, vb, vp, vq = rk4_tan(a, b, p, q, va, vb, vp, vq, h)
                if k % 120 == 119:
                    r = math.sqrt(va*va + vb*vb + vp*vp + vq*vq); va /= r; vb /= r; vp /= r; vq /= r
            else:
                a, b, p, q = rk4(a, b, p, q, h)
                if mode == 1: a2, b2, p2s, q2 = rk4(a2, b2, p2s, q2, h)
        acc[i] = a + a2 + va + x[0] + x[4] + x[8]
    return acc

@nb.njit
def twin_record(p1, p2, off, h, nsteps, nblock):
    """A real twin started with theta1 = off: the largest gap in each of nblock equal stretches of the watch."""
    out = np.zeros(nblock); a, b, p, q = 0.0, 0.0, p1, p2; a2, b2, p2s, q2 = off, 0.0, p1, p2; per = nsteps//nblock
    for k in range(per*nblock):
        a, b, p, q = rk4(a, b, p, q, h); a2, b2, p2s, q2 = rk4(a2, b2, p2s, q2, h)
        g = math.sqrt((a2-a)**2 + (b2-b)**2 + (p2s-p)**2 + (q2-q)**2)
        if g > out[k//per]: out[k//per] = g
    return out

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

def many(P1, P2, units, shadow=False, twin=False, R=R_RENORM, d0=D0_SHADOW, wrap=False, v0=V0, u0=U0):
    jc, tc = checkpoints(units, H, R)
    r = run_many(np.asarray(P1, float), np.asarray(P2, float), H, R, jc, np.array(v0), np.array(u0), d0, wrap,
                 np.array(LEVELS), shadow, twin, TWIN_OFFSET, THRESHOLD)
    return r + (tc,)

def save(name, obj):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), 'w') as f: json.dump(obj, f, indent=1)

def q(x, qs=(0, .05, .5, .95, 1)): return [float(v) for v in np.quantile(x, qs)]

def style(ax):
    ax.grid(color='#e6e6e6', lw=.6); ax.set_axisbelow(True)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    for s in ('left', 'bottom'): ax.spines[s].set_color(GREY)
    ax.tick_params(colors=INK, labelsize=9)

# ------------------------------------------------------------------ tasks
def task_jac():
    """Analytic Jacobian against central differences (4th and 6th order) and the complex-step derivative, 2,000 states."""
    rng = np.random.default_rng(1); res = {}; n = 2000
    w = dict(fd4=[0, 0], fd6=[0, 0], cs=[0, 0]); fgap = 0.0; sym = 0.0
    Om = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0.]])
    for it in range(n):
        x = np.array([rng.uniform(-50, 50), rng.uniform(-50, 50), rng.uniform(-15, 15), rng.uniform(-15, 15)])
        J = jacobian(*x); scale = np.abs(J).max(); F4 = np.zeros((4, 4)); F6 = np.zeros((4, 4)); Fc = np.zeros((4, 4))
        fgap = max(fgap, np.abs(f_generic(x) - fvec(x)).max()/np.abs(fvec(x)).max())
        for k in range(4):
            e = np.zeros(4); e[k] = 1.0; h4 = 1e-3; h6 = 4e-3
            F4[:, k] = (-fvec(x + 2*h4*e) + 8*fvec(x + h4*e) - 8*fvec(x - h4*e) + fvec(x - 2*h4*e))/(12*h4)
            F6[:, k] = (fvec(x + 3*h6*e) - 9*fvec(x + 2*h6*e) + 45*fvec(x + h6*e) - 45*fvec(x - h6*e) + 9*fvec(x - 2*h6*e) - fvec(x - 3*h6*e))/(60*h6)
            Fc[:, k] = np.imag(f_generic(x + 1e-30j*e))/1e-30
        big = np.abs(J) > 1e-3*scale
        for name, F in (('fd4', F4), ('fd6', F6), ('cs', Fc)):
            w[name][0] = max(w[name][0], np.abs(F - J).max()/scale)
            w[name][1] = max(w[name][1], (np.abs(F - J)[big]/np.abs(J)[big]).max())
        S = Om.T @ J; sym = max(sym, np.abs(S - S.T).max()/scale)
    res = dict(states=n, ranges='angles +-50 rad, momenta +-15 kg m^2/s',
               central_4th_order_step_0p001=dict(worst_error_over_largest_element=w['fd4'][0], worst_elementwise_relative_error=w['fd4'][1]),
               central_6th_order_step_0p004=dict(worst_error_over_largest_element=w['fd6'][0], worst_elementwise_relative_error=w['fd6'][1]),
               complex_step=dict(worst_error_over_largest_element=w['cs'][0], worst_elementwise_relative_error=w['cs'][1]),
               elementwise_note='elements larger than 1e-3 of the largest element of the same matrix',
               numpy_rhs_minus_numba_rhs_relative=fgap, hamiltonian_symmetry_defect_relative=sym)
    print(json.dumps(res, indent=1)); save('jac.json', res); return res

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
        # (4) delta = t^2: <Y> -> 4 ; (5) two rates, a1 then a2 (Cincotta et al. 2003, eq. 16): Y = (a1 + 3 a2) T / 4
        g = np.zeros(n); g[1:] = np.diff(2*np.log(t[1:])); L, Y4, Ym4 = series_from_growth(g)
        a1, a2 = 0.2, 1.0; rate = np.where(t[1:] <= T/2 + 1e-12, a1, a2); L5, Y5, Ym5 = series_from_growth(rate*tau)
        # (6) a bounded, oscillating gap, delta = 1 + 0.5 sin(3 t): Y and <Y> stay near 0
        L, Y6, Ym6 = series_from_growth(np.diff(np.log(1 + 0.5*np.sin(3*t))))
        # (7) the weight j instead of j - 1/2 (the map form of Cincotta et al. 2003, eq. 49) on the exponential law
        g = np.diff(lam*t); jj = np.arange(1, n + 1); Yright = 2*np.cumsum(jj*g)/jj
        res[name] = dict(samples=n, T_s=T, exponential=r1, linear_1_plus_st=r2, linear_t=r3,
                         quadratic=dict(Y=Y4[-1], Ymean=Ym4[-1], exact_limit=4.0),
                         two_rates=dict(Y=Y5[-1], Y_exact=(a1 + 3*a2)*T/4, lam=L5[-1]/T, lam_exact=(a1 + a2)/2),
                         bounded_oscillation=dict(Y=Y6[-1], Ymean=Ym6[-1], Ymean_limit=0.0, Y_stays_between=[2*(math.log(0.5) - math.log((1 + math.sqrt(0.75))/2)), 2*(math.log(1.5) - math.log((1 + math.sqrt(0.75))/2))]),
                         weight_j_instead_of_j_minus_half=dict(Y=float(Yright[-1]), Y_exact=lam*T, excess=float(Yright[-1] - lam*T), lam_tau=lam*tau))
    print(json.dumps(res, indent=1)); save('laws.json', res); return res

def task_speed():
    nb.set_num_threads(1); P1 = np.full(8, 3.0) + 0.01*np.arange(8); P2 = np.full(8, 2.0); n = 200000; res = {}
    names = ((0, 'orbit'), (1, 'orbit+second trajectory'), (2, 'orbit+one tangent'), (3, 'orbit+two tangents'))
    for mode, name in names: run_cost(P1, P2, H, 10, mode)
    for mode, name in names:
        best = 1e9
        for rep in range(5):
            t = time.time(); run_cost(P1, P2, H, n, mode); best = min(best, time.time() - t)
        res[name] = best/(8*n)*1e9
    res['unit'] = 'ns per step, one core, best of 5'
    extra = res['orbit+second trajectory'] - res['orbit']
    res['one_tangent_cost_in_trajectories'] = (res['orbit+one tangent'] - res['orbit'])/extra
    res['two_tangents_cost_in_trajectories'] = (res['orbit+two tangents'] - res['orbit'])/extra
    res['trig_calls_per_step'] = {'orbit': 16, 'orbit+second trajectory': 32, 'orbit+one tangent': 24, 'orbit+two tangents': 24}
    nb.set_num_threads(NTHREADS); print(json.dumps(res, indent=1)); save('speed.json', res); return res

def eye_pixel(p1, p2):
    return int(math.floor((p1/EYE_W + .5)*EYE_NX)), int(math.floor((.5 - p2/EYE_H)*EYE_NY))

def task_kicks(units=1000.0):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    eye = np.load(EYE_FILE); ts = eye['tstar_s']; res = {}
    kicks = {'regular_2J_0deg': kick(2.0, 0.0), 'wild_25J_70deg': kick(25.0, 70.0)}
    nsamp = int(round(units*UNIT/(R_RENORM*H))); n100 = int(round(100*UNIT/(R_RENORM*H)))
    fig, ax = plt.subplots(2, 2, figsize=(12.5, 8), dpi=130)
    for col, (name, (p1, p2)) in enumerate(kicks.items()):
        i, jrow = eye_pixel(p1, p2)
        TV, TU, S, FP, TS, AM, tc = many([p1], [p2], (units,), twin=True)             # the map's own twin, watched 1000 units
        o = kick_series(p1, p2, H, nsamp, R_RENORM, D0_SHADOW, np.array(V0), np.array(U0))
        o1 = kick_series(p1, p2, H, n100*R_RENORM, 1, D0_SHADOW, np.array(V0), np.array(U0))   # sampled every step, 100 units
        t = o[:, 0]
        r = dict(p1=p1, p2=p2, kick_energy_J=kick_energy(p1, p2), eye_pixel_col_row=[i, jrow], eye_tstar_s=float(ts[jrow, i]),
                 eye_tstar_3x3_block_s=[float(v) for v in ts[jrow-1:jrow+2, i-1:i+2].ravel()],
                 twin_tstar_s_watch_1000_units=float(TS[0]*H) if TS[0] >= 0 else -1.0,
                 first_passage_of_tangent_growth_s={str(l): (float(FP[0, k]*H) if FP[0, k] >= 0 else -1.0) for k, l in enumerate(LEVELS)},
                 largest_growth_factor_of_v=float(math.exp(o[:, 1].max())), largest_growth_factor_of_shadow=float(math.exp(o[:, 7].max())),
                 energy_drift_J=float(np.abs(o[:, 10] - energy(0.0, 0.0, p1, p2)).max()), max_angle_rad=float(o[:, 11].max()), checkpoints={})
        for u in CHECK_UNITS:
            j = int(round(u*UNIT/(R_RENORM*H)))
            if j <= nsamp:
                r['checkpoints'][str(u)] = dict(t_s=float(t[j-1]),
                    tangent_theta1=dict(L=float(o[j-1, 1]), lam_per_s=float(o[j-1, 1]/t[j-1]), Y=float(o[j-1, 2]), Ymean=float(o[j-1, 3])),
                    tangent_p1=dict(L=float(o[j-1, 4]), lam_per_s=float(o[j-1, 4]/t[j-1]), Y=float(o[j-1, 5]), Ymean=float(o[j-1, 6])),
                    shadow_theta1=dict(L=float(o[j-1, 7]), lam_per_s=float(o[j-1, 7]/t[j-1]), Y=float(o[j-1, 8]), Ymean=float(o[j-1, 9])))
        e1 = n100*R_RENORM - 1; e0 = n100 - 1                                  # same instant in the two samplings
        r['quadrature_R120_minus_R1_at_100_units'] = {k: float(o[e0, c] - o1[e1, c]) for k, c in
            (('L_v', 1), ('Y_v', 2), ('Ymean_v', 3), ('L_u', 4), ('Y_u', 5), ('Ymean_u', 6), ('L_shadow', 7), ('Y_shadow', 8), ('Ymean_shadow', 9))}
        r['shadow_minus_tangent_theta1'] = dict(L_max_abs=float(np.abs(o[:, 7] - o[:, 1]).max()), L_max_abs_first_100_units=float(np.abs(o[:n100, 7] - o[:n100, 1]).max()),
                                                Ymean_max_abs=float(np.abs(o[:, 9] - o[:, 3]).max()), Ymean_at_end=float(o[-1, 9] - o[-1, 3]))
        TV2, TU2, S2, FP2, TS2, AM2, tc2 = many([p1], [p2], (units,), v0=(0.0, 1.0, 0.0, 0.0), u0=(0.0, 0.0, 0.0, 1.0))
        r['other_start_vectors_at_1000_units'] = dict(along_theta2=dict(L=float(TV2[0, 0, 0]), Ymean=float(TV2[0, 0, 2]), largest_growth_factor=float(math.exp(TV2[0, 0, 3]))),
                                                      along_p2=dict(L=float(TU2[0, 0, 0]), Ymean=float(TU2[0, 0, 2])))
        if col == 0:                                   # real twins of the regular kick: does the gap scale with the offset?
            r['real_twin_largest_gap_over_offset'] = {}
            for off in (1e-6, 1e-4, 1e-3, 1e-2, 3e-2):
                g = twin_record(p1, p2, off, H, nsamp*R_RENORM, 10)
                r['real_twin_largest_gap_over_offset'][str(off)] = dict(first_tenth_of_watch=float(g[0]/off), last_tenth_of_watch=float(g[-1]/off), whole_watch=float(g.max()/off))
        res[name] = r
        np.save(os.path.join(OUT, f'series_{name}.npy'), o)
        a0, a1 = ax[0, col], ax[1, col]; style(a0); style(a1)
        a0.plot(t, o[:, 3], color=BLUE, lw=2, label='tangent form, vector started along θ1')
        a0.plot(t, o[:, 6], color=ORANGE, lw=2, label='tangent form, vector started along p1')
        a0.plot(t, o[:, 9], color=AQUA, lw=1.2, ls=(0, (4, 3)), label='shadow form (1e-8, started along θ1)')
        a0.set_xscale('log'); a0.set_ylabel('running mean of the MEGNO, ⟨Y⟩(t)', color=INK)
        if col == 0:
            a0.axhline(2, color=GREY, lw=.8, ls=':'); a0.axhline(0, color=GREY, lw=.8, ls=':'); a0.set_ylim(-0.6, 2.6)
            a0.text(t[0]*1.1, 2.06, '2: gap grows in proportion to time', fontsize=8, color=INK)
            a0.text(t[0]*1.1, -0.16, '0: gap stays bounded', fontsize=8, color=INK)
        else:
            a0.set_yscale('log'); a0.plot(t, 0.5*o[-1, 1]/t[-1]*t, color=GREY, lw=.8, ls=':'); a0.set_ylim(1e-2, 1e3)
            a0.text(0.2, 0.03, 'dotted: λ(T) t / 2', fontsize=8, color=INK)
        a0.set_title(f'{"regular kick, 2 J at 0°" if col == 0 else "wild kick, 25 J at 70°"}:  p1 = {p1:.4f}, p2 = {p2:.4f} kg m²/s', fontsize=10, color=INK)
        a0.legend(fontsize=8, frameon=False, loc='center right' if col == 0 else 'lower right')
        pos = lambda y: np.where(y > 0, y, np.nan)        # log axis: negative values of lambda (a gap below its start) are left out
        a1.plot(t, pos(o[:, 1]/t), color=BLUE, lw=1.2 if col == 0 else 2, label='tangent form, along θ1'); a1.plot(t, pos(o[:, 4]/t), color=ORANGE, lw=2, label='tangent form, along p1')
        a1.plot(t, pos(o[:, 7]/t), color=AQUA, lw=1.0, ls=(0, (4, 3)), label='shadow form')
        a1.plot(t, np.log1p(t/t[0])/t, color=GREY, lw=.8, ls=':', label='ln(1 + t/0.05 s)/t  (gap growing in proportion to time)')
        a1.set_xscale('log'); a1.set_xlabel('time t (s)', color=INK); a1.set_ylabel('Lyapunov estimate λ(t) = L/t  (1/s)', color=INK)
        a1.set_yscale('log'); a1.set_ylim((1e-4, 30) if col == 0 else (0.3, 30))
        a1.legend(fontsize=8, frameon=False, loc='upper right')
    fig.tight_layout(); fig.savefig(os.path.join(OUT, 'kicks_megno_lambda.png'), facecolor='white'); plt.close(fig)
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

def block_fit(x, y, block=256):
    """The same fit on the means of blocks of neighbouring kicks (256 kicks = one pixel of A1's zoom 4)."""
    xb = x.reshape(-1, block).mean(1); yb = y.reshape(-1, block).mean(1); return fit_line(xb, yb, nboot=2000)

def task_line():
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    d = np.load(LINE_FILE); P1, P2, ts = d['P1'], d['P2'], d['tstar_s']; units = (10.0, 30.0, 100.0, 300.0)
    t0 = time.time(); TV, TU, S, FP, TS, AM, tc = many(P1, P2, units, shadow=True); wall = time.time() - t0
    np.savez(os.path.join(OUT, 'line.npz'), P1=P1, P2=P2, tstar_s=ts, TV=TV, TU=TU, S=S, FP=FP, AMAX=AM, t_check=tc)
    K = math.log(THRESHOLD/TWIN_OFFSET); lam_v = TV[:, 3, 0]/tc[3]; lam_u = TU[:, 3, 0]/tc[3]; lam_s = S[:, 3, 0]/tc[3]; lam_y = 2*TV[:, 3, 2]/tc[3]
    fp = FP[:, 0]*H; fp5 = FP[:, 1]*H
    res = dict(kicks=int(P1.size), wall_s=wall, t_check_s=tc.tolist(), ln_ratio=K, tstar_s_min_med_max=q(ts, (0, .5, 1)),
               by_checkpoint={str(u): dict(L_v_q=q(TV[:, c, 0]), Ymean_v_q=q(TV[:, c, 2]), Ymean_u_q=q(TU[:, c, 2]), Ymean_shadow_q=q(S[:, c, 2]),
                                           share_Ymean_v_above_cut=float((TV[:, c, 2] > CUT_V).mean()), share_Ymean_u_above_cut=float((TU[:, c, 2] > CUT_U).mean()))
                              for c, u in enumerate(units)},
               quantiles='min, 5 %, median, 95 %, max',
               lam300_v_per_s_q=q(lam_v), lam300_u_per_s_q=q(lam_u),
               shadow_vs_tangent_theta1=dict(lam300_abs_diff_q=q(np.abs(lam_s - lam_v)), lam300_rel_diff_median=float(np.median(np.abs(lam_s - lam_v)/lam_v)),
                                             L_abs_diff_at_10_units_max=float(np.abs(S[:, 0, 0] - TV[:, 0, 0]).max()),
                                             L_abs_diff_at_30_units_max=float(np.abs(S[:, 1, 0] - TV[:, 1, 0]).max()),
                                             L_abs_diff_at_100_units_q=q(np.abs(S[:, 2, 0] - TV[:, 2, 0])),
                                             Ymean300_abs_diff_q=q(np.abs(S[:, 3, 2] - TV[:, 3, 2])),
                                             verdict_differs_at_300_units=int(((S[:, 3, 2] > CUT_V) != (TV[:, 3, 2] > CUT_V)).sum())),
               u_vs_v=dict(lam300_abs_diff_q=q(np.abs(lam_u - lam_v))),
               max_angle_rad=float(AM.max()),
               first_passage_1e3_vs_twin=dict(all_found=bool((FP[:, 0] >= 0).all()), diff_s_q=q(fp - ts), abs_diff_s_q=q(np.abs(fp - ts)),
                                              share_within_0p05_s=float((np.abs(fp - ts) <= 0.05).mean()), share_within_1_s=float((np.abs(fp - ts) <= 1.0).mean()),
                                              r=float(np.corrcoef(fp, ts)[0, 1])),
               first_passage_1e5_minus_1e3_s_q=q((fp5 - fp)[FP[:, 1] >= 0]),
               fit_tstar_vs_K_over_lam300_v=fit_line(K/lam_v, ts), fit_tstar_vs_K_over_lam300_u=fit_line(K/lam_u, ts),
               fit_tstar_vs_K_over_lam300_shadow=fit_line(K/lam_s, ts), fit_tstar_vs_K_over_2Ymean_over_T=fit_line(K/lam_y, ts),
               fit_on_12_pixel_means_v=block_fit(K/lam_v, ts))
    fig, ax = plt.subplots(1, 2, figsize=(12.5, 5), dpi=130); x = K/lam_v; f = res['fit_tstar_vs_K_over_lam300_v']
    for a_ in ax: style(a_)
    ax[0].scatter(x, ts, s=4, color=BLUE, alpha=.45, lw=0, label='3,072 kicks of the line'); xx = np.linspace(x.min(), x.max(), 10)
    ax[0].plot(xx, f['a'] + f['b']*xx, color=ORANGE, lw=2, label=f"fit  t* = {f['a']:.1f} s + {f['b']:.2f} x   (r = {f['r']:.2f})")
    ax[0].plot(xx, xx, color=GREY, lw=.8, ls=':', label='t* = x')
    ax[0].set_xlabel('x = 6.908 / λ(T = 300 units)  (s), tangent form', color=INK); ax[0].set_ylabel('parting time t* of the twin (s)', color=INK)
    ax[0].legend(fontsize=8, frameon=False)
    ax[1].scatter(ts, fp, s=4, color=BLUE, alpha=.45, lw=0, label='3,072 kicks of the line'); ax[1].plot([20, 85], [20, 85], color=GREY, lw=.8, ls=':', label='equal')
    ax[1].set_xlabel('parting time t* of the twin (s)', color=INK); ax[1].set_ylabel('first time the tangent growth reaches 1000 (s)', color=INK)
    ax[1].legend(fontsize=8, frameon=False)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, 'line_tstar_vs_lambda.png'), facecolor='white'); plt.close(fig)
    print(json.dumps(res, indent=1)); save('line.json', res); return res

def sample_kicks(n=2048, seed=7):
    eye = np.load(EYE_FILE); ts = eye['tstar_s']; rng = np.random.default_rng(seed)
    ii = rng.integers(0, EYE_NX, n); jj = rng.integers(0, EYE_NY, n)
    return ((ii + .5)/EYE_NX - .5)*EYE_W, (.5 - (jj + .5)/EYE_NY)*EYE_H, ts[jj, ii]

def task_sample(batch):
    """Kicks at random pixel centres of the CPU eye (480 x 270, 28.8 x 16.2 kg m^2/s): both tangents to 1000 units."""
    P1, P2, ts = sample_kicks(); sl = slice(batch*1024, (batch + 1)*1024)
    t0 = time.time(); TV, TU, S, FP, TS, AM, tc = many(P1[sl], P2[sl], CHECK_UNITS); wall = time.time() - t0
    np.savez(os.path.join(OUT, f'sample_b{batch}.npz'), P1=P1[sl], P2=P2[sl], eye_tstar_s=ts[sl], TV=TV, TU=TU, FP=FP, AMAX=AM, t_check=tc)
    print('sample batch', batch, f'{wall:.0f} s'); return wall

def load_sample():
    d = [np.load(os.path.join(OUT, f'sample_b{b}.npz')) for b in (0, 1)]
    return {k: np.concatenate([x[k] for x in d]) if k != 't_check' else d[0][k] for k in d[0].files}

def task_shadowset(n=512):
    """The first 512 kicks of the sample again, with the shadow form (plain and with whole turns taken off), to 1000 units."""
    P1, P2, ts = sample_kicks(); res = {}
    for wrap in (False, True):
        t0 = time.time(); TV, TU, S, FP, TS, AM, tc = many(P1[:n], P2[:n], CHECK_UNITS, shadow=True, wrap=wrap)
        np.savez(os.path.join(OUT, f'shadowset_wrap{int(wrap)}.npz'), S=S, TV=TV, AMAX=AM, t_check=tc); print('shadowset wrap', wrap, f'{time.time()-t0:.0f} s')

def task_long():
    """Reference verdicts: every borderline kick of the sample and 192 others, watched 3000 units."""
    s = load_sample(); Yv = s['TV'][:, :, 2]; Yu = s['TU'][:, :, 2]; rng = np.random.default_rng(11)
    border = (((Yv[:, 4] > 0.2) & (Yv[:, 4] < 30)) | ((Yu[:, 4] > 2.3) & (Yu[:, 4] < 30)) | ((Yv[:, 4] > CUT_V) != (Yu[:, 4] > CUT_U))
              | ((Yv[:, 3] > CUT_V) != (Yv[:, 4] > CUT_V)))
    others = rng.choice(np.where(~border)[0], 192, replace=False); idx = np.sort(np.concatenate([np.where(border)[0], others]))
    t0 = time.time(); TV, TU, S, FP, TS, AM, tc = many(s['P1'][idx], s['P2'][idx], (1000.0, 3000.0))
    np.savez(os.path.join(OUT, 'long.npz'), idx=idx, border=border[idx], TV=TV, TU=TU, AMAX=AM, t_check=tc)
    print('long', idx.size, 'kicks,', int(border.sum()), 'borderline,', f'{time.time()-t0:.0f} s')

SPIN_KICK = (12.81, -3.27)   # a regular kick of the sample whose rods turn over all the time (found by task sample)

def task_shadow():
    """Cancellation in the shadow form. A regular kick whose angles run to thousands of radians, and the 2 J kick whose
    angles stay small. For each: the tangent form (reference) and the shadow with d0 = 1e-6, 1e-8, 1e-10, pulled back every
    12, 120 or 1200 steps, with and without taking whole turns off."""
    res = {}; units = (10.0, 30.0, 100.0, 300.0, 1000.0, 3000.0)
    for name, (p1, p2) in (('spinning_regular', SPIN_KICK), ('regular_2J_0deg', kick(2.0, 0.0))):
        r = dict(p1=p1, p2=p2, kick_energy_J=kick_energy(p1, p2), units=units, variants={})
        for R in (12, 120, 1200):
            for d0 in (1e-6, 1e-8, 1e-10):
                for wrap in (False, True):
                    if R != 120 and (d0 != 1e-8): continue
                    TV, TU, S, FP, TS, AM, tc = many([p1], [p2], units, shadow=True, R=R, d0=d0, wrap=wrap)
                    r['variants'][f'R={R} d0={d0:g} wrap={int(wrap)}'] = dict(L_shadow=[float(v) for v in S[0, :, 0]], Ymean_shadow=[float(v) for v in S[0, :, 2]],
                                                                             L_tangent=[float(v) for v in TV[0, :, 0]], Ymean_tangent=[float(v) for v in TV[0, :, 2]])
                    r['max_angle_rad'] = float(AM[0])
        res[name] = r
    print(json.dumps(res, indent=1)); save('shadow.json', res); return res

def task_classify():
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    s = load_sample(); n = s['P1'].size; tc = s['t_check']; Yv = s['TV'][:, :, 2].copy(); Yu = s['TU'][:, :, 2].copy(); ts = s['eye_tstar_s']
    lg = np.load(os.path.join(OUT, 'long.npz')); idx = lg['idx']
    # reference: the verdict of the theta1 vector at the longest watch available for the kick
    ref = Yv[:, 4] > CUT_V; ref[idx] = lg['TV'][:, 1, 2] > CUT_V; ref_u = Yu[:, 4] > CUT_U; ref_u[idx] = lg['TU'][:, 1, 2] > CUT_U
    res = dict(kicks=n, t_check_s=tc.tolist(), cut_v=CUT_V, cut_u=CUT_U, kicks_watched_3000_units=int(idx.size), borderline=int(lg['border'].sum()),
               reference_chaotic_share=float(ref.mean()), eye_never_share_of_sample=float((ts < 0).mean()),
               reference_v_against_u_at_longest_watch=dict(disagree=int((ref != ref_u).sum())),
               changed_between_1000_and_3000_units=dict(v=int(((lg['TV'][:, 0, 2] > CUT_V) != (lg['TV'][:, 1, 2] > CUT_V)).sum()),
                                                        u=int(((lg['TU'][:, 0, 2] > CUT_U) != (lg['TU'][:, 1, 2] > CUT_U)).sum())),
               histogram_edges=[-1e9, 0.2, 0.5, 1, 1.5, 1.9, 2.1, 2.5, 3, 4, 6, 10, 30, 100, 1e9], by_checkpoint={})
    for c, u in enumerate(CHECK_UNITS):
        r = {}
        for name, Y, cut in (('v_theta1', Yv[:, c], CUT_V), ('u_p1', Yu[:, c], CUT_U)):
            ch = Y > cut
            r[name] = dict(called_chaotic=float(ch.mean()), wrong=int((ch != ref).sum()), error_rate=float((ch != ref).mean()),
                           chaotic_called_regular=int((~ch & ref).sum()), regular_called_chaotic=int((ch & ~ref).sum()),
                           histogram=[int(v) for v in np.histogram(Y, res['histogram_edges'])[0]],
                           wrong_if_cut_halved=int(((Y > cut/2) != ref).sum()), wrong_if_cut_doubled=int(((Y > cut*2) != ref).sum()))
        r['twin_parted_within_100_units_but_reference_regular'] = int(((ts >= 0) & ~ref).sum())
        r['twin_never_within_100_units_but_reference_chaotic'] = int(((ts < 0) & ref).sum())
        res['by_checkpoint'][str(u)] = r
    # the regular class: what its numbers look like at 1000 units
    reg = ~ref; res['regular_class_at_1000_units'] = dict(Ymean_v_q=q(Yv[reg, 4]), Ymean_u_q=q(Yu[reg, 4]), largest_growth_factor_of_v_q=q(np.exp(s['TV'][reg, 4, 3])),
                                                          L_v_q=q(s['TV'][reg, 4, 0]), L_u_q=q(s['TU'][reg, 4, 0]), max_angle_rad_q=q(s['AMAX'][reg]))
    res['chaotic_class_at_1000_units'] = dict(Ymean_v_q=q(Yv[ref, 4]), lam_per_s_q=q(s['TV'][ref, 4, 0]/tc[4]), two_Ymean_over_T_per_s_q=q(2*Yv[ref, 4]/tc[4]))
    # the shadow form on the first 512 kicks
    for wrap in (0, 1):
        f = os.path.join(OUT, f'shadowset_wrap{wrap}.npz')
        if os.path.exists(f):
            sh = np.load(f); m = sh['S'].shape[0]; r = {}
            for c, u in enumerate(CHECK_UNITS):
                Ys = sh['S'][:, c, 2]; Yt = sh['TV'][:, c, 2]; chs = Ys > CUT_V
                r[str(u)] = dict(verdict_differs_from_tangent=int((chs != (Yt > CUT_V)).sum()), wrong_against_reference=int((chs != ref[:m]).sum()),
                                 regular_called_chaotic=int((chs & ~ref[:m]).sum()), abs_diff_Ymean_regular_q=q(np.abs(Ys - Yt)[~ref[:m]]),
                                 abs_diff_L_regular_q=q(np.abs(sh['S'][:, c, 0] - sh['TV'][:, c, 0])[~ref[:m]]))
            res[f'shadow_form_512_kicks_wrap{wrap}'] = r
    fig, ax = plt.subplots(1, 5, figsize=(16, 3.6), dpi=130, sharey=True); bins = np.linspace(-3, 3, 61)
    for c, u in enumerate(CHECK_UNITS):
        style(ax[c]); yv = np.log10(np.clip(Yv[:, c], 1e-3, 1e3)); yu = np.log10(np.clip(Yu[:, c], 1e-3, 1e3))
        ax[c].hist(yv, bins, color=BLUE, alpha=.75, label='vector started along θ1'); ax[c].hist(yu, bins, histtype='step', color=ORANGE, lw=1.6, label='vector started along p1')
        ax[c].axvline(math.log10(CUT_V), color=BLUE, lw=.8, ls=':'); ax[c].axvline(math.log10(CUT_U), color=ORANGE, lw=.8, ls=':')
        ax[c].set_title(f'T = {u:g} units ({tc[c]:.1f} s)', fontsize=10, color=INK); ax[c].set_xlabel('log10 ⟨Y⟩(T)   (values below 0.001 at −3)', fontsize=9, color=INK); ax[c].set_yscale('log')
    ax[0].set_ylabel('kicks (of 2,048)', color=INK); ax[0].legend(fontsize=8, frameon=False, loc='upper center')
    fig.tight_layout(); fig.savefig(os.path.join(OUT, 'sample_Ymean_histograms.png'), facecolor='white'); plt.close(fig)
    print(json.dumps(res, indent=1)); save('classify.json', res); return res

if __name__ == '__main__':
    task = sys.argv[1] if len(sys.argv) > 1 else 'jac'
    os.makedirs(OUT, exist_ok=True); nb.set_num_threads(NTHREADS)
    if task == 'sample': task_sample(int(sys.argv[2]))
    else: globals()['task_' + task]()
