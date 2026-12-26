"""Fig. 10, Wind turbine control: the reference model behind `simulations/wind-turbine.html`.

The setup. A rotor of radius R and inertia J sits in a wind of speed v(t). The blades turn the wind into a torque
tau_aero; the generator brakes with a torque tau_gen that the controller sets from the measured rotor speed w:

    J dw/dt = tau_aero(w, v) - tau_gen                                                                  (1)
    tau_aero = 1/2 rho pi R^2 v^3 c_p(lambda) / w,      lambda = w R / v                                (2)
    c_p = c1 (c2 / li - c4) exp(-c5 / li) + c6 lambda,  1/li = 1/lambda - 0.035   (Heier, pitch 0)      (3)

Two controllers. "Follow the wind": tau_gen = min(tau_max, K_opt w^2). "Hold speed": a PI law about the target
w_ref, tau_gen = clip(tau0 + Kp (w - w_ref) + Ki I, 0, tau_max), dI/dt = w - w_ref, frozen while the torque sits at a
limit and the error pushes further into it (anti-windup). The wind is prescribed: steady, a gust at 30 s, a step at
30 s, or a fixed sum of 16 sines ("turbulent").

Method: the page's own RK4 (h = 10 ms, 120 s) in IEEE float64, run for every slider setting at once with NumPy.

What is stored, for each run, at 5 Hz (601 samples): w, I, theta, E_gen, E_aero, E_wind and s = integral of v.
28 controller settings (follow the wind, and 8 ... 21 rpm in steps of 0.5), 101 mean winds (4 ... 14 m/s), and the
steady wind plus gust, step and turbulent wind with 40 sizes (0.1 ... 4 m/s); a size of 0 is the steady wind.
342 188 runs.

Files: per controller setting cc = 00 (follow) ... 27 (21 rpm)
    wt_cCC.pack   404 blocks, one per (mean wind, wind kind): block k = 4 * i_v0 + kind (0 steady, 1 gust, 2 step,
                  3 turbulent). A block holds its runs (1 steady, else 40 sizes) as zlib-compressed bytes: per run and
                  column, int32 round(value / quantum) differenced twice, all little-endian, then the four bytes of
                  every number grouped (all first bytes, then all second bytes, ...).
    wt_cCC.idx    404 entries of 40 bytes: uint32 offset, uint32 length, SHA-256 of the block. A browser fetches one
                  block by byte range and checks it against this list, which is itself checked against the run's index.
    wind_turbine.json   every parameter, the layout and the checks

Usage: python3 wind_turbine.py [out_dir]        (WT_CTRL=0,15 limits the controller settings, for local tests)"""
import hashlib, json, math, os, struct, sys, time, zlib
import numpy as np

RHO, R, J, TMAX, WN, ZC = 1.225, 40.0, 4.0e6, 1.2e6, 0.6, 0.8
AREA = math.pi * R * R
H, TEND = 0.01, 120.0
STEPS = int(round(TEND / H))
SAVE = 20                                  # steps between stored samples: 5 Hz
NT = STEPS // SAVE + 1                     # 601
PHASES = np.array([3.9276, 5.6374, 4.8738, 1.4150, 1.8860, 5.4887, 0.0331, 5.1599,
                   5.0081, 2.9401, 1.9040, 1.7494, 1.6014, 2.7965, 3.1702, 3.4777])
TF = np.array([0.005 * math.pow(100, q / 15) for q in range(16)])
TA = np.array([math.pow(f, -1 / 3) for f in TF])
TNORM = math.sqrt(sum(a * a / 2 for a in TA))

RPMS = [None] + [8 + 0.5 * i for i in range(27)]        # controller settings; None = follow the wind
V0 = [4 + i / 10 for i in range(101)]
DV = [i / 10 for i in range(1, 41)]
KINDS = ["steady", "gust", "step", "turb"]
COLUMNS = [("om", "rad/s", 1e-5), ("I", "rad", 1e-4), ("th", "rad", 1e-4), ("Eg", "J", 100.0),
           ("Eas", "J", 100.0), ("Ew", "J", 100.0), ("sw", "m", 1e-3)]


def cp(lam):
    """(3), zero where the fit is negative or undefined."""
    with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
        inv = 1 / lam - 0.035
        li = 1 / inv
        v = 0.5176 * (116 / li - 5) * np.exp(-21 / li) + 0.0068 * lam
    return np.where((lam <= 0.05) | (inv <= 0), 0.0, np.maximum(0.0, v))


