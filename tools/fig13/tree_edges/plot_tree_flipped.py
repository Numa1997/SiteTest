# Fig. 13 tree edges: the flipped tree (energy downward), r1 from 0 to 600 J, continued below 600 J by this session's runs.
# Colour = parting time t* (s), log scale 0.3 ... 958 s as the house picture stack_unrolled_flipped.png; black = never parted.
# Top: r1, every ring 0-600 J (2048 angles). Bottom (log energy): 600-19 200 J, whole rings at 600-4800 J and the trunk windows
# (60 and 120 deg measured; 240 and 300 deg drawn as their exact mirror images, kick p -> -p).
# Usage: python3 plot_tree_flipped.py R1_DIR DATA_DIR OUT.png
import sys, os, glob, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm, LinearSegmentedColormap
from matplotlib import font_manager as fm
FD = '/mnt/skills/examples/canvas-design/canvas-fonts/'
for f in ('InstrumentSerif-Regular.ttf', 'IBMPlexMono-Regular.ttf'):
    if os.path.exists(FD + f): fm.fontManager.addfont(FD + f)
plt.rcParams.update({'font.family': 'IBM Plex Mono', 'font.size': 9, 'text.color': '#ddd', 'axes.labelcolor': '#ddd',
                     'xtick.color': '#bbb', 'ytick.color': '#bbb', 'axes.edgecolor': '#555'})
R1, D, OUT = sys.argv[1:4]
CM = LinearSegmentedColormap.from_list('t', ['#151a3a', '#1f3f8f', '#2f7fd0', '#6fb7e6', '#7fd08a', '#f0e030'])
CM.set_bad('black'); NORM = LogNorm(0.3, 958)
fig = plt.figure(figsize=(14, 15), dpi=130); fig.patch.set_facecolor('#0d0f14')
ax1 = fig.add_axes([.07, .40, .86, .52]); ax2 = fig.add_axes([.07, .07, .86, .30])
for a in (ax1, ax2): a.set_facecolor('black')
# top: r1
for tag in ('rings200', 'rings600'):
    T = np.load(f'{R1}/F_R1_{tag}_tstar_s.npy').astype(float); E = np.load(f'{R1}/F_R1_{tag}_E.npy'); T[T < 0] = np.nan
    dE = np.diff(E).mean(); edges = np.r_[E - dE / 2, E[-1] + dE / 2]; phe = np.linspace(0, 360, T.shape[1] + 1)
    ax1.pcolormesh(phe, edges, np.ma.masked_invalid(T), cmap=CM, norm=NORM, shading='flat', rasterized=True)
ax1.set_ylim(600, 0); ax1.set_xlim(0, 360); ax1.set_xticks(range(0, 361, 45)); ax1.set_ylabel('kick energy E (J), downward')
ax1.set_title('The tree, flipped: run r1, 0 to 600 J, watched 958 s', loc='left', family='Instrument Serif', size=20, color='#eee')
for c in (60, 120, 240, 300): ax1.axvline(c, color='#888', lw=.4, ls=':')
# bottom: this session, log energy
def strip(phi_deg, ts_s, E, half_dex, a):
    lo, hi = E * 10 ** -half_dex, E * 10 ** half_dex; d = np.r_[phi_deg, phi_deg[-1] + (phi_deg[-1] - phi_deg[-2])] if phi_deg.size > 1 else None
    v = ts_s.astype(float); v[v < 0] = np.nan
    a.pcolormesh(d - (d[1] - d[0]) / 2, [lo, hi], np.ma.masked_invalid(v[None, :]), cmap=CM, norm=NORM, shading='flat', rasterized=True)
for E, f in ((600, 'r600_full'), (1200, 's1200'), (2400, 's2400'), (4800, 's4800')):
    r = np.load(f'{D}/{f}.npz'); ts = r['ts'][:, 1]; t = np.where(ts >= 0, ts * r['h'], -1); strip(np.degrees(r['phi']), t, E, .04, ax2)
for E in (600, 1200, 2400, 4800, 9600, 19200):
    for c in (60, 120):
        p = f'{D}/w{E}_{c}.npz'
        if not os.path.exists(p): continue
        r = np.load(p); ts = r['ts'][:, 1]; t = np.where(ts >= 0, ts * r['h'], -1); ph = np.degrees(r['phi'])
        for sh in (0, 180): strip(ph + sh, t, E, .11, ax2)
ax2.set_yscale('log'); ax2.set_ylim(25000, 450); ax2.set_xlim(0, 360); ax2.set_xticks(range(0, 361, 45))
ax2.set_xlabel('spin/fold angle phi (deg): 0 = pure spin, 90 = pure fold'); ax2.set_ylabel('kick energy E (J), downward, log')
ax2.set_title('...and below: this session, 600 to 19 200 J (whole rings to 4800 J; narrow windows around the trunks)', loc='left',
              family='Instrument Serif', size=17, color='#eee')
for c in (60, 120, 240, 300): ax2.axvline(c, color='#888', lw=.4, ls=':')
for E, lab in ((600, '600 J ring'), (1200, '1200 J ring'), (2400, '2400 J ring'), (4800, '4800 J ring'), (9600, '9600 J windows'), (19200, '19 200 J windows')):
    ax2.text(361, E, lab, fontsize=7.5, color='#999', va='center')
cax = fig.add_axes([.55, .975, .38, .009]); cb = fig.colorbar(plt.cm.ScalarMappable(NORM, CM), cax=cax, orientation='horizontal')
cb.set_ticks([0.3, 1, 3, 10, 30, 96, 300, 958]); cb.set_ticklabels(['0.3', '1', '3', '10', '30', '96', '300', '958'])
cb.set_label('parting time t* (s)   [black: never parted in the watch]', color='#ddd')
fig.text(.07, .015, 'Below 600 J the watch is 958 s (r1). Above: the same number of turns (958 s x sqrt(600/E): 678 s at 1200 J ... 169 s at 19 200 J). '
         'Trunks thin like E^-0.87 (Lyapunov, notes/fig13/tree-edges/REPORT.md).\nThe longer watches (to 10 000 s at 80, 200, 600, 2400 J) are running; '
         'their picture is long-watch.png. Script: tools/fig13/tree_edges/plot_tree_flipped.py', fontsize=7.5, color='#999')
fig.savefig(OUT, facecolor=fig.get_facecolor()); print('wrote', OUT)
