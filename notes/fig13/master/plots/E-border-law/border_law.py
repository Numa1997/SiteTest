# Plot set E: the law of the parting time t* near the not-parted (black) region, in the two deep border windows of Fig. 13
# (5 December 2026; checked and extended by the skeptic pass the same day: real log axes, far-field wording, comb test, E6 resolution test). Reads only the stored parting times; nothing is integrated here.
#   deep/border3_t3000.npy, deep/border2_t3000.npy : float32 (1080, 1920), t* in s, -1 = not parted within 958.3 s (3000 units).
# The 1920 x 1080 picture is every second kick ([::2, ::2]) of the 3840 x 2160 grid of the run (tools/fig13/kaggle_fractal_deep.py,
# grid()); so one picture pixel is width/1920 kg m^2/s on a side, the same in p1 and p2.
#   border3: centre (9.98546875, 7.6834765625), width 1/64 kg m^2/s  -> pixel 8.14e-6 kg m^2/s
#   border2: centre (9.93078125, 7.695520833), width 1/8 kg m^2/s    -> pixel 6.51e-5 kg m^2/s
# Distance d of a parted pixel = distance (pixel centres) to the nearest not-parted pixel, scipy.ndimage.distance_transform_edt.
# A pixel whose nearest edge of the window is closer than d could have a nearer black pixel outside the window, so it is left out
# (d must be <= distance to the window edge).
#   python3 border_law.py   (PNGs and results.json to the scratchpad plots/E-border-law)
import os, sys, json, math
import numpy as np
from scipy.ndimage import distance_transform_edt as edt
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker
from matplotlib import font_manager as fm
from matplotlib.colors import ListedColormap, LogNorm
from matplotlib.patches import Rectangle

REPO = '/home/user/SiteTest'
SCR = '/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad'
OUT = os.path.join(SCR, 'plots', 'E-border-law'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(REPO, 'tools', 'fig13'))
import watch_scale as ws

FD = '/mnt/skills/examples/canvas-design/canvas-fonts'
for f in ('InstrumentSerif-Regular.ttf', 'IBMPlexMono-Regular.ttf', 'IBMPlexMono-Bold.ttf'):
    p = os.path.join(FD, f)
    if os.path.exists(p): fm.fontManager.addfont(p)
BG, PANEL, FG = '#0d0f14', '#14171f', '#e6e6e6'
TITLE = dict(family=['Instrument Serif', 'DejaVu Serif'], fontsize=30, color='#f2f2f2')
plt.rcParams.update({'font.family': ['IBM Plex Mono', 'DejaVu Sans'], 'font.size': 14, 'axes.labelsize': 15.5, 'xtick.labelsize': 13.5,
                     'ytick.labelsize': 13.5, 'legend.fontsize': 13, 'figure.facecolor': BG, 'axes.facecolor': PANEL, 'savefig.facecolor': BG,
                     'text.color': FG, 'axes.labelcolor': FG, 'xtick.color': '#cfcfcf', 'ytick.color': '#cfcfcf',
                     'axes.edgecolor': '#6b7080', 'grid.color': '#3a3f4c', 'grid.linewidth': 0.6, 'legend.facecolor': '#1b1f29',
                     'legend.edgecolor': '#4a5060'})
NOTE = dict(fontsize=12.5, color='#b8bcc8')

UNIT = math.sqrt(1 / 9.8)
WATCH = 3000 * UNIT                                   # 958.3 s, the watch of these two stored windows
W300, W1000 = 300 * UNIT, 1000 * UNIT                 # 95.83 s and 319.4 s
TWIN_LOG = math.log(0.1 / 1e-4)                       # ln(1000): growth factor of the twin gap from 1e-4 to 0.1
WIN = {'border3': dict(file='border3_t3000.npy', c=(9.98546875, 7.6834765625), w=1 / 64, wl='1/64', col='#ffd166'),
       'border2': dict(file='border2_t3000.npy', c=(9.93078125, 7.695520833333333), w=1 / 8, wl='1/8', col='#7fd3ff')}
NX, NY = 1920, 1080
def KK(p1, p2): return (6 / 7) * p1 ** 2 - (18 / 7) * p1 * p2 + (24 / 7) * p2 ** 2

def pixel_p(win):
    """p1 of each column, p2 of each row (kg m^2/s) of the stored 1920 x 1080 picture (every second kick of the 3840 x 2160 grid)."""
    c, w = win['c'], win['w']; h = w * 2160 / 3840
    p1 = c[0] + ((2 * np.arange(NX) + .5) / 3840 - .5) * w; p2 = c[1] + (.5 - (2 * np.arange(NY) + .5) / 2160) * h
    return p1, p2

def edge_dist(shape):
    H, W = shape; i, j = np.indices(shape); return np.minimum.reduce([i + 1, H - i, j + 1, W - j]).astype(float)

def log_bins(d, lo=1.0):
    """Distance bins 0.15 decade wide, the first centred on d = 1 px. d takes only the values sqrt(integer) px, so narrower bins
    at small d would hold single values whose medians zigzag with the angle between the band and the pixel grid."""
    e = 10 ** (np.arange(0, math.log10(d.max()) + 0.3, 0.15) - 0.075)
    return [(e[k], e[k + 1]) for k in range(len(e) - 1)]

def bin_stats(d, t, groups, nmin=300):
    rows = []
    for a, b in groups:
        m = (d == a) if a == b else ((d >= a) & (d < b))
        n = int(m.sum())
        if n < nmin: continue
        q = np.percentile(t[m], [16, 50, 84])
        rows.append((float(np.exp(np.log(d[m]).mean())), n, float(q[0]), float(q[1]), float(q[2])))
    return np.array(rows)                              # d_geo_mean, n, q16, median, q84

