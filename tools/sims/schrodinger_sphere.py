"""Fig. 14, A wave packet meets a sphere: the runs outside the grid of 12 November 2026, so that every stop of the three controls
is stored and the page computes nothing.

    i dpsi/dt = -(1/2) laplacian psi + V psi,   V = V0 for |r| < R, else 0,   units hbar = m = 1
    psi(r, 0) = (2 pi s0^2)^(-3/4) exp(-|r - x0 e_x|^2 / 4 s0^2 + i k0 x),   k0 = sqrt(2 E),  s0 = 3,  x0 = -14

Strang split-step Fourier on 128^3 points in a box of 64 a, dt = 0.01, an absorbing layer at the faces: setup() and run_one() below
are setup() and run() of tools/kaggle/schrodinger-sphere/solver.py, unchanged in what they compute, which gave the 405 stored runs
(the Kaggle notebook fetches tools/sims/ only). Computed here: every (E, V0, R) of the controls that is not one of those 405,
12 x 11 x 8 - 9 x 9 x 5 = 651 runs. Each run is one file in the site's format SPHC (docs/simulations/fig14-schrodinger-sphere.md).

Checks written into schrodinger_sphere.json; the engine stores nothing if one fails:
  - 12 of the stored runs are computed again and compared with the published files, level by level;
  - with V0 = 0 the sphere is not there, so the frames of one energy are the same for every R;
  - the probability never exceeds 1;
  - the cut is mirror symmetric about the flight axis (which is why half a plane holds the whole 3D wave).
Usage: python3 schrodinger_sphere.py [out_dir]   (needs a GPU for the full grid; SIMS_TEST=1 computes 2 coarse runs without
checks against the stored files)."""
import hashlib, json, os, queue, struct, sys, threading, time, urllib.request, zlib
import numpy as np, jax, jax.numpy as jnp

N, L, DT, OUT, NF, S0, X0, TRAVEL = 128, 64.0, 0.01, 128, 48, 3.0, -14.0, 30.0
ES0 = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5]
VS0 = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0]
RS0 = [2.0, 3.0, 4.0, 5.0, 6.0]
ES, VS, RS = ES0 + [5.0, 5.5, 6.0], VS0 + [10.0, 12.0], [1.0] + RS0 + [7.0, 8.0]
STORED = "https://phyeinusul.com/data/schrodinger-sphere/2026-11-12/"   # the files the page plays (R2)
AGAIN = [(0, 0, 0), (0, 8, 4), (2, 3, 1), (4, 5, 2), (4, 0, 2), (6, 6, 3), (8, 8, 4), (8, 0, 0), (1, 7, 2), (3, 2, 4), (5, 4, 0), (7, 1, 3)]   # stored (i, j, k)


