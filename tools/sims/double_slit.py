"""Fig. 3, Double-slit interference: the reference model behind
`simulations/Interactive Double-Slit Experiment Visualization.html`.

The setup. A barrier with two narrow slits S1 and S2, a distance b apart. A point P lies on an observation line a
distance d beyond the barrier, in the direction alpha from the midpoint of the slits, so P sits d tan(alpha) off the
centre line. Lengths are in px of the page's 600 x 440 drawing (the page's own unit of length; only ratios matter).

    L1 = sqrt((d tan a - b/2)^2 + d^2),   L2 = sqrt((d tan a + b/2)^2 + d^2)                                     (1)
    ds = L2 - L1 = 2 b d tan a / (L1 + L2)                                                                       (2)
    I / I0 = cos^2(pi ds / lambda)                two equal waves                                                (3)
    far field (d >> b):  ds -> b sin a,  bright where b sin(theta_m) = m lambda                                  (4)

(2) follows from L2^2 - L1^2 = 2 b d tan a. It is used because it does not subtract two nearly equal numbers.

What is stored. The wavelength enters only through ds / lambda in (3), so no table has a lambda axis for the geometry.
    geom_bNN.bin   one slit separation b = NN px: L1, L2, ds, float64 [d = 100 ... 300 px, alpha = 0 ... 30 deg]
    curve_bNN.bin  the same b: ds at the 301 directions of the page's Fig. 3b, float64 [d, theta]
    common.bin     what does not depend on d: tan(alpha) and sin(alpha) at the slider's angles, sin(theta) at the
                   301 directions, and per (b, lambda) the bright directions theta_m, their tangents and theta_1
    double_slit.json   every parameter, the layout and the checks, readable
The page multiplies and divides these numbers (ds / lambda, b sin a, d tan a) and takes cos^2 of the result; it
solves no geometry and takes no root.

Binary layout: 4 bytes b"DSL1", uint32 little-endian header length, a JSON header padded with spaces so that the
payload starts on a multiple of 8 bytes, then little-endian float64 arrays in the order of header["arrays"].

Method: closed form in IEEE float64 (NumPy), no integration and no tolerances. Checks written into the output:
  - (1) and (2) against mpmath at 50 digits, on the corners of the grid and 2000 random grid points;
  - L2 - L1 against (2) over the whole grid;
  - alpha = 0 gives ds = 0 exactly (the central maximum, I = 1);
  - known dark and bright fringes: on the line y = d the points with ds = D lie at
    x^2 = D^2 (4 d^2 + b^2 - D^2) / (4 (b^2 - D^2)); (2) evaluated there must give D, for D = lambda/2 and lambda;
  - far-field limit: at d = 1e8 px, ds = b sin a; on the grid the far-field value is never smaller than ds;
  - the same for theta_m: b sin(theta_m) = m lambda.
Usage: python3 double_slit.py [out_dir]"""
import json, math, os, struct, sys, time
import numpy as np

# ---- parameters (px of the page's drawing), one entry per slider step ----
D = np.arange(100, 301, 1, dtype=np.float64)          # distance to the observation line, 201 values
ALPHA_DEG = np.arange(0, 61) * 0.5                    # direction of P, 61 values
B = np.arange(20, 81, 1)                              # slit separation, 61 values
LAMBDA = 8 + 0.5 * np.arange(65)                      # wavelength, 65 values
N_THETA = 301                                         # directions of Fig. 3b, 0 ... 30 deg
DEG = math.pi / 180
ALPHA = ALPHA_DEG * DEG
THETA = (30 * DEG) * np.arange(N_THETA) / 300         # the page's own expression, amax * i / 300
M_MAX = int(math.floor(math.sin(30 * DEG) * B.max() / LAMBDA.min() + 1e-9))   # highest order within 30 deg anywhere


def paths(d, tan_a, b):
    """(1) and (2). Arrays broadcast; returns L1, L2, ds."""
    x = d * tan_a
    L1 = np.hypot(x - b / 2, d)
    L2 = np.hypot(x + b / 2, d)
    return L1, L2, 2 * b * d * tan_a / (L1 + L2)


def write(path, header, arrays):
    header = dict(header, arrays=[dict(name=n, shape=list(a.shape), dtype="float64", unit=u) for n, a, u in arrays])
    head = json.dumps(header, separators=(",", ":")).encode()
    head += b" " * (-(8 + len(head)) % 8)
    with open(path, "wb") as f:
        f.write(b"DSL1" + struct.pack("<I", len(head)) + head)
        for _, a, _ in arrays:
            f.write(np.ascontiguousarray(a, dtype="<f8").tobytes())


