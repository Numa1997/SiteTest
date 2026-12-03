# Fig. 13 deep: paint parting times in the chosen scale (viridis: blue -> green -> yellow; 3 December 2026, the user's choice).
# Position on the scale = log t* between the fastest kick of the picture and the end of the watch, so yellow is the slowest
# parting that was computed. Not parted within the watch: black. Several kicks per pixel are averaged in linear light.
import sys, os, json, math
import numpy as np
from matplotlib import colormaps
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import measure_fractal_deep as M
CMAP = colormaps['viridis']; NIGHT = (0, 0, 0)

def lin(c): c = c / 255.0; return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def srgb(l): return np.clip(np.where(l <= 0.0031308, 12.92 * l, 1.055 * l ** (1 / 2.4) - 0.055) * 255 + 0.5, 0, 255).astype(np.uint8)
def colour(t, lo, hi):
    ok = t >= 0; u = np.zeros(t.shape); u[ok] = np.clip(np.log(np.clip(t[ok], lo, hi) / lo) / math.log(hi / lo), 0, 1)
    rgb = CMAP(u)[..., :3] * 255; rgb[~ok] = NIGHT; return rgb
def picture(t, lo, hi, title, sub, k=2):
    rgb = colour(t, lo, hi); H, W = t.shape
    img = Image.fromarray(srgb(lin(rgb).reshape(H // k, k, W // k, k, 3).mean((1, 3)))) if k > 1 else Image.fromarray(rgb.astype(np.uint8))
    w, hh = img.size; g = Image.new('RGB', (w, hh + 150), NIGHT); g.paste(img, (0, 0)); d = ImageDraw.Draw(g); s = w / 1920
    d.text((int(30 * s), hh + 12), title, font=M.font('serif', int(46 * s)), fill=(245, 241, 234))
    d.text((int(30 * s), hh + int(76 * s)), sub, font=M.font('sans', int(21 * s)), fill=(185, 165, 155))
    x0, x1, y = int(1180 * s), int(1860 * s), hh + 16
    for i in range(x1 - x0): d.line([(x0 + i, y), (x0 + i, y + int(26 * s))], fill=tuple(int(v) for v in CMAP(i / (x1 - x0))[:3] * np.array([255, 255, 255])))
    ticks = [lo] + [v for v in (1, 2, 5, 10, 20, 50, 100, 200, 500) if lo * 1.4 < v < hi / 1.4] + [hi]
    for v in ticks:
        x = x0 + math.log(v / lo) / math.log(hi / lo) * (x1 - x0); d.text((x, y + int(32 * s)), f'{v:.3g} s', font=M.font('mono', int(18 * s)), fill=(245, 241, 234), anchor='ma')
    d.text((x0, y + int(60 * s)), 'time until the twin is 0.1 away (log scale); black: not parted', font=M.font('sans', int(18 * s)), fill=(185, 165, 155))
    return g