def fit_lin(x, y):
    """y = a + s x by least squares; returns a, s, standard errors, R^2."""
    A = np.vstack([np.ones_like(x), x]).T; coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    r = y - A @ coef; n = len(x); s2 = (r @ r) / max(n - 2, 1); cov = s2 * np.linalg.inv(A.T @ A)
    return float(coef[0]), float(coef[1]), float(math.sqrt(cov[0, 0])), float(math.sqrt(cov[1, 1])), float(1 - (r @ r) / ((y - y.mean()) @ (y - y.mean())))

def contiguous_ok(rel, ok_tol=0.10):
    """Longest run of consecutive bins whose |relative residual| stays within ok_tol: (first, last) index, or None."""
    best, cur = None, None
    for k, r in enumerate(rel):
        if abs(r) <= ok_tol:
            cur = (cur[0], k) if cur else (k, k)
            if best is None or cur[1] - cur[0] > best[1] - best[0]: best = cur
        else: cur = None
    return best

def analyse(t, s_px, watch):
    """Distance law for the boundary of 'not parted within watch'. Parted = 0 <= t* <= watch."""
    P = (t >= 0) & (t <= watch); d = edt(P); ok = P & (d <= edge_dist(t.shape))
    dv, tv = d[ok], t[ok].astype(float)
    st = bin_stats(dv, tv, log_bins(dv))
    far = st[-3:, 3].mean() if len(st) >= 3 else np.nan          # far-field level: mean of the medians of the three largest-distance bins
    tail = st[-6:, 3]; far_spread = float((tail.max() - tail.min()) / far) if len(st) >= 6 else np.nan   # flat if the last 6 medians agree
    # fit range: d = 1 px up to the last bin whose median is still above 1.25 x the plateau (before the curve flattens)
    above = np.where(st[:, 3] > 1.25 * far)[0]; kmax = int(above.max()) if above.size else len(st) - 1
    fr = st[:kmax + 1]
    a, slope, sa, ss, r2 = fit_lin(np.log(fr[:, 0]), fr[:, 3])     # t* = a - b ln d  ->  slope = -b
    b = -slope
    rel_ln = (fr[:, 3] - (a - b * np.log(fr[:, 0]))) / fr[:, 3]
    # power-law alternative over the same bins: ln t* = c - g ln d
    c, sl2, sc, sg, r2p = fit_lin(np.log(fr[:, 0]), np.log(fr[:, 3])); g = -sl2
    rel_pw = (fr[:, 3] - np.exp(c) * fr[:, 0] ** (-g)) / fr[:, 3]
    # same -ln fit on every pixel in the range (each pixel weighs the same)
    mp = dv < fr[-1, 0] * 10 ** 0.075                 # every pixel up to the upper edge of the last fitted bin
    ap, slp, sap, ssp, r2pix = fit_lin(np.log(dv[mp]), tv[mp])
    nln = contiguous_ok(rel_ln); npw = contiguous_ok(rel_pw)
    dec = lambda r: (float(math.log10(fr[r[1], 0] / fr[r[0], 0])), [float(fr[r[0], 0]), float(fr[r[1], 0])]) if r else (0.0, None)
    return dict(P=P, d=d, ok=ok, dv=dv, tv=tv, st=st, far=float(far), far_spread=far_spread, kmax=kmax, fit_rule_fell_back=bool(not above.size),
                fit=dict(a_s=a, b_s=b, b_se=ss, R2=r2, lyap_1_per_s=1 / b, d_fit_px=[float(fr[0, 0]), float(fr[-1, 0])],
                         decades_fit=float(math.log10(fr[-1, 0] / fr[0, 0])), bins_in_fit=int(len(fr)),
                         rms_rel_resid=float(np.sqrt(np.mean(rel_ln ** 2))), max_abs_rel_resid=float(np.abs(rel_ln).max()),
                         decades_within_10pct=dec(nln)[0], d_range_within_10pct_px=dec(nln)[1],
                         pixel_fit_b_s=-slp, pixel_fit_b_se=ssp, pixel_fit_R2=r2pix, pixels_in_fit=int(mp.sum()), pixel_fit_d_max_px=float(dv[mp].max())),
                power=dict(c=c, gamma=g, gamma_se=sg, R2_log=r2p, rms_rel_resid=float(np.sqrt(np.mean(rel_pw ** 2))),
                           max_abs_rel_resid=float(np.abs(rel_pw).max()),
                           decades_within_10pct=dec(npw)[0], d_range_within_10pct_px=dec(npw)[1]),
                n_parted=int(P.sum()), n_used=int(ok.sum()), n_cut_edge=int((P & ~ok).sum()),
                d_max_px=float(d.max()), median_t_parted=float(np.median(t[P])))

def bar_colormap():
    tt = np.geomspace(ws.T_LO, ws.T_HI, 1024); return ListedColormap(ws.colour(tt, ws.T_HI) / 255)

def watch_colorbar(fig, cax, label):
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=LogNorm(ws.T_LO, ws.T_HI), cmap=bar_colormap()), cax=cax)
    cb.set_label(label, fontsize=13.5)
    cb.set_ticks([0.3, 1, 3, 10, 30, W300, W1000, WATCH]); cb.set_ticklabels(['0.3', '1', '3', '10', '30', '95.8', '319', '958'])
    for v in (W300, W1000): cax.axhline(v, color='w', lw=1.0, alpha=.8)
    return cb

