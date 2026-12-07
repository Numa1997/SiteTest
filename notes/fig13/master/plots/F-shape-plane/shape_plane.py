# Plot set F (5 December 2026): the plane of pendulum shapes, from the ratio study's 81 stored maps. Integrates nothing.
#   python3 shape_plane.py SCRATCH OUT_DIR
# SCRATCH holds ratio/maps.json, ratio/out/rescaled.npz and ratio/arr/<name>.npy (read only). OUT_DIR receives PNGs and shape_plane.json.
#
# The 81 shapes ("nat" family): upper rod m1 = 1, l1 = 1, g = 1; lower rod m2 = mu m1, l2 = lam l1, mu and lam each in 1/4 .. 4 (9 steps,
# factor sqrt 2). Energies are in m1 g l1 (9.8 J for the 1 kg, 1 m machine), times in sqrt(l1/g) (0.3194 s), watch 20.87 units each.
# Map value v = clip(log(1000 d)/log 1000, 0, 1), d = mean capped twin gap. Axes of a raw map: spin X = (p1 + p2)/sqrt(2 I_s) across,
# fold Y = p_D/sqrt(2 mu_f) up, in sqrt(m1 g l1); kick energy K = X^2 + Y^2. E_top = 2 U1 + 2 U2 (both rods can stand up).
# Every number drawn is read from the stored files, or computed from them by the lines below; the closed-form curve of the streak angle
# uses A = (1 + 3 mu)/3, B = mu lam^2/3, C = mu lam/2 (m1 = l1 = 1), checked against the stored A, B, C of all 81 maps first.
import sys, os, json, math
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle, Circle

src, out = sys.argv[1].rstrip('/'), sys.argv[2].rstrip('/'); os.makedirs(out, exist_ok=True)
MJ = json.load(open(f'{src}/ratio/maps.json'))['maps']
M = {(m['mu'], m['lam']): m for m in MJ if m['family'] == 'nat' and m['name'].startswith('nat-mu')}
z = np.load(f'{src}/ratio/out/rescaled.npz'); S, E, U, G = z['S'], z['E'], z['U'], z['G']      # S[mu, lam, u, e]
G = [float(g) for g in G]; assert len(M) == 81
key = lambda a, b: min(M, key=lambda k: abs(k[0] - G[a]) + abs(k[1] - G[b]))                    # grid index -> stored (mu, lam)
K = [[key(a, b) for b in range(9)] for a in range(9)]
for a in range(9):
    for b in range(9): assert abs(K[a][b][0] - G[a]) < 1e-4 and abs(K[a][b][1] - G[b]) < 1e-4
lab = ['1/4', '0.354', '1/2', '0.707', '1', '1.41', '2', '2.83', '4']
EQ = 4                                                                                            # index of mu = 1, lam = 1
res = {}

# ---------- house look of this set: dark background, wine ramp for v ----------
BG, FG, GRID = '#140d10', '#f1e6dc', '#5a4048'
stops = [(0, (20, 13, 16)), (.25, (46, 18, 28)), (.5, (122, 31, 43)), (.72, (196, 96, 112)), (.88, (226, 162, 170)), (1, (255, 240, 226))]
wine = LinearSegmentedColormap.from_list('wine', [(s, tuple(c / 255 for c in rgb)) for s, rgb in stops])
plt.rcParams.update({'font.size': 14, 'axes.titlesize': 16, 'axes.labelsize': 15, 'xtick.labelsize': 13, 'ytick.labelsize': 13,
                     'legend.fontsize': 12.5, 'figure.facecolor': BG, 'axes.facecolor': BG, 'savefig.facecolor': BG, 'text.color': FG,
                     'axes.labelcolor': FG, 'axes.edgecolor': FG, 'xtick.color': FG, 'ytick.color': FG, 'legend.facecolor': '#21161a',
                     'legend.edgecolor': GRID, 'legend.labelcolor': FG})
line_cols = [plt.cm.plasma(0.18 + 0.78 * i / 8) for i in range(9)]                               # 9 ordered values, all visible on dark
val = lambda d: np.clip(np.log(1000 * np.maximum(d, 1e-12)) / math.log(1000), 0, 1)


