#!/usr/bin/env python3
"""Cut the sample pages out of a full book build, for judging before any full build:
cover, how to read, contents, chapter 1 (heavy algebra), the page of (12.12) (the widest display of the old PDF),
the film and station entries, and the register of figures (Table of B.6, six columns).
    python3 tools/fig13/book/samples.py <book.pdf> <out.pdf> <png-dir> [dpi]"""
import sys, pathlib
import pymupdf as fitz
src, dst, pngdir = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3])
dpi = int(sys.argv[4]) if len(sys.argv) > 4 else 130
d = fitz.open(src); toc = d.get_toc()
def at(prefix): return next(p for l, t, p in toc if t.startswith(prefix))
def page_with(s): return next(i + 1 for i in range(d.page_count) if s in d[i].get_text())
I = at('I Foundations')
groups = [('cover-and-contents', list(range(1, I))),
          ('chapter-1', list(range(at('1 The machine'), at('2 The strike')))),
          ('equation-12-12', [page_with('(12.12)')]),
          ('film-and-station', list(range(at('The films'), at('A How the page')))),
          ('wide-table-B6', list(range(at('B.6'), at('C Sources'))))]
out = fitz.open(); pngdir.mkdir(parents=True, exist_ok=True); n = 0
for name, pages in groups:
    for p in pages:
        out.insert_pdf(d, from_page=p - 1, to_page=p - 1)
        n += 1
        d[p - 1].get_pixmap(dpi=dpi).save(str(pngdir / ('%02d-%s-p%03d.png' % (n, name, p))))
    print(name, pages)
out.set_toc([[1, name, 1] for name, _ in groups[:0]])
out.save(dst, garbage=3, deflate=True)
print('wrote', dst, out.page_count, 'pages')
