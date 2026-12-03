# Fig. 13 (Phyein Usul), the deep computation of the parting-time fractal: painter and measures.
# Reads stored arrays only; integrates nothing. Usage:
#   python3 measure_fractal_deep.py paint ARRAY.npy OUT.png --centre c1 c2 --width w --title "..." [--gap-index 1] [--tmax-s 31.9438]
#       ARRAY: t* in seconds, -1 = never (float), shape (H, W) or (H, W, 3) with --gap-index; or steps (int) with --step-s.
#   python3 measure_fractal_deep.py readback ARRAY.npy PNG [--gap-index 1]      (the pixel test alone)
#   python3 measure_fractal_deep.py e0pack CPU_EYE.npz OUT.txt     (the 4,096 stored CPU t* that kaggle_fractal_deep.py checks itself against)
# Colour: the fixed scale of the CPU run of 2 December (notes/fig13/fractal-time/cpu-run-2dec/README.md, "The colour scale"),
# the same on every picture, a function of log t* only; "never" has its own colour, the night ground.
import sys, os, json, math, argparse
import numpy as np

# ------------------------------------------------------------------ parameters (all here)
UNIT_S = math.sqrt(1.0 / 9.8)                 # sqrt(l/g), s
T_FAST_S = 1.5                                # t* at or below this is the first colour (cream)
T_MAX_S = 100 * UNIT_S                        # the end of the scale: the watch of runs A1, A2 and the CPU run, 31.9438 s
STOPS = np.array([[255, 246, 234],            # cream  (t* <= 1.5 s)
                  [242, 196, 109],            # gold
                  [226, 162, 170],            # rose
                  [176, 72, 92],              # wine
                  [70, 90, 170],              # blue
                  [140, 230, 255]], float)    # cyan   (t* = T_MAX_S): the latest partings, along the border
NIGHT = (20, 13, 16)                          # never parted within the watch
LATER = (58, 44, 96)                          # parted, but after T_MAX_S (only in arrays watched longer than the scale)
INK, DIM = (245, 241, 234), (185, 165, 155)
FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public', 'fonts')

def colour(t, t_max=T_MAX_S):
    """RGB (uint8) of parting times t in seconds; t < 0 (never) -> NIGHT; t > t_max -> LATER."""
    t = np.asarray(t, float); u = np.log(np.clip(t, T_FAST_S, t_max) / T_FAST_S) / math.log(t_max / T_FAST_S)
    xs = np.linspace(0, 1, len(STOPS)); rgb = np.stack([np.interp(u, xs, STOPS[:, k]) for k in range(3)], -1)
    rgb[t > t_max * (1 + 1e-9)] = LATER; rgb[t < 0] = NIGHT
    return rgb.astype(np.uint8)

_fonts = {}
def font(kind, size):
    """House fonts from public/fonts (woff2), converted once to TrueType for Pillow."""
    from PIL import ImageFont
    if (kind, size) in _fonts: return _fonts[(kind, size)]
    src = {'mono': 'ibm-plex-mono/ibm-plex-mono-400-latin.woff2', 'sans': 'ibm-plex-sans/ibm-plex-sans-400-latin.woff2',
           'serif': 'instrument-serif/instrument-serif-400-latin.woff2'}[kind]
    ttf = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'fig13-' + os.path.basename(src).replace('.woff2', '.ttf'))
    if not os.path.exists(ttf):
        from fontTools.ttLib import TTFont
        f = TTFont(os.path.join(FONT_DIR, src)); f.flavor = None; f.save(ttf)
    _fonts[(kind, size)] = ImageFont.truetype(ttf, size); return _fonts[(kind, size)]

def load(path, gap_index=None, step_s=None):
    a = np.load(path)
    if a.ndim == 3: a = a[..., 1 if gap_index is None else gap_index]
    a = a.astype(float)
    if step_s: a = np.where(a >= 0, a * step_s, -1.0)
    return a

