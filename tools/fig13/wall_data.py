# Fig. 13: how the kick map and the leaf fit together, from stored runs only.
#   python3 tools/fig13/wall_data.py <scratchpad> <out dir>
# A kick is the state theta1 = theta2 = 0 with momenta (p1, p2). Instead of (p1, p2) it can be named by (p2, E) and the sign of omega1:
#   E = K(p1, p2) = (6/7) p1^2 - (18/7) p1 p2 + (24/7) p2^2,  omega1 = (B p1 - C p2)/(AB - C^2) at theta = 0, B = 1/3, C = 1/2.
# For given (p2, E) the two kicks are p1 = 1.5 p2 -/+ (7/12) sqrt((24/7) E - (36/7) p2^2); the minus root has omega1 < 0, the branch of
# the stored leaf. They exist for p2^2 <= 2E/3, exactly the leaf's edge at theta2 = 0 (p2^2 <= 2 B E).
# So the omega1 < 0 half of the kick map, redrawn with p2 across and E up, is a picture of the plane theta2 = 0 of the book of leaves
# (theta2, p2, E): "the wall". The leaf at E is the horizontal plane at height E: "a floor". They meet on one line: the wall's row E and
# the leaf's middle column theta2 = 0. The omega1 > 0 half is the mirror image (p -> -p) of the omega1 < 0 half (checked below).
# Reads: the eye (deep/eye_t_3000.npy, runs v4 + t1, 958 s), the energy rings (r1/F_R1_rings200_*.npy, run r1, 958 s), the leaf at
# 91.06 J (leaf/sheet_E91_4k_t.npy, run s1, 319 s). Writes: wall.png (1024 x 1001, p2 in [-P, P] across, E 200 -> 0 J down, transparent
# where no kick exists), points.bin (morph: p1, p2, E as float32 and colour as uint8 for every 4th kick of the eye's omega1 < 0 half),
# data.json (the checks and every number the film states), relation.png (the still figure).
# Full tails (7 December 2026): if deep/eye_t_full.npy and r1/rings200_tstar_full.npy exist (tools/fig13/merge_full_tails.py), they are
# read instead of eye_t_3000.npy and F_R1_rings200_tstar_s.npy: every start not parted is then watched the whole 958 s.
import sys, os, json, math
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import watch_scale as WS
SP, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
EYEF = os.path.join(SP, 'deep/eye_t_full.npy'); FULL = os.path.exists(EYEF); EYEF = EYEF if FULL else os.path.join(SP, 'deep/eye_t_3000.npy')
RINGF = os.path.join(SP, 'r1/rings200_tstar_full.npy'); RINGF = RINGF if os.path.exists(RINGF) else os.path.join(SP, 'r1/F_R1_rings200_tstar_s.npy')
A, B, C = 4 / 3, 1 / 3, 0.5; WSEC = 958.315; WLEAF = 319.43833333333333
K = lambda p1, p2: (6 / 7) * p1 ** 2 - (18 / 7) * p1 * p2 + (24 / 7) * p2 ** 2
def p_of(E, phi):                                            # spin/fold angle -> momenta: X = sqrt(E) cos phi, Y = sqrt(E) sin phi
    X, Y = np.sqrt(E) * np.cos(phi), np.sqrt(E) * np.sin(phi); return (11 * X - math.sqrt(7) * Y) / (4 * math.sqrt(3)), (5 * X + math.sqrt(7) * Y) / (4 * math.sqrt(3))
D = {}
# ---------------------------------------------------------------- the wall from run r1
t = np.load(RINGF); Er = np.load(os.path.join(SP, 'r1/F_R1_rings200_E.npy')); ph = np.load(os.path.join(SP, 'r1/F_R1_rings200_phi.npy'))
NC, EMAX = 1024, 200.0; PM = math.sqrt(2 * EMAX / 3); p2c = -PM + (np.arange(NC) + .5) / NC * 2 * PM
rows = list(range(len(Er) - 1, -1, -2)); wall_t = np.full((len(rows), NC), np.nan)
def branch_row(k):                                           # ring k: omega1 < 0 kicks, sorted by p2
    p1, p2 = p_of(Er[k], ph); m = (B * p1 - C * p2) < 0; o = np.argsort(p2[m]); return p2[m][o], t[k][m][o], p1[m][o]
for r, k in enumerate(rows):
    if Er[k] <= 0: continue
    q2, tt, _ = branch_row(k); lim = math.sqrt(2 * Er[k] / 3); inside = np.abs(p2c) <= lim
    j = np.clip(np.searchsorted(q2, p2c[inside]), 1, len(q2) - 1); j = np.where(np.abs(q2[j - 1] - p2c[inside]) < np.abs(q2[j] - p2c[inside]), j - 1, j)
    wall_t[r, inside] = tt[j]
