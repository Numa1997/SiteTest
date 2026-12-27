"""Fig. 10, the built-in parameter curves: the runs that the slider grid of wind_turbine.py cannot hold.

The page's curve menu has four examples. In three of them the wind follows a curve, v(t) = p(t - t0); in the fourth the
target speed of the "Hold speed" controller does, w_ref(t) = p(t - t0) 2 pi / 60; t0 = 30 s. The rotor, the torques and the
integrator are those of wind_turbine.py (equations (1) to (3) there), imported and not repeated:

    J dw/dt = tau_aero(w, v(t)) - tau_gen(w, I, t),        dI/dt = w - w_ref(t)   (frozen at a torque limit)

with u = min(1, max(0, t - t0) / T) and, from a to b,

    gust   p = a - 1/2 (b - a) sin(3 pi u) (1 - cos(2 pi u))      (IEC 61400-1 operating gust)
    rise   p = a + (b - a) (1 - cos(pi u)) / 2                    (half-cosine rise)
    line   p = a + (b - a) u
    jerk   p = a + (b - a) u^3 (10 - 15 u + 6 u^2)                (minimum jerk)

Method: the page's RK4 (h = 10 ms, 120 s) in IEEE float64. Each example is stored for both controllers where the page's
text invites the reader to switch; the target-speed curve needs "Hold speed".

Stored, for each run, every second state (20 ms, 6001 samples), nothing rounded and nothing interpolated: w, I, theta,
E_gen, E_aero, E_wind and s = integral of v, as little-endian float64, column after column, in wtc_<key>.bin.
wind_turbine_curves.json describes every run (curve, controller, settings) and holds the checks.

Usage: python3 wind_turbine_curves.py [out_dir]"""
import json, math, os, sys, time
import numpy as np

import wind_turbine as W

__version__ = 1
T0 = 30.0
SAVE = 2                                   # steps between stored samples: 50 Hz, the page's own
NT = W.STEPS // SAVE + 1                   # 6001
COLUMNS = [("om", "rad/s"), ("I", "rad"), ("th", "rad"), ("Eg", "J"), ("Eas", "J"), ("Ew", "J"), ("sw", "m")]

SHAPES = {
    "gust": lambda u, a, b: a - 0.5 * (b - a) * math.sin(3 * math.pi * u) * (1 - math.cos(2 * math.pi * u)),
    "rise": lambda u, a, b: a + (b - a) * (1 - math.cos(math.pi * u)) / 2,
    "line": lambda u, a, b: a + (b - a) * u,
    "jerk": lambda u, a, b: a + (b - a) * u * u * u * (10 - 15 * u + 6 * u * u),
}

# the page's four examples: knob, shape, from a, to b, duration T (s); the other knob as the example sets it
EXAMPLES = [
    dict(knob="v0", shape="gust", a=8.0, b=10.8554, T=10.5, rpm=15.0, v0=None, ctrls=["pi", "opt"]),
    dict(knob="v0", shape="rise", a=7.0, b=14.0, T=10.0, rpm=15.0, v0=None, ctrls=["pi", "opt"]),
    dict(knob="v0", shape="line", a=8.0, b=14.0, T=60.0, rpm=15.0, v0=None, ctrls=["opt", "pi"]),
    dict(knob="rpm", shape="jerk", a=12.0, b=15.5, T=10.0, rpm=12.0, v0=8.0, ctrls=["pi"]),
]


def curve(e, t):
    u = max(0.0, t - T0) / e["T"]
    return SHAPES[e["shape"]](min(1.0, u), e["a"], e["b"])