def grid_axes(ax, title):
    ax.set_xticks(range(9)); ax.set_xticklabels(lab); ax.set_yticks(range(9)); ax.set_yticklabels(lab)
    ax.set_xlabel('length ratio λ = l₂ / l₁ (lower rod / upper rod)'); ax.set_ylabel('mass ratio μ = m₂ / m₁ (lower rod / upper rod)')
    ax.set_title(title, pad=12)
    ax.add_patch(Rectangle((EQ - .5, EQ - .5), 1, 1, fill=False, ec='#7fd8ff', lw=3))


def cell_text(ax, Z, fmt, dark_below):
    for a in range(9):
        for b in range(9):
            ax.text(b, a, fmt(Z[a, b]), ha='center', va='center', fontsize=12, color='#140d10' if Z[a, b] > dark_below else FG)


def anova(Z):
    """Two-way split of the spread of a 9 x 9 table: share of the sum of squares carried by the row means (mu), the column means (lam),
    and the rest (the two knobs together). The grid is balanced, so the three shares add to 1."""
    g = Z.mean(); r = Z.mean(1, keepdims=True) - g; c = Z.mean(0, keepdims=True) - g; rest = Z - g - r - c
    tot = ((Z - g) ** 2).sum(); return dict(mu=float((r ** 2).sum() * 9 / tot), lam=float((c ** 2).sum() * 9 / tot), both=float((rest ** 2).sum() / tot))


# ---------- 1. chaotic share over (mu, lam) ----------
CS = np.array([[M[K[a][b]]['chaotic_share'] for b in range(9)] for a in range(9)]) * 100
win = [(M[k]['x_half'] / math.sqrt(2 * M[k]['U1'] + 2 * M[k]['U2']), M[k]['y_half'] / math.sqrt(2 * M[k]['U1'] + 2 * M[k]['U2'])) for k in M]
res['window_in_sqrt_E_top'] = dict(x_half=[min(w[0] for w in win), max(w[0] for w in win)], y_half=[min(w[1] for w in win), max(w[1] for w in win)])
fig, ax = plt.subplots(1, 3, figsize=(27, 8.6), gridspec_kw=dict(width_ratios=[1.25, 1, 1]))
h = ax[0].imshow(CS, origin='lower', cmap=wine, vmin=0, vmax=CS.max() * 1.05)
grid_axes(ax[0], 'Share of kicks that part (v > 0.5), in % of each map\'s window'); cell_text(ax[0], CS, lambda x: f'{x:.2f}', CS.max() * .72)
cb = fig.colorbar(h, ax=ax[0], fraction=.046); cb.set_label('chaotic share (% of the 1280 × 720 kicks)')
for a in range(9): ax[1].plot(G, CS[a], 'o-', color=line_cols[a], lw=2, ms=6, label=f'μ = {lab[a]}')
for b in range(9): ax[2].plot(G, CS[:, b], 'o-', color=line_cols[b], lw=2, ms=6, label=f'λ = {lab[b]}')
for x, kn, oth in ((ax[1], 'length ratio λ = l₂ / l₁', 'one line per mass ratio μ'), (ax[2], 'mass ratio μ = m₂ / m₁', 'one line per length ratio λ')):
    x.set_xscale('log', base=2); x.set_xticks(G); x.set_xticklabels(lab); x.set_xlabel(kn); x.set_ylabel('chaotic share (%)'); x.grid(color=GRID, lw=.6)
    x.axvline(1, color='#7fd8ff', lw=1, ls=':'); x.text(.96, CS.max() * 1.02, 'ratio 1\n(equal rods)', color='#7fd8ff', fontsize=12.5, ha='right', va='top'); x.set_title(f'Chaotic share against {kn.split(" =")[0]}, {oth}', pad=12); x.legend(ncol=3, loc='lower center')
    x.set_ylim(0, CS.max() * 1.1)
