# Plot set B-families (5 December 2026): families of regular motion inside the black of the eye (Fig. 13).
# Reads stored data only, integrates nothing:
#   ratio/wind_eye.npz  W (360, 640, 4): mean turning rates (rad/s) of rod 1 and rod 2 over 60 s ([..0], [..1]) and over the first 30 s ([..2], [..3])
#   deep/eye_t_3000.npy t* (2160, 3840) seconds, -1 = not parted within the watch (95.83 s everywhere, 958 s at border kicks)
# Both grids cover the same eye window, p1 in [-14.4, 14.4], p2 in [-8.1, 8.1] kg m^2/s, row 0 = largest p2. 3840 / 640 = 2160 / 360 = 6,
# so each wind pixel is a 6 x 6 block of t* pixels (the wind kick sits at the block centre, between the four central t* kicks).
#   python3 families.py SCRATCH OUT_DIR
import sys, os, json, math
import numpy as np
from scipy import ndimage
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm, LogNorm
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
import matplotlib.patheffects as pe
sys.path.insert(0, '/home/user/SiteTest/tools/fig13'); from watch_scale import colour, ANCHORS, pos

S, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
WATCH = 300 * math.sqrt(1 / 9.8)                     # 95.83 s, the watch valid everywhere
NX, NY, HW, HH = 640, 360, 14.4, 8.1; PX = 2 * HW / NX  # 0.045 kg m^2/s per wind pixel, square
STEADY_TOL = 0.05                                     # rad/s, |W(60 s) - W(30 s)| for both rods
TURN = 0.5                                            # rad/s: |W60| below = the rod only swings (measured gap: no steady kick has 0.06 < |W60| < 2)
LOCK = 0.01                                           # |W2/W1 - (+-1)| below = locked together / against

W = np.load(os.path.join(S, 'ratio/wind_eye.npz'))['W'].astype(np.float64)
W1, W2, W1h, W2h = W[..., 0], W[..., 1], W[..., 2], W[..., 3]
T = np.load(os.path.join(S, 'deep/eye_t_3000.npy'))
Tb = T.reshape(NY, 6, NX, 6)
parted_share = ((Tb >= 0) & (Tb <= WATCH * (1 + 1e-9))).mean((1, 3))   # share of the 36 t* kicks parted within 95.83 s
blue = parted_share >= 0.5                                               # blue at wind resolution: majority of the block parted
never = (Tb < 0).all((1, 3))                                             # all 36 t* kicks never part within their watch
black = ~blue

# ---- families -------------------------------------------------------------------------------------------------------------
steady = (np.abs(W1 - W1h) < STEADY_TOL) & (np.abs(W2 - W2h) < STEADY_TOL)
sw1, sw2 = np.abs(W1) < TURN, np.abs(W2) < TURN
with np.errstate(divide='ignore', invalid='ignore'): R = W2 / W1
NAMES = ['both rods only swing', 'upper swings, lower turns forward (+)', 'upper swings, lower turns backward (−)',
         'both turn together (W₂/W₁ = 1 ± 0.01)', 'both turn against (W₂/W₁ = −1 ± 0.01)', 'both turn, another ratio',
         'upper turns, lower swings', 'unsettled (30 s and 60 s rates differ by ≥ 0.05 rad/s)']
COLS = ['#f2c14e', '#e4572e', '#b83b8f', '#3bb273', '#8a7fd6', '#ff9fb2', '#18b5b5', '#5b5b66']
F = np.full((NY, NX), 7, np.int8)
both = ~sw1 & ~sw2
F[steady & sw1 & sw2] = 0
F[steady & sw1 & ~sw2 & (W2 > 0)] = 1
F[steady & sw1 & ~sw2 & (W2 < 0)] = 2
F[steady & both & (np.abs(R - 1) < LOCK)] = 3
F[steady & both & (np.abs(R + 1) < LOCK)] = 4
F[steady & both & (np.abs(R - 1) >= LOCK) & (np.abs(R + 1) >= LOCK)] = 5
F[steady & ~sw1 & sw2] = 6
res = dict(grid=[NX, NY], pixel_kg_m2_s=PX, watch_s=WATCH, steady_tol=STEADY_TOL, turn_threshold=TURN, lock_tol=LOCK,
           blue_share=float(blue.mean()), never_share=float(never.mean()), mixed_blocks=float(((parted_share > 0) & (parted_share < 1)).mean()))
st_b = steady & black; a1 = np.abs(W1[st_b]); a2 = np.abs(W2[st_b])
res['gap_check'] = dict(max_abs_W_below_turn=float(max(a1[a1 < TURN].max(), a2[a2 < TURN].max())),
                        min_abs_W_above_turn=float(min(a1[a1 >= TURN].min(), a2[a2 >= TURN].min())), note='steady black kicks only')
res['family_share_of_black'] = {NAMES[k]: float((F[black] == k).mean()) for k in range(8)}
res['family_share_of_blue'] = {NAMES[k]: float((F[blue] == k).mean()) for k in range(8)}
res['family_share_of_never'] = {NAMES[k]: float((F[never] == k).mean()) for k in range(8)}

# ---- shared drawing helpers ---------------------------------------------------------------------------------------------
BG, FG = '#101014', '#e8e8ec'
plt.rcParams.update({'font.size': 15, 'axes.titlesize': 18, 'axes.labelsize': 16, 'xtick.labelsize': 14, 'ytick.labelsize': 14,
                     'legend.fontsize': 13, 'figure.facecolor': BG, 'axes.facecolor': BG, 'savefig.facecolor': BG, 'text.color': FG,
                     'axes.labelcolor': FG, 'xtick.color': FG, 'ytick.color': FG, 'axes.edgecolor': '#77777f'})
