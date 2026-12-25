"""Fig. 7, Phasor sums: the reference model behind `simulations/phasor-sums.html`, computed once on Kaggle.

The setup. N arms joined tip to tail on a flat board. Arm k has length A_k and turns at the constant rate omega_k, starting at the
angle phi_k; the pen sits at the tip of the last one. Nothing has mass, nothing pushes back: the angles are prescribed (kinematics).

    theta_k(t) = omega_k t + phi_k                                                                         (1)
    z(t) = x + i y = sum_k A_k (cos theta_k + i sin theta_k)                                                (2)

Units. Lengths are in the unit circle of the plot (scale-free: only ratios show), omega in rad/s, phi and theta in rad, t in s.

Stored once.
  unit.bin     cos and sin of theta_n = 2 pi n / 65536, float32 [65536, 2]. One arm of any length, rate and starting angle at any
               time is A times a blend of two neighbouring rows at theta = (omega t + phi) mod 2 pi. The page adds the arms itself.
  presets.bin  the closed pen path of each preset, z(i T / 12000), i = 0 .. 12000, float32 [10, 12001, 2], over one closing period.
Each file: 4 bytes of label b"PHS1", uint32 little-endian header length, a JSON header padded with spaces to a multiple of
4 bytes, then the little-endian array. phasor_sums.json is the presets header, readable.

Closing, symmetry, size (integers w_k = round(100 omega_k) over the arms with A_k > 0, as on the page):
    G = gcd(w_k),  g = G / 100 rad/s,  T = 2 pi / g              z(t + T) = z(t)                            (3)
    M = gcd(w_k - w_1),  q = M / gcd(w_1, M)                      z(t + tau) = e^{i w_1 tau / 100} z(t), tau = 2 pi 100 / M   (4)
    <|z|^2> = sum_k A_k^2          (time average over T, all omega_k different)                              (5)

Method: closed form in float64, rounded to float32 for storage (no integration, no tolerances).
Checks written into the output: against 40-digit evaluation (mpmath), closing (3), rotational symmetry (4), mean square
radius (5), cos^2 + sin^2 = 1, and the error of a blended table read against float64.
Usage: python3 phasor_sums.py [out_dir]"""
import json, math, os, struct, sys, time
import numpy as np
import mpmath

PI, TAU = math.pi, 2 * math.pi
N_UNIT = 65536          # angles in the unit table
N_PATH = 12000          # intervals of a preset path: 8 x the page's 1500 samples
# the page's presets, [A, omega / (rad/s), phi / rad]; phases are wrapped into [0, 2 pi) as the page's load() does
PRESETS = {
    "rose3": [[1, 4, -PI / 2], [1, -2, PI / 2]],
    "rose4": [[1, 3, -PI / 2], [1, -1, PI / 2]],
    "rose8": [[1, 5, -PI / 2], [1, -3, PI / 2]],
    "beat": [[1.1, 5, 0], [1.1, 6, 0.1]],
    "trefoil": [[1, 1, 0], [0.5, -2, PI / 2]],
    "star": [[1, 1, 0], [0.5, -4, 0], [0.18, 6, 0]],
    "epicycle": [[1.3, 1, 0], [0.55, 5, 0], [0.22, -9, 0.4]],
    "spirograph": [[1, 1, 0], [0.62, 7, 0], [0.34, -13, 0.5]],
    "galaxy": [[1.1, 1, 0], [0.5, 5, 0], [0.26, -9, 0.4], [0.12, 17, 1.1]],
    "flower": [[1, 1, 0], [0.8, -6, 0], [0.35, 11, 1.1], [0.18, -17, 0.4]],
}

def wrap(v): return math.fmod(math.fmod(v, TAU) + TAU, TAU)

def arms(name): return [[float(a), float(w), wrap(p)] for a, w, p in PRESETS[name]]

def zsum(lst, t):
    """Eq. (2) in float64; t may be an array."""
    t = np.asarray(t, np.float64)
    return sum(a * np.exp(1j * (w * t + p)) for a, w, p in lst)

def structure(lst):
    w = [int(math.floor(om * 100 + 0.5)) for a, om, p in lst if a > 0]
    G = math.gcd(*w) if w else 0
    M = math.gcd(*[x - w[0] for x in w[1:]]) if len(w) > 1 else 0
    q = M // math.gcd(w[0], M) if M else 0
    return dict(n=len(w), G=G, g=G / 100, T=TAU * 100 / G if G else None, M=M, q=q, w1=w[0] if w else 0)

def unit_table():
    th = TAU * np.arange(N_UNIT) / N_UNIT
    return np.stack([np.cos(th), np.sin(th)], axis=1).astype("<f4")

def unit_read(U, theta):
    """The straight-line blend of the two neighbouring rows, in float64: what a player does with unit.bin."""
    u = np.mod(theta, TAU) / TAU * N_UNIT
    n = np.floor(u).astype(np.int64); f = (u - n)[:, None]
    return U[n % N_UNIT].astype(np.float64) * (1 - f) + U[(n + 1) % N_UNIT].astype(np.float64) * f

def write(path, hdr, arr):
    hb = json.dumps(hdr, separators=(",", ":")).encode()
    hb += b" " * ((-(8 + len(hb))) % 4)
    with open(path, "wb") as f:
        f.write(b"PHS1"); f.write(struct.pack("<I", len(hb))); f.write(hb); f.write(arr.tobytes())

