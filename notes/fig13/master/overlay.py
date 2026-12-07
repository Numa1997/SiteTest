# Experiment (4 December 2026): are the 81 chaos maps of the ratio study (9 mass ratios mu x 9 length ratios lam) slices of one master picture?
# Reads the stored arrays only (R2 data/fig13/ratios/2026-12-03/arrays/nat-mu*-lam*.npy, mean capped twin gap d on spin/fold axes X, Y,
# K = X^2 + Y^2 in m1 g l1) and maps.json. Integrates nothing.
#   python3 overlay.py ARR_DIR MAPS.json OUT_DIR
# Each map is redrawn on (e, u): e = K / E_top (E_top = 2 U1 + 2 U2 = 1 + 2 mu + mu lam, both rods can stand up), log scale;
# u = direction of the kick from the spin axis, rescaled so the streak angle alpha is u = 1 and the fold axis is u = 2.
import sys, os, json, math
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
arr, mj, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
M = {m['name']: m for m in json.load(open(mj))['maps'] if m['family'] == 'nat' and m['name'].startswith('nat-mu')}
G = sorted(set(m['mu'] for m in M.values())); assert len(G) == 9 and len(M) == 81
stops = [(0, (20, 13, 16)), (.25, (46, 18, 28)), (.5, (122, 31, 43)), (.72, (196, 96, 112)), (.88, (226, 162, 170)), (1, (255, 240, 226))]
wine = LinearSegmentedColormap.from_list('wine', [(s, tuple(c / 255 for c in rgb)) for s, rgb in stops])
val = lambda d: np.clip(np.log(1000 * np.maximum(d, 1e-12)) / math.log(1000), 0, 1)       # the map value v of the published pictures
NE, NU = 360, 241; E = np.geomspace(0.02, 16, NE); U = np.linspace(-2, 2, NU)
def polar(m, sign=1):
    a = val(np.load(os.path.join(arr, m['name'] + '.npy'))); H, W = a.shape; al = math.radians(m['alpha_deg']); Et = 2 * m['U1'] + 2 * m['U2']
    phi = np.where(np.abs(U) <= 1, U * al, np.sign(U) * (al + (np.abs(U) - 1) * (math.pi / 2 - al)))
    r = np.sqrt(E * Et); X = sign * r[None, :] * np.cos(phi)[:, None]; Y = sign * r[None, :] * np.sin(phi)[:, None]
    i = np.floor((X + m['x_half']) / (2 * m['x_half']) * W).astype(int); j = np.floor((m['y_half'] - Y) / (2 * m['y_half']) * H).astype(int)
    ok = (i >= 0) & (i < W) & (j >= 0) & (j < H); p = np.full(X.shape, np.nan); p[ok] = a[j[ok], i[ok]]; return p, a
P = {}; sym = []; res = {}
for n, m in M.items():
    p, a = polar(m); q, _ = polar(m, -1); P[(m['mu'], m['lam'])] = p
    sym.append(float(np.nanmean(np.abs(a - a[::-1, ::-1]))))                                # kick reversed: (X, Y) -> (-X, -Y)
res['point_symmetry_mean_abs_diff_of_v'] = dict(max=max(sym), mean=float(np.mean(sym)))
S = np.array([[P[(mu, lam)] for lam in G] for mu in G]); mean = np.nanmean(S, (0, 1)); std = np.nanstd(S, (0, 1))
ext = [math.log10(E[0]), math.log10(E[-1]), -2, 2]
def deco(ax, small=False):
    for u in (-1, 1): ax.axhline(u, color='w', lw=.4, ls=':')
    for e in (1,): ax.axvline(0, color='w', lw=.4, ls=':')
    if not small: ax.set_xlabel('log10 of kick energy / (energy for both rods to stand up)'); ax.set_ylabel('direction: 0 spin, ±1 streak angle α, ±2 fold')
fig, ax = plt.subplots(9, 9, figsize=(27, 18), facecolor='#140d10')
for a_, mu in enumerate(G):
    for b_, lam in enumerate(G):
        x = ax[a_, b_]; x.imshow(P[(mu, lam)], extent=ext, origin='lower', aspect='auto', cmap=wine, vmin=0, vmax=1); deco(x, True); x.set_xticks([]); x.set_yticks([])
        if a_ == 0: x.set_title(f'λ = {lam:.3g}', color='w')
        if b_ == 0: x.set_ylabel(f'μ = {mu:.3g}', color='w')
fig.suptitle('81 pendulum shapes, each redrawn on (energy / top threshold, direction / streak angle)', color='w', fontsize=20); fig.tight_layout(); fig.savefig(os.path.join(out, 'grid81_rescaled.png'), dpi=70); plt.close(fig)
fig, ax = plt.subplots(1, 2, figsize=(20, 7), facecolor='#140d10')
for x, im, t, cm, vm in ((ax[0], mean, 'mean of the 81 rescaled maps', wine, 1), (ax[1], std, 'spread (standard deviation) across the 81', 'magma', .5)):
    h = x.imshow(im, extent=ext, origin='lower', aspect='auto', cmap=cm, vmin=0, vmax=vm); deco(x); x.set_title(t, color='w'); x.tick_params(colors='w'); x.xaxis.label.set_color('w'); x.yaxis.label.set_color('w'); fig.colorbar(h, ax=x)
fig.tight_layout(); fig.savefig(os.path.join(out, 'mean_and_spread.png'), dpi=90); plt.close(fig)
# how alike: correlation of each rescaled map with the mean; and the same without rescaling the direction (raw angle), to see what alpha buys
def corr(a, b):
    k = np.isfinite(a) & np.isfinite(b); a = a[k] - a[k].mean(); b = b[k] - b[k].mean(); return float((a * b).sum() / math.sqrt((a * a).sum() * (b * b).sum()))
