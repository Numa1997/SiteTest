# Plot set D: the itinerary of every kick (Fig. 13, 5 December 2026).
# Reads only stored data; nothing is integrated here.
#   ratio/itin_eye.npz : ev int8 (1080, 1920, 3) the first three flips within 30 s (0 none, 1 upper rod forward, 2 upper backward,
#                        3 lower forward, 4 lower backward; "forward" = the rod's angle grows through +180 deg), tv their times (s, -1 = none).
#                        Made by notes/fig13/master/itinerary.py (RK4, h = 1/1200 s), eye window p1 +-14.4, p2 +-8.1 kg m^2/s, 1920 x 1080.
#   deep/eye_t_3000.npy: t* (s) of the same window at 3840 x 2160; -1 = not parted. Valid to W = 300 sqrt(l/g) = 95.83 s everywhere.
# Pairing: eye pixel (j, i) belongs to itinerary pixel (j // 2, i // 2). Their kicks differ by a quarter of an itinerary pixel
# (0.00375 kg m^2/s in p1 and in p2). Every statistic below is over the 8 294 400 eye pixels, each with the itinerary of its 2 x 2 block.
# "Parted" = 0 <= t* <= W.
#   python3 itinerary_plots.py     (PNGs and results.json to the scratchpad plots/D-itinerary)
import os, sys, json, math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.colors import ListedColormap, LogNorm, BoundaryNorm
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
import matplotlib.patheffects as pe
HALO = [pe.Stroke(linewidth=4.0, foreground='#14171f'), pe.Normal()]

REPO = '/home/user/SiteTest'
SCR = '/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad'
OUT = os.path.join(SCR, 'plots', 'D-itinerary'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(REPO, 'tools', 'fig13'))
import watch_scale as ws

# ---------- house type and dark theme, as in plot sets A and B ----------
FD = '/mnt/skills/examples/canvas-design/canvas-fonts'
for f in ('InstrumentSerif-Regular.ttf', 'IBMPlexMono-Regular.ttf', 'IBMPlexMono-Bold.ttf'):
    p = os.path.join(FD, f)
    if os.path.exists(p): fm.fontManager.addfont(p)
BG, AXBG = '#0d0f14', '#14171f'
TITLE = dict(family=['Instrument Serif', 'DejaVu Serif'], fontsize=30, color='#f2f2f2')
plt.rcParams.update({'font.family': ['IBM Plex Mono', 'DejaVu Sans'], 'font.size': 14, 'axes.labelsize': 16, 'xtick.labelsize': 14, 'ytick.labelsize': 14,
                     'legend.fontsize': 13, 'figure.facecolor': BG, 'axes.facecolor': AXBG, 'savefig.facecolor': BG,
                     'text.color': '#e6e6e6', 'axes.labelcolor': '#e6e6e6', 'xtick.color': '#cfcfcf', 'ytick.color': '#cfcfcf',
                     'axes.edgecolor': '#6b7080', 'grid.color': '#3a3f4c', 'grid.linewidth': 0.6})
NOTE = dict(fontsize=12.5, color='#b8bcc8')

# ---------- constants ----------
UNIT = math.sqrt(1 / 9.8); W = 300 * UNIT                  # 95.83 s
T_IT = 30.0                                                # itinerary watch (s)
AX_, AY_ = math.sqrt(3) / 4, math.sqrt(3 / 7) / 4
P1H, P2H = 14.4, 8.1
EXT = [-P1H, P1H, -P2H, P2H]
def KK(p1, p2): return (6 / 7) * p1 ** 2 - (18 / 7) * p1 * p2 + (24 / 7) * p2 ** 2

NAMES = ['no flip within 30 s', 'upper rod over the top, forward', 'upper rod over the top, backward',
         'lower rod over the top, forward', 'lower rod over the top, backward']
SHORT = ['none', 'upper fwd', 'upper back', 'lower fwd', 'lower back']
COLS = ['#3a3f4c', '#ffb347', '#e8496a', '#3fd0b0', '#b48cff']

# ---------- stored data ----------
d = np.load(os.path.join(SCR, 'ratio', 'itin_eye.npz'))
EV, TV = d['ev'], d['tv']                                  # (1080, 1920, 3)
assert float(d['T']) == T_IT and float(d['width']) == 28.8 and np.allclose(d['centre'], 0)
T = np.load(os.path.join(SCR, 'deep', 'eye_t_3000.npy'))   # (2160, 3840)
NY, NX = T.shape; ny, nx = EV.shape[:2]
PARTED = (T >= 0) & (T <= W)

# itinerary grid coordinates and the eye grid
p1i = -P1H + (np.arange(nx) + .5) / nx * 2 * P1H; p2i = P2H - (np.arange(ny) + .5) / ny * 2 * P2H
P1i, P2i = np.meshgrid(p1i, p2i); Ki = KK(P1i, P2i)
p1e = -P1H + (np.arange(NX) + .5) / NX * 2 * P1H; p2e = P2H - (np.arange(NY) + .5) / NY * 2 * P2H
P1e, P2e = np.meshgrid(p1e, p2e); Ke = KK(P1e, P2e)
PHe = np.degrees(np.arctan2(AY_ * (11 * P2e - 5 * P1e), AX_ * (P1e + P2e)))

def up(a): return np.repeat(np.repeat(a, 2, 0), 2, 1)       # itinerary pixel -> its 2 x 2 eye pixels
C1 = EV[..., 0].astype(np.int64)
NF = (EV > 0).sum(-1).astype(np.int64)                      # flips within 30 s, capped at 3 by the store
T1 = TV[..., 0]
C1e, NFe, T1e = up(C1).ravel(), up(NF).ravel(), up(T1).ravel()
C2e, C3e = up(EV[..., 1].astype(np.int64)).ravel(), up(EV[..., 2].astype(np.int64)).ravel()
Pe, Te, Kef, PHef = PARTED.ravel(), T.ravel(), Ke.ravel(), PHe.ravel()
N = Pe.size
PART_FRAC_I = PARTED.reshape(ny, 2, nx, 2).mean((1, 3))     # share of the 4 eye kicks parted, per itinerary pixel

# largest K whose whole ellipse fits in the window: the minimum of K on the window edge
_e1 = np.linspace(-P2H, P2H, 200001); _e2 = np.linspace(-P1H, P1H, 200001)
KFULL = round(float(min(KK(P1H, _e1).min(), KK(_e2, P2H).min())), 1)
res = dict(K_full_ellipse_in_window_J=KFULL, watch_parted_s=W, itinerary_watch_s=T_IT, eye_pixels=int(N), itinerary_pixels=int(C1.size),
           share_parted=float(Pe.mean()))
# checks
res['first_flip_counts_itinerary_grid'] = {SHORT[k]: int((C1 == k).sum()) for k in range(5)}
res['min_K_J_of_first_flip_class'] = {SHORT[k]: float(Ki[C1 == k].min()) for k in range(1, 5)}
res['any_flip_below_9p8J'] = int(((NF > 0) & (Ki < 9.8)).sum())
res['upper_rod_flip_events_below_29p4J'] = int((((EV == 1) | (EV == 2)).any(-1) & (Ki < 29.4)).sum())
res['events_after_a_none_are_none'] = bool(np.all((EV[..., 1] == 0) | (EV[..., 0] > 0)) and np.all((EV[..., 2] == 0) | (EV[..., 1] > 0)))
res['tv_matches_ev'] = bool(np.all((TV >= 0) == (EV > 0)))
res['mirror_symmetry_first_flip'] = float((C1 == np.array([0, 2, 1, 4, 3])[C1[::-1, ::-1]]).mean())

