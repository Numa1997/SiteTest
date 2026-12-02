"""Step 4, test A (2 Dec 2026): the cell-crossing noise of the foam's stress force, a known-answer test. Kaggle CPU.
    python3 tools/spill/step4_noiseA.py OUTDIR        (env SUBRUN = "smoke" or "full")

A periodic box of foam only (no stout, no glass, no gravity), L = 36 mm on every side, filled with head particles seeded as
stout_jax.seed_head does (2 x 2 x 2 per cell, sideways jitter 0.3 hl, particle volume hl^3), every particle at yield
(be = diag(a, 1/a, 1), s = tau_y) and moving at one uniform velocity U e, e = (1, 0.37, 0.21) / norm. The exact solution is a rigid
translation: no strain rate, no plastic work. Each step, in the solver's order (stout_jax.Stout.step, head_mode "evp"): APIC P2G of
mass and momentum and the stress force F_f = -sum_p V_p tau_p . grad w_fp; u = P / M; kick u += dt F / max(M, m_floor),
m_floor = 0.05 rho_h dx^3; exact periodic projection (FFT of the MAC Laplacian, constant density); G2P v_p = sum w u,
C_p = sum u grad w; x += dt v; return map stout_jax.evp_return_map(be, C, dt); plastic work V s gp dt booked.
Weights: "lin" = the solver's trilinear MAC weights (stout_jax.Stout._corners, 8 faces); "quad" = quadratic B-spline (27 faces).
Runs: weights x dx {3, 1.5 mm} x U {0, 0.05, 0.10 m/s} x dt {fixed 7.67e-4 s, rule min(2e-3, 0.8 dx / U, 0.40 dx / c_s)}, T = 0.8 s.

Marks (fixed 2 Dec 2026, before any run). q = booked plastic work / (box volume x T) in W/m^3; q_net = q(U) - q(0), same weights,
dx and dt. Slosh scale: 0.74 mJ in 0.8 s in 9.1e-5 m^3 = 10.2 W/m^3.
  A0 the speed-0 control: report raw (a static jittered block may feel a spurious force; that is not the cell-crossing noise).
  A1 (confirms the candidate) on "lin", fixed dt: q_net(0.10) / q_net(0.05) in [1.6, 2.4] at each dx, and q_net(1.5 mm) / q_net(3 mm)
     in [1.6, 2.4] at each U (speed / dx within 20 %).
  A2 (refutes it) on "lin", fixed dt: q_net(1.5 mm, 0.10 m/s) < 0.1 W/m^3 (1 % of the slosh scale).
  Neither: stop and report the raw numbers.
  Q  (bears on the fix; reported, not a gate): q_net of "quad" over q_net of "lin" at 1.5 mm, 0.10 m/s, fixed dt.
"""
import json, os, sys, time, math, datetime, traceback
import numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else "/kaggle/working"
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools", "fig12", "kaggle"))
import jax  # noqa: E402
jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp  # noqa: E402
from jax import lax  # noqa: E402
import stout_jax as SJ  # noqa: E402
F32, F64, I32 = jnp.float32, jnp.float64, jnp.int32
SUB = os.environ.get("SUBRUN", "smoke"); VOUT = os.path.join(OUT, "noiseA"); os.makedirs(VOUT, exist_ok=True); T0 = time.time()
L = 0.036; RHO = SJ.RHO_HEAD; G = SJ.G_HEAD; TY = SJ.TAU_Y; CS = math.sqrt(G / RHO)
E = np.array([1.0, 0.37, 0.21]); E = E / np.linalg.norm(E)


def say(m):
    line = f"[{datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M:%S')} UTC | +{time.time() - T0:7.1f} s] {m}"
    print(line, flush=True); open(os.path.join(VOUT, f"progress_{SUB}.log"), "a").write(line + "\n")


def be_at_yield():
    """a with G sqrt(0.5 |dev diag(a, 1/a, 1)|^2) = tau_y, by bisection in float64."""
    s = lambda a: G * math.sqrt(0.5 * sum(v * v for v in (np.array([a, 1 / a, 1.0]) - (a + 1 / a + 1) / 3)))
    lo, hi = 1.0, 1.5
    for _ in range(200):
        mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if s(mid) < TY else (lo, mid)
    return lo


