# Plot set A: energy anatomy of the blue eye (Fig. 13, 5 December 2026).
# Reads only the stored parting times t* of the eye window (deep/eye_t_3000.npy); nothing is integrated here.
# Each eye pixel is a kick (p1, p2) at th1 = th2 = 0. We put it on the spin/fold plane
#   X = (sqrt(3)/4)(p1 + p2),  Y = (sqrt(3/7)/4)(11 p2 - 5 p1),  K = X^2 + Y^2 (J),  phi = atan2(Y, X) (deg from the spin axis),
# a linear change of axes, so equal areas in (p1, p2) are equal areas in (X, Y) and a K-shell is a circle there.
# "Parted" means 0 <= t* <= W, W = 300 natural units = 95.83 s (the watch valid over the whole window).
#   python3 energy_anatomy.py            (writes PNGs to the scratchpad plots/A-energy-anatomy and results.json beside the PNGs)
import os, sys, json, math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.colors import ListedColormap, LogNorm, Normalize
from matplotlib.lines import Line2D

REPO = '/home/user/SiteTest'
SCR = '/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad'
OUT = os.path.join(SCR, 'plots', 'A-energy-anatomy'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(REPO, 'tools', 'fig13'))
import watch_scale as ws

# ---------- house type: Instrument Serif titles, IBM Plex Mono labels (Plex Sans ships only as woff2 in the repo) ----------
FD = '/mnt/skills/examples/canvas-design/canvas-fonts'
for f in ('InstrumentSerif-Regular.ttf', 'IBMPlexMono-Regular.ttf', 'IBMPlexMono-Bold.ttf'):
    p = os.path.join(FD, f)
    if os.path.exists(p): fm.fontManager.addfont(p)
TITLE = dict(family=['Instrument Serif', 'DejaVu Serif'], fontsize=30, color='#f2f2f2')
plt.rcParams.update({'font.family': ['IBM Plex Mono', 'DejaVu Sans'], 'font.size': 14, 'axes.labelsize': 16, 'xtick.labelsize': 14, 'ytick.labelsize': 14,
                     'legend.fontsize': 13, 'figure.facecolor': '#0d0f14', 'axes.facecolor': '#14171f', 'savefig.facecolor': '#0d0f14',
                     'text.color': '#e6e6e6', 'axes.labelcolor': '#e6e6e6', 'xtick.color': '#cfcfcf', 'ytick.color': '#cfcfcf',
                     'axes.edgecolor': '#6b7080', 'grid.color': '#3a3f4c', 'grid.linewidth': 0.6})
NOTE = dict(fontsize=12.5, color='#b8bcc8')

# ---------- constants ----------
UNIT = math.sqrt(1 / 9.8); W = 300 * UNIT                     # 95.83 s
K_LO2, K_UP, K_BOTH = 9.8, 29.4, 39.2                         # lower rod over the top (2 U2), upper rod (2 U1), both
AX, AY = math.sqrt(3) / 4, math.sqrt(3 / 7) / 4
NX, NY, P1H, P2H = 3840, 2160, 14.4, 8.1
DP1, DP2 = 2 * P1H / NX, 2 * P2H / NY
QDET = 9 / 7                                                  # det of K's quadratic form [[6/7,-9/7],[-9/7,24/7]]
THR = [(K_LO2, 'lower rod can go over the top  9.8 J', '#ffb86b'), (K_UP, 'upper rod can go over the top  29.4 J', '#ff7aa8'),
       (K_BOTH, 'both rods over the top  39.2 J', '#e7e7e7')]

def KK(p1, p2): return (6 / 7) * p1 ** 2 - (18 / 7) * p1 * p2 + (24 / 7) * p2 ** 2

# largest K whose whole circle lies inside the window: minimum of K on the window edge (edges p1 = +-14.4 and p2 = +-8.1)
e1 = np.linspace(-P2H, P2H, 200001); e2 = np.linspace(-P1H, P1H, 200001)
K_FULL = float(min(KK(P1H, e1).min(), KK(e2, P2H).min()))
K_CORNER = float(max(KK(P1H, -P2H), KK(P1H, P2H)))
def ray_exit_K(phi_deg):
    # energy at which the ray phi (and its mirror phi + 180) leaves the stored window: exact inverse of the spin/fold axes
    c, s_ = math.cos(math.radians(phi_deg)) / AX, math.sin(math.radians(phi_deg)) / AY
    q2 = (s_ + 5 * c) / 16; q1 = c - q2
    return min(P1H / abs(q1) if q1 else 1e9, P2H / abs(q2) if q2 else 1e9) ** 2
K_EXIT60, K_EXIT120 = ray_exit_K(60), ray_exit_K(120)          # 137.2 J and 164.0 J

# ---------- the stored data ----------
T = np.load(os.path.join(SCR, 'deep', 'eye_t_3000.npy'))      # (2160, 3840) seconds, -1 = not parted within 958 s
p1c = -P1H + (np.arange(NX) + .5) * DP1; p2c = P2H - (np.arange(NY) + .5) * DP2
P1, P2 = np.meshgrid(p1c, p2c)
X = AX * (P1 + P2); Y = AY * (11 * P2 - 5 * P1)
K = X ** 2 + Y ** 2; PHI = np.degrees(np.arctan2(Y, X))
PARTED = (T >= 0) & (T <= W)
Kf, PHf, Tf, PRf = K.ravel(), PHI.ravel(), T.ravel(), PARTED.ravel()
res = dict(watch_s=W, K_full_ring_J=K_FULL, K_window_corner_max_J=K_CORNER, pixels=int(T.size),
           K_ray_plus60_leaves_window_J=K_EXIT60, K_ray_minus60_leaves_window_J=K_EXIT120, K_ray_spin0_leaves_window_J=ray_exit_K(0),
           share_parted_window=float(PRf.mean()))
# check K = X^2 + Y^2 against the energy formula on the grid (both are formulas of the same stored inputs p1, p2)
res['max_abs_K_formula_gap_J'] = float(np.abs(K - KK(P1, P2)).max())
# mirror check: kick -p is the same motion mirrored, so t* should match under a 180 deg turn of the window
Tm = T[::-1, ::-1]; Pm = (Tm >= 0) & (Tm <= W)
res['mirror_parted_status_agree'] = float((PARTED == Pm).mean())
res['mirror_tstar_median_abs_rel_gap_both_parted'] = float(np.median(np.abs(T - Tm)[PARTED & Pm] / T[PARTED & Pm]))

def bar_colormap():
    tt = np.geomspace(ws.T_LO, ws.T_HI, 1024); return tt, ListedColormap(ws.colour(tt, ws.T_HI) / 255)

def watch_colorbar(fig, cax, label):
    tt, cm = bar_colormap()
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=LogNorm(ws.T_LO, ws.T_HI), cmap=cm), cax=cax)
    cb.set_label(label, fontsize=14)
    cb.set_ticks([0.3, 1, 3, 10, 30, W, 300, 958]); cb.set_ticklabels(['0.3', '1', '3', '10', '30', '95.8', '300', '958'])
    cax.axhspan(W, ws.T_HI, color='#0d0f14', alpha=0.72, lw=0)
    cax.axhline(W, color='w', lw=1.5)
    cax.text(0.5, math.sqrt(W * ws.T_HI), 'beyond\nthe\nwatch:\ndrawn\nblack', ha='center', va='center', fontsize=10.5, color='#e6e6e6', transform=cax.get_yaxis_transform())
    return cb