EXT = [-HW, HW, -HH, HH]
p1 = -HW + (np.arange(NX) + .5) * PX; p2 = HH - (np.arange(NY) + .5) * PX; G1, G2 = np.meshgrid(p1, p2)
pf1 = np.linspace(-HW, HW, 1281); pf2 = np.linspace(-HH, HH, 721); F1, F2 = np.meshgrid(pf1, pf2)
KF = 6 / 7 * F1**2 - 18 / 7 * F1 * F2 + 24 / 7 * F2**2                    # kick energy, J
THR = [(9.8, 'lower rod can go over the top, 9.8 J'), (29.4, 'upper rod can go over the top, 29.4 J'), (39.2, 'both rods can, 39.2 J')]
THR_LS = [(0, (5, 3)), (0, (1.5, 2)), (0, (8, 2, 2, 2))]
def energy_lines(ax, labels=True):
    hs = []
    for (k, t), ls in zip(THR, THR_LS):
        cs = ax.contour(F1, F2, KF, [k], colors='#00e5ff', linewidths=1.6, linestyles=[ls]); cs.set_path_effects([pe.withStroke(linewidth=3.6, foreground='#000000')])
        if labels:
            tl = ax.clabel(cs, fmt={k: f'{k:g} J'}, fontsize=12, inline=True, inline_spacing=4, colors='#00e5ff')
            for t_ in tl: t_.set_path_effects([pe.withStroke(linewidth=3, foreground='#000000')])
        hs.append(Line2D([], [], color='#00e5ff', lw=1.6, ls=ls, label='kick energy K = ' + t))
    return hs
def blue_outline(ax, lw=1.5):
    ax.contour(G1, G2, blue.astype(float), [0.5], colors='white', linewidths=lw)
    return Line2D([], [], color='white', lw=2, label='edge of the blue: kicks parted within 95.83 s')
def axes_words(ax):
    ax.set_xlabel('kick of the upper rod p₁ (kg m²/s)'); ax.set_ylabel('kick of the lower rod p₂ (kg m²/s)')
