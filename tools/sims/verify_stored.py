"""Check of the stored data of Fig. 15, run on Kaggle (CPU) by the workflow "Simulations on Kaggle". It computes no new
simulation and changes no stored file. The reference is what git holds at the commit being run: the indexes, with each file's size
and SHA-256.
  Fig. 15: every run of the generation the page plays is downloaded from the live site (/r2/, Cloudflare R2) and hashed; the live
           copy of the index is compared with git's; the exact one-dimensional curves that check the 3D runs
           (derived/exact-1d.json) are computed again (tools/kaggle/resonant-tunnelling/exact1d.py) and compared number by number.
Writes report.json: counts, bytes, every mismatch. checks_passed is true only with no mismatch at all."""
import concurrent.futures as cf, hashlib, json, math, os, subprocess, sys, tempfile, time, urllib.request

SITE = os.environ.get("VERIFY_SITE", "https://phyeinusul.com")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
F15 = "public/data/resonant-tunnelling"


def get(url):
    for k in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "sims-verify"})
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.read()
        except Exception:
            if k == 4: raise
            time.sleep(3 * 2 ** k)


def check(job):
    """job = (url, bytes or None, sha256). Returns (bytes read, None) or (bytes read, what is wrong)."""
    url, size, sha = job
    try: b = get(url)
    except Exception as ex: return 0, dict(url=url, error=str(ex)[:200])
    h = hashlib.sha256(b).hexdigest()
    if h != sha or (size is not None and len(b) != size):
        return len(b), dict(url=url, bytes=len(b), expected_bytes=size, sha256=h, expected_sha256=sha)
    return len(b), None


def check_all(name, jobs, workers=16):
    bad, total, t0 = [], 0, time.time()
    with cf.ThreadPoolExecutor(workers) as pool:
        for i, (n, err) in enumerate(pool.map(check, jobs), start=1):
            total += n
            if err: bad.append(err); print("MISMATCH", json.dumps(err), flush=True)
            if i % 200 == 0 or i == len(jobs): print(f"{name}: {i}/{len(jobs)} files, {total / 1e9:.2f} GB, {len(bad)} mismatches, {time.time() - t0:.0f} s", flush=True)
    return dict(files=len(jobs), bytes=total, mismatches=bad)


def worst(a, b, path="", out=None):
    """The largest difference between two JSON trees, relative to max(1, |stored|). Text must be equal (the real-units rows
    are rounded strings)."""
    out = out if out is not None else dict(diff=0.0, at="", structure=[])
    if isinstance(a, dict) and isinstance(b, dict) and a.keys() == b.keys():
        for k in a: worst(a[k], b[k], f"{path}/{k}", out)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)): worst(x, y, f"{path}/{i}", out)
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)):
        d = abs(a - b) / max(1.0, abs(a))
        if not math.isfinite(d): out["structure"].append(path)
        elif d > out["diff"]: out.update(diff=d, at=path)
    elif a != b:
        out["structure"].append(path)
    return out


def run(out_dir):
    subprocess.run(["git", "-C", ROOT, "sparse-checkout", "add", F15, "tools/kaggle/resonant-tunnelling"], check=True)
    P = lambda *a: os.path.join(ROOT, *a); load = lambda *a: json.load(open(P(*a)))
    report = dict(site=SITE)
    # Fig. 15: the generation the page plays (the last one of kind rt3d2 that is not a preview, as the page picks it)
    gen = [g for g in load(F15, "generations.json") if g.get("kind") == "rt3d2" and not g.get("preview")][-1]
    idx = load(F15, gen["index"])
    jobs = [(f"{SITE}/r2/{r.get('runs_base') or idx['runs_base']}{r['file']}", r["bytes"], r["sha256"]) for r in idx["runs"]]
    fig15 = dict(generation=gen["date"], runs=check_all("Fig. 15", jobs))
    lists = []
    for rel in ("generations.json", gen["index"], gen["exact"]):
        stored = open(P(F15, rel), "rb").read()
        lists.append((f"{SITE}/data/resonant-tunnelling/{rel}", len(stored), hashlib.sha256(stored).hexdigest()))
    fig15["lists"] = check_all("Fig. 15 lists", lists, 3)
    sys.path.insert(0, P("tools/kaggle/resonant-tunnelling"))
    import exact1d
    again = os.path.join(tempfile.mkdtemp(), "exact-1d.json"); exact1d.main(again)
    w = worst(load(F15, gen["exact"]), json.load(open(again)))
    fig15["exact_1d"] = dict(largest_relative_difference=w["diff"], at=w["at"], differing_structure=w["structure"][:20], tolerance=1e-5,
                             ok=w["diff"] <= 1e-5 and not w["structure"])
    report["fig15"] = fig15
    ok = not fig15["runs"]["mismatches"] and not fig15["lists"]["mismatches"] and fig15["exact_1d"]["ok"]
    report["checks_passed"] = ok
    print(json.dumps(report, indent=1)[:20000])
    json.dump(report, open(os.path.join(out_dir, "report.json"), "w"), indent=1)
    return dict(checks_passed=ok)


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "/tmp/verify_stored"; os.makedirs(d, exist_ok=True); run(d)