def phi_lines(ax, ymax_text, full=True):
    for v, ls, lab in ((60, '--', '+60°'), (-60, '--', '−60°'), (120, '--', '+120°'), (-120, '--', '−120°'), (90, ':', '+90°'), (-90, ':', '−90°')):
        ax.axvline(v, color='#ffffff', lw=1.3, ls=ls, alpha=0.85)
    if full:
        for v, s in ((60, 'streak\n+60°'), (-60, 'streak\n−60°'), (120, 'mirror\nstreak\n+120°'), (-120, 'mirror\nstreak\n−120°'), (90, 'fold\n+90°'), (-90, 'fold\n−90°'), (0, 'spin\n0°')):
            ax.text(v, ymax_text, s, ha='center', va='bottom', fontsize=11.5, color='#ffffff', clip_on=False)

# ======================= A1: the eye on (phi, log K), coloured by t* =======================
NPH, NK = 3600, 1800
KMIN, KMAX = 0.1, 720.0
phg = -180 + (np.arange(NPH) + .5) / NPH * 360
kg = np.geomspace(KMIN, KMAX, NK + 1); kgc = np.sqrt(kg[:-1] * kg[1:])[::-1]      # row 0 = largest K
PH_, K_ = np.meshgrid(np.radians(phg), kgc)
Xo = np.sqrt(K_) * np.cos(PH_); Yo = np.sqrt(K_) * np.sin(PH_)
s = Xo / AX; r = Yo / AY; q2 = (r + 5 * s) / 16; q1 = s - q2                       # exact inverse of the spin/fold change of axes
ii = np.floor((q1 + P1H) / DP1).astype(int); jj = np.floor((P2H - q2) / DP2).astype(int)
inwin = (ii >= 0) & (ii < NX) & (jj >= 0) & (jj < NY)
img = np.full(K_.shape + (3,), 70.0)                                               # grey = outside the computed window
tsamp = T[np.clip(jj, 0, NY - 1), np.clip(ii, 0, NX - 1)]
img[inwin] = ws.colour(tsamp[inwin], W)
# read-back proof: the colour at a sampled pixel equals colour(stored t*) of the eye pixel it came from
res['A1_readback_identical'] = bool(np.array_equal(img[inwin], ws.colour(T[jj[inwin], ii[inwin]], W)))
res['A1_out_of_window_share'] = float(1 - inwin.mean())

fig = plt.figure(figsize=(24, 13.5), dpi=100)
ax = fig.add_axes([0.06, 0.12, 0.80, 0.71]); cax = fig.add_axes([0.885, 0.12, 0.018, 0.71])
ax.imshow(img.astype(np.uint8), extent=[-180, 180, np.log10(KMIN), np.log10(KMAX)], aspect='auto', interpolation='nearest', origin='upper')
yt = [0.1, 0.3, 1, 3, 10, 30, 100, 300]
ax.set_yticks(np.log10(yt)); ax.set_yticklabels([f'{v:g}' for v in yt])
ax.set_xticks(np.arange(-180, 181, 30)); ax.set_xlim(-180, 180); ax.set_ylim(np.log10(KMIN), np.log10(KMAX))
for kv, lab, c in THR + [(K_FULL, f'largest whole circle inside the window  {K_FULL:.1f} J', '#9aa0ad')]:
    ax.axhline(math.log10(kv), color=c, lw=1.6, ls='-' if kv != K_FULL else '-.')
    ax.text(-178, math.log10(kv) + 0.012, lab, color=c, fontsize=12.5, va='bottom', ha='left',
            bbox=dict(facecolor='#0d0f14', alpha=0.65, lw=0, pad=1.5))
phi_lines(ax, math.log10(KMAX) + 0.02)
ax.set_xlabel('kick direction φ measured from the spin axis in the spin/fold plane (degrees)   ·   φ = atan2(Y, X)')
ax.set_ylabel('kick energy K (J, log scale)')
watch_colorbar(fig, cax, 'parting time t* of the twin (s), fixed Fig. 13 scale; black = not parted by 95.83 s')
fig.text(0.06, 0.955, 'The blue eye unrolled: every kick placed by its energy and its direction', **TITLE)
fig.text(0.06, 0.915, 'Each pixel looks up the nearest stored kick of the 3840 × 2160 eye window (p1 ±14.4, p2 ±8.1 kg m²/s); colour = its stored t* at a 95.83 s watch. '
         'Grey = outside the window.', **NOTE)
fig.text(0.06, 0.010, 'Below about 1 J one stored kick fills many pixels (blocky); above about 100 J one pixel skips stored kicks (nearest sample). Kicks φ and φ+180° are mirror images.\n'
         f'Columns that end at the grey end at the edge of the stored window, not in the data: the ±60° rays leave the window at {K_EXIT60:.0f} J (+60°) and {K_EXIT120:.0f} J (−60°).', va='bottom', **NOTE)
fig.savefig(os.path.join(OUT, 'A1_eye_on_energy_direction.png')); plt.close(fig)

# ======================= A1b: share parted on (phi, log K), bin averages over all stored kicks =======================
NBK, NBP = 220, 360
kb = np.geomspace(KMIN, KMAX, NBK + 1); pb = np.linspace(-180, 180, NBP + 1)
cnt, _, _ = np.histogram2d(Kf, PHf, bins=[kb, pb])
par, _, _ = np.histogram2d(Kf[PRf], PHf[PRf], bins=[kb, pb])
with np.errstate(invalid='ignore', divide='ignore'): sh2 = np.where(cnt >= 20, par / cnt, np.nan)
fig = plt.figure(figsize=(24, 13.5), dpi=100)
ax = fig.add_axes([0.06, 0.09, 0.80, 0.70]); cax = fig.add_axes([0.885, 0.09, 0.018, 0.70])
cm = plt.get_cmap('magma').copy(); cm.set_bad('#3a3a3a')
im = ax.pcolormesh(pb, np.log10(kb), sh2 * 100, cmap=cm, vmin=0, vmax=100, shading='flat')
# expected stored kicks per (1 deg x log bin) cell: area of the cell in (p1, p2) / pixel area; grey below K_GREY (< 20 kicks)
K_GREY = 20 / ((math.log(KMAX / KMIN) / NBK) * (math.pi / math.sqrt(QDET)) / 360 / (DP1 * DP2))
res['A1b_K_below_which_cells_have_lt20_kicks_J'] = K_GREY
yt1b = [3, 5, 10, 20, 30, 50, 100, 200, 300, 500]
ax.set_yticks(np.log10(yt1b)); ax.set_yticklabels([f'{v:g}' for v in yt1b]); ax.set_xticks(np.arange(-180, 181, 30))
ax.set_xlim(-180, 180); ax.set_ylim(np.log10(3.0), np.log10(KMAX))
for kv, lab, c in THR + [(K_FULL, f'largest whole circle inside the window  {K_FULL:.1f} J', '#9aa0ad')]:
    ax.axhline(math.log10(kv), color='#7fd6ff' if kv != K_FULL else '#9aa0ad', lw=1.6, ls='-' if kv != K_FULL else '-.')
    ax.text(-178, math.log10(kv) + 0.012, lab, color='#7fd6ff' if kv != K_FULL else '#cfd3dc', fontsize=12.5, va='bottom', ha='left',
            bbox=dict(facecolor='#0d0f14', alpha=0.65, lw=0, pad=1.5))
