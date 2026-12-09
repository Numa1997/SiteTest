# Fig. 13, eye watch: merge the 512 run (CPU) and the 1024 fill (GPU) into one 1024 x 1024 eye at one step.
#   python3 fill_merge.py SETUP512 CKPT512 SETUP_FILL CKPT_FILL OUT.npz [--test TEST.json]
#   python3 fill_merge.py SETUP512 CKPT512 --dry OUT.npz      (no fill yet: a stand-in fill of unmoved points, to check the plumbing)
# Nothing is recomputed: every number is copied from the two checkpoints. The old points sit at even (row, column) of the shared lattice
# (fill.py); the merge checks, and stops on any failure, that
#   both checkpoints are at the same step, with the same step size, twin, threshold and constants;
#   the 512 points are the even lattice points bit for bit (X, Y, p1, p2), the fill's points are the others bit for bit;
#   together they are every disc point of the lattice, each once.
# OUT.npz: N, k, idx = row * 1024 + col, row, col, X, Y, p1, p2, src (0 = 512 run, 1 = fill), S (8, n), TS, T1, T2, cls, ratio, E0, E0t,
# gap, dEmax, sorted by idx (row by row). The report (OUT.json) lists the checks and every test point whose GPU result differs from the CPU.
import argparse, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phys, fill
ap = argparse.ArgumentParser(); ap.add_argument('setup512'); ap.add_argument('ckpt512'); ap.add_argument('rest', nargs='+')
ap.add_argument('--test'); ap.add_argument('--dry', action='store_true'); a = ap.parse_args()
G = dict(np.load(a.setup512)); C = dict(np.load(a.ckpt512)); k = int(C['k']); LT = fill.lattice(); old = LT['old']
FIELDS = ('S', 'TS', 'T1', 'T2', 'cls', 'ratio', 'E0', 'E0t', 'gap', 'dEmax')
if a.dry:
    out = a.rest[0]; new = np.flatnonzero(~old)
    F = {k_: LT[k_][new] for k_ in ('idx', 'row', 'col', 'X', 'Y', 'p1', 'p2')}
    F.update(h=G['h'], twin=G['twin'], thr=G['thr'], consts=G['consts'])
    S = phys.start_state(F['p1'], F['p2']); n = new.size; neg = np.full(n, -1, np.int64)
    D = dict(k=np.int64(k), idx=F['idx'], S=S, TS=neg, T1=neg, T2=neg, cls=np.zeros(n, np.int8), ratio=np.full(n, np.nan, np.float32),
             E0=phys.energy(*S[:4]), E0t=phys.energy(*S[4:]), gap=np.full(n, np.log10(phys.TWIN), np.float32), dEmax=np.zeros(n, np.float32))
else:
    F = dict(np.load(a.rest[0])); D = dict(np.load(a.rest[1])); out = a.rest[2]
chk = {}
chk['same_step'] = int(D['k']) == k
chk['same_physics'] = bool(float(F['h']) == float(G['h']) and float(F['twin']) == float(G['twin']) and float(F['thr']) == float(G['thr'])
                           and np.array_equal(F['consts'], G['consts']))
m512 = fill.old_to_512(LT['row'][old], LT['col'][old]); pos = np.searchsorted(G['sel'], m512)
chk['old_points_bitwise'] = bool(np.array_equal(np.sort(m512), G['sel']) and all(np.array_equal(G[x][pos], LT[x][old]) for x in ('X', 'Y', 'p1', 'p2')))
fpos = np.searchsorted(LT['idx'], F['idx'])
chk['fill_points_bitwise'] = bool(np.array_equal(D['idx'], F['idx']) and np.array_equal(LT['idx'][fpos], F['idx'])
                                  and all(np.array_equal(LT[x][fpos], F[x]) for x in ('X', 'Y', 'p1', 'p2')))
allidx = np.concatenate([LT['idx'][old], F['idx']])
chk['every_point_once'] = bool(allidx.size == LT['idx'].size and np.array_equal(np.sort(allidx), LT['idx']))
chk['fill_none_old'] = not bool(old[fpos].any())
chk['all_finite'] = bool(np.isfinite(C['S']).all() and np.isfinite(D['S']).all())
print(json.dumps(chk))
if not all(chk.values()): raise SystemExit('merge refused: ' + ', '.join(x for x, v in chk.items() if not v))
# assemble, in lattice order
n = LT['idx'].size; o_at = np.flatnonzero(old); M = dict(N=np.int64(fill.N2), k=np.int64(k))
for x in ('idx', 'row', 'col', 'X', 'Y', 'p1', 'p2'): M[x] = LT[x]
M['src'] = np.zeros(n, np.int8); M['src'][fpos] = 1
for f in FIELDS:
    a_old, a_new = C[f], D[f]
    if f == 'S': arr = np.zeros((8, n)); arr[:, o_at] = a_old[:, pos]; arr[:, fpos] = a_new
    else:
        arr = np.zeros(n, np.result_type(a_old.dtype, a_new.dtype)); arr[o_at] = a_old[pos]; arr[fpos] = a_new
    M[f] = arr
rep = dict(dry=a.dry, step=k, t_s=k * phys.HRUN, points=int(n), from_512=int(old.sum()), from_fill=int((~old).sum()), checks=chk,
           still_together=int((M['TS'] < 0).sum()), classes={c: int((M['cls'] == i).sum()) for i, c in enumerate(['together', 'chaos', 'shear', 'between', 'unmeasured'])})
if a.test:
    T = json.load(open(a.test)); rep['test'] = {x: T[x] for x in T if x != 'differing'}; rep['test_differing'] = T['differing']
np.savez(out, **M); json.dump(rep, open(out[:-4] + '.json', 'w'), indent=1)
print(json.dumps({x: v for x, v in rep.items() if x != 'test_differing'}))
