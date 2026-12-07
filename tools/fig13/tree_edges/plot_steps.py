# Fig. 13 tree edges: everything done before the long watches, one panel per step, in the order it was done (7 Dec 2026).
# Reads only stored data (notes/fig13/tree-edges/data, r1 arrays from the site store). Usage: python3 plot_steps.py DATA R1 OUT.png
import sys, os, json, math, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
FD = '/mnt/skills/examples/canvas-design/canvas-fonts/'
for f in ('InstrumentSerif-Regular.ttf', 'IBMPlexMono-Regular.ttf'):
    if os.path.exists(FD + f): fm.fontManager.addfont(FD + f)
plt.rcParams.update({'font.family': 'IBM Plex Mono', 'font.size': 8.5})
D, R1, OUT = sys.argv[1:4]
RED, BLU, ORA, PUR, GRY, INK = '#c8362d', '#2f6db3', '#e39a2d', '#6b2d8f', '#8a8a8a', '#1b1b1b'
fig, ax = plt.subplots(4, 2, figsize=(14, 24), dpi=130); fig.patch.set_facecolor('#fbfaf7'); ax = ax.ravel()
import textwrap
def title(a, n, t, sub):
    lines = textwrap.wrap(sub.replace('\n', ' '), 74)
    a.set_title(f'{n}. {t}', loc='left', family='Instrument Serif', size=17, pad=8 + 11 * len(lines))
    a.text(0, 1.015, '\n'.join(lines), transform=a.transAxes, fontsize=7.6, color='#555', va='bottom')
for a in ax: a.set_facecolor('#fbfaf7')

# 1. 600 J against r1, start by start
a = ax[0]; r = np.load(f'{D}/r600_full.npz'); E1 = np.load(f'{R1}/F_R1_rings600_E.npy'); T1 = np.load(f'{R1}/F_R1_rings600_tstar_s.npy')[np.argmin(abs(E1 - 600))]
t = np.where(r['ts'][:, 1] >= 0, r['ts'][:, 1] * r['h'], -1); both = (t >= 0) & (T1 >= 0)
a.loglog(T1[both], t[both], 'o', ms=4, color=INK, mfc='none'); a.plot([0.3, 2000], [0.3, 2000], color=GRY, lw=.8, ls='--')
for v in t[(t >= 0) & (T1 < 0)]: a.axhline(v, color=RED, lw=.8); 
for v in T1[(T1 >= 0) & (t < 0)]: a.axvline(v, color=BLU, lw=.8)
a.set_xlabel('r1 (Kaggle GPU): parting time (s)'); a.set_ylabel('this session (CPU): parting time (s)'); a.set_xlim(.3, 2000); a.set_ylim(.3, 2000)
title(a, 1, 'Check: my CPU line repeats r1 at 600 J', '87 starts parted in both: 85 identical to < 1 ms, 2 differ. Red lines: 3 starts only I saw part\n'
      '(late: 684-794 s, r1 did not follow them). Blue: 1 only r1 saw. Share 4.39 % (mine) vs 4.30 % (r1).')

# 2. why 60 degrees: the ring, the edge, and where 600 J parts
a = ax[1]; ph = np.linspace(0, 2 * np.pi, 721); a.plot(np.cos(ph), np.sin(ph), color=GRY, lw=.8)
for c in (60, 120, 240, 300): a.plot([0, 1.25 * math.cos(math.radians(c))], [0, 1.25 * math.sin(math.radians(c))], color=GRY, lw=.6, ls=':')
a.fill_between([-1.3, 1.3], [-1.3 * math.sqrt(3), 1.3 * math.sqrt(3)], [1.3 * math.sqrt(3), -1.3 * math.sqrt(3)], color='#e8eef8', zorder=0)
pt = t >= 0; pp = r['phi'][pt]; a.scatter(np.cos(pp) * 1.0, np.sin(pp) * 1.0, s=14, color=RED, zorder=3)
a.text(.0, .55, 'fold wins:\nthe elbow whips\nthrough', ha='center', fontsize=8, color=INK); a.text(.95, 0, 'spin wins:\nstraight stick,\none body', ha='center', fontsize=8, color=BLU)
a.text(-.95, 0, 'spin wins', ha='center', fontsize=8, color=BLU); a.text(0, -.6, 'fold wins', ha='center', fontsize=8, color=INK)
a.text(1.27 * .5, 1.27 * .866, '60 deg', fontsize=8); a.set_aspect('equal'); a.set_xlim(-1.35, 1.35); a.set_ylim(-1.35, 1.35)
a.set_xlabel('spin part X / sqrt(E)'); a.set_ylabel('fold part Y / sqrt(E)')
title(a, 2, 'Why 60 degrees: the edge of the gravity-free rod', 'Without gravity a kick folds the elbow through iff E > 3L^2/4, i.e. |Y| > sqrt3 |X| (blue: stays straight).\n'
      'The edge is the 4 lines at 60/120/240/300 deg at every energy. Red: all 90 kicks that parted at 600 J (r1 watch).')

