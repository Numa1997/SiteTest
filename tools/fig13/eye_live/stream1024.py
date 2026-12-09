# Fig. 13, eye watch: the parting stream of the merged 1024 x 1024 eye, for the live player (public/simulations/fig13/eye-live.html).
#   python3 stream1024.py EYE1024.npz OUTDIR
# EYE1024.npz is fill_merge.py's output (idx = row * 1024 + col, TS = parting step or -1, cls). Nothing is recomputed: each chunk lists
# the points whose stored parting step falls in its 100 s, sorted by step, in the same layout as live.py's stream/ (N = 1024):
#   c<seq>.bin = uint32 pixel[events], uint32 parting_step[events], uint8 class[events], little-endian; c<seq>.json = the stretch and counts.
import hashlib, json, os, sys
import numpy as np
HRUN = 1 / 2400                                  # the run's step, equal bit for bit to HRUN in phys.py; no import, so it runs alone in a transit job
MARK = 240000                                    # steps per chunk = 100 s, as live.py
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
z = np.load(src); N = int(z['N']); k = int(z['k']); idx = z['idx'].astype(np.int64); TS = z['TS'].astype(np.int64); cls = z['cls'].astype(np.uint8)
assert N == 1024 and idx.max() < N * N and np.all(np.diff(idx) > 0)
sha = hashlib.sha256(open(src, 'rb').read()).hexdigest(); n = idx.size; total = 0
for seq in range(1, -(-k // MARK) + 1):
    k0, k1 = (seq - 1) * MARK, min(seq * MARK, k)
    sel = np.flatnonzero((TS > k0) & (TS <= k1)) if seq > 1 else np.flatnonzero((TS >= 0) & (TS <= k1))
    sel = sel[np.argsort(TS[sel], kind='stable')]; total += sel.size
    with open(f'{out}/c{seq:06d}.bin', 'wb') as f:
        f.write(idx[sel].astype('<u4').tobytes()); f.write(TS[sel].astype('<u4').tobytes()); f.write(cls[sel].astype('u1').tobytes())
    parted = (TS >= 0) & (TS <= k1); c = np.where(parted, cls, 0)
    json.dump(dict(seq=seq, t0_s=k0 * HRUN, t1_s=k1 * HRUN, step0=k0, step1=k1, h_s=HRUN, events=int(sel.size), bytes_per_event=9,
                   layout='uint32 pixel[events], uint32 parting_step[events], uint8 class[events]; little-endian; pixel = row * N + column, row 0 = top',
                   classes={'1': 'chaos', '2': 'shear', '3': 'between', '4': 'not measurable'},
                   N=N, Kmax_J=600.0, starting_points=int(n), together=int((~parted).sum()), chaos=int((c == 1).sum()), shear=int((c == 2).sum()),
                   between=int((c == 3).sum()), unmeasured=int((c == 4).sum()),
                   source=os.path.basename(src), source_sha256=sha), open(f'{out}/c{seq:06d}.json', 'w'), indent=1)
assert total == int(((TS >= 0) & (TS <= k)).sum())
print(json.dumps(dict(chunks=seq, partings=total, points=int(n), step=k)))