phi_lines(ax, math.log10(KMAX) + 0.02)
ax.set_xlabel('kick direction φ from the spin axis (degrees), bins of 1°')
ax.set_ylabel('kick energy K (J, log scale), 220 log bins')
cb = fig.colorbar(im, cax=cax); cb.set_label('share of the stored kicks in the bin whose twin parted within 95.83 s (%)', fontsize=14)
fig.text(0.06, 0.955, 'How much of each energy-direction cell is chaotic within 95.83 s', **TITLE)
fig.text(0.06, 0.915, 'Bin = 1° of direction × 1/220 of the log energy range 0.1–720 J. Each bin averages every stored kick of the eye window that falls in it. '
         f'Grey: fewer than 20 stored kicks (outside the window).\nNo stored kick below 4.24 J parts, so the axis starts at 3 J (below {K_GREY:.1f} J every cell would hold fewer than 20 kicks).'
         f'\nColumns ending at the grey end at the window edge; the ±60° rays leave it at {K_EXIT60:.0f} J (+60°) and {K_EXIT120:.0f} J (−60°).', **NOTE)
fig.savefig(os.path.join(OUT, 'A1b_share_parted_on_energy_direction.png')); plt.close(fig)

# ======================= A2: share parted and median t* against K =======================
NB = 160; kb = np.geomspace(KMIN, KMAX, NB + 1); kc = np.sqrt(kb[:-1] * kb[1:])
idx = np.digitize(Kf, kb) - 1; ok = (idx >= 0) & (idx < NB)
n_all = np.bincount(idx[ok], minlength=NB).astype(float)
cov = n_all * DP1 * DP2 / (math.pi * np.diff(kb) / math.sqrt(QDET))                # share of the annulus inside the window
def share_within(tw):
    m = ok & (Tf >= 0) & (Tf <= tw); return np.bincount(idx[m], minlength=NB) / np.maximum(n_all, 1)
sh = {tw: share_within(tw) for tw in (3.0, 10.0, 30.0, W)}
med = np.full(NB, np.nan); q10 = med.copy(); q90 = med.copy(); q25 = med.copy(); q75 = med.copy()
order = np.argsort(idx[ok & PRf], kind='stable'); ti = Tf[ok & PRf][order]; bi = idx[ok & PRf][order]
starts = np.searchsorted(bi, np.arange(NB)); ends = np.searchsorted(bi, np.arange(NB), 'right')
for b in range(NB):
    v = ti[starts[b]:ends[b]]
    if v.size >= 20: q10[b], q25[b], med[b], q75[b], q90[b] = np.percentile(v, [10, 25, 50, 75, 90])
good = n_all >= 50
# onset numbers
def first_K(share, level):
    g = np.where(good & (share >= level))[0]; return float(kc[g[0]]) if g.size else None
res['A2'] = dict(bins=NB, rule='160 log bins of K from 0.1 to 720 J; share = parted stored kicks / stored kicks in the bin; bins with < 50 kicks dropped',
                 onset_K_share_ge_1pct=first_K(sh[W], 0.01), onset_K_share_ge_10pct=first_K(sh[W], 0.10),
                 onset_K_share_ge_50pct=first_K(sh[W], 0.50), onset_K_share_ge_90pct=first_K(sh[W], 0.90),
                 onset_K_1pct_by_watch={f'{tw:.2f}': first_K(sh[tw], 0.01) for tw in sh})
mp = PRf & (Kf > 0)
res['A2']['lowest_K_parted_kick_J'] = float(Kf[mp].min())
lp = np.argsort(Kf[mp])[:10]
res['A2']['ten_lowest_parted'] = [dict(K=round(float(Kf[mp][k]), 3), phi=round(float(PHf[mp][k]), 1), t=round(float(Tf[mp][k]), 2)) for k in lp]
res['A2']['peak_share'] = float(np.nanmax(np.where(good, sh[W], np.nan))); res['A2']['K_at_peak_share'] = float(kc[np.nanargmax(np.where(good, sh[W], np.nan))])
res['A2']['share_by_band_full_rings'] = {}
for lo, hi in ((0, K_LO2), (K_LO2, K_UP), (K_UP, K_BOTH), (K_BOTH, K_FULL)):
    m = (Kf >= lo) & (Kf < hi); res['A2']['share_by_band_full_rings'][f'{lo:g}-{hi:.1f} J'] = dict(kicks=int(m.sum()), share=float(PRf[m].mean()),
        median_t=float(np.median(Tf[m & PRf])) if (m & PRf).any() else None)

fig = plt.figure(figsize=(22, 15), dpi=100)
a1 = fig.add_axes([0.075, 0.50, 0.80, 0.37]); a2 = fig.add_axes([0.075, 0.08, 0.80, 0.37], sharex=a1)
for tw, c, lw, lab in ((3.0, '#3d5a99', 1.4, 'within 3 s'), (10.0, '#4f86c6', 1.6, 'within 10 s'), (30.0, '#7ab8e6', 1.8, 'within 30 s'),
                       (W, '#ffffff', 3.0, 'within 95.83 s (the watch of this set)')):
    a1.plot(kc[good], 100 * sh[tw][good], color=c, lw=lw, label=lab)
a1.set_xscale('log'); a1.set_ylim(-2, 102); a1.set_ylabel('share of kicks whose twin\nhas parted (%)'); a1.grid(True, which='both', alpha=0.5)
part = good & (cov < 0.995)
if part.any(): a1.axvspan(K_FULL, KMAX, color='#555b68', alpha=0.25, lw=0)
a1.text(math.sqrt(K_FULL * KMAX), 58, f'above {K_FULL:.1f} J the\nwindow holds only\npart of each circle;\nthe +60° and −60°\nrays leave it at\n{K_EXIT60:.0f} J and {K_EXIT120:.0f} J', ha='center', va='center', fontsize=12.5, color='#cfd3dc')
for a_ in (a1, a2):
    for kx in (K_EXIT60, K_EXIT120): a_.axvline(kx, color='#00e5ff', lw=1.2, ls=':')
