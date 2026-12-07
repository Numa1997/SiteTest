# Fig. 13, film "The strobe" (tools/fig13/gift/fractal-strobe.html): its pictures and numbers, all from stored runs.
#   python3 tools/fig13/film_strobe_data.py <scratchpad> <out dir>
# Reads: the leaf at E = 91.06 J (Kaggle run s1: leaf/sheet_E91_4k_t.npy, t* in s, -1 = not parted within 319 s, NaN = not reachable at
# this energy); the eye (eye_t_3000.npy, v4 + t1, 958 s); the checked numbers of the earlier leaf film (film-sheet/assets/data.json).
# Writes: leaf.png (1920 x 1080, 2 x 2 states per pixel averaged in linear light; unreachable pixels transparent), eye.webp (1920 x 1080,
# same averaging), data.json. Every picture is read back and compared with the colours it was painted from.
# Full tails (7 December 2026): if deep/eye_t_full.npy and r1/rings200_tstar_full.npy exist (tools/fig13/merge_full_tails.py), they are
# read instead of eye_t_3000.npy and F_R1_rings200_tstar_s.npy: every start not parted is then watched the whole 958 s.
import sys, os, json, math
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import watch_scale as WS
SP, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
EYEF = os.path.join(SP, 'deep/eye_t_full.npy'); FULL = os.path.exists(EYEF); EYEF = EYEF if FULL else os.path.join(SP, 'deep/eye_t_3000.npy')
RINGF = os.path.join(SP, 'r1/rings200_tstar_full.npy'); RINGF = RINGF if os.path.exists(RINGF) else os.path.join(SP, 'r1/F_R1_rings200_tstar_s.npy')
lin = lambda c: np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
srgb = lambda l: np.where(l <= 0.0031308, 12.92 * l, 1.055 * np.clip(l, 0, None) ** (1 / 2.4) - 0.055)
def down2(rgb, ok):                                          # mean of the reachable states of each 2 x 2 block, in linear light
    l = lin(rgb / 255.0) * ok[..., None]; n = ok.astype(float)
    S = l[0::2, 0::2] + l[1::2, 0::2] + l[0::2, 1::2] + l[1::2, 1::2]; N = n[0::2, 0::2] + n[1::2, 0::2] + n[0::2, 1::2] + n[1::2, 1::2]
    out = np.round(255 * srgb(S / np.maximum(N, 1)[..., None])).astype(np.uint8); return out, N
_fs = os.path.join(SP, 'film-sheet/assets/data.json')
if os.path.exists(_fs): old = json.load(open(_fs))
else:   # 7 Dec 2026: film-sheet's data.json is not in R2; the four values this script takes from it were copied into the stored strobe data
    _st = json.load(open(os.path.join(SP, 'strobe-old/data.json')))   # R2 film-strobe/assets/data.json; line_vs_map is a 95.8 s verdict, unchanged by the full tails
    old = dict(E=_st['E'], sheet=dict(theta2=_st['leaf']['theta2'], p2=_st['leaf']['p2']), line_vs_map=_st['line_vs_map'], strobe=dict(calm=dict(start=_st['calm'])))
leaf = np.load(os.path.join(SP, 'leaf/sheet_E91_4k_t.npy')); WL = 319.43833333333333
reach = ~np.isnan(leaf); rgb = np.round(WS.colour(np.nan_to_num(leaf, nan=-1.0), WL)).astype(np.uint8)
lrgb, N = down2(rgb, reach); alpha = np.where(N > 0, 255, 0).astype(np.uint8)
Image.fromarray(np.dstack([lrgb, alpha]), 'RGBA').save(os.path.join(OUT, 'leaf.png'), optimize=True)
back = np.asarray(Image.open(os.path.join(OUT, 'leaf.png')).convert('RGBA')); ok_leaf = bool((back[..., :3][alpha > 0] == lrgb[alpha > 0]).all() and (back[..., 3] == alpha).all())
eye = np.load(EYEF); WE = 958.315
ergb, _ = down2(np.round(WS.colour(eye, WE)).astype(np.uint8), np.ones(eye.shape, bool))
Image.fromarray(ergb, 'RGB').save(os.path.join(OUT, 'eye.webp'), lossless=True, quality=100, method=4)
back = np.asarray(Image.open(os.path.join(OUT, 'eye.webp')).convert('RGB')); ok_eye = bool((back == ergb).all())
D = dict(E=old['E'], leaf=dict(file='leaf.png', theta2=old['sheet']['theta2'], p2=old['sheet']['p2'], watch_s=WL, states=int(reach.sum()),
                               parted=float((leaf[reach] >= 0).mean()), never=float((leaf[reach] < 0).mean()), branch='upper rod swinging through the bottom with omega1 < 0'),
         eye=dict(file='eye.webp', p1=[-14.4, 14.4], p2=[-8.1, 8.1], watch_s=WE), line_vs_map=old['line_vs_map'],
         calm=old['strobe']['calm']['start'], lut=[[int(v) for v in c] for c in WS.LUT], proof=dict(leaf_readback=ok_leaf, eye_readback=ok_eye))
json.dump(D, open(os.path.join(OUT, 'data.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in D.items() if k not in ('lut',)}, indent=0)[:900])
# Probes: exact pixel centres of the stored 3840 x 2160 leaf near a calm and a restless state, with the stored parting step (threshold 0.1).
m = json.load(open(os.path.join(SP, 'kS1/F_L1_sheet_E91_4k.json'))); W0, H0 = m['px']; t2r, p2r = m['theta2_range'], m['p2_range']
idx = np.load(os.path.join(SP, 'kS1/F_L1_sheet_E91_4k_index.npy')); ts = np.load(os.path.join(SP, 'kS1/F_L1_sheet_E91_4k_tsteps.npy'), mmap_mode='r')
k1 = m['thresholds'].index(0.1); pos = {int(v): n for n, v in enumerate(idx)}
def probe(t2, p2):
    i = int(round((t2 - t2r[0]) / (t2r[1] - t2r[0]) * W0 - 0.5)); j = int(round((p2r[1] - p2) / (p2r[1] - p2r[0]) * H0 - 0.5))
    for r in range(0, 40):
        for di in range(-r, r + 1):
            for dj in range(-r, r + 1):
                k = (j + dj) * W0 + (i + di)
                if k in pos: ii, jj = i + di, j + dj; return dict(i=ii, j=jj, theta2=t2r[0] + (ii + .5) / W0 * (t2r[1] - t2r[0]), p2=p2r[1] - (jj + .5) / H0 * (p2r[1] - p2r[0]), step=int(ts[pos[k], k1]), watch_steps=m['watch_steps'])
D['probes'] = dict(calm=probe(0.0, -6.2), wild=probe(1.6, 0.0)); D['step_s'] = m['step_s']
json.dump(D, open(os.path.join(OUT, 'data.json'), 'w'), indent=1); print('probes', D['probes'])
