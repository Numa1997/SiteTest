# Fig. 13, combined film (notes/fig13/collection/films/combined-storyboard.md), scenes 34-36: why the floor seen from above has so little
# black. Runs on Kaggle CPU (tools/fig13/kaggle_cpu_launch.py), never in the Claude container (Numa, 7 December 2026).
#   python3 film_combined_data.py <in dir> <out dir>
# Reads the leaf at 91.06 J (Kaggle run s1, sheet_E91_4k_t.npy: t* in s, -1 = not parted within 319.44 s, NaN = not reachable).
# Writes data.json:
#   lines:   parted share on the columns at distance d from the middle line theta2 = 0 (both sides), and over the whole leaf;
#   mirror:  share of states whose verdict equals that of their mirror state theta2 -> -theta2;
#   islands: the black regions (8-connected, not parted within 319 s) of the leaf; which of them cross the middle line; the share of all
#            black area that lies in regions crossing it (the test of "calm sits on the mirror line"); outlines of those wider than
#            0.05 rad in theta2, as (theta2, p2) polygons for the film.
import sys, os, json, math
import numpy as np
from scipy import ndimage
from skimage import measure
IN, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
WATCH = 319.43833333333333
t = np.load(os.path.join(IN, 'sheet_E91_4k_t.npy')); H, W = t.shape
reach = ~np.isnan(t); parted = reach & (t >= 0) & (t <= WATCH * (1 + 1e-9)); black = reach & ~parted
th = -math.pi + (np.arange(W) + .5) / W * 2 * math.pi; p2 = 7.795 - (np.arange(H) + .5) / H * 15.59
D = dict(source='Kaggle run s1, sheet_E91_4k_t.npy (R2 data/fig13/fractal-time/runs/derived/leaf/)', E_J=91.06026670154392, watch_s=WATCH,
         grid=dict(W=W, H=H, theta2_step=2 * math.pi / W), states=int(reach.sum()), parted_whole=float(parted.sum() / reach.sum()))
mid = [W // 2 - 1, W // 2]                                    # the two columns either side of theta2 = 0, at -/+ pi/W
lines = []
for d in (0.0, 0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 1.0, 2.0):
    row = dict(d=d)
    for side, s in (('left', -1), ('right', +1)):
        j = mid[0] if (d == 0 and s < 0) else mid[1] if d == 0 else int(np.argmin(np.abs(th - s * d)))
        r = reach[:, j]; row[side] = dict(column=j, theta2=float(th[j]), states=int(r.sum()), parted=float(parted[r, j].mean()))
    lines.append(row)
D['lines'] = lines
m = black[:, ::-1]; both = reach & reach[:, ::-1]
D['mirror'] = dict(same_verdict=float((black == m)[both].mean()), states=int(both.sum()), note='theta2 -> -theta2, column j -> W-1-j')
lab, n = ndimage.label(black, structure=np.ones((3, 3), int))
area = ndimage.sum_labels(black, lab, index=np.arange(1, n + 1))
cross = np.zeros(n + 1, bool); cross[np.unique(lab[:, mid[0]])] = True; cross[np.unique(lab[:, mid[1]])] = True; cross[0] = False
cx = cross[1:]
sl = ndimage.find_objects(lab)
width = np.array([(s[1].stop - s[1].start) * 2 * math.pi / W for s in sl])
isl = []
for k in np.flatnonzero(cx & (width > 0.05)):
    s = sl[k]; sub = (lab[s] == k + 1).astype(float); sub = np.pad(sub, 1)
    cs = measure.find_contours(sub, 0.5); c = max(cs, key=len); step = max(1, len(c) // 400); c = c[::step]
    rows = c[:, 0] - 1 + s[0].start; cols = c[:, 1] - 1 + s[1].start
    isl.append(dict(area_states=int(area[k]), width_rad=float(width[k]),
                    outline=[[round(float(-math.pi + (q + .5) / W * 2 * math.pi), 5), round(float(7.795 - (r + .5) / H * 15.59), 5)] for r, q in zip(rows, cols)]))
isl.sort(key=lambda x: -x['area_states'])
D['islands'] = dict(black_states=int(black.sum()), regions=int(n), regions_crossing_middle=int(cx.sum()),
                    black_share_in_regions_crossing_middle=float(area[cx].sum() / black.sum()),
                    regions_crossing_wider_than_0_05_rad=len(isl), largest_not_crossing_states=int(area[~cx].max()) if (~cx).any() else 0,
                    outlines=isl)
json.dump(D, open(os.path.join(OUT, 'data.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in D.items() if k != 'islands'}, indent=1))
print(json.dumps({k: v for k, v in D['islands'].items() if k != 'outlines'}, indent=1))