a1.text(K_EXIT60 * 0.97, 96, '+60° leaves', color='#00e5ff', fontsize=11.5, ha='right', va='top', rotation=90)
a1.text(K_EXIT120 * 1.03, 96, '−60° leaves', color='#00e5ff', fontsize=11.5, ha='left', va='top', rotation=90)
a2.fill_between(kc, q10, q90, color='#7ab8e6', alpha=0.22, lw=0, label='10–90 % of parted kicks')
a2.fill_between(kc, q25, q75, color='#7ab8e6', alpha=0.45, lw=0, label='25–75 %')
a2.plot(kc, med, color='#ffffff', lw=2.6, label='median t* of parted kicks')
a2.set_yscale('log'); a2.set_xscale('log'); a2.set_ylim(0.3, 120); a2.minorticks_off(); a2.axhline(W, color='#ffcf5c', lw=1.2, ls='--')
a2.text(0.12, W * 0.83, 'watch 95.83 s', color='#ffcf5c', fontsize=12.5)
a2.set_ylabel('parting time t* (s, log)'); a2.set_xlabel('kick energy K (J, log scale)'); a2.grid(True, which='both', alpha=0.5)
for a in (a1, a2):
    for kv, lab, c in THR: a.axvline(kv, color=c, lw=1.8)
    a.axvline(K_FULL, color='#9aa0ad', lw=1.4, ls='-.')
for kv, lab, c in THR + [(K_FULL, f'{K_FULL:.1f} J  largest whole circle in the window', '#cfd3dc')]:
    a2.text(kv * 0.975, 0.34, lab.split('  ')[1] + '  (' + lab.split('  ')[0] + ')' if kv != K_FULL else lab, color=c, fontsize=11.5, ha='right', va='bottom', rotation=90,
            bbox=dict(facecolor='#14171f', alpha=0.8, lw=0, pad=1))
a1.legend(loc='center left', bbox_to_anchor=(0.0, 0.62), frameon=False); a2.legend(loc='lower left', frameon=False)
a1.set_xlim(1.0, KMAX); plt.setp(a1.get_xticklabels(), visible=False)
xt2 = [1, 2, 3, 5, 10, 20, 30, 50, 100, 200, 300, 500]; a2.set_xticks(xt2); a2.set_xticklabels([f'{v:g}' for v in xt2])
a2.set_yticks([0.3, 1, 3, 10, 30, 95.83]); a2.set_yticklabels(['0.3', '1', '3', '10', '30', '95.83'])
a1.text(1.08, 22, f'no stored kick below {res["A2"]["lowest_K_parted_kick_J"]:.2f} J parts within 95.83 s\n(0 % from 0.1 J up to there; axis starts at 1 J)', color='#b8bcc8', fontsize=12.5)
fig.text(0.075, 0.955, 'Where chaos begins in energy: share parted and how fast', **TITLE)
fig.text(0.075, 0.91, 'Every stored kick of the eye window, grouped into 160 log bins of K. Top: share whose twin (θ1 + 10⁻⁴ rad) has reached a 4-D gap of 0.1 by each time.\n'
         'Bottom: spread of t* among the kicks that parted by 95.83 s (bins with at least 20 of them). Above 77.8 J only the directions inside the window are counted.', **NOTE)
fig.savefig(os.path.join(OUT, 'A2_share_and_tstar_vs_energy.png')); plt.close(fig)

# ======================= A3: share parted against direction, four energy bands =======================
BANDS = [(0.0, K_LO2, 'below 9.8 J  (neither rod can go over the top)', '#5fa8ff'), (K_LO2, K_UP, '9.8–29.4 J  (only the lower rod can)', '#ffb86b'),
         (K_UP, K_BOTH, '29.4–39.2 J  (either rod, not both at once)', '#ff7aa8'), (K_BOTH, K_FULL, f'39.2–{K_FULL:.1f} J  (both rods at once)', '#e7e7e7')]
pb = np.linspace(-180, 180, 181); pc = (pb[:-1] + pb[1:]) / 2                     # 2 degree bins
res['A3'] = dict(bins_deg=2, bands={})
fig = plt.figure(figsize=(22, 15), dpi=100)
axs = [fig.add_axes([0.075, 0.075 + k * 0.2, 0.83, 0.175]) for k in range(4)][::-1]
for a, (lo, hi, lab, c) in zip(axs, BANDS):
    m = (Kf >= lo) & (Kf < hi)
    n, _ = np.histogram(PHf[m], pb); npar, _ = np.histogram(PHf[m & PRf], pb); shp = npar / np.maximum(n, 1)
    a.fill_between(pc, 0, 100 * shp, step='mid', color=c, alpha=0.35, lw=0); a.step(pc, 100 * shp, where='mid', color=c, lw=2)
    mean = PRf[m].mean(); a.axhline(100 * mean, color=c, lw=1, ls=':')
    top = max(100 * shp.max() * 1.18, 1.0); a.set_ylim(0, top); a.set_xlim(-180, 180); a.set_xticks(np.arange(-180, 181, 30))
    a.grid(True, alpha=0.5); a.set_ylabel('parted (%)')
    a.text(-178, top * 0.97, lab + f'  ·  {int(m.sum()):,} kicks  ·  band mean {100*mean:.1f} % (dotted)', color=c, fontsize=14, va='top', ha='left', bbox=dict(facecolor='#14171f', alpha=0.8, lw=0))
    phi_lines(a, top * 1.01, full=(a is axs[0]))
    # peaks: fold phi -> phi mod 180 (mirror symmetry) and find the two maxima in (0, 90) and (90, 180)
    pf = np.mod(PHf[m], 180); nf, _ = np.histogram(pf, np.arange(0, 181, 1)); nfp, _ = np.histogram(pf[PRf[m]], np.arange(0, 181, 1))
    sf = nfp / np.maximum(nf, 1); sm = np.convolve(np.r_[sf[-2:], sf, sf[:2]], np.ones(5) / 5, 'valid')
    pk1 = int(np.argmax(sm[:90])) + 0.5; pk2 = int(np.argmax(sm[90:])) + 90.5
    res['A3']['bands'][lab.split('  ')[0]] = dict(kicks=int(m.sum()), mean_share=float(mean), max_share_2deg=float(shp.max()),
        phi_of_max_2deg=float(pc[np.argmax(shp)]), folded_peak_0_90=pk1, folded_peak_90_180=pk2,
        folded_peak_share_0_90=float(sm[int(pk1)]), folded_peak_share_90_180=float(sm[int(pk2)]), folded_median_share=float(np.median(sm)))
    if a is axs[-1]: a.set_xlabel('kick direction φ from the spin axis (degrees), 2° bins')
    else: plt.setp(a.get_xticklabels(), visible=False)
fig.text(0.075, 0.96, 'Which directions part first: share parted within 95.83 s, by direction, in four energy bands', **TITLE)
fig.text(0.075, 0.915, f'Bands cut at the over-the-top energies of the rods. The top band stops at {K_FULL:.1f} J, the largest energy whose whole circle of directions lies in the eye window,\n'
         'so every direction is counted equally. The top panel (below 9.8 J) has its own, smaller y-scale; the other three share one scale up to 100 %.', **NOTE)
fig.savefig(os.path.join(OUT, 'A3_share_vs_direction_by_band.png')); plt.close(fig)

