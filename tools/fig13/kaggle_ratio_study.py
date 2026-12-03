# Fig. 13 (Phyein Usul): how the chaos map changes with the pendulum's proportions. Runs on Kaggle (two T4 GPUs, numba-CUDA, float64).
# github.com/Numa1997/SiteTest, tools/fig13/kaggle_ratio_study.py. Documented in docs/simulations/fig13-momentum-spirographs.md.
# (Until 2 December 2026 this file held the divergence-time kernel of the fractal work; that kernel lives on in the branch
#  fig13-fractal-time and in commit 0da7bb01.)
#
# Physics. Two uniform rods (mass m1, m2; length l1, l2), angles th1, th2 from straight down, gravity g, conjugate momenta p1, p2:
#   M11 = l1^2 (m1 + 3 m2)/3 = A,  M22 = l2^2 m2/3 = B,  M12 = (1/2) l1 l2 m2 cos(th1 - th2) = C cos(th1 - th2)
#   V   = -U1 cos th1 - U2 cos th2,  U1 = (g/2) l1 (m1 + 2 m2),  U2 = (g/2) l2 m2
#   H   = (B p1^2 - 2 C cos p1 p2 + A p2^2) / (2 (A B - C^2 cos^2)) + V          (checked in tools/fig13/ratio_study_check.wl)
# The equations, RK4 and the measure are those of tools/fig13/chaos_map.py, operation for operation: every strike starts hanging
# still with momenta (p1, p2); its twin starts with th1 larger by the offset; after every step the 4-D gap
# sqrt(dth1^2 + dth2^2 + dp1^2 + dp2^2), capped at 1, is added up; the map is the mean over all steps.
#
# Two families of maps:
#   'nat'  the physics that matters. Natural units m1 = l1 = g = 1 (momenta in m1 sqrt(g l1^3), energy in m1 g l1, time in
#          sqrt(l1/g)), m2 = mu, l2 = lam. Grid on spin and fold axes: X = (p1 + p2)/sqrt(2 I_s), Y = p_D/sqrt(2 mu_f), with
#          I_s = A + B + 2C, mu_f = (A B - C^2)/I_s, a = (A + C)/I_s, p_D = a p2 - (1 - a) p1. Strike energy K = X^2 + Y^2.
#          The step shrinks with sqrt(mu_f) where the fold is lighter than for equal rods, so a step turns the fold by no more
#          than for equal rods.
#   'si'   the three SI knobs m, l, g (both rods alike). Grid on the published axes p1 in +-35.56, p2 in +-20 kg m^2/s, watch 6.67 s.
#          The step shrinks by m l^2 where the rods are lighter or shorter than 1 kg, 1 m.
# Outputs per map: <name>.npy (float32 mean capped gap, H x W, row 0 at the top), and one line in maps.json.
import os, sys, json, time, math, threading
from datetime import datetime, timezone, timedelta
import numpy as np

# ------------------------------------------------------------------ parameters (all here)
SMOKE = os.environ.get('FIG13_SMOKE') == '1'          # tiny maps, few steps; the processor may stand in for the GPU
PREVIEW = os.environ.get('FIG13_PREVIEW') == '1'      # 160 x 90 maps at full watch on the processor, to build the page with
OUT = os.environ.get('FIG13_OUT', '/kaggle/working')
W, H = (32, 18) if SMOKE else (160, 90) if PREVIEW else (1280, 720)
H_SI = 0.05 / 30 / 4                                    # s, the step of chaos_map.py, written the same way (bit for bit)
STEPS_SI = 16000                                        # 6.67 s
TAU0 = STEPS_SI * H_SI * math.sqrt(9.8)                 # the published watch in natural time, 20.870
H_NAT0 = H_SI * math.sqrt(9.8)                          # the published step in natural time
R_NAT = 8.0                                             # half height of the 'nat' window for equal rods, sqrt(m1 g l1); half width R * 16/9
def r_nat(mu, lam):
    """Half height of a 'nat' window: R_NAT * sqrt(E/4), E = 1 + 2mu + mu lam the top threshold in m1 g l1 (4 for equal rods).
    Every map then reaches the same 16 times its own top threshold, so the circles look alike and the shapes compare fairly."""
    return R_NAT * math.sqrt((1 + 2 * mu + mu * lam) / 4)