cmapF = ListedColormap(COLS); normF = BoundaryNorm(np.arange(-.5, 8.5), 8)
# skeptic fix (5 Dec 2026): kicks inside the blue are drawn at 40 % brightness, so the regular families of the black stand out
_rgb = np.array([[int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in COLS], float); _bg = np.array([int(BG[i:i + 2], 16) for i in (1, 3, 5)], float)
FIMG = _rgb[F]; FIMG[blue] = 0.4 * FIMG[blue] + 0.6 * _bg; FIMG = FIMG.astype(np.uint8)
DIM_NOTE = Patch(color='#3a3a40', label='kicks inside the blue: the same family colours at 40 % brightness')
def save(fig, name): fig.savefig(os.path.join(OUT, name), dpi=100); plt.close(fig); print('wrote', name)

# ---- B1: family map with the blue outline -------------------------------------------------------------------------------
fig = plt.figure(figsize=(22, 9.6)); ax = fig.add_axes([0.05, 0.12, 0.63, 0.8])
ax.imshow(FIMG, extent=EXT, origin='upper', interpolation='nearest', aspect='equal')
hs = [blue_outline(ax), DIM_NOTE] + energy_lines(ax); axes_words(ax)
ax.set_title('Families of regular motion over the plane of kicks (640 × 360 kicks, mean turning rates over 60 s)', loc='left')
share = [(F == k).mean() for k in range(8)]; shb = [(F[black] == k).mean() for k in range(8)]
leg = [Patch(color=COLS[k], label=f'{NAMES[k]}\n   {100*share[k]:.1f} % of all kicks, {100*shb[k]:.1f} % of the black') for k in range(8)]
fig.legend(handles=leg + hs, loc='center left', bbox_to_anchor=(0.69, 0.5), frameon=False, labelspacing=0.9, fontsize=13,
           title='family (colour) and reference lines', title_fontsize=15)
fig.text(0.05, 0.015, 'A rod "only swings" if its mean turning rate |W| over 60 s is below 0.5 rad/s, otherwise it turns; + is the positive angle direction. '
         'A kick is classed only where the 30 s and 60 s rates of both rods agree within 0.05 rad/s.\nThe white curve: a 6 × 6 block of the 3840 × 2160 parting-time map counts as blue '
         'when at least half of its 36 kicks part within 95.83 s (300 natural units). Machine: two equal rods, 1 kg, 1 m.', fontsize=12.5, color='#b8b8c0')
save(fig, 'B1_family_map.png')

# ---- B2: parting time (fixed scale) next to the families -----------------------------------------------------------------
fig = plt.figure(figsize=(24, 9.6))
axA = fig.add_axes([0.045, 0.27, 0.42, 0.62]); axB = fig.add_axes([0.53, 0.27, 0.42, 0.62])
img = colour(T[::2, ::2], WATCH).astype(np.uint8)                       # every second t* kick (1920 x 1080) for display
axA.imshow(img, extent=EXT, origin='upper', interpolation='nearest', aspect='equal'); energy_lines(axA); axes_words(axA)
axA.set_title('Time t* until a twin started 0.0001 rad away parts (4-D gap 0.1), 1920 × 1080 kicks', loc='left', fontsize=16)
axB.imshow(FIMG, extent=EXT, origin='upper', interpolation='nearest', aspect='equal'); blue_outline(axB, .9); energy_lines(axB); axes_words(axB)
axB.set_title('Family of each kick (640 × 360); white = edge of the blue, dimmed = inside the blue', loc='left', fontsize=16)
cax = fig.add_axes([0.045, 0.115, 0.42, 0.028]); tt = np.geomspace(ANCHORS[0][0], WATCH, 512)
cax.imshow(colour(tt, WATCH)[None].astype(np.uint8), extent=[math.log10(tt[0]), math.log10(tt[-1]), 0, 1], aspect='auto')
tk = [0.3, 1, 3, 10, 30, 95.83]; cax.set_xticks([math.log10(t) for t in tk]); cax.set_xticklabels([f'{t:g}' for t in tk]); cax.set_yticks([])
cax.set_xlabel('time until the twins part, t* (s); black = not parted within 95.83 s (fixed site scale, tools/fig13/watch_scale.py)', fontsize=13)
fig.legend(handles=[Patch(color=COLS[k], label=NAMES[k]) for k in range(8)], loc='lower left', bbox_to_anchor=(0.53, 0.0), ncol=2, frameon=False, fontsize=12.5)
fig.suptitle('Parting time on the fixed site scale (left) beside the family of regular motion (right), same plane of kicks', fontsize=19, x=0.02, ha='left', y=0.985)
fig.text(0.02, 0.925, 'Cyan ellipses in both panels, labelled in joules: kick energy K = 9.8 J (lower rod can go over the top), 29.4 J (upper rod), 39.2 J (both). '
         'Black on the left = not parted within 95.83 s (300 natural units).', fontsize=13, color='#b8b8c0')
save(fig, 'B2_parting_time_and_families.png')

# ---- B3: histogram of W2/W1 for kicks that never part and where both turn -----------------------------------------------
selR = never & steady & both
r = R[selR]; res['ratio_hist'] = dict(n=int(r.size), share_within_0p01_of_1=float((np.abs(r - 1) < LOCK).mean()),
                                    share_within_0p01_of_minus1=float((np.abs(r + 1) < LOCK).mean()),
                                    min=float(r.min()), max=float(r.max()), percentiles_1_10_50_90_99=[float(x) for x in np.percentile(r, [1, 10, 50, 90, 99])])
for q in (2, .5, 3, 1.5, -2, -.5, -3, -1.5):
    res['ratio_hist'][f'share_within_0p01_of_{q:g}'] = float((np.abs(r - q) < LOCK).mean())
LINES = [(1, '1 : 1 together'), (-1, '−1 : 1 against'), (2, '2'), (.5, '1/2'), (3, '3'), (1.5, '3/2')]
NEG = [(-2, '−2'), (-3, '−3'), (-1.5, '−3/2'), (-.5, '−1/2')]
# notch depth around -2 and -3 (skeptic, 5 Dec 2026): kicks per 0.01 of ratio just beside the spike against a little further out
def per_bin(lo, hi): return float(((r >= lo) & (r < hi)).sum() / ((hi - lo) / 0.01))
for q in (-2, -3):
    near = (per_bin(q - 0.06, q - 0.02) + per_bin(q + 0.02, q + 0.06)) / 2; far = (per_bin(q - 0.3, q - 0.1) + per_bin(q + 0.1, q + 0.3)) / 2
    res['ratio_hist'][f'notch_{q}'] = dict(kicks_per_0p01_at_0p02_to_0p06_away=near, kicks_per_0p01_at_0p1_to_0p3_away=far, depth_ratio=near / far)
fig, axs = plt.subplots(1, 4, figsize=(28, 9.5), gridspec_kw=dict(width_ratios=[2.3, 1, 1, 1]))
PANELS = ((-13, 4, 0.01, 'whole range, bins 0.01', True), (0.9, 1.1, 0.0005, 'zoom near +1, bins 0.0005', True),
          (-1.1, -0.9, 0.0005, 'zoom near −1, bins 0.0005', True), (-2.3, -1.7, 0.005, 'zoom near −2, bins 0.005, linear', False))
YT = {1: 0.97, -1: 0.97, 2: 0.80, .5: 0.80, 3: 0.97, 1.5: 0.97, -2: 0.97, -3: 0.97, -1.5: 0.80, -.5: 0.80}   # label heights (axes fraction), staggered
for ax, (lo, hi, bw, t, logy) in zip(axs, PANELS):
    bins = np.arange(lo, hi + bw / 2, bw); h, e = np.histogram(r, bins)
    if logy:
        ax.stairs(np.where(h > 0, h, 0.5), e, fill=True, baseline=0.5, color='#9fb7ff', zorder=3); ax.set_yscale('log'); ax.set_ylim(0.7, max(h.max() * 3, 10))
        ax.set_ylabel('number of kicks per bin (log scale)')
    else:
        ax.stairs(h, e, fill=True, color='#9fb7ff', zorder=3); ax.set_ylim(0, h.max() * 1.15); ax.set_ylabel('number of kicks per bin (linear)')
    ax.set_xlim(lo, hi)
    for q, lab in LINES + NEG:
        if lo < q < hi:
            pos_ = (q, lab) in LINES; c = '#ffcc66' if pos_ else '#ff7f7f'
            ax.axvline(q, color=c, lw=1.1, ls='--' if pos_ else ':', alpha=.7, zorder=1)
            if lo < -2: ax.text(q, YT[q], ' ' + lab.split(' ')[0], transform=ax.get_xaxis_transform(), rotation=90, va='top', ha='left', color=c, fontsize=13)
            else: ax.text(q + (hi - lo) * 0.06, 0.62, 'W₂/W₁ = ' + lab.split(' ')[0], transform=ax.get_xaxis_transform(), va='center', ha='left', color=c, fontsize=13)
    ax.set_title(t, loc='left', fontsize=16)
    ax.set_xlabel('ratio of mean turning rates W₂ / W₁ (lower rod / upper rod), over 60 s' if lo < -2 and hi > 0 else 'W₂ / W₁ over 60 s (no unit)')
    ax.grid(alpha=.15, which='both')
for ax, c0, col in ((axs[1], 1, '#3bb273'), (axs[2], -1, '#8a7fd6'), (axs[3], -2, '#ff7f7f')):
    ax.axvspan(c0 - LOCK, c0 + LOCK, color=col, alpha=.18, label='± 0.01 band' + (' used for the families' if abs(c0) == 1 else ' (counted in the text)'))
    ax.legend(loc='upper right' if c0 != -2 else 'upper left', fontsize=12)
n1 = int((np.abs(r - 1) < LOCK).sum()); n_1 = int((np.abs(r + 1) < LOCK).sum()); n_2 = int((np.abs(r + 2) < LOCK).sum())
BOX = dict(facecolor=BG, edgecolor='none', alpha=.85, pad=2)
axs[0].annotate(f'{n1} kicks within\n±0.01 of +1', xy=(1, n1 / 2), xytext=(1.25, 2500), color='#e8e8ec', fontsize=13, bbox=BOX, arrowprops=dict(arrowstyle='->', color='#e8e8ec'))
axs[0].annotate(f'{n_1} kicks within ±0.01 of −1', xy=(-1, 700), xytext=(-12.5, 250), color='#e8e8ec', fontsize=13, bbox=BOX, arrowprops=dict(arrowstyle='->', color='#e8e8ec'))
nd = res['ratio_hist']['notch_-2']
axs[0].annotate(f'{n_2} kicks within ±0.01 of −2;\nbeside the spike only {100 * nd["depth_ratio"]:.0f} % as many kicks\nper bin as 0.1–0.3 further out (a notch)', xy=(-2.03, 45),
                xytext=(-12.5, 1200), color='#e8e8ec', fontsize=13, bbox=BOX, arrowprops=dict(arrowstyle='->', color='#e8e8ec'))
fig.suptitle(f'How fast the lower rod turns compared with the upper rod, for the {r.size} kicks that never part and where both rods turn', fontsize=19, x=0.02, ha='left')
fig.text(0.02, 0.015, 'Kicks: wind-map pixels whose 36 parting-time kicks all stay together for their whole watch (t* = −1), with both 60 s rates above 0.5 rad/s and both within 0.05 rad/s of their 30 s rates.\n'
         'Negative ratio: the rods turn in opposite directions. Yellow dashed lines: the ratios 1 (together), −1 (against), 2, 1/2, 3, 3/2; red dotted lines: −2, −3, −3/2, −1/2. '
         'Empty bins are left blank on the log panels.', fontsize=12.5, color='#b8b8c0')
fig.tight_layout(rect=[0, 0.06, 1, 0.95]); save(fig, 'B3_ratio_histogram.png')

# ---- B4: the plane of turning rates ----------------------------------------------------------------------------------------
sel4 = never & steady
fig, axs = plt.subplots(1, 3, figsize=(26, 10), gridspec_kw=dict(width_ratios=[1.5, 1, 1]))
X4, Y4, C4 = W1[sel4], W2[sel4], F[sel4]
# skeptic fix (5 Dec 2026): the zooms now hold the whole of each cluster (1:1 spans |W| 4.1 to 11.7 rad/s, -1:1 spans 8.0 to 15.7 rad/s);
# only the half with W1 > 0 is shown, the other half is its mirror image (W -> -W)
VIEWS = [((-17, 17), (-70, 70), 'all kicks that never part and are steady'), ((3.5, 12.5), (3.5, 12.5), 'the whole 1 : 1 cluster, W₁ > 0 half'),
         ((7.5, 16.5), (-16.5, -7.5), 'the whole −1 : 1 cluster, W₁ > 0 half')]
for k in (0, 1, 2, 3, 4, 5):
    m = sel4 & (F == k); res.setdefault('rate_ranges_never_steady', {})[NAMES[k]] = dict(n=int(m.sum()),
        abs_W1_min_max=[float(np.abs(W1[m]).min()), float(np.abs(W1[m]).max())], abs_W2_min_max=[float(np.abs(W2[m]).min()), float(np.abs(W2[m]).max())],
        abs_W1_p1_p99=[float(x) for x in np.percentile(np.abs(W1[m]), [1, 99])], abs_W2_p1_p99=[float(x) for x in np.percentile(np.abs(W2[m]), [1, 99])],
        same_sign=int((np.sign(W1[m]) == np.sign(W2[m])).sum()))
for ax, (xl, yl, t) in zip(axs, VIEWS):
    for k in range(7):
        m = C4 == k
        if m.any(): ax.scatter(X4[m], Y4[m], s=2.5 if ax is axs[0] else 5, color=COLS[k], lw=0, alpha=.7, rasterized=True)
    xs = np.array(xl, float)
    for q, lab in LINES + NEG:
        ax.plot(xs, q * xs, color='#ffcc66' if (q, lab) in LINES else '#ff7f7f', lw=1, ls='--' if (q, lab) in LINES else ':', zorder=0)
    ax.set_xlim(xl); ax.set_ylim(yl); ax.axhline(0, color='#777', lw=.6, zorder=0); ax.axvline(0, color='#777', lw=.6, zorder=0)
    ax.set_xlabel('mean turning rate of the upper rod W₁ (rad/s)'); ax.set_ylabel('mean turning rate of the lower rod W₂ (rad/s)'); ax.set_title(t, loc='left', fontsize=16)
    ax.grid(alpha=.12)
for q, lab in LINES + NEG:          # label each ratio line once, where it leaves the first panel
    xe = 16.6 if abs(q) * 16.6 < 66 else 66 / abs(q); ye = q * xe
    axs[0].text(xe, ye, f'W₂ = {lab.split(" ")[0]} W₁', color='#ffcc66' if (q, lab) in LINES else '#ff7f7f', fontsize=12, ha='right', va='center',
                bbox=dict(facecolor=BG, alpha=.8, edgecolor='none', pad=1.5), zorder=5)
for ax, (xl, yl, _) in zip(axs[1:], VIEWS[1:]):     # label every ratio line that crosses a zoom window, at the last point where it is still inside
    for q, lab in LINES + NEG:
        xs_ = np.linspace(xl[0], xl[1], 400); ins = (q * xs_ > yl[0]) & (q * xs_ < yl[1])
        if not ins.any(): continue
        xe = xs_[ins][-1] - 0.03 * (xl[1] - xl[0]); xe = max(xe, xs_[ins][0])
        ax.text(xe, q * xe, f'W₂ = {lab.split(" ")[0]} W₁', color='#ffcc66' if (q, lab) in LINES else '#ff7f7f', fontsize=12.5, ha='right', va='center',
                bbox=dict(facecolor=BG, alpha=.85, edgecolor='none', pad=1.5), zorder=5)
fig.legend(handles=[Patch(color=COLS[k], label=NAMES[k] + f'  ({int((C4 == k).sum())} kicks)') for k in range(7) if (C4 == k).any()] +
           [Line2D([], [], color='#ffcc66', ls='--', label='W₂ = q W₁ for q = 1, −1, 2, 1/2, 3, 3/2'), Line2D([], [], color='#ff7f7f', ls=':', label='W₂ = q W₁ for q = −2, −3, −3/2, −1/2')],
           loc='lower center', ncol=4, frameon=False, fontsize=12.5, bbox_to_anchor=(0.5, 0.03))
fig.suptitle(f'Where the {int(sel4.sum())} kicks that never part settle: mean turning rate of the lower rod against the upper rod, over 60 s, coloured by family', fontsize=19, x=0.02, ha='left')
fig.text(0.02, 0.008, 'Kicks never parting within their watch (all 36 parting-time kicks of the block t* = −1) and steady (30 s and 60 s rates agree within 0.05 rad/s). '
         'A point on the line W₂ = q W₁ is a motion whose lower rod turns q times as fast as the upper. Points on W₁ = 0: the upper rod only swings.', fontsize=12.5, color='#b8b8c0')
fig.tight_layout(rect=[0, 0.12, 1, 0.95]); save(fig, 'B4_rate_plane.png')

# ---- B5: how many families border each blue-edge kick? -------------------------------------------------------------------
OFFS = [(dy, dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dy, dx) != (0, 0)]
pad = lambda a, v: np.pad(a, 1, constant_values=v)
Fp, Bp = pad(F, -1), pad(black, False)
nb_black = np.stack([Bp[1 + dy:1 + dy + NY, 1 + dx:1 + dx + NX] for dy, dx in OFFS])   # (8, NY, NX)
nb_fam = np.stack([Fp[1 + dy:1 + dy + NY, 1 + dx:1 + dx + NX] for dy, dx in OFFS])
edge = blue & nb_black.any(0)
def count_fams(fams, mask):   # fams (8, n), mask (8, n): distinct settled families (0..6) among masked entries; also whether an unsettled one is there
    present = np.stack([((fams == k) & mask).any(0) for k in range(7)]); return present.sum(0), ((fams == 7) & mask).any(0)
ey, ex = np.nonzero(edge); n_obs, uns_obs = count_fams(nb_fam[:, ey, ex], nb_black[:, ey, ex])
# baseline: the same neighbour pattern (which of the 8 neighbours are black) placed at random black kicks at least 4 pixels from any blue kick
dist = ndimage.distance_transform_edt(black)          # distance (pixels) of each black kick to the nearest blue kick
deep_y, deep_x = np.nonzero(dist >= 4 + 1e-9); rng = np.random.default_rng(13); REP = 20
nb_all = []; uns_all = []
for _ in range(REP):
    k = rng.integers(0, deep_y.size, ey.size); cy, cx = deep_y[k], deep_x[k]
    fams = np.stack([Fp[1 + cy + dy, 1 + cx + dx] for dy, dx in OFFS]); n_, u_ = count_fams(fams, nb_black[:, ey, ex]); nb_all.append(n_); uns_all.append(u_)
n_base = np.concatenate(nb_all); uns_base = np.concatenate(uns_all)
bins4 = lambda n: np.array([(n == 0).mean(), (n == 1).mean(), (n == 2).mean(), (n >= 3).mean()])
ob, ba = bins4(n_obs), bins4(n_base)
res['blue_edge'] = dict(n_blue_edge_pixels=int(ey.size), n_blue=int(blue.sum()), mean_black_neighbours=float(nb_black[:, ey, ex].sum(0).mean()),
                        share_0_1_2_3plus=ob.tolist(), share_touching_unsettled=float(uns_obs.mean()),
                        baseline_same_pattern_deep_black_share_0_1_2_3plus=ba.tolist(), baseline_touching_unsettled=float(uns_base.mean()),
                        baseline_reps=REP, baseline_min_distance_px=4,
                        families_bordering_blue_share={NAMES[k]: float(((nb_fam[:, ey, ex] == k) & nb_black[:, ey, ex]).any(0).mean()) for k in range(8)})
fig, axs = plt.subplots(1, 2, figsize=(22, 9), gridspec_kw=dict(width_ratios=[1.15, 1]))
ax = axs[0]; x = np.arange(4); wd = .38
b1 = ax.bar(x - wd / 2, 100 * ob, wd, color='#7fd1ff', label=f'edge of the blue: {ey.size} blue kicks with at least one black neighbour')
b2 = ax.bar(x + wd / 2, 100 * ba, wd, color='#777784', label=f'same neighbour pattern at random black kicks ≥ 4 px (0.18 kg m²/s) from blue, {REP} draws each')
for bb in (b1, b2):
    for rect in bb: ax.text(rect.get_x() + rect.get_width() / 2, rect.get_height() + .8, f'{rect.get_height():.1f} %', ha='center', fontsize=13)
ax.set_xticks(x); ax.set_xticklabels(['0 families\n(all black neighbours\nunsettled)', '1 family', '2 families', '3 or more']); ax.set_ylabel('share of kicks (%)')
ax.set_title('Distinct settled families among the black neighbours', loc='left'); ax.legend(loc='upper right', fontsize=12); ax.set_ylim(0, max(ob.max(), ba.max()) * 100 * 1.25)
ax.grid(axis='y', alpha=.15)
ax = axs[1]; fb = [res['blue_edge']['families_bordering_blue_share'][NAMES[k]] for k in range(8)]
ax.barh(np.arange(8)[::-1], [100 * v for v in fb], color=COLS, edgecolor='#aaa')
for i, v in enumerate(fb): ax.text(100 * v + .8, 7 - i, f'{100 * v:.1f} %', va='center', fontsize=13)
ax.set_yticks(np.arange(8)[::-1]); ax.set_yticklabels([n.replace(' (30 s and 60 s rates differ by ≥ 0.05 rad/s)', '') for n in NAMES], fontsize=13)
ax.set_xlabel('share of blue-edge kicks with this family among their black neighbours (%)'); ax.set_xlim(0, 100 * max(fb) * 1.2)
ax.set_title('Which families touch the blue', loc='left'); ax.grid(axis='x', alpha=.15)
fig.suptitle('Settled families among the black 8-neighbours of each blue-edge kick, against a baseline deep in the black', fontsize=19, x=0.02, ha='left')
fig.text(0.02, 0.015, '640 × 360 kicks, 0.045 kg m²/s apart. Blue = at least half of the 6 × 6 parting-time kicks parted within 95.83 s. "Settled families": the seven steady classes of B1; unsettled kicks are left out of the count. '
         f'Mean number of black neighbours of a blue-edge kick: {res["blue_edge"]["mean_black_neighbours"]:.2f}.', fontsize=12.5, color='#b8b8c0')
fig.tight_layout(rect=[0, 0.04, 1, 0.95]); save(fig, 'B5_families_at_blue_edge.png')

# ---- B6: family borders against distance to the blue ------------------------------------------------------------------------
# a black kick is on a family border if one of its 4 side neighbours is black, settled, and of another settled family
Fs = np.where(black & (F < 7), F, -1); Fsp = np.pad(Fs, 1, constant_values=-1)
border = np.zeros((NY, NX), bool)
for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
    nbv = Fsp[1 + dy:1 + dy + NY, 1 + dx:1 + dx + NX]; border |= (Fs >= 0) & (nbv >= 0) & (nbv != Fs)
D = np.rint(dist).astype(int); dmax = 60
rows = []
for d in range(1, dmax + 1):
    m = black & (D == d); s = black & (D == d) & (F < 7)
    rows.append((d, int(m.sum()), float(border[s].mean()) if s.any() else np.nan, float((F[m] == 7).mean()) if m.any() else np.nan))
rows = np.array(rows, float); res['border_vs_distance'] = dict(distance_px=rows[:, 0].tolist(), n=rows[:, 1].tolist(), border_share_of_settled=rows[:, 2].tolist(), unsettled_share=rows[:, 3].tolist(),
                                                                  border_share_all_settled_black=float(border[black & (F < 7)].mean()))
fig, ax = plt.subplots(figsize=(20, 9.5)); dk = rows[:, 0] * PX
ax.plot(dk, 100 * rows[:, 2], 'o-', color='#ffcc66', lw=2, ms=5, label='settled black kicks on a family border (a side neighbour is settled and of another family)')
ax.plot(dk, 100 * rows[:, 3], 's-', color='#9a9aa8', lw=2, ms=5, label='black kicks that are unsettled')
ax.axhline(100 * res['border_vs_distance']['border_share_all_settled_black'], color='#ffcc66', lw=1, ls=':', label=f'border share over all settled black kicks: {100 * res["border_vs_distance"]["border_share_all_settled_black"]:.2f} %')
ax.set_xlabel('distance from the nearest blue kick (kg m²/s; 1 pixel = 0.045 kg m²/s)'); ax.set_ylabel('share of the black kicks at that distance (%)')
ax.set_title('How often a black kick sits on a family border, against its distance to the blue', loc='left'); ax.grid(alpha=.15); ax.legend(loc='upper right', fontsize=13)
ax2 = ax.twinx(); ax2.bar(dk, rows[:, 1], width=PX * .8, color='#5a7bd8', alpha=.22); ax2.set_ylabel('number of black kicks at that distance (blue bars)', color='#9fb7ff'); ax2.tick_params(axis='y', colors='#9fb7ff')
ax.set_zorder(ax2.get_zorder() + 1); ax.patch.set_visible(False)
fig.text(0.02, 0.015, 'Distance: Euclidean distance transform of the black mask on the 640 × 360 grid, rounded to whole pixels. 4-neighbour borders; kicks at the window edge count only their neighbours inside the window.', fontsize=12.5, color='#b8b8c0')
fig.tight_layout(rect=[0, 0.04, 1, 1]); save(fig, 'B6_borders_vs_distance.png')

# ---- B7: family shares in four groups ---------------------------------------------------------------------------------------
touch = black & np.stack([pad(blue, False)[1 + dy:1 + dy + NY, 1 + dx:1 + dx + NX] for dy, dx in OFFS]).any(0)
groups = [('black, far from blue (≥ 4 px)', black & (dist >= 4)), ('black, touching the blue', touch), ('blue (parted within 95.83 s)', blue), ('never part (all 36 kicks t* = −1)', never)]
fig, ax = plt.subplots(figsize=(22, 8.5)); left = np.zeros(len(groups))
for k in range(8):
    v = np.array([100 * (F[m] == k).mean() for _, m in groups]); ax.barh(np.arange(len(groups))[::-1], v, left=left, color=COLS[k], edgecolor=BG, label=NAMES[k])
    for i, (vv, ll) in enumerate(zip(v, left)):
        if vv > 4: ax.text(ll + vv / 2, len(groups) - 1 - i, f'{vv:.0f} %', ha='center', va='center', fontsize=13, color='#111' if k not in (7, 2) else '#eee')
    left += v
ax.set_yticks(np.arange(len(groups))[::-1]); ax.set_yticklabels([f'{g}\n{int(m.sum())} kicks' for g, m in groups]); ax.set_xlim(0, 100)
ax.set_xlabel('share of the kicks in the group (%)'); ax.set_title('Which families fill each part of the eye', loc='left')
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.12), ncol=3, frameon=False, fontsize=12.5)
res['groups'] = {g: {NAMES[k]: float((F[m] == k).mean()) for k in range(8)} for g, m in groups}
fig.tight_layout(); save(fig, 'B7_family_shares_by_region.png')

