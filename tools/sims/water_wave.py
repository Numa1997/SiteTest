"""Fig. 5, Circular water waves: the reference model behind `simulations/water-wave.html`.

The setup. A cross-section of deep water under one travelling wave. x runs along the direction of travel, z upwards from the calm
surface. Water is incompressible, inviscid and irrotational, the wave is small (linear, or Airy, theory). Lengths are in px of the
page's drawing with 100 px = 1 m; "_m" marks SI metres. g = 9.81 m/s^2.

    velocity potential   phi = (a w / k) e^{kz} sin(kx - wt),        u = dphi/dx,  w_z = dphi/dz                        (1)
    surface              eta = a cos(kx - wt),                       k = 2 pi / lambda                                  (2)
    Laplace              phi_xx + phi_zz = 0       (no water is created or lost)                                        (3)
    kinematic, z = 0     eta_t = phi_z                                                                                  (4)
    dynamic,   z = 0     phi_t + g eta = 0   which forces   w^2 = g k    (deep-water dispersion)                        (5)
    a parcel at (X0, z0): xi = -r sin th, zeta = r cos th, r = a e^{k z0}, th = k X0 - wt  (a circle)                   (6)
    Stokes drift         U_S = w k a^2 e^{2 k z0}  (second order; not drawn)                                            (7)

Symbols here: w is the angular frequency (rad/s), a the amplitude used, a = min(A, 0.9/k), so that the surface never folds
(A is the slider). Phase speed c = f lambda, group speed c_g = c/2 (deep water only).

Two frequency modes, as on the page. Dispersion on: f = sqrt(g k_m) / 2 pi from (5). Dispersion off: f is the slider value, and
then (5) is violated: the picture moves, no water wave would; c_g = c/2 and (7) no longer mean anything.

What is stored, factored (never the product of all sliders):
    common.bin  per lambda (120 ... 400 px in 0.1 px): k_px, k_m, omega, f, T, c, c_g, a_cap = 0.9/k, decay e^{-k 56 j}, j = 0..4
    amp.bin     per (lambda, A = 5 ... 50 px): a, a k, u_S = w k_m a_m^2 (surface), u_surf = a w, crest fraction 1/2 - a k / pi
    free.bin    dispersion off: per f (0.10 ... 1.50 Hz) omega, T; per (lambda, f) c = f lambda / 100
    phase.bin  sin and cos at 3601 angles from 0 to 2 pi: the player blends these for the running phase k X0 - wt (t runs for ever,
               so the figure's positions cannot be tabled outright, but the sine of any angle can)
    water_wave.json   parameters, layout and checks
The player multiplies these numbers; it solves no equation and takes no root.

Binary layout: 4 bytes b"WWV1", uint32 little-endian header length, a JSON header padded with spaces so that the payload starts
on a multiple of 8 bytes, then little-endian float64 arrays in the order of header["arrays"].

Method: closed forms in IEEE float64 (NumPy), no integration. Checks written into the output:
  - the stored numbers against mpmath at 50 digits (corners and 2000 random points);
  - (3), (4), (5) by numerical derivatives of (1), (2) in mpmath; (5) is also shown to fail when dispersion is off;
  - divergence of the velocity zero (incompressible);
  - (6): a parcel's distance from its rest position equals r; a k <= 0.9 everywhere;
  - (7) against the path of a parcel in the full velocity field, integrated with DOP853: the gap shrinks like (a k)^2;
  - the error of linear interpolation between neighbouring lambda nodes (used while a parameter curve moves lambda).
Usage: python3 water_wave.py [out_dir]"""
import json, math, os, struct, sys, time
import numpy as np

# ---- parameters ----
G = 9.81                     # m/s^2
PX_PER_M = 100.0
DZ = 56                      # px between layers
CAP = 0.9                    # largest a k the page draws
LAMBDA = np.arange(1200, 4001) / 10.0          # px, slider 120 ... 400 step 0.1
AMP = np.arange(5, 51, dtype=np.float64)       # px, slider 5 ... 50 step 1
FREQ = np.arange(10, 151) / 100.0              # Hz, slider 0.10 ... 1.50 step 0.01
LAYER = np.arange(5)                           # j
THETA = np.arange(3601) * (2 * math.pi / 3600)  # rad, one turn, both ends


