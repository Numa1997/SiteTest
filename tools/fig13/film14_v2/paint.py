"""Film 14 ("One kick, one map, one book") repainted on the Fig. 13 colour scale v2 (12 December 2026).

The film was painted with the 5 December scale of tools/fig13/watch_scale.py (dark red = fast, pale gold = slow); the approved scale v2
(R2 data/fig13/scale-tests/2026-12-08/fig13-scale-v2.json) runs the other way: yellow = soonest, very dark red = latest, black = not parted.
This script recolours every picture the film shows from the STORED parting times t*, never by changing the old colours:
  s(t) linear in ln t between the scale's knots (clamped at the ends; open tail after t_end), colour = lut_1024[round(1023 s)];
  black where t* < 0 (not parted) or t* > the picture's watch.
Before painting, it proves that the old pictures are exactly the old scale applied to the same t* (so the t* read here are the ones the
film was painted from). Every new picture is read back and compared with the colours it was painted from.

Usage: python3 tools/fig13/film14_v2/paint.py <in dir> <out dir>
  <in dir>: the R2 files, named as fetched by the transit branch (film-data-full-eye__watch__eye_t.bin, derived__full__eye_t_full.npy,
            derived__leaf__sheet_E91_4k_t.npy, scale-tests__2026-12-08__fig13-scale-v2.json, ...)
  <out dir>: gets watch/, strobe/, wall/, combined/ (the asset folders of tools/fig13/gift/fractal-*.html) and proof.json
"""
import json, math, os, shutil, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..')); import watch_scale as WS

IN, OUT = sys.argv[1:3]
F = lambda n: os.path.join(IN, n); FD = lambda n: F('film-data-full-eye__' + n.replace('/', '__'))
for d in ('watch', 'strobe', 'wall', 'combined'): os.makedirs(os.path.join(OUT, d), exist_ok=True)
O = lambda n: os.path.join(OUT, n)
WEYE, WLEAF = 958.315, 319.43833333333333
P = {}

# ---------------------------------------------------------------- the scale v2, exactly as stored (and its own reference function)
SKEY = 'data/fig13/scale-tests/2026-12-08/fig13-scale-v2.json'
J = json.load(open(F('scale-tests__2026-12-08__fig13-scale-v2.json'))); KN = np.array(J['knots'], float); LUT = np.array(J['lut_1024'], np.uint8)
T_END, S_TAIL = J['t_end'], J['s_tail']
def s_of(t):
    t = np.asarray(t, float); s = np.interp(np.log(np.clip(t, 1e-12, None)), np.log(KN[:, 0]), KN[:, 1])
    return np.where(t > T_END, S_TAIL / (1 + np.log10(np.maximum(t, T_END) / T_END)), s)
ns = {}; exec(J['functions']['python'], ns)
for tt in [0.2, 0.3, 1, 2.036, 5.4, 15.5, 31.9, 189.3, 319.4, 958, 2000, 2e4]:
    assert tuple(ns['fig13_rgb'](tt, J['knots'], J['lut_1024'])) == tuple(int(v) for v in LUT[int(np.round(s_of(tt) * 1023))]), tt
def colour(t, watch):
    t = np.asarray(t, float); never = ~(t >= 0) | (t > watch * (1 + 1e-9))
    rgb = LUT[np.round(s_of(np.where(never, 1.0, t)) * 1023).astype(int)].copy(); rgb[never] = 0; return rgb
old = lambda t, watch: np.round(WS.colour(np.nan_to_num(np.asarray(t, float), nan=-1.0), watch)).astype(np.uint8)
# the 256-entry table the film pages index by log position from 0.3 s to 958 s (colour bar and the stopwatch dot only)
TPOS = WS.T_LO * (WS.T_HI / WS.T_LO) ** (np.arange(256) / 255)
LUT256 = [[int(v) for v in c] for c in colour(TPOS, 1e9)]
LEGEND = 'colour: parting time · yellow soonest, dark red latest · black: not parted'
SCALE = dict(name='fig13 colour scale v2', r2=SKEY, t_lo=WS.T_LO, t_hi=WS.T_HI, legend=LEGEND,
             rule='s linear in ln t between the knots, colour = lut_1024[round(1023 s)]; lut here: 256 samples at t = 0.3 (958/0.3)^(i/255) s',
             anchors=[[a, [int(v) for v in colour(np.array([a]), 1e9)[0]]] for a in (0.3, 3.0, 20.0, 96.0, 300.0, 958.0)])

