#!/usr/bin/env python3
"""Every page of the short book as a picture: fail if ink lies within 6 mm of the paper's edge (a cut-off or a run into the
margin) on a page that is not a full-bleed night page, and report pages that are nearly empty.
    python3 check_short.py <book.pdf> [--dpi 72]"""
import sys
import numpy as np
import pymupdf as fitz
pdf = sys.argv[1]; dpi = int(sys.argv[sys.argv.index('--dpi') + 1]) if '--dpi' in sys.argv else 72
doc = fitz.open(pdf); bad = 0; mm = dpi / 25.4
for i, page in enumerate(doc):
    pix = page.get_pixmap(dpi=dpi); a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[..., :3].astype(int)
    dark = (a.sum(2) < 150).mean()
    if dark > 0.5: continue                                          # a night page: cover, part opener, colophon
    ink = np.abs(a - np.array([0xFB, 0xF8, 0xF3])).sum(2) > 60
    top = 63.5 * mm if ink[:int(10 * mm)].mean() > 0.3 else 0           # a chapter opener's night band is meant to bleed
    e = int(6 * mm); body = ink.copy(); body[:int(top)] = False
    edge = body[:, :e].any() or body[:, -e:].any() or body[-e:].any() or (top == 0 and body[:e].any())
    filled = ink[int(top):].any(1).mean()
    if edge:
        bad += 1; s = [n for n, x in (('left', body[:, :e]), ('right', body[:, -e:]), ('bottom', body[-e:]), ('top', body[:e] if top == 0 else body[:0])) if x.any()]
        print('page %d: ink within 6 mm of the edge: %s' % (i + 1, ', '.join(s)))
    if filled < 0.12: print('page %d: nearly empty (%.0f %% of lines inked)' % (i + 1, 100 * filled))
print('pages %d, with ink at the edge %d' % (len(doc), bad))
sys.exit(1 if bad else 0)