C = np.array([[corr(P[(mu, lam)], mean) for lam in G] for mu in G]); res['correlation_with_mean'] = dict(min=float(C.min()), median=float(np.median(C)), max=float(C.max()))
pair = [corr(S[a, b], S[c, d]) for a in range(9) for b in range(9) for c in range(9) for d in range(9) if (a, b) < (c, d)]
res['pairwise_correlation_rescaled'] = dict(median=float(np.median(pair)), p10=float(np.percentile(pair, 10)), p90=float(np.percentile(pair, 90)))
# radial profile: v averaged over direction, against energy in three candidate units
rad = {k: np.nanmean(p, 0) for k, p in P.items()}; ang = {k: np.nanmean(p[:, (E > .3) & (E < 3)], 1) for k, p in P.items()}
fig, ax = plt.subplots(1, 4, figsize=(28, 6))
cmu = plt.cm.viridis; byname = {(m['mu'], m['lam']): m for m in M.values()}
for (mu, lam), r in rad.items():
    m = byname[(mu, lam)]; Et = 2 * m['U1'] + 2 * m['U2']; c = cmu(G.index(lam) / 8)
    ax[0].semilogx(E, r, color=c, lw=.7); ax[1].semilogx(E * Et / (2 * m['U2']), r, color=c, lw=.7); ax[2].semilogx(E * Et / (2 * m['U1']), r, color=c, lw=.7)
    ax[3].plot(U, ang[(mu, lam)], color=c, lw=.7)
for x, t in zip(ax, ('energy / E_top (both rods up)', 'energy / 2U₂ (lower rod up)', 'energy / 2U₁ (upper rod up)', 'direction u, energies 0.3 to 3 E_top')): x.set_xlabel(t); x.set_ylabel('map value, averaged'); x.grid(alpha=.3)
ax[0].set_title('colour: length ratio λ from 1/4 (dark) to 4 (yellow)'); fig.tight_layout(); fig.savefig(os.path.join(out, 'profiles.png'), dpi=80); plt.close(fig)
# the pupil: lowest energy at which any direction is chaotic (v > 0.5), against the three thresholds
rows = []
for (mu, lam), p in P.items():
    m = byname[(mu, lam)]; Et = 2 * m['U1'] + 2 * m['U2']; mx = np.nanmax(p, 0); k = np.flatnonzero(mx > .5)
    half = np.flatnonzero(rad[(mu, lam)] > .5 * np.nanmax(rad[(mu, lam)])); out_k = np.flatnonzero(rad[(mu, lam)][half[-1]:] < .1 * np.nanmax(rad[(mu, lam)])) if half.size else []
    rows.append(dict(mu=mu, lam=lam, E_top=Et, E_lower_up=2 * m['U2'], E_upper_up=2 * m['U1'], alpha_deg=m['alpha_deg'], chaotic_share=m['chaotic_share'],
                     K_pupil=float(E[k[0]] * Et) if k.size else None, K_peak=float(E[int(np.nanargmax(rad[(mu, lam)]))] * Et),
                     corr_with_mean=C[G.index(mu), G.index(lam)]))
res['rows'] = rows
kp = np.array([r['K_pupil'] for r in rows]); lo = np.array([min(r['E_lower_up'], r['E_upper_up']) for r in rows]); l2 = np.array([r['E_lower_up'] for r in rows]); l1 = np.array([r['E_upper_up'] for r in rows]); et = np.array([r['E_top'] for r in rows])
for nm, x in (('min(2U1, 2U2)', lo), ('2U2', l2), ('2U1', l1), ('E_top', et)):
    q = kp / x; res[f'K_pupil / {nm}'] = dict(median=float(np.median(q)), min=float(q.min()), max=float(q.max()), spread_log10=float(np.std(np.log10(q))))
fig, ax = plt.subplots(1, 3, figsize=(21, 6))
ax[0].loglog(lo, kp, 'o', ms=4); ax[0].plot([lo.min(), lo.max()], [lo.min(), lo.max()], 'k--', lw=.8); ax[0].set_xlabel('lowest energy at which a rod can stand up, min(2U₁, 2U₂)'); ax[0].set_ylabel('lowest kick energy with chaos (pupil edge)'); ax[0].grid(alpha=.3)
for x, Z, t in ((ax[1], C, 'correlation with the mean rescaled map'), (ax[2], np.array([[byname[(mu, lam)]['chaotic_share'] for lam in G] for mu in G]), 'chaotic share of each map')):
    h = x.imshow(Z, origin='lower', cmap='viridis'); x.set_xticks(range(9)); x.set_yticks(range(9)); x.set_xticklabels([f'{g:.3g}' for g in G]); x.set_yticklabels([f'{g:.3g}' for g in G]); x.set_xlabel('λ = l₂/l₁'); x.set_ylabel('μ = m₂/m₁'); x.set_title(t); fig.colorbar(h, ax=x)
fig.tight_layout(); fig.savefig(os.path.join(out, 'pupil_and_likeness.png'), dpi=80); plt.close(fig)
np.savez_compressed(os.path.join(out, 'rescaled.npz'), S=S.astype(np.float32), E=E, U=U, G=np.array(G))
json.dump(res, open(os.path.join(out, 'overlay.json'), 'w'), indent=1); print(json.dumps({k: v for k, v in res.items() if k != 'rows'}, indent=1))