# ---- B8: families within a radius of the blue edge ------------------------------------------------------------------------------
RADII = [1, 2, 3, 5, 8, 12]; out8 = dict(radius_px=RADII, blue_edge=[], baseline=[], blue_edge_unsettled_only=[])
Fpad = np.pad(F, 13, constant_values=-1); Bpad = np.pad(black, 13, constant_values=False)
for Rr in RADII:
    offs = [(dy, dx) for dy in range(-Rr, Rr + 1) for dx in range(-Rr, Rr + 1) if 0 < dy * dy + dx * dx <= Rr * Rr + 1e-9]
    msk = np.stack([Bpad[13 + ey + dy, 13 + ex + dx] for dy, dx in offs]); fam = np.stack([Fpad[13 + ey + dy, 13 + ex + dx] for dy, dx in offs])
    n_e = np.stack([((fam == k) & msk).any(0) for k in range(7)]).sum(0)
    cy_, cx_ = np.nonzero(dist >= Rr + 2); vals = []
    for _ in range(5):
        k = rng.integers(0, cy_.size, ey.size); fb_ = np.stack([Fpad[13 + cy_[k] + dy, 13 + cx_[k] + dx] for dy, dx in offs])
        vals.append(np.stack([((fb_ == q) & msk).any(0) for q in range(7)]).sum(0))
    n_b = np.concatenate(vals)
    out8['blue_edge'].append(float((n_e >= 2).mean())); out8['baseline'].append(float((n_b >= 2).mean())); out8['blue_edge_unsettled_only'].append(float((n_e == 0).mean()))
