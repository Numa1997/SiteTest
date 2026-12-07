# Fig. 13: the still figure "How the kick map sits in the book of leaves", from wall_data.py's outputs and the stored eye.
#   python3 tools/fig13/wall_figure.py <scratchpad> <wall dir>
# Panel A: the kick map (p1 across, p2 up); the left-swinging half (omega1 < 0) bright, its mirror half dimmed; three ellipses of energy.
# Panel B: the same left-swinging kicks with p2 across and energy up ("the wall"), from run r1 to 200 J; the same three energies are rows.
# Panel C: the leaf at 91.06 J (theta2 across, p2 up); its middle column is the 91.06 J row of B.
# Panel D: 3-D (PyVista): the wall stands in the plane theta2 = 0 of (theta2, p2, E); the leaf lies flat at E = 91.06 J; they cross on one line.
import sys, os, json, math
import numpy as np
from PIL import Image
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import watch_scale as WS
SP, WD = sys.argv[1], sys.argv[2]; D = json.load(open(os.path.join(WD, 'data.json')))
INK, MUT, ACC, BG = '#1c1518', '#6b5d57', '#2a7fff', '#f5f1ea'; LEV = [30.0, 60.0, D['leaf']['E']]
eye = np.load(os.path.join(SP, 'deep/eye_t_3000.npy'))[::2, ::2]; ergb = np.round(WS.colour(eye, 958.315)).astype(np.uint8)
H, W = eye.shape; jj, ii = np.mgrid[0:H, 0:W]; P1 = -14.4 + (ii + .5) / W * 28.8; P2 = 8.1 - (jj + .5) / H * 16.2
right = (P1 / 3 - P2 / 2) >= 0; dim = ergb.copy(); dim[right] = (dim[right] * 0.28).astype(np.uint8)
wall = np.asarray(Image.open(os.path.join(WD, 'wall.png')).convert('RGBA')); leaf = np.asarray(Image.open(os.path.join(WD, 'leaf.png')).convert('RGBA'))
PM = D['wall']['p2'][1]; EL = D['leaf']['E']
fig = plt.figure(figsize=(20, 12.6), dpi=110, facecolor=BG); gs = fig.add_gridspec(2, 2, hspace=0.28, wspace=0.12)
ell = lambda E: (lambda ph: ((11 * np.sqrt(E) * np.cos(ph) - math.sqrt(7) * np.sqrt(E) * np.sin(ph)) / (4 * math.sqrt(3)), (5 * np.sqrt(E) * np.cos(ph) + math.sqrt(7) * np.sqrt(E) * np.sin(ph)) / (4 * math.sqrt(3))))(np.linspace(0, 2 * np.pi, 721))
# A
a = fig.add_subplot(gs[0, 0]); a.imshow(dim, extent=[-14.4, 14.4, -8.1, 8.1], interpolation='nearest'); a.set_facecolor('k')
for E, ls in zip(LEV, (':', '--', '-')):
    p1, p2 = ell(E); lft = (p1 / 3 - p2 / 2) < 0
    a.plot(np.where(lft, p1, np.nan), np.where(lft, p2, np.nan), ls, color='w', lw=2.2 if E == EL else 1.4); a.plot(np.where(~lft, p1, np.nan), np.where(~lft, p2, np.nan), ls, color='w', lw=0.8, alpha=0.45)
