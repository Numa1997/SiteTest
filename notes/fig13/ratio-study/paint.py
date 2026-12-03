"""Paint the ratio-study maps for the Fig. 13 page.

Usage: python3 notes/fig13/ratio-study/paint.py FOLDER OUTDIR
FOLDER holds the Kaggle output of tools/fig13/kaggle_ratio_study.py (maps.json and one <name>.npy per map).
OUTDIR receives <name>.webp (the picture, lossless, no lettering) and maps.json (the stored numbers the page reads).

Brightness v = log(1000 d)/log(1000), clipped to [0, 1], d the mean capped twin gap: the scale of map_png.py and render_fractal.py.
Colours: the ramp of render_fractal.py (night, wine, rose, cream), without its sharpening, so a pixel's colour is a function of its
own v alone. Every stored number below comes from the arrays, none is typed in.
"""
import sys, json, math
import numpy as np
from PIL import Image

src, dst = sys.argv[1].rstrip('/') + '/', sys.argv[2].rstrip('/') + '/'
R = json.load(open(src + 'maps.json'))
STOPS = np.array([[0.00, 20, 13, 16], [0.25, 46, 18, 28], [0.50, 122, 31, 43], [0.72, 196, 96, 112], [0.88, 226, 162, 170],
                  [1.00, 255, 240, 226]])


def bright(d): return np.clip(np.log(1000 * np.maximum(d, 1e-12)) / np.log(1000), 0, 1)


def paint(v):
    out = np.zeros(v.shape + (3,))
    for c in range(3): out[..., c] = np.interp(v, STOPS[:, 0], STOPS[:, c + 1])
    return out.round().astype(np.uint8)


def coef(m1, m2, l1, l2, g):
    A = l1 * l1 * (m1 + 3 * m2) / 3; B = l2 * l2 * m2 / 3; C = 0.5 * l1 * l2 * m2
    return A, B, C, 0.5 * g * l1 * (m1 + 2 * m2), 0.5 * g * l2 * m2


index = []
for m in R['maps']:
    d = np.load(src + m['name'] + '.npy').astype(np.float64)
    assert d.shape == (m['height'], m['width']), m['name']
    v = bright(d)
    Image.fromarray(paint(v)).save(dst + m['name'] + '.webp', lossless=True, method=6)   # lossless: every pixel is the ramp's colour of its v
    A, B, C, U1, U2 = coef(m['m1'], m['m2'], m['l1'], m['l2'], m['g'])
    Is, If = A + B + 2 * C, A + B - 2 * C
    row = dict(name=m['name'], family=m['family'], m1=m['m1'], m2=m['m2'], l1=m['l1'], l2=m['l2'], g=m['g'],
               steps=m['steps'], h=m['h'], offset=m['offset'], watch=m['steps'] * m['h'],
               x_half=m['x_half'], y_half=m['y_half'], width=m['width'], height=m['height'],
               A=A, B=B, C=C, U1=U1, U2=U2, I_s=Is, I_f=If, alpha_deg=math.degrees(math.acos(math.sqrt(If / Is))),
               thresholds=[2 * U2, 2 * U1, 2 * (U1 + U2)],
               chaotic_share=float((v > 0.5).mean()), seconds=m['seconds'])
    if m['family'] == 'nat': row.update(mu=m['mu'], lam=m['lam'], tau=m['tau'], a=m['a'], mu_f=m['mu_f'])
    index.append(row)
def finite(x):
    """A number that is not finite (the speed of a run without a GPU is NaN) becomes null: JSON has no NaN."""
    if isinstance(x, float) and not math.isfinite(x): return None
    if isinstance(x, dict): return {k: finite(v) for k, v in x.items()}
    if isinstance(x, list): return [finite(v) for v in x]
    return x


if 'check' in R:      # one Kaggle run as it came out of the notebook
    runs = dict(check=R['check'], timing=R['timing'], smoke=R.get('smoke', False))
else:                 # the merged index of post_run3.py: runs 2 and 3, each with its own GPU check and timing
    runs = dict(check=dict(run2=R['check_run2'], run3=R['check_run3']),
                timing=dict(run2=R['timing_run2'], run3=R['timing_run3']), smoke=False)
json.dump(finite(dict(maps=index, **runs)),
          open(dst + 'maps.json', 'w'), indent=1, allow_nan=False)
print('painted', len(index), 'maps into', dst)