res['radius_test'] = out8
# ---- B8b: across the blue. Each straight run of blue kicks along a row (fixed p2) or a column (fixed p1), with a settled black kick at both ends
runs = []
for arr_b, arr_f, axis in ((blue, F, 'row'), (blue.T, F.T, 'column')):
    for i in range(arr_b.shape[0]):
        b = arr_b[i]; f = arr_f[i]; d = np.diff(np.r_[0, b.astype(np.int8), 0]); st_ = np.flatnonzero(d == 1); en_ = np.flatnonzero(d == -1)
        for a0, a1 in zip(st_, en_):
            if a0 == 0 or a1 >= b.size: continue
            fl, fr = f[a0 - 1], f[a1]
            if fl < 7 and fr < 7: runs.append((a1 - a0, int(fl), int(fr), axis))
L = np.array([r_[0] for r_ in runs]); same = np.array([r_[1] == r_[2] for r_ in runs]); FL = np.array([r_[1] for r_ in runs]); FR = np.array([r_[2] for r_ in runs])
res['across_blue'] = dict(n_runs=int(L.size), share_different=float((~same).mean()), share_different_runs_longer_than_5px=float((~same[L > 5]).mean()),
                          share_different_runs_up_to_2px=float((~same[L <= 2]).mean()), kick_crossings_in_runs=int(L.sum()), kick_crossings_in_different_runs=int(L[~same].sum()))
