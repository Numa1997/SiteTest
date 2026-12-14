"""Copy the Fig. 13 film renderers into the site, where they play live in the browser (they loop when opened without ?film=1).

    tools/fig13/gift/butterfly3d.html -> public/simulations/fig13/bell.html
    tools/fig13/gift/morph.html       -> public/simulations/fig13/turning.html   (?scene=wheel | butterfly)
    tools/fig13/gift/together.html    -> public/simulations/fig13/together.html  (the phone layout on a portrait screen)
    tools/fig13/gift/dive.html        -> public/simulations/fig13/dive.html      (phone first)
    tools/fig13/gift/eye.html         -> public/simulations/fig13/eye.html       (why the map is an eye; reads images/fig13/chaos-sheet-fine.webp)
    tools/fig13/gift/ruler.html       -> public/simulations/fig13/ruler.html     (a ruler for the pendulum; reads fig13/ruler/islands_combined.json)
    tools/fig13/gift/reem.html, construction.html, catch.html -> live-gift.html, live-construction.html, live-catch.html, played one after
    the other, drawn live, by public/simulations/fig13/film.html and reem.html (written by film_page.py)
    plus orbit24.json and dive/dive.json, dive/dive.bin (run dive_data.py first if dive.bin is missing).

The copies are generated: edit the files in tools/fig13/gift/ and run this again. It rewrites the asset paths
(../../../public/x -> ../../x), adds the site's two security meta tags after the charset line, a link back to the Fig. 13 page
(hidden when a player shows the film), and a guard that keeps titles and captions inside their boxes when a browser translates
the page into a longer language (GUARD below; the gift, construction and catch films also fit their own captions, fitBox).

Usage: python3 tools/fig13/gift/publish_films.py
"""
import json, pathlib, re, shutil

ROOT = pathlib.Path(__file__).resolve().parents[3]
SRC, DST = ROOT / 'tools/fig13/gift', ROOT / 'public/simulations/fig13'
FILMS = {'butterfly3d.html': 'bell.html', 'morph.html': 'turning.html', 'together.html': 'together.html', 'dive.html': 'dive.html',
         'reem.html': 'live-gift.html', 'construction.html': 'live-construction.html', 'catch.html': 'live-catch.html',
         'eye.html': 'eye.html', 'axes.html': 'axes.html', 'derive.html': 'derive.html', 'ruler.html': 'ruler.html'}   # ruler: film 13, A ruler for the pendulum (8 December 2026)   # axes, derive: films 11 and 12 (1 December 2026)   # eye.html: why the map is an eye (film 10 of the panel, 27 November 2026)   # the last three, live, are played in order by film.html
ref = (ROOT / 'public/simulations/flower-hunt.html').read_text().split('\n')
CSP = next(l for l in ref if 'Content-Security-Policy' in l).strip()
REF = next(l for l in ref if 'name="referrer"' in l).strip()
BACK = ('<a id="back13" href="../momentum-spirographs.html#films" style="position:fixed;left:10px;bottom:10px;z-index:9;font:13px \'IBM Plex Mono\',monospace;'
        'color:#b9a59b;background:rgba(20,13,16,.75);padding:6px 10px;border-radius:6px;text-decoration:none">← Fig. 13</a>'
        '<script>if (new URLSearchParams(location.search).get("film")) document.getElementById("back13").style.display = "none";</script>')