def optimum():
    """lambda_opt and c_p,max, scanned as the page scans them (steps of 0.001 from 0.5)."""
    ls, l = [], 0.5
    while l <= 14:
        ls.append(l); l += 0.001
    ls = np.array(ls); c = cp(ls); i = int(np.argmax(c))
    return float(ls[i]), float(c[i])


LOPT, CPMAX = optimum()
KOPT = 0.5 * RHO * math.pi * math.pow(R, 5) * CPMAX / math.pow(LOPT, 3)


def tau_aero(w, v):
    return np.where(w > 1e-6, 0.5 * RHO * AREA * v * v * v * cp(w * R / v) / np.maximum(w, 1e-6), 0.0)


def shape(kind, t):
    """The wind's departure from its mean per unit of size."""
    if kind == "gust":
        s = t - 30
        return -0.37 * math.sin(3 * math.pi * s / 10.5) * (1 - math.cos(2 * math.pi * s / 10.5)) if 0 <= s <= 10.5 else 0.0
    if kind == "step":
        return min(1.0, max(0.0, (t - 30) / 2))
    if kind == "turb":
        u = 0.0
        for k in range(16):
            u += TA[k] * math.sin(2 * math.pi * TF[k] * t + PHASES[k])
        return u / TNORM
    return 0.0


