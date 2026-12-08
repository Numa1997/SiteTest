# Fig. 13, endless eye watch: send one checkpoint, its pictures and the run status to R2.
#   python3 store.py RUN_DIR STEP
# Route (the container reaches neither Cloudflare nor phyeinusul.com): push a temporary orphan branch film-transit-eyelive-<step>-<time>
# holding the workflow template .github/workflows/fetch.yml of the transit route, tools/fig13/sweep_land_act.py in "store" mode, a
# manifest and the files. The workflow stores each file with tools/sims/r2.py from main (never overwrites a key, reads back, compares
# SHA-256) and deletes the branch. Keys: data/fig13/fractal-time/eye-live/v1/<kind>/<name>. Nothing of this lands in main or in git history
# of any lasting branch. Writes RUN_DIR/stored/<step>.json with the keys and SHA-256 once the workflow has succeeded; a failure leaves
# the checkpoint local and the next call tries again (the engine never waits for this).
import json, os, shutil, subprocess, sys, time, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phys
RUN, k = sys.argv[1], int(sys.argv[2]); PREFIX = 'data/fig13/fractal-time/eye-live/v1/'; GH = 'repos/Numa1997/SiteTest'
REPO = os.path.abspath(os.path.join(phys.HERE, '..', '..', '..')); os.makedirs(f'{RUN}/stored', exist_ok=True)
def sh(*a, cwd=None, check=True): return subprocess.run(a, cwd=cwd, check=check, capture_output=True, text=True).stdout.strip()
def log(m): print(time.strftime('%Y-%m-%d %H:%M:%S'), f'[store {k}]', m, flush=True)
done = {os.path.basename(p)[:-5] for p in glob.glob(f'{RUN}/stored/*.json')}
# everything not yet stored up to this step: checkpoints at upload marks, every picture, the setup, the logs (logs under a step-stamped name)
files = []
if 'setup' not in done: files.append(('setup.npz', 'setup/setup.npz'))
for p in sorted(glob.glob(f'{RUN}/ckpt/k*.npz')):
    kk = int(os.path.basename(p)[1:-4])
    if kk <= k and kk % 1200000 == 0 and f'k{kk:010d}' not in done: files.append((p, f'state/k{kk:010d}.npz'))
for p in sorted(glob.glob(f'{RUN}/pics/t*.png')):
    if os.path.basename(p)[:-4] not in done and int(os.path.basename(p)[1:-4]) <= round(k * phys.HRUN): files.append((p, 'pics/' + os.path.basename(p)))
for p in sorted(glob.glob(f'{RUN}/pics/t*.json')):      # the numbers of each picture (live.py), marker <stem>_json
    if os.path.basename(p)[:-5] + '_json' not in done and int(os.path.basename(p)[1:-5]) <= round(k * phys.HRUN): files.append((p, 'pics/' + os.path.basename(p)))
for p in sorted(glob.glob(f'{RUN}/stream/c*.bin') + glob.glob(f'{RUN}/stream/c*.json')):   # the parting stream (live.py), marker stream_<name>
    if 'stream_' + os.path.basename(p) not in done and int(os.path.basename(p)[1:7]) * 240000 <= k: files.append((p, 'stream/' + os.path.basename(p)))
if os.environ.get('EYELIVE_LOG', '1') != '0':
    files.append((f'{RUN}/run.log', f'logs/run-k{k:010d}-{time.strftime("%H%M%S")}.log'))   # stamped: two uploads at one step never share a key
if os.path.exists(f'{RUN}/check2000.json') and 'check2000' not in done: files.append((f'{RUN}/check2000.json', 'checks/check2000.json'))
if not files: log('nothing new to send'); raise SystemExit(0)
W = f'/tmp/eyelive-transit-{k}'; shutil.rmtree(W, ignore_errors=True); os.makedirs(f'{W}/transit/f'); os.makedirs(f'{W}/.github/workflows')
sh('git', 'init', '-q', W); sh('git', 'checkout', '-q', '--orphan', 'x', cwd=W)
sh('git', 'show', '2f7fc6cf:.github/workflows/fetch.yml', cwd=REPO)  # proves the template exists
open(f'{W}/.github/workflows/fetch.yml', 'w').write(sh('git', 'show', '2f7fc6cf:.github/workflows/fetch.yml', cwd=REPO) + '\n')
open(f'{W}/transit/act.py', 'w').write(sh('git', 'show', 'origin/claude/project-thread-3qwlz5:tools/fig13/sweep_land_act.py', cwd=REPO) + '\n')
man = []
for src, rel in files:
    name = rel.replace('/', '__'); dst = f'{W}/transit/f/{name}'; shutil.copyfile(src if os.path.isabs(src) else f'{RUN}/{src}', dst)
    assert os.path.getsize(dst) < 95e6, f'{rel}: too big for one git file'
    man.append(dict(path='f/' + name, key=PREFIX + rel, sha256=phys.sha256(dst), size=os.path.getsize(dst)))
json.dump(dict(mode='store'), open(f'{W}/transit/request.json', 'w')); json.dump(dict(files=man), open(f'{W}/transit/manifest.json', 'w'), indent=1)
BR = f'film-transit-eyelive-{k}-{time.strftime("%H%M%S")}'
url = sh('git', 'remote', 'get-url', 'origin', cwd=REPO); sh('git', 'remote', 'add', 'origin', url, cwd=W)
sh('git', 'add', '-A', cwd=W); sh('git', '-c', 'user.name=Numa Koudsie', '-c', 'user.email=170558205+Numa1997@users.noreply.github.com', 'commit', '-qm', f'transit: eye-live step {k} to R2', cwd=W)
c = sh('git', 'rev-parse', 'HEAD', cwd=W)
for i in range(4):
    if subprocess.run(['git', 'push', '-q', 'origin', f'HEAD:refs/heads/{BR}'], cwd=W).returncode == 0: break
    time.sleep(2 ** (i + 2))
else: log('push failed; files stay local, next upload retries'); raise SystemExit(1)
log(f'pushed {BR} ({len(man)} files); waiting for the workflow'); t0 = time.time()
while time.time() - t0 < 3600:
    time.sleep(30)
    runs = json.loads(sh('gh', 'api', f'{GH}/actions/runs?branch={BR}&per_page=5', check=False) or '{}').get('workflow_runs', [])
    r = [x for x in runs if x['head_sha'] == c]
    if r and r[0]['status'] == 'completed':
        if r[0]['conclusion'] != 'success': log(f"workflow {r[0]['conclusion']}: {r[0]['html_url']}"); raise SystemExit(1)
        for f, (src, rel) in zip(man, files):
            stem = os.path.basename(rel).rsplit('.', 1)[0] if not rel.startswith('setup') else 'setup'
            if rel.endswith('.json') and rel.startswith('pics/'): stem += '_json'
            if rel.startswith('stream/'): stem = 'stream_' + os.path.basename(rel)
            if rel.startswith('logs/'): continue
            json.dump(dict(f, url='https://phyeinusul.com/r2/' + f['key'], workflow=r[0]['html_url']), open(f'{RUN}/stored/{stem}.json', 'w'), indent=1)
        log(f"stored in R2: {r[0]['html_url']}"); shutil.rmtree(W, ignore_errors=True); raise SystemExit(0)
log('workflow did not finish within 1 h'); raise SystemExit(1)
