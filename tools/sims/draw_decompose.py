"""Fig. 8, Draw and decompose: the reference model behind `simulations/draw-decompose.html`.

The setup. A closed curve in the plane is walked once at constant speed. Its position is one complex number
z = x + i y as a function of the loop phase t (0 ... 2 pi). A chain of arms, each turning a whole number k of times per
loop, is added tip to tail; the last tip draws the curve. Lengths are the page's scale-free units (the presets are
about 1.7 units across); only ratios matter. t is a position around the loop, not a time in seconds.

The equations, in the order the page evaluates them. A preset is a list of points p_j (a parametric curve at 1201
values of its parameter, or 100 points per polygon edge).

    s_i = sum_{j <= i} |p_j - p_(j-1)|,  L = s_last,  sample n at distance n L / (N - 1),  N = 256                (1)
    z_n = r_n - mean(r)                               r_n: the resampled points                                   (2)
    c_k = (1/N) sum_n z_n exp(-2 pi i k n / N),       k = -60 ... 60, k != 0                                      (3)
    z_K(t) = sum_{first K ranks} |c_k| exp(i (k t + arg c_k)),   ranks ordered by |c_k|, largest first            (4)
    e_K = sqrt( (1/N) sum_n |z_K(2 pi n / N) - z_n|^2 )                        measured error                     (5)
    e_P = sqrt( max(0, <|z|^2> - sum_{first K ranks} |c_k|^2) )                Parseval                           (6)

(5) equals (6) because the 120 frequencies are different modulo 256, so their samples are orthogonal. The first and
last sample are both ends of the stroke (step L / (N - 1)), so for a closed curve one point is counted twice.

What is stored, per preset shape (a hand-drawn curve cannot be computed in advance and stays in the browser):
    <shape>.bin       stroke p_j, samples r_n and z_n, the sorted coefficients, and for every K = 1 ... 120:
                      kept, e_P, e_K, kept share in %, outermost drawn radius, overshoot beyond the drawing's box,
                      z_K at the 256 sample times and the error there; L, step, mean, <|z|^2> in the header
    <shape>_full.bin  full[K, i] = z_K(2 pi i / 600), i = 0 ... 600. The row K at phase i is also the tip of arm K
                      (joint K of the chain) at that phase.
    draw_decompose.json   parameters, layout, checks, readable

Binary layout: 4 bytes b"DRD1", uint32 little-endian header length, a JSON header padded with spaces so that the
payload starts on a multiple of 8 bytes, then little-endian float64 arrays in the order of header["arrays"].

Method: closed form in IEEE float64, direct sums in the page's own order of additions (no FFT for the stored values,
no integration, no tolerances). Checks written into the output:
  - the stored coefficients against numpy's FFT; the inverse transform over all 256 frequencies returns the samples;
  - Parseval over all 256 frequencies; e_K against e_P for every shape and K; e_K never grows with K;
  - an ellipse sampled evenly in its parameter has exactly two circles, (a+b)/2 at k = 1 and (a-b)/2 at k = -1;
  - the curve closes (phase 600 equals phase 0).
Also recorded, not a pass criterion: "blend", the largest distance between z_K halfway between two stored phases and
the straight mean of those two (0.0124 units, for the open wave at large K, whose radii fall only as 1/|k|). So a page
must not blend stored phases: it shows the nearest stored phase, or turns the stored arms (amp, phase) itself.
Usage: python3 draw_decompose.py [out_dir]"""
import json, math, os, struct, sys, time
import numpy as np

# ---- parameters, as in the page ----
NS, KMAX, PHASES, EXT_PHASES = 256, 60, 600, 256      # samples; largest |k|; phases of the stored curve; of extR
TAU = 2 * math.pi
NT = 2 * KMAX                                          # number of circles, 120


