# Fig. 13, endless eye watch: physics constants, the compiled kernel, energy, the grid of kicks, the colour scale.
# Same pendulum, kick, twin, step and gap test as the Kaggle runs (tools/fig13/eye_time/kaggle_eyetime.py, run eyetime1):
#   start (q1, q2, p1, p2) = (0, 0, p1, p2); twin (1e-4 rad, 0, p1, p2); step h = 2 x 0.05/120 s = 8.333e-4 s;
#   parting step = first step at which the 4-D gap |(q1, q2, p1, p2) - twin| reaches 0.1; parting time t* = step x h.
import ctypes as ct, math, os, subprocess, hashlib
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
m, l, g = 1.0, 1.0, 9.8
a_ = l / 2; I_ = m * l ** 2 / 12
A = m * a_ ** 2 + I_ + m * l ** 2; B = m * a_ ** 2 + I_; C = m * l * a_
U1 = g * (m * a_ + m * l); U2 = g * m * a_
H = 2 * 0.05 / 120                      # s, the step of every Fig. 13 parting-time run (RK4, no projection)
# The endless watch uses half that step with an energy projection after every step (checks of 8 Dec 2026, notes/fig13/eye-live/
# error-control.md): plain RK4 at H loses up to 0.4 % of the energy in 300 s at 600 J and 2.5 % in 2000 s; at H/2 with projection the
# energy holds to 2e-12 and the twin gap agrees with a run at H/8 to 3e-2 in log10 at every energy up to 600 J.
HRUN = H / 2
TWIN = 1e-4                             # rad, the twin's head start in the upper angle
THR = 0.1                               # gap at which the twins count as parted
Mi = np.linalg.inv(np.array([[A, C], [C, B]])); Is = A + B + 2 * C; MU = (A * B - C * C) / Is
TM = np.vstack([np.array([1.0, 1.0]) / math.sqrt(2 * Is), math.sqrt(MU / 2) * (Mi[1] - Mi[0])])   # (X, Y) = TM p at the kick
TI = np.linalg.inv(TM)                                                                              # p = TI (X, Y); K = X^2 + Y^2 (J)
LANE = 16

def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for c in iter(lambda: f.read(1 << 22), b''): h.update(c)
    return h.hexdigest()

def kernel(variant='fast'):
    """Compile (once) and load dp_kernel.c. 'fast': libmvec vector sin/cos (the run). 'exact': scalar libm, no fast-math (checks)."""
    src = os.path.join(HERE, 'dp_kernel.c'); so = os.path.join(os.environ.get('EYELIVE_BUILD', '/tmp'), f'dp_kernel_{variant}_{sha256(src)[:12]}.so')
    if not os.path.exists(so):
        flags = ['-O3', '-march=native', '-mprefer-vector-width=512', '-ffast-math'] if variant == 'fast' else ['-O2']
        subprocess.run(['gcc', *flags, '-fopenmp', '-fPIC', '-shared', src, '-o', so, '-lm'], check=True)
    L = ct.CDLL(so); L.setp(*[ct.c_double(x) for x in (A, B, C, U1, U2)])
    L.advance.argtypes = [ct.c_void_p] * 5 + [ct.c_int64] * 3 + [ct.c_double] * 4; L.setproj.argtypes = [ct.c_int]
    return L

THR_A, THR_B = 1e-3, 1e-2          # the two earlier gap marks that time the growth law

def advance(L, S, TS, k0, nsteps, h=H, thr=THR, T1=None, T2=None, E0=None):
    """Advance the kicks of S (8, n) float64 C-contiguous, TS (n,) int64 (-1 = still together) by nsteps from step k0, in place.
    T1, T2 (n,) int64: first steps at gap 1e-3 and 1e-2 (-1 = not yet), updated in place; scratch arrays when not given."""
    n = S.shape[1]; assert n % LANE == 0 and S.flags.c_contiguous and S.dtype == np.float64 and TS.dtype == np.int64
    if T1 is None: T1 = np.full(n, -1, np.int64)
    if T2 is None: T2 = np.full(n, -1, np.int64)
    if E0 is None: L.setproj(0); E0 = np.zeros(2 * n)               # no projection
    else: L.setproj(1); E0 = np.ascontiguousarray(E0, np.float64); assert E0.shape == (2 * n,)   # energies of pendulum, then twin
    L.advance(S.ctypes.data, TS.ctypes.data, T1.ctypes.data, T2.ctypes.data, E0.ctypes.data, n, int(k0), int(nsteps), float(h), float(thr) ** 2,
              THR_A ** 2, THR_B ** 2)