fig.text(.5, .005, 'Each map\'s window is X within ±7.11·√E_top across (spin) and Y within ±4·√E_top up (fold), the same in units of E_top for '
         'all 81 shapes, so the shares compare like with like. Blue frame: equal rods. Watch 20.87 √(l₁/g); a pixel counts when its v = log(1000 d)/log 1000 exceeds 0.5.',
         ha='center', va='bottom', fontsize=12.5, color='#cbb8ad')
fig.tight_layout(rect=(0, .04, 1, 1)); fig.savefig(f'{out}/F1_chaotic_share.png', dpi=100); plt.close(fig)
res['chaotic_share_percent'] = dict(min=float(CS.min()), max=float(CS.max()), equal_rods=float(CS[EQ, EQ]),
                                    argmax=[lab[i] for i in np.unravel_index(CS.argmax(), CS.shape)], argmin=[lab[i] for i in np.unravel_index(CS.argmin(), CS.shape)],
                                    peak_lam_per_mu={lab[a]: lab[int(CS[a].argmax())] for a in range(9)}, anova=anova(CS))

# ---------- 2. streak angle alpha: stored, closed form, and measured from the raw maps ----------
coef = lambda mu, lam: ((1 + 3 * mu) / 3, mu * lam * lam / 3, mu * lam / 2)
dmax = max(max(abs(x - M[k][n]) for x, n in zip(coef(*k), 'ABC')) for k in M); res['closed_form_ABC_max_abs_diff_vs_stored'] = dmax; assert dmax < 1e-9
def alpha_cf(mu, lam):
    A, B, C = coef(mu, lam); return np.degrees(np.arccos(np.sqrt((A + B - 2 * C) / (A + B + 2 * C))))