def deep(lam):
    """(2), (5): everything that depends on lambda alone. lam in px."""
    k = 2 * np.pi / lam                        # rad/px
    k_m = k * PX_PER_M
    f = np.sqrt(G * k * PX_PER_M) / (2 * np.pi)
    om = 2 * np.pi * f
    c = f * lam / PX_PER_M
    return dict(k_px=k, k_m=k_m, omega=om, f=f, T=1 / f, c=c, c_g=c / 2, a_cap=CAP / k,
                decay=np.exp(-k[..., None] * DZ * LAYER))


def amplitude(lam, A):
    """Per (lambda, A): the amplitude used and what follows from it with dispersion on."""
    d = deep(lam)
    a = np.minimum(A[None, :], d["a_cap"][:, None])
    a_m = a / PX_PER_M
    om, k, k_m = d["omega"][:, None], d["k_px"][:, None], d["k_m"][:, None]
    return dict(a=a, ak=a * k, stokes=om * k_m * a_m * a_m, u_surf=om * a_m, crest_frac=0.5 - a * k / np.pi)


def phase():
    s, c = np.sin(THETA), np.cos(THETA)
    mid = THETA[:-1] + math.pi / 3600              # where a straight line between nodes is furthest from the curve
    err = max(np.max(np.abs(0.5 * (s[:-1] + s[1:]) - np.sin(mid))), np.max(np.abs(0.5 * (c[:-1] + c[1:]) - np.cos(mid))))
    return s, c, float(err)


def free():
    om = 2 * np.pi * FREQ
    return dict(omega=om, T=1 / FREQ, c=FREQ[None, :] * LAMBDA[:, None] / PX_PER_M)


UNITS = dict(lambda_px="px", A_px="px", f_hz="Hz", theta="rad", sin="", cos="", k_px="rad/px", k_m="rad/m", omega="rad/s", f="Hz", T="s", c="m/s", c_g="m/s",
             a_cap="px", decay="", a="px", ak="", stokes="m/s", u_surf="m/s", crest_frac="")


def write(path, header, arrays):
    header = dict(header, arrays=[dict(name=n, shape=list(a.shape), dtype="float64", unit=UNITS[n]) for n, a in arrays])
    head = json.dumps(header, separators=(",", ":")).encode()
    head += b" " * (-(8 + len(head)) % 8)
    with open(path, "wb") as f:
        f.write(b"WWV1" + struct.pack("<I", len(head)) + head)
        for _, a in arrays:
            f.write(np.ascontiguousarray(a, dtype="<f8").tobytes())


def check_exact(d, am, fr, seed=5):
    import mpmath as mp
    mp.mp.dps = 50
    rng = np.random.default_rng(seed)
    nl, na, nf = LAMBDA.size, AMP.size, FREQ.size
    pts = [(i, j, m) for i in (0, nl - 1) for j in (0, na - 1) for m in (0, nf - 1)]
    pts += [(int(rng.integers(nl)), int(rng.integers(na)), int(rng.integers(nf))) for _ in range(2000)]
    worst = {}

    def see(name, got, exact):
        worst[name] = max(worst.get(name, 0.0), float(abs(mp.mpf(float(got)) - exact) / max(abs(exact), mp.mpf("1e-300"))))

    g, P = mp.mpf("9.81"), mp.mpf(100)
    for i, j, m in pts:
        lam = mp.mpf(int(round(LAMBDA[i] * 10))) / 10
        A, ff = mp.mpf(int(AMP[j])), mp.mpf(int(round(FREQ[m] * 100))) / 100
        k = 2 * mp.pi / lam
        om = mp.sqrt(g * k * P)
        a = min(A, mp.mpf("0.9") / k)
        for name, got, ex in (("k_px", d["k_px"][i], k), ("omega", d["omega"][i], om), ("f", d["f"][i], om / (2 * mp.pi)),
                              ("T", d["T"][i], 2 * mp.pi / om), ("c", d["c"][i], om / (k * P)), ("c_g", d["c_g"][i], om / (2 * k * P)),
                              ("a", am["a"][i, j], a), ("ak", am["ak"][i, j], a * k), ("stokes", am["stokes"][i, j], om * k * P * (a / P) ** 2),
                              ("u_surf", am["u_surf"][i, j], om * a / P), ("omega_free", fr["omega"][m], 2 * mp.pi * ff),
                              ("c_free", fr["c"][i, m], ff * lam / P)):
            see(name, got, ex)
        see("decay", d["decay"][i, 4], mp.e ** (-k * 224))
        see("crest_frac_abs", am["crest_frac"][i, j] + 1, mp.mpf("1.5") - a * k / mp.pi)
    return dict(mpmath_points=len(pts), mpmath_max_rel_err=worst)


