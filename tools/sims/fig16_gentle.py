"""Fig. 16: the two gentle roads with the control system on, computed again with the newer code, on Kaggle's GPU through the
workflow "Simulations on Kaggle". The stored rides resonant_full and bump25_full of 14 November 2026 predate the sign fix of the
centripetal term and the turning deck's forces on the stout. The solver is tools/fig16/kaggle/run16.py (equations there and in
cart4.py, stout_jax.py), run with the settings of the newer rides: 60 pictures a second, the turning deck's forces (ROT), the
level probes as area sensors (PROBE=patch), grid 1.5 mm. Files are packed by tools/fig16/kaggle/pack16.py (format conversion
only). Nothing stored is changed: the output gets a new run address.
checks_passed: the pint at rest stays flat and full, both rides run their full 8 s, no parcel of stout is lost, and the head's
book closes to 1e-3 mL.
CODECHECK=1 runs the smoke test (6 mm grid, two pictures a task) to try the code on a CPU."""
import glob, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
RIDES = ("resonant_full", "bump25_full")


def run(out_dir):
    if os.path.isdir(os.path.join(ROOT, ".git")) and not os.path.isdir(os.path.join(ROOT, "tools/fig16")):   # the sparse clone on Kaggle
        subprocess.run(["git", "-C", ROOT, "sparse-checkout", "add", "tools/fig16", "tools/fig12", "public/scripts"], check=True)
    check = os.environ.get("CODECHECK") == "1"
    if not check:
        have = subprocess.run([sys.executable, "-c", "import jax; print(jax.devices()[0].platform)"], capture_output=True, text=True)
        if not have.stdout.startswith("gpu"):
            subprocess.run([sys.executable, "-m", "pip", "install", "-q", "jax[cuda12]==0.4.35"], check=True)
    work = tempfile.mkdtemp(prefix="fig16-")
    js = open(os.path.join(ROOT, "public/scripts/guinness-glass.js")).read()
    glass = os.path.join(work, "glass.json")
    json.dump({"R": json.loads(re.search(r"R:\s*(\[[^\]]*\])", js).group(1))}, open(glass, "w"))
    env = dict(os.environ, GLASS_JSON=glass, NB_WORK=work, FPS="60", ROT="1", PROBE="patch", ONLY=",".join(RIDES), BUDGET_S="6000",
               PYTHONPATH=os.pathsep.join(os.path.join(ROOT, p) for p in ("tools/fig16/kaggle", "tools/fig16", "tools/fig12/kaggle")))
    subprocess.run([sys.executable, os.path.join(ROOT, "tools/fig16/kaggle/run16.py")], env=env, check=True)
    day = sorted(glob.glob(os.path.join(work, "20*")))[-1]; date = os.path.basename(day)
    summary = json.load(open(os.path.join(day, "summary.json")))
    tasks = {t["name"]: t for t in summary["tasks"]}
    commit = subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    packed = os.path.join(ROOT, "public/data/fig16", date)
    if os.path.exists(packed): shutil.rmtree(packed) if check else sys.exit(f"{packed} exists already: nothing stored is overwritten")
    ok = tasks.get("rest", {}).get("rest_guard") is not None
    for name in RIDES:
        npz = os.path.join(day, name + ".npz")
        if not os.path.exists(npz): ok = False; print("missing ride", name); continue
        # the notebook's version is not known inside the notebook (0); generations.json records it
        subprocess.run([sys.executable, os.path.join(ROOT, "tools/fig16/kaggle/pack16.py"), npz, os.path.join(day, "summary.json"), name, date, "0", commit], check=True)
        t = tasks[name]; books = t["books"]
        ride = json.load(open(os.path.join(packed, name + ".json")))
        full = ride["frames"] == int(round(t["end"] * 60)) + 1
        closed = books["stout_err_particles_max"] == 0 and books["head_err_ml_max"] < 1e-3
        print(name, "frames", ride["frames"], "full length", full, "books closed", closed)
        ok = ok and full and closed
    for f in ([name + ".json" for name in RIDES] + ["index-16.json"]):
        if os.path.exists(os.path.join(packed, f)): shutil.copy2(os.path.join(packed, f), out_dir)
    for f in ("summary.json", "design.json", "progress.log"):
        if os.path.exists(os.path.join(day, f)): shutil.copy2(os.path.join(day, f), out_dir)
    if check: shutil.rmtree(packed, ignore_errors=True)
    return dict(checks_passed=bool(ok))


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "/tmp/fig16_gentle"; os.makedirs(d, exist_ok=True); print(run(d))