def picture(t, centre, width, title, note='', t_max=T_MAX_S):
    """The picture: every kick one pixel, untouched, and a band below with title, window and the colour bar in seconds."""
    from PIL import Image, ImageDraw
    H, W = t.shape; s = W / 1920.0; band = int(round(190 * s)); height = width * H / W
    im = Image.new('RGB', (W, H + band), NIGHT); im.paste(Image.fromarray(colour(t, t_max)), (0, 0)); d = ImageDraw.Draw(im)
    px = lambda v: int(round(v * s)); y = H
    d.line([(0, y), (W, y)], fill=DIM, width=max(1, px(1)))
    d.text((px(40), y + px(14)), title, font=font('serif', px(54)), fill=INK)
    d.text((px(40), y + px(82)), f'p1 {centre[0] - width / 2:.10g} to {centre[0] + width / 2:.10g} kg m2/s across', font=font('mono', px(19)), fill=DIM)
    d.text((px(40), y + px(108)), f'p2 {centre[1] - height / 2:.10g} to {centre[1] + height / 2:.10g} kg m2/s up', font=font('mono', px(19)), fill=DIM)
    d.text((px(40), y + px(140)), f'{W} x {H} kicks' + (', ' + note if note else ''), font=font('sans', px(22)), fill=DIM)
    # colour bar: log t*, in seconds
    x0, x1, by, bh = px(1060), px(1660), y + px(46), px(34)
    ts = np.geomspace(T_FAST_S, t_max, x1 - x0); col = colour(ts, t_max)
    for i in range(x1 - x0): d.line([(x0 + i, by), (x0 + i, by + bh)], fill=tuple(int(v) for v in col[i]))
    d.rectangle([x0, by, x1, by + bh], outline=DIM)
    for tv in (T_FAST_S, 3, 5, 10, 20, t_max):
        x = x0 + math.log(tv / T_FAST_S) / math.log(t_max / T_FAST_S) * (x1 - x0)
        d.line([(x, by + bh), (x, by + bh + px(8))], fill=INK, width=max(1, px(2)))
        lab = ('up to 1.5 s' if tv == T_FAST_S else f'{tv:.2f} s' if tv == t_max else f'{tv:g} s')
        d.text((x, by + bh + px(12)), lab, font=font('mono', px(20)), fill=INK, anchor='ma')
    d.text((x0, by - px(34)), 'time until the twin, 0.0001 rad apart at the start, is 0.1 away', font=font('sans', px(22)), fill=INK)
    nx = px(1730); d.rectangle([nx, by, nx + px(70), by + bh], fill=NIGHT, outline=DIM)
    d.text((nx + px(35), by + bh + px(12)), 'never', font=font('mono', px(20)), fill=INK, anchor='ma')
    return im

def readback(t, png, t_max=T_MAX_S):
    """The pixel test: the PNG must exist with full alpha, and every pixel of the picture area must be the colour of its stored t*."""
    from PIL import Image
    im = Image.open(png); a = np.asarray(im.convert('RGBA')); H, W = t.shape
    assert a.shape[0] >= H and a.shape[1] == W, 'picture size'
    opaque = bool((a[:H, :, 3] == 255).all()); want = colour(t, t_max); same = (a[:H, :, :3] == want).all(-1)
    night = (a[:H, :, :3] == np.array(NIGHT)).all(-1)
    return dict(png=os.path.basename(png), kicks=int(t.size), opaque=opaque, pixels_equal_to_stored_colour=float(same.mean()),
                never_share_stored=float((t < 0).mean()), night_share_in_pixels=float(night.mean()),
                night_pixels_minus_never_kicks=int(night.sum() - (t < 0).sum()))

def e0pack(npz, out, n=4096):
    """The CPU run's t* at flat index (j * size) // n, as steps of its own step h (int32, -1 = never), zlib + base64."""
    import zlib, base64
    z = np.load(npz); t = z['tstar_s'].ravel().astype(float); h = float(z['h']); idx = (np.arange(n, dtype=np.int64) * t.size) // n
    k = np.where(t[idx] >= 0, np.rint(t[idx] / h), -1).astype(np.int32)
    assert np.abs(np.where(k >= 0, k * h, -1.0) - t[idx]).max() < 1e-5, 'float32 seconds do not give back whole steps'
    open(out, 'w').write(base64.b64encode(zlib.compress(k.tobytes(), 9)).decode())
    print(json.dumps(dict(kicks=n, never_share=float((k < 0).mean()), characters=os.path.getsize(out))))

def main():
    if sys.argv[1:2] == ['e0pack']: return e0pack(sys.argv[2], sys.argv[3])
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', choices=['paint', 'readback']); ap.add_argument('array'); ap.add_argument('png')
    ap.add_argument('--centre', nargs=2, type=float, default=[0, 0]); ap.add_argument('--width', type=float, default=1.0)
    ap.add_argument('--title', default=''); ap.add_argument('--note', default=''); ap.add_argument('--gap-index', type=int)
    ap.add_argument('--step-s', type=float); ap.add_argument('--tmax-s', type=float, default=T_MAX_S)
    a = ap.parse_args(); t = load(a.array, a.gap_index, a.step_s)
    if a.cmd == 'paint': picture(t, a.centre, a.width, a.title, a.note, a.tmax_s).save(a.png, optimize=True)
    print(json.dumps(readback(t, a.png, a.tmax_s)))

if __name__ == '__main__': main()
