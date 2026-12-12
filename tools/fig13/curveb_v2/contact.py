"""Contact sheet of the 48 maps of curve B (mu * lam = 1) on the Fig. 13 colour scale v2, from the stored t* (as film.py paints them).
  python3 tools/fig13/curveb_v2/contact.py <sweep dir> <scale v2 json> <out.png>"""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import v2
sys.path.insert(0, HERE); from film import font
D, SJ, OUT = sys.argv[1:4]; v2.load(SJ)
M = json.load(open(os.path.join(D, 'S_canti48.json'))); watch = M['RUN']['watch_units'] * math.sqrt(1 / M['g'])
fr = sorted([f for f in M['frames'] if f['kind'] == 'kick'], key=lambda r: r['k'])
w, h, cols = 320, 180, 6; rows = (len(fr) + cols - 1) // cols; top, lab = 110, 30   # label: mass ratio, length ratio, share parted within the watch
S = Image.new('RGB', (cols * w, top + rows * (h + lab)), (11, 11, 18)); g = ImageDraw.Draw(S); F, Fs = font(22), font(17)
g.text((16, 12), 'Curve B, mu * lam = 1: the 48 computed maps on the Fig. 13 colour scale v2, watch %.1f s' % watch, font=F, fill=(245, 241, 234))
g.text((16, 44), 'under each map: m2/m1, l2/l1, share parted.  Each map: strikes across spin X, up fold Y; top edge = 4 x that shape\'s top energy; yellow parted soonest, dark red latest, black not parted', font=Fs, fill=(217, 205, 196))
tb = np.exp(np.linspace(math.log(0.3), math.log(watch), 600)); bar = np.repeat(v2.colour(tb, 1e9)[None], 14, 0); S.paste(Image.fromarray(bar), (16, 76))
g.text((622, 72), '0.3 s  ->  %.1f s (log)' % watch, font=Fs, fill=(185, 165, 155))
for i, f in enumerate(fr):
    t = np.load(os.path.join(D, f['file'])); im = Image.fromarray(v2.colour(t, watch)).resize((w, h), Image.BOX)
    x, y = (i % cols) * w, top + (i // cols) * (h + lab); S.paste(im, (x, y))
    g.text((x + 6, y + h + 4), 'm2/m1 %.2f  l2/l1 %.2f  %.1f %%' % (f['mu'], f['lam'], 100 * f['parted']), font=Fs, fill=(217, 205, 196))
S.save(OUT, optimize=True); print(OUT, S.size)
