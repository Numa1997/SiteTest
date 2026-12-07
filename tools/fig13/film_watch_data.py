# Fig. 13, film "The watch runs" (tools/fig13/gift/fractal-watch.html): its data, all from stored runs; nothing is integrated here.
#   python3 tools/fig13/film_watch_data.py <scratchpad> <wall dir> <out dir>
# The film lights each start when a clock hand T passes its parting time t*. So each picture is stored twice, one start per pixel:
#   *_t.bin   float32 t* in s (-1 = not parted within the watch, NaN = no start there), row-major, rows top to bottom;
#   *_rgb.bin uint8 r, g, b of that start on the fixed scale of watch_scale.py (the colour it shows once lit).
# Pictures: the eye (runs v4 + t1, 958 s; every 4th kick of 3840 x 2160 -> 960 x 540, the kick at the pixel centre, no averaging),
# the wall (run r1, as wall_data.py: rows every 0.2 J from 200 J down to 0, 1024 columns of p2), the floor (the leaf at 91.06 J, run s1,
# 319 s; every 4th state of 3840 x 2160 -> 960 x 540). Also: the two example kicks at exact eye pixel centres, with their stored t*,
# and the share lit at each watch, counted on the full stored arrays and on the subsampled ones the film shows.
# Full tails (7 December 2026): if deep/eye_t_full.npy and r1/rings200_tstar_full.npy exist (tools/fig13/merge_full_tails.py), they are
# read instead of eye_t_3000.npy and F_R1_rings200_tstar_s.npy: every start not parted is then watched the whole 958 s.
import sys, os, json, math, shutil
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import watch_scale as WS
SP, WD, OUT = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True)
EYEF = os.path.join(SP, 'deep/eye_t_full.npy'); FULL = os.path.exists(EYEF); EYEF = EYEF if FULL else os.path.join(SP, 'deep/eye_t_3000.npy')
RINGF = os.path.join(SP, 'r1/rings200_tstar_full.npy'); RINGF = RINGF if os.path.exists(RINGF) else os.path.join(SP, 'r1/F_R1_rings200_tstar_s.npy')
A, B, C = 4 / 3, 1 / 3, 0.5; WEYE = 958.315; WLEAF = 319.43833333333333
K = lambda p1, p2: (6 / 7) * p1 ** 2 - (18 / 7) * p1 * p2 + (24 / 7) * p2 ** 2
WATCHES = [0.3, 1, 3, 10, 20, 31.9438, 95.8315, 319.438, 958.315]
D = {}
def share(t, T): t = np.asarray(t, np.float64); ok = ~np.isnan(t); return float(((t >= 0) & (t <= T) & ok).sum() / ok.sum())   # in 64-bit: numpy would compare float32 t with T rounded to float32
def save(name, t, watch):
    t = np.ascontiguousarray(t, np.float32); t.tofile(os.path.join(OUT, name + '_t.bin'))
    rgb = np.round(WS.colour(np.nan_to_num(t, nan=-1.0), watch)).astype(np.uint8); rgb.tofile(os.path.join(OUT, name + '_rgb.bin'))
    back_t = np.fromfile(os.path.join(OUT, name + '_t.bin'), np.float32).reshape(t.shape); back_c = np.fromfile(os.path.join(OUT, name + '_rgb.bin'), np.uint8).reshape(rgb.shape)
    ok = bool(np.array_equal(back_t, t, equal_nan=True) and np.array_equal(back_c, rgb))
    return dict(t=name + '_t.bin', rgb=name + '_rgb.bin', h=int(t.shape[0]), w=int(t.shape[1]), watch_s=watch, readback=ok,
                starts=int((~np.isnan(t)).sum()), lit={f'{T:g}': share(t, T) for T in WATCHES if T <= watch * 1.0001})
# ---------------------------------------------------------------- the eye
eye = np.load(EYEF); H0, W0 = eye.shape
D['eye'] = save('eye', eye[2::4, 2::4], WEYE); D['eye'].update(p1=[-14.4, 14.4], p2=[-8.1, 8.1], full_lit={f'{T:g}': share(eye, T) for T in WATCHES}, full_starts=int(eye.size),
    full_watch=FULL, note=('every kick not parted was watched 3000 units (958 s): runs v4 + t1 + f-eye1 + f-eye2' if FULL else 'kicks far from any border were followed to 300 units (95.8 s) only; those near a border (within 8 px of a parted kick) to 3000 units (958 s)'))
