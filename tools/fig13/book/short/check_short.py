#!/usr/bin/env python3
"""Every page of the short book: fail if any text, any figure or any picture that is not a deliberate full-bleed lies within
6 mm of the paper's edge (a cut-off or a run into the margin), and report pages that are nearly empty.
The living scenes at the foot of the pages and the night bands of the chapter openers bleed off the paper on purpose: a picture or a
drawing that spans the whole width of the paper counts as background, as does anything inside an opener's band; night pages (cover,
part pages, plates, films) are not tested here and are looked at by eye. Everything else is tested.
    python3 check_short.py <book.pdf>"""
import sys
import pymupdf as fitz
doc = fitz.open(sys.argv[1]); bad = 0; MM = 72 / 25.4; E = 6 * MM
for i, page in enumerate(doc):
    W, H = page.rect.width, page.rect.height; hits = []; ys = []
    pm = page.get_pixmap(dpi=20); px = pm.samples; row = pm.width * pm.n
    lum = lambda y0, y1: sum(px[y0 * row:y1 * row:pm.n]) / max(1, (y1 - y0) * pm.width)
    if lum(0, pm.height) < 90: continue                       # a night page (cover, part page, plate, films, colophon): bleeds by design
    band = 70 * MM if lum(0, int(pm.height * 0.15)) < 90 else 0   # a chapter opener: its night band, emblem and sweeps are meant to bleed
    def test(r, what):
        r = fitz.Rect(r)
        if r.is_empty or r.width >= W - 2 * MM or r.height >= H - 2 * MM: return        # background: full-bleed by design
        if r.y1 < band: return
        ys.append((r.y0, r.y1))
        s = [n for n, c in (('left', r.x0 < E), ('right', r.x1 > W - E), ('top', r.y0 < E), ('bottom', r.y1 > H - E)) if c]
        if s: hits.append('%s at the %s' % (what, ', '.join(s)))
    for b in page.get_text('dict')['blocks']:
        if b['type'] == 0:
            for l in b['lines']:
                for sp in l['spans']:
                    if sp['text'].strip(): test(sp['bbox'], 'text "%s"' % sp['text'].strip()[:24])
    for im in page.get_image_info(): test(im['bbox'], 'picture')
    for d in page.get_drawings():
        if d['rect'].width < 1 and d['rect'].height < 1: continue
        test(d['rect'], 'drawing')
    if hits:
        bad += 1; print('page %d: within 6 mm of the edge: %s' % (i + 1, '; '.join(sorted(set(hits))[:4])))
    used = (max(y for _, y in ys) - min(y for y, _ in ys)) / H if ys else 0
    if used < 0.25: print('page %d: nearly empty (content spans %.0f %% of the height)' % (i + 1, 100 * used))
print('pages %d, with content at the edge %d' % (len(doc), bad))
sys.exit(1 if bad else 0)
