#!/usr/bin/env python3
"""Paint one array of sweep.py or closed_map.py as the page paints "Where the repeating motions live", coloured by lobes.
    python3 paint.py MAP.npz OUT.png [WIDTH [EXPOSURE]]
A closed orbit lies between two neighbouring strikes whose lower rod is on opposite sides of straight (sign change of s) with the same
turn numbers (n1, n2). Its colour is the number of lobes |n1 - n2| of the tip's drawing, by the page's table HUE
(public/scripts/fig13-families.js); n1 = 0 (the upper rod only swings: a butterfly) is white. Returns also the points for other painters."""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
HUE = {1: 0, 2: .08, 3: .14, 4: .30, 5: .47, 6: .56, 7: .66, 8: .76, 9: .86, 10: .94}
NONE = np.array([255, 210, 122]) / 255.          # no lobes (n1 = n2): the house gold; the stored page picture paints these red
MANY = .34                                        # more than ten lobes: dim grey
STEP = float(__import__('os').environ.get('STEP', .6))   # largest |s| on either side of a sign change that still counts
def rgb(h):
    f = lambda n: 1 - .75 * max(0, min((n + h * 6) % 6, 4 - (n + h * 6) % 6, 1))
    return np.array([f(5), f(3), f(1)])
def points(d):
    """x, y in pixel units of the array, n1, n2 for every sign change"""
    S, M, N = d['S'], d['M'], d['N']; X, Y, A, B = [], [], [], []
    for j in range(S.shape[2]):
        s, m, n = S[..., j].astype(float), M[..., j], N[..., j]
        for ax in (0, 1):
            sa, sb = (s[:, :-1], s[:, 1:]) if ax else (s[:-1], s[1:]); ma, mb = (m[:, :-1], m[:, 1:]) if ax else (m[:-1], m[1:])
            na, nb = (n[:, :-1], n[:, 1:]) if ax else (n[:-1], n[1:])
            with np.errstate(invalid='ignore'):
                ok = (ma == mb) & (na == nb) & np.isfinite(sa) & np.isfinite(sb) & (np.sign(sa) != np.sign(sb)) & (np.abs(sa) < STEP) & (np.abs(sb) < STEP)
            yy, xx = np.nonzero(ok); u = sa[ok] / (sa[ok] - sb[ok])                 # where between the two strikes s = 0
            X.append(xx + .5 + (u if ax else 0)); Y.append(yy + .5 + (0 if ax else u)); A.append(ma[ok]); B.append(na[ok])
    return tuple(np.concatenate(v) for v in (X, Y, A, B))
def colours(n1, n2):
    k = np.abs(n1 - n2); col = np.full((len(k), 3), 1.) * MANY
    for q, h in HUE.items(): col[k == q] = rgb(h)
    col[k == 0] = NONE; col[n1 == 0] = 1.0
    return col
def paint(d, OW, exposure=1.0):
    H, W = d['S'].shape[:2]; OH = OW * H // W; x, y, n1, n2 = points(d); col = colours(n1, n2)
    px = x / W * OW - .5; py = y / H * OH - .5; ok = (px >= 0) & (px < OW - 1) & (py >= 0) & (py < OH - 1); px, py, col = px[ok], py[ok], col[ok]
    acc = np.zeros((OH, OW, 3)); yi = py.astype(int); xi = px.astype(int); fy = py - yi; fx = px - xi
    for dy, wy in ((0, 1 - fy), (1, fy)):
        for dx, wx in ((0, 1 - fx), (1, fx)): np.add.at(acc, (yi + dy, xi + dx), col * (wy * wx)[:, None])
    acc *= (OW / W) ** 2 * .5                                                         # same light per line whatever the grid
    sc = OW / 1920
    glow = acc + np.dstack([gaussian_filter(acc[..., i], 1.5 * max(sc, .6)) for i in range(3)]) * 1.8 + np.dstack([gaussian_filter(acc[..., i], 6 * max(sc, .6)) for i in range(3)]) * 1.3
    img = 1 - np.exp(-glow * exposure); bg = np.array([20, 13, 16]) / 255.
    return (np.clip(bg + (1 - bg) * img, 0, 1) * 255).astype(np.uint8), len(px)
if __name__ == '__main__':
    d = np.load(sys.argv[1]); im, n = paint(d, int(sys.argv[3]) if len(sys.argv) > 3 else 1920, float(sys.argv[4]) if len(sys.argv) > 4 else 1.0); Image.fromarray(im).save(sys.argv[2]); print('line points', n)