# ======================= A4: where the streaks sit, energy by energy =======================
NB4 = 40; kb4 = np.geomspace(3.0, K_FULL, NB4 + 1); kc4 = np.sqrt(kb4[:-1] * kb4[1:])
fb = np.arange(0, 180.5, 1.0); fc = (fb[:-1] + fb[1:]) / 2
pfold = np.mod(PHf, 180); i4 = np.digitize(Kf, kb4) - 1
S4 = np.full((NB4, 180), np.nan); peaks = []
for b in range(NB4):
    m = i4 == b
    n, _ = np.histogram(pfold[m], fb); npar, _ = np.histogram(pfold[m & PRf], fb)
    S4[b] = npar / np.maximum(n, 1)
    sm = np.convolve(np.r_[S4[b][-2:], S4[b], S4[b][:2]], np.ones(5) / 5, 'valid')
    row = dict(K=float(kc4[b]), share=float(PRf[m].mean()))
    for name, sl in (('a', slice(0, 90)), ('b', slice(90, 180))):
        seg = sm[sl]; j = int(np.argmax(seg)); pk = fc[sl][j]; base = float(np.median(sm))
        half = base + 0.5 * (seg[j] - base); w = np.where(seg >= half)[0]
        row[name] = dict(phi=float(pk), peak=float(seg[j]), base=base, lo=float(fc[sl][w.min()]), hi=float(fc[sl][w.max()]),
                         centroid=float(np.sum(fc[sl] * np.clip(seg - base, 0, None)) / max(np.sum(np.clip(seg - base, 0, None)), 1e-12)))
    peaks.append(row)
res['A4'] = dict(rule='K bins: 40 log bins 3 J .. K_full; directions folded to 0..180 deg (mirror symmetry); 1-deg bins smoothed over 5 deg; '
                 'peak = smoothed maximum in (0,90) and (90,180); centroid = share-above-median weighted mean direction',
                 rows=[dict(K=round(r['K'], 2), share=round(r['share'], 4), peak_a=r['a']['phi'], peak_b=r['b']['phi'], centroid_a=round(r['a']['centroid'], 1),
                            centroid_b=round(r['b']['centroid'], 1), contrast_a=round(r['a']['peak'] - r['a']['base'], 4), contrast_b=round(r['b']['peak'] - r['b']['base'], 4)) for r in peaks])

fig = plt.figure(figsize=(22, 13), dpi=100)
a = fig.add_axes([0.07, 0.09, 0.53, 0.76]); cax = fig.add_axes([0.605, 0.09, 0.013, 0.76]); b2 = fig.add_axes([0.725, 0.09, 0.255, 0.76], sharey=a)
im = a.pcolormesh(fb, np.log10(kb4), 100 * S4, cmap='magma', vmin=0, vmax=100, shading='flat')
for v, ls, lab in ((60, '--', 'streak 60°'), (120, '--', 'mirror of −60°: 120°'), (90, ':', 'fold 90°')):
    a.axvline(v, color='w', lw=1.4, ls=ls); a.text(v, math.log10(K_FULL) + 0.01, lab, color='w', fontsize=12, ha='center', va='bottom')
# fingers below 9.8 J: contiguous runs of the 5-deg running-mean share >= 20 %, drawn as segments with their share-weighted centre
def fingers(row, level=0.20):
    sm = np.convolve(np.r_[row[-2:], row, row[:2]], np.ones(5) / 5, 'valid'); on = sm >= level; out = []; k = 0
    while k < 180:
        if on[k]:
            e = k
            while e + 1 < 180 and on[e + 1]: e += 1
            w = row[k:e + 1]; out.append(dict(lo=float(fb[k]), hi=float(fb[e + 1]), centre=round(float(np.sum(fc[k:e + 1] * w) / max(w.sum(), 1e-12)), 1),
                                              peak=round(float(sm[k:e + 1].max()), 3)))
            k = e + 1
        else: k += 1
    return out
res['A4']['fingers_below_9p8J'] = []
for b in range(NB4):
    if kb4[b + 1] > K_LO2: break
    fl = fingers(S4[b]); res['A4']['fingers_below_9p8J'].append(dict(K=round(float(kc4[b]), 2), fingers=fl))
    for f in fl:
        y = math.log10(kc4[b]); a.plot([f['lo'], f['hi']], [y, y], color='#00e5ff', lw=1.6); a.plot(f['centre'], y, 'o', ms=6, mfc='#00e5ff', mec='k')
a.plot([], [], 'o-', color='#00e5ff', mfc='#00e5ff', mec='k', label='below 9.8 J: chaotic finger (5° mean share ≥ 20 %), extent and centre')
# the folded directions that hold no parted kick at all below 9.8 J
mlow = Kf < K_LO2; nlo, _ = np.histogram(pfold[mlow], fb); klo, _ = np.histogram(pfold[mlow & PRf], fb); slo = klo / np.maximum(nlo, 1)
res['A4']['share_below_9p8J_folded_1deg'] = [round(float(v), 4) for v in slo]
z = np.where(slo == 0)[0]; runs0 = []
for k in z:
    if runs0 and k == runs0[-1][1]: runs0[-1][1] = k + 1
    else: runs0.append([k, k + 1])
res['A4']['zero_share_runs_below_9p8J_deg'] = [(float(fb[x]), float(fb[y])) for x, y in runs0 if y - x >= 3]
gap = [r for r in res['A4']['zero_share_runs_below_9p8J_deg'] if r[0] <= 60 <= r[1] or abs(r[1] - 60) < 4 or abs(r[0] - 60) < 4]
res['A4']['share_58_62_below_9p8J'] = float(klo[58:62].sum() / nlo[58:62].sum())
if gap:
    g0, g1 = gap[0]; a.annotate(f'no kick below 9.8 J\nparts in {g0:.0f}–{g1:.0f}°', xy=((g0 + g1) / 2, math.log10(6.0)), xytext=((g0 + g1) / 2 - 22, math.log10(3.6)),
                                color='#ffffff', fontsize=12.5, ha='center', arrowprops=dict(arrowstyle='->', color='w'), bbox=dict(facecolor='#0d0f14', alpha=0.8, lw=0))
for kv, lab, c in THR: a.axhline(math.log10(kv), color=c, lw=1.6); a.text(2, math.log10(kv) + 0.008, lab, color=c, fontsize=12, va='bottom',
                                                                         bbox=dict(facecolor='#0d0f14', alpha=0.65, lw=0, pad=1.2))
