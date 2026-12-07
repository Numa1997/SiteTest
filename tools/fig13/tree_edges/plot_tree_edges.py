# Fig. 13 tree edges: one sheet of four panels from the stored runs (nothing recomputed).
# A: the parted kicks of four whole rings, energy upward (log). B: inside the 60 deg trunk, angle offset stretched by E/600, so a
# layer shrinking exactly like 1/E keeps its width on the page. C: trunk width against energy, by kind of parting, with 1/E for scale.
# D: Lyapunov exponent across the 60 deg trunk (where computed). Usage: python3 plot_tree_edges.py DATA_DIR OUT.png
import sys, os, json, glob, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
FD = '/mnt/skills/examples/canvas-design/canvas-fonts/'
for f in ('InstrumentSerif-Regular.ttf', 'IBMPlexMono-Regular.ttf', 'IBMPlexSerif-Regular.ttf'):
    if os.path.exists(FD + f): fm.fontManager.addfont(FD + f)
plt.rcParams.update({'font.family': 'IBM Plex Mono', 'font.size': 8.5, 'axes.titlesize': 15, 'axes.titleweight': 400})
TF = dict(family='Instrument Serif', size=16)
D, OUT = sys.argv[1], sys.argv[2]
INK, RED, ORA, BLU, GRY = '#1b1b1b', '#c8362d', '#e39a2d', '#2f6db3', '#9a9a9a'
fig, ax = plt.subplots(2, 2, figsize=(12.5, 10), dpi=150, layout='constrained'); fig.get_layout_engine().set(h_pad=.15, w_pad=.15); fig.patch.set_facecolor('#fbfaf7')
for a in ax.ravel(): a.set_facecolor('#fbfaf7')

# A: whole rings
a = ax[0, 0]
for E, f in ((600, 'r600_full'), (1200, 's1200'), (2400, 's2400'), (4800, 's4800')):
    r = np.load(f'{D}/{f}.npz'); ts = r['ts'][:, 1]; pt = ts >= 0; phi = np.degrees(r['phi'])
    a.scatter(phi[pt], np.full(pt.sum(), E), c=ts[pt] / r['nstep'], cmap='autumn', vmin=0, vmax=1, s=14, lw=0)
    a.text(180, E * 1.07, f'{pt.sum()} of 2048 parted', ha='center', va='bottom', fontsize=7.5, color=GRY)
for c in (60, 120, 240, 300): a.axvline(c, color=GRY, lw=.6, ls=':')
a.set_yscale('log'); a.set_xlim(0, 360); a.set_xticks([0, 60, 120, 180, 240, 300, 360]); a.set_ylim(420, 6500)
a.set_xlabel('kick angle on the ring, phi (deg)'); a.set_ylabel('kick energy E (J)')
a.set_title('A. Where twins part, whole rings', loc='left', **TF)
a.text(3, 470, 'colour: parting time / watch (yellow = late); empty paper = never parted', fontsize=7.5, color=GRY, va='bottom')

# B: inside the 60 deg trunk, offset x E/600
a = ax[0, 1]; Es = (600, 1200, 2400, 4800, 9600, 19200)
for k, E in enumerate(Es):
    try: r = np.load(f'{D}/w{E}_60.npz')
    except FileNotFoundError: continue
    ts = r['ts']; pt = ts[:, 1] >= 0; R = np.where(pt, ts[:, 1] / np.maximum(ts[:, 0], 1), np.nan)
    x = (np.degrees(r['phi']) - 60) * E / 600
    for m, col in ((R < 2.5, RED), ((R >= 2.5) & (R <= 5), ORA), (R > 5, BLU)):
        a.scatter(x[m], np.full(m.sum(), k), color=col, s=5, lw=0, marker='|' if False else 'o')
    a.plot([(r['lo'] - 60) * E / 600, (r['hi'] - 60) * E / 600], [k - .32] * 2, color=GRY, lw=.8)
a.set_yticks(range(len(Es))); a.set_yticklabels([f'{E} J' for E in Es]); a.set_xlim(-8.5, 8.5)
a.set_xlabel('(phi - 60 deg) x E / 600 J   (a 1/E layer keeps its width here)')
a.set_title('B. Inside the 60 deg trunk, stretched by E', loc='left', **TF)
for lab, col, y in (('fast: gap grows by a factor (chaos)', RED, -1.0), ('mixed', ORA, -1.4), ('drift: gap grows by an amount (regular)', BLU, -1.8)):
    a.text(-8.2, y, lab, color=col, fontsize=7.5, va='center')
