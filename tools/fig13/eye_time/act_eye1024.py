# Transit step (runs in GitHub Actions, copied by fetch_eye1024.sh): the merged 1024 eye (143 MB) is over GitHub's 100 MB file limit,
# so it is read here and only what the film needs is committed: setup (sel = idx, X, Y, p1, p2, N, Kmax, h) and checkpoint (k, TS, cls).
import json, os, sys, hashlib, io
import numpy as np
sys.path.insert(0, 'transit'); import r2
KEY = 'data/fig13/fractal-time/eye-live/v1/fill1024/eye1024/eye1024-k0009360000.npz'
SHA = '9bb9ceb28e8003fb313172a697cb27d1c9194b20b625fd7414b065cf6143b62d'
raw = r2.client().get_object(Bucket=r2.BUCKET, Key=KEY)['Body'].read(); h = hashlib.sha256(raw).hexdigest(); print(KEY, len(raw), h, flush=True)
if h != SHA: raise SystemExit('sha differs')
E = np.load(io.BytesIO(raw)); os.makedirs('transit/raw', exist_ok=True)
idx = E['idx'].astype(np.int64); assert (np.diff(idx) > 0).all() and (idx == E['row'].astype(np.int64) * 1024 + E['col']).all()
np.savez_compressed('transit/raw/eye1024__setup1024.npz', sel=idx, X=E['X'], Y=E['Y'], p1=E['p1'], p2=E['p2'], N=np.int64(1024), Kmax=np.float64(600.0), h=np.float64(1 / 2400), src=E['src'])
np.savez_compressed('transit/raw/eye1024__k0009360000.npz', k=np.int64(9360000), TS=E['TS'], cls=E['cls'])
rows = [dict(key=KEY, size=len(raw), sha256=h, fields=E.files, n=int(idx.size))] + [dict(file=f, size=os.path.getsize('transit/raw/' + f)) for f in os.listdir('transit/raw')]
json.dump(dict(files=rows), open('transit/fetched.json', 'w'), indent=1); print(rows)