x = np.linspace(-14.4, 14.4, 2); a.plot(x, x / 1.5, color=ACC, lw=1.6)
a.text(-14, 7.3, 'upper rod swinging LEFT at the kick (bright)', color='w', fontsize=11); a.text(4, -7.6, 'swinging RIGHT: the mirror image (dim)', color='w', fontsize=11, alpha=0.8)
a.set_xlim(-14.4, 14.4); a.set_ylim(-8.1, 8.1); a.set_xlabel('p₁: upper rod momentum at the kick (kg m²/s)'); a.set_ylabel('p₂: lower rod momentum (kg m²/s)')
a.set_title('A · The kick map (both rods start straight down). Lines: kicks of 30, 60, 91.06 J', fontsize=13, loc='left')
# B
b = fig.add_subplot(gs[0, 1]); b.set_facecolor('#0b0b12'); b.imshow(wall, extent=[-PM, PM, 0, 200], aspect='auto', interpolation='nearest')
for E, ls in zip(LEV, (':', '--', '-')): r = math.sqrt(2 * E / 3); b.plot([-r, r], [E, E], ls, color='w', lw=2.2 if E == EL else 1.4)
q = np.linspace(-PM, PM, 400); b.plot(q, 1.5 * q ** 2, color=MUT, lw=1); b.set_ylim(0, 200); b.set_xlim(-PM, PM)
b.set_xlabel('p₂: lower rod momentum (kg m²/s)'); b.set_ylabel('energy E (J)')
b.set_title('B · The same left-swinging kicks, energy up: every ellipse of A is one row ("the wall")', fontsize=13, loc='left')
b.text(-PM + 0.3, 188, f'run r1: rings every 0.1 J to 200 J (every 2nd shown), 1024 kicks per row; agrees with A on {100 * D["eye_on_wall"]["same_verdict"]:.1f} %', color='w', fontsize=10)
# C
c = fig.add_subplot(gs[1, 0]); c.set_facecolor('#2a2834'); c.imshow(leaf, extent=[-math.pi, math.pi, -7.795, 7.795], aspect='auto', interpolation='nearest')
c.plot([0, 0], [-7.795, 7.795], '-', color='w', lw=2.2); c.set_xlabel('θ₂: lower rod angle at the flash (rad)'); c.set_ylabel('p₂: lower rod momentum (kg m²/s)')
c.set_title(f'C · The leaf at {EL:.2f} J: its middle line θ₂ = 0 is row {EL:.2f} J of B', fontsize=13, loc='left')
lv = D['leaf_vs_wall']['rings']; best = max(lv.values(), key=lambda v: v['same_verdict'])
c.text(-3.05, 6.9, f'middle line against the wall rows 91.0–91.2 J: same verdict on {100 * min(v["same_verdict"] for v in lv.values()):.1f}–{100 * best["same_verdict"]:.1f} % of {best["points"]:,} states', color='w', fontsize=10)
# D: 3-D with PyVista. Energy is drawn at KZ length units per joule and theta2 at SZ per radian, so that the wall and the floor are both visible.
import pyvista as pv
pv.OFF_SCREEN = True; SZ, KZ = 2.0, 0.07
def plane(corner, u, v, img):
    o, uu, vv = np.array(corner, float), np.array(u, float), np.array(v, float)
    pts = np.array([o, o + uu, o + uu + vv, o + vv]); m = pv.PolyData(pts, faces=[4, 0, 1, 2, 3]); m.active_texture_coordinates = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], float)
    return m, pv.numpy_to_texture(img)
wm, wt = plane((0, -PM, 0), (0, 2 * PM, 0), (0, 0, 200 * KZ), wall.copy())
lm, lt = plane((-math.pi * SZ, -7.795, EL * KZ), (2 * math.pi * SZ, 0, 0), (0, 2 * 7.795, 0), leaf.copy())
pl = pv.Plotter(off_screen=True, window_size=(1400, 1050)); pl.set_background('#f5f1ea')
pl.add_mesh(wm, texture=wt, lighting=False); pl.add_mesh(lm, texture=lt, opacity=0.97, lighting=False)
r = math.sqrt(2 * EL / 3); pl.add_mesh(pv.Line((0.03, -r, EL * KZ + 0.03), (0.03, r, EL * KZ + 0.03)), color='white', line_width=7)
for E in (30, 60): q = math.sqrt(2 * E / 3); pl.add_mesh(pv.Line((-0.02, -q, E * KZ), (-0.02, q, E * KZ)), color='white', line_width=2)
pl.add_point_labels(np.array([[0, PM + 0.8, 200 * KZ], [math.pi * SZ + 0.6, 0, EL * KZ], [0, PM + 0.8, EL * KZ]]), ['wall: theta2 = 0 (our kick map)', 'floor: the leaf at 91.06 J', 'they meet on this line'],
                      font_size=22, text_color='#1c1518', point_size=1, shape_opacity=0.0, show_points=False)
pl.add_text('across the floor: theta2 (lower rod angle at the flash);  along the line: p2;  up: energy E (0 to 200 J)', font_size=11, color='#1c1518')
pl.camera_position = [(30, -27, 21), (0, 0, 6.5), (0, 0, 1)]; pl.camera.zoom(0.95); pl.screenshot(os.path.join(WD, 'relation3d.png')); pl.close()
d = fig.add_subplot(gs[1, 1]); d.imshow(np.asarray(Image.open(os.path.join(WD, 'relation3d.png')))); d.axis('off')
d.set_title('D · One space (θ₂, p₂, E): wall B at θ₂ = 0, leaf C flat at 91.06 J', fontsize=13, loc='left')
fig.suptitle('How the kick map sits in the book of leaves', fontsize=22, x=0.02, ha='left', y=0.985)
fig.savefig(os.path.join(WD, 'relation.png'), bbox_inches='tight', facecolor=BG); print('saved')
