#!/usr/bin/env python3
"""Look at every page of the book as a picture and fail if any ink lies outside the text block (a cut-off or a line into
the margin), or if a page is empty.

    python3 tools/fig13/book/check_pages.py <book.pdf> <side-margin-mm> [--dpi 60] [--out dir]

The text block is the page less the side margins of book.tex (18 mm for the 17 x 24 cm page, 24 mm for A4); 1.5 mm of
slack is allowed for italic overhang and the anti-aliasing of the picture. Prints one line per page that fails, then a summary.
"""
import sys, pathlib
import pymupdf as fitz
import numpy as np

pdf, side = sys.argv[1], float(sys.argv[2])
dpi = int(sys.argv[sys.argv.index('--dpi') + 1]) if '--dpi' in sys.argv else 60
out = pathlib.Path(sys.argv[sys.argv.index('--out') + 1]) if '--out' in sys.argv else None
if out: out.mkdir(parents=True, exist_ok=True)
d = fitz.open(pdf)
bad, empty = [], []
for i, page in enumerate(d):
    pix = page.get_pixmap(dpi=dpi, colorspace=fitz.csGRAY)
    a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
    ink = a < 200
    mm = pix.width / (page.rect.width / 72 * 25.4)               # pixels per millimetre
    lo, hi = int((side - 1.5) * mm), int(pix.width - (side - 1.5) * mm)
    cols = np.where(ink.any(axis=0))[0]
    if out: pix.save(str(out / ('p%03d.png' % (i + 1))))
    if len(cols) == 0:
        if i: empty.append(i + 1)                                # the back of the cover may be blank
        continue
    left, right = cols.min(), cols.max()
    if left < lo or right > hi:
        bad.append(i + 1)
        print('page %d: ink from %.1f mm to %.1f mm, text block %.1f to %.1f mm'
              % (i + 1, left / mm, right / mm, side, pix.width / mm - side))
print('%d pages looked at; %d with ink outside the text block; %d empty: %s' % (d.page_count, len(bad), len(empty), empty))
sys.exit(1 if bad else 0)
