"""Paint and measure the divergence-time maps of tools/fig13/kaggle_fractal_time.py.

Usage:
  python3 tools/fig13/render_fractal_time.py paint   FOLDER OUTDIR   one PNG per window, coloured by log t*, with a colour bar in seconds;
                                                                     the eye also at T_max = 10, 30, 100 units and by Heyl's flip time
  python3 tools/fig13/render_fractal_time.py measure FOLDER OUTJSON  box-counting dimension, uncertainty exponent, fat-fractal fit
  python3 tools/fig13/render_fractal_time.py film    FOLDER OUTDIR MEASURES.json   bare pictures and data.json for the film
  python3 tools/fig13/render_fractal_time.py adopt   OLD NEW         read the output of kaggle_ratio_study.py into this layout

FOLDER holds the run's outputs: params.json, results.json, <window>_tstar_s.npy, <window>_tflip_s.npy (seconds, -1 = never).
Nothing is recomputed: the painter only reads the stored seconds.

Colour: the house ramp of render_fractal.py (night -> wine -> rose -> cream). A kick whose twin parts early is bright (cream), one that
parts late is dark wine, and one that never parts within T_max is the darkest night colour. Position on the ramp:
  u = U_LATE + (1 - U_LATE) * (1 - log(t / T_LO) / log(T_max / T_LO)),   clipped to [U_LATE, 1];   never: u = 0.
"""
import sys, os, json, glob, math
import numpy as np

# ------------------------------------------------------------------ parameters (all here)
T_LO = 1.2            # s: kicks parting sooner than this get the brightest colour (1st percentile of t* on a CPU sample of zoom 1: 1.49 s)
U_LATE = 0.22         # ramp position of a kick that parts just at T_max (keeps it apart from 'never', u = 0)
STOPS = np.array([[0.00, 20, 13, 16], [0.25, 46, 18, 28], [0.50, 122, 31, 43], [0.72, 196, 96, 112],
                  [0.88, 226, 162, 170], [1.00, 255, 240, 226]])          # render_fractal.py
BAR_H = 150           # px of the colour-bar band under each picture
FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public', 'fonts')

def ramp(u):
    out = np.empty(np.shape(u) + (3,))
    for c in range(3): out[..., c] = np.interp(u, STOPS[:, 0], STOPS[:, c + 1])
    return out

def fastest_percent(t):
    """The fastest 1 % of the times in t (s), rounded down to two figures."""
    ok = t[t >= 0]; q = float(np.percentile(ok, 1)) if ok.size else T_LO
    e = 10 ** math.floor(math.log10(q) - 1); return math.floor(q / e) * e

def t_lo_for(t, name):
    """Lower end of a picture's colour bar: T_LO for the map and the eye; for a zoom, its fastest 1 % of kicks (two figures, rounded down)."""
    if not name.startswith('zoom'): return T_LO
    return max(T_LO, fastest_percent(t))

def position(t, t_max, lo=None):
    """Ramp position of parting times t (s); -1 or t > t_max -> 0 ('never within t_max')."""
    lo = T_LO if lo is None else lo
    t = np.asarray(t, float); ok = (t >= 0) & (t <= t_max + 1e-9)
    s = np.clip(np.log(np.maximum(t, 1e-9) / lo) / np.log(t_max / lo), 0, 1)
    return np.where(ok, U_LATE + (1 - U_LATE) * (1 - s), 0.0)

def colour(t, t_max, lo=None): return ramp(position(t, t_max, lo)).round().astype(np.uint8)

_fonts = {}
def font(kind, size):
    """House fonts from public/fonts (woff2), converted once to TrueType for Pillow."""
    from PIL import ImageFont
    key = (kind, size)
    if key in _fonts: return _fonts[key]
    src = {'mono': 'ibm-plex-mono/ibm-plex-mono-400-latin.woff2', 'sans': 'ibm-plex-sans/ibm-plex-sans-400-latin.woff2',
           'serif': 'instrument-serif/instrument-serif-400-latin.woff2'}[kind]
    ttf = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'fig13-' + os.path.basename(src).replace('.woff2', '.ttf'))
    if not os.path.exists(ttf):
        from fontTools.ttLib import TTFont
        f = TTFont(os.path.join(FONT_DIR, src)); f.flavor = None; f.save(ttf)
    _fonts[key] = ImageFont.truetype(ttf, size); return _fonts[key]