# ---------------------------------------------------------------- the wall (same construction as wall_data.py)
t = np.load(RINGF); Er = np.load(os.path.join(SP, 'r1/F_R1_rings200_E.npy')); ph = np.load(os.path.join(SP, 'r1/F_R1_rings200_phi.npy'))
NC, EMAX = 1024, 200.0; PM = math.sqrt(2 * EMAX / 3); p2c = -PM + (np.arange(NC) + .5) / NC * 2 * PM
rows = list(range(len(Er) - 1, -1, -2)); wall = np.full((len(rows), NC), np.nan)
def p_of(E, phi):
    X, Y = np.sqrt(E) * np.cos(phi), np.sqrt(E) * np.sin(phi); return (11 * X - math.sqrt(7) * Y) / (4 * math.sqrt(3)), (5 * X + math.sqrt(7) * Y) / (4 * math.sqrt(3))
for r, k in enumerate(rows):
    if Er[k] <= 0: continue
    p1, p2 = p_of(Er[k], ph); m = (B * p1 - C * p2) < 0; o = np.argsort(p2[m]); q2, tt = p2[m][o], t[k][m][o]
    inside = np.abs(p2c) <= math.sqrt(2 * Er[k] / 3); j = np.clip(np.searchsorted(q2, p2c[inside]), 1, len(q2) - 1)
    j = np.where(np.abs(q2[j - 1] - p2c[inside]) < np.abs(q2[j] - p2c[inside]), j - 1, j); wall[r, inside] = tt[j]
D['wall'] = save('wall', wall, WEYE); D['wall'].update(p2=[-PM, PM], E=[EMAX, 0.0], full_lit={f'{T:g}': share(t[Er > 0], T) for T in WATCHES}, full_starts=int(t[Er > 0].size),
    note='rows: rings of run r1 every 0.2 J (every second ring), left-swinging kicks, nearest ring point in p2; full_lit counts every ring and both halves')
# ---------------------------------------------------------------- the floor (the leaf)
leaf = np.load(os.path.join(SP, 'leaf/sheet_E91_4k_t.npy'))
D['floor'] = save('floor', leaf[2::4, 2::4], WLEAF); D['floor'].update(theta2=[-math.pi, math.pi], p2=[-7.795, 7.795], E=91.06026670154392,
    full_lit={f'{T:g}': share(leaf, T) for T in WATCHES if T <= WLEAF * 1.0001}, full_starts=int((~np.isnan(leaf)).sum()))
# ---------------------------------------------------------------- the two example kicks, at exact pixel centres of the stored eye
ex = {}
for name, (p1, p2) in (('wild', (-6.0, 2.0)), ('calm', (4.0, -3.0))):
    i = int((p1 + 14.4) / 28.8 * W0); j = int((8.1 - p2) / 16.2 * H0); c1 = -14.4 + (i + .5) / W0 * 28.8; c2 = 8.1 - (j + .5) / H0 * 16.2
    ex[name] = dict(i=i, j=j, p1=c1, p2=c2, E=K(c1, c2), tstar=float(eye[j, i]), step_s=(0.05 / 120) * 2)
D['examples'] = ex
# ---------------------------------------------------------------- the morph points of the wall film (every 4th left-swinging kick of the eye)
shutil.copy(os.path.join(WD, 'points.bin'), os.path.join(OUT, 'points.bin')); wd = json.load(open(os.path.join(WD, 'data.json')))
D['points'] = wd['points']; D['leaf_vs_wall'] = wd['leaf_vs_wall']; D['lut'] = [[int(v) for v in c] for c in WS.LUT]
D['scale'] = dict(t_lo=WS.T_LO, t_hi=WS.T_HI, anchors=[[a, [round(255 * v) for v in c]] for a, c in WS.ANCHORS])
json.dump(D, open(os.path.join(OUT, 'data.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in D.items() if k not in ('lut',)}, indent=1)[:4000])
