"""Fig. 13: inventory of what the page holds, to prove that rebuilding its lecture note lost nothing.

    python3 tools/fig13/story_inventory.py [PAGE] > inventory.json      # default page: public/simulations/momentum-spirographs.html
    python3 tools/fig13/story_inventory.py --compare BEFORE.json AFTER.json

Counts, over the whole page and separately inside <article class="paper">: figures (with their caption label), films (<video>
with src and poster), images, stations (.station with data-src), links to other pages and files, and every id. --compare prints
what is in BEFORE and missing from AFTER, by kind, with the old figure and film sources matched by their file (a film whose source
was swapped on purpose is listed in SWAPS below), and fails if anything is missing.
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
SWAPS = {  # old source -> new source, changed on purpose (Film 14 repainted on colour scale v2, PR 291)
    '/r2/data/fig13/fractal-time/runs/film-combined/fig13-one-kick-one-map-one-book.mp4':
        '/r2/data/fig13/fractal-time/runs/film-combined-v2/fig13-one-kick-one-map-one-book-v2.mp4',
    # Figure 10.2 (curve B) repainted on colour scale v2, 12 December 2026 (notes/fig13/runs/r2/sweeps-films-canti48-v2.json)
    '/r2/data/fig13/fractal-time/runs/sweeps-films-canti48/canti48-kick-smooth.mp4':
        '/r2/data/fig13/fractal-time/runs/sweeps-films-canti48-v2/canti48-kick-smooth-v2.mp4',
    '/r2/data/fig13/fractal-time/runs/sweeps-films-canti48/contact.png':
        '/r2/data/fig13/fractal-time/runs/sweeps-films-canti48-v2/contact-v2.png',
}


def inventory(html):
    a, b = html.index('<article class="paper"'), html.index('</article>')
    def scan(s):
        s_nosvg = re.sub(r'<svg\b.*?</svg>', '<svg/>', s, flags=re.S)
        figs = []
        for m in re.finditer(r'<figure\b.*?</figure>', s, flags=re.S):
            f = m.group(0)
            lab = re.search(r'class="pfig__n">([^<]*)<', f)
            vid = re.search(r'<video[^>]*\ssrc="([^"]+)"', f)
            img = re.search(r'<img[^>]*\ssrc="([^"]+)"', f)
            figs.append(dict(label=lab.group(1) if lab else None, svg='<svg' in f, video=vid.group(1).split('#')[0] if vid else None,
                             img=img.group(1) if img else None))
        videos = [dict(src=re.search(r'\ssrc="([^"]+)"', v).group(1).split('#')[0],
                       poster=(re.search(r'\sposter="([^"]+)"', v) or [None, None])[1]) for v in re.findall(r'<video\b[^>]*>', s)]
        stations = [dict(id=(re.search(r'\sid="([^"]+)"', t) or [None, None])[1], src=re.search(r'data-src="([^"]+)"', t).group(1))
                    for t in re.findall(r'<div class="station[^"]*"[^>]*data-src="[^"]*"[^>]*>', s)]
        links = sorted({h for h in re.findall(r'\shref="([^"#][^"]*)"', s_nosvg)})
        imgs = sorted({h for h in re.findall(r'<img[^>]*\ssrc="([^"]+)"', s)})
        ids = sorted(set(re.findall(r'\sid="([^"]+)"', s)))
        anchors_used = sorted(set(re.findall(r'\shref="#([^"]+)"', s)))
        return dict(figures=figs, videos=videos, stations=stations, links=links, images=imgs, ids=ids, anchors_used=anchors_used)
    return dict(article=scan(html[a:b]), page=scan(html))


def compare(before, after):
    bad = 0
    for scope in ('page', 'article'):
        B, A = before[scope], after[scope]
        print('== %s: before -> after' % scope)
        for k in ('figures', 'videos', 'stations', 'links', 'images', 'ids'):
            print('  %-9s %4d -> %4d' % (k, len(B[k]), len(A[k])))
    B, A = before['page'], after['page']
    vids_after = {v['src'] for v in A['videos']}
    for v in B['videos']:
        src = SWAPS.get(v['src'], v['src'])
        if src not in vids_after: print('MISSING film', v['src']); bad += 1
        if v['src'] in SWAPS: print('swapped  film', v['src'], '->', src)
    for v in A['videos']:
        if not v['poster']: print('NO POSTER', v['src']); bad += 1
    st_after = {s['src'] for s in A['stations']}
    for s in B['stations']:
        if s['src'] not in st_after: print('MISSING station', s); bad += 1
    for k in ('links', 'images'):
        for h in B[k]:
            if SWAPS.get(h, h) not in A[k]: print('MISSING', k[:-1], h); bad += 1
    for i in B['ids']:
        if i not in A['ids']: print('MISSING id', i); bad += 1
    figs_after = [(f['video'], f['img'], f['svg']) for f in A['figures']]
    nsvg_b = sum(1 for f in B['figures'] if f['svg'] and not f['video'] and not f['img'])
    nsvg_a = sum(1 for f in A['figures'] if f['svg'] and not f['video'] and not f['img'])
    print('figures drawn as SVG: %d -> %d' % (nsvg_b, nsvg_a))
    if nsvg_a < nsvg_b: print('MISSING SVG figures'); bad += 1
    for f in B['figures']:
        if f['video'] and SWAPS.get(f['video'], f['video']) not in [x[0] for x in figs_after]: print('MISSING film figure', f); bad += 1
        if f['img'] and f['img'] not in [x[1] for x in figs_after]: print('MISSING image figure', f); bad += 1
    print('missing: %d' % bad)
    return bad


if __name__ == '__main__':
    if sys.argv[1:2] == ['--compare']:
        sys.exit(1 if compare(json.load(open(sys.argv[2])), json.load(open(sys.argv[3]))) else 0)
    page = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'public/simulations/momentum-spirographs.html'
    print(json.dumps(inventory(page.read_text(encoding='utf8')), indent=1, ensure_ascii=False))
