# Fig. 13, big-space plots session (5 December 2026): a window of the energy stack of kicks (rings_cpu.py W ...), painted only from its stored
# arrays. Flipped like the tree: energy downward. Every start is one whole block of sc x sc pixels (no smoothing, no resampling).
#   python3 paint_window.py RUNDIR OUT.png "title" [sc]
# Colour: tools/fig13/watch_scale.py (the fixed Fig. 13 scale); black = not parted within the watch of that start.
import sys, os, json, math
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tools', 'fig13')); import watch_scale as S
RUN, OUT, TITLE = sys.argv[1], sys.argv[2], sys.argv[3]; sc = int(sys.argv[4]) if len(sys.argv) > 4 else 2
E = np.load(os.path.join(RUN, 'E.npy')); phi = np.degrees(np.load(os.path.join(RUN, 'phi.npy'))); A = json.load(open(os.path.join(RUN, 'A.json'))); STEP = A['step_s']
if os.path.exists(os.path.join(RUN, 'tstar_s.npy')):
    T = np.load(os.path.join(RUN, 'tstar_s.npy')).astype(float); WATCH = np.load(os.path.join(RUN, 'watch_s.npy')).astype(float); WS = float(WATCH.max())
    WLAB = ('watched to 958 s (3000 units): every start to 95.8 s, then EVERY start still together on to 958 s' if os.environ.get('TAIL_ALL') == '1' else
            'watched to 958 s (3000 units) by the tail method: every start to 95.8 s, then every start still together with a parted start within 8 grid points on to 958 s')
else:
    TS = np.load(os.path.join(RUN, 'A_tsteps.npy')); T = np.where(TS[..., 1] >= 0, TS[..., 1] * STEP, -1.0); WATCH = np.full(T.shape, A['watch_s']); WS = A['watch_s']
    WLAB = 'watched to 95.8 s (300 units) only so far: the late colours (after 96 s) are still missing'
nE, nphi = T.shape; dE = E[1] - E[0]; dp = phi[1] - phi[0]; RGB = S.colour(T, WS).round().astype(np.uint8)
EQ = os.environ.get('EQ') == '1'          # contrast view: colour by rank of t* among this window's parted starts (equal area per colour)
if EQ:
    pm = (T >= 0) & (T <= WATCH * (1 + 1e-9)); v = np.sort(T[pm]); rk = np.searchsorted(v, T[pm], side='right') / max(v.size, 1)
    RGB = np.zeros(T.shape + (3,), np.uint8); RGB[pm] = S.LUT[np.clip((rk * 255).round().astype(int), 0, 255)]
    QT = np.percentile(v, [0, 10, 25, 50, 75, 90, 100])
    WLAB = WLAB + '. CONTRAST VIEW: colours are ranks of t* within this window (equal area per colour), not the fixed scale'
L, R_, Tp, B = 110, 60, 150, 120; Wpx, Hpx = nphi * sc, nE * sc; FW, FH = L + Wpx + R_, Tp + Hpx + B; BG = '#0b0b12'
fig = plt.figure(figsize=(FW / 100, FH / 100), dpi=100, facecolor=BG); ax = fig.add_axes([L / FW, B / FH, Wpx / FW, Hpx / FH])
ax.set_xlim(phi[0] - dp / 2, phi[-1] + dp / 2); ax.set_ylim(E[-1] + dE / 2, E[0] - dE / 2); ax.set_facecolor('k')      # axes, ticks and labels by matplotlib ...
for sp in ax.spines.values(): sp.set_position(('outward', 2)); sp.set_color('#888')
ax.set_xlabel('spin/fold angle φ (degrees)', color='w', fontsize=13); ax.set_ylabel('kick energy E (J), downward', color='w', fontsize=13); ax.tick_params(colors='w', labelsize=11)
fig.text(L / FW, 1 - 38 / FH, TITLE, color='w', fontsize=17, va='center')
fig.text(L / FW, 1 - 76 / FH, f'{nE} × {nphi} starts: E {E[0] - dE / 2:g}…{E[-1] + dE / 2:g} J every {dE:g} J, φ {phi[0] - dp / 2:g}…{phi[-1] + dp / 2:g}° every {dp:.4g}°; each start one {sc} × {sc} pixel block.\n'
         f'Twin θ₁ + 1e-4 rad, gap 0.1, RK4 step {STEP * 1e3:.4f} ms, float64.', color='w', fontsize=10, va='center')
