"""Fig. 13 PDF, step 5: check the finished PDF and write pictures of its pages for a person to look at.
Usage: python3 tools/fig13/pdf/check.py <out-dir> <book.pdf> <review-dir>
Writes <review-dir>/check.json and page pictures: <review-dir>/p<NNN>.jpg (one per chapter start, film and station page, 70 dpi)
and <review-dir>/phone-<NNN>.jpg (pages at 390 px width, what a phone shows before zooming)."""
import json, os, re, subprocess, sys, collections, pymupdf

OUT, PDF, REV = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(REV, exist_ok=True)
book = json.load(open(os.path.join(OUT, 'book.json')))
pymupdf.TOOLS.mupdf_display_errors(False)
doc = pymupdf.open(PDF)
N = doc.page_count
res = {'pages': N, 'bytes': os.path.getsize(PDF), 'problems': []}
names = {k: v['page'] + 1 for k, v in doc.resolve_names().items() if v.get('page', -1) >= 0}
toc = doc.get_toc()
res['bookmarks'] = len(toc)

# 1. everything is there: chapters, films, stations, figures, subpages
need = ['ch-' + c for c in [str(i) for i in range(22)] + ['a', 'b', 'c']] + [f'pdf-film-{k}' for k in range(1, 16)] + \
       ['shapes', 'butterfly', 'hunt', 'catch', 'eye-live', 'start', 'films', 'pdf-films', 'paper', 'pdf-subpages']
res['missing_targets'] = [k for k in need if k not in names]
text, broken = [], []
for i, p in enumerate(doc):          # a page MuPDF cannot read cleanly (a missing resource) is a defect: readers may show it wrongly
    pymupdf.TOOLS.reset_mupdf_warnings(); text.append(p.get_text())
    w = pymupdf.TOOLS.mupdf_warnings()
    if w: broken.append({'page': i + 1, 'warning': w[:200]})
res['pages_with_mupdf_warnings'] = broken
alltext = '\n'.join(text)
labels = ['Figure 9.1', 'Figure 10.1', 'Figure 10.2', 'Figure 15.1', 'Figure 18.1', 'Figure 20.1', 'Figure 20.2', 'Figure 20.3', 'Figure 20.4', 'Figure B.1', 'Film 13', 'Film 14']
low = re.sub(r'\s+', ' ', alltext).lower()
res['figure_labels_missing'] = [l for l in labels if l.lower() not in low]
info = book['info']
res['figures_in_page_dom'] = info.get('figures')
res['videos'] = info['videos']; res['stations'] = info['stations']; res['katex'] = info['katex']; res['katex_errors'] = info['katexErrors']
res['overflow'] = info.get('overflow', [])          # elements wider than the printed column (book.cjs measures them in print layout)
res['chapter_titles_missing'] = [k for k in need if k.startswith('ch-') and not info.get('ids', {}).get(k)]
res['subpage_canvas_photos'] = {s['name']: s.get('canvasPhotos') for s in json.load(open(os.path.join(OUT, 'capture.json'))).get('subpages', [])} if os.path.exists(os.path.join(OUT, 'capture.json')) else None
res['subpages'] = book['subStart']
for s in book['subStart'] or []:
    if s['page'] > N: res['problems'].append(f"subpage {s['name']} starts after the last page")

# 2. no formula left as raw TeX: backslash commands, \( \) \[ \], or dollar signs in the text layer
raw = []
pat = re.compile(r'\\(?:[A-Za-z]{2,}|[()\[\]])|\$')
for i, t in enumerate(text):
    for m in pat.finditer(t):
        raw.append({'page': i + 1, 'match': m.group(0), 'context': t[max(0, m.start() - 50): m.end() + 50].replace('\n', ' ')})
res['raw_tex'] = raw

# 3. links: every internal link lands on a page of the document; every web address is listed and asked
internal, uris, bad = 0, collections.Counter(), []
for i, p in enumerate(doc):
    for l in p.get_links():
        if l['kind'] in (pymupdf.LINK_GOTO, pymupdf.LINK_NAMED):
            internal += 1
            pg = l.get('page', -1)
            if l['kind'] == pymupdf.LINK_NAMED: pg = names.get(l.get('nameddest') or l.get('name'), -1) - 1
            if not (0 <= pg < N): bad.append({'page': i + 1, 'link': str(l.get('nameddest') or l.get('name') or pg)})
        elif l['kind'] == pymupdf.LINK_URI:
            uris[l['uri']] += 1
res['internal_links'] = internal; res['internal_links_bad'] = bad
status = {}
for u in sorted(uris):
    if not u.startswith('http'): status[u] = 'not http'; continue
    try:
        c = subprocess.run(['curl', '-sS', '-o', '/dev/null', '-r', '0-0', '-L', '--max-time', '30', '-A', 'Mozilla/5.0 (fig13 pdf link check)',
                            '-w', '%{http_code}', u], capture_output=True, text=True, timeout=40).stdout.strip()
    except Exception as e: c = 'error ' + str(e)[:60]
    status[u] = c
res['web_links'] = len(status)
res['web_links_not_ok'] = {u: c for u, c in status.items() if c not in ('200', '206')}
res['site_links_not_ok'] = {u: c for u, c in res['web_links_not_ok'].items() if 'phyeinusul.com' in u}

# 4. nothing outside the paper: text blocks beyond the page edge; nearly empty pages
off, empty = [], []
for i, p in enumerate(doc):
    r = p.rect
    for b in p.get_text('blocks'):
        x0, y0, x1, y1 = b[:4]
        if x0 < -1 or y0 < -1 or x1 > r.width + 1 or y1 > r.height + 1: off.append({'page': i + 1, 'text': b[4][:60]})
    if len(text[i].strip()) < 40 and not p.get_images(): empty.append(i + 1)
res['text_off_page'] = off[:50]; res['nearly_empty_pages'] = empty

# 5. pictures to look at
look = set([1, 2, 3])
for k in need:
    if k in names: look.add(names[k]); look.add(names[k] + 1)
for s in book['subStart'] or []: look.add(s['page'])
for pg in sorted(x for x in look if 1 <= x <= N):
    doc[pg - 1].get_pixmap(dpi=70).save(os.path.join(REV, f'p{pg:03d}.jpg'), jpg_quality=70)
for pg in sorted(x for x in [1, 2, names.get('ch-8', 1), names.get('pdf-film-14', 1), names.get('shapes', 1)] if 1 <= x <= N):
    p = doc[pg - 1]; z = 390 / p.rect.width
    p.get_pixmap(matrix=pymupdf.Matrix(z, z)).save(os.path.join(REV, f'phone-{pg:03d}.jpg'), jpg_quality=80)
res['looked_at'] = sorted(look)
json.dump(res, open(os.path.join(REV, 'check.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: (v if not isinstance(v, (list, dict)) or len(json.dumps(v)) < 300 else f'{len(v)} items') for k, v in res.items()}, ensure_ascii=False))