# ---------------------------------------------------------------- watch/: eye, wall, floor (one start per pixel, t* and colour)
D = json.load(open(FD('watch/data.json')))
for name, watch in (('eye', WEYE), ('wall', WEYE), ('floor', WLEAF)):
    m = D[name]; t = np.fromfile(FD(f'watch/{name}_t.bin'), np.float32).reshape(m['h'], m['w'])
    was = np.fromfile(FD(f'watch/{name}_rgb.bin'), np.uint8).reshape(m['h'], m['w'], 3)
    P[f'watch {name}: old colours = old scale of the stored t*'] = bool(np.array_equal(was, old(t, watch)))
    shutil.copyfile(FD(f'watch/{name}_t.bin'), O(f'watch/{name}_t.bin'))
    rgb = colour(t, watch); rgb.tofile(O(f'watch/{name}_rgb.bin'))
    m['readback'] = bool(np.array_equal(np.fromfile(O(f'watch/{name}_rgb.bin'), np.uint8).reshape(rgb.shape), rgb)
                         and np.array_equal(np.fromfile(O(f'watch/{name}_t.bin'), np.float32).reshape(t.shape), t, equal_nan=True))
    P[f'watch {name}: new colours read back'] = m['readback']
D['lut'] = LUT256; D['scale'] = SCALE
json.dump(D, open(O('watch/data.json'), 'w'), indent=1)