def blue_outline(ax, frac=PART_FRAC_I, ext=EXT, lw=0.55, color='white', alpha=0.95):
    # outline of the region parted within 95.83 s: level 0.5 of the share of the 4 eye kicks in each itinerary pixel
    xs = np.linspace(ext[0], ext[1], frac.shape[1] + 1); xs = .5 * (xs[1:] + xs[:-1])
    ys = np.linspace(ext[3], ext[2], frac.shape[0] + 1); ys = .5 * (ys[1:] + ys[:-1])
    ax.contour(xs, ys, frac, levels=[0.5], colors=color, linewidths=lw, alpha=alpha)

def class_rgb(c, parted_frac, dim=0.42):
    # class colour at full strength where the 2 x 2 (or 1 x 1) eye kicks parted (share >= 1/2), dimmed to 42 % where they did not
    rgb = np.array([[int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16)] for h in COLS], float)[c] / 255
    return np.where((parted_frac >= 0.5)[..., None], rgb, rgb * dim)

def ellipses(ax, items, lw=2.0):
    g1 = np.linspace(-P1H, P1H, 1601); g2 = np.linspace(-P2H, P2H, 901); G1, G2 = np.meshgrid(g1, g2)
    for kv, c, ls in items: ax.contour(g1, g2, KK(G1, G2), levels=[kv], colors=c, linewidths=lw, linestyles=ls)

def map_axes(fig, rect):
    ax = fig.add_axes(rect)
    ax.set_xlabel('kick to the upper rod  p₁  (kg m²/s)'); ax.set_ylabel('kick to the lower rod  p₂  (kg m²/s)')
    ax.set_xlim(-P1H, P1H); ax.set_ylim(-P2H, P2H); ax.set_aspect('equal')
    return ax

def mi_bits(y, labels):
    # mutual information I(parted; feature) in bits, from the joint counts over all eye pixels
    lab, inv = np.unique(labels, return_inverse=True)
    n = np.bincount(inv); n1 = np.bincount(inv, weights=y.astype(float))
    p = y.mean(); H = -(p * math.log2(p) + (1 - p) * math.log2(1 - p))
    q = np.clip(n1 / n, 1e-15, 1 - 1e-15); Hc = -(q * np.log2(q) + (1 - q) * np.log2(1 - q))
    Hcond = float((n * Hc).sum() / n.sum())
    acc = float((np.maximum(n1, n - n1)).sum() / n.sum())          # majority vote within each bin
    return H - Hcond, H, acc, len(lab)

# ======================= D1: first flip map =======================
cmap5 = ListedColormap(COLS); norm5 = BoundaryNorm(np.arange(-.5, 5.5), 5)
fig = plt.figure(figsize=(24, 13.5), dpi=100)
ax = map_axes(fig, [0.05, 0.09, 0.66, 0.78])
ax.imshow(class_rgb(C1, PART_FRAC_I), extent=EXT, interpolation='nearest', origin='upper')
blue_outline(ax)
ellipses(ax, [(9.8, '#ffffff', ':')], lw=1.4)
share1 = {k: float((C1e == k).mean()) for k in range(5)}
park = {k: float(Pe[C1e == k].mean()) for k in range(5)}
hand = [Patch(facecolor=COLS[k], edgecolor='#888', label=f'{NAMES[k]}\n   {100 * share1[k]:.1f} % of kicks') for k in [3, 4, 1, 2, 0]]
hand += [Line2D([], [], color='white', lw=1.6, label='outline of the blue region:\n   twin parted within 95.83 s'),
         Line2D([], [], color='white', lw=1.6, ls=':', label='K = 9.8 J (2U₂): below it\n   no rod can go over the top'),
         Patch(facecolor='#9aa0ad', edgecolor='#888', label='full colour: twin parted\n   within 95.83 s (blue region)'),
         Patch(facecolor='#41434a', edgecolor='#888', label='dimmed colour: not parted')]
fig.legend(handles=hand, loc='upper left', bbox_to_anchor=(0.725, 0.87), frameon=False, labelspacing=1.0, fontsize=14,
           title='first rod to pass straight up\n(within 30 s of the kick)', title_fontsize=15)
fig.text(0.05, 0.955, 'Which rod goes over the top first, and which way: the first flip of every kick', **TITLE)
fig.text(0.05, 0.93, '1920 × 1080 kicks at θ₁ = θ₂ = 0, followed 30 s (stored itinerary). Forward = the rod\'s angle grows through +180°. '
         'Colour = the first flip.\n'
         'Full colour inside the white outline = blue (chaotic) region of the eye, twin parted within 95.83 s; dimmed = not parted.', **NOTE, va='top')
fig.text(0.05, 0.015, 'Outline: level ½ of the share of the four 3840 × 2160 eye kicks inside each itinerary pixel that parted (t* ≤ 95.83 s). '
         'The map is point-symmetric: kick −p is the mirror motion, forward ↔ backward.', **NOTE)
fig.savefig(os.path.join(OUT, 'D1_first_flip_map.png')); plt.close(fig)

# border test on the 1920 x 1080 grid: does the blue edge follow the first-flip borders?
from scipy.ndimage import binary_dilation
def edges(a):
    e = np.zeros(a.shape, bool); e[:, 1:] |= a[:, 1:] != a[:, :-1]; e[:, :-1] |= a[:, 1:] != a[:, :-1]
    e[1:, :] |= a[1:, :] != a[:-1, :]; e[:-1, :] |= a[1:, :] != a[:-1, :]; return e
EF = edges(C1); EP = edges(PART_FRAC_I >= 0.5); near = binary_dilation(EF, iterations=2)
BORD = dict(first_flip_border_share=float(EF.mean()), parting_border_share=float(EP.mean()),
            all_pixels_within_2px_of_first_flip_border=float(near.mean()),
            parting_border_within_2px_of_first_flip_border=float(near[EP].mean()))
res['D1_border_test'] = BORD

# ======================= D1b: zoom, full-resolution outline =======================
Z = [2.0, 8.0, 0.5, 3.875]                                  # p1 from 2 to 8, p2 from 0.5 to 3.875 (16:9)
def crop_i(ext_full, shape, z):
    nyy, nxx = shape
    i0 = int(round((z[0] - ext_full[0]) / (ext_full[1] - ext_full[0]) * nxx)); i1 = int(round((z[1] - ext_full[0]) / (ext_full[1] - ext_full[0]) * nxx))
    j0 = int(round((ext_full[3] - z[3]) / (ext_full[3] - ext_full[2]) * nyy)); j1 = int(round((ext_full[3] - z[2]) / (ext_full[3] - ext_full[2]) * nyy))
    return j0, j1, i0, i1
j0, j1, i0, i1 = crop_i(EXT, C1.shape, Z)
J0, J1, I0, I1 = crop_i(EXT, T.shape, Z)
zext = [p1i[i0] - 0.0075, p1i[i1 - 1] + 0.0075, p2i[j1 - 1] - 0.0075, p2i[j0] + 0.0075]
fig = plt.figure(figsize=(24, 13.5), dpi=100)
ax = fig.add_axes([0.05, 0.09, 0.66, 0.78])
ax.imshow(class_rgb(up(C1)[J0:J1, I0:I1], PARTED[J0:J1, I0:I1].astype(float)), extent=[p1e[I0] - 0.00375, p1e[I1 - 1] + 0.00375, p2e[J1 - 1] - 0.00375, p2e[J0] + 0.00375],
          interpolation='nearest', origin='upper')
