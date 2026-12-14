"""The book's art: still instances of the site's living scenes laid behind the pages, the picture plates, and one ornament.
    python3 art.py <scenes-dir> <fig-dir> [<maps-dir>]
<scenes-dir> holds the PNGs of scenes.cjs (wine on transparent, 1890 px wide = 160 mm at 300 dpi). Nothing is scaled up: a scene
is cropped, given a fade (as the site's own masks do) and, for the night pages, re-inked in rose. A plate is the site's stored
picture with its own pixels (public/images/fig13), only re-encoded as JPEG."""
import sys, pathlib, numpy as np
from PIL import Image
from style import *
import engine as en

SC, FIG = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
MAPS = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else None
REPO = pathlib.Path(__file__).resolve().parents[4]
PX_MM = 1890 / 160


def load(n):
    return np.asarray(Image.open(SC / (n + '.png')).convert('RGBA')).astype(float)


def ink(a, rgb=None):
    """One ink on nothing: how dark each pixel is against paper becomes its opacity; the colour becomes the ink (wine, or rose
    for a night page). The scenes draw wine, and paper-to-wine mixtures, so darkness is measured on the green channel."""
    paper, wine = 241.0, 31.0
    dark = np.clip((paper - a[..., 1]) / (paper - wine), 0, 1)
    al = a[..., 3] / 255 * dark
    out = np.zeros_like(a); c = rgb or (122, 31, 43)
    out[..., 0], out[..., 1], out[..., 2] = c; out[..., 3] = al * 255
    return out


def save_png(a, name):
    Image.fromarray(np.clip(a, 0, 255).astype('uint8'), 'RGBA').save(FIG / name, optimize=True)
    return a.shape[1], a.shape[0]


def foot(n, top_mm, keep_mm, fade_mm, name=None):
    """The ground of a scene as a strip for the foot of a page: the lowest `top_mm`, full strength in the lowest `keep_mm`,
    fading out above over `fade_mm` so that it never ends in a hard line behind the text."""
    a = ink(load(n)); h = int(top_mm * PX_MM); a = a[-h:]
    y = (np.arange(h)[::-1]) / PX_MM                      # mm above the bottom edge
    g = np.clip(1 - (y - keep_mm) / fade_mm, 0, 1)
    a[..., 3] *= g[:, None]
    return save_png(a, name or 'foot-%s.png' % n)


def whole(n, name, rgb=None, fade=None, crop=None):
    a = ink(load(n), rgb)
    if crop: x0, y0, x1, y1 = crop; a = a[y0:y1, x0:x1]
    h, w = a.shape[:2]
    if fade == 'round':                                    # an oval fading on every side (the site's mask "round")
        yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2))
        a[..., 3] *= np.clip((1 - r) / 0.45, 0, 1)
    if fade == 'down': a[..., 3] *= np.clip(1.25 - np.arange(h) / h * 1.25, 0, 1)[:, None]
    if fade == 'up': a[..., 3] *= np.clip(np.arange(h) / h * 1.6, 0, 1)[:, None]
    return save_png(a, name)


def plates():
    rep = {}
    for src, name in [('chaos-sheet-fine.webp', 'pl-sheet'), ('chaos-eye-fine.webp', 'pl-eye'), ('eye-struck.webp', 'pl-struck'),
                      ('eye-spin-fold.webp', 'pl-spinfold'), ('eye-unrolled.webp', 'pl-unrolled'), ('families-petals.webp', 'pl-petals'),
                      ('families-stability.webp', 'pl-stability')] + [('chaos-zoom%d.webp' % k, 'pl-zoom%d' % k) for k in range(6)]:
        im = Image.open(REPO / 'public/images/fig13' / src).convert('RGB'); im.save(FIG / (name + '.jpg'), quality=90, subsampling=0)
        rep[name] = im.size
    if MAPS:
        for src, name in [('map-sheared13-v4-1024.png', 'pl-sheared'), ('map-eye-958s.png', 'pl-eye958')]:
            if (MAPS / src).exists():
                im = Image.open(MAPS / src).convert('RGB'); im.save(FIG / (name + '.png'), optimize=True); rep[name] = im.size
    return rep


def ornament():
    """The closed orbit of the strike (24.42, 0): the tip's path, in wine, as the mark that ends a chapter."""
    z = en.run(24.42, 0.0, 6.0, every=8); x, h = en.tip(z)
    f = fig(16, 9); ax = f.add_axes([0, 0, 1, 1]); ax.plot(x[:, 0], h[:, 0], color=WINE, lw=0.35)
    ax.set_aspect('equal'); ax.axis('off'); save(f, FIG / 'orn.pdf')


if __name__ == '__main__':
    rep = {}
    for n, t, k, fd in [('seeds', 62, 22, 30), ('forest', 62, 22, 30), ('shores', 50, 20, 26), ('harp', 50, 14, 30), ('mix', 60, 18, 34)]:
        rep['foot-' + n] = foot(n, t, k, fd)
        rep['low-' + n] = foot(n, 38, 15, 21, 'low-%s.png' % n)        # the running pages: lower, so that only the last lines stand on it
    rep['sc-motes'] = whole('motes', 'sc-motes.png')
    rep['sc-powder'] = whole('powder', 'sc-powder.png', fade='round')
    rep['sc-powder-rose'] = whole('powder', 'sc-powder-rose.png', rgb=(226, 162, 170), fade='round')
    rep['sc-swerve'] = whole('swerve', 'sc-swerve.png')
    rep['sc-swerve-rose'] = whole('swerve', 'sc-swerve-rose.png', rgb=(226, 162, 170))
    rep['sc-swerve-rose-band'] = whole('swerve', 'sc-swerve-rose-band.png', rgb=(226, 162, 170), crop=(0, 900, 1890, 1703), fade='up')
    rep['sc-roots'] = whole('roots', 'sc-roots.png')
    rep['sc-forest-rose'] = whole('forest', 'sc-forest-rose.png', rgb=(226, 162, 170))
    rep['sc-shores-rose'] = whole('shores', 'sc-shores-rose.png', rgb=(226, 162, 170))
    rep.update(plates()); ornament()
    for k, v in rep.items(): print(k, v)