def seed(n, ppc=2, seed=2):
    dx = L / n; hl = dx / ppc; xs = hl * (np.arange(n * ppc) + 0.5)
    X, Y, Z = np.meshgrid(xs, xs, xs, indexing="ij"); P = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1)
    rng = np.random.default_rng(seed); P[:, :2] += rng.uniform(-0.3 * hl, 0.3 * hl, (len(P), 2))   # as seed_head: sideways only
    return P, hl ** 3


def nodes(g, comp, kind):
    """g = X / dx (N, 3). Face comp sits at (i + off) dx, off = 0.5 except 0 along comp. Returns idx (K, N, 3) unwrapped, w (K, N),
    gw (K, N, 3) = grad w * dx, the face position minus the particle's in units of dx (K, N, 3)."""
    off = jnp.full(3, 0.5, F32).at[comp].set(0.0); gg = g - off
    if kind == "lin":   # exactly stout_jax.Stout._corners and its gradient (p2g_evp, g2p)
        base = jnp.floor(gg).astype(I32); fr = gg - base
        cf = jnp.asarray(np.array([(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)], np.float32))[:, None, :]
        wv = jnp.where(cf > 0, fr[None], 1 - fr[None]); sg = 2.0 * cf - 1.0
        w = wv[..., 0] * wv[..., 1] * wv[..., 2]
        gw = jnp.stack([sg[..., 0] * wv[..., 1] * wv[..., 2], wv[..., 0] * sg[..., 1] * wv[..., 2], wv[..., 0] * wv[..., 1] * sg[..., 2]], -1)
        idx = base[None] + cf.astype(I32); d = cf - fr[None]
        return idx, w, gw, d
    base = jnp.floor(gg - 0.5).astype(I32); fx = gg - base                          # fx in [0.5, 1.5)
    W1 = [0.5 * (1.5 - fx) ** 2, 0.75 - (fx - 1.0) ** 2, 0.5 * (fx - 0.5) ** 2]      # quadratic B-spline (Jiang et al. 2016, eq. 123)
    D1 = [fx - 1.5, -2.0 * (fx - 1.0), fx - 0.5]
    ks = np.array([(a, b, c) for a in range(3) for b in range(3) for c in range(3)], np.int32)
    wv = jnp.stack([jnp.stack([W1[k[a]][:, a] for a in range(3)], -1) for k in ks], 0)   # (27, N, 3)
    dv = jnp.stack([jnp.stack([D1[k[a]][:, a] for a in range(3)], -1) for k in ks], 0)
    w = wv[..., 0] * wv[..., 1] * wv[..., 2]
    gw = jnp.stack([dv[..., 0] * wv[..., 1] * wv[..., 2], wv[..., 0] * dv[..., 1] * wv[..., 2], wv[..., 0] * wv[..., 1] * dv[..., 2]], -1)
    idx = base[None] + jnp.asarray(ks)[:, None, :]; d = jnp.asarray(ks, F32)[:, None, :] - fx[None]
    return idx, w, gw, d


