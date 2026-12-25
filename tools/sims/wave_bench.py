"""Fig. 6, Wave interference bench: the reference model behind `simulations/wave-interference.html`.

Setup. A line medium 800 px long (px is the page's own length unit; nothing physical depends on it). Up to six sine waves
run along it. Wave i has amplitude A (px), frequency f (Hz at s = 1, which also fixes the wave number: 200 px hold f periods),
phase phi (rad) and speed factor s:

    y_i(X, t) = A_i sin(2 pi f_i (X / 200 - s_i t) + phi_i)                                                      (1)
    k_i = 2 pi f_i / 200 px,  omega_i = 2 pi f_i s_i,  lambda_i = 200 px / f_i,  v_i = 200 px/s * s_i
    y(X, t) = sum_i y_i(X, t)                                                            (superposition)          (2)

The spectrum panel is the line spectrum in time at X = 0. Waves with the same nu = f s add as arrows of length A and angle
phi:  A_line = |sum A exp(i phi)|  (for nu = 0 the signal is the constant sum A sin phi).                          (3)

What can be stored. The sliders give 41 amplitudes, 59 frequencies, 126 phases and 41 speeds per wave, t and X are
continuous and there are up to six waves: the combinations cannot be stored. They need not be, because (2) is a sum and (1)
is A times one function of one number, the angle in turns

    u = f X / 200 - f s t + phi / (2 pi),      y_i = A_i sin(2 pi u).                                             (4)

So the stored wave table is sin(2 pi n / N), n = 0 ... N, N = 16000, float32. The player forms u, drops whole turns, reads the
table with a straight line between two entries (`lookup` below is that arithmetic, written out) and multiplies by A. The
multiplication by A, the arithmetic (4) and the sum (2) happen in the browser.
N = 16000 is a multiple of 4000 = 200 px * 20, so that for whole px X and every slider frequency (a multiple of 0.05 Hz)
the space part f X / 200 lands exactly on a table entry.

Error of a sum read from the table. Straight-line blend of a sine: at most (2 pi / N)^2 / 8 = 1.9e-8. float32 rounding of an
entry: at most 3.0e-8. Times the largest amplitude 40 px: 2.0e-6 px per wave, 1.2e-5 px for six waves.

Files (4 bytes of label b"WVB1", uint32 header length, JSON header padded to 8 bytes, then little-endian arrays, each starting
on a multiple of 8 bytes; "offset" in the header counts from the first byte after the header):
    tables.bin   sine [N + 1] float32; the slider values f [59] Hz, phi [126] rad, s [41]; cos phi, sin phi [126] float64
    unit.bin     sin(2 pi f X / 200) [59 frequencies, 801 X] float32: one wave of amplitude 1 at t = 0, phi = 0
    ref_<preset>.bin   the three preset buttons in full: every wave and the sum at X = 0 ... 800 px, 60 instants a second over
                       one period of the pattern, and the spectrum lines
    wave_bench.json    the header of tables.bin with the checks, readable
The presets use the numbers the page computes with. The square preset sets A = 30, 10, 6 and 4.3 px; the 4.3 card shows "4 px"
because its slider has whole steps, but the curve is drawn with 4.3.

Method: closed form in float64 (NumPy), rounded for storage. No integration, so no tolerances.
Checks written into the header: 50-digit mpmath on a sample of stored values; table lookup against (1) over every slider
(f, phi, s); beats (identity, node spacing, period); Gibbs overshoot of the square wave; Parseval's theorem for the spectrum.
Usage: python3 wave_bench.py [out_dir]"""
import json, math, os, struct, sys, time
import numpy as np

# ---- parameters (the page's own units) ----
N = 16000                                     # table entries per turn
L_PX, PER_PX = 800, 200.0                     # length of the medium; px that hold f periods
X = np.arange(L_PX + 1, dtype=float)          # px
F = np.arange(2, 61) / 20.0                   # Hz, frequency slider 0.1 ... 3 step 0.05
PHI = np.arange(126) / 20.0                   # rad, phase slider 0 ... 6.25 step 0.05 (max 6.28 is off the step)
S = np.arange(41) / 20.0                      # speed slider 0 ... 2 step 0.05
A_MAX, MAX_WAVES, FPS = 40.0, 6, 60
PRESETS = {                                   # (A px, f Hz, phi rad, s), exactly as the page's buttons set them
    "one": [(20.0, 1.0, 0.0, 1.0)],
    "beats": [(18.0, 1.0, 0.0, 1.0), (18.0, 1.25, 0.0, 1.0)],
    "square": [(math.floor(30 / n * 10 + 0.5) / 10, n * 2 / 5, 0.0, 1.0) for n in (1, 3, 5, 7)],
}

def sine_table():
    return np.sin(2 * np.pi * np.arange(N + 1) / N).astype(np.float32)

def lookup(T, u):
    """sin(2 pi u) read from the table, exactly as the player does it."""
    p = (u - np.floor(u)) * N
    i = np.minimum(np.floor(p).astype(np.int64), N - 1)
    a = T[i].astype(np.float64)
    return a + (p - i) * (T[i + 1].astype(np.float64) - a)

