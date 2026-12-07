# Fig. 13: the borders of the parting-time map, drawn and measured from STORED t* only (no integration), after the skill fractal-plots:
# an escape-time picture's border shows where the escape count changes fastest between neighbours, and a dimension is shown as the
# box-count plot with its fitted straight part. Here the "escape count" is the parting time t*.
#   jump(i, j) = largest |ln t*(i, j) - ln t*(neighbour)| over the 4 neighbours; a neighbour pair with different verdicts
#   (one parted within the watch, one not) counts as an infinite jump. A kick is "on the border" if its jump exceeds ln 2
#   (its parting time differs from a neighbour's by more than a factor 2, or the verdict differs).
# This is a finite-difference picture on the stored grid, not an analytic distance estimate.
#   python3 border_from_stored.py <t*.npy (seconds, -1 = not parted)> <watch_s> <name> <out dir> ["title"]
import sys, os, json, math
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tools', 'fig13')); import watch_scale as WS
SRC, WATCH, NAME, OUT = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]; TITLE = sys.argv[5] if len(sys.argv) > 5 else NAME; os.makedirs(OUT, exist_ok=True)
t = np.load(SRC).astype(np.float64); H, W = t.shape; parted = (t > 0) & (t <= WATCH * (1 + 1e-9)); L = np.where(parted, np.log(np.where(parted, t, 1.0)), np.nan)
jump = np.zeros((H, W))
def pair(a, b, pa, pb):                                      # jump between two neighbouring arrays of ln t*
    d = np.abs(a - b); d = np.where(pa & pb, d, 0.0); return np.where(pa != pb, np.inf, d)
d = pair(L[:, 1:], L[:, :-1], parted[:, 1:], parted[:, :-1]); jump[:, 1:] = np.maximum(jump[:, 1:], d); jump[:, :-1] = np.maximum(jump[:, :-1], d)
d = pair(L[1:, :], L[:-1, :], parted[1:, :], parted[:-1, :]); jump[1:, :] = np.maximum(jump[1:, :], d); jump[:-1, :] = np.maximum(jump[:-1, :], d)
border = jump > math.log(2); verdict = np.isinf(jump)
# box counting of the border set on the stored grid: boxes of side 2^k pixels
side = 1 << int(math.floor(math.log2(min(H, W)))); y0, x0 = (H - side) // 2, (W - side) // 2; B = border[y0:y0 + side, x0:x0 + side]
ks = np.arange(0, int(math.log2(side)) + 1); N = np.array([(B.reshape(side >> k, 1 << k, side >> k, 1 << k).any(axis=(1, 3))).sum() for k in ks])
eps = (2.0 ** ks) / side; x = np.log(1 / eps); y = np.log(np.maximum(N, 1))
fit = (ks >= 2) & (ks <= len(ks) - 4)                         # the straight middle part: boxes of 4 pixels up to an eighth of the square
slope, icpt = np.polyfit(x[fit], y[fit], 1); res = y[fit] - (slope * x[fit] + icpt)
local = np.diff(y) / np.diff(x)                               # slope between neighbouring scales, to show how straight the line is
out = dict(name=NAME, source=os.path.basename(SRC), grid=[W, H], watch_s=WATCH, parted_share=float(parted.mean()), border_share=float(border.mean()),
           verdict_border_share=float(verdict.mean()), box_square_px=side, box_sides_px=[int(1 << k) for k in ks], box_counts=[int(n) for n in N],
           fit_sides_px=[int(1 << k) for k in ks[fit]], box_dimension=float(slope), fit_rms_residual=float(np.sqrt((res ** 2).mean())), local_slopes=[float(v) for v in local],
           note='border = jump of ln t* above ln 2 between 4-neighbours, or a change of verdict; finite differences on the stored grid')
json.dump(out, open(os.path.join(OUT, NAME + '.json'), 'w'), indent=1)
# figure: the map, its border, the box-count plot with its fit
rgb = np.round(WS.colour(np.where(parted, t, -1.0), WATCH)).astype(np.uint8)
jb = np.clip(np.where(np.isinf(jump), 3.0, jump) / 3.0, 0, 1) ** 0.6; bimg = (jb[..., None] * np.array([255, 242, 191])).astype(np.uint8)   # pale gold lines on black
fig = plt.figure(figsize=(19, 6.3), dpi=110, facecolor='#f5f1ea'); gs = fig.add_gridspec(1, 3, width_ratios=[1.78, 1.78, 1.25], wspace=0.08)
a0 = fig.add_subplot(gs[0]); a0.imshow(rgb, interpolation='nearest'); a0.set_title(f'{TITLE}: parting time (watch {WATCH:.0f} s)', fontsize=12); a0.axis('off')
a1 = fig.add_subplot(gs[1]); a1.imshow(bimg, interpolation='nearest'); a1.set_title('its borders: how sharply the parting time jumps between neighbours', fontsize=12); a1.axis('off')
a2 = fig.add_subplot(gs[2]); a2.set_facecolor('#fbf8f3'); a2.plot(x, y, 'o', color='#1c1518', ms=5, label='boxes that hold a border kick')
xx = np.array([x[fit].min(), x[fit].max()]); a2.plot(xx, slope * xx + icpt, '-', color='#bd211f', lw=2, label=f'fit over boxes of {1 << ks[fit][0]} to {1 << ks[fit][-1]} px: slope {slope:.3f}')
a2.set_xlabel('ln(1 / box side), box side as a fraction of the square'); a2.set_ylabel('ln(number of boxes)'); a2.legend(fontsize=9, loc='upper left'); a2.set_title('box count of the border', fontsize=12)
fig.savefig(os.path.join(OUT, NAME + '.png'), bbox_inches='tight', facecolor=fig.get_facecolor()); print(json.dumps({k: out[k] for k in ('name', 'parted_share', 'border_share', 'verdict_border_share', 'box_dimension', 'fit_rms_residual')}), [round(v, 2) for v in local])