blue_outline(ax, PARTED[J0:J1, I0:I1].astype(float), ext=[p1e[I0] - 0.00375, p1e[I1 - 1] + 0.00375, p2e[J1 - 1] - 0.00375, p2e[J0] + 0.00375], lw=0.7)
ax.set_xlabel('kick to the upper rod  p₁  (kg m²/s)'); ax.set_ylabel('kick to the lower rod  p₂  (kg m²/s)'); ax.set_aspect('equal')
g1 = np.linspace(Z[0], Z[1], 800); g2 = np.linspace(Z[2], Z[3], 450); G1, G2 = np.meshgrid(g1, g2)
cs = ax.contour(g1, g2, KK(G1, G2), levels=[9.8, 29.4, 39.2], colors=['#ffffff'], linewidths=1.6, linestyles=[':', '--', '-.'])
ax.clabel(cs, fmt={9.8: '9.8 J', 29.4: '29.4 J', 39.2: '39.2 J'}, fontsize=13, colors='white')
hand = [Patch(facecolor=COLS[k], edgecolor='#888', label=NAMES[k]) for k in [3, 4, 1, 2, 0]]
hand += [Line2D([], [], color='white', lw=1.6, label='edge of the blue region\n   (eye kicks parted within 95.83 s,\n   3840 × 2160 grid)'),
         Line2D([], [], color='white', lw=1.6, ls=':', label='K = 9.8 J  lower rod can pass the top'),
         Line2D([], [], color='white', lw=1.6, ls='--', label='K = 29.4 J  upper rod can pass the top'),
         Line2D([], [], color='white', lw=1.6, ls='-.', label='K = 39.2 J  both rods upright'),
         Patch(facecolor='#9aa0ad', edgecolor='#888', label='full colour: parted within 95.83 s'),
         Patch(facecolor='#41434a', edgecolor='#888', label='dimmed colour: not parted')]
fig.legend(handles=hand, loc='upper left', bbox_to_anchor=(0.725, 0.87), frameon=False, labelspacing=1.0, fontsize=14, title='first flip within 30 s', title_fontsize=15)
fig.text(0.05, 0.955, 'Close-up: the first-flip borders and the blue edge are different curves', **TITLE)
fig.text(0.05, 0.915, f'Window p₁ = {Z[0]:g} … {Z[1]:g}, p₂ = {Z[2]:g} … {Z[3]:g} kg m²/s of the same maps; first flip at its stored 1920 × 1080 grid, '
         'brightness and outline at the 3840 × 2160 grid of t* (each eye pixel shows the first flip of its 2 × 2 block).', **NOTE)
fig.text(0.05, 0.015, f'Whole window: {100 * BORD["parting_border_within_2px_of_first_flip_border"]:.1f} % of the blue-edge pixels lie within 2 px of a first-flip border; '
         f'chance level (share of all pixels that close) {100 * BORD["all_pixels_within_2px_of_first_flip_border"]:.1f} %: the blue edge lies no closer to them than chance.', **NOTE)
fig.savefig(os.path.join(OUT, 'D1b_first_flip_zoom.png')); plt.close(fig)

# ======================= D2: number of flips within 30 s =======================
NC = ['#14171f', '#2f6f8f', '#e0a43a', '#f4f1e8']
cmap4 = ListedColormap(NC); norm4 = BoundaryNorm(np.arange(-.5, 4.5), 4)
fig = plt.figure(figsize=(24, 13.5), dpi=100)
shareN = {k: float((NFe == k).mean()) for k in range(4)}; parN = {k: float(Pe[NFe == k].mean()) for k in range(4)}
axL = map_axes(fig, [0.05, 0.30, 0.43, 0.56])
axL.imshow(NF, extent=EXT, cmap=cmap4, norm=norm4, interpolation='nearest', origin='upper')
blue_outline(axL, color='#ff4f9a', lw=0.45)
_cs = axL.contour(np.linspace(-P1H, P1H, 1601), np.linspace(-P2H, P2H, 901), KK(*np.meshgrid(np.linspace(-P1H, P1H, 1601), np.linspace(-P2H, P2H, 901))), levels=[9.8, 29.4], colors='#ffffff', linewidths=1.6, linestyles=[':', '--'])
plt.setp(_cs.collections if hasattr(_cs, 'collections') else [_cs], path_effects=HALO)
axL.add_patch(plt.Rectangle((Z[0], Z[2]), Z[1] - Z[0], Z[3] - Z[2], fill=False, ec='#7fd6ff', lw=2.2))
axL.text(Z[1], Z[2] - 0.2, 'close-up (right) ↑', color='#7fd6ff', fontsize=14, ha='right', va='top', bbox=dict(facecolor=BG, alpha=0.85, lw=0, pad=2))
axL.set_title('whole eye window', fontsize=16, color='#f2f2f2')
axR = fig.add_axes([0.53, 0.30, 0.43, 0.56])
axR.imshow(NF[j0:j1, i0:i1], extent=zext, cmap=cmap4, norm=norm4, interpolation='nearest', origin='upper')
blue_outline(axR, PARTED[J0:J1, I0:I1].astype(float), ext=[p1e[I0] - 0.00375, p1e[I1 - 1] + 0.00375, p2e[J1 - 1] - 0.00375, p2e[J0] + 0.00375], color='#ff4f9a', lw=0.6)
g1 = np.linspace(Z[0], Z[1], 800); g2 = np.linspace(Z[2], Z[3], 450); G1, G2 = np.meshgrid(g1, g2)
_cs = axR.contour(g1, g2, KK(G1, G2), levels=[9.8, 29.4], colors=['#ffffff'], linewidths=2.0, linestyles=[':', '--'])
plt.setp(_cs.collections if hasattr(_cs, 'collections') else [_cs], path_effects=HALO)
axR.set_xlim(Z[0], Z[1]); axR.set_ylim(Z[2], Z[3]); axR.set_aspect('equal')
axR.set_xlabel('kick to the upper rod  p₁  (kg m²/s)'); axR.set_ylabel('p₂  (kg m²/s)')
for sp in axR.spines.values(): sp.set_edgecolor('#7fd6ff'); sp.set_linewidth(2)
axR.set_title(f'close-up p₁ {Z[0]:g} … {Z[1]:g}, p₂ {Z[2]:g} … {Z[3]:g}: the rim of the pupil', fontsize=16, color='#f2f2f2')
lab = ['0 flips', '1 flip', '2 flips', '3 or more flips']
hand = [Patch(facecolor=NC[k], edgecolor='#888', label=f'{lab[k]}:  {100 * shareN[k]:.2f} % of kicks, {100 * parN[k]:.1f} % of them parted') for k in range(4)]
hand += [Line2D([], [], color='#ff4f9a', lw=1.6, label='outline of the blue region (parted within 95.83 s)'),
         Line2D([], [], color='white', lw=1.6, ls=':', path_effects=HALO, label='K = 9.8 J (2U₂): lower rod can pass the top'),
         Line2D([], [], color='white', lw=1.6, ls='--', path_effects=HALO, label='K = 29.4 J (2U₁): upper rod can pass the top')]
fig.legend(handles=hand, loc='upper left', bbox_to_anchor=(0.05, 0.20), ncol=2, frameon=False, labelspacing=0.9, fontsize=14, columnspacing=3,
           title='times either rod passed straight up within 30 s (the store keeps the first 3, so 3 means 3 or more)', title_fontsize=15)
fig.text(0.05, 0.955, 'How many times a rod goes over the top in the first 30 s', **TITLE)
fig.text(0.05, 0.915, f'Of the kicks above 9.8 J, {100 * (NFe[Kef >= 9.8] >= 3).mean():.1f} % flip three or more times. Kicks that flip only once or twice (blue and amber) live on the rim of the pupil, '
         'and nearly all of them part.', **NOTE)
fig.savefig(os.path.join(OUT, 'D2_flip_count_map.png')); plt.close(fig)