# Text that a browser's translation can make longer: [selector, widest it may be (stage px), tallest it may be (stage px), one line only].
# The type shrinks (to half at most) until the text is back inside; measured 11 Nov 2026 with text made 35 % and 100 % longer.
GUARD = {
    'live-gift.html': [],
    'live-construction.html': [['#h1', 1020, 0, 1]],
    'live-catch.html': [['#h1', 585, 0, 1]],                                   # the two buttons start at x = 640
    'dive.html': [['#h1', 1000, 0, 1], ['#h2', 1000, 64, 0], ['.capt', 996, 380, 0]],
    'together.html': [['#h1', 1008, 0, 1], ['#h2', 1000, 60, 0], ['#clock', 1000, 72, 0]],
    'turning.html': [['#h1', 1150, 0, 1], ['#h2', 1500, 0, 1], ['#clock', 560, 0, 1], ['#cap', 790, 0, 1]],
    'bell.html': [['#h1', 1150, 0, 1], ['#h2', 1500, 0, 1], ['#clock', 560, 0, 1]],
    'eye.html': [['#h1', 1000, 0, 1], ['.cap', 996, 470, 0], ['#read', 996, 200, 0]],
    'axes.html': [['#h1', 1000, 0, 1], ['.cap', 996, 470, 0], ['#read', 996, 200, 0]],
    'derive.html': [['#h1', 780, 0, 1], ['.cap', 996, 380, 0]],
    'ruler.html': [['#h1', 1000, 0, 1], ['.cap', 996, 470, 0], ['#read', 996, 200, 0]],
}
# A film's stage is 1080 or 1920 px wide but shown much smaller on a phone (about a third). Its canvas was sized stage x devicePixelRatio:
# on a phone with ratio 3 that is 3240 x 5760 px, nine times more pixels than the screen shows. The published copy caps the ratio to what
# is displayed: ?dpr=x from the player (film_page.py), or, opened by itself, the ratio times its own scale. Masters (render.cjs) are untouched.
DPR_JS = '''<script>
(function () {
    const real = window.devicePixelRatio || 1, q = +new URLSearchParams(location.search).get('dpr'), W = @W@, H = @H@;
    const cap = q > 0 ? q : Math.max(1, real * Math.min(1, innerWidth / W, innerHeight / H));
    if (cap < real) try { Object.defineProperty(window, 'devicePixelRatio', { get: () => cap, configurable: true }); } catch (e) {}
})();
</script>
'''
SIZE = {'bell.html': (1920, 1080), 'turning.html': (1920, 1080)}
# On the Arabic copy (/ar/, made from these pages by tools/i18n/build.py) the films print their words through _t() in Arabic (Numa, 14 December 2026).
# Arabic letters then take the site's Arabic faces (public/fonts/arabic.css) under each film's own font names, so Latin letters keep their faces,
# and canvas words with Arabic letters are set right to left. window.__arFonts settles when the faces are loaded (the renderer waits for it).
AR_JS = '''<script>
(function () {
    if (document.documentElement.lang !== 'ar') return;
    const R = 'unicode-range: U+0600-06FF, U+0750-077F, U+0870-088E, U+0890-0891, U+0898-08FF, U+200C-200E, U+2010-2011, U+204F, U+2E41, U+FB50-FDFF, U+FE70-FE74, U+FE76-FEFC;';
    const N = "src: url(/fonts/noto-naskh-arabic/noto-naskh-arabic-wght-arabic.woff2) format('woff2'); font-weight: 100 900;", A = "src: url(/fonts/amiri/amiri-400-arabic.woff2) format('woff2'); font-weight: 100 900;";
    const SANS = ['Instrument Sans', 'IBM Plex Sans', 'IBM Plex Mono'], SERIF = ['Instrument Serif'], st = document.createElement('style');
    st.textContent = SANS.map(f => `@font-face { font-family: '${f}'; ${N} ${R} }`).concat(SERIF.map(f => `@font-face { font-family: '${f}'; ${A} ${R} }`), ['.katex, .katex-display { direction: ltr; unicode-bidi: isolate; }']).join('\\n');
    document.head.appendChild(st);
    const P = CanvasRenderingContext2D.prototype, AR = /[\\u0600-\\u06FF]/;
    for (const k of ['fillText', 'strokeText']) { const o = P[k]; P[k] = function (s, ...a) { if (!AR.test(s)) return o.call(this, s, ...a); const d = this.direction, al = this.textAlign; this.direction = 'rtl'; this.textAlign = al === 'start' ? 'left' : al === 'end' ? 'right' : al; const r = o.call(this, s, ...a); this.direction = d; this.textAlign = al; return r; }; }
    window.__arFonts = Promise.all(SANS.concat(SERIF).map(f => document.fonts.load(`20px "${f}"`, 'عربي'))).catch(() => {});
})();
</script>
'''
GUARD_JS = '''<script>
// Added by publish_films.py: keep titles and captions inside their boxes when the page is translated (longer words).
(function () {
    const SPEC = @SPEC@, base = new Map(), seen = new Map();
    function fit() {
        for (const [sel, maxW, maxH, line] of SPEC) document.querySelectorAll(sel).forEach(el => {
            const n = el.textContent.length; if (!n || seen.get(el) === n) return; seen.set(el, n);
            if (!base.has(el)) base.set(el, parseFloat(getComputedStyle(el).fontSize));
            const b = base.get(el); let fs = b; el.style.fontSize = b + 'px'; el.style.maxWidth = maxW + 'px'; el.style.overflow = 'hidden'; if (line) el.style.whiteSpace = 'nowrap';
            while (((line && el.scrollWidth > maxW + 1) || (maxH && el.scrollHeight > maxH + 1)) && fs > b * 0.5) { fs -= 1; el.style.fontSize = fs + 'px'; }
        });
    }
    setInterval(fit, 250);
})();
</script>
'''

