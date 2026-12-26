"""Test of tools/sims/gate.py and of tools/sims/land.py publishing through it, against a local bare repository. The stand-in origin
has a hook that does what the ruleset does: main takes only a commit that carries the status "checks". No network, no secrets."""
import os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
T = tempfile.mkdtemp(prefix="gate-test-")
ORIGIN, W, STATUS = os.path.join(T, "origin.git"), os.path.join(T, "work"), os.path.join(T, "statuses")
os.makedirs(STATUS)

def sh(*a, cwd=W): return subprocess.run(a, cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()
def write(p, s, root=W):
    p = os.path.join(root, p); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(s)
def main_sha(): return sh("git", "rev-parse", "main", cwd=ORIGIN)
def commit(path, text, msg):
    sh("git", "fetch", "-q", "origin", "main"); sh("git", "reset", "-q", "--hard", "origin/main")
    write(path, text); sh("git", "add", "-A"); sh("git", "commit", "-q", "-m", msg); return sh("git", "rev-parse", "HEAD")

sh("git", "init", "-q", "--bare", "-b", "main", ORIGIN, cwd=T)
sh("git", "init", "-q", "-b", "main", W, cwd=T)
sh("git", "config", "user.name", "t"); sh("git", "config", "user.email", "t@example.invalid")
# a stand-in inventory: fails when the file public/broken exists
write("tools/inventory.py", "import os, sys\nsys.exit(1 if os.path.exists('public/data/sims/broken') else 0)\n")
write("docs/files.md", "files\n"); write("public/data/sims/generations.json", '{"generations": []}\n')
os.makedirs(os.path.join(W, "tools/sims"))
for f in ("gate.py", "land.py"): shutil.copy(os.path.join(HERE, f), os.path.join(W, "tools/sims", f))
write(".gitignore", "__pycache__/\n")
sh("git", "add", "-A"); sh("git", "commit", "-q", "-m", "start"); sh("git", "remote", "add", "origin", ORIGIN); sh("git", "push", "-q", "origin", "main")
hook = os.path.join(ORIGIN, "hooks", "update")
open(hook, "w").write(f'#!/bin/sh\n[ "$1" != refs/heads/main ] || test -f "{STATUS}/$3" || {{ echo "required status check checks is expected" >&2; exit 1; }}\n')
os.chmod(hook, 0o755)

sys.path.insert(0, os.path.join(W, "tools/sims"))
import gate, land

def status(sha, description): open(os.path.join(STATUS, sha), "w").write(description)
gate.set_status = status
real = gate.publish
gate.publish = lambda d, remote="origin", target="main": real(d, remote, target, status=status)
os.environ["LAND_WAIT"] = "0"
passed = 0
def ok(name):
    global passed; passed += 1; print("PASS", name)

try:
    os.environ.pop("ENGINE_GATE", None)
    before = main_sha(); commit("public/data/sims/a.json", "{}\n", "plain")
    assert real(W, status=status) is False and main_sha() == before; ok("without the gate a required check refuses the engine's push")
    os.environ["ENGINE_GATE"] = "1"
    sha = commit("public/data/sims/a.json", "{}\n", "data")
    assert real(W, status=status) is True and main_sha() == sha and open(os.path.join(STATUS, sha)).read() == "engine: run data checked"
    ok("with the gate the same push lands")
    for name, path, text in (("broken JSON", "public/data/sims/b.json", "{"), ("a failed check", "public/data/sims/broken", "x")):
        before = main_sha(); sha = commit(path, text, name)
        try: real(W, status=status); raise AssertionError("not refused")
        except gate.Refused: pass
        assert main_sha() == before and not os.path.exists(os.path.join(STATUS, sha)); ok(f"{name}: nothing reaches main, no status")
    sha = commit("public/data/sims/c.json", "{}\n", "stale")
    sh("git", "clone", "-q", ORIGIN, os.path.join(T, "other"), cwd=T); o = os.path.join(T, "other")
    write("note", "x", root=o); sh("git", "add", "-A", cwd=o); sh("git", "-c", "user.name=o", "-c", "user.email=o@example.invalid", "commit", "-qm", "another session", cwd=o)
    status(sh("git", "rev-parse", "HEAD", cwd=o), "other"); sh("git", "push", "-q", "origin", "main", cwd=o)
    before = main_sha(); assert real(W, status=status) is False and main_sha() == before; ok("main moved: refused, to be tried again")
    top = land.push_status("demo", dict(sim="demo", state="running"))
    assert top == main_sha() and os.path.exists(os.path.join(STATUS, top)); ok("land.py publishes a status through the gate")
    assert gate.data_only(["public/data/sims/status/x.json", "docs/files.md", "notes/sims/reports/x/caretaker-1.md"])
    assert not gate.data_only(["public/simulations/x.html"]) and len(gate.commands(["public/simulations/x.html"])) > 4
    ok("a page change gets the full checks, data the short ones")
    print(f"{passed} passed")
finally:
    shutil.rmtree(T, ignore_errors=True)
