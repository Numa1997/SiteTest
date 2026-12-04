# Experiment 2: cuts through the 4-D object (energy e, direction u, mass ratio mu, length ratio lam), from overlay.py's rescaled.npz.
#   python3 slices.py OUT_DIR
import sys, os, json, math
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
out = sys.argv[1]; z = np.load(os.path.join(out, 'rescaled.npz')); S, E, U, G = z['S'], z['E'], z['U'], z['G']      # S[mu, lam, u, e]
stops = [(0, (20, 13, 16)), (.25, (46, 18, 28)), (.5, (122, 31, 43)), (.72, (196, 96, 112)), (.88, (226, 162, 170)), (1, (255, 240, 226))]
wine = LinearSegmentedColormap.from_list('wine', [(s, tuple(c / 255 for c in rgb)) for s, rgb in stops])
def corr(a, b):
    k = np.isfinite(a) & np.isfinite(b); a = a[k] - a[k].mean(); b = b[k] - b[k].mean(); return float((a * b).sum() / math.sqrt((a * a).sum() * (b * b).sum()))
res = {}
# which knob matters: neighbours along mu (same lam) against neighbours along lam (same mu); and far apart
res['neighbour_corr_along_mu'] = float(np.mean([corr(S[a, b], S[a + 1, b]) for a in range(8) for b in range(9)]))
res['neighbour_corr_along_lam'] = float(np.mean([corr(S[a, b], S[a, b + 1]) for a in range(9) for b in range(8)]))
res['ends_corr_along_mu (mu 1/4 vs 4, same lam)'] = float(np.mean([corr(S[0, b], S[8, b]) for b in range(9)]))
res['ends_corr_along_lam (lam 1/4 vs 4, same mu)'] = float(np.mean([corr(S[a, 0], S[a, 8]) for a in range(9)]))
# up-down: u -> -u (kick mirrored about the spin axis)
res['corr_with_own_mirror_u_to_minus_u'] = dict(zip(['min', 'median', 'max'], np.percentile([corr(S[a, b], S[a, b, ::-1]) for a in range(9) for b in range(9)], [0, 50, 100]).tolist()))
# the calm bay: along pure spin (u = 0, +-0.1), the highest energy with chaos (v > 0.5), in units of E_top
band = np.abs(U) <= 0.1; bay = np.full((9, 9), np.nan)
for a in range(9):
    for b in range(9):
        k = np.flatnonzero(np.nanmax(S[a, b][band], 0) > .5); bay[a, b] = E[k[-1]] if k.size else np.nan
res['bay_edge_energy_over_E_top_at_pure_spin'] = dict(median=float(np.nanmedian(bay)), min=float(np.nanmin(bay)), max=float(np.nanmax(bay)), table=bay.round(3).tolist())
# streak: where is the brightest direction at high energy (e > 4)? in units of alpha
hi = E > 4; pk = np.array([[abs(U[int(np.nanargmax(np.nanmean(S[a, b][:, hi], 1)))]) for b in range(9)] for a in range(9)])
res['streak_direction_over_alpha_at_e_gt_4'] = dict(min=float(pk.min()), median=float(np.median(pk)), max=float(pk.max()))
# cuts
ext = [math.log10(E[0]), math.log10(E[-1]), -.5, 8.5]; lab = [f'{g:.3g}' for g in G]
fig, ax = plt.subplots(2, 4, figsize=(28, 10), facecolor='#140d10')
for c, (u0, name) in enumerate(((0, 'pure spin, u = 0'), (1, 'on the streak, u = +1'), (-1, 'on the streak, u = −1'), (2, 'pure fold, u = 2'))):
    k = np.abs(U - u0) <= 0.05
    for r, (axis, kn) in enumerate(((0, 'λ = l₂/l₁ (averaged over μ)'), (1, 'μ = m₂/m₁ (averaged over λ)'))):
        img = np.nanmean(np.nanmean(S[:, :, k, :], 2), axis); x = ax[r, c]
        x.imshow(img, extent=ext, origin='lower', aspect='auto', cmap=wine, vmin=0, vmax=1, interpolation='nearest'); x.set_yticks(range(9)); x.set_yticklabels(lab, color='w'); x.tick_params(colors='w')
        x.set_title(f'{name}: energy against {kn}', color='w'); x.axvline(0, color='w', lw=.5, ls=':'); x.set_xlabel('log10 energy / E_top', color='w')
fig.tight_layout(); fig.savefig(os.path.join(out, 'cuts.png'), dpi=75); plt.close(fig)
# the morph along lam: mean over mu, nine panels
fig, ax = plt.subplots(1, 9, figsize=(36, 5), facecolor='#140d10')
for b in range(9):
    ax[b].imshow(np.nanmean(S[:, b], 0), extent=[ext[0], ext[1], -2, 2], origin='lower', aspect='auto', cmap=wine, vmin=0, vmax=1); ax[b].set_title(f'λ = {lab[b]} (mean over 9 μ)', color='w'); ax[b].axis('off')
fig.tight_layout(); fig.savefig(os.path.join(out, 'morph_lam.png'), dpi=75); plt.close(fig)
json.dump(res, open(os.path.join(out, 'slices.json'), 'w'), indent=1); print(json.dumps(res, indent=1))
