# Fig. 13 shape grid (grid17), landing step run by the TEMPORARY workflow tools/fig13/grid17/land.yml on a branch film-transit-grid17-*.
# Why: the Claude cloud container reaches neither Kaggle nor R2; GitHub Actions reaches both with the repository's secrets.
# Reads transit/request.json:
#   mode "fetch": download the output of the Kaggle notebook numakoudsie/fig-13-shape-grid, check it (GPU = CPU on the test kicks, every map
#                 listed, shape 270 x 480 float32, parted share as recorded, every state file's kicks = the map's unparted kicks), store EVERY
#                 file in R2 under data/fig13/fractal-time/runs/kaggle/grid17/ (tools/sims/r2.py: never overwrite, read back, SHA-256),
#                 then commit the maps and the record (not the large state files) back to this branch for painting in the container.
#   mode "store": store every file of transit/manifest.json in R2 the same way, then delete this branch.
import json, os, sys, hashlib, subprocess
import numpy as np
sys.path.insert(0, 'transit'); import r2
R = json.load(open('transit/request.json'))
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
def store(path, key):
    s, n = sha(path), os.path.getsize(path); print(r2.put(path, key, s, n), key, n, flush=True); return dict(key=key, size=n, sha256=s)
if R['mode'] == 'fetch':
    d = 'transit/raw'; os.makedirs(d, exist_ok=True)
    subprocess.run(['kaggle', 'kernels', 'output', R['kernel'], '-p', d], check=True)
    M = json.load(open(f'{d}/S_grid17.json')); fr = sorted(M['frames'], key=lambda f: f['k'])
    for k, c in M['checks'].items(): assert c['identical'] == 1.0, ('GPU against CPU not identical', k, c)
    for f in fr:
        t = np.load(f"{d}/{f['file']}"); assert t.shape == (270, 480) and t.dtype == np.float32, (f['file'], t.shape)
        assert float((t >= 0).mean()) == f['parted'], f['file']
        st = np.load(f"{d}/S_grid17_state_{f['k']:03d}.npz"); un = np.flatnonzero(t.ravel() < 0)
        assert np.array_equal(np.sort(st['idx']), un) and st['Q'].shape == (un.size, 8), ('state does not match the map', f['k'])
    print(len(fr), 'maps checked; GPU = CPU:', M['checks'], flush=True)
    rows = [dict(file=x, **store(os.path.join(d, x), R['prefix'] + x)) for x in sorted(os.listdir(d))]
    for x in os.listdir(d):
        if x.endswith('.npz'): os.remove(os.path.join(d, x))
    json.dump(dict(request=R, files=rows), open('transit/fetched.json', 'w'), indent=1)
elif R['mode'] == 'store':
    rows = [store(os.path.join('transit', f['path']), f['key']) for f in json.load(open('transit/manifest.json'))['files']]
    open('transit/delete-branch', 'w').close()
print('done', R['mode'], flush=True)