def setup(N, L, dtype=jnp.complex64):
    dx = L / N
    x = (np.arange(N) - N // 2) * dx
    k = 2 * np.pi * np.fft.fftfreq(N, dx)
    K2 = k[:, None, None]**2 + k[None, :, None]**2 + k[None, None, :]**2
    # absorbing layer: smooth mask in the outer W cells of each face
    W = max(4, N // 10); m1 = np.ones(N)
    edge = np.arange(W); m1[:W] = np.sin(0.5 * np.pi * edge / W)**0.125 ; m1[-W:] = m1[:W][::-1]
    mask = m1[:, None, None] * m1[None, :, None] * m1[None, None, :]
    return dict(N=N, L=L, dx=dx, x=x, K2=K2, mask=mask, dtype=dtype)

def run_one(g, E, V0, R, sigma0=3.0, x0=-14.0, travel=30.0, dt=0.01, nframes=48, out=128, vol=0, wave=None):
    """wave = (slice x, slice y, slice z) also stores the wave itself, Re psi on those grid points, as int8 levels of the first
    frame's peak |psi| (frames[f, x, y, z]).
    vol > 0 also stores the 3D cloud: per frame the root-mean-square |psi| over cells of (N/vol)^3 points, so its square is the
    mean probability density of the cell; as uint8 levels of the first frame's peak cell (frames[f, x, y, z])."""
    N, dx, x, dtype = g["N"], g["dx"], g["x"], g["dtype"]
    rdt = jnp.float32 if dtype == jnp.complex64 else jnp.float64
    k0 = np.sqrt(2 * E)
    X, Y, Z = np.meshgrid(x, x, x, indexing="ij")
    psi = (2 * np.pi * sigma0**2) ** -0.75 * np.exp(-((X - x0)**2 + Y**2 + Z**2) / (4 * sigma0**2) + 1j * k0 * X)
    V = np.where(X**2 + Y**2 + Z**2 < R**2, V0, 0.0)
    del X, Y, Z
    steps = int(round(travel / k0 / dt)); per = max(1, steps // (nframes - 1))
    halfV = jnp.asarray(np.exp(-0.5j * V * dt), dtype); kin = jnp.asarray(np.exp(-0.5j * g["K2"] * dt), dtype)
    mask = jnp.asarray(g["mask"], rdt); psi = jnp.asarray(psi, dtype)
    @jax.jit
    def chunk(p):
        def body(i, p):
            p = halfV * p; p = jnp.fft.ifftn(kin * jnp.fft.fftn(p)); p = halfV * p
            return p * mask
        return jax.lax.fori_loop(0, per, body, p)
    xs = jnp.asarray(x, rdt)
    @jax.jit
    def measure(p):
        rho = (jnp.abs(p)**2).astype(rdt) * dx**3
        rx = rho.sum(axis=(1, 2)); ry = rho.sum(axis=(0, 2))
        norm = rx.sum()
        behind = jnp.where(xs < -R, rx, 0).sum(); ahead = jnp.where(xs > R, rx, 0).sum()
        my = (ry * xs).sum() / norm; sy = jnp.sqrt((ry * (xs - my)**2).sum() / norm)
        pz = p[:, :, N // 2]                # the plane z = 0, through the sphere's centre
        sl = jnp.abs(pz); ph = jnp.angle(pz)
        if vol:
            b = N // vol
            cell = jnp.sqrt((jnp.abs(p)**2).astype(rdt).reshape(vol, b, vol, b, vol, b).mean(axis=(1, 3, 5)))
        else:
            cell = jnp.zeros((1, 1, 1), rdt)
        wv = p[wave].real.astype(rdt) if wave is not None else jnp.zeros((1, 1, 1), rdt)
        return norm, behind, ahead, sy, sl, ph, cell, wv
    st = max(1, N // out); amp0 = None; vol0 = None; wpk = 1.0; F = []; P = []; VF = []; WF = []; curves = []
    t0 = time.time()
    for f in range(nframes):
        if f: psi = chunk(psi)
        n, b, a, sy, sl, ph, cell, wv = jax.device_get(measure(psi))
        if amp0 is None: amp0 = sl.max()
        if vol:
            if vol0 is None: vol0 = cell.max()
            VF.append(np.clip(np.round(255 * np.nan_to_num(cell) / vol0), 0, 255).astype(np.uint8))
        if wave is not None:
            if f == 0: wpk = float(np.max(np.abs(jax.device_get(psi[wave]))))
            WF.append(np.clip(np.round(127 * np.nan_to_num(wv) / wpk), -127, 127).astype(np.int8))
        qa = np.clip(np.round(255 * np.nan_to_num(sl[::st, ::st]) / amp0), 0, 255).astype(np.uint8)
        qp = (np.round((np.nan_to_num(ph[::st, ::st]) + np.pi) / (2 * np.pi) * 255) % 256).astype(np.uint8)
        qp[qa < 3] = 0                      # no phase where there is (almost) no wave: compresses well
        F.append(qa); P.append(qp)
        curves.append((f * per * dt, float(n), float(b), float(a), float(sy)))
    jax.block_until_ready(psi)
    return dict(E=E, V0=V0, R=R, steps=per * (nframes - 1), dt=dt, amp=np.array(F), phase=np.array(P),
                vol=np.array(VF) if vol else None, wave=np.array(WF) if wave is not None else None, curves=np.array(curves), wall=time.time() - t0)


def halves(r):
    """The frames of one run as stored: amplitude and phase on the half-plane rho >= 0, and the mirror difference."""
    amp, ph = r["amp"], r["phase"]
    mirror = int(np.abs(amp[:, :, 65:128].astype(int) - amp[:, :, 63:0:-1].astype(int)).max()) if amp.shape[2] == 128 else 0
    h = amp.shape[2] // 2
    return np.ascontiguousarray(amp[:, :, h:]), np.ascontiguousarray(ph[:, :, h:]), mirror


def fetch_stored(key):
    """One published run, fetched before anything is computed, so that a missing file costs no GPU time."""
    i, j, k = key
    req = urllib.request.Request(STORED + f"e{i}_v{j}_r{k}.bin", headers={"User-Agent": "scenes-verify"})
    for attempt in range(4):
        try: return urllib.request.urlopen(req, timeout=120).read()
        except Exception as e:
            if attempt == 3: raise
            print("fetching", key, "again:", e, flush=True); time.sleep(10 * (attempt + 1))


def against_stored(key, b, A, P, curves):
    i, j, k = key
    n = struct.unpack("<I", b[4:8])[0]
    head, body = json.loads(b[8:8 + n]), np.frombuffer(zlib.decompress(b[8 + n:]), np.uint8)
    a0, p0 = body[:A.size].reshape(A.shape), body[A.size:].reshape(P.shape)
    seen = a0 >= 10                                                   # the phase of an almost empty point is noise
    dp = (P.astype(int) - p0.astype(int) + 128) % 256 - 128
    return dict(run=f"e{i}_v{j}_r{k}", sha256_stored=hashlib.sha256(b).hexdigest(),
                amp_max_level_difference=int(np.abs(A.astype(int) - a0.astype(int)).max()),
                phase_max_level_difference=int(np.abs(dp[seen]).max()),
                curve_max_difference=float(np.abs(np.asarray(curves) - np.asarray(head["curves"])).max()))


def run(out_dir="."):
    t0 = time.time(); os.makedirs(out_dir, exist_ok=True)
    test = bool(os.environ.get("SIMS_TEST"))
    n, nf, dt = (32, 4, 0.1) if test else (N, NF, DT)
    out = min(OUT, n)
    jobs = [(E, V, R, False) for E in ES for V in VS for R in RS if not (E in ES0 and V in VS0 and R in RS0)]
    jobs += [(ES0[i], VS0[j], RS0[k], True) for i, j, k in AGAIN]
    if test: jobs = [(5.0, 0.0, 1.0, False), (5.0, 0.0, 8.0, False)]
    jobs.sort(key=lambda t: t[0])                                     # slow ones first
    published = {} if test else {key: fetch_stored(key) for key in AGAIN}
    Q = queue.Queue()
    for job in jobs: Q.put(job)
    runs, again, free, err, lock, mirror = [], [], {}, [], threading.Lock(), [0]

    def worker(dev):
        try:
            with jax.default_device(dev):
                g = setup(n, L)
                while not err:
                    try: E, V, R, check = Q.get_nowait()
                    except queue.Empty: return
                    r = run_one(g, E=E, V0=V, R=R, sigma0=S0, x0=X0, travel=TRAVEL, dt=dt, nframes=nf, out=out)
                    A, P, m = halves(r)
                    curves = np.round(r["curves"], 6).tolist()
                    with lock:
                        mirror[0] = max(mirror[0], m)
                        if check:
                            key = (ES0.index(E), VS0.index(V), RS0.index(R))
                            again.append(against_stored(key, published[key], A, P, curves))
                            continue
                        i, j, k = ES.index(E), VS.index(V), RS.index(R)
                        head = dict(E=E, V0=V, R=R, i=i, j=j, k=k, n=nf, nx=out, nr=out // 2, x0=-L / 2, step=L / out,
                                    steps=int(r["steps"]), dt=dt, wall=round(float(r["wall"]), 2), device=str(dev), curves=curves)
                        hb = json.dumps(head, separators=(",", ":")).encode()
                        body = b"SPHC" + struct.pack("<I", len(hb)) + hb + zlib.compress(A.tobytes() + P.tobytes(), 9)
                        name = f"e{i}_v{j}_r{k}.bin"
                        open(os.path.join(out_dir, name), "wb").write(body)
                        _, total, behind, ahead, _ = curves[-1]
                        runs.append(dict(file=name, i=i, j=j, k=k, E=E, V0=V, R=R, bytes=len(body), sha256=hashlib.sha256(body).hexdigest(),
                                         behind=behind, ahead=ahead, norm_end=total, norm_max=max(c[1] for c in curves),
                                         steps=head["steps"], wall=head["wall"]))
                        if V == 0.0: free.setdefault(E, set()).add(hashlib.sha256(A.tobytes() + P.tobytes()).hexdigest())
                        print(f"{len(runs)} E={E} V0={V} R={R} on {dev}: {head['wall']} s", flush=True)
        except Exception as e:
            err.append(repr(e)); print("worker error", dev, repr(e), flush=True)

    devs = [d for d in jax.devices() if d.platform == "gpu"] or jax.devices()[:1]
    threads = [threading.Thread(target=worker, args=(d,)) for d in devs]
    for t in threads: t.start()
    for t in threads: t.join()
    if err or len(runs) + len(again) != len(jobs): raise RuntimeError(f"{len(runs) + len(again)} of {len(jobs)} runs done: {err}")
    runs.sort(key=lambda r: (r["i"], r["j"], r["k"]))
    checks = dict(recomputed_stored_runs=again,
                  free_runs_identical_for_every_R=all(len(s) == 1 for s in free.values()),
                  norm_max=max(r["norm_max"] for r in runs), mirror_max_level_difference=mirror[0])
    ok = (checks["free_runs_identical_for_every_R"] and checks["norm_max"] < 1.001 and mirror[0] <= 6 and
          (test or (len(again) == len(AGAIN) and all(c["amp_max_level_difference"] <= 2 and c["curve_max_difference"] < 2e-3 and
                                                      c["phase_max_level_difference"] <= 3 for c in again))))
    print(json.dumps(checks), "checks_passed", ok, flush=True)
    meta = dict(model="schrodinger_sphere", kind="axisym", generated=time.strftime("%Y-%m-%d"), Es=ES, Vs=VS, Rs=RS, N=n, L=L, dt=dt,
                nframes=nf, sigma0=S0, x0=X0, travel=TRAVEL, units="hbar = m = 1, lengths in the grid unit a",
                device=devs[0].device_kind, gpus=len(devs), mirror_check=dict(largest_level_difference=mirror[0],
                what="|psi| levels of rows y and -y of every stored cut"), checks=checks, checks_passed=ok,
                wall_s=round(time.time() - t0, 1), runs=runs)
    json.dump(meta, open(os.path.join(out_dir, "schrodinger_sphere.json"), "w"), separators=(",", ":"))
    return dict(checks_passed=ok)


if __name__ == "__main__":
    print(run(sys.argv[1] if len(sys.argv) > 1 else "."))
