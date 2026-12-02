"""Paint and measure the divergence-time maps of tools/fig13/kaggle_ratio_study.py.

Usage:  python3 notes/fig13/ratio-study/tstar_tools.py paint   FOLDER OUTDIR    (one PNG per *_tstar.npy, plus a legend)
        python3 notes/fig13/ratio-study/tstar_tools.py measure FOLDER            (fractal numbers into FOLDER/fractal.json)

t* is the first time the 4-D gap between a strike and its twin reaches THR (0.1 by default, index 1 of the stored three).
Colour: log t* from T_LO to T_MAX on one ramp (early = pale and hot, late = deep blue); 'never within T_MAX' = near-black.
Nothing is recomputed: the painter only reads the stored seconds.
"""
import sys, os, json, glob
import numpy as np

J = 1                                    # threshold index: 0 -> 0.01, 1 -> 0.1, 2 -> 1.0
T_LO, T_MAX = 0.5, 100 / np.sqrt(9.8)    # seconds; T_MAX = 100 sqrt(l/g) = 31.944 s, the watch of the run
NEVER = np.array([12, 8, 10.])           # never parts within T_MAX
# early -> late: cream, gold, coral, rose-wine, violet, deep blue
STOPS = np.array([[0.00, 255, 246, 226], [0.18, 255, 214, 122], [0.38, 240, 128, 92], [0.58, 196, 60, 96],
                  [0.78, 104, 52, 150], [1.00, 34, 40, 110]], float)

def colour(t):
    """t in seconds (-1 = never) -> RGB uint8. Position on the ramp is log(t/T_LO)/log(T_MAX/T_LO)."""
    ok = t >= 0
    u = np.clip(np.log(np.maximum(t, 1e-9) / T_LO) / np.log(T_MAX / T_LO), 0, 1)
    out = np.empty(t.shape + (3,))
    for c in range(3): out[..., c] = np.interp(u, STOPS[:, 0], STOPS[:, c + 1])
    out[~ok] = NEVER
    return out.round().astype(np.uint8)

def legend(path, width=1200):
    from PIL import Image, ImageDraw, ImageFont
    try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 22)
    except OSError: f = ImageFont.load_default()
    H = 110; im = Image.new('RGB', (width, H), (20, 13, 16)); d = ImageDraw.Draw(im)
    x0, x1, nev = 30, width - 230, width - 190
    ts = np.exp(np.linspace(np.log(T_LO), np.log(T_MAX), x1 - x0)); bar = colour(ts)
    for i in range(x1 - x0): d.line([(x0 + i, 20), (x0 + i, 58)], fill=tuple(int(v) for v in bar[i]))
    for tv in [0.5, 1, 2, 5, 10, 20, T_MAX]:
        x = x0 + (np.log(tv / T_LO) / np.log(T_MAX / T_LO)) * (x1 - x0); d.line([(x, 58), (x, 68)], fill=(245, 241, 234), width=2)
        d.text((x, 72), f'{tv:.3g} s' if tv != T_MAX else f'{tv:.2f} s', font=f, fill=(245, 241, 234), anchor='ma')
    d.rectangle([nev, 20, nev + 60, 58], fill=tuple(int(v) for v in NEVER), outline=(185, 165, 155))
    d.text((nev + 30, 72), 'never', font=f, fill=(245, 241, 234), anchor='ma')
    im.save(path)

def paint(folder, outdir):
    from PIL import Image
    os.makedirs(outdir, exist_ok=True)
    for p in sorted(glob.glob(os.path.join(folder, '*_tstar.npy'))):
        t = np.load(p)[..., J]; name = os.path.basename(p)[:-len('_tstar.npy')]
        Image.fromarray(colour(t)).save(os.path.join(outdir, f'tstar-{name}.png'))
        print(name, t.shape, 'never %.4f' % (t < 0).mean())
    legend(os.path.join(outdir, 'tstar-legend.png'))

# ------------------------------------------------------------------ fractal measures of the border between "parts" and "never parts"
def uncertain_share(cls, k):
    """Share of pixels whose class differs from the pixel k to the right or k below (the epsilon-uncertain set, epsilon = k pixels)."""
    a = cls[:, :-k] != cls[:, k:]; b = cls[:-k, :] != cls[k:, :]
    u = np.zeros(cls.shape, bool); u[:, :-k] |= a; u[:-k, :] |= b
    return u[:-k, :-k].mean()

def box_count(cls, sizes):
    """Number of s x s boxes that contain both classes."""
    H, W = cls.shape; out = []
    for s in sizes:
        h, w = H // s * s, W // s * s; c = cls[:h, :w].reshape(h // s, s, w // s, s)
        both = c.any(axis=(1, 3)) & (~c).any(axis=(1, 3)); out.append(int(both.sum()))
    return out

def measure(folder):
    from scipy.optimize import curve_fit
    R = {}
    meta = json.load(open(os.path.join(folder, 'results.json')))
    for p in sorted(glob.glob(os.path.join(folder, '*_tstar.npy'))):
        name = os.path.basename(p)[:-len('_tstar.npy')]; t = np.load(p)[..., J]; cls = t >= 0
        H, W = cls.shape; px = 2 * meta[name]['half'][0] / W           # strike width of one pixel, kg m^2/s
        ks = [k for k in [1, 2, 4, 8, 16, 32, 64, 128] if k < min(H, W) // 4]
        f = np.array([uncertain_share(cls, k) for k in ks]); eps = np.array(ks) * px
        r = dict(W=W, H=H, pixel=px, parted_share=float(cls.mean()), eps=eps.tolist(), uncertain=f.tolist())
        good = f > 0
        if good.sum() >= 3:
            al, lc = np.polyfit(np.log(eps[good]), np.log(f[good]), 1); r['uncertainty_exponent_alpha'] = float(al); r['dimension_2_minus_alpha'] = float(2 - al)
            try:
                (Af, bf, m0), cov = curve_fit(lambda e, A, b, m0: A * e ** b + m0, eps, f, p0=[f[0] / eps[0] ** .5, .5, f.min() / 2],
                                              bounds=([0, 0, 0], [np.inf, 3, 1]), maxfev=20000)
                r['fat_fit'] = dict(A=float(Af), beta=float(bf), mu0=float(m0), mu0_err=float(np.sqrt(cov[2, 2])), beta_err=float(np.sqrt(cov[1, 1])))
            except Exception as e: r['fat_fit'] = repr(e)
        sizes = [s for s in [2, 4, 8, 16, 32, 64, 128] if s < min(H, W) // 4]; nb = box_count(cls, sizes)
        ok = np.array(nb) > 0
        if ok.sum() >= 3: r['box_dimension'] = float(-np.polyfit(np.log(np.array(sizes)[ok]), np.log(np.array(nb)[ok]), 1)[0])
        r['box_sizes_px'] = sizes; r['box_counts'] = nb
        R[name] = r; print(name, json.dumps({k: v for k, v in r.items() if k not in ('eps', 'uncertain', 'box_counts', 'box_sizes_px')}))
    json.dump(R, open(os.path.join(folder, 'fractal.json'), 'w'), indent=1)

if __name__ == '__main__':
    if sys.argv[1] == 'paint': paint(sys.argv[2], sys.argv[3])
    else: measure(sys.argv[2])