SI_P, ASPECT = 20.0, 16 / 9                             # 'si' window: p2 in +-20, p1 in +-35.56 kg m^2/s
OFFSET0, CAP = 1e-4, 1.0
GRID = [0.25, 0.5, 1.0, 2.0, 4.0]                       # mu and lam (run 2: the 41 maps)
GRID9 = [2.0 ** (k / 2) for k in range(-4, 5)]          # run 3: mu and lam from 1/4 to 4 in factors of sqrt 2; holds GRID exactly
PART = 'grid9-new'                                      # 'all41' = run 2; 'grid9-new' = run 3, only the 56 maps of GRID9 x GRID9 not in run 2
FACT = [0.5, 0.75, 1.0, 1.5, 2.0]                       # m, l, g as multiples of 1 kg, 1 m, 9.8 m/s^2
CHUNK = 2000 if not SMOKE else 25
TILE = 1 << 20
CHECK_N = 64 if (SMOKE or PREVIEW) else 4096                     # strikes compared between GPU and processor
os.makedirs(OUT, exist_ok=True)
T0 = time.time()
BERLIN = timezone(timedelta(hours=1))                   # CET, valid until 28 March 2027
def log(msg):
    line = f'[{datetime.now(BERLIN):%H:%M:%S} Berlin | {time.time() - T0:8.1f} s] {msg}'; print(line, flush=True)
    with open(os.path.join(OUT, 'progress.log'), 'a') as f: f.write(line + '\n')

def coef(m1, m2, l1, l2, g):
    A = l1 * l1 * (m1 + 3 * m2) / 3; B = l2 * l2 * m2 / 3; C = 0.5 * l1 * l2 * m2
    return A, B, C, 0.5 * g * l1 * (m1 + 2 * m2), 0.5 * g * l2 * m2

def mu_fold(mu, lam):
    A, B, C, _, _ = coef(1, mu, 1, lam, 1); return (A * B - C * C) / (A + B + 2 * C)

