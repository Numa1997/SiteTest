"""Fig. 13 PDF: shrink the stills and captures before printing, to about 200 dpi at the size they are printed (a portrait still is
printed about 44 mm wide, a wide one or a station capture at most about 90 mm). Done here, not on the finished PDF: recompressing
the PDF's images afterwards (PyMuPDF rewrite_images) broke three of Chromium's image patterns.
Usage: python3 tools/fig13/pdf/shrink.py <out-dir>"""
import glob, os, sys
from PIL import Image
OUT = sys.argv[1]; n = 0; before = after = 0
for f in glob.glob(os.path.join(OUT, '*', '*.jpg')):
    im = Image.open(f); w, h = im.size; before += os.path.getsize(f)
    maxw = 400 if h > 1.3 * w else 760
    if w > maxw: im = im.convert('RGB').resize((maxw, round(h * maxw / w)), Image.LANCZOS)
    im.convert('RGB').save(f, quality=84, optimize=True); after += os.path.getsize(f); n += 1
print(f'shrink: {n} pictures, {before / 1e6:.1f} MB -> {after / 1e6:.1f} MB')