def bar(width, t_max, unit, label, lo=None):
    """The colour bar: log t* from T_LO to t_max, labelled in seconds and natural units, with the 'never' swatch."""
    from PIL import Image, ImageDraw
    im = Image.new('RGB', (width, BAR_H), tuple(int(v) for v in STOPS[0, 1:])); d = ImageDraw.Draw(im)
    x0, x1, nev = 60, width - 330, width - 250; y0, y1 = 46, 84
    lo = T_LO if lo is None else lo
    ts = np.exp(np.linspace(np.log(lo), np.log(t_max), x1 - x0)); c = colour(ts, t_max, lo)
    for i in range(x1 - x0): d.line([(x0 + i, y0), (x0 + i, y1)], fill=tuple(int(v) for v in c[i]))
    d.rectangle([x0, y0, x1, y1], outline=(185, 165, 155))
    ticks = [lo] + [v for v in (0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 15, 20, 50) if lo * 1.25 < v < t_max * 0.8] + [t_max]
    for tv in ticks:
        x = x0 + np.log(tv / lo) / np.log(t_max / lo) * (x1 - x0); d.line([(x, y1), (x, y1 + 10)], fill=(245, 241, 234), width=2)
        d.text((x, y1 + 14), f'{tv:.3g} s' if tv != t_max else f'{tv:.2f} s', font=font('mono', 22), fill=(245, 241, 234), anchor='ma')
    d.rectangle([nev, y0, nev + 70, y1], fill=tuple(int(v) for v in STOPS[0, 1:]), outline=(185, 165, 155))
    d.text((nev + 35, y1 + 14), 'never', font=font('mono', 22), fill=(245, 241, 234), anchor='ma')
    d.text((x0, 10), label, font=font('sans', 26), fill=(217, 205, 196))
    d.text((width - 60, 10), f'1 unit = {unit:.4f} s', font=font('mono', 22), fill=(185, 165, 155), anchor='ra')
    return im