# ======================= D3: t* distribution by first-flip class, and by flip count =======================
lb = np.linspace(np.log10(0.3), np.log10(W), 161); lbc = .5 * (lb[1:] + lb[:-1])
def violin_panel(ax, groups, names, cols, share, nk, title):
    q = {}
    for x, (g, nm, c) in enumerate(zip(groups, names, cols)):
        t = Te[g & Pe]
        h, _ = np.histogram(np.log10(np.clip(t, 0.3, W)), bins=lb); h = h / h.max() * 0.42
        ax.fill_betweenx(lbc, x - h, x + h, color=c, alpha=0.9, lw=0)
        qs = np.percentile(t, [10, 25, 50, 75, 90]); q[nm] = [float(v) for v in qs]
        ax.plot([x, x], np.log10([qs[1], qs[3]]), color='white', lw=5, solid_capstyle='butt')
        ax.plot([x, x], np.log10([qs[0], qs[4]]), color='white', lw=1.2)
        ax.plot(x, np.log10(qs[2]), 'o', color='white', ms=9, mec='k')
        ax.text(x + 0.05, np.log10(qs[2]), f' {qs[2]:.1f} s', color='white', fontsize=13, va='center', ha='left',
                bbox=dict(facecolor=BG, alpha=0.7, lw=0, pad=1))
        ax.text(x, np.log10(W) + 0.07, f'{100 * share[x]:.1f} %\nparted', ha='center', va='bottom', fontsize=14, color='white')
        ax.text(x, np.log10(0.3) - 0.04, f'n = {nk[x]:,}', ha='center', va='top', fontsize=12, color='#b8bcc8')
    yt = [0.3, 1, 3, 10, 30, W]; ax.set_yticks(np.log10(yt)); ax.set_yticklabels(['0.3', '1', '3', '10', '30', '95.83'])
    ax.set_ylim(np.log10(0.3) - 0.25, np.log10(W) + 0.35); ax.set_xlim(-0.6, len(groups) - 0.4)
    ax.set_xticks(range(len(groups))); ax.set_xticklabels(names, fontsize=13.5)
    ax.axhline(np.log10(W), color='#7fd6ff', lw=1.2, ls='--'); ax.axhline(np.log10(30), color='#ffb86b', lw=1.0, ls=':')
    ax.set_ylabel('parting time t* of the twin (s, log scale)'); ax.set_title(title, fontsize=17, color='#f2f2f2', pad=58)
    ax.grid(axis='y'); return q
fig = plt.figure(figsize=(24, 13.5), dpi=100)
a1 = fig.add_axes([0.06, 0.14, 0.52, 0.64]); a2 = fig.add_axes([0.64, 0.14, 0.33, 0.64])
order = [3, 4, 1, 2, 0]
q1 = violin_panel(a1, [C1e == k for k in order], [NAMES[k].replace(' over the top, ', '\n').replace('no flip within 30 s', 'no flip\nwithin 30 s') for k in order],
                  [COLS[k] if k else '#8a90a0' for k in order], [park[k] for k in order], [int((C1e == k).sum()) for k in order],
                  'by the first flip')
q2 = violin_panel(a2, [NFe == k for k in range(4)], ['0', '1', '2', '3+'], NC[:1] and ['#8a90a0', '#2f8fb8', '#e0a43a', '#f4f1e8'],
                  [parN[k] for k in range(4)], [int((NFe == k).sum()) for k in range(4)], 'by the number of flips in 30 s')
a2.set_xlabel('flips within 30 s'); a2.set_ylabel('')
fig.text(0.06, 0.955, 'When the twin parts, sorted by the itinerary', **TITLE)
fig.text(0.06, 0.915, 'Width = how many kicks part at that time (each group scaled to its own peak), among kicks parted within 95.83 s. '
         'White bar: 25–75 %, thin line: 10–90 %, dot: median.\nAbove each: share of the group parted within 95.83 s. '
         'Blue dashed line: 95.83 s watch; orange dotted line: 30 s, the itinerary watch.', **NOTE, va='top')
fig.text(0.06, 0.015, 'Counts n are eye pixels (3840 × 2160), each carrying the itinerary of its 1920 × 1080 block.\n'
         'Kicks parted after 95.83 s (1.0 % of the window, border kicks only) are left out because only part of the window was followed that long.', **NOTE)
fig.savefig(os.path.join(OUT, 'D3_tstar_by_itinerary.png')); plt.close(fig)
res['D3_tstar_percentiles_10_25_50_75_90_s'] = dict(first_flip=q1, flip_count=q2)
res['parted_share_by_first_flip'] = {SHORT[k]: park[k] for k in range(5)}
res['parted_share_by_flip_count'] = {str(k): parN[k] for k in range(4)}
res['share_of_kicks_by_first_flip'] = {SHORT[k]: share1[k] for k in range(5)}
res['share_of_kicks_by_flip_count'] = {str(k): shareN[k] for k in range(4)}

# ======================= D4: time of the first flip =======================
fig = plt.figure(figsize=(24, 13.5), dpi=100)
ax = map_axes(fig, [0.05, 0.09, 0.70, 0.78]); cax = fig.add_axes([0.80, 0.09, 0.016, 0.78])
cmT = plt.get_cmap('viridis').copy(); cmT.set_bad('#000000')
T1m = np.ma.masked_less(T1, 0)
t1min = float(T1[T1 >= 0].min())
im = ax.imshow(T1m, extent=EXT, cmap=cmT, norm=LogNorm(0.04, 30), interpolation='nearest', origin='upper')
ellipses(ax, [(9.8, '#ffffff', '-'), (29.4, '#ff5c8a', '--')], lw=2.2)
ax.text(0, 1.3, 'K = 9.8 J', color='white', fontsize=14, ha='center', va='bottom', bbox=dict(facecolor=BG, alpha=0.7, lw=0, pad=2))
p1_294 = math.sqrt(29.4 / (6 / 7))
ax.text(p1_294, 0.0, ' K = 29.4 J', color='#ff5c8a', fontsize=14, ha='left', va='center', bbox=dict(facecolor=BG, alpha=0.7, lw=0, pad=2))
cb = fig.colorbar(im, cax=cax); cb.set_label('time of the first flip (s, log scale); black = no flip within 30 s', fontsize=14)
cb.set_ticks([0.04, 0.1, 0.3, 1, 3, 10, 30]); cb.set_ticklabels(['0.04', '0.1', '0.3', '1', '3', '10', '30'])
hand = [Line2D([], [], color='white', lw=2.2, label='K = 9.8 J (2U₂): lower rod can pass the top'),
        Line2D([], [], color='#ff5c8a', lw=2.2, ls='--', label='K = 29.4 J (2U₁): upper rod can pass the top')]
ax.legend(handles=hand, loc='lower left', framealpha=0.8, facecolor=BG, edgecolor='#6b7080')
fig.text(0.05, 0.955, 'How long until a rod first passes straight up', **TITLE)
fig.text(0.05, 0.93, f'Stored time of the first flip (tv[…, 0]) for 1920 × 1080 kicks; shortest {t1min:.3f} s. '
         'Kick energy K = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂² J; its level curves are ellipses.\nDark purple = the rod flips at once; yellow = it hesitates for seconds first.', **NOTE, va='top')
fig.text(0.05, 0.015, 'Inside the 9.8 J ellipse no flip is possible (energy check: 0 flips there). Between the ellipses only the lower rod can flip.', **NOTE)
fig.savefig(os.path.join(OUT, 'D4_first_flip_time_map.png')); plt.close(fig)