def make(n, kind, dt, nsteps):
    dx = L / n; mfloor = 0.05 * RHO * dx ** 3; N3 = n ** 3
    k = 2 * np.pi * np.fft.fftfreq(n, d=dx); lam = sum(-(2 - 2 * np.cos(np.meshgrid(k, k, k, indexing="ij")[a] * dx)) / dx ** 2 for a in range(3))
    lam[0, 0, 0] = 1.0; lam = jnp.asarray(lam)
    flat = lambda idx: ((idx[..., 0] % n) * n + idx[..., 1] % n) * n + idx[..., 2] % n

    def project(u):   # exact periodic MAC projection: div u = 0 to round-off (face c, index i sits at the low side of cell i)
        div = sum((jnp.roll(u[a], -1, a) - u[a]) / dx for a in range(3))
        p = jnp.real(jnp.fft.ifftn(jnp.fft.fftn(div) / lam)); p = p - jnp.mean(p)
        return [u[a] - (p - jnp.roll(p, 1, a)) / dx for a in range(3)]

    def step(c, _):
        X, V, C, be, m, Vp = c["X"], c["V"], c["C"], c["be"], c["m"], c["Vp"]
        g = X / dx; tau = SJ.sym_unpack(SJ.evp_tau(be)); u, M, F, Wk = [], [], [], []
        for a in range(3):
            idx, w, gw, d = nodes(g, a, kind); fl = flat(idx).reshape(-1)
            mom = (m[None] * w * (V[None, :, a] + jnp.sum(C[None, :, a, :] * d * dx, -1))).reshape(-1)
            fd = (-Vp[None] * jnp.sum(tau[None, :, a, :] * gw, -1) / dx).reshape(-1)
            Mf = jnp.zeros(N3, F32).at[fl].add((m[None] * w).reshape(-1)); Pf = jnp.zeros(N3, F32).at[fl].add(mom)
            Ff = jnp.zeros(N3, F32).at[fl].add(fd)
            ua = jnp.where(Mf > 0, Pf / jnp.where(Mf > 0, Mf, 1.0), 0.0)
            un = ua + dt * Ff / jnp.maximum(Mf, mfloor)
            Wk.append(jnp.sum((Ff * 0.5 * (ua + un)).astype(F64)) * dt)              # kick work on the grid (J)
            u.append(un.reshape(n, n, n)); M.append(Mf); F.append(Ff)
        u = project(u)
        vs, Cs = [], []
        for a in range(3):
            idx, w, gw, d = nodes(g, a, kind); val = u[a].reshape(-1)[flat(idx)]
            vs.append(jnp.sum(w * val, 0)); Cs.append(jnp.sum(val[..., None] * gw, 0) / dx)
        Vn = jnp.stack(vs, -1); Cn = jnp.stack(Cs, 1); Xn = jnp.mod(X + dt * Vn, L)
        ben, yl, gp, s_new, det, res = SJ.evp_return_map(be, Cn, dt)
        epl = jnp.sum(jnp.where(yl, Vp.astype(F64) * s_new.astype(F64) * gp.astype(F64), 0.0)) * dt
        dv = Vn - jnp.mean(Vn, 0)
        out = dict(epl=epl, wk=Wk[0] + Wk[1] + Wk[2], ny=jnp.sum(yl, dtype=I32), smax=jnp.max(s_new), smean=jnp.mean(s_new),
                   dvrms=jnp.sqrt(jnp.mean(jnp.sum(dv * dv, -1))), crms=jnp.sqrt(jnp.mean(jnp.sum(Cn * Cn, (1, 2)))),
                   ke=0.5 * jnp.sum(m.astype(F64) * jnp.sum(Vn.astype(F64) ** 2, -1)), res=jnp.max(res))
        return dict(c, X=Xn.astype(F32), V=Vn.astype(F32), C=Cn.astype(F32), be=ben), out

    return jax.jit(lambda c: lax.scan(step, c, None, length=nsteps))