a.text(8.2, -1.0, 'grey bar = window measured', fontsize=7.5, color=GRY, ha='right', va='center')
a.set_ylim(-2.1, 5.5)

# C: width against energy
a = ax[1, 0]; S = json.load(open(f'{D}/windows_summary.json'))['windows']
def width(E, k):
    w = [S[f'{E}_{c}'] for c in (60, 120) if f'{E}_{c}' in S]
    if len(w) < 2: return None, None
    v = sum(x['width_deg'][k] if k != 'chaos' else x['width_deg']['fast'] + x['width_deg']['mixed'] for x in w)
    n = sum(x['counts'][k] if k != 'chaos' else x['counts']['fast'] + x['counts']['mixed'] for x in w)
    return v, v / np.sqrt(max(n, 1))
for k, col, lab in (('all', INK, 'all parted'), ('chaos', RED, 'fast + mixed (exponential parting)'), ('drift', BLU, 'drift (linear parting)')):
    pts = [(E,) + width(E, k) for E in Es if width(E, k)[0]]
    E_, w_, e_ = np.array(pts).T; a.errorbar(E_, w_, e_, color=col, marker='o', ms=4, lw=1.2, capsize=2, label=lab)
LS = f'{D}/lyap_summary.json'
if os.path.exists(LS):
    L = json.load(open(LS))['by_energy']; pts = [(int(E), v['width_deg'], v['err_deg']) for E, v in L.items() if len(v['trunks']) == 2]
    if pts:
        E_, w_, e_ = np.array(pts).T; a.errorbar(E_, w_, e_, color='#6b2d8f', marker='s', ms=4, lw=1.2, capsize=2, label='Lyapunov exponent > threshold')
e = np.array([500, 25000]); a.plot(e, 5.8 * 600 / e, color=GRY, ls='--', lw=1, label='slope of 1/E')
a.set_xscale('log'); a.set_yscale('log'); a.set_xlabel('kick energy E (J)'); a.set_ylabel('trunk width, 60 + 120 deg (deg)')
a.legend(frameon=False, fontsize=7.5, loc='lower left'); a.set_title('C. How fast the trunks thin', loc='left', **TF)
a.text(3000, 0.215, 'drift band stops thinning at 0.29 deg', fontsize=7.5, color=BLU, ha='left', va='top')

# D: Lyapunov exponent across the trunk
a = ax[1, 1]; cm = plt.get_cmap('viridis'); any_ = False
for k, E in enumerate(Es):
    try: r = np.load(f'{D}/L{E}_60.npz')
    except FileNotFoundError: continue
    any_ = True; x = (np.degrees(r['phi']) - 60) * E / 600; lam = np.clip(r['lam_full'] / r['pscale'], 1e-4, None)
    a.semilogy(x, lam, '.', ms=2.2, color=cm(k / 5), label=f'{E} J')
if any_:
    a.set_xlim(-8.5, 8.5); a.set_ylim(1e-4, 10); a.legend(frameon=False, fontsize=7.5, markerscale=4, loc='upper right')
    try: a.axhline(json.load(open(LS))['threshold'], color=GRY, ls=':', lw=.8)
    except Exception: pass
else: a.text(.5, .5, 'Lyapunov run still going', transform=a.transAxes, ha='center')
a.set_xlabel('(phi - 60 deg) x E / 600 J'); a.set_ylabel('Lyapunov exponent / sqrt(E/600 J)  (1/s)')
a.set_title('D. Chaos measured directly', loc='left', **TF)
if any_: a.text(-8.2, 2.5e-4, 'regular: about 0.003 /s (should fall to 0 with longer watch)\nchaotic: about 3 /s', fontsize=7.5, color=GRY)
fig.text(.01, -.012, 'Fig. 13 tree edges, 7 Dec 2026. Equal rods 1 kg, 1 m; g = 9.8 m/s^2. Twin 1e-4 rad, gap 0.1. Watch = turns of 958 s at 600 J. '
         'Data: notes/fig13/tree-edges/data. Script: tools/fig13/tree_edges/plot_tree_edges.py', fontsize=6.5, color=GRY)
fig.savefig(OUT, facecolor=fig.get_facecolor(), bbox_inches='tight', pad_inches=.25); print('wrote', OUT)