# Figure eight, square and open wave have radii that are equal by symmetry (mostly c_k and c_-k). The page orders such
# circles by the last bit of a rounded sum, so which is drawn first is rounding noise, and a K that splits them gives
# either of two curves with the same error. So that the stored numbers are the ones the page shows, and the same on every
# machine, the page's order of k for these three shapes (read in Chromium, 25 December 2026) is recorded here. The model
# checks that each recorded order still is largest radius first, to within TIE.
TIE = 1e-9
PAGE_ORDER = dict(
    square="""1 -3 5 -7 9 -11 13 -15 17 2 -2 -1 -19 21 -23 -27 25 -31 29 -6 6 3 -35 33 -39 37 -10 10 -5 -43 -47 41 14
-14 7 -51 45 -55 18 -18 -9 49 -59 22 -22 11 53 -26 26 -13 57 30 -30 15 34 -34 -17 38 -38 19 42 -42 -21
-46 46 23 50 -50 -25 54 -54 27 58 -58 -29 31 -33 35 -37 39 -41 43 -45 47 -49 51 -53 55 -57 59 48 -4 -48
4 60 -8 -52 -60 52 16 8 12 -12 -16 -28 -20 -44 -24 32 -40 44 24 -56 -36 56 40 28 20 36 -32""",
    eight="""1 -1 -2 2 -3 3 -4 4 -6 6 -7 7 -8 8 5 -5 -9 9 12 -12 11 -11 10 -10 13 -13 14 -14 -18 18 17 -17 15 -15 23
-23 16 -16 -24 24 21 -21 -22 22 20 -20 29 -29 -26 26 -30 30 27 -27 -25 25 -28 28 -32 32 31 -31 19 -19
-35 35 33 -33 34 -34 -36 36 37 -37 38 -38 39 -39 40 -40 41 -41 42 -42 43 -43 44 -44 -45 45 -46 46 -47 47
-48 48 -49 49 50 -50 51 -51 52 -52 53 -53 54 -54 -55 55 56 -56 -57 57 58 -58 59 -59 60 -60""",
    wave="""1 -1 -3 3 -2 2 -4 4 -6 6 5 -5 7 -7 8 -8 9 -9 10 -10 -11 11 13 -13 12 -12 14 -14 -15 15 -16 16 -18 18 17
-17 19 -19 20 -20 21 -21 -22 22 -23 23 25 -25 -24 24 -26 26 -27 27 28 -28 30 -30 -29 29 -31 31 32 -32 33
-33 -34 34 -35 35 -37 37 36 -36 -38 38 39 -39 40 -40 -41 41 42 -42 43 -43 44 -44 45 -45 -46 46 -47 47 49
-49 48 -48 -50 50 51 -51 -52 52 53 -53 54 -54 -55 55 56 -56 -57 57 -58 58 -59 59 -60 60""",
)


def param(fx, fy, closed):
    out = []
    for i in range(1201):
        u = (TAU if closed else 1) * i / 1200
        out.append((fx(u), fy(u)))
    return out


def poly(v):
    out = []
    for i in range(len(v)):
        a, b = v[i], v[(i + 1) % len(v)]
        for j in range(100):
            out.append((a[0] + (b[0] - a[0]) * j / 100, a[1] + (b[1] - a[1]) * j / 100))
    out.append((v[0][0], v[0][1]))
    return out


def star():
    v = []
    for i in range(10):
        r, a = (0.36 if i % 2 else 0.9), math.pi / 2 + i * math.pi / 5
        v.append((r * math.cos(a), r * math.sin(a)))
    return poly(v)


SHAPES = {
    "heart": lambda: param(lambda u: 0.85 * math.pow(math.sin(u), 3),
                           lambda u: 0.85 * (13 * math.cos(u) - 5 * math.cos(2 * u) - 2 * math.cos(3 * u) - math.cos(4 * u)) / 16, True),
    "star": star,
    "square": lambda: poly([(0.7, 0.7), (-0.7, 0.7), (-0.7, -0.7), (0.7, -0.7)]),
    "eight": lambda: param(lambda u: 0.85 * math.sin(u), lambda u: 0.85 * math.sin(u) * math.cos(u), True),
    "trefoil": lambda: param(lambda u: 0.3 * (math.sin(u) + 2 * math.sin(2 * u)),
                             lambda u: 0.3 * (math.cos(u) - 2 * math.cos(2 * u)), True),
    "wave": lambda: param(lambda u: -0.85 + 1.7 * u, lambda u: 0.3 * math.sin(3 * TAU * u), False),
}


def resample(pts, n):
    """(1), as resamp() in the page. Returns the samples and the length L."""
    s, tot = [0.0], 0.0
    for i in range(1, len(pts)):
        tot += math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1])
        s.append(tot)
    step, out, j = tot / (n - 1), [pts[0]], 0
    for i in range(1, n):
        target = i * step
        while j < len(s) - 2 and s[j + 1] < target:
            j += 1
        f = min(1.0, (target - s[j]) / (s[j + 1] - s[j])) if s[j + 1] > s[j] else 0.0
        out.append((pts[j][0] + f * (pts[j + 1][0] - pts[j][0]), pts[j][1] + f * (pts[j + 1][1] - pts[j][1])))
    return out, tot


