# Fig. 13, live page (tools/fig13/gift/fractal-live.html): the stored layer, watched to 3000 units (958 s) wherever a run followed it.
# For each stored 64-bit window: the first step at which the twin's gap reached 0.1, merged from the 300-unit run (v4 eye, v5 borders) and
# its tail run to 3000 units (t1 eye, t2 borders 2 and 3), keeping every second kick of each direction of the 3840 x 2160 grid, so every
# kept value sits on an exact pixel centre of the original run and the page can recompute it: p = centre + ((i + 1/2)/3840 - 1/2) * width.
# Codes (int32): >= 0 parted at that step (step 2 x 0.05/120 s); -1 followed to the window's watch and still together;
# -4 together at 300 units (95.8 s) and not followed further (the tail runs took only kicks next to parted ones, or none: border 1).
# Usage: python3 tools/fig13/live_data.py <scratchpad> <out folder>
import sys, os, json, numpy as np
SP, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
TILES = [('eye', 'kV4/F_E5_eye4k', 'kT1/F_E1_eye4k_tail3000'), ('border1', 'kV5/F_E5_border1', None),
         ('border2', 'kV5/F_E5_border2', 'kT2/F_E1_border2_tail3000'), ('border3', 'kV5/F_E5_border3', 'kT2/F_E1_border3_tail3000')]
index = []
for name, stem, tail in TILES:
    meta = json.load(open(os.path.join(SP, stem + '.json'))); ts = np.load(os.path.join(SP, os.path.dirname(stem), meta['file_tsteps']), mmap_mode='r')
    k = meta['thresholds'].index(0.1); full = np.array(ts[:, :, k], np.int32); W0, H0 = meta['px']; assert full.shape == (H0, W0)
    full[full < 0] = -4; watch = meta['watch_steps']; src = [stem]
    if tail:
        tm = json.load(open(os.path.join(SP, tail + '.json'))); assert tm['centre'] == meta['centre'] and tm['width'] == meta['width']
        ti = np.load(os.path.join(SP, tail + '_index.npy')); tt = np.load(os.path.join(SP, tail + '_tsteps.npy'))[:, tm['thresholds'].index(0.1)]
        flat = full.reshape(-1); assert (flat[ti] == -4).all(), 'a tail kick had parted within 300 units'
        flat[ti] = tt; watch = tm['watch_steps']; src.append(tail)
    keep = np.ascontiguousarray(full[0::2, 0::2]); keep.tofile(os.path.join(OUT, name + '.i32'))
    index.append(dict(name=name, file=name + '.i32', centre=meta['centre'], width=meta['width'], height=meta['height'], full_px=[W0, H0],
                      kept='rows 0, 2, 4, ... and columns 0, 2, 4, ... of the full grid', px=[keep.shape[1], keep.shape[0]],
                      step_s=meta['step_s'], watch_steps=watch, watch_steps_all=meta['watch_steps'],
                      codes='>= 0 parted at that step; -1 followed to watch_steps and together; -4 together at watch_steps_all, not followed further',
                      share=dict(parted=float((keep >= 0).mean()), together_followed=float((keep == -1).mean()), not_followed=float((keep == -4).mean())),
                      source=' + '.join(src)))
    print(name, keep.shape, index[-1]['watch_steps'], index[-1]['share'])
json.dump(dict(note='stored 64-bit parting steps, threshold 0.1, twin theta1 + 1e-4 rad, RK4 step 2 x 0.05/120 s, row 0 = largest p2',
               watch_steps={'10': 3834, '30': 11500, '100': 38333, '300': 114998, '1000': 383326, '3000': 1149978}, tiles=index),
          open(os.path.join(OUT, 'tiles.json'), 'w'), indent=1)