# ---------------------------------------------------------------- points.bin (the morph, every 4th left-swinging kick of the eye)
eye = np.load(F('derived__full__eye_t_full.npy')); A, B, C = 4 / 3, 1 / 3, 0.5; EMAX = 200.0
K = lambda p1, p2: (6 / 7) * p1 ** 2 - (18 / 7) * p1 * p2 + (24 / 7) * p2 ** 2
s4 = 4; Hh, Ww = eye.shape; jj, ii = np.mgrid[s4 // 2:Hh:s4, s4 // 2:Ww:s4]; P1 = -14.4 + (ii + .5) / Ww * 28.8; P2 = 8.1 - (jj + .5) / Hh * 16.2; TT = eye[jj, ii]
m = (B * P1 - C * P2) < 0; P1, P2, TT = P1[m], P2[m], TT[m]; EE = K(P1, P2); keep = EE <= EMAX; P1, P2, TT, EE = P1[keep], P2[keep], TT[keep], EE[keep]
raw = np.fromfile(FD('wall/points.bin'), np.uint8); n = len(P1)
P['points: same count as stored'] = bool(raw.size == 15 * n)
P['points: positions rebuilt from the eye = stored (float32, bit for bit)'] = bool(np.array_equal(raw[:12 * n], np.stack([P1, P2, EE], -1).astype(np.float32).ravel().view(np.uint8)))
P['points: old colours = old scale of the rebuilt t*'] = bool(np.array_equal(raw[12 * n:].reshape(n, 3), old(TT, WEYE)))
P['watch/points.bin = wall/points.bin'] = bool(np.array_equal(raw, np.fromfile(FD('watch/points.bin'), np.uint8)))
new = np.concatenate([raw[:12 * n], colour(TT, WEYE).ravel()]); new.tofile(O('watch/points.bin')); new.tofile(O('wall/points.bin'))

# ---------------------------------------------------------------- wall/wall.png (the wall rows of run r1 = watch/wall_t.bin)
wt = np.fromfile(FD('watch/wall_t.bin'), np.float32).reshape(D['wall']['h'], D['wall']['w'])
wpng = np.asarray(Image.open(FD('wall/wall.png')).convert('RGBA')); alpha = np.where(np.isnan(wt), 0, 255).astype(np.uint8)
P['wall.png: old = old scale of the stored wall t*, alpha = where a kick exists'] = bool((wpng[..., 3] == alpha).all() and (wpng[..., :3][alpha > 0] == old(wt, WEYE)[alpha > 0]).all())
rgb = colour(wt, WEYE); rgb[alpha == 0] = 0
Image.fromarray(np.dstack([rgb, alpha]), 'RGBA').save(O('wall/wall.png'), optimize=True)
back = np.asarray(Image.open(O('wall/wall.png')).convert('RGBA')); P['wall.png: new read back'] = bool((back[..., 3] == alpha).all() and (back[..., :3][alpha > 0] == rgb[alpha > 0]).all())

# ---------------------------------------------------------------- strobe/: leaf.png and eye.webp (2 x 2 states per pixel, mean in linear light)
lin = lambda c: np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
srgb = lambda l: np.where(l <= 0.0031308, 12.92 * l, 1.055 * np.clip(l, 0, None) ** (1 / 2.4) - 0.055)
def down2(rgb, ok):
    l = lin(rgb / 255.0) * ok[..., None]; nn = ok.astype(float)
    S = l[0::2, 0::2] + l[1::2, 0::2] + l[0::2, 1::2] + l[1::2, 1::2]; N = nn[0::2, 0::2] + nn[1::2, 0::2] + nn[0::2, 1::2] + nn[1::2, 1::2]
    return np.round(255 * srgb(S / np.maximum(N, 1)[..., None])).astype(np.uint8), N
leaf = np.load(F('derived__leaf__sheet_E91_4k_t.npy')); reach = ~np.isnan(leaf)
ol, N = down2(old(leaf, WLEAF), reach); la = np.where(N > 0, 255, 0).astype(np.uint8); was = np.asarray(Image.open(FD('strobe/leaf.png')).convert('RGBA'))
P['leaf.png: old = old scale of the stored leaf t*'] = bool((was[..., 3] == la).all() and (was[..., :3][la > 0] == ol[la > 0]).all())
nl, _ = down2(colour(leaf, WLEAF), reach); Image.fromarray(np.dstack([nl, la]), 'RGBA').save(O('strobe/leaf.png'), optimize=True)
back = np.asarray(Image.open(O('strobe/leaf.png')).convert('RGBA')); P['leaf.png: new read back'] = bool((back[..., 3] == la).all() and (back[..., :3][la > 0] == nl[la > 0]).all())
oe, _ = down2(old(eye, WEYE), np.ones(eye.shape, bool)); was = np.asarray(Image.open(FD('strobe/eye.webp')).convert('RGB'))
P['eye.webp: old = old scale of the stored eye t*'] = bool((was == oe).all())
ne, _ = down2(colour(eye, WEYE), np.ones(eye.shape, bool)); Image.fromarray(ne, 'RGB').save(O('strobe/eye.webp'), lossless=True, quality=100, method=4)
P['eye.webp: new read back'] = bool((np.asarray(Image.open(O('strobe/eye.webp')).convert('RGB')) == ne).all())

# ---------------------------------------------------------------- data.json of strobe and wall (their lut), combined unchanged
for d in ('strobe', 'wall'):
    X = json.load(open(FD(f'{d}/data.json'))); X['lut'] = LUT256; X['scale'] = SCALE; json.dump(X, open(O(f'{d}/data.json'), 'w'), indent=1)
shutil.copyfile(FD('combined/data.json'), O('combined/data.json'))
# the film pages read eye.webp / leaf.png beside wall/ too
for f in ('eye.webp', 'leaf.png'): shutil.copyfile(O(f'strobe/{f}'), O(f'wall/{f}'))
P['all passed'] = all(P.values())
json.dump(dict(scale=SCALE, proof=P), open(O('proof.json'), 'w'), indent=1)
for k, v in P.items(): print('PASS' if v else 'FAIL', k)
sys.exit(0 if P['all passed'] else 1)