def check_field(n=40, seed=7):
    """(3)-(5) by numerical derivatives of the potential (1) and surface (2), in SI, 50 digits."""
    import mpmath as mp
    mp.mp.dps = 50
    rng = np.random.default_rng(seed)
    lap = kin = dyn = div = 0.0
    dyn_free = 0.0
    for _ in range(n):
        lam = mp.mpf(float(rng.uniform(1.2, 4.0)))
        a = mp.mpf(float(rng.uniform(0.05, 0.3)))
        x, z, t = (mp.mpf(float(v)) for v in (rng.uniform(0, 8), rng.uniform(-2, 0), rng.uniform(0, 5)))
        g, k = mp.mpf("9.81"), 2 * mp.pi / lam
        for om, free_mode in ((mp.sqrt(g * k), False), (2 * mp.pi * mp.mpf("0.5"), True)):
            phi = lambda x, z, t: a * om / k * mp.e ** (k * z) * mp.sin(k * x - om * t)
            eta = lambda x, t: a * mp.cos(k * x - om * t)
            dynres = float(abs(mp.diff(lambda s: phi(x, 0, s), t) + g * eta(x, t)) / (g * a))
            if free_mode:
                dyn_free = max(dyn_free, dynres)
                continue
            dyn = max(dyn, dynres)
            scale = a * om * k
            u = lambda x, z: mp.diff(lambda s: phi(s, z, t), x)
            w = lambda x, z: mp.diff(lambda s: phi(x, s, t), z)
            lap = max(lap, float(abs(mp.diff(lambda s: phi(s, z, t), x, 2) + mp.diff(lambda s: phi(x, s, t), z, 2)) / scale))
            # the velocity the page draws, (6) differentiated in time, at the same point
            uu = lambda s: a * om * mp.e ** (k * z) * mp.cos(k * s - om * t)
            ww = lambda s: a * om * mp.e ** (k * s) * mp.sin(k * x - om * t)
            div = max(div, float(abs(mp.diff(uu, x) + mp.diff(ww, z)) / scale))
            kin = max(kin, float(abs(mp.diff(lambda s: eta(x, s), t) - mp.diff(lambda s: phi(x, s, t), 0)) / (a * om)))
            assert abs(u(x, z) - uu(x)) < mp.mpf("1e-20") and abs(w(x, z) - ww(z)) < mp.mpf("1e-20")
    return dict(field_points=n, laplace_rel=lap, divergence_rel=div, kinematic_rel=kin, dynamic_rel=dyn,
                dynamic_rel_dispersion_off_0p5Hz=dyn_free)


def stokes_path(lam_m, ak, z0=0.0, periods=40):
    """Mean forward speed of a parcel followed in the full linear velocity field (DOP853), against (7)."""
    from scipy.integrate import solve_ivp
    k = 2 * np.pi / lam_m
    om = math.sqrt(G * k)
    a = ak / k
    T = 2 * np.pi / om

    def rhs(t, y):
        e = a * om * math.exp(k * y[1])
        ph = k * y[0] - om * t
        return [e * math.cos(ph), e * math.sin(ph)]

    top = lambda t, y: math.sin(k * y[0] - om * t)          # the parcel passes under a crest
    top.direction = -1                                      # phase decreasing through 0 mod 2 pi
    sol = solve_ivp(rhs, (0, periods * T * 1.2), [0.0, z0 + a * math.exp(k * z0)], method="DOP853",
                    rtol=1e-12, atol=1e-14, events=top, max_step=T / 50)
    te, ye = sol.t_events[0], sol.y_events[0]
    keep = te > 0.5 * T
    te, ye = te[keep][:periods], ye[keep][:periods]
    speed = (ye[-1, 0] - ye[0, 0]) / (te[-1] - te[0])
    theory = om * k * a * a * math.exp(2 * k * z0)
    return dict(lambda_m=lam_m, ak=ak, z0_m=z0, path_m_s=float(speed), formula_m_s=theory, rel_gap=float(speed / theory - 1),
                loop_over_T=float((te[1] - te[0]) / T), advance_m=float(ye[1, 0] - ye[0, 0]))


