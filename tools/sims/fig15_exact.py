"""The exact one-dimensional lines of Fig. 15d, run on Kaggle (CPU) by the workflow "Simulations on Kaggle".

Model (hbar = m = 1). N rectangular barriers of height V0 and width d, centres s apart, along x. For walls the 3D wave
separates, so this is the whole motion along the flight. Inside a stretch of constant potential V the stationary wave obeys
psi'' = -q^2 psi with q = sqrt(2 (E - V)), so (psi, psi') at the right end gives (psi, psi') at the left end, L away:
    psi(x - L)  = psi cos qL - psi' sin(qL) / q
    psi'(x - L) = psi q sin qL + psi' cos qL
Behind the last barrier psi = e^{ikx}, k = sqrt(2 E). In front, psi = A e^{ikx} + B e^{-ikx}; T = 1 / |A|^2, R = |B / A|^2.
The packet exp(-(x - x0)^2 / (4 sx^2) + i k0 x) holds the wave numbers |phi(k)|^2 ~ exp(-(k - k0)^2 / (2 sk^2)),
sk = 1 / (2 sx), so its share through is Tbar(E) = Int |phi|^2 T dk / Int |phi|^2 dk over k > 0.

Why it exists: the lines filed with generation 2026-11-18 (index.json, "exact") cut the wave numbers at sqrt(2 * 3.2), inside
the packet's spread at high energy. Here the grid runs to sqrt(2 * 2.65) + 8 sk. No stored file is changed: this is a new file.

Checks: T + R = 1; halving dk changes nothing above 1e-6; the values agree with every stored wall run without voltage
(T_ref in index.json, computed by other code: exact_wall_jax.py) within 0.005, the gate of the correction.
Writes exact.json: {generation, E, curves: {"N|V0|d|s|sx": {T, Tbar}}, checks}."""
import json, os, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
F15 = "public/data/resonant-tunnelling"
DK = 1e-4
EG = np.round(np.arange(0.25, 2.651, 0.01), 3)


def centres(N, s, d):
    """Barrier centres, as the runs placed them (rt3d2.py): both faces of every barrier on odd multiples of 0.25."""
    for c in (0.0, 0.25):
        cs = [c + (k - (N - 1) / 2) * s for k in range(N)]
        faces = [f for ck in cs for f in (ck - d / 2, ck + d / 2)]
        if all(abs((f - 0.25) / 0.5 - round((f - 0.25) / 0.5)) < 1e-9 for f in faces):
            return cs
    raise ValueError(f"no grid-aligned placement for N={N}, s={s}, d={d}")


def transmission(k, N, V0, d, s):
    """T and R at the wave numbers k (array, k > 0), walking from the far side of the last barrier to the near side of the first."""
    cs = centres(N, s, d)
    stretches = []                                   # (width, potential), from right to left
    for j in range(N - 1, -1, -1):
        stretches.append((d, V0))
        if j:
            stretches.append((cs[j] - cs[j - 1] - d, 0.0))
    x_last = cs[-1] + d / 2
    psi = np.exp(1j * k * x_last); dpsi = 1j * k * psi
    for L, V in stretches:
        q = np.sqrt((k * k - 2 * V).astype(complex))
        q = np.where(np.abs(q) < 1e-9, 1e-9 + 0j, q)
        c, sn = np.cos(q * L), np.sin(q * L)
        psi, dpsi = psi * c - dpsi * sn / q, psi * q * sn + dpsi * c
    A = (psi + dpsi / (1j * k)) / 2; B = (psi - dpsi / (1j * k)) / 2    # |A|, |B| do not depend on where x is measured from
    return 1 / np.abs(A) ** 2, np.abs(B / A) ** 2


def averages(Es, N, V0, d, s, sx, dk=DK):
    sk = 1 / (2 * sx)
    k = np.arange(dk, np.sqrt(2 * max(Es)) + 8 * sk + dk, dk)
    T, R = transmission(k, N, V0, d, s)
    out = []
    for E in Es:
        w = np.exp(-(k - np.sqrt(2 * E)) ** 2 / (2 * sk ** 2))
        out.append(float((w * T).sum() / w.sum()))
    return np.array(out), float(np.abs(T + R - 1).max())


def run(out_dir):
    subprocess.run(["git", "-C", ROOT, "sparse-checkout", "add", F15], check=True)
    load = lambda rel: json.load(open(os.path.join(ROOT, F15, rel)))
    gen = [g for g in load("generations.json") if g.get("kind") == "rt3d2" and not g.get("preview")][-1]
    idx = load(gen["index"])
    curves, unitarity, halving = {}, 0.0, 0.0
    for key in idx["exact"]:
        N, V0, d, s, sx = (float(v) for v in key.split("|")); N = int(N)
        T, _ = transmission(np.sqrt(2 * EG), N, V0, d, s)
        Tbar, u = averages(EG, N, V0, d, s, sx)
        fine, _ = averages(EG[::10], N, V0, d, s, sx, DK / 2)
        unitarity = max(unitarity, u); halving = max(halving, float(np.abs(fine - Tbar[::10]).max()))
        curves[key] = dict(T=np.round(T, 5).tolist(), Tbar=np.round(Tbar, 5).tolist())
        print(key, "done", flush=True)
    # every stored wall run without voltage against the line at its own energy
    groups = {}
    for r in idx["runs"]:
        sp = r["spec"]
        if sp["shape"] == "flat" and not sp["bias"] and r.get("T_ref") is not None:
            groups.setdefault(f'{sp["N"]}|{sp["V0"]:g}|{sp["D"]:g}|{sp["P"]:g}|{sp["sx"]:g}', []).append(r)
    worst = dict(difference=0.0, file="")
    n_runs = 0
    for key, runs in groups.items():
        N, V0, d, s, sx = (float(v) for v in key.split("|"))
        Tb, _ = averages([r["spec"]["E"] for r in runs], int(N), V0, d, s, sx)
        for r, v in zip(runs, Tb):
            n_runs += 1
            if abs(v - r["T_ref"]) > worst["difference"]:
                worst = dict(difference=float(abs(v - r["T_ref"])), file=r["file"], line=float(v), run=r["T_ref"])
    checks = dict(unitarity_max=unitarity, halving_dk_max=halving, wall_runs_compared=n_runs, largest_difference_to_a_run=worst,
                  gate=0.005)
    ok = unitarity < 1e-8 and halving < 1e-6 and n_runs > 0 and worst["difference"] <= 0.005
    out = dict(generation=gen["date"], script="tools/sims/fig15_exact.py", dk=DK, E=EG.tolist(), curves=curves, checks=checks)
    json.dump(out, open(os.path.join(out_dir, "exact.json"), "w"), separators=(",", ":"))
    print(json.dumps(checks, indent=1))
    return dict(checks_passed=bool(ok))


if __name__ == "__main__":
    import sys
    d = sys.argv[1] if len(sys.argv) > 1 else "/tmp/fig15_exact"; os.makedirs(d, exist_ok=True); print(run(d))
