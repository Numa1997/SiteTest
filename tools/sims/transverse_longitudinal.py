"""Fig. 4, Transverse and longitudinal waves: the reference model behind
`simulations/Transverse and longitudinal waves.html`.

The setup. A row of particles along a medium 640 px long, each labelled by its rest position X. A source at the left
shakes it at frequency f; every particle repeats the source's motion with a delay X / v. In one row the motion is
across the row (transverse), in the other along it (longitudinal). Lengths are px of the page's medium, time is s.

    xi(X,t) = A sin(kX - wt),      k = 2 pi / lambda,   w = 2 pi f,   v = w / k = f lambda,   T = 1 / f    (1)
    s(X,t)  = A_L sin(kX - wt),    A_L = min(A, c),     c = 0.8 lambda / 2 pi      (the cap: A_L k <= 0.8)  (2)
    x = X + s,   rho / rho0 = 1 / (dx/dX) = 1 / (1 + A_L k cos(kX - wt))           (mass conservation)      (3)
    sin(kX - wt) = sin kX cos wt - cos kX sin wt,   cos(kX - wt) = cos kX cos wt + sin kX sin wt            (4)
    steepest angle of the transverse string: theta = atan(A k)                                              (5)

What is stored (factored, by (4)). Amplitude only multiplies, frequency enters only through the phase wt, so neither
has an axis in the large tables.
    kx_LLL.bin  the wavelengths LLL ... LLL + 9.9 px (kx_390.bin also holds 400.0), float64:
                sin_kx, cos_kx [lambda, point]; points = the particles of every particle number N, then the 215
                points of the drawn transverse curve, then the 65 stops of the drawn shading;
                k, cap, L_over_lambda [lambda]; slope_deg [lambda, A]
    common.bin  the rest positions X of those points and where each N starts; omega and T per frequency;
                sin and cos of wt at 3600 phases
    transverse_longitudinal.json   every parameter, the layout and the checks, readable
The page composes (4) from these, multiplies by A or A_L and adds; it takes no sine, cosine or arctangent.

Binary layout: 4 bytes b"TLW1", uint32 little-endian header length, a JSON header padded with spaces so that the
payload starts on a multiple of 8 bytes, then little-endian float64 arrays in the order of header["arrays"].

Method: closed form in IEEE float64 (NumPy), nothing integrated. Checks written into the output:
  - sin kX, cos kX and (5) against mpmath at 50 digits at random grid points;
  - (4) composed from the tables against sin(kX - wt) taken directly, at many phases;
  - the phase table, linearly blended, against sin and cos taken directly;
  - wave speed: the displacement composed at (X, t) equals the one at (X + f lambda dt, t + dt);
  - small-strain limit: a finite difference of x = X + s reproduces (3), and (3) tends to 1 - ds/dX;
  - the cap: A_L k <= 0.8 everywhere, so particles keep their order.
Usage: python3 transverse_longitudinal.py [out_dir]"""
import json, math, os, struct, sys, time
import numpy as np

# ---- parameters, one entry per slider step ----
LENGTH = 640.0                                   # medium, px
A = np.arange(5, 41, 1, dtype=np.float64)        # amplitude, px, 36 values
F = np.arange(2, 41) / 20                        # frequency, Hz, 0.1 ... 2, 39 values
LAM = np.arange(1000, 4001) / 10                 # wavelength, px, 100 ... 400, 3001 values
N = np.arange(10, 41)                            # particles in a row, 31 values
CAP = 0.8                                        # largest A_L k
N_PHASE = 3600                                   # phase table of wt
PER_FILE = 100                                   # wavelengths per file

PARTICLES = np.concatenate([np.arange(n) * LENGTH / (n - 1) for n in N])      # i * 640 / (N - 1)
N_START = np.concatenate([[0], np.cumsum(N)[:-1]])
CURVE = np.append(np.arange(0, LENGTH + 1, 3), LENGTH)                        # the page's 3 px curve
SHADE = np.arange(65) * LENGTH / 64                                           # the page's gradient stops
X = np.concatenate([PARTICLES, CURVE, SHADE])
PHASE = np.arange(N_PHASE) * (2 * math.pi / N_PHASE)


def tables(lam):
    """For an array of wavelengths: k, sin kX, cos kX, the cap on A_L, 640 / lambda and the slope angle."""
    k = 2 * math.pi / lam
    kx = k[:, None] * X[None, :]
    return dict(k=k, sin_kx=np.sin(kx), cos_kx=np.cos(kx), cap=CAP * lam / (2 * math.pi),
                L_over_lambda=LENGTH / lam, slope_deg=np.arctan(A[None, :] * k[:, None]) * 180 / math.pi)


def write(path, header, arrays):
    header = dict(header, arrays=[dict(name=n, shape=list(a.shape), dtype="float64", unit=u) for n, a, u in arrays])
    head = json.dumps(header, separators=(",", ":")).encode()
    head += b" " * (-(8 + len(head)) % 8)
    with open(path, "wb") as fh:
        fh.write(b"TLW1" + struct.pack("<I", len(head)) + head)
        for _, a, _ in arrays:
            fh.write(np.ascontiguousarray(a, dtype="<f8").tobytes())