# ============================================================== load and analyse
R, res = {}, dict(watch_s=WATCH, twin_growth_ln=TWIN_LOG)
for k, win in WIN.items():
    t = np.load(os.path.join(SCR, 'deep', win['file'])).astype(np.float32)
    assert t.shape == (NY, NX)
    s_px = win['w'] / NX
    A = analyse(t, s_px, WATCH)
    p1, p2 = pixel_p(win)
    A.update(t=t, s_px=s_px, p1=p1, p2=p2)
    R[k] = A
    res[k] = dict(centre=win['c'], width_kg_m2_s=win['w'], pixel_kg_m2_s=s_px, energy_at_centre_J=KK(*win['c']),
                  share_not_parted=float((t < 0).mean()), n_parted=A['n_parted'], n_used=A['n_used'], n_left_out_near_edge=A['n_cut_edge'],
                  d_max_px=A['d_max_px'], median_t_parted_s=A['median_t_parted'], far_level_t_s=A['far'], far_last6_spread_rel=A['far_spread'],
                  fit_minus_ln=A['fit'], fit_power=A['power'],
                  bins=[dict(d_px=r[0], n=int(r[1]), q16=r[2], median=r[3], q84=r[4]) for r in A['st']])
    # rough bulk rate from the far-field level: the gap grows by 1000 in about t_far, so rate ~ ln(1000)/t_far (ignores any transient)
    res[k]['bulk_rate_from_far_level_1_per_s'] = TWIN_LOG / A['far']; res[k]['bulk_rate_over_1_over_b'] = TWIN_LOG / A['far'] * A['fit']['b_s']
    print(k, json.dumps({kk: (vv if not isinstance(vv, list) else len(vv)) for kk, vv in res[k].items() if kk != 'bins'}, indent=1, default=float))

# ============================================================== E1: 2-D histogram of t* against distance, per window
PXT = [1, 2, 3, 5, 10, 20, 30, 50, 100, 200, 300, 500]
def px_ticks(ax, hi):
    tk = [v for v in PXT if v <= hi]; ax.set_xticks(tk); ax.set_xticklabels([str(v) for v in tk])
    ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())

def e1(k):
    A, win = R[k], WIN[k]; s = A['s_px']; f = A['fit']; pw = A['power']
    fig = plt.figure(figsize=(20, 13), dpi=100)
    ax = fig.add_axes([0.075, 0.345, 0.78, 0.445]); axr = fig.add_axes([0.075, 0.125, 0.78, 0.155], sharex=ax)
    cax = fig.add_axes([0.875, 0.345, 0.016, 0.445])
    lx = np.log10(A['dv']); xe = np.linspace(-0.05, lx.max() + 0.02, 160); ye = np.linspace(0, 1000, 201)
    Hh, _, _ = np.histogram2d(lx, A['tv'], bins=[xe, ye])
    X = 10 ** xe                                                     # cell edges in pixels, drawn on a log axis
    im = ax.pcolormesh(X, ye, np.where(Hh.T > 0, Hh.T, np.nan), norm=LogNorm(1, Hh.max()), cmap='magma', shading='flat')
    ax.set_xscale('log'); axr.set_xscale('log')
    cb = fig.colorbar(im, cax=cax); cb.set_label('number of parted pixels in the cell (log scale)')
    st = A['st']; x = st[:, 0]
    ax.fill_between(x, st[:, 2], st[:, 4], color='#7fd3ff', alpha=.18, lw=0, label='16th to 84th percentile of t* in the bin')
    ax.plot(x, st[:, 3], 'o-', color='#7fd3ff', ms=6, lw=2, label='median t* in the distance bin')
    xf = np.geomspace(f['d_fit_px'][0], f['d_fit_px'][1], 50)
    ax.plot(xf, f['a_s'] - f['b_s'] * np.log(xf), '-', color='#ff5c8a', lw=3,
            label=f"fit  t* = a − b ln d  (d in px):  b = {f['b_s']:.1f} ± {f['b_se']:.1f} s   →  1/b = {1 / f['b_s']:.4f} 1/s")
    ax.plot(xf, np.exp(pw['c']) * xf ** (-pw['gamma']), '--', color='#9bff8a', lw=2.4,
            label=f"other fit  t* = C d^(−γ) :  γ = {pw['gamma']:.3f} ± {pw['gamma_se']:.3f}")
    xend = f['d_fit_px'][1] * 10 ** 0.075                             # upper edge of the last fitted bin
    ax.axvspan(X[0], xend, color='w', alpha=0.04, lw=0)
    ax.axvline(xend, color='#c0c4d0', lw=1.2, ls=':')
    ax.text(xend * 1.03, 560, 'end of the fit range:\nbeyond it the median is\nwithin 1.25 × the far-field level', va='top', fontsize=12, color='#c0c4d0')
    flat = A['far_spread'] < 0.15
    farlab = (f"far-field level {A['far']:.1f} s (mean median of the 3 farthest bins; flat)" if flat else
              f"far-field level {A['far']:.1f} s (mean median of the 3 farthest bins; NOT flat, still falling)")
    for v, lab in ((WATCH, 'end of the watch 958.3 s (3000 units): later partings are black'), (W1000, '319.4 s (1000 units)'),
                   (W300, '95.83 s (300 units)'), (A['far'], farlab)):
        pl = v == A['far']
        ax.axhline(v, color='#ffd166' if pl else '#ffffff', lw=1.1, ls='--', alpha=.7)
        ax.text(X[-1] / 1.02, v - 8 if pl else v + 6, lab, ha='right', va='top' if pl else 'bottom', fontsize=12, color='#ffd166' if pl else '#ffffff',
                bbox=dict(facecolor=BG, alpha=.6, lw=0, pad=1))
    ax.set_ylim(0, 1000); ax.set_xlim(X[0], X[-1])
    ax.set_ylabel('parting time t* of the twin (s)')
    ax.legend(loc='upper center', bbox_to_anchor=(0.45, 0.83), framealpha=.9)
    plt.setp(ax.get_xticklabels(), visible=False)
    sec = ax.secondary_xaxis('top', functions=(lambda u: u * s, lambda u: u / s))
    sec.set_xlabel('distance d in momentum (kg m²/s, log axis)', labelpad=8)
    fr = st[:A['kmax'] + 1]; xr = fr[:, 0]
    rl = 100 * (fr[:, 3] - (f['a_s'] - f['b_s'] * np.log(fr[:, 0]))) / fr[:, 3]
    rp = 100 * (fr[:, 3] - np.exp(pw['c']) * fr[:, 0] ** (-pw['gamma'])) / fr[:, 3]
    axr.axhspan(-10, 10, color='w', alpha=.06, lw=0); axr.axhline(0, color='#888', lw=1)
    axr.plot(xr, rl, 'o-', color='#ff5c8a', lw=2, ms=6, label='−ln law')
    axr.plot(xr, rp, 's--', color='#9bff8a', lw=2, ms=5, label='power law')
    axr.text(X[-1] / 1.02, 10.5, '±10 % band (shaded)', fontsize=11.5, color='#b8bcc8', va='bottom', ha='right')
    axr.set_ylabel('median − fit\n(% of median)'); axr.legend(loc='lower right', ncol=2, framealpha=.9)
    lim = max(15, np.nanmax(np.abs(np.r_[rl, rp])) * 1.15); axr.set_ylim(-lim, lim)
    px_ticks(axr, X[-1])
    axr.set_xlabel('distance d to the nearest not-parted pixel (pixels, log axis;  1 px = %.3g kg m²/s)' % s)
    for a_ in (ax, axr): a_.grid(True, alpha=.5)
    fig.text(0.075, 0.955, f"Parting time against distance to the black region, window {k} (width {win['wl']} kg m²/s)", **TITLE)
    fig.text(0.075, 0.918, f"Each of {A['n_used']:,} parted kicks (of 1920 × 1080) placed by its distance d to the nearest kick not parted within 958.3 s (black).", **NOTE)
    fig.text(0.075, 0.896, "d takes only the values √(integer) px, hence the separate columns at small d. Medians in bins 0.15 decade wide.", **NOTE)
    fig.text(0.075, 0.874, f"Left out: {A['n_cut_edge']:,} parted kicks nearer the window edge than to black (a nearer black kick could lie outside the window).", **NOTE)
    dw = lambda v: f"{v:.2f} decades" if v > 0 else "no two neighbouring bins"
    fig.text(0.075, 0.03, f"Fits on the bin medians, d from {f['d_fit_px'][0]:.0f} to {f['d_fit_px'][1]:.0f} px ({f['decades_fit']:.2f} decades; ± = standard error from the scatter of the medians). "
             f"Same −ln fit on every pixel with d < {xend:.0f} px: b = {f['pixel_fit_b_s']:.1f} s.", **NOTE)
    fig.text(0.075, 0.008, f"−ln law: R² = {f['R2']:.3f}, rms residual {100 * f['rms_rel_resid']:.1f} %, within ±10 % over {dw(f['decades_within_10pct'])}.   "
             f"Power law: rms residual {100 * pw['rms_rel_resid']:.1f} %, within ±10 % over {dw(pw['decades_within_10pct'])}.", **NOTE)
    fn = os.path.join(OUT, f'E1-{k}-tstar-vs-distance.png'); fig.savefig(fn); plt.close(fig); return fn