def checks(rng_seed=3):
    import mpmath as mp
    mp.mp.dps = 50
    rng = np.random.default_rng(rng_seed)
    pts = [(i, j, k) for i in (0, D.size - 1) for j in (0, 1, ALPHA.size - 1) for k in (0, B.size - 1)]
    pts += [tuple(int(rng.integers(n)) for n in (D.size, ALPHA.size, B.size)) for _ in range(2000)]
    worst_L = worst_ds = 0.0
    for i, j, k in pts:
        d, b = mp.mpf(float(D[i])), mp.mpf(int(B[k]))
        t = mp.tan(mp.mpf(float(ALPHA_DEG[j])) * mp.pi / 180)
        e1 = mp.sqrt((d * t - b / 2) ** 2 + d * d)
        e2 = mp.sqrt((d * t + b / 2) ** 2 + d * d)
        L1, L2, ds = paths(float(D[i]), np.tan(ALPHA[j]), float(B[k]))
        worst_L = max(worst_L, abs(float(mp.mpf(float(L1)) - e1)), abs(float(mp.mpf(float(L2)) - e2)))
        worst_ds = max(worst_ds, abs(float(mp.mpf(float(ds)) - (e2 - e1))))

    direct = central = over_far = 0.0
    for b in B:
        L1, L2, ds = paths(D[:, None], np.tan(ALPHA)[None, :], float(b))
        direct = max(direct, float(np.max(np.abs((L2 - L1) - ds))))
        central = max(central, float(np.max(np.abs(ds[:, 0]))))
        over_far = max(over_far, float(np.max(ds - b * np.sin(ALPHA)[None, :])))

    fringe, n_fringe = 0.0, 0
    for b in B.astype(np.float64):
        for lam in LAMBDA:
            for target in (lam / 2, lam):
                if target >= b:
                    continue
                x = np.sqrt(target ** 2 * (4 * D ** 2 + b ** 2 - target ** 2) / (4 * (b ** 2 - target ** 2)))
                got = paths(D, x / D, b)[2]
                fringe = max(fringe, float(np.max(np.abs(got - target))))
                n_fringe += got.size

    far = 0.0
    for b in (20.0, 80.0):
        far = max(far, float(np.max(np.abs(paths(1e8, np.tan(ALPHA), b)[2] - b * np.sin(ALPHA)))))
    return dict(mpmath_points=len(pts), mpmath_max_err_L_px=worst_L, mpmath_max_err_ds_px=worst_ds,
                direct_subtraction_max_diff_px=direct, central_max_ds_px=central,
                fringe_points=n_fringe, fringe_max_err_px=fringe,
                far_field_at_1e8_px=far, grid_max_ds_minus_far_px=over_far)


def fringes():
    """Bright directions of (4) for every (b, lambda): theta_m in rad and tan(theta_m); NaN beyond the last order."""
    th = np.full((B.size, LAMBDA.size, M_MAX + 1), np.nan)
    th1 = np.full((B.size, LAMBDA.size), np.nan)        # theta_1 = asin(lambda / b), rad
    worst = 0.0
    for i, b in enumerate(B.astype(np.float64)):
        for j, lam in enumerate(LAMBDA):
            top = int(math.floor(math.sin(30 * DEG) * b / lam + 1e-9))
            for m in range(top + 1):
                th[i, j, m] = math.asin(m * lam / b)
                worst = max(worst, abs(b * math.sin(th[i, j, m]) - m * lam))
            if lam <= b:
                th1[i, j] = math.asin(lam / b)
    return th, th1, worst


def run(out_dir="."):
    t0 = time.time()
    os.makedirs(out_dir, exist_ok=True)
    P = dict(d_px=[100, 300, 1], alpha_deg=[0, 30, 0.5], b_px=[20, 80, 1], lambda_px=[8, 40, 0.5],
             theta_deg=[0, 30, 0.1], n_theta=N_THETA, m_max=M_MAX, slider_states=int(D.size * ALPHA.size * B.size * LAMBDA.size),
             geometry_states=int(D.size * ALPHA.size * B.size))
    base = dict(model="double_slit", version=1, params=P)
    tan_a = np.tan(ALPHA)
    for b in B:
        L1, L2, ds = paths(D[:, None], tan_a[None, :], float(b))
        write(os.path.join(out_dir, "geom_b%02d.bin" % b), dict(base, kind="geom", b=int(b), axes=["d", "alpha"]),
              [("L1", L1, "px"), ("L2", L2, "px"), ("ds", ds, "px")])
        curve = paths(D[:, None], np.tan(THETA)[None, :], float(b))[2]
        write(os.path.join(out_dir, "curve_b%02d.bin" % b), dict(base, kind="curve", b=int(b), axes=["d", "theta"]),
              [("ds", curve, "px")])
    th, th1, grating = fringes()
    write(os.path.join(out_dir, "common.bin"), dict(base, kind="common"),
          [("tan_alpha", tan_a, ""), ("sin_alpha", np.sin(ALPHA), ""), ("sin_theta", np.sin(THETA), ""),
           ("theta_m", th, "rad"), ("tan_theta_m", np.tan(th), ""), ("theta_1", th1, "rad")])
    c = checks()
    c["grating_max_err_px"] = grating
    passed = (c["mpmath_max_err_L_px"] < 2e-13 and c["mpmath_max_err_ds_px"] < 1e-13
              and c["direct_subtraction_max_diff_px"] < 5e-13 and c["central_max_ds_px"] == 0.0
              and c["fringe_max_err_px"] < 1e-10 and c["far_field_at_1e8_px"] < 1e-9
              and c["grid_max_ds_minus_far_px"] <= 1e-13 and grating < 1e-12)
    total = sum(os.path.getsize(os.path.join(out_dir, f)) for f in os.listdir(out_dir) if f.endswith(".bin"))
    hdr = dict(base, layout="geom_bNN: L1, L2, ds float64 [d, alpha]; curve_bNN: ds float64 [d, theta]; common: see arrays",
               checks=c, checks_passed=bool(passed), bytes=total, wall_s=round(time.time() - t0, 1))
    json.dump(hdr, open(os.path.join(out_dir, "double_slit.json"), "w"), indent=1)
    print(json.dumps(hdr, indent=1))
    return hdr


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else ".")