# ======================= D5: parted share vs time of the first flip, by class =======================
tb = np.geomspace(0.04, 30, 41); tbc = np.sqrt(tb[1:] * tb[:-1])
fig = plt.figure(figsize=(24, 13.5), dpi=100)
a1 = fig.add_axes([0.07, 0.40, 0.62, 0.44]); a2 = fig.add_axes([0.07, 0.09, 0.62, 0.24], sharex=a1)
curves = {}
for k in [3, 4, 1, 2]:
    g = C1e == k
    n, _ = np.histogram(T1e[g], bins=tb); n1, _ = np.histogram(T1e[g & Pe], bins=tb)
    with np.errstate(invalid='ignore', divide='ignore'): s = np.where(n >= 200, n1 / n, np.nan)
    fwd = k in (1, 3)
    a1.plot(tbc, 100 * s, '-o' if fwd else '--', color=COLS[k], lw=6 if fwd else 2.2, ms=7 if fwd else 0, label=NAMES[k], zorder=2 if fwd else 3)
    a2.step(tb[:-1], n / (g.sum() * np.diff(np.log10(tb))), where='post', color=COLS[k], lw=5 if fwd else 2, ls='-' if fwd else '--', zorder=2 if fwd else 3)
    curves[SHORT[k]] = dict(t_s=[float(v) for v in tbc], parted=[None if np.isnan(v) else float(v) for v in s], n=[int(v) for v in n])
a1.axhline(100 * park[0], color='#8a90a0', lw=1.8, ls='--'); a1.text(2.0, 100 * park[0] + 1.5, f'no flip within 30 s: {100 * park[0]:.1f} % parted', color='#b8bcc8', fontsize=13)
a1.axhline(100 * res['share_parted'], color='#7fd6ff', lw=1.2, ls=':'); a1.text(2.0, 100 * res['share_parted'] + 1.5, f'all kicks: {100 * res["share_parted"]:.1f} %', color='#7fd6ff', fontsize=13)
a1.set_xscale('log'); a1.set_ylim(0, 100); a1.set_ylabel('share parted within 95.83 s (%)'); a1.grid(True)
a1.legend(loc='upper left', bbox_to_anchor=(1.02, 1.0), frameon=False, title='first flip', title_fontsize=15, labelspacing=1.0)
a2.set_xscale('log'); a2.set_xlabel('time of the first flip (s, log scale)'); a2.set_ylabel('kicks per decade\n(share of the class)'); a2.grid(True)
plt.setp(a1.get_xticklabels(), visible=False)
for a in (a1, a2): a.set_xlim(0.04, 30); a.set_xticks([0.04, 0.1, 0.3, 1, 3, 10, 30]); a.set_xticklabels(['0.04', '0.1', '0.3', '1', '3', '10', '30'])
fig.text(0.07, 0.955, 'A late first flip almost always means chaos; an early one says little', **TITLE)
fig.text(0.07, 0.93, 'Top: share of kicks whose twin parted within 95.83 s, in 40 bins of the time of the first flip (bins with ≥ 200 eye pixels). '
         'Bottom: how the first-flip times spread within each class.\n'
         'Each backward curve (thin, dashed) lies on its forward mirror (thick): kick −p is the mirror motion of kick p.', **NOTE, va='top')
late = (T1e > 1.0); low = (Kef >= 9.8) & (Kef < 39.2)
res['D5_first_flip_after_1s'] = dict(share_of_kicks=float(late.mean()), parted=float(Pe[late].mean()),
                                     parted_if_first_flip_before_1s=float(Pe[(T1e >= 0) & (T1e <= 1.0)].mean()),
                                     K_9p8_to_39p2_after_1s_parted=float(Pe[late & low].mean()), K_9p8_to_39p2_before_1s_parted=float(Pe[(T1e >= 0) & (T1e <= 1.0) & low].mean()))
fig.text(0.72, 0.62, f'Measured: first flip after 1 s: {100 * late.mean():.1f} % of kicks,\n{100 * Pe[late].mean():.1f} % of them parted;\n'
         f'first flip within 1 s: {100 * Pe[(T1e >= 0) & (T1e <= 1.0)].mean():.1f} % parted.', fontsize=14, color='#ffffff', va='top')
fig.text(0.72, 0.30, 'Reading (interpretation):\na kick that flips at once has\nenough energy to whirl a rod\nround and round, a steady motion;\n'
         'a kick that hesitates before its\nfirst flip sits near a balance\npoint, where small gaps grow.', fontsize=14, color='#d8dbe4', va='top')
fig.savefig(os.path.join(OUT, 'D5_parted_vs_first_flip_time.png')); plt.close(fig)
res['D5_curves'] = curves

# ======================= D6: first flip x second flip, parted share =======================
M = np.full((5, 5), np.nan); Mn = np.zeros((5, 5), int)
for a in range(5):
    for b in range(5):
        g = (C1e == a) & (C2e == b); Mn[a, b] = int(g.sum())
        if Mn[a, b] >= 1000: M[a, b] = Pe[g].mean()
fig = plt.figure(figsize=(20, 13.5), dpi=100)
ax = fig.add_axes([0.25, 0.14, 0.52, 0.68]); cax = fig.add_axes([0.80, 0.14, 0.018, 0.68])
cmm = plt.get_cmap('magma').copy(); cmm.set_bad('#22252e')
im = ax.imshow(100 * M, cmap=cmm, vmin=0, vmax=100)
for a in range(5):
    for b in range(5):
        if Mn[a, b] == 0: continue
        txt = f'{100 * M[a, b]:.1f} %\n{100 * Mn[a, b] / N:.2f} % of kicks' if not np.isnan(M[a, b]) else f'n = {Mn[a, b]}'
        v = M[a, b]
        ax.text(b, a, txt, ha='center', va='center', fontsize=13.5, color='black' if (not np.isnan(v) and v > 0.6) else 'white')
lbl = ['no flip', 'upper rod\nforward', 'upper rod\nbackward', 'lower rod\nforward', 'lower rod\nbackward']
ax.set_xticks(range(5)); ax.set_xticklabels(lbl); ax.set_yticks(range(5)); ax.set_yticklabels(lbl)
ax.set_xlabel('second flip within 30 s'); ax.set_ylabel('first flip within 30 s')
cb = fig.colorbar(im, cax=cax); cb.set_label('share of these kicks whose twin parted within 95.83 s (%)')
fig.text(0.05, 0.955, 'The first two flips, and how often each pair ends in chaos', **TITLE)
fig.text(0.05, 0.915, 'Each cell: the kicks whose first and second flips are as labelled. Top line = share parted within 95.83 s; '
         'bottom line = cell size as share of all kicks.', **NOTE)
fig.text(0.05, 0.015, 'Empty cells: no kick has that pair. Cells under 1000 eye pixels show only their count.', **NOTE)
fig.savefig(os.path.join(OUT, 'D6_first_two_flips_matrix.png')); plt.close(fig)
res['D6_parted_share_first_x_second'] = {f'{SHORT[a]} -> {SHORT[b]}': dict(parted=None if np.isnan(M[a, b]) else float(M[a, b]), n=int(Mn[a, b]))
                                         for a in range(5) for b in range(5) if Mn[a, b] > 0}