def growth_ratio(T1, T2, TS):
    """(t3 - t2)/(t2 - t1) of the three gap crossings 1e-3, 1e-2, 1e-1: about 1 = exponential growth (chaos), about 10 = linear (shear).
    NaN where a crossing is missing or two coincide."""
    t1, t2, t3 = (np.where(x >= 0, x, np.nan).astype(float) for x in (T1, T2, TS))
    with np.errstate(invalid='ignore', divide='ignore'): return (t3 - t2) / (t2 - t1)

# A parting counts as SHEAR (two regular orbits drifting apart in phase, not chaos) when the growth ratio is at least SHEAR_R; as CHAOS
# when it is at most CHAOS_R; in between it is marked mixed. Linear growth gives 10 (from 1e-4: (0.0999-0.0099)/(0.0099-0.0009) = 10.0),
# quadratic 3.2, exponential 1.
SHEAR_R, CHAOS_R = 5.0, 2.0

def energy(q1, q2, p1, p2):
    """Total energy (J), zero with both rods hanging still: kinetic 1/2 p^T M^-1 p + potential U1 (1 - cos q1) + U2 (1 - cos q2)."""
    cs = np.cos(q1 - q2); det = A * B - C * C * cs * cs
    return 0.5 * (B * p1 ** 2 - 2 * C * cs * p1 * p2 + A * p2 ** 2) / det + U1 * (1 - np.cos(q1)) + U2 * (1 - np.cos(q2))

def start_state(p1, p2):
    S = np.zeros((8, p1.size)); S[2] = p1; S[3] = p2; S[6] = p1; S[7] = p2; S[4] = TWIN
    return S

# ---------------------------------------------------------------- the colour scale of Fig. 13 (Numa, 8 Dec 2026)
# black = never parted. A parted kick gets s = ln(t*/0.3 s) / ln(10000 s / 0.3 s), clipped to [0, 1];
# colour stops s = 0 #ffe94a (yellow, earliest), s = 0.2 #e8101a (red), s = 1 #400006 (dark red, latest);
# between stops the colour is interpolated linearly in s in linear-light sRGB, then encoded back to sRGB.
T_LO, T_HI = 0.3, 10000.0
STOPS = [(0.0, '#ffe94a'), (0.2, '#e8101a'), (1.0, '#400006')]

def _lin(c): c = c / 255.0; return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def _enc(x): x = np.clip(x, 0, 1); return np.where(x <= 0.0031308, 12.92 * x, 1.055 * x ** (1 / 2.4) - 0.055) * 255.0

def s_of_t(t):
    return np.clip(np.log(np.maximum(t, 1e-9) / T_LO) / math.log(T_HI / T_LO), 0.0, 1.0)

def colour(t):
    """t: parting time in s (NaN = not parted). Returns uint8 (n, 3)."""
    t = np.asarray(t, float); out = np.zeros(t.shape + (3,), np.uint8); p = np.isfinite(t)
    if not p.any(): return out
    s = s_of_t(t[p]); ss = np.array([x for x, _ in STOPS]); cc = np.array([_lin(np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)) for _, h in STOPS])
    lin = np.stack([np.interp(s, ss, cc[:, k]) for k in range(3)], -1)
    out[p] = np.round(_enc(lin)).astype(np.uint8)
    return out

# ---------------------------------------------------------------- the grid of kicks
def grid(N=512, Kmax=600.0):
    """Straightened view: spin X and fold Y in +-sqrt(Kmax) on N x N pixel centres, row 0 = largest Y (as eyetime1's wide grid);
    the kicks are the centres with K = X^2 + Y^2 <= Kmax. With N = 512 and the run's 1536, pixel (i, j) here is pixel (3i + 1, 3j + 1)
    there: the same kick."""
    R = math.sqrt(Kmax); xs = -R + (np.arange(N) + .5) / N * 2 * R
    GX, GY = [a.ravel() for a in np.meshgrid(xs, -xs)]
    sel = np.flatnonzero(GX ** 2 + GY ** 2 <= Kmax)
    X, Y = GX[sel], GY[sel]
    p1 = TI[0, 0] * X + TI[0, 1] * Y; p2 = TI[1, 0] * X + TI[1, 1] * Y
    return sel, X, Y, p1, p2