# 3. four whole rings, share against energy
a = ax[2]; E = np.array([600, 1200, 2400, 4800.]); n = np.array([90, 45, 27, 14.]); s = n / 2048
a.errorbar(E, 100 * s, 100 * np.sqrt(n) / 2048, fmt='o', color=INK, capsize=3, label='measured (whole rings, 2048 starts)')
e = np.geomspace(500, 6000); a.plot(e, 100 * 27.5 / e, color=GRY, ls='--', label='27.5 J / E  (my first claim; WITHDRAWN)')
a.plot(e, 100 * (0.036026 + 486.688 * e ** -1.73), color=ORA, label="r1's floor fit (3.6 %): rejected")
a.set_xscale('log'); a.set_yscale('log'); a.set_xlabel('kick energy E (J)'); a.set_ylabel('share of the ring parted (%)'); a.legend(frameon=False, fontsize=7.5)
title(a, 3, 'First test above 600 J: four whole rings', 'Floor fit predicted 74 parted starts at 4800 J; measured 14. Too few counts to fix the law;\n'
      'watch scaled (same turns), gap scaled with sqrt(E). Coarse step here: drift up to 1.5 %.')

# 4. step check
a = ax[3]; f = np.load(f'{D}/s4800.npz'); hh = np.load(f'{D}/s4800_half.npz'); ph = np.degrees(f['phi'])
for z, col, lab, y in ((f, RED, 'step 0.295 ms', 1), (hh, BLU, 'step 0.147 ms (half)', 0)):
    m = z['ts'][:, 1] >= 0; a.plot(ph[m], np.full(m.sum(), y), '|', ms=18, mew=2, color=col, label=f'{lab}: {m.sum()} parted, drift max {100 * z["drift"].max():.2f} %')
a.set_ylim(-1, 2); a.set_yticks([]); a.set_xlim(0, 360); a.set_xticks(range(0, 361, 60)); a.set_xlabel('angle phi (deg), 4800 J ring'); a.legend(frameon=False, fontsize=7.5, loc='upper center')
title(a, 4, 'Step check at 4800 J: halve the step', '14 vs 13 parted, 11 the same starts, 3 at trunk edges flip. Energy drift 1.5 % -> 0.05 %.\n'
      'Everything from here on uses the half step.')

# 5. trunk windows: the two ways of parting
a = ax[4]; Rall = []
for E_ in (600, 1200, 2400, 4800, 9600, 19200):
    for c in (60, 120):
        p = f'{D}/w{E_}_{c}.npz'
        if os.path.exists(p):
            w = np.load(p); ts = w['ts']; m = ts[:, 1] >= 0; Rall.append(ts[m, 1] / np.maximum(ts[m, 0], 1))
Rall = np.concatenate(Rall); bins = np.geomspace(1, 12, 40); a.hist(Rall, bins, color=GRY)
a.axvspan(1, 2.5, color=RED, alpha=.15); a.axvspan(2.5, 5, color=ORA, alpha=.15); a.axvspan(5, 12, color=BLU, alpha=.15); a.set_xscale('log')
a.text(1.5, a.get_ylim()[1] * .9, 'fast\n(chaos)', color=RED, ha='center', va='top'); a.text(3.5, a.get_ylim()[1] * .9, 'mixed', color=ORA, ha='center', va='top')
a.text(8, a.get_ylim()[1] * .9, 'drift\n(regular)', color=BLU, ha='center', va='top')
a.set_xlabel('t(gap 0.1) / t(gap 0.01)\n(exponential growth ~1.5; linear growth = 10)'); a.set_ylabel('parted starts')
title(a, 5, 'Trunk windows: two ways twins part', '12 windows, 768 starts each, 600-19 200 J, half step. Gap growing by a factor = chaos;\n'
      'gap growing by an amount = two regular motions slowly drifting apart (not chaos).')