def run(out_dir="."):
    t0 = time.time(); os.makedirs(out_dir, exist_ok=True)
    mpmath.mp.dps = 40
    U = unit_table()
    rng = np.random.default_rng(7)
    P = np.zeros((len(PRESETS), N_PATH + 1, 2), "<f4")
    rows, chk = [], dict(mpmath_max_diff=0.0, stored_path_max_diff=0.0, closing_max_diff=0.0, symmetry_max_diff=0.0, mean_square_max_diff=0.0)
    for i, name in enumerate(PRESETS):
        lst = arms(name); s = structure(lst); T = s["T"]
        t = np.arange(N_PATH + 1) * (T / N_PATH); z = zsum(lst, t)
        P[i, :, 0], P[i, :, 1] = z.real, z.imag
        chk["stored_path_max_diff"] = max(chk["stored_path_max_diff"], float(np.abs(P[i, :, 0] + 1j * P[i, :, 1].astype(np.float64) - z).max()))
        for k in range(0, N_PATH + 1, 97):                       # independent evaluation, 40 digits
            ex = mpmath.fsum([a * mpmath.expj(mpmath.mpf(w) * mpmath.mpf(float(t[k])) + mpmath.mpf(p)) for a, w, p in lst])
            chk["mpmath_max_diff"] = max(chk["mpmath_max_diff"], float(abs(ex - mpmath.mpc(float(z[k].real), float(z[k].imag)))))
        ts = rng.uniform(0, T, 1000)
        chk["closing_max_diff"] = max(chk["closing_max_diff"], float(np.abs(zsum(lst, ts + T) - zsum(lst, ts)).max()))
        if s["M"]:
            tau = TAU * 100 / s["M"]
            chk["symmetry_max_diff"] = max(chk["symmetry_max_diff"], float(np.abs(zsum(lst, ts + tau) - np.exp(1j * s["w1"] / 100 * tau) * zsum(lst, ts)).max()))
        E = sum(a * a for a, w, p in lst); zz = z[:-1]           # one period, end point not counted twice
        ms = float(np.mean(np.abs(zz) ** 2))
        chk["mean_square_max_diff"] = max(chk["mean_square_max_diff"], abs(ms - E))
        rows.append(dict(name=name, arms=lst, G=s["G"], g=s["g"], T_s=T, M=s["M"], q=s["q"], n_arms=len(lst), sum_A=sum(a for a, w, p in lst),
                         sum_A2=E, mean_abs_z=float(np.mean(np.abs(zz))), mean_abs_z2=ms, max_abs_z=float(np.abs(z).max())))
    th = rng.uniform(-1000, 1000, 1_000_000)
    exact = np.stack([np.cos(th), np.sin(th)], axis=1)
    chk["unit_read_max_diff"] = float(np.abs(unit_read(U, th) - exact).max())
    chk["unit_stored_max_diff"] = float(np.abs(U.astype(np.float64) - np.stack([np.cos(TAU * np.arange(N_UNIT) / N_UNIT), np.sin(TAU * np.arange(N_UNIT) / N_UNIT)], axis=1)).max())
    chk["unit_circle_max_diff"] = float(np.abs(np.sum(U.astype(np.float64) ** 2, axis=1) - 1).max())
    limits = dict(mpmath_max_diff=1e-12, stored_path_max_diff=3e-7, closing_max_diff=1e-11, symmetry_max_diff=1e-11,
                  mean_square_max_diff=1e-12, unit_read_max_diff=2e-7, unit_stored_max_diff=6e-8, unit_circle_max_diff=2e-7)
    passed = all(chk[k] <= v for k, v in limits.items())
    write(os.path.join(out_dir, "unit.bin"), dict(model="phasor_sums", version=1, kind="unit", shape=[N_UNIT, 2], dtype="float32",
          columns=["cos", "sin"], formula="theta_n = 2 pi n / 65536", read="A * blend of rows n, n+1 at theta = (omega t + phi) mod 2 pi"), U)
    hdr = dict(model="phasor_sums", version=1, kind="presets", shape=[len(PRESETS), N_PATH + 1, 2], dtype="float32", columns=["x", "y"],
               units="unit circle of the plot; t in s; omega in rad/s; phi in rad", formula="z(i T / 12000) = sum A exp(i (omega t_i + phi))",
               arm_columns=["A", "omega_rad_per_s", "phi_rad"], presets=rows, checks=chk, check_limits=limits, checks_passed=passed)
    write(os.path.join(out_dir, "presets.bin"), hdr, P)
    json.dump(hdr, open(os.path.join(out_dir, "phasor_sums.json"), "w"), indent=1)
    total = sum(os.path.getsize(os.path.join(out_dir, f)) for f in ("unit.bin", "presets.bin", "phasor_sums.json"))
    print(json.dumps(dict(bytes=total, checks=chk, checks_passed=passed, wall_s=round(time.time() - t0, 1),
          presets=[{k: r[k] for k in ("name", "g", "T_s", "q", "sum_A2", "mean_abs_z", "max_abs_z")} for r in rows]), indent=1))
    if not passed: raise SystemExit("phasor_sums: a check is over its limit")
    return hdr

if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else ".")