def checks(seed=4):
    import mpmath as mp
    mp.mp.dps = 50
    rng = np.random.default_rng(seed)
    worst_trig = worst_slope = 0.0
    for _ in range(3000):
        j, p, a = int(rng.integers(LAM.size)), int(rng.integers(X.size)), int(rng.integers(A.size))
        t = tables(LAM[j:j + 1])
        km = 2 * mp.pi / mp.mpf(1000 + j) * 10
        kx = km * mp.mpf(float(X[p]))
        worst_trig = max(worst_trig, abs(float(mp.mpf(float(t["sin_kx"][0, p])) - mp.sin(kx))),
                         abs(float(mp.mpf(float(t["cos_kx"][0, p])) - mp.cos(kx))))
        deg = mp.atan(mp.mpf(float(A[a])) * km) * 180 / mp.pi
        worst_slope = max(worst_slope, abs(float(mp.mpf(float(t["slope_deg"][0, a])) - deg)))

    wt = rng.uniform(0, 2 * math.pi, 40)
    compose = speed = density = small = order = 0.0
    for j0 in range(0, LAM.size, 500):
        lam = LAM[j0:j0 + 500]
        t = tables(lam)
        k = t["k"][:, None]
        for w in wt:
            direct = np.sin(k * X[None, :] - w)
            composed = t["sin_kx"] * math.cos(w) - t["cos_kx"] * math.sin(w)
            compose = max(compose, float(np.max(np.abs(direct - composed))))
        for f in (0.1, 0.5, 2.0):
            dt = 0.0137
            later = np.sin(k * (X[None, :] + f * lam[:, None] * dt) - (wt[0] + 2 * math.pi * f * dt))
            speed = max(speed, float(np.max(np.abs(later - np.sin(k * X[None, :] - wt[0])))))
        al = np.minimum(A.max(), t["cap"])[:, None]
        order = max(order, float(np.max(al * k)))
        h = 1e-4
        xx = X[None, :]
        fd = 1 / (1 + al * (np.sin(k * (xx + h) - wt[1]) - np.sin(k * (xx - h) - wt[1])) / (2 * h))
        rho = 1 / (1 + al * k * np.cos(k * xx - wt[1]))
        density = max(density, float(np.max(np.abs(fd / rho - 1))))
        eps = 1e-4 / k                                     # A_L k = 1e-4
        rho_small = 1 / (1 + eps * k * np.cos(k * xx - wt[1]))
        small = max(small, float(np.max(np.abs(rho_small - (1 - eps * k * np.cos(k * xx - wt[1]))))))

    mid = PHASE + math.pi / N_PHASE
    blend = max(float(np.max(np.abs((fn(PHASE) + fn(np.roll(PHASE, -1))) / 2 - fn(mid)))) for fn in (np.sin, np.cos))
    return dict(mpmath_points=3000, mpmath_max_err_sin_cos=worst_trig, mpmath_max_err_slope_deg=worst_slope,
                compose_max_diff=compose, phase_table_blend_max_err=blend, wave_speed_max_diff=speed,
                density_fd_max_rel=density, small_strain_max_diff=small, max_strain_AL_k=order)


def run(out_dir="."):
    t0 = time.time()
    os.makedirs(out_dir, exist_ok=True)
    P = dict(length_px=640, A_px=[5, 40, 1], f_hz=[0.1, 2, 0.05], lambda_px=[100, 400, 0.1], N=[10, 40, 1], cap_AL_k=CAP,
             n_phase=N_PHASE, lambda_per_file=PER_FILE, particle_points=int(PARTICLES.size), curve_points=int(CURVE.size),
             shade_points=int(SHADE.size), slider_states=int(A.size * F.size * LAM.size * N.size))
    base = dict(model="transverse_longitudinal", version=1, params=P)
    for i in range(30):
        lo, hi = i * PER_FILE, LAM.size if i == 29 else (i + 1) * PER_FILE
        t = tables(LAM[lo:hi])
        write(os.path.join(out_dir, "kx_%d.bin" % (100 + 10 * i)),
              dict(base, kind="kx", lambda_first=float(LAM[lo]), lambda_step=0.1, n_lambda=hi - lo),
              [("sin_kx", t["sin_kx"], ""), ("cos_kx", t["cos_kx"], ""), ("k", t["k"], "rad/px"), ("cap", t["cap"], "px"),
               ("L_over_lambda", t["L_over_lambda"], ""), ("slope_deg", t["slope_deg"], "deg")])
    write(os.path.join(out_dir, "common.bin"), dict(base, kind="common"),
          [("X", X, "px"), ("N_start", N_START, ""), ("omega", 2 * math.pi * F, "rad/s"), ("T", 1 / F, "s"),
           ("sin_phase", np.sin(PHASE), ""), ("cos_phase", np.cos(PHASE), "")])
    c = checks()
    passed = (c["mpmath_max_err_sin_cos"] < 1e-14 and c["mpmath_max_err_slope_deg"] < 1e-13 and c["compose_max_diff"] < 2e-14
              and c["phase_table_blend_max_err"] < 4e-7 and c["wave_speed_max_diff"] < 1e-13
              and c["density_fd_max_rel"] < 1e-6 and c["small_strain_max_diff"] < 1.1e-8 and c["max_strain_AL_k"] <= CAP + 1e-15)
    total = sum(os.path.getsize(os.path.join(out_dir, f)) for f in os.listdir(out_dir) if f.endswith(".bin"))
    hdr = dict(base, layout="kx_LLL: sin_kx, cos_kx float64 [lambda, point], then k, cap, L_over_lambda [lambda], slope_deg "
               "[lambda, A]; common: see arrays", checks=c, checks_passed=bool(passed), bytes=total,
               wall_s=round(time.time() - t0, 1))
    json.dump(hdr, open(os.path.join(out_dir, "transverse_longitudinal.json"), "w"), indent=1)
    print(json.dumps(hdr, indent=1))
    return hdr


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else ".")