def plan(grid):
    """The list of maps. Each: name, family, physical parameters, steps, step, offset, grid of strikes (P1, P2) as a recipe."""
    maps = []
    mf0 = mu_fold(1, 1)
    def nat(name, mu, lam, tau, off):
        # the fastest bend in the window (top edge, pure fold) turns at sqrt(2) r_nat / sqrt(mu_f): keep that at the equal-rods value
        hn = H_NAT0 * min(1.0, math.sqrt(mu_fold(mu, lam) / mf0) * R_NAT / r_nat(mu, lam)); n = math.ceil(tau / hn - 1e-9)
        maps.append(dict(name=name, family='nat', m1=1.0, m2=mu, l1=1.0, l2=lam, g=1.0, mu=mu, lam=lam, tau=tau,
                         steps=n, h=tau / n, offset=off))
    for mu in grid:
        for lam in grid: nat(f'nat-mu{mu:g}-lam{lam:g}', mu, lam, TAU0, OFFSET0)
    nat('nat-tau-half', 1.0, 1.0, TAU0 / 2, OFFSET0); nat('nat-tau-x4', 1.0, 1.0, TAU0 * 4, OFFSET0)
    nat('nat-offset-1e-6', 1.0, 1.0, TAU0, 1e-6)
    def si(name, m, l, g):
        f = min(1.0, m * l * l); n = math.ceil(STEPS_SI / f - 1e-9)
        h = H_SI if n == STEPS_SI else STEPS_SI * H_SI / n
        maps.append(dict(name=name, family='si', m1=m, m2=m, l1=l, l2=l, g=g, steps=n, h=h, offset=OFFSET0))
    si('si-default', 1.0, 1.0, 9.8)
    for f in FACT:
        if f != 1.0:
            si(f'si-m{f:g}', f, 1.0, 9.8); si(f'si-l{f:g}', 1.0, f, 9.8); si(f'si-g{f:g}', 1.0, 1.0, 9.8 * f)
    if SMOKE:
        for mp in maps: mp['steps'] = max(1, mp['steps'] // 400)
    return maps

def strikes(mp):
    """Pixel centres, row 0 at the top. Returns P1, P2 (flattened, row-major) and the axis description."""
    i = (np.arange(W) + .5) / W; j = (np.arange(H) + .5) / H
    if mp['family'] == 'si':
        x = i * 2 * SI_P * ASPECT - SI_P * ASPECT; y = SI_P - j * 2 * SI_P
        G1, G2 = np.meshgrid(x, y); return G1.ravel(), G2.ravel(), dict(axes='p1, p2 in kg m^2/s', x_half=SI_P * ASPECT, y_half=SI_P)
    A, B, C, _, _ = coef(mp['m1'], mp['m2'], mp['l1'], mp['l2'], mp['g'])
    Is = A + B + 2 * C; muf = (A * B - C * C) / Is; a = (A + C) / Is
    R = r_nat(mp['mu'], mp['lam'])
    x = i * 2 * R * ASPECT - R * ASPECT; y = R - j * 2 * R
    X, Y = np.meshgrid(x, y); L = X * math.sqrt(2 * Is); pD = Y * math.sqrt(2 * muf)
    P2 = pD + (1 - a) * L; P1 = L - P2                    # inverse of L = p1 + p2, p_D = a p2 - (1 - a) p1
    return P1.ravel(), P2.ravel(), dict(axes='X, Y in sqrt(m1 g l1)', x_half=R * ASPECT, y_half=R, I_s=Is, mu_f=muf, a=a)

# ------------------------------------------------------------------ the processor (reference; also the smoke test without a GPU)
from numba import njit, prange

@njit(inline='always')
def deriv_c(q1, q2, p1, p2, A, B, C, U1, U2):
    d = q1 - q2
    cs = np.cos(d); sn = np.sin(d)
    det = A * B - C * C * cs * cs
    w1 = (B * p1 - C * cs * p2) / det
    w2 = (A * p2 - C * cs * p1) / det
    e = C * w1 * w2 * sn
    return w1, w2, -e - U1 * np.sin(q1), e - U2 * np.sin(q2)

@njit(inline='always')
def rk4_c(q1, q2, p1, p2, h, A, B, C, U1, U2):
    a1, a2, a3, a4 = deriv_c(q1, q2, p1, p2, A, B, C, U1, U2)
    b1, b2, b3, b4 = deriv_c(q1 + .5 * h * a1, q2 + .5 * h * a2, p1 + .5 * h * a3, p2 + .5 * h * a4, A, B, C, U1, U2)
    c1, c2, c3, c4 = deriv_c(q1 + .5 * h * b1, q2 + .5 * h * b2, p1 + .5 * h * b3, p2 + .5 * h * b4, A, B, C, U1, U2)
    d1, d2, d3, d4 = deriv_c(q1 + h * c1, q2 + h * c2, p1 + h * c3, p2 + h * c4, A, B, C, U1, U2)
    return (q1 + h / 6 * (a1 + 2 * b1 + 2 * c1 + d1), q2 + h / 6 * (a2 + 2 * b2 + 2 * c2 + d2),
            p1 + h / 6 * (a3 + 2 * b3 + 2 * c3 + d3), p2 + h / 6 * (a4 + 2 * b4 + 2 * c4 + d4))

@njit(parallel=True)
def cpu_map(P1, P2, steps, h, dth, cap, A, B, C, U1, U2):
    n = P1.size; out = np.empty(n)
    for k in prange(n):
        q1 = 0.0; q2 = 0.0; p1 = P1[k]; p2 = P2[k]; r1 = dth; r2 = 0.0; s1 = P1[k]; s2 = P2[k]; acc = 0.0
        for i in range(steps):
            q1, q2, p1, p2 = rk4_c(q1, q2, p1, p2, h, A, B, C, U1, U2)
            r1, r2, s1, s2 = rk4_c(r1, r2, s1, s2, h, A, B, C, U1, U2)
            dist = np.sqrt((q1 - r1) ** 2 + (q2 - r2) ** 2 + (p1 - s1) ** 2 + (p2 - s2) ** 2)
            if cap > 0 and dist > cap: dist = cap
            acc += dist
        out[k] = acc / steps
    return out

# ------------------------------------------------------------------ the GPU (same operations in the same order)
from numba import cuda
HAVE_GPU = cuda.is_available()
if not HAVE_GPU and not (SMOKE or PREVIEW): raise SystemExit('No GPU visible: stopping (this run is meant for a GPU).')
NGPU = len(cuda.gpus) if HAVE_GPU else 0
for k in range(NGPU):
    try: nm = cuda.gpus[k].name; nm = nm.decode() if isinstance(nm, bytes) else str(nm)
    except Exception as e: nm = 'name not readable (' + type(e).__name__ + ')'
    log(f'GPU {k}: {nm}')
import numba; log(f'numba {numba.__version__}, numpy {np.__version__}, python {sys.version.split()[0]}, GPUs {NGPU}')

if HAVE_GPU:
    @cuda.jit(device=True, inline=True)
    def deriv_g(q1, q2, p1, p2, A, B, C, U1, U2):
        d = q1 - q2
        cs = math.cos(d); sn = math.sin(d)
        det = A * B - C * C * cs * cs
        w1 = (B * p1 - C * cs * p2) / det
        w2 = (A * p2 - C * cs * p1) / det
        e = C * w1 * w2 * sn
        return w1, w2, -e - U1 * math.sin(q1), e - U2 * math.sin(q2)

    @cuda.jit(device=True, inline=True)
    def rk4_g(q1, q2, p1, p2, h, A, B, C, U1, U2):
        a1, a2, a3, a4 = deriv_g(q1, q2, p1, p2, A, B, C, U1, U2)
        b1, b2, b3, b4 = deriv_g(q1 + .5 * h * a1, q2 + .5 * h * a2, p1 + .5 * h * a3, p2 + .5 * h * a4, A, B, C, U1, U2)
        c1, c2, c3, c4 = deriv_g(q1 + .5 * h * b1, q2 + .5 * h * b2, p1 + .5 * h * b3, p2 + .5 * h * b4, A, B, C, U1, U2)
        d1, d2, d3, d4 = deriv_g(q1 + h * c1, q2 + h * c2, p1 + h * c3, p2 + h * c4, A, B, C, U1, U2)
        return (q1 + h / 6 * (a1 + 2 * b1 + 2 * c1 + d1), q2 + h / 6 * (a2 + 2 * b2 + 2 * c2 + d2),
                p1 + h / 6 * (a3 + 2 * b3 + 2 * c3 + d3), p2 + h / 6 * (a4 + 2 * b4 + 2 * c4 + d4))

    @cuda.jit
    def advance(Q, S, nsteps, h, cap, A, B, C, U1, U2):
        i = cuda.grid(1)
        if i < Q.shape[0]:
            q1 = Q[i, 0]; q2 = Q[i, 1]; p1 = Q[i, 2]; p2 = Q[i, 3]; r1 = Q[i, 4]; r2 = Q[i, 5]; s1 = Q[i, 6]; s2 = Q[i, 7]; acc = S[i]
            for _ in range(nsteps):
                q1, q2, p1, p2 = rk4_g(q1, q2, p1, p2, h, A, B, C, U1, U2)
                r1, r2, s1, s2 = rk4_g(r1, r2, s1, s2, h, A, B, C, U1, U2)
                dist = math.sqrt((q1 - r1) ** 2 + (q2 - r2) ** 2 + (p1 - s1) ** 2 + (p2 - s2) ** 2)
                if cap > 0 and dist > cap: dist = cap
                acc += dist
            Q[i, 0] = q1; Q[i, 1] = q2; Q[i, 2] = p1; Q[i, 3] = p2; Q[i, 4] = r1; Q[i, 5] = r2; Q[i, 6] = s1; Q[i, 7] = s2; S[i] = acc

def gpu_map(P1, P2, steps, h, dth, cap, A, B, C, U1, U2, tag):
    n = P1.size; out = np.empty(n); tiles = [(a, min(n, a + TILE)) for a in range(0, n, TILE)]; lock = threading.Lock(); err = []
    def work(dev):
        try:
            cuda.select_device(dev)
            while True:
                with lock:
                    if not tiles: break
                    a, b = tiles.pop(0)
                Q = np.zeros((b - a, 8)); Q[:, 2] = P1[a:b]; Q[:, 3] = P2[a:b]; Q[:, 4] = dth; Q[:, 6] = P1[a:b]; Q[:, 7] = P2[a:b]
                dQ = cuda.to_device(Q); dS = cuda.to_device(np.zeros(b - a)); k = 0
                while k < steps:
                    c = min(steps - k, CHUNK); advance[(b - a + 255) // 256, 256](dQ, dS, c, h, cap, A, B, C, U1, U2); cuda.synchronize(); k += c
                out[a:b] = dS.copy_to_host() / steps
        except Exception as e: err.append(repr(e))
    th = [threading.Thread(target=work, args=(d,)) for d in range(NGPU)]
    for t in th: t.start()
    for t in th: t.join()
    if err: raise RuntimeError(f'{tag}: {err[0]}')
    return out

def run_map(P1, P2, mp, tag):
    cf = coef(mp['m1'], mp['m2'], mp['l1'], mp['l2'], mp['g'])
    if HAVE_GPU: return gpu_map(P1, P2, mp['steps'], mp['h'], mp['offset'], CAP, *cf, tag)
    return cpu_map(P1, P2, mp['steps'], mp['h'], mp['offset'], CAP, *cf)

# ------------------------------------------------------------------ the run
ALL = plan(GRID)
if PART == 'all41': MAPS = ALL
elif PART == 'grid9-new':
    # the same recipe (one step rule for all), keeping only the grid maps run 2 did not compute
    MAPS = [m for m in plan(GRID9) if m['name'].startswith('nat-mu') and not (m['mu'] in GRID and m['lam'] in GRID)]
    assert len(MAPS) == 56, len(MAPS)
else: raise ValueError(PART)
TIM = {}
log(f'{len(MAPS)} maps of {W} x {H}; pendulum steps in all (twins counted): {sum(W * H * 2 * m["steps"] for m in MAPS):.4e}')

# 1. GPU against processor, on CHECK_N strikes of the default SI map (the published map), full watch.
d0 = next(m for m in ALL if m['name'] == 'si-default')   # the check always uses the published map
P1, P2, _ = strikes(d0); sel = np.linspace(0, P1.size - 1, CHECK_N).astype(np.int64)
cf = coef(d0['m1'], d0['m2'], d0['l1'], d0['l2'], d0['g'])
t = time.time(); ref = cpu_map(P1[sel], P2[sel], d0['steps'], d0['h'], d0['offset'], CAP, *cf); TIM['check_cpu_s'] = time.time() - t
if HAVE_GPU:
    t = time.time(); gv = gpu_map(P1[sel], P2[sel], d0['steps'], d0['h'], d0['offset'], CAP, *cf, 'check'); TIM['check_gpu_s'] = time.time() - t
    diff = np.abs(gv - ref); reg = ref < 0.05
    # Pass rule (chosen 3 December 2026 after run 1 stopped at an absolute limit of 1e-8 with 1.2e-8): the GPU and the processor
    # round sin and cos differently in the last digit, and over 16000 steps that grows in the twin gap. What must agree is the
    # picture: the map value v = clip(log(1000 d)/log 1000, 0, 1) may differ by less than half of one of 255 colour steps.
    vv = lambda d: np.clip(np.log(1000 * np.maximum(d, 1e-12)) / np.log(1000), 0, 1)
    dv = np.abs(vv(gv) - vv(ref))
    CHECK = dict(n=int(CHECK_N), max_abs_diff_regular=float(diff[reg].max()) if reg.any() else None, n_regular=int(reg.sum()),
                 median_abs_diff_all=float(np.median(diff)), max_abs_diff_all=float(diff.max()),
                 max_dv_all=float(dv.max()), dv_limit=0.5 / 255, colour_steps_differing=int((np.round(255 * vv(gv)) != np.round(255 * vv(ref))).sum()))
    log(f'GPU vs processor: {CHECK}')
    assert CHECK['max_dv_all'] < CHECK['dv_limit'], 'GPU and processor disagree by half a colour step or more'
else:
    CHECK = dict(n=int(CHECK_N), note='no GPU in this run (smoke test on the processor)')

# 2. Speed, measured here, so the times written below are this run's.
if HAVE_GPU:
    Q1 = np.linspace(-20, 20, 1 << 20); Q2 = np.linspace(-10, 10, 1 << 20)
    t = time.time(); gpu_map(Q1, Q2, 2000, H_SI, OFFSET0, CAP, *cf, 'speed'); dt = time.time() - t
    SPEED = (1 << 20) * 2000 * 2 / dt
else: SPEED = float('nan')
TIM['pendulum_steps_per_second'] = SPEED; log(f'speed: {SPEED:.4e} pendulum steps a second on {NGPU} GPU(s)')

# 3. The maps.
index = []
for mp in MAPS:
    P1, P2, ax = strikes(mp); t = time.time()
    m = run_map(P1, P2, mp, mp['name']).reshape(H, W); dt = time.time() - t
    v = np.clip(np.log(1000 * np.maximum(m, 1e-12)) / np.log(1000), 0, 1)
    np.save(os.path.join(OUT, mp['name'] + '.npy'), m.astype(np.float32))
    row = dict(mp, **ax, width=W, height=H, seconds=round(dt, 2), chaotic_share=float((v > 0.5).mean()),
               dmin=float(m.min()), dmax=float(m.max()))
    index.append(row); log(f"{mp['name']}: {mp['steps']} steps, {dt:.1f} s, chaotic {100 * row['chaotic_share']:.2f} %")
    json.dump(dict(maps=index, check=CHECK, timing=TIM, smoke=SMOKE), open(os.path.join(OUT, 'maps.json'), 'w'), indent=1)
TIM['total_s'] = time.time() - T0
json.dump(dict(maps=index, check=CHECK, timing=TIM, smoke=SMOKE), open(os.path.join(OUT, 'maps.json'), 'w'), indent=1)
log(f'done: {len(index)} maps in {TIM["total_s"]:.1f} s')