def picture(t, t_max, unit, label, title, sub='', lo=None):
    from PIL import Image, ImageDraw
    H, W = t.shape; im = Image.new('RGB', (W, H + BAR_H)); im.paste(Image.fromarray(colour(t, t_max, lo)), (0, 0))
    im.paste(bar(W, t_max, unit, label, lo), (0, H))
    d = ImageDraw.Draw(im); fs = max(28, W // 40); ms = max(18, fs // 2)
    tw = max(d.textlength(title, font=font('serif', fs)), d.textlength(sub, font=font('mono', ms)))
    d.rectangle([0, 0, tw + 56, fs + 34 + (ms + 12 if sub else 0)], fill=(20, 13, 16)); d.text((28, 14), title, font=font('serif', fs), fill=(245, 241, 234))
    if sub: d.text((28, 24 + fs), sub, font=font('mono', ms), fill=(217, 205, 196))
    return im

NAMES = {'map': 'The whole map', 'eye': 'The eye'}
def paint(folder, outdir):
    os.makedirs(outdir, exist_ok=True)
    P = json.load(open(os.path.join(folder, 'params.json'))); R = json.load(open(os.path.join(folder, 'results.json')))
    unit, tmax = P['unit_s'], P['T_MAX_s']
    for name, r in R.items():
        t = np.load(os.path.join(folder, name + '_tstar_s.npy'))
        lab = f'parting time t* of each kick and its twin (gap {P["threshold"]:g}), watched {tmax:.2f} s = {P["t_max_natural"]:g} units'
        title = NAMES[name] if name in NAMES else f'Zoom {int(name[4:]) + 1}'
        sub = f'p1 {r["centre"][0] - r["half"][0]:.9g} … {r["centre"][0] + r["half"][0]:.9g},  p2 {r["centre"][1] - r["half"][1]:.9g} … {r["centre"][1] + r["half"][1]:.9g}  kg·m²/s'
        picture(t, tmax, unit, lab, title, sub, t_lo_for(t, name)).save(os.path.join(outdir, f'fractal-time-{name}.png'), optimize=True)
        print('painted', name, t.shape)
    if 'eye' in R:
        t = np.load(os.path.join(folder, 'eye_tstar_s.npy'))
        for u in (10, 30):
            tm = u * unit; tt = np.where(t <= tm + 1e-9, t, -1)
            picture(tt, tm, unit, f'parting time t*, watched only {tm:.2f} s = {u} units', f'The eye, watched {u} units').save(
                os.path.join(outdir, f'fractal-time-eye-T{u}.png'), optimize=True)
        if not os.path.exists(os.path.join(folder, 'eye_tflip_s.npy')): return
        f = np.load(os.path.join(folder, 'eye_tflip_s.npy')); flo = fastest_percent(f)
        flip = picture(f, tmax, unit, f'Heyl\'s measure: time until a rod first passes upright (angle beyond 180°), watched {tmax:.2f} s',
                       'The eye, by flip time', f'bar starts at the fastest 1 % of flips, {flo:g} s', flo)
        flip.save(os.path.join(outdir, 'fractal-time-eye-flip.png'), optimize=True)
        # side by side, each at half size: parting time (left) and flip time (right), same kicks
        from PIL import Image
        part = picture(t, tmax, unit, 'parting time t* (gap 0.1)', 'Parting time', '', T_LO)
        w, h = part.width // 2, part.height // 2; pair = Image.new('RGB', (2 * w + 24, h), (20, 13, 16))
        pair.paste(part.resize((w, h), Image.LANCZOS), (0, 0)); pair.paste(flip.resize((w, h), Image.LANCZOS), (w + 24, 0))
        pair.save(os.path.join(outdir, 'fractal-time-eye-part-vs-flip.png'), optimize=True)

# ------------------------------------------------------------------ fractal measures of the border between "parts" and "never parts"
def uncertain_share(cls, k):
    """Share of kicks whose class differs from the kick k pixels to the right or k pixels below (the epsilon-uncertain set)."""
    u = np.zeros(cls.shape, bool); u[:, :-k] |= cls[:, :-k] != cls[:, k:]; u[:-k, :] |= cls[:-k, :] != cls[k:, :]
    return float(u[:-k, :-k].mean())

def box_counts(cls, sizes):
    H, W = cls.shape; out = []
    for s in sizes:
        h, w = H // s * s, W // s * s; c = cls[:h, :w].reshape(h // s, s, w // s, s)
        out.append(int((c.any(axis=(1, 3)) & (~c).any(axis=(1, 3))).sum()))
    return out

def measure_one(t, t_max, px):
    from scipy.optimize import curve_fit
    cls = (t >= 0) & (t <= t_max + 1e-9); H, W = cls.shape
    ks = [k for k in (1, 2, 4, 8, 16, 32, 64) if k < min(H, W) // 8]
    f = np.array([uncertain_share(cls, k) for k in ks]); eps = np.array(ks, float) * px
    r = dict(parted_share=float(cls.mean()), eps=eps.tolist(), uncertain=f.tolist())
    if (f > 0).sum() >= 3:
        al, _ = np.polyfit(np.log(eps[f > 0]), np.log(f[f > 0]), 1); r['uncertainty_exponent'] = float(al); r['dimension_2_minus_alpha'] = float(2 - al)
        try:
            (A_, b_, m0), cov = curve_fit(lambda e, A, b, m: A * e ** b + m, eps, f, p0=[f[0] / eps[0] ** 0.5, 0.5, 0.0],
                                          bounds=([0, 0, 0], [np.inf, 3, 1]), maxfev=50000)
            e = np.sqrt(np.diag(cov)); r['fat_fit'] = dict(A=float(A_), beta=float(b_), beta_err=float(e[1]), mu0=float(m0), mu0_err=float(e[2]))
        except Exception as ex: r['fat_fit'] = repr(ex)
    sizes = [s for s in (2, 4, 8, 16, 32, 64, 128) if s < min(H, W) // 4]; nb = np.array(box_counts(cls, sizes))
    if (nb > 0).sum() >= 3: r['box_dimension'] = float(-np.polyfit(np.log(np.array(sizes)[nb > 0]), np.log(nb[nb > 0]), 1)[0])
    r['box_sizes_px'] = sizes; r['box_counts'] = nb.tolist()
    return r

def measure(folder, outjson):
    P = json.load(open(os.path.join(folder, 'params.json'))); R = json.load(open(os.path.join(folder, 'results.json'))); M = {}
    for name, r in R.items():
        t = np.load(os.path.join(folder, name + '_tstar_s.npy')); px = 2 * r['half'][0] / r['W']; M[name] = {}
        for u in (10, 30, 100):
            M[name][f'T{u}'] = m_ = measure_one(t, u * P['unit_s'], px)
            print(name, f'T{u}', {k: (round(v, 4) if isinstance(v, float) else v) for k, v in m_.items() if k in ('parted_share', 'uncertainty_exponent', 'box_dimension')}, m_.get('fat_fit'))
    json.dump(M, open(outjson, 'w'), indent=1)

if __name__ == '__main__':
    if sys.argv[1] == 'paint': paint(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == 'measure': measure(sys.argv[2], sys.argv[3])
    elif sys.argv[1] not in ('film', 'adopt'): raise SystemExit(__doc__)


# ------------------------------------------------------------------ the film's inputs: bare pictures and one data file
EXAMPLES = dict(fast=[3.55875, -1.99875], calm=[2.50125, -2.50125])     # pixel centres of the eye grid (3840 x 2160, ±14.4 × ±8.1)

def film(folder, outdir, measures_json):
    """Writes OUTDIR/<window>.webp (no bar, no title), eye-T10.webp, eye-T30.webp and data.json for tools/fig13/gift/fractal-time.html."""
    from PIL import Image
    os.makedirs(outdir, exist_ok=True)
    P = json.load(open(os.path.join(folder, 'params.json'))); R = json.load(open(os.path.join(folder, 'results.json')))
    Mx = json.load(open(measures_json)); unit, tmax = P['unit_s'], P['T_MAX_s']; win = {}
    for name, r in R.items():
        t = np.load(os.path.join(folder, name + '_tstar_s.npy')); ok = t >= 0
        lo = t_lo_for(t, name); Image.fromarray(colour(t, tmax, lo)).save(os.path.join(outdir, name + '.webp'), lossless=True)
        win[name] = dict(t_lo=lo, centre=r['centre'], half=r['half'], W=int(t.shape[1]), H=int(t.shape[0]), pixel=2 * r['half'][0] / t.shape[1],
                         never=float((~ok).mean()), median=float(np.median(t[ok])) if ok.any() else None,
                         never_T10=float(((t < 0) | (t > 10 * unit + 1e-9)).mean()), never_T30=float(((t < 0) | (t > 30 * unit + 1e-9)).mean()))
        if name == 'eye':
            for u in (10, 30):
                Image.fromarray(colour(np.where(t <= u * unit + 1e-9, t, -1), u * unit)).save(os.path.join(outdir, f'eye-T{u}.webp'), lossless=True)
            ex = {}
            for k, p in EXAMPLES.items():
                W, H = t.shape[1], t.shape[0]; i = int(round((p[0] + r['half'][0]) / (2 * r['half'][0]) * W - .5)); j = int(round((r['half'][1] - p[1]) / (2 * r['half'][1]) * H - .5))
                pc = [-r['half'][0] + (i + .5) * 2 * r['half'][0] / W, r['half'][1] - (j + .5) * 2 * r['half'][1] / H]
                ex[k] = dict(p=pc, pixel=[i, j], kaggle_tstar=float(t[j, i]))
    json.dump(dict(unit=unit, tmax=tmax, threshold=P['threshold'], t_lo=T_LO, u_late=U_LATE, windows=win, measures=Mx, examples=ex),
              open(os.path.join(outdir, 'data.json'), 'w'), indent=1)
    print('film inputs written to', outdir)

def adopt(old, new):
    """Reads the output of kaggle_ratio_study.py (t* at gaps 0.01, 0.1, 1; window 'sheet') into this script's layout (gap 0.1; 'map')."""
    os.makedirs(new, exist_ok=True)
    P = json.load(open(os.path.join(old, 'params.json'))); R = json.load(open(os.path.join(old, 'results.json')))
    j = P['thresholds'].index(0.1); out = {}
    for name, r in R.items():
        f = os.path.join(old, name + '_tstar.npy')
        if not os.path.exists(f): continue
        nn = 'map' if name == 'sheet' else name
        np.save(os.path.join(new, nn + '_tstar_s.npy'), np.load(f)[..., j]); out[nn] = dict(centre=r['centre'], half=r['half'], W=r['W'], H=r['H'])
    json.dump(dict(unit_s=math.sqrt(P['l1'] / P['g']), T_MAX_s=P['T_MAX_s'], threshold=0.1, t_max_natural=P['t_max_natural'], source='kaggle_ratio_study.py'),
              open(os.path.join(new, 'params.json'), 'w'), indent=1)
    json.dump(out, open(os.path.join(new, 'results.json'), 'w'), indent=1); print('adopted', list(out))

if __name__ == '__main__' and sys.argv[1] in ('film', 'adopt'):
    film(sys.argv[2], sys.argv[3], sys.argv[4]) if sys.argv[1] == 'film' else adopt(sys.argv[2], sys.argv[3])