def exact(A, f, phi, s, X, t):
    """Equation (1) as the page writes it."""
    return A * np.sin(2 * np.pi * f * (X / PER_PX - s * t) + phi)

def period_s(waves):
    """One period of the whole pattern: 1 / gcd of the nu = f s (in microhertz, as the page's `benchRound`)."""
    g = 0
    for _, f, _, s in waves:
        g = math.gcd(g, round(abs(f * s) * 1e6))
    return 1e6 / g if g else 1.0

def lines(waves):
    """Equation (3), one line per distinct nu in order of first appearance."""
    groups = {}
    for A, f, phi, s in waves:
        nu = math.floor(f * s * 1e6 + 0.5) / 1e6
        g = groups.setdefault(nu, [0.0, 0.0])
        g[0] += A * math.cos(phi); g[1] += A * math.sin(phi)
    return (np.array(list(groups)), np.array([abs(g[1]) if nu == 0 else math.hypot(*g) for nu, g in groups.items()]))

def write(path, header, arrays):
    meta, blobs, off = [], [], 0
    for name, a, unit in arrays:
        a = np.ascontiguousarray(a); a = a.astype(a.dtype.newbyteorder("<"))
        meta.append(dict(name=name, shape=list(a.shape), dtype=a.dtype.name, unit=unit, offset=off))
        b = a.tobytes(); b += b"\0" * (-len(b) % 8); blobs.append(b); off += len(b)
    header = dict(header, arrays=meta)
    head = json.dumps(header, separators=(",", ":")).encode()
    head += b" " * (-(8 + len(head)) % 8)
    with open(path, "wb") as fh:
        fh.write(b"WVB1" + struct.pack("<I", len(head)) + head + b"".join(blobs))
    return header

def reference(waves):
    T = period_s(waves); K = int(round(T * FPS)); t = np.arange(K) / FPS
    comp = np.stack([exact(A, f, phi, s, X[None, :], t[:, None]) for A, f, phi, s in waves])   # [wave, frame, X]
    return T, t, comp, comp.sum(axis=0)