DST.mkdir(parents=True, exist_ok=True)
(DST / 'dive').mkdir(exist_ok=True)
for src, dst in FILMS.items():
    s = (SRC / src).read_text()
    s = s.replace('../../../public/', '../../')
    if src == 'ruler.html': s = s.replace("fetch('islands_combined.json')", "fetch('ruler/islands_combined.json')"); assert 'ruler/islands_combined.json' in s   # its data sits in fig13/ruler/
    assert '../../../' not in s, src
    s = s.replace('<meta charset="UTF-8">', '<meta charset="UTF-8">\n' + CSP + '\n' + REF, 1)
    if not dst.startswith('live-'): s = s.replace('<body>', '<body>\n' + BACK, 1)
    w, h = SIZE.get(dst, (1080, 1920)); assert s.count('<body>') == 1, src; s = s.replace('<body>', '<body>\n' + DPR_JS.replace('@W@', str(w)).replace('@H@', str(h)) + AR_JS, 1)
    if GUARD[dst]: assert s.count('</body>') == 1, src; s = s.replace('</body>', GUARD_JS.replace('@SPEC@', json.dumps(GUARD[dst])) + '</body>')
    s = re.sub(r'(<!-- Film renderer)', r'<!-- Generated by tools/fig13/gift/publish_films.py from tools/fig13/gift/' + src + r'; do not edit by hand. -->\n\1', s, count=1)
    (DST / dst).write_text(s)
shutil.copy(SRC / 'orbit24.json', DST / 'orbit24.json')
for f in ('reem.json', 'pendulum.js'): shutil.copy(SRC / f, DST / f)   # the motion itself is computed live by pendulum.js
(DST / 'fonts').mkdir(exist_ok=True)
for f in ('instrument-sans-400.woff2', 'instrument-sans-500.woff2', 'OFL-InstrumentSans.txt'): shutil.copy(SRC / 'fonts' / f, DST / 'fonts' / f)
# the data of film 13 (5.6 MB, written by tools/fig13/kaggle_islands_film_data.py on Kaggle; R2 index notes/fig13/runs/r2/islands-film-data-v4.json on
# branch fig13-fractal-time); not kept in tools/, the published copy stays
(DST / 'ruler').mkdir(exist_ok=True)
if (SRC / 'islands_combined.json').exists(): shutil.copy(SRC / 'islands_combined.json', DST / 'ruler' / 'islands_combined.json')
assert (DST / 'ruler' / 'islands_combined.json').exists()
for f in ('dive.json', 'dive.bin'):
    if (SRC / 'dive' / f).exists(): shutil.copy(SRC / 'dive' / f, DST / 'dive' / f)      # dive.bin is not kept in tools/ (dive_data.py makes it); the published copy stays
    assert (DST / 'dive' / f).exists(), f
print('published', ', '.join(FILMS.values()), 'and their data to', DST.relative_to(ROOT))
