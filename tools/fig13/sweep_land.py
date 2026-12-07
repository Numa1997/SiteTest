# Fig. 13, task C: one command from a finished Kaggle sweep to stored, painted, tested frames for the slider page tools/fig13/gift/shapes.html.
#   python3 tools/fig13/sweep_land.py SWEEP KERNEL [--dry]        e.g.  canti48 numakoudsie/fig-13-curve-b
# Why this route: the Claude cloud container reaches neither Kaggle nor Cloudflare; GitHub Actions reaches both with the repository's secrets.
# Every output goes to R2 exactly once (Numa, 7 Dec 2026); git keeps only the two small indexes; the transit branch deletes itself.
#  1. push a temporary orphan branch transit-sweep-<sweep> holding the workflow tools/fig13/sweep_land.yml, tools/fig13/sweep_land_act.py and a
#     request: the workflow downloads the kernel's output, checks it (frame count, GPU = CPU), stores every file in R2 under
#     data/fig13/fractal-time/runs/kaggle/<sweep>/ (never overwrite, read back, SHA-256), and commits the files back to the branch;
#  2. here: fetch them, check each SHA-256, shape 540 x 960 float32, and the parted share against S_<sweep>.json;
#  3. here: paint with tools/fig13/paint_sweep_frames.py (picture work stays in the container: "Kaggle is for data"), every pixel read back;
#  4. push the painted frames; the workflow stores them under data/fig13/fractal-time/runs/sweeps-curves-<sweep>/ and deletes the branch;
#  5. write notes/fig13/runs/r2/kaggle-<sweep>.json and sweeps-curves-<sweep>.json; copy the frames to tools/fig13/gift/curves/ (git-ignored,
#     the page's local data folder) and test the page in headless Chromium.
# --dry: nothing is uploaded; every key is downloaded from R2 and compared with the local bytes (proves the route on a sweep already stored);
#        the indexes are written to /tmp/sweep_land_<sweep>/ and compared with the ones in git.
import sys, os, json, time, shutil, subprocess, hashlib
import numpy as np
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sweep, kernel = sys.argv[1], sys.argv[2]; dry = '--dry' in sys.argv
BR = f'transit-sweep-{sweep}' + ('-dry' if dry else ''); W = f'/tmp/sweep_land_{sweep}'; RAWP = f'data/fig13/fractal-time/runs/kaggle/{sweep}/'
PNGP = f'data/fig13/fractal-time/runs/sweeps-curves-{sweep}/'; GH = 'repos/Numa1997/SiteTest'
def sh(*a, cwd=None, check=True): return subprocess.run(a, cwd=cwd, check=check, capture_output=True, text=True).stdout.strip()
def log(m): print(time.strftime('%H:%M:%S'), m, flush=True)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def push_and_wait(tree, msg):
    head = sh('git', 'rev-parse', 'HEAD', cwd=tree) if os.path.exists(os.path.join(tree, '.git')) else None
    sh('git', 'add', '-A', cwd=tree); sh('git', '-c', 'user.name=Numa Koudsie', '-c', 'user.email=numakoudsie@gmail.com', 'commit', '-qm', msg, cwd=tree)
    sha_c = sh('git', 'rev-parse', 'HEAD', cwd=tree)
    for i in range(4):
        if subprocess.run(['git', 'push', '-q', 'origin', f'HEAD:refs/heads/{BR}'], cwd=tree).returncode == 0: break
        time.sleep(2 ** (i + 2))
    else: raise SystemExit('push failed')
    log(f'pushed {sha_c[:7]} to {BR}; waiting for the workflow')
    t0 = time.time()
    while True:
        time.sleep(20)
        runs = json.loads(sh('gh', 'api', f'{GH}/actions/runs?branch={BR}&per_page=10', check=False) or '{}').get('workflow_runs', [])
        r = [x for x in runs if x['head_sha'] == sha_c]
        if r and r[0]['status'] == 'completed':
            if r[0]['conclusion'] != 'success': raise SystemExit(f"workflow {r[0]['conclusion']}: {r[0]['html_url']}")
            log(f"workflow done in {time.time() - t0:.0f} s: {r[0]['html_url']}"); return r[0]['html_url']
        if time.time() - t0 > 3600: raise SystemExit('workflow did not finish within 1 h')
shutil.rmtree(W, ignore_errors=True); os.makedirs(W); T = os.path.join(W, 'branch'); os.makedirs(os.path.join(T, 'transit')); os.makedirs(os.path.join(T, '.github/workflows'))
sh('git', 'init', '-q', T); sh('git', 'remote', 'add', 'origin', sh('git', 'remote', 'get-url', 'origin', cwd=REPO), cwd=T)
shutil.copy(os.path.join(REPO, 'tools/fig13/sweep_land.yml'), os.path.join(T, '.github/workflows/sweep-land.yml'))
shutil.copy(os.path.join(REPO, 'tools/fig13/sweep_land_act.py'), os.path.join(T, 'transit/act.py'))
json.dump(dict(mode='fetch', kernel=kernel, sweep=sweep, frames=48, prefix=RAWP, dry=dry), open(os.path.join(T, 'transit/request.json'), 'w'))
sh('git', 'checkout', '-q', '--orphan', BR, cwd=T); run1 = push_and_wait(T, f'transit: fetch {kernel} ({sweep})')
# 2. fetch and check
sh('git', 'fetch', '-q', 'origin', BR, cwd=T); sh('git', 'reset', '-q', '--hard', 'FETCH_HEAD', cwd=T)
F = json.load(open(os.path.join(T, 'transit/fetched.json'))); RAW = os.path.join(T, 'transit/raw')
for r in F['files']: assert sha(os.path.join(RAW, r['file'])) == r['sha256'], r['file']
M = json.load(open(os.path.join(RAW, f'S_{sweep}.json'))); kick = sorted((f for f in M['frames'] if f['kind'] == 'kick'), key=lambda f: f['k'])
assert len(kick) == 48 and [f['k'] for f in kick] == list(range(48))
for f in kick:
    t = np.load(os.path.join(RAW, f['file'])); assert t.shape == (540, 960) and t.dtype == np.float32, (f['file'], t.shape, t.dtype)
    assert float((t >= 0).mean()) == f['parted'], (f['file'], float((t >= 0).mean()), f['parted'])