# ============================================================== E2: histograms of t*, log axis, bars in the fixed colours
def e2():
    fig, axs = plt.subplots(1, 2, figsize=(22, 9.5), dpi=100, sharey=True)
    fig.subplots_adjust(left=0.07, right=0.98, top=0.72, bottom=0.14, wspace=0.06)
    edges = np.geomspace(25, 1000, 91)
    for ax, k in zip(axs, ['border3', 'border2']):
        t = R[k]['t']; v = t[t >= 0]; n_all = t.size
        h, _ = np.histogram(v, edges); frac = 100 * h / n_all
        mid = np.sqrt(edges[:-1] * edges[1:]); cols = ws.colour(mid, ws.T_HI) / 255
        ax.bar(edges[:-1], frac, width=np.diff(edges), align='edge', color=cols, edgecolor=BG, lw=.3)
        ax.set_xscale('log'); ax.set_xlim(25, 1000); ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
        ax.set_xticks([30, 50, 100, 200, 300, 500, 958]); ax.set_xticklabels(['30', '50', '100', '200', '300', '500', '958'])
        for vv, lab in ((W300, '95.83 s\n300 units'), (W1000, '319.4 s\n1000 units'), (WATCH, '958.3 s\nend of watch')):
            ax.axvline(vv, color='w', lw=1.2, ls='--', alpha=.8); ax.text(vv * 0.97, ax.get_ylim()[1] if False else 0, '', fontsize=1)
        med = float(np.median(v)); ax.axvline(med, color='#ff5c8a', lw=2)
        ax.set_title(f"window {k}, width {WIN[k]['wl']} kg m²/s\nnot parted within 958.3 s (black, not drawn): {100 * (t < 0).mean():.2f} % of pixels",
                     fontsize=13.5, color=FG, loc='left', pad=12)
        ax.set_xlabel('parting time t* (s, log axis); bar colour = its fixed Fig. 13 colour')
        ax.grid(True, axis='y', alpha=.5)
        R[k]['hist_med'] = med
    ymax = max(a.get_ylim()[1] for a in axs)
    for ax, k in zip(axs, ['border3', 'border2']):
        ax.set_ylim(0, ymax * 1.08)
        for vv, lab in ((W300, '95.83 s (300 units)'), (W1000, '319.4 s (1000 units)'), (WATCH, '958.3 s (end of watch)')):
            ax.text(vv * (0.98 if vv == WATCH else 1.02), ymax * 1.06, lab, rotation=90, ha='right' if vv == WATCH else 'left', va='top', fontsize=12, color='w',
                    bbox=dict(facecolor=PANEL, alpha=.8, lw=0, pad=1))
        ax.text(R[k]['hist_med'] * 0.97, ymax * 0.97, f"median of\nparted\n{R[k]['hist_med']:.1f} s", color='#ff5c8a', fontsize=12.5, ha='right', va='top',
                bbox=dict(facecolor=PANEL, alpha=.8, lw=0, pad=1))
    axs[0].set_ylabel('share of all pixels of the window per bar (%)\n(90 bars, equal width on the log axis)')
    fig.text(0.07, 0.94, 'How long the twins take to part, in the two deep border windows', **TITLE)
    fig.text(0.07, 0.885, 'Each window: 1920 × 1080 kicks near (p1, p2) = (9.96, 7.69) kg m²/s, energy about 91 J. '
             'Fixed colour scale: light blue at 96 s, green at 300 s, yellow at 958 s, blended between.', **NOTE)
    # the comb: do the peaks stay at the same t* when the bars are made finer or coarser?  (peaks between 45 and 160 s)
    comb = {}
    for k in ['border3', 'border2']:
        t = R[k]['t']; v = t[(t >= 45) & (t <= 160)]; comb[k] = {}
        for nb in (45, 90, 180):
            e = np.geomspace(45, 160, nb + 1); h, _ = np.histogram(v, e); m = np.sqrt(e[1:] * e[:-1])
            comb[k][nb] = [round(float(m[i]), 1) for i in range(2, nb - 2) if h[i] > 1.3 * max(np.median(h[i - 2:i + 3]), 1) and h[i] == h[i - 2:i + 3].max()]
        e = np.arange(45, 160, 0.25); h, _ = np.histogram(v, e); h = h - np.convolve(h, np.ones(41) / 41, 'same')
        ac = np.correlate(h, h, 'full')[len(h) - 1:]; ac /= ac[0]; lag = int(np.argmax(ac[8:200]) + 8)
        comb[k]['autocorr_lag_s'] = lag * 0.25; comb[k]['autocorr_value'] = float(ac[lag])
    res['histogram_comb'] = comb
    fig.text(0.07, 0.855, "The spikes are in the data, not in the binning: with 45, 90 and 180 bars, border3 has peaks near 51, 57, 64 and 77 s each time.", **NOTE)
    fig.text(0.07, 0.828, f"The histogram (0.25 s bars, 45 to 160 s, minus a 10 s running mean) correlates best with itself shifted by "
             f"{comb['border3']['autocorr_lag_s']:.2f} s (border3) and {comb['border2']['autocorr_lag_s']:.2f} s (border2).", **NOTE)
    fn = os.path.join(OUT, 'E2-tstar-histograms.png'); fig.savefig(fn); plt.close(fig); return fn

