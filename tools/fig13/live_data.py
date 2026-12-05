# Fig. 13, live page (tools/fig13/gift/fractal-live.html): the stored layer. For each stored 64-bit window it writes the first step at which
# the twin's gap reached 0.1 (int32, -1 = not within 300 units), keeping every second kick of each direction of the 3840 x 2160 grid, so every
# kept value sits on an exact pixel centre of the original run and the page can recompute it: p = centre + ((i + 1/2)/3840 - 1/2) * width.
# Usage: python3 tools/fig13/live_data.py <scratchpad> <out folder>
import sys, os, json, numpy as np
SP, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
TILES = [('eye', 'kV4/F_E5_eye4k'), ('border1', 'kV5/F_E5_border1'), ('border2', 'kV5/F_E5_border2'), ('border3', 'kV5/F_E5_border3')]
index = []
for name, stem in TILES:
    meta = json.load(open(os.path.join(SP, stem + '.json'))); ts = np.load(os.path.join(SP, meta['file_tsteps']) if os.path.isabs(meta['file_tsteps']) else os.path.join(SP, os.path.dirname(stem), meta['file_tsteps']), mmap_mode='r')
    k = meta['thresholds'].index(0.1); full = np.asarray(ts[:, :, k], np.int32); W0, H0 = meta['px']; assert full.shape == (H0, W0)
    keep = np.ascontiguousarray(full[0::2, 0::2]); keep.tofile(os.path.join(OUT, name + '.i32'))
    index.append(dict(name=name, file=name + '.i32', centre=meta['centre'], width=meta['width'], height=meta['height'], full_px=[W0, H0],
                      kept='rows 0, 2, 4, ... and columns 0, 2, 4, ... of the full grid', px=[keep.shape[1], keep.shape[0]],
                      step_s=meta['step_s'], watch_steps=meta['watch_steps'], checkpoints_steps=meta['checkpoints_steps'],
                      parted_share=float((keep >= 0).mean()), source=stem + ' (Kaggle run ' + stem.split('/')[0][1:] + ')'))
    print(name, keep.shape, index[-1]['parted_share'])
json.dump(dict(note='stored 64-bit parting steps, threshold 0.1, twin theta1 + 1e-4 rad, RK4 step 2 x 0.05/120 s, row 0 = largest p2', tiles=index),
          open(os.path.join(OUT, 'tiles.json'), 'w'), indent=1)