AL = np.array([[M[K[a][b]]['alpha_deg'] for b in range(9)] for a in range(9)])
res['alpha_stored_vs_closed_form_max_abs_diff_deg'] = float(max(abs(alpha_cf(*K[a][b]) - AL[a, b]) for a in range(9) for b in range(9)))
# measured: in each raw map, v averaged over the annulus 4 <= K/E_top <= 16 in 0.5 degree bins of the kick direction psi = atan2(Y, X),
# folded by the reversal symmetry (X, Y) -> (-X, -Y) to psi in (-90, 90]; the streak is the brightest bin on each side (3-bin running mean).
BW = 0.5; edges = np.arange(-90, 90 + BW, BW); mids = (edges[:-1] + edges[1:]) / 2
MEAS = np.zeros((9, 9, 2)); PROF = {}; THUMB = {}; ZOOM = {}; ZX, ZY = 3.2, 1.8      # zoom window in sqrt(E_top)
for a in range(9):
    for b in range(9):
        m = M[K[a][b]]; d = np.load(f"{src}/ratio/arr/{m['name']}.npy").astype(np.float64); v = val(d); H, W = v.shape
        Et = 2 * m['U1'] + 2 * m['U2']
        X = -m['x_half'] + (np.arange(W) + .5) / W * 2 * m['x_half']; Y = m['y_half'] - (np.arange(H) + .5) / H * 2 * m['y_half']
        XX, YY = np.meshgrid(X, Y); e = (XX ** 2 + YY ** 2) / Et; psi = np.degrees(np.arctan2(YY, XX))
        psi = np.where(psi > 90, psi - 180, np.where(psi <= -90, psi + 180, psi)); k = (e >= 4) & (e <= 16)
        s = np.bincount(np.digitize(psi[k], edges) - 1, v[k], len(mids)); n = np.bincount(np.digitize(psi[k], edges) - 1, None, len(mids))
        p = s / np.maximum(n, 1); ps = np.convolve(np.r_[p[-1], p, p[0]], np.ones(3) / 3, 'valid')
        pos, neg = mids > 0, mids < 0
        MEAS[a, b] = mids[pos][np.argmax(ps[pos])], -mids[neg][np.argmax(ps[neg])]
        PROF[(a, b)] = ps; THUMB[(a, b)] = v.reshape(H // 5, 5, W // 5, 5).mean((1, 3))      # 5 x 5 block mean of v: 256 x 144
        ci = np.abs(X / math.sqrt(Et)) < ZX; rj = np.abs(Y / math.sqrt(Et)) < ZY; zc = v[rj][:, ci]                   # full-resolution crop
        ZOOM[(a, b)] = zc[:zc.shape[0] // 2 * 2, :zc.shape[1] // 2 * 2].reshape(zc.shape[0] // 2, 2, zc.shape[1] // 2, 2).mean((1, 3))
res['alpha_measured_minus_closed_form_deg'] = dict(
    plus_side=dict(min=float((MEAS[..., 0] - AL).min()), median=float(np.median(MEAS[..., 0] - AL)), max=float((MEAS[..., 0] - AL).max())),
    minus_side=dict(min=float((MEAS[..., 1] - AL).min()), median=float(np.median(MEAS[..., 1] - AL)), max=float((MEAS[..., 1] - AL).max())))
DIF = MEAS - AL[..., None]
res['alpha_measured_sides_within'] = dict(n=int(DIF.size), within_0p5_deg=int((np.abs(DIF) <= .5).sum()), within_1_deg=int((np.abs(DIF) <= 1).sum()),
    over_2_deg=[dict(mu=lab[a], lam=lab[b], side='+' if c == 0 else '-', diff=float(DIF[a, b, c])) for a, b, c in zip(*np.nonzero(np.abs(DIF) > 2))])
res['alpha_deg'] = dict(min=float(AL.min()), max=float(AL.max()), argmax=[lab[i] for i in np.unravel_index(AL.argmax(), AL.shape)], anova=anova(AL),
                        peak_lam_per_mu={lab[a]: lab[int(AL[a].argmax())] for a in range(9)})
fig, ax = plt.subplots(1, 3, figsize=(28, 9), gridspec_kw=dict(width_ratios=[1.35, 1, 1.15]))
lf = np.geomspace(.2, 5, 400)
for a in range(9):
    ax[0].plot(lf, alpha_cf(G[a], lf), '--', color=line_cols[a], lw=1.6)
    ax[0].plot(G, AL[a], 'o', color=line_cols[a], ms=8, label=f'μ = {lab[a]}')
    ax[0].plot(G, MEAS[a].mean(1), 'x', color='#ffffff', ms=7, mew=1.6)
ax[0].axhline(60, color='#7fd8ff', lw=1.2, ls=':'); ax[0].text(.21, 60.6, 'equal rods: α = 60°', color='#7fd8ff', fontsize=13)
ax[0].set_xscale('log', base=2); ax[0].set_xticks(G); ax[0].set_xticklabels(lab); ax[0].set_xlim(.2, 5)
ax[0].set_xlabel('length ratio λ = l₂ / l₁'); ax[0].set_ylabel('streak angle α from the spin axis (degrees)'); ax[0].grid(color=GRID, lw=.6)
ax[0].set_title('Streak angle α against length ratio λ, one colour per mass ratio μ', pad=12)
h1 = ax[0].legend(ncol=3, loc='lower right', title='dots: stored α of the map', title_fontsize=12.5)
from matplotlib.lines import Line2D
ax[0].add_artist(h1)
ax[0].legend([Line2D([], [], ls='--', color=FG), Line2D([], [], ls='', marker='o', color=FG), Line2D([], [], ls='', marker='x', mew=1.6, color='#ffffff')],
             ['closed form α = arccos √(I_f / I_s), I_s = A+B+2C, I_f = A+B−2C', 'α stored in maps.json', 'α measured (mean of ±sides): brightest direction at 4–16 E_top'],
             loc='upper left', fontsize=12)
ax[0].set_ylim(15, 82)
ax[1].axhline(0, color=FG, lw=1, ls='--'); ax[1].axhspan(-BW, BW, color='#ffffff', alpha=.07)
for a in range(9):
    ax[1].plot(AL[a], MEAS[a, :, 0] - AL[a], 'o', color=line_cols[a], ms=7)
    ax[1].plot(AL[a], MEAS[a, :, 1] - AL[a], 's', mfc='none', mec=line_cols[a], ms=7, mew=1.6)
ax[1].set_xlabel('closed-form streak angle α (degrees)'); ax[1].set_ylabel('measured − closed form (degrees)'); ax[1].grid(color=GRID, lw=.6)
ax[1].set_title('Measured streak angle minus closed form, all 81 shapes', pad=12)
ax[1].legend([Line2D([], [], ls='', marker='o', color=FG), Line2D([], [], ls='', marker='s', mfc='none', mec=FG, mew=1.6),
              Rectangle((0, 0), 1, 1, color='#ffffff', alpha=.15)],
             ['streak on the +α side', 'streak on the −α side', '± one direction bin (0.5°)'], loc='upper left')
ax[1].set_ylim(-3.5, 3.5)
ax[1].text(.98, .03, 'brightest 0.5° bin (3-bin running mean)\nof v over 4 ≤ K / E_top ≤ 16; colour: μ as at left', transform=ax[1].transAxes,
           ha='right', va='bottom', fontsize=12, color='#cbb8ad')
for (a, b), c in (((EQ, EQ), '#7fd8ff'), ((0, 8), line_cols[0]), ((8, 0), line_cols[8]), ((8, 6), line_cols[6])):
    ax[2].plot(mids, PROF[(a, b)], color=c, lw=2, label=f'μ = {lab[a]}, λ = {lab[b]}: α = {AL[a, b]:.1f}°')
    for sgn in (1, -1): ax[2].axvline(sgn * AL[a, b], color=c, lw=1, ls='--')
ax[2].set_xlim(-90, 90); ax[2].set_xticks(range(-90, 91, 30)); ax[2].set_xlabel('kick direction ψ from the spin axis (degrees; ±90 = fold)')
ax[2].set_ylabel('mean v over 4 ≤ K / E_top ≤ 16'); ax[2].grid(color=GRID, lw=.6); ax[2].set_ylim(0, 1.0)
ax[2].set_title('How α is measured: brightness against direction', pad=12); ax[2].legend(loc='upper center', fontsize=12)
ax[2].text(.5, .02, 'dashed: closed-form ±α of each shape', transform=ax[2].transAxes, ha='center', fontsize=12, color='#cbb8ad')
fig.tight_layout(); fig.savefig(f'{out}/F2_streak_angle.png', dpi=100); plt.close(fig)

# ---------- 3. mean v on spin, streak and fold, energies 0.3 .. 3 E_top ----------
eb = (E >= .3) & (E <= 3)
TOL = 1e-9                                                                                         # float edges of U = linspace(-2, 2, 241): keep each band symmetric in u
bands = (('pure spin |u| ≤ 0.1', np.abs(U) <= .1 + TOL, 'spin'), ('on the streak ||u| − 1| ≤ 0.05', np.abs(np.abs(U) - 1) <= .05 + TOL, 'streak'),
         ('pure fold |u| > 1.9', np.abs(U) > 1.9 + TOL, 'fold'))
BV = {}
for t, k, n in bands:
    sub = S[:, :, k][:, :, :, eb]; res[f'nan_share_{n}'] = float(np.isnan(sub).mean()); BV[n] = np.nanmean(sub, (2, 3))
    res[f'mean_v_{n}'] = dict(min=float(BV[n].min()), max=float(BV[n].max()), equal_rods=float(BV[n][EQ, EQ]), anova=anova(BV[n]),
                              u_rows=int(k.sum()), u_values=[round(float(q), 4) for q in U[k]], e_steps=int(eb.sum()))
fig, ax = plt.subplots(1, 3, figsize=(30, 9.6))
for x, (t, k, n) in zip(ax, bands):
    h = x.imshow(BV[n], origin='lower', cmap=wine, vmin=0, vmax=1); grid_axes(x, f'Mean v, {t} ({int(k.sum())} rows of u)'); cell_text(x, BV[n], lambda q: f'{q:.2f}', .6)
cb = fig.colorbar(h, cax=fig.add_axes([.935, .2, .01, .66])); cb.set_label('mean map value v (0 calm, 1 twins parted)')
fig.text(.45, .015, 'Each cell: v of the rescaled map averaged over the direction band named in the title and over energies 0.3 to 3 E_top '
         f'(E_top = 2U₁ + 2U₂, both rods can stand up; {int(eb.sum())} log-spaced energy steps). '
         'Direction u: 0 spin axis, ±1 streak angle α, ±2 fold axis. Blue frame: equal rods.', ha='center', va='bottom', fontsize=12.5, color='#cbb8ad')
fig.suptitle('Chaos by kick direction: mean map value v at 0.3 to 3 E_top along spin, streak and fold, for each of the 81 shapes', fontsize=19, y=.985)
fig.subplots_adjust(left=.045, right=.915, bottom=.14, top=.88, wspace=.3); fig.savefig(f'{out}/F3_spin_streak_fold.png', dpi=100); plt.close(fig)
res['streak_minus_fold'] = dict(min=float((BV['streak'] - BV['fold']).min()), max=float((BV['streak'] - BV['fold']).max()))

# ---------- 4. thumbnails of the 81 raw maps: whole window, whole window with guides, and the centre enlarged with guides ----------
res['zoom_crop_px'] = list(ZOOM[(EQ, EQ)].shape)
for variant in ('plain', 'guides', 'zoom'):
    guides = variant != 'plain'; zoom = variant == 'zoom'; xh, yh = (ZX, ZY) if zoom else (7.111111, 4.0)
    fig = plt.figure(figsize=(26, 16.2)); gs = fig.add_gridspec(9, 9, left=.06, right=.91, bottom=.07, top=.92, wspace=.06, hspace=.08)
    for a in range(9):
        for b in range(9):
            m = M[K[a][b]]; Et = 2 * m['U1'] + 2 * m['U2']
            x = fig.add_subplot(gs[8 - a, b])
            x.imshow(ZOOM[(a, b)] if zoom else THUMB[(a, b)], cmap=wine, vmin=0, vmax=1, extent=(-xh, xh, -yh, yh), interpolation='nearest')
            if guides:
                al = math.radians(AL[a, b]); r0 = 1.35 if zoom else 1.6
                x.add_patch(Circle((0, 0), 1, fill=False, ec='#9ee6a0', lw=1.4, alpha=.95))
                if zoom:
                    x.add_patch(Circle((0, 0), math.sqrt(2 * m['U2'] / Et), fill=False, ec='#ffd166', lw=1.8, ls=(0, (1.5, 1.5))))
                    x.add_patch(Circle((0, 0), math.sqrt(2 * m['U1'] / Et), fill=False, ec='#c39bff', lw=1.8, ls=(0, (1.5, 1.5))))
                for sg in (1, -1):               # streak directions, drawn only outside the centre so they do not hide it
                    for rr in ((r0, 9), (-9, -r0)):
                        x.plot([rr[0] * math.cos(al), rr[1] * math.cos(al)], [sg * rr[0] * math.sin(al), sg * rr[1] * math.sin(al)],
                               color='#7fd8ff', lw=1.4, ls=(0, (3, 2)), alpha=1)
                x.set_xlim(-xh, xh); x.set_ylim(-yh, yh)
            if (a, b) == (EQ, EQ):
                for sp in x.spines.values(): sp.set_edgecolor('#7fd8ff'); sp.set_linewidth(4)
            else:
                for sp in x.spines.values(): sp.set_edgecolor(GRID); sp.set_linewidth(.6)
            x.set_xticks(([-3, 0, 3] if zoom else [-6, 0, 6]) if a == 0 else []); x.set_yticks(([-1.5, 0, 1.5] if zoom else [-3, 0, 3]) if b == 0 else [])
            if a == 0: x.set_xlabel(f'λ = {lab[b]}', fontsize=14)
            if b == 0: x.set_ylabel(f'μ = {lab[a]}', fontsize=14)
            x.tick_params(labelsize=12, length=3)
    fig.text(.485, .022, 'columns: length ratio λ = l₂ / l₁ (left short lower rod, right long);  inside each tile: spin axis X across, '
             f'in units of √E_top (−{xh:.1f} to {xh:.1f})', ha='center', fontsize=14)
    fig.text(.012, .5, f'rows: mass ratio μ = m₂ / m₁ (bottom light lower rod, top heavy);  inside each tile: fold axis Y up, √E_top (−{yh:.1f} to {yh:.1f})',
             rotation=90, va='center', fontsize=14)
    t = {'plain': 'The 81 pendulum shapes: the chaos map of each, on its own spin and fold axes',
         'guides': 'The 81 pendulum shapes: the chaos map of each, with the energy E_top and the streak angle α marked',
         'zoom': 'The 81 pendulum shapes, centre enlarged 2.2×: where chaos starts, against the energies at which each rod can stand up'}[variant]
    fig.suptitle(t, fontsize=20, y=.978)
    sub = {'plain': 'Blue frame: equal rods (μ = λ = 1, the eye of Fig. 13). Kick energy K = X² + Y²; every tile reaches 16 E_top on the fold axis and 50.6 E_top on the spin axis. '
                    'Each tile: v averaged over 5 × 5 pixel blocks of the stored 1280 × 720 map.',
           'guides': 'Green circle: K = E_top = 2U₁ + 2U₂ (both rods can stand up). Dashed blue: the closed-form streak directions ±α, drawn outside 1.6 √E_top only. '
                     'Blue frame: equal rods. Each tile: 5 × 5 block mean of the stored map.',
           'zoom': 'Window X within ±3.2 √E_top, Y within ±1.8 √E_top (K up to 3.2 E_top on the fold axis). Green: K = E_top. Dotted yellow: K = 2U₂ (lower rod can go over the top). '
                   'Dotted violet: K = 2U₁ (upper rod). Dashed blue: ±α. Each tile: 2 × 2 block mean of the stored map.'}[variant]
    fig.text(.485, .945, sub, ha='center', fontsize=13, color='#cbb8ad', wrap=True)
    cax = fig.add_axes([.93, .2, .012, .6]); cb = fig.colorbar(plt.cm.ScalarMappable(cmap=wine, norm=plt.Normalize(0, 1)), cax=cax)
    cb.set_label('v = log(1000 d) / log 1000, clipped to [0, 1]\n(d: twin gap, mean of the capped value; 0 calm, 1 parted)', fontsize=13)
    fig.savefig(f'{out}/F4_thumbnails_{variant}.png', dpi=100); plt.close(fig)

# ---------- 5. which knob controls what: two-way split of the spread over the grid ----------
Q = [('chaotic share', CS), ('streak angle α', AL), ('mean v, pure spin', BV['spin']), ('mean v, on the streak', BV['streak']),
     ('mean v, pure fold', BV['fold'])]
fig, ax = plt.subplots(figsize=(18, 7.5))
y = np.arange(len(Q))[::-1]; L = 0
parts = (('mu', 'mass ratio μ alone (row means)', '#e0a458'), ('lam', 'length ratio λ alone (column means)', '#6fc3df'), ('both', 'the two together (what is left)', '#9a7c86'))
SH = [anova(Z) for _, Z in Q]; res['anova'] = {n: s for (n, _), s in zip(Q, SH)}
left = np.zeros(len(Q))
for kk, lb, c in parts:
    w = np.array([s[kk] for s in SH]) * 100; ax.barh(y, w, left=left, color=c, label=lb, height=.62)
    for yy, ll, ww in zip(y, left, w):
        if ww > 4: ax.text(ll + ww / 2, yy, f'{ww:.0f} %', ha='center', va='center', color='#140d10', fontsize=13, weight='bold')
        else: ax.text(ll + ww / 2, yy + .42, f'{ww:.1f} %', ha='center', va='center', color=c, fontsize=12, weight='bold')
    left += w
ax.set_yticks(y); ax.set_yticklabels([n for n, _ in Q]); ax.set_xlim(0, 100); ax.set_xlabel('share of the spread across the 81 shapes (% of the sum of squares)')
ax.set_title('Which knob controls what: the spread of each quantity over the 9 × 9 shapes, split between μ, λ and the two together', pad=12)
ax.legend(loc='upper center', bbox_to_anchor=(.5, -.13), ncol=3); ax.grid(axis='x', color=GRID, lw=.6)
fig.tight_layout(); fig.savefig(f'{out}/F5_which_knob.png', dpi=100); plt.close(fig)

# ---------- 6. energy profiles on the streak and at the fold: one knob at a time through the equal-rod shape ----------
SM = 7; fig, ax = plt.subplots(2, 2, figsize=(24, 13), sharex=True, sharey=True)
for r, (t, k, n) in enumerate(bands[1:]):
    for c in range(2):
        x = ax[r, c]
        for i in range(9):
            a, b = (EQ, i) if c == 0 else (i, EQ); m = M[K[a][b]]; Et = 2 * m['U1'] + 2 * m['U2']
            prof = np.convolve(np.pad(np.nanmean(S[a, b][k], 0), SM // 2, mode='edge'), np.ones(SM) / SM, 'valid')                 # running mean over SM energy steps
            x.semilogx(E, prof, color=line_cols[i], lw=3.6 if i == EQ else 1.7, label=(f'λ = {lab[i]}' if c == 0 else f'μ = {lab[i]}') + (' (equal rods)' if i == EQ else ''),
                       zorder=5 if i == EQ else 3)
            if r == 0:                                                                                   # switch-on: first energy where the curve exceeds v = 0.1
                on = E[np.argmax(prof > .1)]; x.plot([on], [.1], 'o', color=line_cols[i], ms=8, mec='#ffffff', mew=.8, zorder=6)
                res.setdefault('streak_switch_on_v0p1', {})[f'mu={lab[a]},lam={lab[b]}'] = dict(E_on=float(on), twoU2=2 * m['U2'] / Et, twoU1=2 * m['U1'] / Et)
            x.plot([2 * m['U2'] / Et], [1.02], 'v', color=line_cols[i], ms=9, clip_on=False)
            x.plot([2 * m['U1'] / Et], [-.02], '^', color=line_cols[i], ms=9, clip_on=False)
        x.axvline(1, color='#9ee6a0', lw=1.2, ls='--'); x.text(1.05, .93, 'E_top', color='#9ee6a0', fontsize=13)
        x.axvspan(.3, 3, color='#ffffff', alpha=.05); x.text(.31, .975, 'band of F3 (0.3–3 E_top)', color='#cbb8ad', fontsize=12, va='top')
        x.grid(color=GRID, lw=.6); x.set_ylim(-.04, 1.04); x.set_xlim(E[0], E[-1])
        x.set_xticks([.03, .1, .3, 1, 3, 10]); x.set_xticklabels(['0.03', '0.1', '0.3', '1', '3', '10'])
        x.set_title(f'{t}: ' + ('length ratio λ varies, μ = 1' if c == 0 else 'mass ratio μ varies, λ = 1'), pad=12)
        if r == 1: x.set_xlabel('kick energy K / E_top (E_top = 2U₁ + 2U₂)')
        if c == 0: x.set_ylabel('mean v across the direction band')
        if r == 0: x.legend(ncol=3, loc='center left', fontsize=12)
fig.text(.5, .005, 'Triangles in each curve\'s colour: ▼ at the top edge, energy for the lower rod to go over the top (2U₂ / E_top); '
         '▲ at the bottom edge, the upper rod (2U₁ / E_top). Dots (top row): where each curve first exceeds v = 0.1 (switch-on).\nShaded: the 0.3 to 3 E_top band averaged in F3. '
         f'Each curve: v averaged over the direction band, then a running mean over {SM} energy steps (a factor {(E[1] / E[0]) ** SM:.2f} in energy).',
         ha='center', va='bottom', fontsize=13, color='#cbb8ad')
fig.tight_layout(rect=(0, .055, 1, 1)); fig.savefig(f'{out}/F6_energy_profiles.png', dpi=100); plt.close(fig)

json.dump(res, open(f'{out}/shape_plane.json', 'w'), indent=1); print(json.dumps(res, indent=1))