def dft(z):
    """(3), direct sums, sorted by |c_k| (stable, from k = -60 upwards, as the page). Returns [rank, (k, re, im, amp, phase)]."""
    n_s, out = len(z), []
    for k in range(-KMAX, KMAX + 1):
        if k == 0:
            continue
        re = im = 0.0
        for n in range(n_s):
            a = TAU * k * n / n_s
            c, s = math.cos(a), math.sin(a)
            re += z[n][0] * c + z[n][1] * s
            im += z[n][1] * c - z[n][0] * s
        re /= n_s
        im /= n_s
        out.append((k, re, im, math.hypot(re, im), math.atan2(im, re)))
    out.sort(key=lambda q: -q[3])
    return np.array(out, dtype=np.float64)


def chain(coef, t):
    """(4) for every K at once: array [K, len(t), 2]; row K-1 is the sum of the first K arms (also joint K)."""
    ang = coef[:, 0][:, None] * t[None, :] + coef[:, 4][:, None]
    amp = coef[:, 3][:, None]
    return np.stack([np.cumsum(amp * np.cos(ang), axis=0), np.cumsum(amp * np.sin(ang), axis=0)], axis=-1)


def outer_radius(coef, z):
    """The page's extR for every K: farthest sample, or centre distance plus radius of any circle over 256 phases."""
    tt = TAU * np.arange(EXT_PHASES) / EXT_PHASES
    j = chain(coef, tt)
    before = np.concatenate([np.zeros((1, EXT_PHASES, 2)), j[:-1]])
    reach = np.max(np.hypot(before[..., 0], before[..., 1]) + coef[:, 3][:, None], axis=1)
    return np.maximum(np.max(np.hypot(z[:, 0], z[:, 1])), np.maximum.accumulate(reach))


def in_page_order(coef, order):
    """coef reordered as the page shows it; raises unless that order is still largest radius first."""
    row = {int(k): i for i, k in enumerate(coef[:, 0])}
    out = coef[[row[int(k)] for k in order.split()]]
    if len(out) != NT or len({int(k) for k in out[:, 0]}) != NT or np.max(np.diff(out[:, 3])) > TIE:
        raise ValueError("the recorded order is not this shape's order of radii")
    return out


def shape_data(pts, order=""):
    r, length = resample(pts, NS)
    r = np.array(r)
    mx = my = 0.0
    for x, y in r.tolist():
        mx += x
        my += y
    mx /= NS
    my /= NS
    z = r - np.array([mx, my])
    mean_z2 = 0.0
    for x, y in z.tolist():
        mean_z2 += x * x + y * y
    mean_z2 /= NS
    coef = dft(z.tolist())
    if order:
        coef = in_page_order(coef, order)
    tied = int(np.sum(np.abs(np.diff(coef[:, 3])) < TIE))
    n = np.arange(NS)
    zr = chain(coef, TAU * n / NS)
    d = zr - z[None, :, :]
    e = np.hypot(d[..., 0], d[..., 1])
    err = np.sqrt(np.cumsum(d[..., 0] ** 2 + d[..., 1] ** 2, axis=1)[:, -1] / NS)
    kept = np.cumsum(coef[:, 3] * coef[:, 3])
    errp = np.sqrt(np.maximum(0.0, mean_z2 - kept))
    full = chain(coef, TAU * np.arange(PHASES + 1) / PHASES)
    lo, hi = z.min(axis=0), z.max(axis=0)
    over = np.maximum(0.0, np.max(np.concatenate([full - hi, lo - full], axis=-1), axis=(1, 2)))
    return dict(tied=tied, stroke=np.array(pts), r=r, z=z, L=length, mx=mx, my=my, E=mean_z2, coef=coef, zr=zr, e=e, err=err,
                kept=kept, errp=errp, cap=100 * kept / mean_z2, ext=outer_radius(coef, z), over=over, full=full)


def write(path, header, arrays):
    header = dict(header, arrays=[dict(name=n, shape=list(a.shape), dtype="float64", unit=u) for n, a, u in arrays])
    head = json.dumps(header, separators=(",", ":")).encode()
    head += b" " * (-(8 + len(head)) % 8)
    with open(path, "wb") as f:
        f.write(b"DRD1" + struct.pack("<I", len(head)) + head)
        for _, a, _ in arrays:
            f.write(np.ascontiguousarray(a, dtype="<f8").tobytes())


def ellipse_check(a=0.8, b=0.3):
    n = np.arange(NS)
    z = np.stack([a * np.cos(TAU * n / NS), b * np.sin(TAU * n / NS)], axis=1)
    c = dft(z.tolist())
    two = {int(c[0, 0]): c[0, 3], int(c[1, 0]): c[1, 3]}
    d = chain(c, TAU * n / NS)[1] - z
    return max(abs(two.get(1, 0) - (a + b) / 2), abs(two.get(-1, 0) - (a - b) / 2)), float(c[2:, 3].max()), float(np.abs(d).max())