kt = [3, 5, 7, 10, 15, 20, 30, 50, 70]; a.set_yticks(np.log10(kt)); a.set_yticklabels([f'{v:g}' for v in kt]); a.set_xticks(np.arange(0, 181, 30))
a.set_xlim(0, 180); a.set_ylim(math.log10(3.0), math.log10(K_FULL))
a.set_xlabel('direction folded by the mirror symmetry, φ mod 180° (degrees)'); a.set_ylabel('kick energy K (J, log scale)')
a.legend(loc='lower right', frameon=True, facecolor='#0d0f14', edgecolor='#6b7080')
cb = fig.colorbar(im, cax=cax); cb.set_label('share parted within 95.83 s (%)', fontsize=14)
b2.plot([100 * r['share'] for r in peaks], [math.log10(r['K']) for r in peaks], color='w', lw=2.4, label='all directions')
b2.plot([100 * r['a']['peak'] for r in peaks], [math.log10(r['K']) for r in peaks], color='#00e5ff', lw=1.8, label='best 5° of 0–90°')
b2.plot([100 * r['b']['peak'] for r in peaks], [math.log10(r['K']) for r in peaks], color='#7CFC00', lw=1.8, ls='--', label='best 5° of 90–180°')
for kv, lab, c in THR: b2.axhline(math.log10(kv), color=c, lw=1.6)
b2.set_xlabel('share parted within 95.83 s (%)'); b2.set_xlim(0, 100); b2.grid(True, alpha=0.5); b2.tick_params(labelleft=True); b2.set_ylabel('kick energy K (J, log scale)')
b2.legend(loc='lower right', frameon=True, facecolor='#0d0f14', edgecolor='#6b7080')
fig.text(0.07, 0.95, 'Where the first chaos appears: direction against energy from 3 to 77.8 J', **TITLE)
fig.text(0.07, 0.895, f'Left: share parted in 1° × (1/40 of log 3–{K_FULL:.1f} J) cells, directions φ and φ+180° pooled (whole circles only). Segments, below 9.8 J: each run of\n'
         'directions whose 5° running-mean share is at least 20 %, with its share-weighted centre. Right: share in the whole shell and in its best 5° in 0–90° and 90–180°.', **NOTE)
fig.savefig(os.path.join(OUT, 'A4_streak_direction_vs_energy.png')); plt.close(fig)

# ======================= A5: the window as stored, with the energy circles and direction rays drawn on it =======================
sub = T[::2, ::2]; rgb = ws.colour(sub, W).astype(np.uint8)
fig = plt.figure(figsize=(24, 14.6), dpi=100)
a = fig.add_axes([0.06, 0.08, 0.80, 0.80]); cax = fig.add_axes([0.885, 0.08, 0.018, 0.80])
a.imshow(rgb, extent=[-P1H, P1H, -P2H, P2H], origin='upper', interpolation='nearest', aspect='equal')
th = np.linspace(0, 2 * np.pi, 2000)
KLOW = res['A2']['lowest_K_parted_kick_J']
for kv, lab, c in [(KLOW, 'lowest', '#b48cff')] + THR + [(K_FULL, f'{K_FULL:.1f} J', '#9aa0ad')]:
    Xc, Yc = np.sqrt(kv) * np.cos(th), np.sqrt(kv) * np.sin(th); s_ = Xc / AX; r_ = Yc / AY; q2_ = (r_ + 5 * s_) / 16; q1_ = s_ - q2_
    a.plot(q1_, q2_, color=c, lw=2.0, ls='-' if kv not in (K_FULL, KLOW) else ('-.' if kv == K_FULL else '--'))
    j = np.argmax(q2_) if kv != KLOW else np.argmin(q2_)
    a.text(q1_[j], q2_[j] + (0.12 if kv != KLOW else -0.15), f'K = {kv:.1f} J' if kv == K_FULL else (f'K = {kv:.2f} J: no kick inside parts' if kv == KLOW else f'K = {kv:g} J'), va='bottom' if kv != KLOW else 'top', color=c, fontsize=12.5, ha='center',
                               bbox=dict(facecolor='#0d0f14', alpha=0.6, lw=0, pad=1.2))
for ang, ls, lab, c in ((0, '-', 'spin 0°', '#ffffff'), (60, '--', 'streak +60°', '#00e5ff'), (-60, '--', 'streak −60°', '#00e5ff'),
                        (90, ':', 'fold +90°', '#ffffff')):
    for sgn in (1, -1):
        rr = np.linspace(0, 40, 400); Xc = sgn * rr * math.cos(math.radians(ang)); Yc = sgn * rr * math.sin(math.radians(ang))
        s_ = Xc / AX; r_ = Yc / AY; q2_ = (r_ + 5 * s_) / 16; q1_ = s_ - q2_
        k = (np.abs(q1_) < P1H) & (np.abs(q2_) < P2H); a.plot(q1_[k], q2_[k], color=c, lw=1.5, ls=ls, alpha=0.9)
        if sgn == 1:
            e = np.where(k)[0][-1]; a.text(q1_[e], q2_[e], lab, color=c, fontsize=12.5, ha='center', va='center', bbox=dict(facecolor='#0d0f14', alpha=0.75, lw=0, pad=1.5))
a.set_xlim(-P1H, P1H); a.set_ylim(-P2H, P2H)
a.set_xlabel('p1, momentum given to the upper rod (kg m²/s)'); a.set_ylabel('p2, momentum given to the lower rod (kg m²/s)')
watch_colorbar(fig, cax, 'parting time t* (s), fixed Fig. 13 scale; black = not parted by 95.83 s')
fig.text(0.06, 0.96, 'The eye as stored, with energy circles and directions drawn on it', **TITLE)
fig.text(0.06, 0.92, 'Every second stored kick in each direction (1920 × 1080 of 3840 × 2160). The energy circles of the spin/fold plane are tilted ellipses here;\n'
         'the rays are the directions φ used in A1–A4 and A7. Each ray continues through the centre to φ + 180° (the mirror kick).', **NOTE)
fig.savefig(os.path.join(OUT, 'A5_eye_with_energy_circles_and_rays.png')); plt.close(fig)

# ======================= A6: how long the kicks of each band hold together =======================
tt = np.geomspace(0.3, W, 400)
fig = plt.figure(figsize=(20, 12), dpi=100); a = fig.add_axes([0.08, 0.10, 0.58, 0.76])
res['A6'] = {}
for lo, hi, lab, c in BANDS:
    m = (Kf >= lo) & (Kf < hi); ts = np.sort(Tf[m & (Tf >= 0)]); n = m.sum()
    surv = 1 - np.searchsorted(ts, tt, 'right') / n
    a.plot(tt, 100 * surv, color=c, lw=2.6, label=lab)
    off = {0.0: 4.5, K_LO2: -2.2, K_UP: 1.6, K_BOTH: 2.0}[lo]
    a.text(W * 0.96, 100 * surv[-1] + off, f'{100 * surv[-1]:.1f} % at 95.83 s', color=c, fontsize=13, ha='right', va='bottom' if off > 0 else 'top')
    res['A6'][lab.split('  ')[0]] = {f'{x:g}s': float(1 - np.searchsorted(ts, x, 'right') / n) for x in (1, 3, 10, 30, W)}
a.set_xscale('log'); a.set_ylim(0, 101); a.set_xlim(0.3, W); a.grid(True, which='both', alpha=0.5)
a.set_xticks([0.3, 1, 3, 10, 30, W]); a.set_xticklabels(['0.3', '1', '3', '10', '30', '95.83'])
a.set_xlabel('time since the kick t (s, log scale)'); a.set_ylabel('share of kicks whose twin has NOT yet parted (%)')
a.legend(loc='upper left', bbox_to_anchor=(1.02, 1.0), frameon=False, title='energy band', title_fontsize=14)
a.text(1.02, 0.45, 'A kick drops out of its curve at its stored t*,\nthe first time the twin started 10⁻⁴ rad\naway reaches a 4-D gap of 0.1.\n\n'
       f'Top band stops at {K_FULL:.1f} J (whole\ncircles only).\n\nThe end of each curve at 95.83 s is\nthe share still not parted at the watch.',
       transform=a.transAxes, fontsize=13, color='#b8bcc8', va='top')