def run(kind, n, U, dtmode, T):
    dx = L / n; P, vol = seed(n); N = len(P)
    dt = 7.67e-4 if dtmode == "fixed" else min(2e-3, 0.8 * dx / max(U, 1e-12), 0.40 * dx / CS)
    nsteps = int(math.ceil(T / dt)); a = be_at_yield()
    be = jnp.tile(jnp.asarray([a, 1 / a, 1.0, 0, 0, 0], F32), (N, 1))
    c = dict(X=jnp.asarray(P, F32), V=jnp.tile(jnp.asarray(U * E, F32), (N, 1)), C=jnp.zeros((N, 3, 3), F32), be=be,
             m=jnp.full(N, RHO * vol, F32), Vp=jnp.full(N, vol, F32))
    s0 = float(SJ.evp_tau(be[:1])[0, 0]); t = time.time()
    c, o = make(n, kind, dt, nsteps)(c); o = {k_: np.asarray(v) for k_, v in o.items()}
    Ept = float(o["epl"].sum()); q = Ept / (L ** 3 * nsteps * dt)
    r = dict(kind=kind, dx=dx, n=n, U=U, dtmode=dtmode, dt=dt, steps=nsteps, T=nsteps * dt, N=N, a=a, E_plastic=Ept, q=q,
             W_kick=float(o["wk"].sum()), q_second_half=float(o["epl"][nsteps // 2:].sum()) / (L ** 3 * (nsteps - nsteps // 2) * dt),
             yielded_frac_mean=float(o["ny"].mean()) / N, s_max=float(o["smax"].max()), s_mean_end=float(o["smean"][-1]),
             dv_rms_mean=float(o["dvrms"].mean()), C_rms_mean=float(o["crms"].mean()), KE_start=float(o["ke"][0]), KE_end=float(o["ke"][-1]),
             rm_res_max=float(o["res"].max()), wall_s=time.time() - t)
    say(f"{kind} dx {dx*1e3:.2f} mm U {U:.2f} {dtmode} dt {dt:.3e}: q {q:.4g} W/m3, E_pl {Ept:.4g} J, W_kick {r['W_kick']:.4g} J, "
        f"dv_rms {r['dv_rms_mean']*1e3:.3f} mm/s, C_rms {r['C_rms_mean']:.3f} 1/s, yielded {r['yielded_frac_mean']:.3f}, {r['wall_s']:.0f} s")
    np.savez_compressed(os.path.join(VOUT, f"steps_{kind}_n{n}_U{U:.2f}_{dtmode}.npz"), **o)
    return r


say(f"start {SUB}: L {L} m, rho_h {RHO:.2f}, G {G:.3f}, tau_y {TY:.4f}, c_s {CS:.4f}, device {jax.devices()[0]}, jax {jax.__version__}")
T = 0.8 if SUB == "full" else 0.02
grid = [(k, n, U, dm) for k in ("lin", "quad") for dm in ("fixed", "rule") for n in (12, 24) for U in (0.0, 0.05, 0.10)]
if SUB != "full": grid = [g for g in grid if g[3] == "fixed" and g[2] != 0.05]
res = []
for g in grid:
    try:
        res.append(run(*g, T)); json.dump(res, open(os.path.join(VOUT, f"runs_{SUB}.json"), "w"), indent=1)
    except Exception:
        say("FAILED " + str(g) + "\n" + traceback.format_exc())


def q_net(kind, n, U, dm):
    a = [r for r in res if (r["kind"], r["n"], r["U"], r["dtmode"]) == (kind, n, U, dm)]
    b = [r for r in res if (r["kind"], r["n"], r["U"], r["dtmode"]) == (kind, n, 0.0, dm)]
    return a[0]["q"] - b[0]["q"] if a and b else None


try:
    mk = {}
    if SUB == "full":
        qn = {(n, U): q_net("lin", n, U, "fixed") for n in (12, 24) for U in (0.05, 0.10)}
        rU = {n: qn[(n, 0.10)] / qn[(n, 0.05)] for n in (12, 24)}; rX = {U: qn[(24, U)] / qn[(12, U)] for U in (0.05, 0.10)}
        mk["q_net_lin_fixed"] = {f"dx{3 if n == 12 else 1.5}mm_U{U}": v for (n, U), v in qn.items()}
        mk["A1_speed_ratios"] = rU; mk["A1_grid_ratios"] = rX
        mk["A1"] = all(1.6 <= v <= 2.4 for v in list(rU.values()) + list(rX.values()))
        mk["A2"] = qn[(24, 0.10)] < 0.1
        mk["Q_quad_over_lin_1p5mm_U0.10_fixed"] = q_net("quad", 24, 0.10, "fixed") / qn[(24, 0.10)]
        mk["q_net_quad_fixed"] = {f"dx{3 if n == 12 else 1.5}mm_U{U}": q_net("quad", n, U, "fixed") for n in (12, 24) for U in (0.05, 0.10)}
        mk["q_net_rule"] = {f"{k}_dx{3 if n == 12 else 1.5}mm_U{U}": q_net(k, n, U, "rule") for k in ("lin", "quad") for n in (12, 24) for U in (0.05, 0.10)}
    json.dump(mk, open(os.path.join(VOUT, f"marks_{SUB}.json"), "w"), indent=1, default=str); say("marks " + json.dumps(mk, default=str))
except Exception:
    say("marks FAILED\n" + traceback.format_exc())
say("end")
