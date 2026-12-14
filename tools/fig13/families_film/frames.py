#!/usr/bin/env python3
"""Paint every array of a sweep as one picture of the film "What the coloured lines are" (tools/fig13/gift/family-lines.html).
    python3 frames.py SWEEP_DIR OUT_DIR [WIDTH]
Writes OUT_DIR/g-00.webp ... and m-00.webp ... in rising order of the value, and OUT_DIR/index.json with the values.
Pictures already there are kept. The pictures are data output: they are not stored in git."""
import sys, json, pathlib, numpy as np
from PIL import Image
import paint
paint.STEP = .3
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True); OW = int(sys.argv[3]) if len(sys.argv) > 3 else 1024
index = {}
for name, short in (('g', 'g'), ('m2', 'm')):
    files = sorted(src.glob(name + '-*.npz'), key=lambda f: float(f.stem.split('-', 1)[1])); index[short] = []
    for k, f in enumerate(files):
        index[short].append(float(f.stem.split('-', 1)[1])); o = out / ('%s-%02d.webp' % (short, k))
        if o.exists(): continue
        im, n = paint.paint(np.load(f), OW, .3); Image.fromarray(im).save(o, quality=92); print(o.name, index[short][-1], n, flush=True)
# Data proof for the film's checks: the distance (kg m^2/s) from each example strike to the nearest line point of its own family,
# in the array at g = 9.8 m/s^2 with the lower rod at 1 kg.
EXAMPLES = dict(clover=(5.1088768899, 9.3148148148, 1, 5), heart=(10.4214135163, 1.9074074074, 1, 2), fly=(7.8189491140, 2.5740740741, 0, 2))
home = src / 'g-9.8000.npz'
if home.exists():
    d = np.load(home); H, Wd = d['S'].shape[:2]; x, y, a, b = paint.points(d); P1 = x / Wd * 2 * (20 * 16 / 9) - 20 * 16 / 9; P2 = 20 - y / H * 40
    index['anchors'] = {k: float(np.hypot(P1[(a == n1) & (b == n2)] - p1, P2[(a == n1) & (b == n2)] - p2).min()) for k, (p1, p2, n1, n2) in EXAMPLES.items()}
    index['pixel'] = 2 * 20 * 16 / 9 / Wd
json.dump(index, open(out / 'index.json', 'w'))