fig.text(0.08, 0.94, 'How long the twins stay together, energy band by energy band', **TITLE)
fig.text(0.08, 0.905, 'Survival curves from the stored t* of every kick of the eye window in each band (no integration here).', **NOTE)
fig.savefig(os.path.join(OUT, 'A6_survival_by_energy_band.png')); plt.close(fig)

# ======================= A7: the two streaks at high energy, measured against 60 degrees =======================
# Above K_full the window holds only part of each circle; here every direction bin uses only the stored kicks it has (>= 150), gaps grey.
NB7 = 40; kb7 = np.geomspace(30.0, 300.0, NB7 + 1); kc7 = np.sqrt(kb7[:-1] * kb7[1:])
fb7 = np.arange(30, 150.25, 0.5); fc7 = (fb7[:-1] + fb7[1:]) / 2
i7 = np.digitize(Kf, kb7) - 1; sel7 = (i7 >= 0) & (i7 < NB7) & (pfold >= 30) & (pfold < 150)
n7, _, _ = np.histogram2d(i7[sel7], pfold[sel7], bins=[np.arange(NB7 + 1) - .5, fb7])
k7, _, _ = np.histogram2d(i7[sel7 & PRf], pfold[sel7 & PRf], bins=[np.arange(NB7 + 1) - .5, fb7])
with np.errstate(invalid='ignore', divide='ignore'): S7 = np.where(n7 >= 150, k7 / n7, np.nan)
def runs(row):
    # contiguous runs of directions where the share (3-bin running mean) is >= 50 %, inside covered bins only
    sm = np.convolve(np.nan_to_num(row, nan=-1), np.ones(3) / 3, 'same'); sm[np.isnan(row)] = np.nan
    on = np.nan_to_num(sm, nan=-1) >= 0.5; out = []; k = 0
    while k < len(on):
        if on[k]:
            e = k
            while e + 1 < len(on) and on[e + 1]: e += 1
            w = row[k:e + 1]; f = fc7[k:e + 1]
            # closed = the two raw bins beyond each end are covered (>= 150 kicks): a run that touches the window edge is cut by it, not by the data
            # runs that reach the ends of the 30-150 deg range are wide chaotic regions cut by the plot range: skipped
            if k == 0 or e == len(on) - 1: k = e + 1; continue
            closed = not np.isnan(row[max(k - 2, 0):k]).any() and not np.isnan(row[e + 1:e + 3]).any()
            out.append(dict(lo=float(f[0] - .25), hi=float(f[-1] + .25), centre=float(np.nansum(f * w) / np.nansum(w)), closed=bool(closed)))
            k = e + 1
        else: k += 1
    return out
def dark_wedge(row):
    # the regular (share < 50 %) run of directions that contains the fold, 90 deg
    sm = np.convolve(np.nan_to_num(row, nan=1), np.ones(3) / 3, 'same'); c = int(np.argmin(np.abs(fc7 - 90)))
    if sm[c] >= 0.5 or np.isnan(row[c]): return None
    a = c
    while a > 0 and sm[a - 1] < 0.5 and not np.isnan(row[a - 1]): a -= 1
    b = c
    while b < len(sm) - 1 and sm[b + 1] < 0.5 and not np.isnan(row[b + 1]): b += 1
    return dict(lo=float(fc7[a] - .25), hi=float(fc7[b] + .25), closed=bool(a > 0 and b < len(sm) - 1 and not np.isnan(row[a - 1]) and not np.isnan(row[b + 1])))
rows7 = [dict(K=float(kc7[b]), runs=runs(S7[b]), wedge=dark_wedge(S7[b])) for b in range(NB7)]
def nearest(rr, ref, tol=10.0):
    # the closed column whose centre lies within tol degrees of ref (the streak direction), else None
    c = [x for x in rr['runs'] if x['closed'] and abs(x['centre'] - ref) <= tol]
    return min(c, key=lambda x: abs(x['centre'] - ref)) if c else None
def cut(rr, ref):
    # a column cut by the window edge that overlaps the span where the streak sits when measured whole (59-67 deg, or 113-121 deg)
    lo, hi = (59, 67) if ref == 60 else (113, 121)
    return any((not x['closed']) and x['hi'] >= lo and x['lo'] <= hi for x in rr['runs'])
def summ(ref, klo, khi):
    c = [nearest(r, ref) for r in rows7 if klo <= r['K'] < khi]; c = [x for x in c if x]
    if not c: return None
    cen = np.array([x['centre'] for x in c]); wid = np.array([x['hi'] - x['lo'] for x in c])
    ks = [r['K'] for r in rows7 if klo <= r['K'] < khi and nearest(r, ref)]
    return dict(shells=len(c), K_first=float(min(ks)), K_last=float(max(ks)), centre_mean=float(cen.mean()), centre_min=float(cen.min()), centre_max=float(cen.max()),
                width_mean=float(wid.mean()), width_min=float(wid.min()), width_max=float(wid.max()),
                lo_min=float(min(x['lo'] for x in c)), lo_max=float(max(x['lo'] for x in c)), hi_min=float(min(x['hi'] for x in c)), hi_max=float(max(x['hi'] for x in c)),
                runs_containing_ref=int(sum(x['lo'] <= ref <= x['hi'] for x in c)))
wl = [r['wedge'] for r in rows7 if r['wedge'] and r['wedge']['closed'] and r['K'] < K_FULL]
res['A7'] = dict(rule='K: 40 log bins 30..300 J; folded direction phi mod 180 in 0.5 deg bins; share over the stored kicks of each bin (>= 150 kicks, else gap); '
                 'chaotic column = contiguous run where the 3-bin running mean share >= 50 %, not reaching the ends of the 30-150 deg range; counted only when the two bins beyond each end are covered (not cut by the window edge); '
                 'streak column = closed column with centre within 10 deg of 60 (or of 120 = the -60 deg streak folded); centre = share-weighted mean; '
                 'regular fold wedge = the run with share < 50 % that contains 90 deg',
                 streak60_K78_to_300=summ(60, K_FULL, 300),
                 streak60_K97_to_137=summ(60, 97, K_EXIT60), streak120_K97_to_164=summ(120, 97, K_EXIT120),
                 streak60_cut_by_window_K=[round(r['K'], 1) for r in rows7 if cut(r, 60)], streak120_cut_by_window_K=[round(r['K'], 1) for r in rows7 if cut(r, 120)],
                 max_share_cell_above_K_EXIT120=float(np.nanmax(S7[kc7 > K_EXIT120])),
                 share_all_kicks_above_180J=float(PRf[Kf >= 180].mean()),
                 fold_wedge_K30_to_78=dict(shells=len(wl), lo_mean=float(np.mean([w['lo'] for w in wl])), lo_min=float(np.min([w['lo'] for w in wl])), lo_max=float(np.max([w['lo'] for w in wl])),
                                         hi_mean=float(np.mean([w['hi'] for w in wl])), hi_min=float(np.min([w['hi'] for w in wl])), hi_max=float(np.max([w['hi'] for w in wl]))) if wl else None,
                 rows=[dict(K=round(r['K'], 1), runs=[dict(lo=x['lo'], hi=x['hi'], centre=round(x['centre'], 2), closed=x['closed']) for x in r['runs']], wedge=r['wedge']) for r in rows7])

