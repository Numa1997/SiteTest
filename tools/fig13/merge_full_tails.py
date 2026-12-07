# Fig. 13: merge the full tails (Kaggle runs f-eye1, f-eye2, f-r200; run card notes/fig13/collection/films/runcard-full-tails.md) into
# arrays in which EVERY start not parted is watched 3000 units (958.315 s). Runs on Kaggle CPU (tools/fig13/kaggle_cpu_launch.py).
#   python3 merge_full_tails.py <in dir> <out dir>
# In: eye_t_3000.npy (v4 + t1), F_F1_eye4k_fulltail_{a,b}_{index,tsteps}.npy and their .json; optional F_R1_rings200_tstar_s.npy +
# F_F2_rings200_fulltail_{index,tsteps}.npy and .json. Out: eye_t_full.npy (and rings200_tstar_full.npy), merge.json with every check.
# Refuses to write (exit 1) if a new start was coloured before, if any new start parts within 300 units (it was watched that far
# already), if two parts overlap, or if a run's step or watch differs from the stored ones.
import sys, os, json
import numpy as np
IN, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
STEP = 0.05 / 120 * 2; W300 = 114998 * STEP; W3000 = 1149978 * STEP
M = dict(step_s=STEP, watch_300_s=W300, watch_3000_s=W3000, maps={})
def merge(old_file, parts, out_file, name):
    old = np.load(os.path.join(IN, old_file)); flat = old.ravel().astype(np.float32).copy(); seen = np.zeros(flat.size, bool); c = dict(parts=[])
    for p in parts:
        meta = json.load(open(os.path.join(IN, p + '.json'))); idx = np.load(os.path.join(IN, p + '_index.npy')).astype(np.int64)
        ts = np.load(os.path.join(IN, p + '_tsteps.npy'))[:, -1]
        assert abs(meta['step_s'] - STEP) < 1e-15 and meta['watch_steps'] == 1149978, f'{p}: step or watch differs'
        assert not seen[idx].any(), f'{p}: overlaps an earlier part'; seen[idx] = True
        assert (flat[idx] < 0).all(), f'{p}: a start was coloured before'
        t = np.where(ts >= 0, ts * STEP, -1.0)
        assert not ((t >= 0) & (t <= W300 * (1 + 1e-12))).any(), f'{p}: a start parted within 300 units'
        flat[idx] = t; c['parts'].append(dict(part=p, starts=int(idx.size), parted_now=int((t >= 0).sum()), run_s=meta.get('run_s')))
    out = flat.reshape(old.shape); np.save(os.path.join(OUT, out_file), out)
    v = out[~np.isnan(out)]
    c.update(file=out_file, starts=int(v.size), followed_now=int(seen.sum()), parted_share=float((v >= 0).mean()),
             parted_share_before=float((old[~np.isnan(old)] >= 0).mean()), black_now=int((v < 0).sum()), every_black_watched_s=W3000)
    M['maps'][name] = c; print(name, json.dumps(c))
merge('eye_t_3000.npy', ['F_F1_eye4k_fulltail_a', 'F_F1_eye4k_fulltail_b'], 'eye_t_full.npy', 'eye')
if os.path.exists(os.path.join(IN, 'F_F2_rings200_fulltail_index.npy')):
    merge('F_R1_rings200_tstar_s.npy', ['F_F2_rings200_fulltail'], 'rings200_tstar_full.npy', 'rings200')
M['eye_full_watch'] = True
json.dump(M, open(os.path.join(OUT, 'merge.json'), 'w'), indent=1)