# ======================= D7: what predicts parting: information per feature =======================
kb = np.geomspace(max(Kef.min(), 1e-4), Kef.max() * 1.0001, 41)
Kbin = np.clip(np.digitize(Kef, kb), 0, 41)
PHbin = np.clip(((PHef + 180) / 10).astype(int), 0, 35)
tbin = np.where(T1e < 0, -1, np.clip(np.digitize(T1e, np.geomspace(0.05, 30, 31)), 0, 31))
WORD = C1e * 25 + C2e * 5 + C3e
# a rod reverses: among the first three flips, one rod passes the top one way and later the other way (1 then 2, 2 then 1, 3 then 4, 4 then 3)
def reversal(e):
    r = np.zeros(e.shape[:-1], bool)
    for a_, b_ in ((0, 1), (0, 2), (1, 2)):
        x, y_ = e[..., a_].astype(int), e[..., b_].astype(int)
        r |= (x > 0) & (y_ > 0) & (((x == 1) & (y_ == 2)) | ((x == 2) & (y_ == 1)) | ((x == 3) & (y_ == 4)) | ((x == 4) & (y_ == 3)))
    return r
REV = reversal(EV)                                                        # itinerary grid
BOTH = (((EV == 1) | (EV == 2)).any(-1)) & (((EV == 3) | (EV == 4)).any(-1))
# itinerary type: 0 no flip, 1 one rod only, always the same way, 2 both rods flip, no reversal, 3 a rod reverses
TYPE = np.where(NF == 0, 0, np.where(REV, 3, np.where(BOTH, 2, 1)))
TYPEe = up(TYPE).ravel(); REVe = TYPEe == 3
TYPE_NAMES = ['no flip within 30 s', 'one rod only, always the same way', 'both rods flip, neither reverses', 'a rod passes the top one way, then the other way']
TYPE_COLS = ['#3a3f4c', '#3fd0b0', '#ffb347', '#ff4f9a']
res['itinerary_type'] = {TYPE_NAMES[k]: dict(share=float((TYPEe == k).mean()), parted=float(Pe[TYPEe == k].mean())) for k in range(4)}
feats = [('kick energy K (40 bins)', Kbin),
         ('kick direction φ (36 bins of 10°)', PHbin),
         ('first flip (5 classes)', C1e),
         ('number of flips in 30 s (0–3)', NFe),
         ('time of the first flip (31 bins + none)', tbin),
         ('first three flips (itinerary word)', WORD),
         ('a rod reverses (yes / no)', REVe.astype(np.int64)),
         ('itinerary type (4 kinds, D11)', TYPEe),
         ('energy + first flip', Kbin * 5 + C1e),
         ('energy + number of flips', Kbin * 4 + NFe),
         ('energy + time of the first flip', Kbin * 40 + tbin + 1),
         ('energy + itinerary type', Kbin * 4 + TYPEe),
         ('energy + itinerary word', Kbin * 125 + WORD),
         ('energy + direction (40 × 36 cells)', Kbin * 36 + PHbin)]
mi = []
for nm, lab_ in feats:
    I, H, acc, nb_ = mi_bits(Pe, lab_); mi.append((nm, I, acc, nb_))
res['D7_entropy_of_parted_bits'] = H
res['D7_information'] = {nm: dict(bits=I, share_of_entropy=I / H, majority_accuracy=acc, bins_used=nb_) for nm, I, acc, nb_ in mi}
base_acc = max(res['share_parted'], 1 - res['share_parted'])
fig = plt.figure(figsize=(24, 13.5), dpi=100)
ax = fig.add_axes([0.28, 0.17, 0.42, 0.66]); ax2 = fig.add_axes([0.74, 0.17, 0.22, 0.66], sharey=ax)
y = np.arange(len(mi))[::-1]
colsF = ['#7fd6ff'] * 2 + ['#ffb347'] * 6 + ['#3fd0b0'] * 5 + ['#b48cff']
ax.barh(y, [100 * m[1] / H for m in mi], color=colsF, height=0.7)
for yy, m in zip(y, mi): ax.text(100 * m[1] / H + 0.6, yy, f'{m[1]:.3f} bit', va='center', fontsize=13)
ax.set_yticks(y); ax.set_yticklabels([m[0] for m in mi], fontsize=14)
ax.set_xlabel(f'information about "parted within 95.83 s"\n(% of its entropy, {H:.3f} bit)'); ax.grid(axis='x'); ax.set_xlim(0, 100)
ax2.barh(y, [100 * m[2] for m in mi], color=colsF, height=0.7)
ax2.axvline(100 * base_acc, color='white', ls='--', lw=1.5); ax2.text(100 * base_acc + 0.5, len(mi) - 0.45, f'always guessing "not parted": {100 * base_acc:.1f} %', color='white', fontsize=12.5, ha='left', va='bottom')
ax2.set_ylim(-0.6, len(mi) + 0.2)
for yy, m in zip(y, mi): ax2.text(100 * m[2] + 0.4, yy, f'{100 * m[2]:.1f} %', va='center', fontsize=13)
ax2.set_xlim(55, 100); ax2.set_xlabel('best guess right, using that knowledge\n(majority within each bin, %)'); ax2.grid(axis='x')
plt.setp(ax2.get_yticklabels(), visible=False)
hand = [Patch(color='#7fd6ff', label='where the kick is (energy or direction)'), Patch(color='#ffb347', label='itinerary alone (first 30 s)'),
        Patch(color='#3fd0b0', label='energy and itinerary together'), Patch(color='#b48cff', label='energy and direction: the kick\'s place, coarse')]
fig.legend(handles=hand, loc='upper left', bbox_to_anchor=(0.28, 0.915), ncol=2, frameon=False, fontsize=13.5)
fig.text(0.04, 0.955, 'What predicts parting: how much each fact about a kick tells', **TITLE)
fig.text(0.04, 0.015, 'Mutual information I(parted; feature) = H(parted) − H(parted | feature), counted over all 8 294 400 eye pixels; energy bins geometric over the window,\n'
         'time bins geometric 0.05–30 s plus "no flip". With ≥ 1 000 pixels per bin on average the counting bias is under 0.001 bit. '
         'The numbers belong to this window: a wider window holds more calm high-energy kicks.', **NOTE)
fig.savefig(os.path.join(OUT, 'D7_what_predicts_parting.png')); plt.close(fig)

# ======================= D8: first-flip classes vs energy, and parted share =======================
kb8 = np.geomspace(1, Kef.max(), 61); kc8 = np.sqrt(kb8[1:] * kb8[:-1])
nK, _ = np.histogram(Kef, bins=kb8)
fig = plt.figure(figsize=(24, 13.5), dpi=100)
ax = fig.add_axes([0.07, 0.10, 0.64, 0.74])
stack = []; for_k = [3, 4, 1, 2, 0]
for k in for_k:
    nk_, _ = np.histogram(Kef[C1e == k], bins=kb8); stack.append(100 * nk_ / np.maximum(nK, 1))
ax.stackplot(kc8, *stack, colors=[COLS[k] for k in for_k], labels=[NAMES[k] for k in for_k], alpha=0.95)
nP, _ = np.histogram(Kef[Pe], bins=kb8)
ax.plot(kc8, 100 * nP / np.maximum(nK, 1), color='white', lw=3.2, label='share parted within 95.83 s (all classes)')
for k in [3, 1]:
    nk_, _ = np.histogram(Kef[C1e == k], bins=kb8); nkp, _ = np.histogram(Kef[(C1e == k) & Pe], bins=kb8)
    with np.errstate(invalid='ignore', divide='ignore'): s = np.where(nk_ >= 2000, nkp / nk_, np.nan)
    ax.plot(kc8, 100 * s, color='white', lw=2, ls='--' if k == 3 else ':',
            label=f'share parted, first flip = {"lower" if k == 3 else "upper"} rod\n   (forward and backward: same curve)')
for kv, s_, ha in ((9.8, '9.8 J lower rod\ncan pass the top', 'right'), (29.4, '29.4 J upper rod\ncan pass the top', 'right'), (39.2, '39.2 J\nboth rods', 'left')):
    ax.axvline(kv, color='#ffffff', lw=1.4, ls='-.')
    ax.text(kv * (0.97 if ha == 'right' else 1.03), 101, s_, color='white', fontsize=12.5, va='bottom', ha=ha)