fig.text(L / FW, 28 / FH, 'Colour: parting time t*; ' + WLAB + '; black = not parted within the watch.', color='w', fontsize=9.5, va='center', wrap=True)
cb = fig.add_axes([(L + Wpx - 520) / FW, 1 - 118 / FH, 520 / FW, 18 / FH]); tt = np.geomspace(S.T_LO, S.T_HI, 520)
if EQ:
    cb.imshow(S.LUT[None, np.linspace(0, 255, 520).astype(int)], aspect='auto', extent=[0, 1, 0, 1]); cb.set_yticks([])
    cb.set_xticks([0, .1, .25, .5, .75, .9, 1]); cb.set_xticklabels([f'{q:.0f}' for q in QT], color='w', fontsize=10); cb.tick_params(colors='w')
    fig.text((L + Wpx - 540) / FW, 1 - 109 / FH, 't* (s), by rank', color='w', fontsize=11, ha='right', va='center')
else:
  if True:
    cb.imshow(S.colour(tt, S.T_HI)[None].astype(np.uint8), aspect='auto', extent=[math.log10(S.T_LO), math.log10(S.T_HI), 0, 1]); cb.set_yticks([])
    tv = [0.3, 1, 3, 10, 30, 96, 300, 958]; cb.set_xticks([math.log10(x) for x in tv]); cb.set_xticklabels([f'{x:g}' for x in tv], color='w', fontsize=10); cb.tick_params(colors='w')
    fig.text((L + Wpx - 540) / FW, 1 - 109 / FH, 't* (s)', color='w', fontsize=11, ha='right', va='center')
    if WS < 900: cb.axvspan(math.log10(WS), math.log10(S.T_HI), color='k', alpha=0.7)
fig.savefig(OUT, dpi=100, facecolor=BG); plt.close(fig)
# ... and the starts pasted as whole blocks, one stored colour each, at exact pixel positions (matplotlib would blend block edges)
pic = np.array(Image.open(OUT).convert('RGBA')); assert pic.shape[:2] == (FH, FW), pic.shape
pic[Tp:Tp + Hpx, L:L + Wpx, :3] = np.kron(RGB, np.ones((sc, sc, 1), np.uint8)); pic[Tp:Tp + Hpx, L:L + Wpx, 3] = 255; Image.fromarray(pic).save(OUT)
# read-back: every start's block centre pixel against the colour of its stored t* (alpha first)
im = np.asarray(Image.open(OUT).convert('RGBA')); assert im.shape[:2] == (FH, FW), im.shape
blk = im[Tp:Tp + Hpx, L:L + Wpx]; cen = blk[sc // 2::sc, sc // 2::sc]; alpha_ok = bool((cen[..., 3] == 255).all()); diff = np.abs(cen[..., :3].astype(int) - RGB.astype(int)).max(-1)
whole = bool(all((blk[a::sc, b::sc] == cen).all() for a in range(sc) for b in range(sc)))
rng = np.random.default_rng(7); ex = [dict(E_J=float(E[i]), phi_deg=float(phi[j]), stored_tstar_s=float(T[i, j]), colour_from_stored=RGB[i, j].tolist(), pixel=cen[i, j].tolist())
                                      for i, j in zip(rng.integers(0, nE, 4), rng.integers(0, nphi, 4))]
proof = dict(picture=os.path.basename(OUT), starts=int(nE * nphi), alpha_255_everywhere=alpha_ok, identical_starts=int((diff == 0).sum()), largest_channel_difference=int(diff.max()),
             every_block_one_colour=whole, parted_share=float((T >= 0).mean()), watch=WLAB, examples=ex)
json.dump(proof, open(OUT.replace('.png', '.readback.json'), 'w'), indent=1); print(json.dumps({k: v for k, v in proof.items() if k != 'examples'}))