# skeptic additions (5 Dec 2026): (a) distinct blue kicks (a kick can lie in a row run and in a column run; the sums above count it twice);
# (b) baseline: pairs of settled black kicks the same distance apart (run length + 1) along a row or column, with only black kicks between them
in_any = np.zeros((NY, NX), bool); in_dif = np.zeros((NY, NX), bool)
for arr_b, arr_f, A_, D_ in ((blue, F, in_any, in_dif), (blue.T, F.T, in_any.T, in_dif.T)):
    for i in range(arr_b.shape[0]):
        b = arr_b[i]; f = arr_f[i]; d = np.diff(np.r_[0, b.astype(np.int8), 0])
        for a0, a1 in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)):
            if a0 == 0 or a1 >= b.size or f[a0 - 1] == 7 or f[a1] == 7: continue
            A_[i, a0:a1] = True
            if f[a0 - 1] != f[a1]: D_[i, a0:a1] = True
res['across_blue'].update(distinct_blue_kicks_in_runs=int(in_any.sum()), distinct_blue_kicks_in_different_runs=int(in_dif.sum()))
setl = black & (F < 7)
def black_pairs(Lmin, Lmax):
    tot = 0; dif = 0
    for A_, B_, F_ in ((setl, blue, F), (setl.T, blue.T, F.T)):
        n = A_.shape[1]; cb = np.cumsum(np.c_[np.zeros(A_.shape[0]), B_], 1)
        for Lr in range(Lmin, min(Lmax, n - 2) + 1):
            sp = Lr + 1; ok = A_[:, :-sp] & A_[:, sp:] & ((cb[:, sp:n] - cb[:, 1:n - sp + 1]) == 0)
            tot += int(ok.sum()); dif += int(((F_[:, :-sp] != F_[:, sp:]) & ok).sum())
    return dif / tot if tot else float('nan'), tot
