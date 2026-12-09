# Fig. 13 eye fill on GitHub runners, last step: store every file of fill_gather.py's manifest in R2 once (transit/r2.py, copied from
# main: never overwrite, read back, compare SHA-256), with the log and the timing, and write the landing list.
#   python3 fill_store.py MANIFEST SHARD_DIR TAG
# Keys under data/fig13/fractal-time/eye-live/v1/: fill1024/setup, fill1024/checks/test-TAG.json, fill1024/state/k*.npz,
# fill1024/eye1024/eye1024-k*.npz (+ .json), logs/fill-TAG.log, runs/TAG-timing.json and runs/TAG-land.json (this list, stored last).
import glob, hashlib, json, os, sys
sys.path.insert(0, 'transit'); import r2
man, sd, tag = sys.argv[1:4]; PFX = 'data/fig13/fractal-time/eye-live/v1/'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
files = json.load(open(man))['files']
tim = dict(tag=tag, test=json.load(open(f'{sd}/test.json')), shards=[json.load(open(p)) for p in sorted(glob.glob(f'{sd}/shard-???.json'))])
json.dump(tim, open(f'{sd}/timing.json', 'w'), indent=1)
files += [dict(path=f'{sd}/fill.log', key=PFX + f'logs/fill-{tag}.log'), dict(path=f'{sd}/timing.json', key=PFX + f'runs/{tag}-timing.json')]
land = []
for f in files:
    h, n = sha(f['path']), os.path.getsize(f['path']); r = r2.put(f['path'], f['key'], h, n)
    land.append(dict(key=f['key'], sha256=h, size=n)); print(r, f['key'], n, flush=True)
json.dump(dict(tag=tag, files=land), open(f'{sd}/land.json', 'w'), indent=1)
p = f'{sd}/land.json'; print(r2.put(p, PFX + f'runs/{tag}-land.json', sha(p), os.path.getsize(p)), flush=True)