def run_batch(kind, v0, dv, rpm, follow):
    """RK4 for a batch of runs. v0, dv: arrays [runs]; rpm: scalar target (ignored if follow).
    Returns (columns, samples, runs)."""
    n = v0.size
    wref = 1.0 if follow else rpm * 2 * math.pi / 60

    def wind(t):
        if kind == "steady":
            return v0
        v = v0 + dv * shape(kind, t)
        return np.maximum(0.5, v) if kind == "turb" else v

    va = wind(0.0)
    tau0 = tau_aero(np.full(n, wref), va)
    dtd = (tau_aero(np.full(n, wref + 1e-4), v0) - tau_aero(np.full(n, wref - 1e-4), v0)) / 2e-4
    Kp = 2 * ZC * WN * J + dtd
    Ki = J * WN * WN

    def rates(v, w, I):
        a = tau_aero(w, v)
        if follow:
            g = np.minimum(TMAX, KOPT * w * w)
            dI = np.zeros(n)
        else:
            e = w - wref
            raw = tau0 + Kp * e + Ki * I
            g = np.minimum(TMAX, np.maximum(0.0, raw))
            dI = np.where(((raw <= 0) & (e < 0)) | ((raw >= TMAX) & (e > 0)), 0.0, e)
        return (a - g) / J, dI, g * w, a * w, 0.5 * RHO * AREA * v * v * v, v, w

    w = LOPT * va / R if follow else np.full(n, wref)
    I = np.zeros(n)
    y = [np.zeros(n) for _ in range(5)]          # E_gen, E_aero, E_wind, s_air, theta
    out = np.empty((len(COLUMNS), NT, n))
    for step in range(STEPS + 1):
        if step % SAVE == 0:
            out[:, step // SAVE] = (w, I, y[4], y[0], y[1], y[2], y[3])
        if step == STEPS:
            break
        t = step * H
        vm, vb = wind(t + H / 2), wind(t + H)
        k1 = rates(va, w, I)
        k2 = rates(vm, w + H / 2 * k1[0], I + H / 2 * k1[1])
        k3 = rates(vm, w + H / 2 * k2[0], I + H / 2 * k2[1])
        k4 = rates(vb, w + H * k3[0], I + H * k3[1])
        w = w + H / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        I = I + H / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        for j in range(5):
            y[j] = y[j] + H / 6 * (k1[j + 2] + 2 * k2[j + 2] + 2 * k3[j + 2] + k4[j + 2])
        va = vb
    return out


def encode(block):
    """block: (runs, columns, samples) float64 -> compressed bytes."""
    q = np.stack([np.round(block[:, c] / COLUMNS[c][2]) for c in range(len(COLUMNS))], axis=1)
    if not np.all(np.abs(q) < 2 ** 29):
        raise ValueError("a value does not fit its quantum")
    q = q.astype(np.int64)
    q = np.diff(np.diff(q, axis=2, prepend=0), axis=2, prepend=0).astype("<i4")
    b = np.frombuffer(q.tobytes(), np.uint8).reshape(-1, 4).T.tobytes()
    return zlib.compress(b, 9)


def decode(data, runs):
    b = np.frombuffer(zlib.decompress(data), np.uint8).reshape(4, -1).T.tobytes()
    q = np.frombuffer(b, "<i4").reshape(runs, len(COLUMNS), NT).astype(np.int64)
    q = np.cumsum(np.cumsum(q, axis=2), axis=2)
    return q * np.array([c[2] for c in COLUMNS])[None, :, None]


def run(out_dir="."):
    t0 = time.time()
    os.makedirs(out_dir, exist_ok=True)
    ctrls = [int(v) for v in os.environ["WT_CTRL"].split(",")] if os.environ.get("WT_CTRL") else range(len(RPMS))
    packs = {c: [None] * (len(V0) * len(KINDS)) for c in ctrls}
    v0 = np.array(V0)
    worst_q = worst_balance = 0.0
    runs = 0
    for c in ctrls:
        follow = RPMS[c] is None
        for kk, kind in enumerate(KINDS):
            nd = 1 if kind == "steady" else len(DV)
            dv = np.zeros(1) if kind == "steady" else np.array(DV)
            vv, dd = np.repeat(v0, nd), np.tile(dv, v0.size)
            out = run_batch(kind, vv, dd, RPMS[c], follow)          # (cols, samples, runs)
            runs += vv.size
            # energy book: what the wind gave = what the generator took + the change of the rotor's kinetic energy
            om, Eg, Ea = out[0], out[3], out[4]
            bal = np.abs(Ea[-1] - Eg[-1] - 0.5 * J * (om[-1] ** 2 - om[0] ** 2)) / Ea[-1]
            worst_balance = max(worst_balance, float(np.max(bal)))
            for i in range(v0.size):
                block = np.moveaxis(out[:, :, i * nd:(i + 1) * nd], 2, 0)          # (runs, cols, samples)
                data = encode(block)
                packs[c][4 * i + kk] = data
                if i % 25 == 0:
                    err = np.abs(decode(data, nd) - block) / np.array([q[2] for q in COLUMNS])[None, :, None]
                    worst_q = max(worst_q, float(err.max()))
        off = 0
        with open(os.path.join(out_dir, "wt_c%02d.pack" % c), "wb") as fp, open(os.path.join(out_dir, "wt_c%02d.idx" % c), "wb") as fi:
            for data in packs[c]:
                fp.write(data)
                fi.write(struct.pack("<II", off, len(data)) + hashlib.sha256(data).digest())
                off += len(data)
        packs[c] = None
        print("controller %d done: %.1f MB, %.0f s" % (c, off / 1e6, time.time() - t0), flush=True)

    total = sum(os.path.getsize(os.path.join(out_dir, f)) for f in os.listdir(out_dir) if f.endswith((".pack", ".idx")))
    checks = dict(runs=runs, energy_balance_worst_relative=worst_balance, readback_worst_in_quanta=worst_q)
    passed = worst_balance < 1e-6 and worst_q <= 0.5 + 1e-6 and runs == len(ctrls) * 101 * 121
    hdr = dict(model="wind_turbine", version=1,
               params=dict(rho=RHO, R=R, J=J, tau_max=TMAX, omega_n=WN, zeta_c=ZC, h=H, t_end=TEND, steps_per_sample=SAVE,
                           samples=NT, lambda_opt=LOPT, cp_max=CPMAX, K_opt=KOPT, rpm=RPMS, v0=[4, 14, 0.1], dv=[0, 4, 0.1],
                           kinds=KINDS),
               columns=[dict(name=n, unit=u, quantum=q) for n, u, q in COLUMNS],
               layout="wt_cCC.pack: blocks 4*i_v0+kind, zlib of byte-grouped int32 second differences; wt_cCC.idx: <II + SHA-256 per block",
               checks=checks, checks_passed=bool(passed), bytes=total, wall_s=round(time.time() - t0, 1))
    json.dump(hdr, open(os.path.join(out_dir, "wind_turbine.json"), "w"), indent=1)
    print(json.dumps(hdr, indent=1))
    return hdr


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else ".")
