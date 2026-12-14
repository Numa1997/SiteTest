# Fig. 13, eye watch: send files to R2 through a temporary GitHub branch (the container reaches neither Cloudflare nor Kaggle; GitHub
# Actions reaches both, with the repository's secrets).
#   python3 transit.py store LOCAL=REL [LOCAL=REL ...]      store local files at data/fig13/fractal-time/eye-live/v1/REL
#   python3 transit.py kaggle OWNER/KERNEL TAG              store the output of a finished Kaggle run (its land.json says what and where)
#   python3 transit.py stream1024 URL SHA256                the live player's 1024 stream from the merged eye at URL (stream1024.py)
# Pushes an orphan branch film-transit-eyelive-<tag>-<time> holding the transit workflow template (.github/workflows/fetch.yml at commit
# 2f7fc6cf), transit_act.py as transit/act.py and the request; the workflow stores each key once (tools/sims/r2.py: never overwrites, reads
# back, compares SHA-256) and deletes the branch. Waits up to 1 h for the workflow and prints its result.
import json, os, shutil, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phys
PREFIX = os.environ.get('TRANSIT_PREFIX', 'data/fig13/fractal-time/eye-live/v1/'); GH = 'repos/Numa1997/SiteTest'
REPO = os.path.abspath(os.path.join(phys.HERE, '..', '..', '..'))
def sh(*a, cwd=None, check=True): return subprocess.run(a, cwd=cwd, check=check, capture_output=True, text=True).stdout.strip()
mode = sys.argv[1]; tag = sys.argv[3] if mode == 'kaggle' else ('s1024' if mode == 'stream1024' else 'store')
W = f'/tmp/eyelive-transit-{tag}-{os.getpid()}'; shutil.rmtree(W, ignore_errors=True); os.makedirs(f'{W}/transit/f'); os.makedirs(f'{W}/.github/workflows')
sh('git', 'init', '-q', W); sh('git', 'checkout', '-q', '--orphan', 'x', cwd=W)
open(f'{W}/.github/workflows/fetch.yml', 'w').write(sh('git', 'show', '2f7fc6cf:.github/workflows/fetch.yml', cwd=REPO) + '\n')
shutil.copyfile(os.path.join(phys.HERE, 'transit_act.py'), f'{W}/transit/act.py')
if mode == 'store':
    man = []
    for arg in sys.argv[2:]:
        src, rel = arg.split('='); name = rel.replace('/', '__'); dst = f'{W}/transit/f/{name}'; shutil.copyfile(src, dst)
        assert os.path.getsize(dst) < 95e6, f'{rel}: too big for one git file'
        man.append(dict(path='f/' + name, key=PREFIX + rel, sha256=phys.sha256(dst), size=os.path.getsize(dst)))
    json.dump(dict(mode='store'), open(f'{W}/transit/request.json', 'w')); json.dump(dict(files=man), open(f'{W}/transit/manifest.json', 'w'), indent=1)
elif mode == 'stream1024':
    shutil.copyfile(os.path.join(phys.HERE, 'stream1024.py'), f'{W}/transit/stream1024.py')
    json.dump(dict(mode='stream1024', url=sys.argv[2], sha256=sys.argv[3], prefix=PREFIX), open(f'{W}/transit/request.json', 'w'))
else:
    json.dump(dict(mode='kaggle', kernel=sys.argv[2], tag=tag, prefix=PREFIX), open(f'{W}/transit/request.json', 'w'))
BR = f'film-transit-eyelive-{tag}-{time.strftime("%H%M%S")}'
sh('git', 'remote', 'add', 'origin', sh('git', 'remote', 'get-url', 'origin', cwd=REPO), cwd=W)
sh('git', 'add', '-A', cwd=W); sh('git', '-c', 'user.name=Numa Koudsie', '-c', 'user.email=170558205+Numa1997@users.noreply.github.com', 'commit', '-qm', f'transit: eye-live {tag} to R2', cwd=W)
c = sh('git', 'rev-parse', 'HEAD', cwd=W)
for i in range(4):
    if subprocess.run(['git', 'push', '-q', 'origin', f'HEAD:refs/heads/{BR}'], cwd=W).returncode == 0: break
    time.sleep(2 ** (i + 2))
else: raise SystemExit('push failed')
print('pushed', BR, flush=True); t0 = time.time()
while time.time() - t0 < 3600:
    time.sleep(30)
    runs = json.loads(sh('gh', 'api', f'{GH}/actions/runs?branch={BR}&per_page=5', check=False) or '{}').get('workflow_runs', [])
    r = [x for x in runs if x['head_sha'] == c]
    if r and r[0]['status'] == 'completed':
        print(r[0]['conclusion'], r[0]['html_url'], flush=True); shutil.rmtree(W, ignore_errors=True)
        raise SystemExit(0 if r[0]['conclusion'] == 'success' else 1)
raise SystemExit('workflow did not finish within 1 h')