# ---- checks ----
def check_mpmath(T32, unit, refs, n=3000, seed=6):
    import mpmath as mp
    mp.mp.dps = 50
    rng = np.random.default_rng(seed); worst = dict(table=0.0, unit=0.0, ref_px=0.0)
    for k in [0, N // 4, N // 2, 3 * N // 4, N] + [int(rng.integers(N + 1)) for _ in range(n)]:
        worst["table"] = max(worst["table"], abs(float(mp.sin(2 * mp.pi * k / N) - mp.mpf(float(T32[k])))))
    for _ in range(n):
        i, j = int(rng.integers(F.size)), int(rng.integers(X.size))
        e = mp.sin(2 * mp.pi * mp.mpf(i + 2) / 20 * j / 200)
        worst["unit"] = max(worst["unit"], abs(float(e - mp.mpf(float(unit[i, j])))))
    for name, (T, t, comp, tot) in refs.items():
        waves = PRESETS[name]
        for _ in range(n // 3):
            k, j = int(rng.integers(t.size)), int(rng.integers(X.size))
            e = mp.fsum(mp.mpf(A) * mp.sin(2 * mp.pi * mp.mpf(f) * (mp.mpf(j) / 200 - mp.mpf(s) * k / FPS) + phi) for A, f, phi, s in waves)
            worst["ref_px"] = max(worst["ref_px"], abs(float(e - mp.mpf(float(np.float32(tot[k, j]))))))
    return dict(points_each=n, **{("mpmath_max_err_" + k): v for k, v in worst.items()})

def check_lookup(T32):
    """Every slider (f, phi, s), at instants and places spread over the running range, amplitude 40 px."""
    f, phi = F[:, None, None, None], PHI[None, :, None, None]; worst, cases = 0.0, 0
    x = np.concatenate([np.arange(0, L_PX + 1, 100.0), [1.3, 399.7, 635.5]])
    for s in S:
        for t in (0.0, 0.0167, 1.234567, 59.9, 3600.0123):
            u = F[:, None, None] * (x[None, None, :] / PER_PX - s * t) + PHI[None, :, None] / (2 * np.pi)
            e = exact(A_MAX, F[:, None, None], PHI[None, :, None], s, x[None, None, :], t)
            worst = max(worst, float(np.max(np.abs(A_MAX * lookup(T32, u) - e)))); cases += e.size
    return dict(lookup_cases=cases, lookup_max_err_px=worst, lookup_bound_one_wave_px=2.0e-6)

def check_beats(refs):
    T, t, comp, tot = refs["beats"]; (A, f1, _, _), (_, f2, _, _) = PRESETS["beats"]
    a1 = 2 * np.pi * f1 * (X[None, :] / PER_PX - t[:, None]); a2 = 2 * np.pi * f2 * (X[None, :] / PER_PX - t[:, None])
    ident = float(np.max(np.abs(tot - 2 * A * np.cos((a1 - a2) / 2) * np.sin((a1 + a2) / 2))))
    env = np.abs(2 * A * np.cos((a1 - a2) / 2))[0]
    nodes = X[(env < 1e-9)]                              # zeros of the envelope at t = 0 inside 0 ... 800 px
    later = sum(exact(a, f, p, s, X, T + 0.1) - exact(a, f, p, s, X, 0.1) for a, f, p, s in PRESETS["beats"])
    return dict(beats_identity_max_err_px=ident, beats_nodes_px=[float(v) for v in nodes], beats_length_px=PER_PX / abs(f1 - f2),
                beats_period_s=1 / abs(f1 - f2), beats_repeat_max_err_px=float(np.max(np.abs(later))))

def check_gibbs():
    theta = np.linspace(0, np.pi / 2, 200001); out = {}
    for terms in (4, 16, 64, 256):
        y = 0
        for m in range(terms):
            y = y + np.sin((2 * m + 1) * theta) / (2 * m + 1)
        out["gibbs_peak_over_step_%d_terms" % terms] = float(np.max(y) / (np.pi / 4))
    out["gibbs_limit_2_Si_pi_over_pi"] = 1.1789797444721675
    tot = sum(exact(A, f, p, s, X, 0.0) for A, f, p, s in PRESETS["square"])
    out["square_preset_peak_px"] = float(np.max(np.abs(tot)))
    out["square_preset_flat_level_px"] = 30 * math.pi / 4
    return out

def check_parseval(refs):
    out = {}
    for name, (T, t, comp, tot) in refs.items():
        nu, A = lines(PRESETS[name]); y0 = tot[:, 0]
        mean_sq = float(np.mean(y0 ** 2))
        from_lines = float(np.sum(np.where(nu == 0, A ** 2, A ** 2 / 2)))
        amp = 2 * np.abs(np.fft.rfft(y0)) / y0.size
        bins = np.rint(nu * T).astype(int)
        rest = np.delete(amp, bins)
        out[name] = dict(mean_square_px2=mean_sq, half_sum_of_line_squares_px2=from_lines,
                         dft_line_max_err_px=float(np.max(np.abs(amp[bins] - A))), dft_elsewhere_max_px=float(np.max(rest)))
    return dict(parseval=out)

def run(out_dir="."):
    t0 = time.time(); os.makedirs(out_dir, exist_ok=True)
    T32 = sine_table()
    unit = np.sin(2 * np.pi * F[:, None] * X[None, :] / PER_PX).astype(np.float32)
    refs = {name: reference(w) for name, w in PRESETS.items()}
    c = dict(check_mpmath(T32, unit, refs), **check_lookup(T32))
    c.update(check_beats(refs)); c.update(check_gibbs()); c.update(check_parseval(refs))
    P = dict(N=N, length_px=L_PX, px_per_f_periods=PER_PX, amplitude_slider_px=[0, 40, 1], f_slider_Hz=[0.1, 3, 0.05],
             phi_slider_rad=[0, 6.25, 0.05], s_slider=[0, 2, 0.05], max_waves=MAX_WAVES, fps=FPS,
             presets={k: [dict(A_px=a, f_Hz=f, phi_rad=p, s=s) for a, f, p, s in w] for k, w in PRESETS.items()})
    base = dict(model="wave_bench", version=1, params=P)
    files = ["tables.bin", "unit.bin"]
    hdr = write(os.path.join(out_dir, "tables.bin"), dict(base, kind="tables", checks=c),
                [("sine", T32, ""), ("f", F, "Hz"), ("phi", PHI, "rad"), ("s", S, ""), ("cos_phi", np.cos(PHI), ""), ("sin_phi", np.sin(PHI), "")])
    write(os.path.join(out_dir, "unit.bin"), dict(base, kind="unit", axes=["f", "X"], X_px=[0, L_PX, 1]), [("y_over_A", unit, "")])
    for name, (T, t, comp, tot) in refs.items():
        nu, A = lines(PRESETS[name]); fn = "ref_%s.bin" % name; files.append(fn)
        write(os.path.join(out_dir, fn), dict(base, kind="ref", preset=name, period_s=T, frames=int(t.size), fps=FPS,
                                              axes=dict(y=["wave", "frame", "X"], y_sum=["frame", "X"]), X_px=[0, L_PX, 1]),
              [("y", comp.astype(np.float32), "px"), ("y_sum", tot.astype(np.float32), "px"), ("nu_line", nu, "Hz"), ("A_line", A, "px")])
    hdr["files"] = sorted(files); hdr["wall_s"] = round(time.time() - t0, 1)
    json.dump(hdr, open(os.path.join(out_dir, "wave_bench.json"), "w"), indent=1)
    total = sum(os.path.getsize(os.path.join(out_dir, f)) for f in os.listdir(out_dir))
    print(json.dumps(dict(files=len(os.listdir(out_dir)), bytes=total, wall_s=hdr["wall_s"], checks=c), indent=1))
    return hdr

if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else ".")
