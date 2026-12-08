# Runs inside the temporary workflow tools/fig13/sweep_land.yml (copied to transit/act.py). See that file.
import json, os, sys, hashlib, subprocess, glob
sys.path.insert(0, 'transit'); import r2
R = json.load(open('transit/request.json')); dry = R.get('dry', False)
if R['mode'] == 'delete': open('transit/delete-branch', 'w').close(); print('failed transit branch: delete'); raise SystemExit(0)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def store(path, key, strict=True):
    s, n = sha(path), os.path.getsize(path)
    if dry:
        got = r2.read_back(key); ok = got == (n, s); print('DRY', key, 'R2 holds the same bytes' if ok else f'DIFFERS: R2 {got}, local {(n, s)}', flush=True)
        if not ok and strict: raise SystemExit('dry run: R2 differs at ' + key)
    else:
        print(r2.put(path, key, s, n), key, flush=True)
    return dict(key=key, size=n, sha256=s)
if R['mode'] == 'fetch':
    d = 'transit/raw'; os.makedirs(d, exist_ok=True)
    subprocess.run(['kaggle', 'kernels', 'output', R['kernel'], '-p', d], check=True)
    if not os.path.exists(f"{d}/S_{R['sweep']}.json"): raise SystemExit(f"no output from {R['kernel']} yet: the Kaggle run has not finished (got: {os.listdir(d)})")
    sw = R['sweep']; M = json.load(open(f'{d}/S_{sw}.json')); kick = [f for f in M['frames'] if f['kind'] == 'kick']
    assert M['sweep'] == sw and len(kick) == R['frames'], (M['sweep'], len(kick))
    for k, c in M['checks'].items(): assert c['identical'] == 1.0, ('GPU against CPU not identical', k, c)
    keep = [f'S_{sw}.json'] + [f['file'] for f in sorted(kick, key=lambda f: f['k'])] + [x for x in ('progress.log', 'timing.json') if os.path.exists(f'{d}/{x}')]
    for x in os.listdir(d):
        if x not in keep: os.remove(os.path.join(d, x))
    rows = [dict(file=x, **store(os.path.join(d, x), R['prefix'] + x)) for x in keep]
    json.dump(dict(request=R, files=rows), open('transit/fetched.json', 'w'), indent=1)
elif R['mode'] == 'store':
    rows = [dict(file=f['path'], **store(os.path.join('transit', f['path']), f['key'], strict=False)) for f in json.load(open('transit/manifest.json'))['files']]
    open('transit/delete-branch', 'w').close()
print('done', R['mode'], 'dry' if dry else '', flush=True)