fig, axs = plt.subplots(1, 2, figsize=(24, 9.5), gridspec_kw=dict(width_ratios=[1, 1.15]))
ax = axs[0]
ax.plot(RADII, [100 * v for v in out8['blue_edge']], 'o-', color='#7fd1ff', lw=2.5, ms=8, label='around blue-edge kicks')
ax.plot(RADII, [100 * v for v in out8['baseline']], 's--', color='#9a9aa8', lw=2.5, ms=8, label='same pattern of black kicks, placed at random black kicks\nat least radius + 2 px from any blue (5 draws)')
for x_, v in zip(RADII, out8['blue_edge']): ax.text(x_, 100 * v + 1.2, f'{100 * v:.1f} %', ha='center', color='#7fd1ff', fontsize=13)
ax.set_xlabel('radius of the disc around the kick (pixels; 1 px = 0.045 kg m²/s)'); ax.set_ylabel('share of kicks whose disc holds 2 or more settled families (%)')
ax.set_title('Two or more families within a disc of black kicks', loc='left'); ax.legend(loc='upper left', fontsize=13); ax.grid(alpha=.15); ax.set_xticks(RADII)
ax = axs[1]; LB = [(1, 1), (2, 2), (3, 5), (6, 10), (11, 20), (21, 40), (41, 10**6)]
labs = [f'{a}' if a == b else (f'{a}–{b}' if b < 10**6 else f'≥ {a}') for a, b in LB]
shr = [float((~same[(L >= a) & (L <= b)]).mean()) for a, b in LB]; cnt = [int(((L >= a) & (L <= b)).sum()) for a, b in LB]
bp = [black_pairs(a, b) for a, b in LB]
res['across_blue']['by_length'] = dict(bins=labs, share_different=shr, n_runs=cnt, black_baseline_share_different=[v for v, _ in bp], black_baseline_n_pairs=[n for _, n in bp])
xb = np.arange(len(LB))
ax.bar(xb - .2, [100 * v for v in shr], color='#ff7f7f', width=.4, label='ends of a run of blue kicks')
ax.bar(xb + .2, [100 * v for v, _ in bp], color='#9a9aa8', width=.4, label='baseline: two settled black kicks as far apart, only black between them')
for i_, (v, n_) in enumerate(zip(shr, cnt)): ax.text(i_ - .2, 100 * v + 1.5, f'{100 * v:.0f} %\n({n_})', ha='center', fontsize=12.5)
for i_, (v, _) in enumerate(bp): ax.text(i_ + .2, 100 * v + 1.5, f'{100 * v:.1f} %', ha='center', fontsize=12.5, color='#c8c8d0')
ax.axhline(100 * res['across_blue']['share_different'], color='#ffcc66', ls=':', lw=1.5, label=f'all {L.size} runs: {100 * res["across_blue"]["share_different"]:.1f} %')
ax.set_xticks(range(len(LB))); ax.set_xticklabels(labs); ax.set_ylim(0, 100)
ax.set_xlabel('length of the run of blue kicks (pixels; 1 px = 0.045 kg m²/s)'); ax.set_ylabel('share of runs with different families at the two ends (%)')
ax.set_title('Crossing the blue along a row or a column: share of runs whose two ends differ in family', loc='left', fontsize=16); ax.legend(loc='upper left', fontsize=13); ax.grid(axis='y', alpha=.15)
axs[0].set_ylim(0, 100 * max(out8['blue_edge']) * 1.2)
fig.suptitle('Two tests of whether the blue separates families, on the 640 × 360 family map', fontsize=19, x=0.02, ha='left')
fig.text(0.02, 0.012, 'Left: settled families (the 7 steady classes of B1) among the black kicks of a disc around each of the 9402 blue-edge kicks. Right: every straight run of blue kicks along p₁ or p₂\n'
         f'with a settled black kick at each end ({L.size} runs, run count in brackets; runs that end at the window edge or on an unsettled kick are left out). Grey bars: all pairs of settled black kicks the same distance apart with no blue between them.', fontsize=12.5, color='#b8b8c0')
fig.tight_layout(rect=[0, 0.06, 1, 0.95]); save(fig, 'B8_does_blue_separate_families.png')

json.dump(res, open(os.path.join(OUT, 'families.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: res[k] for k in ('radius_test', 'across_blue', 'blue_edge')}, indent=1, ensure_ascii=False))