def check_interp():
    """Largest relative error of linear interpolation in lambda, taken at the midpoints of all 2800 intervals."""
    mid = (LAMBDA[:-1] + LAMBDA[1:]) / 2
    a, b = deep(LAMBDA), deep(mid)
    out = {}
    for name in ("k_px", "omega", "f", "T", "c", "a_cap", "decay"):
        lin = (a[name][:-1] + a[name][1:]) / 2
        keep = np.abs(b[name]) > 1e-12
        out[name] = float(np.max(np.abs(lin - b[name])[keep] / np.abs(b[name])[keep]))
    return out


def run(out_dir="."):
    t0 = time.time()
    os.makedirs(out_dir, exist_ok=True)
    d, am, fr = deep(LAMBDA), amplitude(LAMBDA, AMP), free()
    P = dict(g_m_s2=G, px_per_m=PX_PER_M, dz_px=DZ, cap_ak=CAP, lambda_px=[120, 400, 0.1], A_px=[5, 50, 1], f_hz=[0.1, 1.5, 0.01],
             layers=5)
    base = dict(model="water_wave", version=2, params=P)
    write(os.path.join(out_dir, "common.bin"), dict(base, kind="common", axes={"0": "lambda", "decay": ["lambda", "layer"]}),
          [("lambda_px", LAMBDA)] + [(n, d[n]) for n in ("k_px", "k_m", "omega", "f", "T", "c", "c_g", "a_cap", "decay")])
    write(os.path.join(out_dir, "amp.bin"), dict(base, kind="amp", axes=["lambda", "A"]),
          [("lambda_px", LAMBDA), ("A_px", AMP)] + [(n, am[n]) for n in ("a", "ak", "stokes", "u_surf", "crest_frac")])
    write(os.path.join(out_dir, "free.bin"), dict(base, kind="free", axes={"omega": ["f"], "T": ["f"], "c": ["lambda", "f"]}),
          [("lambda_px", LAMBDA), ("f_hz", FREQ), ("omega", fr["omega"]), ("T", fr["T"]), ("c", fr["c"])])
    s, co, blend = phase()
    write(os.path.join(out_dir, "phase.bin"), dict(base, kind="phase", axes=["theta"]), [("theta", THETA), ("sin", s), ("cos", co)])

    c = dict(check_exact(d, am, fr), **check_field())
    c["ak_max"] = float(am["ak"].max())
    c["phase_blend_max_abs_err"] = blend
    # (6): the circle, over every lambda, A and layer at 16 phases
    th = np.linspace(0, 2 * np.pi, 16, endpoint=False)
    r = am["a"][:, :, None] * d["decay"][:, None, :]
    c["circle_max_rel_err"] = float(max(np.max(np.abs(np.hypot(r * np.sin(t), r * np.cos(t)) / r - 1)) for t in th))
    c["stokes_paths"] = [stokes_path(2.6, s) for s in (0.2, 0.1, 0.05)] + [stokes_path(2.6, 0.2, z0=-0.56)]
    c["lambda_interp_max_rel_err"] = check_interp()
    gaps = [p["rel_gap"] for p in c["stokes_paths"][:3]]
    passed = (max(c["mpmath_max_rel_err"].values()) < 2e-13 and c["laplace_rel"] < 1e-20 and c["divergence_rel"] < 1e-20
              and c["kinematic_rel"] < 1e-20 and c["dynamic_rel"] < 1e-20 and c["dynamic_rel_dispersion_off_0p5Hz"] > 0.1
              and c["ak_max"] <= CAP + 1e-12 and c["circle_max_rel_err"] < 1e-14
              and abs(gaps[2]) < abs(gaps[1]) < abs(gaps[0]) and 3 < gaps[0] / gaps[1] < 5
              and max(c["lambda_interp_max_rel_err"].values()) < 1e-4
              and c["phase_blend_max_abs_err"] < 4e-7)
    total = sum(os.path.getsize(os.path.join(out_dir, f)) for f in os.listdir(out_dir) if f.endswith(".bin"))
    rows = dict(common=int(LAMBDA.size), amp=int(LAMBDA.size * AMP.size), free=int(LAMBDA.size * FREQ.size))
    hdr = dict(base, layout="common: per lambda; amp: [lambda, A]; free: omega, T per f and c [lambda, f]; phase: sin, cos per angle", rows=rows, checks=c,
               checks_passed=bool(passed), bytes=total, wall_s=round(time.time() - t0, 1))
    json.dump(hdr, open(os.path.join(out_dir, "water_wave.json"), "w"), indent=1)
    print(json.dumps(hdr, indent=1))
    return hdr


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else ".")