ax.axvline(KFULL, color='#9aa0ad', lw=1.4, ls='--'); ax.text(KFULL * 1.03, 3, f'{KFULL} J: beyond this the\nwindow holds only part\nof each energy ellipse', color='#d0d3dc', fontsize=12, bbox=dict(facecolor=BG, alpha=0.7, lw=0))
ax.set_xscale('log'); ax.set_xlim(1, Kef.max()); ax.set_ylim(0, 100)
ax.set_xlabel('kick energy K (J, log scale)'); ax.set_ylabel('share of the kicks at that energy (%)')
ax.set_xticks([1, 2, 5, 10, 20, 50, 100, 200, 500]); ax.set_xticklabels(['1', '2', '5', '10', '20', '50', '100', '200', '500'])
ax.legend(loc='upper left', bbox_to_anchor=(1.02, 1.0), frameon=False, labelspacing=1.1, title='colour: first flip within 30 s', title_fontsize=15)
shP = nP / np.maximum(nK, 1); ipk = int(np.argmax(shP)); res['D8_peak_parted_share'] = dict(K_J=float(kc8[ipk]), share=float(shP[ipk]))
hi = shP >= 0.8; res['D8_K_range_parted_ge_80pct_J'] = [float(kc8[hi].min()), float(kc8[hi].max())]
fig.text(0.07, 0.955, f'Energy sets which rod can flip first; chaos is densest near {kc8[ipk]:.0f} J, between the two thresholds', **TITLE)
fig.text(0.07, 0.915, 'Coloured bands: share of each first-flip class among eye kicks in 60 geometric energy bins (1 J to the window corner). '
         'White lines: share parted within 95.83 s.', **NOTE)
fig.savefig(os.path.join(OUT, 'D8_classes_vs_energy.png')); plt.close(fig)