def solve(e, ctrl, h=W.H):
    """RK4 from t = 0 to 120 s; returns (columns, samples at 20 ms)."""
    every = int(round(SAVE * W.H / h))
    steps = int(round(W.TEND / h))

    def wind(t):
        return curve(e, t) if e["knob"] == "v0" else e["v0"]

    def wref(t):
        return (curve(e, t) if e["knob"] == "rpm" else e["rpm"]) * 2 * math.pi / 60

    def aero(w, v):
        return float(W.tau_aero(np.float64(w), np.float64(v)))

    w0, v_start = wref(0.0), wind(0.0)
    tau0 = aero(w0, v_start)
    mean = e["a"] if e["knob"] == "v0" else e["v0"]              # the wind the gains are designed for
    dtd = (aero(w0 + 1e-4, mean) - aero(w0 - 1e-4, mean)) / 2e-4
    Kp, Ki = 2 * W.ZC * W.WN * W.J + dtd, W.J * W.WN * W.WN

    def rates(t, w, I):
        v = wind(t)
        a = aero(w, v)
        if ctrl == "opt":
            g, dI = min(W.TMAX, W.KOPT * w * w), 0.0
        else:
            err = w - wref(t)
            raw = tau0 + Kp * err + Ki * I
            g = min(W.TMAX, max(0.0, raw))
            dI = 0.0 if (raw <= 0 and err < 0) or (raw >= W.TMAX and err > 0) else err
        return ((a - g) / W.J, dI, g * w, a * w, 0.5 * W.RHO * W.AREA * v * v * v, v, w)

    w = W.LOPT * v_start / W.R if ctrl == "opt" else w0
    I = 0.0
    y = [0.0] * 5                                                 # E_gen, E_aero, E_wind, s_air, theta
    out = np.empty((len(COLUMNS), NT))
    t = 0.0
    for step in range(steps + 1):
        if step % every == 0:
            out[:, step // every] = (w, I, y[4], y[0], y[1], y[2], y[3])
        if step == steps:
            break
        k1 = rates(t, w, I)
        k2 = rates(t + h / 2, w + h / 2 * k1[0], I + h / 2 * k1[1])
        k3 = rates(t + h / 2, w + h / 2 * k2[0], I + h / 2 * k2[1])
        k4 = rates(t + h, w + h * k3[0], I + h * k3[1])
        w += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        I += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        for j in range(5):
            y[j] += h / 6 * (k1[j + 2] + 2 * k2[j + 2] + 2 * k3[j + 2] + k4[j + 2])
        t = (step + 1) * h
    return out


def run(out_dir="."):
    t0 = time.time()
    os.makedirs(out_dir, exist_ok=True)
    runs, worst_balance, worst_halving = [], 0.0, 0.0
    for i, e in enumerate(EXAMPLES):
        for ctrl in e["ctrls"]:
            out = solve(e, ctrl)
            om, Eg, Ea = out[0], out[3], out[4]
            balance = abs(Ea[-1] - Eg[-1] - 0.5 * W.J * (om[-1] ** 2 - om[0] ** 2)) / Ea[-1]
            halving = float(np.max(np.abs(solve(e, ctrl, W.H / 2)[0] - om)))
            worst_balance, worst_halving = max(worst_balance, float(balance)), max(worst_halving, halving)
            key = "ex%d_%s" % (i + 1, ctrl)
            out.astype("<f8").tofile(os.path.join(out_dir, "wtc_%s.bin" % key))
            runs.append(dict(key=key, file="wtc_%s.bin" % key, ctrl=ctrl, knob=e["knob"], shape=e["shape"], a=e["a"], b=e["b"],
                             T=e["T"], rpm=e["rpm"], v0=e["v0"], rpm_min=float(om.min() * 30 / math.pi),
                             rpm_max=float(om.max() * 30 / math.pi), balance=float(balance), step_halving_om=halving))
    # the controller "Hold speed" lets w cross its torque limits, where halving the step changes w at first order in h
    passed = worst_balance < 1e-5 and worst_halving < 1e-4 and len(runs) == 7
    total = sum(os.path.getsize(os.path.join(out_dir, r["file"])) for r in runs)
    hdr = dict(model="wind_turbine_curves", version=__version__,
               params=dict(rho=W.RHO, R=W.R, J=W.J, tau_max=W.TMAX, omega_n=W.WN, zeta_c=W.ZC, h=W.H, t_end=W.TEND, t0=T0,
                           steps_per_sample=SAVE, samples=NT, K_opt=W.KOPT, lambda_opt=W.LOPT),
               columns=[dict(name=n, unit=u) for n, u in COLUMNS],
               layout="wtc_<key>.bin: little-endian float64, column after column, 6001 samples each",
               runs=runs, checks=dict(energy_balance_worst_relative=worst_balance, step_halving_worst_om=worst_halving),
               checks_passed=bool(passed), bytes=total, wall_s=round(time.time() - t0, 1))
    json.dump(hdr, open(os.path.join(out_dir, "wind_turbine_curves.json"), "w"), indent=1)
    print(json.dumps(hdr, indent=1))
    return hdr


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else ".")