# ============================================================== E3: crop around the widest black band, fixed scale + distance map
def e3(k):
    A, win = R[k], WIN[k]; t = A['t']; s = A['s_px']
    B = t < 0; db = edt(B); db_ok = np.where(db <= edge_dist(t.shape), db, 0)       # depth inside black, edge-safe
    # the crop must lie whole inside the window around its centre, so a black corner cut by the window edge is not chosen
    db_ok[:113, :] = 0; db_ok[NY - 113:, :] = 0; db_ok[:, :200] = 0; db_ok[:, NX - 200:] = 0
    j0, i0 = np.unravel_index(np.argmax(db_ok), db_ok.shape); depth = float(db_ok[j0, i0])
    cw, ch = 400, 225
    x0 = int(np.clip(i0 - cw // 2, 0, NX - cw)); y0 = int(np.clip(j0 - ch // 2, 0, NY - ch))
    sub = t[y0:y0 + ch, x0:x0 + cw]; img = ws.colour(sub, WATCH).astype(np.uint8)
    # read-back proof: painted pixels equal the colour of their stored t*, opaque by construction (RGB array, no alpha)
    rb = bool(np.array_equal(img, ws.colour(t, WATCH).astype(np.uint8)[y0:y0 + ch, x0:x0 + cw]))
    dsub = A['d'][y0:y0 + ch, x0:x0 + cw]
    p1, p2 = A['p1'], A['p2']; c = win['c']
    ext = [(p1[x0] - s / 2 - c[0]) * 1e3, (p1[x0 + cw - 1] + s / 2 - c[0]) * 1e3,
           (p2[y0 + ch - 1] - s / 2 - c[1]) * 1e3, (p2[y0] + s / 2 - c[1]) * 1e3]
    fig = plt.figure(figsize=(24, 16), dpi=100)
    # thumbnail of the whole window with the crop box
    axt = fig.add_axes([0.035, 0.53, 0.29, 0.30])
    th = ws.colour(t[::4, ::4], WATCH).astype(np.uint8)
    wext = [(p1[0] - s / 2 - c[0]) * 1e3, (p1[-1] + s / 2 - c[0]) * 1e3, (p2[-1] - s / 2 - c[1]) * 1e3, (p2[0] + s / 2 - c[1]) * 1e3]
    axt.imshow(th, extent=wext, interpolation='nearest')
    axt.add_patch(Rectangle((ext[0], ext[2]), ext[1] - ext[0], ext[3] - ext[2], fill=False, ec='#ff5c8a', lw=2.5))
    axt.set_title(f'whole window {k} (1920 × 1080 px); box = crop', fontsize=13, color=FG, loc='left')
    axt.set_xlabel('p1 − %.5f (10⁻³ kg m²/s)' % c[0], fontsize=12.5); axt.set_ylabel('p2 − %.5f (10⁻³ kg m²/s)' % c[1], fontsize=12.5)
    # crop on the fixed scale
    ax = fig.add_axes([0.37, 0.53, 0.53, 0.30]); cax = fig.add_axes([0.915, 0.53, 0.012, 0.30])
    ax.imshow(img, extent=ext, interpolation='nearest', aspect='equal')
    ax.set_title(f'crop 400 × 225 px around the widest black band, fixed Fig. 13 colour scale (black = not parted within 958.3 s)',
                 fontsize=13, color=FG, loc='left')
    ax.set_xlabel('p1 − %.5f (10⁻³ kg m²/s)' % c[0], fontsize=12.5); ax.set_ylabel('p2 − %.5f (10⁻³ kg m²/s)' % c[1], fontsize=12.5)
    watch_colorbar(fig, cax, 'parting time t* (s)')
    # same crop: distance to the nearest black pixel
    ax2 = fig.add_axes([0.37, 0.09, 0.53, 0.30]); cax2 = fig.add_axes([0.915, 0.09, 0.012, 0.30])
    dm = np.where(dsub > 0, dsub, np.nan)
    im2 = ax2.imshow(dm, extent=ext, interpolation='nearest', aspect='equal', cmap='cividis', norm=LogNorm(1, max(2, np.nanmax(dm))))
    ax2.set_facecolor('#000000')
    cs = ax2.contour(np.linspace(ext[0], ext[1], cw), np.linspace(ext[3], ext[2], ch), np.where(dsub > 0, dsub, 0), levels=[3, 10, 30],
                     colors=['#ff5c8a', '#ffffff', '#9bff8a'], linewidths=1.2)
    ax2.clabel(cs, fmt=lambda v: f'{v:.0f} px', fontsize=11)
    ax2.set_title('same crop: distance d of each parted kick to the nearest not-parted kick (black), with lines d = 3, 10, 30 px',
                  fontsize=13, color=FG, loc='left')
    ax2.set_xlabel('p1 − %.5f (10⁻³ kg m²/s)' % c[0], fontsize=12.5); ax2.set_ylabel('p2 − %.5f (10⁻³ kg m²/s)' % c[1], fontsize=12.5)
    cb2 = fig.colorbar(im2, cax=cax2); cb2.set_label(f'distance d (pixels, log scale)\n1 px = {s * 1e6:.3g} × 10⁻⁶ kg m²/s', fontsize=13)
    # profile across the band: median t* by distance, inside the crop only
    axp = fig.add_axes([0.05, 0.09, 0.26, 0.30])
    m = (dsub > 0) & (sub >= 0)
    dd, tt = dsub[m], sub[m]
    st = bin_stats(dd, tt.astype(float), log_bins(dd), nmin=30)
    axp.fill_between(st[:, 0], st[:, 2], st[:, 4], color='#7fd3ff', alpha=.2, lw=0)
    axp.plot(st[:, 0], st[:, 3], 'o-', color='#7fd3ff', ms=5, label='median in the crop (band: 16–84 %)')
    f = A['fit']; xf = np.geomspace(f['d_fit_px'][0], f['d_fit_px'][1], 40)
    axp.plot(xf, f['a_s'] - f['b_s'] * np.log(xf), '-', color='#ff5c8a', lw=2.5, label=f"−ln fit of the whole window, b = {f['b_s']:.0f} s")
    axp.set_xscale('log'); axp.set_ylim(0, 1000); axp.grid(True, alpha=.5)
    axp.axhline(W300, color='w', ls='--', lw=1, alpha=.7); axp.text(1.05, W300 + 8, '95.83 s', fontsize=11.5)
    axp.set_xlabel('distance d to nearest black (pixels, log axis)', fontsize=12.5); axp.set_ylabel('parting time t* (s)', fontsize=12.5)
    axp.legend(fontsize=11.5, loc='upper right', framealpha=.9)
    axp.set_title('t* against d inside this crop', fontsize=13, color=FG, loc='left')
    fig.text(0.035, 0.955, f"The fringe of the widest black band, window {k}", **TITLE)
    fig.text(0.035, 0.915, f"Crop centred on the black pixel farthest from any parted pixel, among those with the whole crop inside the window: "
             f"depth {depth:.0f} px = {depth * s:.3g} kg m²/s, at column {i0}, row {j0}.", **NOTE)
    fig.text(0.035, 0.893, f"Crop columns {x0}–{x0 + cw - 1}, rows {y0}–{y0 + ch - 1} of the 1920 × 1080 picture. 1 px = {s:.3g} kg m²/s.", **NOTE)
    fig.text(0.035, 0.871, f"Read-back: every crop pixel equals the fixed-scale colour of its stored t* ({rb}). The picture is the store, one kick per pixel, no smoothing.", **NOTE)
    fn = os.path.join(OUT, f'E3-{k}-black-band-crop.png'); fig.savefig(fn); plt.close(fig)
    res[k]['crop'] = dict(centre_col_row=[int(i0), int(j0)], depth_px=depth, x0=x0, y0=y0, readback_identical=rb,
                          median_by_d=[dict(d_px=float(r[0]), n=int(r[1]), median=float(r[3])) for r in st])
    return fn

# ============================================================== E4: both windows on one physical distance axis
def e4():
    fig = plt.figure(figsize=(20, 11), dpi=100); ax = fig.add_axes([0.08, 0.12, 0.88, 0.70])
    for k in ['border2', 'border3']:
        A = R[k]; st = A['st']; s = A['s_px']; f = A['fit']; col = WIN[k]['col']
        ax.fill_between(st[:, 0] * s, st[:, 2], st[:, 4], color=col, alpha=.13, lw=0)
        ax.plot(st[:, 0] * s, st[:, 3], 'o-', color=col, ms=6, lw=2,
                label=f"{k} (width {WIN[k]['wl']}, 1 px = {s:.3g} kg m²/s): median t*, band 16–84 %")
        xf = np.geomspace(*f['d_fit_px'], 40)
        ax.plot(xf * s, f['a_s'] - f['b_s'] * np.log(xf), '-', color=col, lw=3.5, alpha=.55,
                label=f"   −ln fit: b = {f['b_s']:.1f} s,  1/b = {1 / f['b_s']:.4f} 1/s,  far-field level {A['far']:.0f} s")
        ax.axvline(s, color=col, ls=':', lw=1.3); ax.text(s * 1.04, 965, f'1 px of {k}', color=col, fontsize=12, va='top', rotation=90)
    ax.set_xscale('log'); ax.set_ylim(0, 1000); ax.grid(True, alpha=.5)
    for v, lab in ((WATCH, '958.3 s end of watch'), (W1000, '319.4 s (1000 units)'), (W300, '95.83 s (300 units)')):
        ax.axhline(v, color='w', ls='--', lw=1, alpha=.6); ax.text(ax.get_xlim()[1] / 1.05, v + 6, lab, ha='right', fontsize=12)
    ax.set_xlabel('distance d to the nearest kick not parted within 958.3 s (kg m²/s, log axis)')
    ax.set_ylabel('parting time t* (s)')
    ax.legend(loc='upper right', bbox_to_anchor=(1.0, 0.93), framealpha=.9)
    fig.text(0.08, 0.93, 'Both windows on one distance axis in momentum: the two curves do not coincide', **TITLE)
    fig.text(0.08, 0.888, 'border3 is a block 1/8 as wide inside border2, at its right edge. Each curve uses the black set its own pixels can resolve (1 px: dotted lines).', **NOTE)
    fig.text(0.08, 0.862, 'The windows differ both in pixel size and in the region they cover; figure E6 separates the two by redrawing border3 at border2\'s pixel size.', **NOTE)
    fn = os.path.join(OUT, 'E4-both-windows-physical-distance.png'); fig.savefig(fn); plt.close(fig); return fn

# ============================================================== E5: the boundary is set by the watch: redo the law at 95.8, 319 and 958 s
def e5():
    fig, axs = plt.subplots(1, 2, figsize=(22, 10), dpi=100, sharey=False)
    fig.subplots_adjust(left=0.06, right=0.98, top=0.77, bottom=0.12, wspace=0.16)
    WS = [(W300, '95.83 s (300 units)', '#7fd3ff'), (W1000, '319.4 s (1000 units)', '#9bff8a'), (WATCH, '958.3 s (3000 units)', '#ffd166')]
    res['watch_dependence'] = {}
    for ax, k in zip(axs, ['border3', 'border2']):
        t = R[k]['t']; rows = []
        for wv, lab, col in WS:
            A = R[k] if wv == WATCH else analyse(t, R[k]['s_px'], wv)
            st, f = A['st'], A['fit']
            ax.fill_between(st[:, 0], st[:, 2] / wv, st[:, 4] / wv, color=col, alpha=.10, lw=0)
            ax.plot(st[:, 0], st[:, 3] / wv, 'o-', color=col, ms=5, lw=2,
                    label=f"watch {lab}: b = {f['b_s']:.1f} s, b / watch = {f['b_s'] / wv:.3f}")
            xf = np.geomspace(*f['d_fit_px'], 30); ax.plot(xf, (f['a_s'] - f['b_s'] * np.log(xf)) / wv, '-', color=col, lw=3.5, alpha=.5)
            rows.append(dict(fit_rule_fell_back=A['fit_rule_fell_back'], watch_s=wv, b_s=f['b_s'], b_se=f['b_se'], b_over_watch=f['b_s'] / wv, a_s=f['a_s'], d_fit_px=f['d_fit_px'],
                             R2=f['R2'], far_level_s=A['far'], black_share=float(1 - A['P'].mean()), n_used=A['n_used']))
        res['watch_dependence'][k] = rows
        ax.set_xscale('log'); ax.grid(True, which='both', alpha=.4); ax.set_ylim(0, 1.05); px_ticks(ax, 500)
        ax.axhline(1, color='w', ls='--', lw=1.1, alpha=.8); ax.text(1.0, 1.01, 't* = end of the watch', fontsize=12, va='bottom')
        ax.set_xlabel('distance d to the nearest kick not parted within the watch (pixels, log axis)')
        ax.set_ylabel('parting time t* divided by the watch length (no unit)')
        ax.set_title(f"window {k} (width {WIN[k]['wl']} kg m²/s): median and 16–84 % band per distance bin", fontsize=13.5, color=FG, loc='left')
        ax.legend(loc='upper right', bbox_to_anchor=(1, 0.95), framealpha=.9, fontsize=12)
    fig.text(0.06, 0.94, 'Move the end of the watch and the black set moves with it: b grows with the watch', **TITLE)
    fig.text(0.06, 0.89, 'Same stored t*, three definitions of black: not parted within 95.83 s, 319.4 s or 958.3 s. For each: distance to black, '
             'and the fit t* = a − b ln d on the bin medians (thick faint lines).', **NOTE)
    fig.text(0.06, 0.865, 'Times are divided by the watch length so the three curves share one axis; b is quoted in seconds.', **NOTE)
    fig.text(0.06, 0.840, 'border3 at 95.83 s: no bin median exceeds 1.25 × the far-field level, so that fit uses every bin (1 to 30 px).', **NOTE)
    fn = os.path.join(OUT, 'E5-slope-against-watch.png'); fig.savefig(fn); plt.close(fig); return fn

# ============================================================== E6: same region, two pixel sizes
def analyse_light(t, watch, nmin):
    P = (t >= 0) & (t <= watch); d = edt(P); ok = P & (d <= edge_dist(t.shape))
    dv, tv = d[ok], t[ok].astype(float); return bin_stats(dv, tv, log_bins(dv), nmin=nmin), int(ok.sum()), float((~P).mean())

def e6():
    t3, t2 = R['border3']['t'], R['border2']['t']; s3, s2 = R['border3']['s_px'], R['border2']['s_px']
    p1, p2 = R['border2']['p1'], R['border2']['p2']; c3, w3 = WIN['border3']['c'], WIN['border3']['w']; h3 = w3 * 9 / 16
    cols = np.where((p1 >= c3[0] - w3 / 2) & (p1 <= c3[0] + w3 / 2))[0]; rows = np.where((p2 >= c3[1] - h3 / 2) & (p2 <= c3[1] + h3 / 2))[0]
    sub2 = t2[rows[0]:rows[-1] + 1, cols[0]:cols[-1] + 1]                        # border2's own kicks over the border3 block: 240 x 135
    curves = {}
    curves['b3'] = analyse_light(t3, WATCH, 100)
    curves['b2sub'] = analyse_light(sub2, WATCH, 30)
    curves['b2'] = analyse_light(t2, WATCH, 100)
    coarse = [analyse_light(t3[o::8, o::8], WATCH, 30) for o in (0, 2, 4, 6)]   # border3 every 8th kick: border2's pixel size
    fig = plt.figure(figsize=(20, 11), dpi=100); ax = fig.add_axes([0.08, 0.12, 0.88, 0.66])
    st = curves['b3'][0]
    ax.fill_between(st[:, 0] * s3, st[:, 2], st[:, 4], color='#ffd166', alpha=.10, lw=0)
    ax.plot(st[:, 0] * s3, st[:, 3], 'o-', color='#ffd166', ms=6, lw=2.2, label=f'border3, all its kicks (1 px = {s3:.3g} kg m²/s): median t*, band 16–84 %')
    for n, (stc, nu, bl) in enumerate(coarse):
        ax.plot(stc[:, 0] * s2, stc[:, 3], 's--', color='#ff9f43', ms=6, lw=1.6, alpha=.9,
                label=f'border3, every 8th kick in each direction (1 px = {s2:.3g} kg m²/s), 4 offsets' if n == 0 else None)
    st = curves['b2sub'][0]
    ax.plot(st[:, 0] * s2, st[:, 3], 'D-', color='#7fd3ff', ms=7, lw=2.4, label='border2, only its own kicks over the border3 block (240 × 135 px)')
    st = curves['b2'][0]
    ax.plot(st[:, 0] * s2, st[:, 3], 'o:', color='#9aa0b0', ms=5, lw=1.6, label='border2, whole window')
    ax.set_xscale('log'); ax.set_ylim(0, 1000); ax.grid(True, alpha=.5)
    for v, lab in ((WATCH, '958.3 s end of watch'), (W1000, '319.4 s (1000 units)'), (W300, '95.83 s (300 units)')):
        ax.axhline(v, color='w', ls='--', lw=1, alpha=.6); ax.text(ax.get_xlim()[1] / 1.05, v + 6, lab, ha='right', fontsize=12)
    for sv, col, lab in ((s3, '#ffd166', '1 px fine'), (s2, '#7fd3ff', '1 px coarse')):
        ax.axvline(sv, color=col, ls=':', lw=1.3); ax.text(sv * 1.04, 940, lab, color=col, fontsize=12, va='top', rotation=90)
    ax.set_xlabel('distance d to the nearest kick not parted within 958.3 s (kg m²/s, log axis)')
    ax.set_ylabel('median parting time t* in the distance bin (s)')
    ax.legend(loc='upper right', bbox_to_anchor=(1.0, 0.90), framealpha=.9)
    m3 = curves['b3'][0]; k8 = int(np.argmin(np.abs(m3[:, 0] - 8)))
    cm = [c[0][0, 3] for c in coarse]
    fig.text(0.08, 0.93, 'Same region, two pixel sizes: coarse pixels miss thin black, so the curve moves to larger d', **TITLE)
    fig.text(0.08, 0.888, f"At d = {s2:.3g} kg m²/s the fine grid gives a median of {m3[k8, 3]:.0f} s (8 fine px); the same block sampled at the coarse pixel gives "
             f"{min(cm):.0f} to {max(cm):.0f} s at 1 coarse px,", **NOTE)
    fig.text(0.08, 0.864, f"and border2's own kicks there give {curves['b2sub'][0][0, 3]:.0f} s. Black share: border3 {100 * curves['b3'][2]:.2f} %, "
             f"border2 over the same block {100 * curves['b2sub'][2]:.2f} %, border3 every 8th kick {min(100 * c[2] for c in coarse):.2f} to {max(100 * c[2] for c in coarse):.2f} %.", **NOTE)
    res['resolution_test'] = dict(border2_subblock_cols=[int(cols[0]), int(cols[-1])], border2_subblock_rows=[int(rows[0]), int(rows[-1])],
        fine_median_at_8px_s=float(m3[k8, 3]), fine_d_px=float(m3[k8, 0]), coarse_medians_at_1px_s=[float(v) for v in cm],
        border2_subblock_median_at_1px_s=float(curves['b2sub'][0][0, 3]), border2_whole_median_at_1px_s=float(curves['b2'][0][0, 3]),
        black_share=dict(border3=curves['b3'][2], border2_subblock=curves['b2sub'][2], border3_every8=[c[2] for c in coarse]),
        median_parted_s=dict(border2_subblock=float(np.median(sub2[sub2 >= 0])), border3=float(np.median(t3[t3 >= 0]))),
        coarse_curves=[[dict(d_px=float(r[0]), n=int(r[1]), median=float(r[3])) for r in c[0]] for c in coarse],
        border2_subblock_curve=[dict(d_px=float(r[0]), n=int(r[1]), median=float(r[3])) for r in curves['b2sub'][0]])
    fn = os.path.join(OUT, 'E6-resolution-test.png'); fig.savefig(fn); plt.close(fig); return fn

files = [e1('border3'), e1('border2'), e2(), e3('border3'), e3('border2'), e4(), e5(), e6()]
res['files'] = files
json.dump(res, open(os.path.join(OUT, 'results.json'), 'w'), indent=1, default=float)
print(json.dumps(res['watch_dependence'], indent=1, default=float))
for f in files: print(f)