log(f"raw checked: {len(F['files'])} files, SHA-256 equal to what the workflow stored; 48 maps 540 x 960 float32; parted shares equal the run's record "
    f"({min(f['parted'] for f in kick):.4f} to {max(f['parted'] for f in kick):.4f}); GPU = CPU: {M['checks']}")
# 3. paint here
IN, OUT = os.path.join(W, 'in'), os.path.join(T, 'transit/painted'); os.makedirs(os.path.join(IN, 'scripts'))
for r in F['files']: shutil.copy(os.path.join(RAW, r['file']), IN)
shutil.copy(os.path.join(REPO, 'tools/fig13/watch_scale.py'), os.path.join(IN, 'scripts'))
print(sh(sys.executable, os.path.join(REPO, 'tools/fig13/paint_sweep_frames.py'), IN, OUT))
P = json.load(open(os.path.join(OUT, sweep, 'frames.json'))); assert P['readback_all'] and len(P['frames']) == 48
shutil.rmtree(RAW)                                                         # the raw maps are in R2; the branch need not carry them again
files = sorted(os.path.relpath(os.path.join(dp, x), OUT) for dp, _, xs in os.walk(OUT) for x in xs)
json.dump(dict(files=[dict(path='painted/' + f, key=PNGP + f) for f in files]), open(os.path.join(T, 'transit/manifest.json'), 'w'), indent=1)
json.dump(dict(mode='store', sweep=sweep, dry=dry), open(os.path.join(T, 'transit/request.json'), 'w'))
os.remove(os.path.join(T, 'transit/fetched.json')); run2 = push_and_wait(T, f'transit: store painted frames ({sweep})')
# 5. indexes
def index(prefix, rows, note):
    rows = [dict(key=prefix + r['file'], file=r['file'], size=r['size'], sha256=r['sha256'], url='/r2/' + prefix + r['file']) for r in rows]
    return dict(store='r2', bucket='phyein-usul-runs', served_at='/r2/', prefix=prefix, note=note, total_bytes=sum(r['size'] for r in rows), files=rows)
kn = kernel.split('/')[-1]; day = time.strftime('%-d %b %Y')
I1 = index(RAWP, F['files'], f"Kaggle sweep {sweep} ({kernel}, two T4, {day}; tools/fig13/kaggle_sweep.py): {M['note']}; kick map 960x540 on spin/fold axes, "
           f"t* float32 s, watch 100 units (31.9 s); GPU = CPU identical on 256 starts; stored by tools/fig13/sweep_land.py")
I2 = index(PNGP, [dict(file=f, size=os.path.getsize(os.path.join(OUT, f)), sha256=sha(os.path.join(OUT, f))) for f in files],
           f"Kick maps of {sweep} painted on the fixed warm scale for the slider page tools/fig13/gift/shapes.html (in the Claude container, "
           f"tools/fig13/sweep_land.py), 48 frames, every pixel read back identical; watch 31.9 s")
dest = W if dry else os.path.join(REPO, 'notes/fig13/runs/r2')
json.dump(I1, open(os.path.join(dest, f'kaggle-{sweep}.json'), 'w'), indent=1, ensure_ascii=False)
json.dump(I2, open(os.path.join(dest, f'sweeps-curves-{sweep}.json'), 'w'), indent=1, ensure_ascii=False)
if dry:
    for name, mine in ((f'kaggle-{sweep}.json', I1), (f'sweeps-curves-{sweep}.json', I2)):
        p = os.path.join(REPO, 'notes/fig13/runs/r2', name)
        if os.path.exists(p):
            old = {r['file']: (r['size'], r['sha256']) for r in json.load(open(p))['files']}; new = {r['file']: (r['size'], r['sha256']) for r in mine['files']}
            log(f"{name}: {sum(old.get(k) == v for k, v in new.items())} of {len(new)} files identical to the index in git")
# local data folder of the page (git-ignored) and the browser test
G = os.path.join(REPO, 'tools/fig13/gift/curves'); shutil.rmtree(os.path.join(G, sweep), ignore_errors=True); shutil.copytree(os.path.join(OUT, sweep), os.path.join(G, sweep))
sys.path.insert(0, os.path.join(REPO, 'tools/fig13')); import watch_scale as WS
json.dump(WS.LUT.tolist(), open(os.path.join(G, 'lut.json'), 'w'))
tr = subprocess.run(['node', os.path.join(REPO, 'tools/fig13/sweep_land_test.cjs'), sweep, W], capture_output=True, text=True); print(tr.stdout, tr.stderr)
if tr.returncode: raise SystemExit('browser test failed')
log(f'DONE {sweep}: maps {RAWP} ({run1}); frames {PNGP} ({run2})' + (' [dry: nothing uploaded]' if dry else ''))
