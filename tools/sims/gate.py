"""How the engine publishes to main when main requires the status check "checks" (docs/kaggle-sims.md, "The gate").

The engine does not open pull requests. For each publish it
  1. pushes the new commit to the scratch branch "engine-scratch", so that GitHub knows the commit;
  2. checks the commit, in a checkout that holds exactly that commit;
  3. on success sets the commit status "checks" on it, the name the pull-request test reports;
  4. pushes the same commit to main (a plain push: refused if main moved, and the caller starts again from the new main).
A failed check raises Refused and nothing reaches main.

Which checks run depends on what the commit changes compared with main:
  - only run data, the engine's notes and docs/files.md: the changed JSON files parse and tools/inventory.py --check passes;
  - anything else (a wired page): also the other generated files, the site's build, the Worker test and the data loader test.

On only when ENGINE_GATE=1 (the workflows set it); otherwise a publish is the plain push it was before.
Usage: python3 tools/sims/gate.py <checkout> [--remote <name or url>] [--target main]     publishes the checkout's HEAD"""
import argparse, json, os, subprocess, sys, urllib.request

CONTEXT = "checks"
SCRATCH = os.environ.get("ENGINE_SCRATCH") or "engine-scratch"
DATA = ("public/data/sims/", "notes/sims/")
GENERATED = ("docs/files.md",)

class Refused(SystemExit):
    pass

def enabled():
    return os.environ.get("ENGINE_GATE") == "1"

def git(d, *a, check=True):
    r = subprocess.run(["git", "-c", "core.hooksPath=/dev/null", *a], cwd=d, capture_output=True, text=True)
    if check and r.returncode: raise Refused(f"gate: git {a[0]} failed: {r.stderr.strip()[-800:]}")
    return r

def changed(d, base, sha):
    return [p for p in git(d, "diff", "--name-only", "-z", base, sha).stdout.split("\0") if p]

def data_only(paths):
    return all(p.startswith(DATA) or p in GENERATED for p in paths)

def commands(paths):
    py = sys.executable
    c = [[py, "tools/inventory.py", "--check"]]
    if not data_only(paths):
        c += [[py, "tools/redirects.py", "--check"], [py, "tools/i18n/build.py", "--check"],
              ["npm", "ci"], ["npm", "run", "build"], ["node", "tools/sims/test_worker.mjs"], ["node", "tools/sims/test_simdata.cjs"]]
    return c

def check(d, paths):
    for p in paths:
        f = os.path.join(d, p)
        if p.endswith(".json") and os.path.isfile(f):
            try: json.load(open(f, encoding="utf-8"))
            except ValueError as ex: raise Refused(f"gate: {p} is not valid JSON: {ex}")
    # the checks run the commit's own code, so they get no secret
    env = {k: v for k, v in os.environ.items() if not any(s in k for s in ("TOKEN", "SECRET", "ACCESS_KEY", "GITHUB_OUTPUT", "GITHUB_ENV", "GITHUB_PATH"))}
    for c in commands(paths):
        r = subprocess.run(c, cwd=d, capture_output=True, text=True, env=env)
        if r.returncode: raise Refused(f"gate: check failed, nothing pushed to main: {' '.join(c[1:] if c[0] == sys.executable else c)}\n" + (r.stdout + r.stderr)[-1500:])

def set_status(sha, description):
    """The commit status "checks" (needs "statuses: write"). A commit status, not a check run of a dispatched workflow: GitHub does
    not count the latter for a ruleset's required check."""
    repo, tok = os.environ.get("GITHUB_REPOSITORY"), os.environ.get("GH_TOKEN")
    if not repo or not tok: raise Refused("gate: GH_TOKEN and GITHUB_REPOSITORY are needed to set the commit status")
    body = dict(state="success", context=CONTEXT, description=description)
    run = os.environ.get("GITHUB_RUN_ID")
    if run: body["target_url"] = f"{os.environ.get('GITHUB_SERVER_URL', 'https://github.com')}/{repo}/actions/runs/{run}"
    req = urllib.request.Request(f"{os.environ.get('GITHUB_API_URL', 'https://api.github.com')}/repos/{repo}/statuses/{sha}",
                                 data=json.dumps(body).encode(), method="POST",
                                 headers={"Authorization": f"Bearer {tok}", "Accept": "application/vnd.github+json", "User-Agent": "engine-gate"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r: r.read()
    except Exception as ex:
        raise Refused(f"gate: the commit status could not be set: {ex}")

def publish(d, remote="origin", target="main", status=set_status):
    """Publishes HEAD of the checkout d. True: on target. False: the push was refused (target moved); start again from it."""
    if not enabled():
        return git(d, "push", "-q", remote, f"HEAD:{target}", check=False).returncode == 0
    sha = git(d, "rev-parse", "HEAD").stdout.strip()
    git(d, "fetch", "-q", remote, target); base = git(d, "rev-parse", "FETCH_HEAD").stdout.strip()
    if git(d, "merge-base", "--is-ancestor", base, sha, check=False).returncode: print(f"gate: {target} moved"); return False
    paths = changed(d, base, sha)
    git(d, "push", "-q", "--force", remote, f"{sha}:refs/heads/{SCRATCH}")
    check(d, paths)
    status(sha, "engine: run data checked" if data_only(paths) else "engine: generated files, build and tests passed")
    r = git(d, "push", "-q", remote, f"{sha}:refs/heads/{target}", check=False)
    if r.returncode: print("gate: push refused:", r.stderr.strip()[-600:]); return False
    return True

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("checkout"); ap.add_argument("--remote", default="origin"); ap.add_argument("--target", default="main")
    a = ap.parse_args()
    sys.exit(0 if publish(os.path.abspath(a.checkout), a.remote, a.target) else 3)

if __name__ == "__main__":
    main()
