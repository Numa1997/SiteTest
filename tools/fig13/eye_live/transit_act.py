# Fig. 13, eye watch: runs inside the temporary transit workflow (copied to transit/act.py by transit.py; see that file).
# mode "store":  store every file of transit/manifest.json in R2 (each key once: tools/sims/r2.py never overwrites, reads back, compares SHA-256).
# mode "kaggle": download the output of the finished Kaggle kernel R["kernel"], read its land.json (written by kaggle_watch.py: the files
#                that go to R2 and their keys under the eye-live prefix), check each file's SHA-256 against land.json, store them in R2.
# mode "stream1024": download the merged 1024 eye from R["url"], check its SHA-256, write the player's 1024 stream with stream1024.py
#                and store each chunk under the eye-live prefix at stream1024/.
# All modes end by deleting the branch, so nothing of this stays in git.
import json, os, sys, hashlib, subprocess
sys.path.insert(0, 'transit'); import r2
R = json.load(open('transit/request.json'))
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def store(path, key, want=None):
    s, n = sha(path), os.path.getsize(path)
    if want is not None and s != want: raise SystemExit(f'{key}: SHA-256 {s} differs from the run\'s {want}')
    print(r2.put(path, key, s, n), key, flush=True); return dict(key=key, size=n, sha256=s)
open('transit/delete-branch', 'w').close()
if R['mode'] == 'store':
    for f in json.load(open('transit/manifest.json'))['files']: store(os.path.join('transit', f['path']), f['key'], f['sha256'])
elif R['mode'] == 'stream1024':     # the player's 1024 stream from the merged eye in R2 (stream1024.py, copied to transit/)
    src = 'transit/eye1024.npz'   # curl, as fill_inputs.sh: the site refuses Python's urllib (HTTP 403)
    subprocess.run(['curl', '-fsSL', '--retry', '3', R['url'], '-o', src], check=True)
    if sha(src) != R['sha256']: raise SystemExit(f"{R['url']}: SHA-256 {sha(src)} differs from {R['sha256']}")
    subprocess.run([sys.executable, 'transit/stream1024.py', src, 'transit/s'], check=True)
    for x in sorted(os.listdir('transit/s')): store(os.path.join('transit/s', x), R['prefix'] + 'stream1024/' + x)
elif R['mode'] == 'kaggle':
    d = 'transit/raw'; os.makedirs(d, exist_ok=True)
    subprocess.run(['kaggle', 'kernels', 'output', R['kernel'], '-p', d], check=True)
    found = {}
    for root, _, names in os.walk(d):
        for x in names: found.setdefault(x, os.path.join(root, x))
    if 'land.json' not in found: raise SystemExit(f"no land.json in the output of {R['kernel']}: the run has not finished ({sorted(found)[:20]})")
    L = json.load(open(found['land.json']))
    for f in L['files']: store(found[f['name']], R['prefix'] + f['rel'], f['sha256'])
    store(found['land.json'], R['prefix'] + f"runs/{R['tag']}-land.json")
print('done', R['mode'], flush=True)