# 6. Lyapunov histogram
a = ax[5]; L = json.load(open(f'{D}/lyap_summary.json')); hb = np.array(L['histogram']['edges']); hc = np.array(L['histogram']['counts'])
a.bar(hb[:-1], hc, width=np.diff(hb), align='edge', color=[RED if x > L['threshold'] else BLU for x in hb[:-1]])
a.axvline(L['threshold'], color=INK, ls=':', lw=1); a.set_xscale('log'); a.set_xlabel('Lyapunov exponent / sqrt(E/600 J)  (1/s)'); a.set_ylabel('starts')
ct = L['cross_total']; a.text(2e-4, max(hc) * .95, 'parting test -> Lyapunov:\n' + '\n'.join(f"  {k}: {v[0]} chaotic, {v[1]} regular" for k, v in ct.items()), fontsize=7.3, va='top')
title(a, 6, 'Chaos measured directly: Lyapunov exponent', '9216 starts. Two humps 1000x apart, empty gap between: regular (blue) and chaotic (red).\n'
      '"drift" was mostly regular; no start that never parted is chaotic.')

# 7. the answer: chaotic width against energy
a = ax[6]; be = L['by_energy']; Es = sorted(int(k) for k in be); W = np.array([be[str(e)]['width_deg'] for e in Es]); Er = np.array([be[str(e)]['err_deg'] for e in Es])
a.errorbar(Es, W, Er, fmt='s', color=PUR, capsize=3, label='chaotic width (Lyapunov), 60 + 120 deg trunks')
fb = L['fit']; x = np.geomspace(500, 25000); A = np.exp(np.mean(np.log(W) - fb['exponent'] * np.log(Es)))
a.plot(x, A * x ** fb['exponent'], color=PUR, lw=1, label=f"fit: E^({fb['exponent']:.3f} +- {fb['stderr']:.3f}), chi2 {fb['chi2']:.1f}/{fb['dof']}")
a.plot(x, W[0] * Es[0] / x, color=GRY, ls='--', label='1/E (first-order theory): excluded, 6.4 sigma')
a.set_xscale('log'); a.set_yscale('log'); a.set_xlabel('kick energy E (J)'); a.set_ylabel('width (deg)'); a.legend(frameon=False, fontsize=7.5)
title(a, 7, 'The answer: the trunks thin like E^-0.87, never stop', 'Chaotic share of a ring: 2.43 % (600 J), 0.37 % (4800 J), 0.12 % (19 200 J).\n'
      'Per doubling of E the chaos keeps 0.55 of its width. No floor.')

# 8. the finger that was not
a = ax[7]; z = np.load(f'{D}/finger1200_84.npz'); ph = np.degrees(z['phi']); ts = z['ts']
a.plot(ph, np.where(ts[:, 0] >= 0, 1, 0), drawstyle='steps-mid', color=ORA, label='twins reached gap 0.01')
a.plot(ph, np.where(ts[:, 1] >= 0, 1, 0) - .02, drawstyle='steps-mid', color=RED, label='twins reached gap 0.1 (parted): none')
a.axvline(84.9, color=GRY, ls=':'); a.text(85.1, .5, 'the coarse ring\nrun had 1 parted\nstart here', fontsize=7.5, color=GRY)
a.set_ylim(-.2, 1.3); a.set_yticks([0, 1]); a.set_yticklabels(['no', 'yes']); a.set_xlabel('angle phi (deg), 1200 J'); a.legend(frameon=False, fontsize=7.5, loc='upper left')
title(a, 8, 'The "finger" at 84.9 deg: an artefact', '1024 starts 80-90 deg at the fine step: none parted. A 0.2 deg strip drifts a little (gap 0.01)\n'
      'without parting. The single parted start came from the coarse step.')
fig.tight_layout(h_pad=2.5, w_pad=3, rect=(0, .01, 1, 1)); fig.text(.01, .002, 'Fig. 13 tree edges, 7 Dec 2026: every step before the long watches, in order. Data notes/fig13/tree-edges/data; '
                                      'script tools/fig13/tree_edges/plot_steps.py; full text notes/fig13/tree-edges/derivation.md', fontsize=7, color=GRY)
fig.savefig(OUT, facecolor=fig.get_facecolor()); print('wrote', OUT)