fig = plt.figure(figsize=(24, 13.5), dpi=100)
a = fig.add_axes([0.06, 0.22, 0.50, 0.63]); cax = fig.add_axes([0.565, 0.22, 0.012, 0.63])
cm = plt.get_cmap('magma').copy(); cm.set_bad('#3a3a3a')
im = a.pcolormesh(fb7, np.log10(kb7), 100 * S7, cmap=cm, vmin=0, vmax=100, shading='flat')
first = True
for r in rows7:
    y = math.log10(r['K'])
    for x in r['runs']:
        c = '#00e5ff' if abs(x['centre'] - 60) <= 10 else ('#7CFC00' if abs(x['centre'] - 120) <= 10 else '#ffffff')
        if not x['closed']:
            a.plot([x['lo'], x['hi']], [y, y], color='#9aa0ad', lw=1.0, ls=(0, (2, 2))); a.plot(x['centre'], y, 'o', ms=5, mfc='none', mec='#cfd3dc'); continue
        a.plot([x['lo'], x['hi']], [y, y], color=c, lw=1.2); a.plot(x['centre'], y, 'o', ms=5, mfc=c, mec='k')
    if r['wedge'] and r['wedge']['closed']:
        a.plot([r['wedge']['lo'], r['wedge']['hi']], [y, y], 'x', color='#ff5c5c', ms=7, mew=2)
a.plot([], [], 'o-', color='#00e5ff', mfc='#00e5ff', mec='k', label='+60° streak: chaotic column (share ≥ 50 %) centred within 10° of 60°, extent and share-weighted centre')
a.plot([], [], 'o-', color='#7CFC00', mfc='#7CFC00', mec='k', label='−60° streak: chaotic column centred within 10° of 120° (= −60° + 180°)')
a.plot([], [], 'o-', color='#ffffff', mfc='#ffffff', mec='k', label='other chaotic column (not near either streak)')
a.plot([], [], 'o', color='#9aa0ad', ls=(0, (2, 2)), mfc='none', mec='#cfd3dc', label='column touching the window edge (cut by the window, not measured)')
a.plot([], [], 'x', color='#ff5c5c', ms=7, mew=2, label='edges of the regular wedge around the fold (share < 50 %)')
for v, ls, lab in ((60, '--', '60°'), (120, '--', '120° = −60° + 180°'), (90, ':', 'fold 90°')):
    a.axvline(v, color='w', lw=1.4, ls=ls); a.text(v, math.log10(300) + 0.008, lab, color='w', fontsize=12.5, ha='center', va='bottom')
for kv, lab, c in THR[1:] + [(K_FULL, f'{K_FULL:.1f} J: above it, part of each circle lies outside the window', '#cfd3dc'),
                             (K_EXIT60, f'{K_EXIT60:.0f} J: the +60° ray leaves the window', '#00e5ff'), (K_EXIT120, f'{K_EXIT120:.0f} J: the −60° ray leaves the window', '#7CFC00')]:
    a.axhline(math.log10(kv), color=c, lw=1.6 if kv < K_EXIT60 else 1.2, ls='-' if kv < K_FULL else ('-.' if kv == K_FULL else ':'))
    a.text(31 if kv < K_EXIT60 else 31, math.log10(kv) + 0.006, lab, color=c, fontsize=12, va='bottom', bbox=dict(facecolor='#0d0f14', alpha=0.7, lw=0, pad=1.2))
kt = [30, 40, 50, 70, 100, 150, 200, 300]; a.set_yticks(np.log10(kt)); a.set_yticklabels([f'{v:g}' for v in kt])
a.set_xticks(np.arange(30, 151, 15)); a.set_xlim(30, 150); a.set_ylim(math.log10(30), math.log10(300))
a.set_xlabel('direction folded by the mirror symmetry, φ mod 180° (degrees), 0.5° bins'); a.set_ylabel('kick energy K (J, log scale)')
a.legend(loc='upper left', bbox_to_anchor=(0.0, -0.075), frameon=False, ncol=1, fontsize=12)
cb = fig.colorbar(im, cax=cax); cb.set_label('share parted within 95.83 s (%)', fontsize=14)
b2 = fig.add_axes([0.665, 0.22, 0.315, 0.63])
for (lo, hi), c in zip(((100, K_EXIT60), (K_EXIT60, K_EXIT120), (K_EXIT120, 300)), ('#ffb86b', '#ff7aa8', '#e7e7e7')):
    m = (Kf >= lo) & (Kf < hi) & (pfold >= 30) & (pfold < 150)
    n, _ = np.histogram(pfold[m], fb7); k, _ = np.histogram(pfold[m & PRf], fb7)
    with np.errstate(invalid='ignore', divide='ignore'): sp = np.where(n >= 150, k / n, np.nan)
    b2.plot(fc7, 100 * sp, color=c, lw=1.8, label=f'{lo:.0f}–{hi:.0f} J')
for v, ls in ((60, '--'), (120, '--'), (90, ':')): b2.axvline(v, color='w', lw=1.3, ls=ls)
b2.set_xlim(30, 150); b2.set_xticks(np.arange(30, 151, 30)); b2.set_ylim(0, 105); b2.grid(True, alpha=0.5)
b2.set_xlabel('φ mod 180° (degrees)'); b2.set_ylabel('share parted within 95.83 s (%)')
b2.legend(loc='upper left', bbox_to_anchor=(0.0, -0.1), frameon=False, ncol=3, title='energy shell (0.5° cells with ≥ 150 stored kicks)', title_fontsize=12)
st = res['A7']
fig.text(0.06, 0.955, 'Where the chaotic streaks sit in direction, from 30 to 300 J', **TITLE)
fig.text(0.06, 0.915, 'Left: share parted in each 0.5° × (1/40 of log 30–300 J) cell, kicks φ and φ+180° pooled; grey = fewer than 150 stored kicks (outside the window). '
         'Right: profiles of three shells,\n'
         f'split at {K_EXIT60:.0f} J and {K_EXIT120:.0f} J, where the +60° and −60° rays leave the window. A column with a grey cell within 1° of its end is cut by the window: drawn hollow, not measured.', **NOTE)
fig.savefig(os.path.join(OUT, 'A7_streaks_against_60_degrees.png')); plt.close(fig)

json.dump(res, open(os.path.join(OUT, 'results.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in res.items() if k not in ('A4', 'A2', 'A3', 'A6')}, indent=1)[:6000])
