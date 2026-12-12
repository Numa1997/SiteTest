"""Fig. 13 PDF, step 4: one file from main.pdf (cover, contents, page, films, stations), the three subpages and the derivation PDF.
- links of the contents that point to an appended part (https://pdf.invalid/goto/<page>) become links to that page;
- bookmarks: one per contents entry (book.json), at the page where its target landed;
- page numbers in the footer of every page but the cover;
- pictures recompressed to about 200 dpi at their printed size (JPEG quality 80); text and equations are untouched (vector);
- optional: the variant with the recorded films attached, only if they stay small enough (see --attach).
Usage: python3 tools/fig13/pdf/assemble.py <out-dir> <result.pdf> [--attach <limit-MB>]"""
import json, os, sys, subprocess, pymupdf

OUT, RESULT = sys.argv[1], sys.argv[2]
book = json.load(open(os.path.join(OUT, 'book.json')))
cap = json.load(open(os.path.join(OUT, 'capture.json')))
doc = pymupdf.open(os.path.join(OUT, 'main.pdf'))
parts = [(s['name'], s['file']) for s in cap.get('subpages', [])]
if os.path.exists(os.path.join(OUT, 'derivation.pdf')): parts.append(('derivation', 'derivation.pdf'))
for name, f in parts:
    doc.insert_pdf(pymupdf.open(os.path.join(OUT, f)), links=True, annots=True)

# contents links to appended parts
fixed = 0
for page in doc:
    for l in page.get_links():
        uri = l.get('uri') or ''
        if uri.startswith('https://pdf.invalid/goto/'):
            n = int(uri.rsplit('/', 1)[1]) - 1
            page.delete_link(l)
            page.insert_link({'kind': pymupdf.LINK_GOTO, 'from': l['from'], 'page': n, 'to': pymupdf.Point(0, 0)})
            fixed += 1

# bookmarks
toc = [[1, 'Cover', 1], [1, 'Contents', 2]]
for e in book['entries']:
    if e.get('page'): toc.append([e['level'] + 1, e['title'], int(e['page'])])
doc.set_toc(toc)

# page numbers
N = doc.page_count
for i, page in enumerate(doc):
    if i == 0: continue
    r = page.rect
    page.insert_text(pymupdf.Point(r.width / 2 - 40, r.height - 18), f'Fig. 13 · page {i + 1} of {N}', fontsize=7.5, fontname='helv', color=(0.43, 0.39, 0.36))

doc.rewrite_images(dpi_threshold=230, dpi_target=200, quality=80, lossy=True, lossless=True, bitonal=False, color=True, gray=True)
doc.set_metadata({'title': 'Spirographs in Momentum Space (Fig. 13, Phyein Usul)', 'author': 'Numa Koudsie',
                  'subject': 'Strike a pendulum once: when can you predict it, and why?', 'creator': 'tools/fig13/pdf (Chromium, PyMuPDF)'})
doc.save(RESULT, garbage=4, deflate=True, use_objstms=1)
print(json.dumps({'pages': N, 'bytes': os.path.getsize(RESULT), 'contents_links_fixed': fixed, 'bookmarks': len(toc)}))

if '--attach' in sys.argv:
    limit = float(sys.argv[sys.argv.index('--attach') + 1]) * 1e6
    st = json.load(open(os.path.join(OUT, 'stills.json')))
    total = sum(f.get('bytes', 0) for f in st['films'])
    note = {'films_bytes': total, 'limit': limit}
    if total + os.path.getsize(RESULT) > limit:
        note['made'] = False; note['why'] = f'the five recordings weigh {total / 1e6:.0f} MB; with the book that is over {limit / 1e6:.0f} MB'
    else:
        d2 = pymupdf.open(RESULT)
        for f in st['films']:
            p = os.path.join(OUT, 'mp4', f['id'] + '.mp4')
            subprocess.run(['curl', '-sSfL', '-o', p, f['url']], check=True)
            d2.embfile_add(os.path.basename(f['key']), open(p, 'rb').read(), filename=os.path.basename(f['key']), desc=f['where'])
        p2 = RESULT.replace('.pdf', '-with-films.pdf'); d2.save(p2, garbage=3, deflate=True)
        note['made'] = True; note['file'] = p2; note['bytes'] = os.path.getsize(p2)
    print(json.dumps(note)); json.dump(note, open(os.path.join(OUT, 'attach.json'), 'w'))