def run(out_dir="."):
    t0 = time.time()
    os.makedirs(out_dir, exist_ok=True)
    P = dict(samples=NS, k_max=KMAX, circles=NT, K=[1, NT, 1], phases=PHASES + 1, extR_phases=EXT_PHASES,
             preset_points="1201 parameter values, or 100 per polygon edge and the closing point")
    base = dict(model="draw_decompose", version=1, params=P)
    worst = dict(fft_coef=0.0, inverse=0.0, parseval=0.0, err_vs_parseval=0.0, err_rise=0.0, closure=0.0, blend=0.0)
    shapes = {}
    k_col = None
    for name, make in SHAPES.items():
        q = shape_data(make(), PAGE_ORDER.get(name, ""))
        coef = q["coef"]
        k_col = coef[:, 0].astype(int)
        zc = q["z"][:, 0] + 1j * q["z"][:, 1]
        C = np.fft.fft(zc) / NS
        worst["fft_coef"] = max(worst["fft_coef"], float(np.max(np.abs(C[k_col % NS] - (coef[:, 1] + 1j * coef[:, 2])))))
        worst["inverse"] = max(worst["inverse"], float(np.max(np.abs(np.fft.ifft(C * NS) - zc))))
        worst["parseval"] = max(worst["parseval"], abs(float(np.sum(np.abs(C) ** 2)) - q["E"]))
        worst["err_vs_parseval"] = max(worst["err_vs_parseval"], float(np.max(np.abs(q["err"] - q["errp"]))))
        worst["err_rise"] = max(worst["err_rise"], float(np.max(np.diff(q["err"]))))
        worst["closure"] = max(worst["closure"], float(np.max(np.abs(q["full"][:, -1] - q["full"][:, 0]))))
        mid = chain(coef, TAU * (np.arange(PHASES) + 0.5) / PHASES)
        worst["blend"] = max(worst["blend"], float(np.max(np.hypot(*np.moveaxis((q["full"][:, 1:] + q["full"][:, :-1]) / 2 - mid, -1, 0)))))
        meta = dict(base, shape=name, L=q["L"], step=q["L"] / (NS - 1), mx=q["mx"], my=q["my"], E=q["E"])
        write(os.path.join(out_dir, name + ".bin"), dict(meta, kind="shape"),
              [("stroke", q["stroke"], "unit"), ("r", q["r"], "unit"), ("z", q["z"], "unit"),
               ("k", coef[:, 0], "turns per loop"), ("re", coef[:, 1], "unit"), ("im", coef[:, 2], "unit"),
               ("amp", coef[:, 3], "unit"), ("phase", coef[:, 4], "rad"),
               ("kept", q["kept"], "unit^2"), ("errP", q["errp"], "unit"), ("err", q["err"], "unit"), ("cap", q["cap"], "%"),
               ("extR", q["ext"], "unit"), ("over", q["over"], "unit"), ("zr", q["zr"], "unit"), ("e", q["e"], "unit")])
        write(os.path.join(out_dir, name + "_full.bin"), dict(meta, kind="full", axes=["K", "phase", "xy"]),
              [("full", q["full"], "unit")])
        rel = {str(K): float(100 * q["err"][K - 1] / math.sqrt(q["E"])) for K in (1, 2, 4, 8, 16, 24, 32, 64, 120)}
        shapes[name] = dict(tied_neighbours=q["tied"], L=q["L"], E=q["E"], first_k=[int(v) for v in k_col[:8]], first_amp=[float(v) for v in coef[:8, 3]],
                            cap_K1=float(q["cap"][0]), relative_error_percent=rel)
    amp_err, others, two_err = ellipse_check()
    checks = dict(worst, ellipse_amp_err=amp_err, ellipse_other_amp_max=others, ellipse_two_circle_err=two_err)
    passed = (worst["fft_coef"] < 1e-12 and worst["inverse"] < 1e-12 and worst["parseval"] < 1e-12
              and worst["err_vs_parseval"] < 1e-9 and worst["err_rise"] < 1e-9 and worst["closure"] < 1e-9
              and max(amp_err, others, two_err) < 1e-12)
    total = sum(os.path.getsize(os.path.join(out_dir, f)) for f in os.listdir(out_dir) if f.endswith(".bin"))
    hdr = dict(base, shapes=shapes, rows=dict(per_K=NT * len(SHAPES), coefficients=NT * len(SHAPES)),
               layout="<shape>.bin: see each header's arrays; <shape>_full.bin: full float64 [K, phase, xy]",
               checks=checks, checks_passed=bool(passed), bytes=total, wall_s=round(time.time() - t0, 1))
    json.dump(hdr, open(os.path.join(out_dir, "draw_decompose.json"), "w"), indent=1)
    print(json.dumps(hdr, indent=1))
    return hdr


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else ".")
