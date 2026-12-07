# Fig. 13 tree edges: the long watches as they run. For each energy ring (long/E<E>/): left, every start that has parted, at its
# angle (x) and its parting time (y, downward, log); right, the share of the ring parted against watch time.
# Reads the saved chunks only. Usage: python3 plot_long.py LONG_DIR OUT.png
import sys, os, glob, json, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
FD = '/mnt/skills/examples/canvas-design/canvas-fonts/'
for f in ('InstrumentSerif-Regular.ttf', 'IBMPlexMono-Regular.ttf'):
    if os.path.exists(FD + f): fm.fontManager.addfont(FD + f)
plt.rcParams.update({'font.family': 'IBM Plex Mono', 'font.size': 9})
L, OUT = sys.argv[1:3]; Es = [600, 200, 80, 2400]; COL = {80: '#7a3db8', 200: '#2f6db3', 600: '#c8362d', 2400: '#e39a2d'}
R1 = {80: 0.50, 200: 0.084, 600: 0.043}                    # r1 share parted by 958 s (brief; falloff_fit.json)
fig = plt.figure(figsize=(14, 9), dpi=130); fig.patch.set_facecolor('#fbfaf7')
gs = fig.add_gridspec(2, 3, width_ratios=[1, 1, 1.1]); axs = [fig.add_subplot(gs[i // 2, i % 2]) for i in range(4)]; axr = fig.add_subplot(gs[:, 2])
for a, E in zip(axs, Es):
    a.set_facecolor('black'); d = f'{L}/E{E}'; a.set_title(f'{E} J', loc='left', family='Instrument Serif', size=17)
    a.set_xlim(0, 360); a.set_xticks(range(0, 361, 60)); a.set_yscale('log'); a.set_ylim(10000, 0.3)
    a.set_xlabel('angle phi (deg)'); a.set_ylabel('parting time (s), downward')
    full = sorted(f for f in glob.glob(f'{d}/chunk_*.npz') if not f.endswith('_ts.npz'))
    if not full: a.text(180, 30, 'waiting to start', color='#aaa', ha='center'); continue
    z = np.load(full[-1]); ts = z['ts'][:, 1]; pt = ts >= 0; t = ts[pt] * float(z['h']); phi = np.degrees(z['phi'])[pt]
    a.scatter(phi, t, s=3, c=np.log10(t), cmap='autumn_r', vmin=-0.5, vmax=4, lw=0)
    tend = float(z['t_end_s']); a.axhspan(tend, 10000, color='#333', alpha=.6, lw=0); a.axhline(958, color='#6fb7e6', lw=.8, ls='--')
    a.text(3, 958 * .8, 'r1 stopped here (958 s)', color='#6fb7e6', fontsize=7.5)
    if tend < 10000: a.text(180, np.sqrt(tend * 10000), f'not yet watched (run at {tend:.0f} s)', color='#bbb', ha='center', fontsize=8)
    for c in (60, 120, 240, 300): a.axvline(c, color='#555', lw=.4, ls=':')
for E in Es:
    p = f'{L}/E{E}/progress.jsonl'
    if not os.path.exists(p): continue
    rows = [json.loads(x) for x in open(p)]
    z = sorted(f for f in glob.glob(f'{L}/E{E}/chunk_*.npz') if not f.endswith('_ts.npz'))
    if z:
        zz = np.load(z[-1]); ts = zz['ts'][:, 1]; t = np.sort(ts[ts >= 0] * float(zz['h'])); n = ts.size
        tt = np.r_[t, float(zz['t_end_s'])]; ss = np.r_[np.arange(1, t.size + 1), t.size] / n
        axr.step(tt, 100 * ss, where='post', color=COL[E], lw=1.6, label=f'{E} J')
    if E in R1: axr.plot([958], [100 * R1[E]], 'o', mfc='white', mec=COL[E], ms=7)
axr.set_xscale('log'); axr.set_yscale('log'); axr.set_xlim(0.3, 10000); axr.set_ylim(1, 100); axr.axvline(958, color='#6fb7e6', lw=.8, ls='--')
axr.set_xlabel('watch time (s)'); axr.set_ylabel('share of the ring that has turned unstable (%)'); axr.legend(frameon=False, loc='upper left')
axr.set_title('How much of the stable region is lost\nas we watch longer', loc='left', family='Instrument Serif', size=17)
axr.text(1000, 1.2, 'open circles: r1 at 958 s', fontsize=7.5, color='#777')
fig.text(.01, .005, 'Whole rings, 2048 kick angles, every start watched to the end (no neighbour rule). Twin 1e-4 rad, gap 0.1 (as r1); step 0.4167 ms '
         '(half r1) up to 600 J. State saved every 500 s: notes/fig13/tree-edges/long. Script: tools/fig13/tree_edges/plot_long.py', fontsize=7, color='#888')
fig.tight_layout(rect=(0, .02, 1, 1)); fig.savefig(OUT, facecolor=fig.get_facecolor()); print('wrote', OUT)