rgb = np.round(WS.colour(np.nan_to_num(wall_t, nan=-1.0), WSEC)).astype(np.uint8); alpha = np.where(np.isnan(wall_t), 0, 255).astype(np.uint8)
Image.fromarray(np.dstack([rgb, alpha]), 'RGBA').save(os.path.join(OUT, 'wall.png'), optimize=True)
back = np.asarray(Image.open(os.path.join(OUT, 'wall.png')).convert('RGBA')); ok_wall = bool((back[..., 3] == alpha).all() and (back[..., :3][alpha > 0] == rgb[alpha > 0]).all())
D['wall'] = dict(file='wall.png', p2=[-PM, PM], E=[EMAX, 0.0], rows=len(rows), cols=NC, row_step_J=0.2, watch_s=WSEC, source='run r1 rings200 (every second ring), omega1 < 0 half, nearest ring point in p2')
# ---------------------------------------------------------------- check 1: the leaf's middle column against the wall's row at the leaf's energy
leaf = np.load(os.path.join(SP, 'leaf/sheet_E91_4k_t.npy')); EL = 91.06026670154392; H0, W0 = leaf.shape
lp2 = 7.795 - (np.arange(H0) + .5) / H0 * 15.59; col = leaf[:, W0 // 2 - 1: W0 // 2 + 1]                        # theta2 = -0.0008, +0.0008 rad
res = {}
for k in (int(np.argmin(np.abs(Er - EL))) - 1, int(np.argmin(np.abs(Er - EL))), int(np.argmin(np.abs(Er - EL))) + 1):
    q2, tt, _ = branch_row(k); ok = ~np.isnan(col[:, 0]) & (np.abs(lp2) < math.sqrt(2 * min(Er[k], EL) / 3) * 0.995)
    j = np.clip(np.searchsorted(q2, lp2[ok]), 1, len(q2) - 1); j = np.where(np.abs(q2[j - 1] - lp2[ok]) < np.abs(q2[j] - lp2[ok]), j - 1, j)
    a = (col[ok, 0] >= 0) & (col[ok, 0] <= WLEAF); b = (tt[j] >= 0) & (tt[j] <= WLEAF)
    both = a & b; lr = np.abs(np.log(col[ok, 0][both]) - np.log(tt[j][both]))
    res[f'{Er[k]:.1f}'] = dict(points=int(ok.sum()), same_verdict=float((a == b).mean()), median_ratio_parting=float(np.exp(np.median(lr))) if both.any() else None)
D['leaf_vs_wall'] = dict(leaf_E=EL, watch_s=WLEAF, rings=res, note='verdict = parted within 319 s; rings are 0.1 J apart, so none is exactly at 91.06 J')
# ---------------------------------------------------------------- check 2: the eye's omega1 > 0 half is the mirror of its omega1 < 0 half
eye = np.load(EYEF); mir = eye[::-1, ::-1]
D['mirror'] = dict(identical=float((eye == mir).mean()), same_verdict=float(((eye > 0) == (mir > 0)).mean()))
# ---------------------------------------------------------------- check 3: the eye on the wall: kicks of the eye, mapped to (p2, E), against the wall picture
s = 4; Hh, Ww = eye.shape; jj, ii = np.mgrid[s // 2:Hh:s, s // 2:Ww:s]; P1 = -14.4 + (ii + .5) / Ww * 28.8; P2 = 8.1 - (jj + .5) / Hh * 16.2; TT = eye[jj, ii]
m = (B * P1 - C * P2) < 0; P1, P2, TT = P1[m], P2[m], TT[m]; EE = K(P1, P2); keep = EE <= EMAX; P1, P2, TT, EE = P1[keep], P2[keep], TT[keep], EE[keep]
col_rgb = np.round(WS.colour(TT, WSEC)).astype(np.uint8)
np.concatenate([np.stack([P1, P2, EE], -1).astype(np.float32).ravel().view(np.uint8), col_rgb.ravel()]).tofile(os.path.join(OUT, 'points.bin'))
rr = np.clip(np.round((EMAX - EE) / 0.2).astype(int), 0, len(rows) - 1); cc = np.clip(((P2 + PM) / (2 * PM) * NC).astype(int), 0, NC - 1); wt = wall_t[rr, cc]
okk = ~np.isnan(wt); D['eye_on_wall'] = dict(points=int(okk.sum()), same_verdict=float(((TT[okk] > 0) == (wt[okk] > 0)).mean()), note='eye kicks (every 4th) mapped to (p2, E) against the nearest wall pixel (r1 ring within 0.1 J)')
D['points'] = dict(file='points.bin', n=int(len(P1)), layout='float32 (p1, p2, E) x n, then uint8 (r, g, b) x n')
D['eye'] = dict(p1=[-14.4, 14.4], p2=[-8.1, 8.1], watch_s=WSEC, whole_rings_up_to_J=float(min(K(14.4, y) for y in np.linspace(-8.1, 8.1, 4001)) if True else 0))
D['leaf'] = dict(file='leaf.png', theta2=[-math.pi, math.pi], p2=[-7.795, 7.795], E=EL, watch_s=WLEAF)
D['proof'] = dict(wall_readback=ok_wall); D['lut'] = [[int(v) for v in c] for c in WS.LUT]
json.dump(D, open(os.path.join(OUT, 'data.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in D.items() if k != 'lut'}, indent=1))
