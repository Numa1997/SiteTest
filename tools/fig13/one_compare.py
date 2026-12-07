# Fig. 13: run 'one' (mu = lam = 1) on Kaggle against the CPU copy (tools/fig13/sweep_shape1.py, the sweep kernel's own cpu_frame).
#   python3 tools/fig13/one_compare.py <kaggle dir> <cpu dir> <out json>
# Both store t* in seconds as float32, -1 = not parted within 100 units, on the same grids. Compares every start: identical values,
# same verdict (parted or not), largest difference in seconds and in steps.
import sys, json
import numpy as np
KD, CD, OUT = sys.argv[1:4]
mk = json.load(open(f'{KD}/S_one.json')); mc = json.load(open(f'{CD}/S_one.json'))
h = mc['h']; res = dict(kaggle=KD, cpu=CD, step_s=h, kinds={}, kaggle_checks=mk.get('checks'))
for kind in ('kick', 'angle'):
    fk = next(f for f in mk['frames'] if f['kind'] == kind); a = np.load(f"{KD}/{fk['file']}")
    b = np.load(f'{CD}/S_one_{kind}.npy')
    assert a.shape == b.shape, (kind, a.shape, b.shape)
    pa, pb = a >= 0, b >= 0; both = pa & pb
    d = np.abs(a[both].astype(np.float64) - b[both].astype(np.float64))
    res['kinds'][kind] = dict(shape=list(a.shape), starts=int(a.size), identical=float((a == b).mean()), same_verdict=float((pa == pb).mean()),
                              parted_kaggle=float(pa.mean()), parted_cpu=float(pb.mean()),
                              max_diff_s=float(d.max()) if d.size else 0.0, max_diff_steps=float(d.max() / h) if d.size else 0.0,
                              differing=int((a != b).sum()))
json.dump(res, open(OUT, 'w'), indent=1); print(json.dumps(res, indent=1))
