# Fig. 13, eye watch, the 1024 fill on GitHub runners: join the shards (fill_shard.py) into the fill's checkpoints, in the same format as
# the Kaggle route (kaggle_fill.py) and the engine, run the merge, and list the files for R2.
#   python3 fill_gather.py SETUP512 CPU_CKPT STOP_STEP SHARD_DIR N_SHARDS TEST_JSON OUT_DIR TAG
# Writes OUT_DIR/setup-fill1024.npz, OUT_DIR/fill-k<step>.npz for every 500 s and STOP_STEP, OUT_DIR/eye1024-k<STOP>.npz (+ .json) from
# fill_merge.py, and OUT_DIR/manifest.json (file, key under data/fig13/fractal-time/eye-live/v1/, SHA-256). Refuses if a shard is missing.
import glob, hashlib, json, os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phys, fill
setup512, cpu, stop, sd, ns, test, out, tag = sys.argv[1:9]; stop, ns = int(stop), int(ns); os.makedirs(out, exist_ok=True); H = phys.HRUN
PFX = 'data/fig13/fractal-time/eye-live/v1/'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
LT = fill.lattice(); new = np.flatnonzero(~LT['old']); n = new.size
FS = f'{out}/setup-fill1024.npz'
np.savez(FS, idx=LT['idx'][new], row=LT['row'][new], col=LT['col'][new], X=LT['X'][new], Y=LT['Y'][new], p1=LT['p1'][new], p2=LT['p2'][new],
         N=np.int64(fill.N2), Kmax=np.float64(600.0), h=np.float64(H), twin=np.float64(phys.TWIN), thr=np.float64(phys.THR),
         consts=np.array([phys.A, phys.B, phys.C, phys.U1, phys.U2]), stop_step=np.int64(stop))
ks = sorted({int(os.path.basename(p).split('-k')[1][:-4]) for p in glob.glob(f'{sd}/shard-*-k*.npz')})
assert stop in ks, f'no shard reached step {stop}'
man = [dict(path=FS, key=PFX + 'fill1024/setup/setup-fill1024.npz'), dict(path=test, key=PFX + f'fill1024/checks/test-{tag}.json')]
for k in ks:
    F = dict(k=np.int64(k), idx=LT['idx'][new], S=np.zeros((8, n)), TS=np.zeros(n, np.int64), T1=np.zeros(n, np.int64), T2=np.zeros(n, np.int64),
             E0=np.zeros(n), E0t=np.zeros(n), dEmax=np.zeros(n, np.float32))
    for s in range(ns):
        p = f'{sd}/shard-{s:03d}-k{k:010d}.npz'; assert os.path.exists(p), f'missing {p}'; D = dict(np.load(p)); pos = np.arange(s, n, ns)
        assert np.array_equal(D['idx'], F['idx'][pos]) and int(D['k']) == k
        for f in ('S', 'TS', 'T1', 'T2', 'E0', 'E0t', 'dEmax'): F[f][..., pos] = D[f]
    act = F['TS'] < 0; S = F['S']; r = phys.growth_ratio(F['T1'], F['T2'], F['TS']); c = np.zeros(n, np.int8); p = F['TS'] >= 0
    c[p] = 4; c[p & (r <= phys.CHAOS_R)] = 1; c[p & (r >= phys.SHEAR_R)] = 2; c[p & (r > phys.CHAOS_R) & (r < phys.SHEAR_R)] = 3
    F.update(cls=c, ratio=r.astype(np.float32), lyS=np.zeros((8, 0)), lysum=np.zeros(0), lam=np.zeros(0),
             gap=np.where(act, np.log10(np.maximum(np.sqrt(((S[:4] - S[4:]) ** 2).sum(0)), 1e-300)), np.log10(phys.THR)).astype(np.float32))
    path = f'{out}/fill-k{k:010d}.npz'; np.savez(path, **F); man.append(dict(path=path, key=PFX + f'fill1024/state/k{k:010d}.npz'))
    print(f'k = {k} ({k * H:.0f} s): together {act.sum()}/{n}; chaos {(c == 1).sum()}, shear {(c == 2).sum()}, between {(c == 3).sum()}', flush=True)
M = f'{out}/eye1024-k{stop:010d}.npz'
r = subprocess.run([sys.executable, os.path.join(phys.HERE, 'fill_merge.py'), setup512, cpu, FS, f'{out}/fill-k{stop:010d}.npz', M, '--test', test],
                   capture_output=True, text=True); print(r.stdout + r.stderr, flush=True)
if r.returncode: raise SystemExit('merge refused')
man += [dict(path=M, key=PFX + f'fill1024/eye1024/eye1024-k{stop:010d}.npz'), dict(path=M[:-4] + '.json', key=PFX + f'fill1024/eye1024/eye1024-k{stop:010d}.json')]
for m in man: m['sha256'] = sha(m['path']); m['size'] = os.path.getsize(m['path'])
json.dump(dict(files=man, tag=tag), open(f'{out}/manifest.json', 'w'), indent=1); print(f'{len(man)} files for R2', flush=True)