# ======================= D9: the commonest itinerary words =======================
words, cnt = np.unique(WORD, return_counts=True)
o = np.argsort(cnt)[::-1][:16]
SYM = ['·', 'U+', 'U−', 'L+', 'L−']
def wrev(w): return bool(reversal(np.array([[w // 25, (w // 5) % 5, w % 5]]))[0])
def wname(w): a, b, c = w // 25, (w // 5) % 5, w % 5; return (' → '.join(SYM[x] for x in (a, b, c) if x) or 'no flip') + ('  (reverses)' if wrev(w) else '')
fig = plt.figure(figsize=(24, 13.5), dpi=100)
ax = fig.add_axes([0.16, 0.10, 0.40, 0.76]); ax2 = fig.add_axes([0.60, 0.10, 0.30, 0.76], sharey=ax)
yy = np.arange(len(o))[::-1]; wl = []
for y_, i in zip(yy, o):
    w = words[i]; g = WORD == w; sh = cnt[i] / N; pr = Pe[g].mean(); wl.append(dict(word=wname(w), share=float(sh), parted=float(pr)))
    ax.barh(y_, 100 * sh, color=COLS[w // 25], height=0.72); ax.text(100 * sh + 0.2, y_, f'{100 * sh:.1f} %', va='center', fontsize=13)
    ax2.barh(y_, 100 * pr, color=plt.get_cmap('magma')(0.15 + 0.8 * pr), height=0.72); ax2.text(100 * pr + 1, y_, f'{100 * pr:.1f} %', va='center', fontsize=13)
ax.set_yticks(yy); ax.set_yticklabels([wname(words[i]) for i in o], fontsize=15)
ax.set_xlabel('share of all kicks (%)'); ax.grid(axis='x')
ax2.axvline(100 * res['share_parted'], color='#7fd6ff', ls='--', lw=1.4); ax2.text(100 * res['share_parted'] + 0.5, len(o) - 0.3, f'all kicks {100 * res["share_parted"]:.1f} %', color='#7fd6ff', fontsize=12.5)
ax2.set_xlim(0, 105); ax2.set_xlabel('share whose twin parted within 95.83 s (%)'); ax2.grid(axis='x'); plt.setp(ax2.get_yticklabels(), visible=False)
fig.text(0.04, 0.955, 'The sixteen commonest itineraries and how often each ends in chaos', **TITLE)
fig.text(0.04, 0.93, 'Itinerary = the first three flips within 30 s, in order. U = upper rod, L = lower rod; + forward (angle grows through +180°), − backward. '
         'Bar colour on the left = first flip, as in D1.\n'
         '(reverses) = a rod passes the top one way and then the other way. Right-hand bar colour repeats its length (magma, dark = calm, pale = parted).', **NOTE, va='top')
fig.text(0.04, 0.015, f'These 16 words cover {100 * cnt[o].sum() / N:.1f} % of all kicks; {len(words)} distinct words occur. A word with fewer than three symbols: the rods flipped fewer times in 30 s.\nMirror words (kick −p) have equal shares; L+ → L− → L− (1.7 %) ties with row 16 and is left out.', **NOTE)
fig.savefig(os.path.join(OUT, 'D9_commonest_itineraries.png')); plt.close(fig)
res['D9_top_words'] = wl; res['D9_distinct_words'] = int(len(words))

# ======================= D10: energy x time of first flip, coloured by parted share =======================
kb10 = np.geomspace(9.8, Kef.max(), 121); tb10 = np.geomspace(0.05, 30, 101)
g = T1e >= 0
c_, _, _ = np.histogram2d(Kef[g], T1e[g], bins=[kb10, tb10]); p_, _, _ = np.histogram2d(Kef[g & Pe], T1e[g & Pe], bins=[kb10, tb10])
with np.errstate(invalid='ignore', divide='ignore'): S10 = np.where(c_ >= 30, p_ / c_, np.nan)
fig = plt.figure(figsize=(24, 13.5), dpi=100)
ax = fig.add_axes([0.07, 0.10, 0.72, 0.74]); cax = fig.add_axes([0.82, 0.10, 0.016, 0.74])
cmm2 = plt.get_cmap('magma').copy(); cmm2.set_bad('#4a4f5c')
im = ax.pcolormesh(kb10, tb10, 100 * S10.T, cmap=cmm2, vmin=0, vmax=100, shading='flat')
ax.set_xscale('log'); ax.set_yscale('log')
for kv, s_ in ((29.4, '29.4 J (2U₁): upper rod can pass the top'), (39.2, '39.2 J: both rods upright')):
    ax.axvline(kv, color='#7fd6ff', lw=1.6, ls='--'); ax.text(kv * 1.015, 28, s_, color='#7fd6ff', fontsize=13, rotation=90, va='top', ha='left', bbox=dict(facecolor=BG, alpha=0.85, lw=0, pad=2))
ax.axvline(KFULL, color='#c0c4cf', lw=1.4, ls=':'); ax.text(KFULL * 1.03, 28, f'{KFULL} J: beyond, the window holds\nonly part of each energy ellipse', color='#d0d3dc', fontsize=12.5, va='top')
ax.set_xticks([10, 20, 30, 50, 100, 200, 500]); ax.set_xticklabels(['10', '20', '30', '50', '100', '200', '500'])
ax.set_yticks([0.05, 0.1, 0.3, 1, 3, 10, 30]); ax.set_yticklabels(['0.05', '0.1', '0.3', '1', '3', '10', '30'])
ax.set_xlabel('kick energy K (J, log scale)'); ax.set_ylabel('time of the first flip (s, log scale)')
cb = fig.colorbar(im, cax=cax); cb.set_label('share whose twin parted within 95.83 s (%)')
ax.legend(handles=[Patch(facecolor='#4a4f5c', edgecolor='#8a90a0', label='grey: fewer than 30 eye pixels in the bin (mostly none).\n'
          'The grey stripes at the upper left are first-flip times that\nalmost no kick has, not calm kicks.')], loc='lower left', framealpha=0.9, facecolor=BG, edgecolor='#6b7080', fontsize=13)
fig.text(0.07, 0.955, 'Energy and hesitation together: where chaos lives among kicks that flip', **TITLE)
fig.text(0.07, 0.915, f'Kicks that flip within 30 s ({100 * (T1e >= 0).mean():.1f} %), binned by energy (120 bins from 9.8 J) and time of the first flip (100 bins). '
         'Colour = share parted; grey = fewer than 30 eye pixels in the bin.', **NOTE)
fig.savefig(os.path.join(OUT, 'D10_energy_and_first_flip_time.png')); plt.close(fig)
res['share_flipping_within_30s'] = float(g.mean())

# ======================= D11: itinerary type x energy band =======================
bands = [(9.8, 29.4, '9.8–29.4 J\nonly the lower rod\ncan pass the top'), (29.4, 39.2, '29.4–39.2 J\neither rod, not both'),
         (39.2, KFULL, f'39.2–{KFULL} J\nboth rods can\nstand up'), (KFULL, 1e9, f'above {KFULL} J\n(window holds part\nof each ellipse)')]
fig = plt.figure(figsize=(24, 13.5), dpi=100)
ax = fig.add_axes([0.07, 0.36, 0.66, 0.50]); ax2 = fig.add_axes([0.07, 0.09, 0.66, 0.20], sharex=ax)
wdt = 0.2; d11 = {}
for bi, (lo, hi_, bl) in enumerate(bands):
    gb = (Kef >= lo) & (Kef < hi_); d11[bl.split('\n')[0]] = {}
    for k in range(4):
        g = gb & (TYPEe == k); n_ = int(g.sum()); x = bi + (k - 1.5) * wdt
        if n_ >= 1000:
            pr = Pe[g].mean(); ax.bar(x, 100 * pr, wdt * 0.92, color=TYPE_COLS[k], edgecolor='#8a90a0' if k == 0 else None)
            ax.text(x, 100 * pr + 1.5, f'{100 * pr:.0f}', ha='center', va='bottom', fontsize=12.5)
        elif n_ > 0:
            ax.text(x, 2, f'n={n_}', ha='center', va='bottom', fontsize=10.5, rotation=90, color='#b8bcc8')
        ax2.bar(x, 100 * n_ / gb.sum(), wdt * 0.92, color=TYPE_COLS[k], edgecolor='#8a90a0' if k == 0 else None)
        d11[bl.split('\n')[0]][TYPE_NAMES[k]] = dict(n=n_, share_of_band=float(n_ / gb.sum()), parted=float(Pe[g].mean()) if n_ else None)
    ax.text(bi, -0.5, '', fontsize=1)
ax.set_ylim(0, 108); ax.set_ylabel('share parted within 95.83 s (%)'); ax.grid(axis='y')
ax2.set_ylabel('share of the\nband\'s kicks (%)'); ax2.grid(axis='y'); ax2.set_ylim(0, 100)
ax2.set_xticks(range(len(bands))); ax2.set_xticklabels([b[2] for b in bands], fontsize=13.5); plt.setp(ax.get_xticklabels(), visible=False)
ax2.set_xlabel('kick energy band', labelpad=8)
TYPE_WRAP = ['no flip within 30 s', 'one rod only,\nalways the same way', 'both rods flip,\nneither reverses', 'a rod passes the top\none way, then the other way']
fig.legend(handles=[Patch(facecolor=TYPE_COLS[k], edgecolor='#8a90a0', label=f'{TYPE_WRAP[k]}\n   all bands: {100 * (TYPEe == k).mean():.1f} % of kicks,\n   {100 * Pe[TYPEe == k].mean():.1f} % of them parted')
                    for k in range(4)], loc='upper left', bbox_to_anchor=(0.75, 0.86), frameon=False, labelspacing=1.4, fontsize=14,
           title='itinerary type\n(first three flips within 30 s)', title_fontsize=15)
fig.text(0.75, 0.30, 'A "reversal" is counted only when it\nhappens among the first three flips.', fontsize=13, color='#b8bcc8', va='top')
fig.text(0.07, 0.955, 'A rod that goes over the top and then comes back over it: the clearest sign of chaos', **TITLE)
fig.text(0.07, 0.915, 'Top: share of kicks parted within 95.83 s for each itinerary type within each energy band (number on the bar, %; bars need ≥ 1 000 eye pixels). '
         'Bottom: how the band\'s kicks split.', **NOTE)
fig.savefig(os.path.join(OUT, 'D11_reversal_by_energy.png')); plt.close(fig)
res['D11_type_by_band'] = d11

# ======================= D12: map of the itinerary type =======================
cmapT = ListedColormap(TYPE_COLS); normT = BoundaryNorm(np.arange(-.5, 4.5), 4)
fig = plt.figure(figsize=(24, 13.5), dpi=100)
ax = map_axes(fig, [0.05, 0.09, 0.66, 0.78])
rgbT = np.array([[int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16)] for h in TYPE_COLS], float)[TYPE] / 255
ax.imshow(np.where((PART_FRAC_I >= 0.5)[..., None], rgbT, rgbT * 0.42), extent=EXT, interpolation='nearest', origin='upper')
blue_outline(ax)
ellipses(ax, [(9.8, '#ffffff', ':'), (29.4, '#ffffff', '--')], lw=1.4)
hand = [Patch(facecolor=TYPE_COLS[k], edgecolor='#888', label=f'{TYPE_NAMES[k]}\n   {100 * (TYPEe == k).mean():.1f} % of kicks, {100 * Pe[TYPEe == k].mean():.1f} % parted') for k in range(4)]
hand += [Line2D([], [], color='white', lw=1.6, label='outline of the blue region\n   (parted within 95.83 s)'),
         Patch(facecolor='#9aa0ad', edgecolor='#888', label='full colour: parted'), Patch(facecolor='#41434a', edgecolor='#888', label='dimmed colour: not parted'),
         Line2D([], [], color='white', lw=1.4, ls=':', label='K = 9.8 J (2U₂)'), Line2D([], [], color='white', lw=1.4, ls='--', label='K = 29.4 J (2U₁)')]
fig.legend(handles=hand, loc='upper left', bbox_to_anchor=(0.725, 0.87), frameon=False, labelspacing=1.0, fontsize=13.5,
           title='itinerary type (first three flips, 30 s)', title_fontsize=15)
fig.text(0.05, 0.955, 'Where a rod turns back over the top', **TITLE)
fig.text(0.05, 0.915, 'Each of the 1920 × 1080 kicks coloured by its itinerary type; full colour where its twin parted within 95.83 s, dimmed where not.', **NOTE)
fig.savefig(os.path.join(OUT, 'D12_itinerary_type_map.png')); plt.close(fig)

# short numerical summaries for the caption
for lo, hi in ((9.8, 29.4), (29.4, 39.2), (39.2, 1e9)):
    gg = (Kef >= lo) & (Kef < hi) & (T1e >= 0)
    if gg.sum():
        r = np.corrcoef(np.log(T1e[gg]), Pe[gg])[0, 1]
        res.setdefault('corr_log_t1_parted_by_band', {})[f'{lo}-{hi} J'] = float(r)
with open(os.path.join(OUT, 'results.json'), 'w') as f: json.dump(res, f, indent=1)
print(json.dumps({k: v for k, v in res.items() if k not in ('D5_curves', 'D6_parted_share_first_x_second')}, indent=1))
