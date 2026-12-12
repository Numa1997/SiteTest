"""Cold read, 12 Dec 2026: recount Table 6.1 (ch. 6) and the streak table of ch. 9 from the stored glow map.

Reads only public/images/fig13/chaos-map-rods-P20.png (the page's glow map, written by tools/fig13/map_png.py from
chaos_map.py). map_png.py stores alpha = 255 v^0.8, so v = (alpha/255)^(1/0.8); "chaotic by the glow" is v > 0.5.
Pixel centres as in chaos_map.py: p1 = ((x + .5)/W - .5) * 2 * 20*16/9, p2 = (.5 - (y + .5)/H) * 2 * 20.
Energy of the strike K = p^T M0^-1 p / 2 with M0 = [[4/3, 1/2], [1/2, 1/3]] (equal rods, 1 kg, 1 m). No integration.
Run from the repository root: python3 notes/fig13/readability/coldread/recount_shares.py
"""
import numpy as np
from PIL import Image

im = np.array(Image.open('public/images/fig13/chaos-map-rods-P20.png'))
H, W = im.shape[:2]
assert (H, W) == (720, 1280)
P1 = ((np.arange(W) + .5) / W - .5) * 2 * 20 * 16 / 9
P2 = (.5 - (np.arange(H) + .5) / H) * 2 * 20.0
p1, p2 = np.meshgrid(P1, P2)
A, B, C = 4 / 3, 1 / 3, 0.5
K = 0.5 * (B * p1**2 - 2 * C * p1 * p2 + A * p2**2) / (A * B - C * C)
chaotic = (im[..., 3] / 255.0) ** (1 / 0.8) > 0.5

print('Table 6.1: energy band, share of the window, chaotic by the glow (v > 0.5)')
edges = [0, 9.8, 29.4, 39.2, 78.4, 196, np.inf]
for lo, hi in zip(edges[:-1], edges[1:]):
    m = (K >= lo) & (K < hi)
    print(f'  {lo:6.1f} to {hi:6.1f} J: {100 * m.mean():6.2f} %   {100 * chaotic[m].mean():5.1f} %')

print('Ch. 9 streak table, strikes above 196 J: angle from the nearer line of (9.10), share of the sheet, chaotic')
th = np.arctan2(p2, p1)
lines = [np.arctan2(1, 19 - 4 * 21**.5), np.arctan2(1, 19 + 4 * 21**.5)]       # p1 = (19 -+ 4 sqrt 21) p2
dist = lambda t, l: np.abs((t - l + np.pi / 2) % np.pi - np.pi / 2)            # a line through the centre: angle mod pi
d = np.minimum(dist(th, lines[0]), dist(th, lines[1]))
for lo, hi in [(0, .02), (.02, .05), (.05, .10), (.10, np.inf)]:
    m = (K > 196) & (d >= lo) & (d < hi)
    print(f'  {lo:.2f} to {hi:.2f} rad: {100 * m.mean():6.2f} %   {100 * chaotic[m].mean():5.1f} %')

print('Ch. 6: the pupil (K < 9.8 J) and where the chaotic strikes above 196 J lie')
v = (im[..., 3] / 255.0) ** (1 / 0.8)
pup = K < 9.8
print(f'  pupil: {pup.sum()} strikes, {(pup & chaotic).sum()} chaotic, largest v {v[pup].max():.3f}')
hc = (K > 196) & chaotic
for w in (.02, .05):
    print(f'  chaotic above 196 J within {w:.2f} rad of a line: {100 * (hc & (d < w)).sum() / hc.sum():.1f} %')
