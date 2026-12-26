"""Fig. 13: build the page's lecture note from the story's chapters.

Since 12 December 2026 the lecture note of public/simulations/momentum-spirographs.html (<article class="paper">) is the rewritten
story: the Markdown chapters notes/fig13/readability/chapters/00-…21, A, B, C, in that order, with their words, equations and
numbering. Chapter text is the source; edit a chapter, then run this script. Nothing outside <article class="paper"> is touched.

    python3 tools/fig13/story_build.py            # rewrite the article in the page
    python3 tools/fig13/story_build.py --check    # fail if the page's article is not what the chapters give

What it does:
  * Markdown -> the house lecture-note HTML: a chapter is a section (.psec, a fold card), each "## n.m" a part (h4, a fold one level
    down); $…$ -> \\( … \\), $$…$$ -> \\[ … \\] for KaTeX; blockquotes -> boxes (.pbox); tables -> .ptab.
  * Cross-references: an anchor {N:key} (defined in a chapter as "% anchor N:key" beside its \\tag) becomes the equation's number,
    linked; "(5.3)", "§13.3", "chapter 9", "appendix A", "Figure 20.1", "Table 6.1" become links when the target exists.
  * The figures, films and the station of the old note are placed where the chapters discuss them (appendix B's register B.6);
    their SVGs come from tools/fig13/organiser/*.svg and tools/fig13/story/*.svg. Each film has a poster and a plain link.
  * Every id of the old note is kept, as an empty anchor at the chapter that took the old section over (OLD_IDS), so old links work.
  * Since 13 December 2026 the page is one story (notes/fig13/combine/outline.md): every chapter 0-21 reads open; its numbered parts
    outside FRONT, and its Problems, Data and checks and Sources used, are closed folds marked "The working" (fold.js, .is-story).
    Each part opens with a band (PART_OPEN, tools/fig13/story/films.py) and, for parts II and III, the plain-words sections that were
    Acts I-III above the note; the dashboard's other sections and stations (tools/fig13/story/blocks/*.html) and every film sit in the
    chapter they illustrate, each film with what it shows and what to watch for (FILMS).
  * The build fails on an anchor that does not resolve, a duplicate id, or an equation number out of order within a chapter.
"""
import html, json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / 'story'))
from films import FILMS, FILM_PLACES, WATCH_13, WATCH_14, STATION_TEXT, PART_OPEN, CH_PURPOSE   # page text of the films and stations shown in place

ROOT = pathlib.Path(__file__).resolve().parents[2]
PAGE = ROOT / 'public/simulations/momentum-spirographs.html'
CH_DIR = ROOT / 'notes/fig13/readability/chapters'
CHAPTERS = ['00-reading-guide', '01-machine', '02-strike-and-sheet', '03-small-swings', '04-phase-space', '05-twins',
            '06-pupil-and-iris', '07-lean', '08-spin-and-fold', '09-gravity-off', '10-other-rods', '11-tip-drawings',
            '12-closed-orbits', '13-butterfly', '14-catch', '15-parting-time-map', '16-wall-and-mirror', '17-calm-motions',
            '18-four-trunks', '19-fractal-border', '20-hour-watch', '21-limits', 'A-computing', 'B-equation-to-screen', 'C-sources', 'D-kaggle']
PARTS = [  # the table of contents groups the chapters as notes/fig13/readability/parts.md cuts the story
    ('0', 'Foundations'), ('5', 'Twins and the eye'), ('9', 'Hard strikes, other rods, the tip'),
    ('12', 'Closed orbits, the butterfly, the catch'), ('15', 'Long watches I'), ('18', 'Long watches II and limits'),
    ('A', 'Appendices')]
OLD_COMMIT = 'd453a15'   # main before the story replaced the old note (55 sections); "page sec. N" in the Data notes means that page
OLD_URL = 'https://github.com/Numa1997/SiteTest/blob/%s/public/simulations/momentum-spirographs.html' % OLD_COMMIT
R2 = '/r2/data/fig13/fractal-time/'

# old id -> (chapter, part number or None): where the old note's section now lives
OLD_IDS = {
    'n-picture': ('0', '0.1'), 'n-model': ('1', None), 'n-sheet': ('2', None), 'n-map': ('5', '5.4'), 'n-eye': ('6', None),
    'n-x': ('9', None), 'n-straight': ('7', None), 'n-sixty': ('9', '9.6'), 'n-ratios': ('10', None), 'n-cells': ('11', '11.5'),
    'n-method': ('A', None), 'n-screen': ('B', None), 'n-limits': ('21', None), 'n-src': ('C', None),
    'part-ii': ('13', None), 'd-plane': ('13', '13.7'), 'd-waves': ('13', '13.7'), 'd-turn': ('13', '13.7'), 'd-needs': ('13', '13.4'),
    'b-numbers': ('13', '13.2'), 'part-iii': ('12', None), 'h-petal': ('11', '11.3'), 'h-g0': ('11', '11.4'), 'h-g': ('12', None),
    'h-bfly': ('13', None), 'h-check': ('A', 'A.6'), 'h-src': ('C', None), 'part-iv': ('14', None), 'c-picture': ('14', '14.1'),
    'c-model': ('14', '14.2'), 'c-target': ('14', '14.3'), 'c-levers': ('14', '14.2'), 'c-pump': ('14', '14.4'), 'c-wait': ('14', '14.5'),
    'c-catch': ('14', '14.6'), 'c-release': ('14', '14.7'), 'c-flowers': ('14', '14.8'), 'c-program': ('B', 'B.4'),
    'c-checks': ('A', 'A.6'), 'c-screen': ('B', 'B.4'), 'c-limits': ('21', '21.5'), 'c-src': ('C', None), 'part-v': ('15', None),
    't-picture': ('5', '5.1'), 't-time': ('5', '5.5'), 't-eye': ('15', '15.3'), 't-film-a': ('15', '15.6'), 't-wall': ('16', None),
    't-dome': ('17', '17.2'), 't-islands': ('17', '17.3'), 't-ruler': ('17', '17.4'), 't-curve': ('17', '17.5'),
    't-film-b': ('17', '17.7'), 't-tree': ('18', None), 't-border': ('19', None), 't-know': ('A', 'A.6'), 't-curve-b': ('10', '10.9'),
    't-eye-long': ('20', None), 't-limits': ('21', None),
}
# old figure numbers -> their numbers in the story
# the parts of each chapter that read open (besides its opening, n.1 and the key result); the rest fold away as "the working".
# The short book's front matter (tools/fig13/book/short/short.py, SPEC) plus the parts that hold a film or station.
FRONT = {'0': {'0.2', '0.3'}, '1': {'1.2'}, '2': {'2.2', '2.3'}, '10': {'10.9'}, '15': {'15.6'}, '20': {'20.6'}}
STORY_PARTS = [('0', 'i'), ('5', 'ii'), ('9', 'iii'), ('12', 'iv'), ('15', 'v'), ('18', 'vi')]   # first chapter of each part -> its working page
WORK_PAGE = {str(n): 'fig13/working-' + [r for c, r in STORY_PARTS if int(c) <= n][-1] for n in range(22)}      # chapter -> its working page (under simulations/)
SUBDIR = ROOT / 'public/simulations/fig13'
WHERE = ROOT / 'public/scripts/fig13-where.json'
WORK_K = '<span class="pwork__k">The working</span>'   # the kicker on every closed part of a story chapter
BLOCKS = pathlib.Path(__file__).resolve().parent / 'story' / 'blocks'
FIG_RENUMBER = {'8.1': '9.1', '42.1': '15.1', '50.1': '18.1', '53.1': '10.1', '53.2': '10.2', '54.1': '20.1', '54.2': '20.3', '54.3': '20.4'}

read = lambda p: (ROOT / p).read_text(encoding='utf8')
esc = lambda s: html.escape(s, quote=False)


def film(src, poster, w, h, label, caption, wide=False, key=None):
    plain = '<a class="pfig__file" href="%s">%s</a>' % (src, 'Film file (MP4): phyeinusul.com' + src)
    return ('<figure class="pfig pfig--film"%s>\n<div class="pfig__plate pfig__plate--film"><video%s controls preload="none" playsinline poster="%s" '
            'src="%s" width="%d" height="%d"></video></div>\n<figcaption><span class="pfig__n">%s</span>%s %s</figcaption>\n</figure>'
            % (' id="%s"' % key if key else '', ' class="is-wide"' if wide else '', poster, src, w, h, label, caption, plain))


def svgfig(svg, label, caption, key=None):
    return ('<figure class="pfig"%s>\n<div class="pfig__plate">%s</div>\n<figcaption><span class="pfig__n">%s</span>%s</figcaption>\n</figure>'
            % (' id="%s"' % key if key else '', svg.strip(), label, caption))


PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5l11 7-11 7z"/></svg>'


def film_block(group):
    """One film shown in its place: poster and play button (the player loads only on the tap), what it shows, what to watch for."""
    k = group[0]
    title, length, shape, shows, watch = FILMS[k]
    w, h = (480, 853) if shape == 'tall' else (800, 450)
    more = ''
    if len(group) > 1:      # the same film laid out for a wide screen
        j = group[1]
        more = ('<span class="panchor" id="film-%d"></span><button type="button" class="btn btn--ghost" data-film-play="%d">Play the wide version, '
                'Film %d</button>' % (j, j, j))
    return ('<figure class="sfilm sfilm--%s" id="film-%d">\n<figcaption class="sfilm__head"><span class="sfilm__k">Film %d · %s · drawn live in '
            'your browser</span><span class="sfilm__t">%s</span></figcaption>\n<div class="sfilm__body">\n<div class="sfilm__stage">'
            '<button type="button" class="sfilm__poster" data-film-play="%d" aria-label="Play film %d here"><img src="../images/fig13/films/%d.webp" '
            'alt="" loading="lazy" width="%d" height="%d"><span class="sfilm__play">%s</span></button></div>\n<div class="sfilm__text">\n'
            '<p><b>What it shows.</b> %s</p>\n<p><b>What to watch for.</b> %s</p>\n<p class="sfilm__more">%s<a class="btn btn--ghost" '
            'href="fig13/gallery.html?part=%d">Full screen</a></p>\n</div>\n</div>\n</figure>'
            % (shape, k, k, length, title, k, k, k, w, h, PLAY, shows, watch, more, k))


# the dashboard's sections and stations, placed in the chapter they belong to: (chapter, part) -> block files
BLOCK_PLACES = {('10', '10.1'): ['ratios.html'], ('11', '11.1'): ['station-butterfly.html'],
                ('12', '12.1'): ['families.html', 'catalogue.html', 'station-hunt.html'], ('14', '14.1'): ['station-catch.html'],
                ('19', '19.1'): ['zoom.html']}


def with_try(h, key):
    """A station's "the bars" and "try this", put after its buttons."""
    i = h.index('<div class="station__frame"></div>')
    return h[:i] + STATION_TEXT[key] + '\n' + h[i:]


def block(name):
    h = (BLOCKS / name).read_text(encoding='utf8').strip()
    if name == 'ratios.html': h = with_try(h, 'shapes')
    if name.startswith('station-'): h = with_try(h, name[8:-5])
    return h


def part_open(num):
    roman, title, say, names = PART_OPEN[num]
    k = ('Part %s' % roman) if roman else 'Back matter'
    return ('<div class="story-part" id="story-part-%s">\n<p class="story-part__k">%s</p>\n<h2 class="story-part__t">%s</h2>\n<p class="story-part__say">%s</p>\n</div>'
            % (num.lower(), k, title, say)) + ''.join('\n' + block(n) for n in names)


# ---------------------------------------------------------------- inline Markdown
class Inline:
    def __init__(self, ctx):
        self.ctx, self.tok = ctx, []

    def put(self, s):
        self.tok.append(s)
        return '\x00%d\x00' % (len(self.tok) - 1)

    def protect(self, s):
        s = re.sub(r'<!--.*?-->', '', s)
        s = re.sub(r'`([^`]+)`', lambda m: self.put('<code>%s</code>' % esc(self.ctx.path(m.group(1)))), s)
        s = re.sub(r'\$\$(.+?)\$\$', lambda m: self.put(self.ctx.display(m.group(1))), s, flags=re.S)
        s = re.sub(r'(?<![\\$])\$(?!\$)([^$]+?)(?<!\\)\$', lambda m: self.put('\\(%s\\)' % esc(self.ctx.math(m.group(1).replace('\n', ' ')))), s)
        s = re.sub(r'<(https?://[^>\s]+)>', lambda m: self.put('<a href="%s">%s</a>' % (esc(m.group(1)), esc(m.group(1)))), s)
        return s

    def fmt(self, s):
        s = esc(s)
        s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s, flags=re.S)
        s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', s, flags=re.S)
        s = self.ctx.refs(s, self)
        return s

    def restore(self, s):
        for _ in range(3):
            s = re.sub(r'\x00(\d+)\x00', lambda m: self.tok[int(m.group(1))], s)
        return s

    def __call__(self, s):
        return self.restore(self.fmt(self.protect(s)))


class Out(list):
    """The lines of one chapter, each tagged with the side it belongs to once the chapter is split (20 December 2026): 'front' (read open
    on the story page) or 'work' (the closed "The working" parts, which sit on the working pages). The side changes at every h4: the
    way fold.js folds a story chapter at run time, a part runs from its h4.pwork to the next h4."""
    side = 'both'

    def __init__(self):
        super().__init__()
        self.sides = []

    def append(self, x):
        if x.startswith('<h4'): self.side = 'work' if 'class="pwork"' in x.split('>')[0] else 'front'
        super().append(x)
        self.sides.append(self.side)

    def extend(self, xs):
        for x in xs: self.append(x)


# ---------------------------------------------------------------- the build
class Build:
    def __init__(self):
        self.anchor = {}      # 'N:key' -> ('eq', '5.3') | ('table', '6.1') | ('sec', 'B.6')
        self.tags, self.secs, self.figs, self.tables = set(), set(), set(), set()
        self.used_ids = set()
        self.chapters = []
        for name in CHAPTERS:
            text = (CH_DIR / (name + '.md')).read_text(encoding='utf8')
            text = re.sub(r'\A```.*?```\s*', '', text, flags=re.S)          # the draft header: notes for the writers, not the reader
            m = re.match(r'#\s+(?:Appendix\s+)?([0-9]+|[ABCD])\s*·?\s*(.*)\n', text)
            num, title = m.group(1), m.group(2).strip()
            self.chapters.append((num, title, text[m.end():]))
            self.collect(num, text)

    # -- pass 1: what exists
    def collect(self, num, text):
        last = None
        for m in re.finditer(r'\\tag\{([^}]+)\}|% anchor ([0-9A-D]+:[\w-]+)|<!-- anchor ([0-9A-D]+:[\w-]+) -->|\(anchor ([0-9A-D]+:[\w-]+)\)'
                             r'|`% anchor ([0-9A-D]+:[\w-]+)`|^#{2,3}\s+([0-9A-D]+\.[0-9]+)|\*\*Table ([0-9A-D]+\.[0-9]+)\*\*|^Table ([0-9A-D]+\.[0-9]+)',
                             text, flags=re.M):
            tag, a1, a2, a3, a4, sec, tab, tab2 = m.groups()
            if tag: self.tags.add(tag); last = ('eq', tag)
            elif sec: self.secs.add(sec)
            elif tab or tab2: self.tables.add(tab or tab2); last = ('table', tab or tab2)
            else:
                key = a1 or a2 or a3 or a4
                if key in self.anchor: continue                      # 3:modes names (3.3) and (3.4): the first wins
                if a2 and key == '6:shares': self.anchor[key] = ('table', '6.1')
                elif a3: self.anchor[key] = ('table', key.split(':')[0] + '.1')
                elif a4: self.anchor[key] = ('sec', 'B.6')
                else: self.anchor[key] = last
        for f in re.findall(r'\*\*Figure ([0-9]+\.[0-9]+)', text): self.figs.add(f)

    # -- helpers used by Inline
    def path(self, s):
        return re.sub(r'^\.\./', 'notes/fig13/readability/', s)

    def math(self, s):
        return re.sub(r'%\s*anchor\s+\S+', '', s).strip()

    def display(self, s):
        s = self.math(s)
        pre = ''
        t = re.search(r'\\tag\{([^}]+)\}', s)
        if t and 'eq-' + t.group(1).replace('.', '-') not in self.used_ids:
            i = self.id('eq-' + t.group(1).replace('.', '-'))
            pre = '<span class="peq" id="%s"></span>' % i
        return pre + '\\[ ' + esc(s) + ' \\]'

    def id(self, i):
        assert i not in self.used_ids, 'duplicate id ' + i
        self.used_ids.add(i)
        return i

    def eq_link(self, n):
        return '<a href="#eq-%s">(%s)</a>' % (n.replace('.', '-'), n)

    def refs(self, s, inl):
        def anc(m):
            key = m.group(1)
            assert key in self.anchor and self.anchor[key], 'anchor {%s} does not resolve' % key
            kind, n = self.anchor[key]
            if kind == 'eq': return inl.put(self.eq_link(n))
            if kind == 'table': return inl.put('<a href="#tab-%s">Table %s</a>' % (n.replace('.', '-'), n))
            return inl.put('<a href="#s-%s">§%s</a>' % (n.replace('.', '-'), n))
        s = re.sub(r'\{([0-9A-D]+:[\w-]+)\}', anc, s)
        s = re.sub(r'(?<![\w.])\(([0-9]{1,2}|[ABCD])\.([0-9]{1,2}[a-z]?)\)',
                   lambda m: inl.put(self.eq_link(m.group(1) + '.' + m.group(2))) if m.group(1) + '.' + m.group(2) in self.tags else m.group(0), s)
        s = re.sub(r'§\s?([0-9]{1,2}|[ABCD])\.([0-9]{1,2})(?![\d.])',
                   lambda m: inl.put('<a href="#s-%s-%s">§%s.%s</a>' % (m.group(1), m.group(2), m.group(1), m.group(2)))
                   if m.group(1) + '.' + m.group(2) in self.secs else m.group(0), s)
        s = re.sub(r'(page )?Figure ([0-9]{1,2})\.([0-9])(?!\d)', self.fig_ref(inl), s)
        s = re.sub(r'(?<!page )\bTable ([0-9]{1,2}|[ABCD])\.([0-9])(?!\d)',
                   lambda m: inl.put('<a href="#tab-%s-%s">%s</a>' % (m.group(1), m.group(2), m.group(0)))
                   if m.group(1) + '.' + m.group(2) in self.tables else m.group(0), s)
        s = re.sub(r'\b([Cc]hapter) ([0-9]{1,2})(?![\d.])', lambda m: inl.put('<a href="#ch-%s">%s %s</a>' % (m.group(2), m.group(1), m.group(2)))
                   if int(m.group(2)) <= 21 else m.group(0), s)
        s = re.sub(r'\b([Aa]ppendix) ([ABCD])\b', lambda m: inl.put('<a href="#ch-%s">%s %s</a>' % (m.group(2).lower(), m.group(1), m.group(2))), s)
        s = re.sub(r'\b([Ff]ilms?) ((?:1[0-5]|[1-9]))\b(?![.\d])', lambda m: inl.put('<a href="%s">%s %s</a>' % (
            '#film-' + m.group(2) if m.group(2) in ('13', '14') else '#films', m.group(1), m.group(2))), s)
        return s

    def fig_ref(self, inl):
        def f(m):
            n = m.group(2) + '.' + m.group(3)
            if m.group(1) and n in FIG_RENUMBER: n = FIG_RENUMBER[n]          # "page Figure 53.1" is now Figure 10.1
            elif m.group(1): return m.group(0)
            elif n in FIG_RENUMBER and n not in self.figs and n not in ('20.3', '20.4'): n = FIG_RENUMBER[n]
            return inl.put('<a href="#fig-%s">Figure %s</a>' % (n.replace('.', '-'), n))
        return f

    # -- block Markdown
    def blocks(self, text, chap):
        lines = text.split('\n')
        out, i = [], 0
        def is_start(l, prev):
            if re.match(r'#{1,6}\s', l) or l.startswith('|') or l.startswith('>') or re.match(r'\s*\$\$', l) and False: return True
            if re.match(r'[-*]\s+\S', l): return True
            if re.match(r'\d+\.\s+\S', l) and (prev.strip() == '' or re.match(r'\s*(\d+\.|[-*])\s', prev) or l.startswith('1.')): return True
            return False
        while i < len(lines):
            l = lines[i]
            if not l.strip() or re.match(r'^(---|\*\*\*)\s*$', l): i += 1; continue
            m = re.match(r'(#{2,4})\s+(.*)', l)
            if m:
                out.append(('h', len(m.group(1)), m.group(2).strip())); i += 1; continue
            if l.startswith('|'):
                rows = []
                while i < len(lines) and lines[i].startswith('|'): rows.append(lines[i]); i += 1
                out.append(('table', rows)); continue
            if l.startswith('>'):
                q = []
                while i < len(lines) and lines[i].startswith('>'): q.append(re.sub(r'^>\s?', '', lines[i])); i += 1
                out.append(('quote', '\n'.join(q))); continue
            if re.match(r'[-*]\s+\S', l) or re.match(r'\d+\.\s+\S', l):
                ordered = bool(re.match(r'\d+\.', l)); items = []
                while i < len(lines):
                    l = lines[i]
                    m = re.match(r'([-*]|\d+\.)\s+(.*)', l)
                    if m and (bool(re.match(r'\d+\.', l)) == ordered) and not (items and items[-1].count('$$') % 2):
                        items.append(m.group(2)); i += 1; continue
                    if items and l.strip() and (l.startswith(' ') or items[-1].count('$$') % 2):
                        items[-1] += '\n' + l.strip(); i += 1; continue
                    if items and not l.strip() and i + 1 < len(lines) and lines[i + 1].startswith('   ') and not ordered is None:
                        items[-1] += '\n\n' + lines[i + 1].strip(); i += 2; continue
                    break
                out.append(('ol' if ordered else 'ul', items)); continue
            para = [l]; i += 1
            while i < len(lines):
                l = lines[i]
                if '\n'.join(para).count('$$') % 2: para.append(l); i += 1; continue
                if not l.strip() or is_start(l, para[-1]): break
                para.append(l); i += 1
            out.append(('p', '\n'.join(para)))
        return out

    def table(self, rows, inl, tid=None):
        prot = [inl.protect(r.replace('\\|', '\x01')) for r in rows]
        cells = [[c.strip().replace('\x01', '|') for c in re.sub(r'^\||\|\s*$', '', r.strip()).split('|')] for r in prot]
        head, body = cells[0], [c for c in cells[1:] if not all(re.match(r'^:?-{2,}:?$', x) for x in c if x)]
        h = '<table class="ptab"%s>\n<thead><tr>%s</tr></thead>\n<tbody>\n' % (' id="%s"' % tid if tid else '', ''.join('<th>%s</th>' % inl.restore(inl.fmt(c)) for c in head))
        for r in body:
            h += '<tr>%s</tr>\n' % ''.join('<td>%s</td>' % inl.restore(inl.fmt(c)) for c in r)
        return h + '</tbody>\n</table>'

    def render_chapter(self, num, title, text):
        inl = Inline(self)
        cid = self.id('ch-' + num.lower())
        blocks = self.blocks(text, num)
        abstract = None
        out, part = Out(), None
        star = '★' in title
        title = title.replace('★', '').strip()
        story = num.isdigit()           # chapters 0-21 read open; the appendices stay closed cards
        out.append('<section class="psec%s" id="%s"%s>' % (' is-story' if story else '', cid, ' translate="no"' if num in NOT_YET_TRANSLATED else ''))
        out.append('<h3><span class="psec__n">%s</span>%s%s</h3>' % (num if not num.isdigit() else '%02d' % int(num), inl(title), ' ★' if star else ''))
        out.side = 'front'
        out.extend(self.old_anchors(num, None))
        if num in CH_PURPOSE: out.append('<p class="psec__purpose">%s</p>' % CH_PURPOSE[num])
        pending_table_id = None
        k = 0
        while k < len(blocks):
            b = blocks[k]; k += 1
            if b[0] == 'h':
                level, txt = b[1], b[2]
                if num == '0' and txt == 'Abstract':                  # the abstract goes to the head of the article
                    abstract = []
                    while k < len(blocks) and blocks[k][0] == 'p': abstract.append(inl(blocks[k][1])); k += 1
                    continue
                m = re.match(r'([0-9]{1,2}|[ABCD])\.([0-9]{1,2})(?:\.[0-9]+)?\s*(★)?\s*(.*)', txt)
                is_part = level == 2 or (level == 3 and re.match(r'(Problems|Data and checks|Sources used|Key result|Notation)', txt) or
                                         level == 3 and m and txt.split()[0].count('.') == 1)
                if is_part: out.extend(self.close_part(num, part))
                if is_part:
                    if m and txt.split()[0].count('.') == 1:
                        n = m.group(1) + '.' + m.group(2); part = n
                        sid = self.id('s-%s-%s' % (m.group(1), m.group(2)))
                        name = (m.group(3) or '') + (' ' if m.group(3) else '') + m.group(4)
                        name = name.replace('★', '').strip() + (' ★' if '★' in txt else '')
                        work = story and m.group(2) != '1' and n not in FRONT.get(num, set())
                        out.append('<h4 id="%s"%s>%s<span class="psub__n">%s</span>%s</h4>' % (sid, ' class="pwork"' if work else '', WORK_K if work else '', n, inl(name)))
                        out.extend(self.old_anchors(num, n))
                        out.extend(self.inserts(num, n, 'start'))
                    else:
                        part = txt
                        sid = self.id('%s-%s' % (cid, re.sub(r'[^a-z0-9]+', '-', txt.lower()).strip('-')))
                        work = story and txt != 'Key result'
                        out.append('<h4 id="%s"%s>%s%s</h4>' % (sid, ' class="pwork"' if work else (' class="pkey"' if story else ''), WORK_K if work else '', inl(txt)))
                else:
                    h = ('<h5 id="%s">' % self.id('s-' + txt.split()[0].replace('.', '-'))) if (m and txt.split()[0].count('.') == 2) else '<h5>'
                    out.append('%s%s</h5>' % (h, inl(txt)))
                    if m and txt.split()[0].count('.') == 2: self.secs.add(txt.split()[0])
                continue
            out.append(self.render_block(b, inl, num, part))
        out.extend(self.close_part(num, part))
        out.extend(self.inserts(num, None, 'end'))
        k = sum(1 for x in out if x.startswith('<h4') and 'class="pwork"' in x.split('>')[0])
        self.work = getattr(self, 'work', {}); self.work[num] = k
        if story and k:
            out.side = 'front'
            out.append('<p class="pwork-door"><a href="%s#wk-%s">The working of this chapter: derivations, worked examples, problems and data notes</a></p>'
                       % (WORK_PAGE[num] + '.html', num))
        out.side = 'both'
        out.append('</section>')
        if not story: return '\n'.join(x for x in out if x), None, abstract
        front = '\n'.join(x for x, sd in zip(out, out.sides) if x and sd != 'work')
        wk = [x for x, sd in zip(out, out.sides) if x and sd != 'front']
        wk[0] = wk[0].replace('id="%s"' % cid, 'id="wk-%s"' % num, 1)
        wk.insert(2, '<p class="pwork-back"><a href="../momentum-spirographs.html#%s">Back to the story</a></p>' % cid)
        return front, '\n'.join(wk), abstract

    def render_block(self, b, inl, num, part):
        kind = b[0]
        if kind == 'p':
            t = b[1].strip()
            rep = self.replace_para(num, part, t, inl)
            if rep is not None: return rep
            mt = re.match(r'\*\*Table ([0-9A-D]+\.[0-9]+)\*\*', t) or re.match(r'Table ([0-9A-D]+\.[0-9]+)', t)
            pre = ''
            if mt and 'tab-' + mt.group(1).replace('.', '-') not in self.used_ids:
                pre = '<span class="ptab__a" id="%s"></span>' % self.id('tab-' + mt.group(1).replace('.', '-'))
            body = inl(t)
            if re.fullmatch(r'(<span class="peq"[^>]*></span>)?\\\[.*\\\]', body, flags=re.S): return body
            return pre + '<p>%s</p>' % body
        if kind == 'quote':
            rep = self.replace_quote(num, part, b[1], inl)
            if rep is not None: return rep
            if num.isdigit() and b[1].lstrip().startswith('**Key result.**') and part != 'Key result':
                return '<h4 class="pkey" id="%s">Key result</h4>\n' % self.id('ch-%s-key' % num) + self.render_block(('quote', b[1].replace('**Key result.**', '', 1).lstrip()), inl, num, 'Key result')
            paras = [p for p in re.split(r'\n\s*\n', b[1]) if p.strip()]
            inner = []
            for p in paras:
                sub = self.blocks(p, num)
                for s in sub: inner.append(self.render_block(s, inl, num, part))
            return '<div class="pbox">\n%s\n</div>' % '\n'.join(inner)
        if kind in ('ul', 'ol'):
            items = []
            for it in b[1]:
                ps = [p for p in re.split(r'\n\s*\n', it) if p.strip()]
                items.append('<li>%s</li>' % ''.join(('<p>%s</p>' % inl(p) if len(ps) > 1 else inl(p)) for p in ps))
            cls = ' class="prefs"' if part == 'Sources used' and kind == 'ul' else ''
            return '<%s%s>\n%s\n</%s>' % (kind, cls, '\n'.join(items), kind)
        if kind == 'table':
            return self.table(b[1], inl)
        raise ValueError(kind)

    # -- placing the old note's figures, films and station
    def old_anchors(self, num, part):
        return ['<span class="panchor" id="%s"></span>' % self.id(i) for i, (c, p) in OLD_IDS.items() if c == num and p == part]

    def close_part(self, num, part):
        return self.inserts(num, part, 'end') if part else []

    def inserts(self, num, part, where):
        I = INSERTS.get((num, part, where), [])
        out = [x() if callable(x) else x for x in I]
        if where == 'end':
            for group in FILM_PLACES.get((num, part), []): out.append(film_block(group))
            for name in BLOCK_PLACES.get((num, part), []): out.append(block(name))
        return out

    def replace_para(self, num, part, t, inl):
        m = re.match(r'\*\*Figure (\d+\.\d+)(?::[^*]*)?\*\*\s*(?:\(page [^)]*\))?\.?\s*(.*)', t, flags=re.S)
        if m and (m.group(1)) in FIGS:
            return FIGS[m.group(1)](inl(m.group(2).strip()))
        return None

    def replace_quote(self, num, part, q, inl):
        if q.lstrip().startswith('**Film 14.**'):
            cap = re.sub(r'^\*\*Film 14\.\*\*\s*', '', q.strip())
            return FILM14(inl(cap))
        return None

    # -- the whole article, in pieces (20 December 2026): the story page keeps what reads open; the working, the appendices and the
    # data log have pages of their own, and every id stays on exactly one of them
    def article(self):
        secs, toc, abstract, wk, apx = [], [], None, {}, []
        for num, title, text in self.chapters:
            front, work, ab = self.render_chapter(num, title, text)
            if ab: abstract = ab
            t = re.sub(r'<[^>]+>', '', Inline(self)(title.replace('★', '').strip()))
            if not num.isdigit():
                apx.append((num, t, front)); continue
            if num in PART_OPEN:
                r, t0 = PART_OPEN[num][:2]
                toc.append('<li class="toc-part"><a href="#story-part-%s">%s%s</a></li>' % (num.lower(), (r + ' · ') if r else '', t0))
                secs.append(part_open(num))
            secs.append(front)
            toc.append('<li><a href="#ch-%s"><span>%s</span>%s</a></li>' % (num.lower(), num, t))
            if work: wk.setdefault(WORK_PAGE[num], []).append((num, t, work))
        head = HEAD % dict(abstract=' '.join(abstract))
        art = (head + '<div class="paper__grid">\n<nav class="paper__toc" aria-label="Contents">\n<p>Contents</p>\n<ol>\n' + '\n'.join(toc) +
               '\n</ol>\n</nav>\n<div class="paper__body">\n\n' + '\n\n'.join(secs) + '\n</div>\n</div>\n')
        self.subs = {}
        for c, r in STORY_PARTS:
            pg = 'fig13/working-' + r
            self.subs[pg] = ('<div class="story-part" id="wkpart-%s">\n<p class="story-part__k">Part %s</p>\n<h2 class="story-part__t">%s</h2>\n</div>\n\n' % (r, PART_OPEN[c][0], PART_OPEN[c][1])
                             + '\n\n'.join(h for _n, _t, h in wk[pg]), [(n, t) for n, t, _h in wk[pg]])
        self.subs['fig13/computing'] = (part_open('A').split('\n')[0] + '\n' + '\n'.join(part_open('A').split('\n')[1:]) + '\n\n' + '\n\n'.join(h for n, _t, h in apx if n in 'ABC'), [(n.lower(), t) for n, t, _h in apx if n in 'ABC'])
        self.dl = datalog_parts()
        self.subs['fig13/data-log'] = ('\n\n'.join(h for n, _t, h in apx if n == 'D') + '\n\n' + self.dl[2], [(n.lower(), t) for n, t, _h in apx if n == 'D'] + [('data-sets', 'The data sets')])
        ids = re.findall(r'\sid="([^"]+)"', art)
        self.where = {}
        for pg, (body, _l) in self.subs.items():
            for i in re.findall(r'\sid="([^"]+)"', body): self.where[i] = pg
            ids += re.findall(r'\sid="([^"]+)"', body)
        dup = {i for i in ids if ids.count(i) > 1}
        assert not dup, 'duplicate ids: %s' % dup
        for i in OLD_IDS: assert i in ids, 'old id lost: ' + i
        every = ' '.join([art] + [b for b, _l in self.subs.values()])
        for h in set(re.findall(r'href="#([^"]+)"', every)):
            assert h in ids or h in OUTSIDE_IDS or h in HUB_IDS, 'link to a missing id #' + h
        for pg, (body, _l) in self.subs.items():        # live pictures, films and stations belong to the story page
            for bad in ('sfilm', 'class="station', '<canvas', 'data-film'):
                assert bad not in body, '%s holds %s: it must stay on the story page' % (pg, bad)
        return art


HEAD = '''<article class="paper" id="paper" aria-labelledby="paper-title">
<header class="paper__head">
<p class="paper__kicker">The story · Fig. 13 · six parts and 22 chapters</p>
<h2 class="paper__title" id="paper-title">Strike a pendulum once: when can you predict it, and why?</h2>
<p class="paper__by">Numa Koudsie · the picture is 2swap's idea; the derivations and measurements are our own</p>
<div class="paper__abstract"><b>Abstract.</b> %(abstract)s</div>
</header>
'''
# ids outside the article that the chapters may link to (the stations and the films panel above it)
HUB_IDS = {'derivations', 'computing', 'data-log', 'downloads', 'data-sets', 'story'}   # sections of the story page that the pages of the working and of the data link back to
OUTSIDE_IDS = {'films', 'sheet', 'eye', 'straight', 'sixty', 'families', 'catalogue', 'ratios', 'shapes', 'butterfly', 'hunt', 'catch', 'start', 'zoom-title'}
ADDED_0 = ''
NOT_YET_TRANSLATED = set()   # chapters kept English-only with translate="no" until their German and Arabic pieces exist (none since 15 Dec 2026: Appendix D is translated)

ORG = lambda n: read('tools/fig13/organiser/' + n)
STORY = lambda n: read('tools/fig13/story/' + n)
FILM14 = lambda cap: film(R2 + 'runs/film-combined-v2/fig13-one-kick-one-map-one-book-v2.mp4', '../images/fig13/films/14.webp', 1080, 1920,
                          'Film 14', cap, key='film-14')
FIGS = {  # chapter paragraphs "**Figure n.m** …" that become the figure itself, with the paragraph as its caption
    '18.1': lambda cap: svgfig(ORG('fig-width.svg'), 'Figure 18.1', cap, 'fig-18-1'),
    '20.1': lambda cap: svgfig(ORG('fig-eyelong.svg'), 'Figure 20.1', cap, 'fig-20-1'),
    '20.2': lambda cap: ('<div class="station" id="eye-live" data-src="fig13/eye-live.html?embed=1" data-kind="auto">\n'
                         '<span class="panchor" id="fig-20-2"></span><h3>Figure 20.2 · Play the hour back</h3>\n<p>%s</p>\n'
                         '<div class="actions"><button type="button" class="btn" data-play>Open here</button>'
                         '<a class="btn btn--ghost" href="fig13/eye-live.html">Open full screen</a></div>\n%s\n<div class="station__frame"></div>\n</div>' % (cap, STATION_TEXT['eye-live'])),
    '20.3': lambda cap: ('<figure class="pfig" id="fig-20-3">\n<div class="pfig__plate"><img src="%s2026-12-08/eye-in-time/sheared13-v4-1024.png" '
                         'alt="The window map as struck, p1 across and p2 up, each strike coloured by the time its twins parted; the eye leans" width="1920" '
                         'height="1080" loading="lazy" style="width:100%%;height:auto;display:block"></div>\n<figcaption><span class="pfig__n">Figure 20.3</span>%s '
                         'PNG in R2 (1 MB), index <code>notes/fig13/runs/r2/eye-in-time-film.json</code>.</figcaption>\n</figure>' % (R2, cap)),
    '20.4': lambda cap: film(R2 + '2026-12-08/eye-in-time/eye-in-time-v4-1024.mp4', '../images/fig13/films/eye-v4.webp', 1080, 1920, 'Figure 20.4', cap, key='fig-20-4'),
}
INSERTS = {  # (chapter, part, 'start'|'end') -> figures the chapters discuss but do not draw
    ('9', '9.4', 'end'): [lambda: svgfig(STORY('fig-valley.svg'), 'Figure 9.1',
        "The elbow's valley on the air-hockey table, from (9.7): the floor \\(L^2/2I(\\Delta)\\) divided by the spin energy "
        "\\(X^2 = L^2/2I_s\\), which is \\(I_s/I(\\Delta) = (8/3)/(5/3 + \\cos\\Delta)\\) for the equal rods. It is 1 straight and 4 folded. A strike "
        "\\(55^\\circ\\) from pure spin has \\(E = 3.04\\,X^2\\): its elbow turns back at \\(\\Delta = \\pm142^\\circ\\) and swings. A strike \\(65^\\circ\\) "
        "from pure spin has \\(E = 5.60\\,X^2\\) and passes over the fold, again and again (Example 9.1).", 'fig-9-1')],
    ('10', '10.9', 'end'): [
        lambda: svgfig(ORG('fig-curveb.svg'), 'Figure 10.1',
            'Share of the 518 400 strikes on each map (960 × 540, laid out on the spin and fold axes in the window of Figure 10.2) whose twins part within the 31.9 s watch, in per cent, against \\(\\mu = 1/\\lambda\\) on a logarithmic '
            'axis (the axis label writes it \\(s\\)), for the 48 maps of the curve \\(\\mu\\lambda = 1\\) (10.13); the dashed line marks the equal rods. '
            'Drawn by <code>tools/fig13/organiser/curve_b.py</code> from the shares the run recorded for each map (Data note 3).', 'fig-10-1'),
        lambda: film(R2 + 'runs/sweeps-films-canti48-v2/canti48-kick-smooth-v2.mp4', '../images/fig13/films/canti48-v2.webp', 1920, 1270, 'Figure 10.2',
            'Film of the curve \\(\\mu\\lambda = 1\\), 43 s, no sound. <b>What you will see:</b> the lower rod goes from 4 m and 0.25 kg to '
            '0.25 m and 4 kg and back (the inset at top left draws the two rods; the slider along the bottom marks \\(\\mu = m_2/m_1 = l_1/l_2\\) '
            'from 1/4 to 4), and beside it that shape\'s map of strikes. Each pixel is one strike: across, the spin \\(X\\); up, the fold \\(Y\\) '
            '(<a href="#s-10-5">§10.5</a>, in \\(\\sqrt{\\mathrm{J}}\\), for \\(m_1 = 1\\) kg, \\(l_1 = 1\\) m); the frame reaches \\(Y = \\pm R\\) and \\(X = \\pm\\tfrac{16}{9}R\\), with '
            '\\(R^2\\) four times the top energy of <a href="#s-10-9">§10.9</a>, from 24.5 J to 98 J along the curve, so the window grows and shrinks with the shape. '
            'Colour: the parting time on the scale of <a href="#s-15-5">§15.5</a>, yellow soonest (0.3 s), dark red latest, black not parted '
            'within the 31.9 s watch. Only the 48 stored maps are computed; between two of them the picture cross-fades, and the caption line '
            'in the film says "cross-fade of computed shapes", so such a frame is a blend, not a new map. Painted on 12 December 2026 from '
            'the stored parting times; the first version of this film ran its colours the other way round, dark red soonest (proof: <code>scale-proof.json</code> beside '
            'the film in R2). All 48 maps at a glance: '
            '<a href="%sruns/sweeps-films-canti48-v2/contact-v2.png">the contact sheet</a>. Index <code>notes/fig13/runs/r2/sweeps-films-canti48-v2.json</code>.' % R2,
            wide=True, key='fig-10-2')],
    ('15', '15.3', 'end'): [lambda: svgfig(ORG('fig-watch.svg'), 'Figure 15.1',
        'Share \\(\\Sigma(t)\\) of the window map\'s 8 294 400 strikes whose twins have parted by the time \\(t\\), against \\(t\\) on a '
        'logarithmic axis (in seconds), at the four watches 3 s, 10 s, 95.8 s and 958 s; the four measured points (4.68 %, 31.04 %, 41.10 %, 42.13 %) '
        'are joined by straight lines, which are not measurements. The window map covers \\(|p_1| \\le 14.4\\) and \\(|p_2| \\le 8.1\\) kg·m²/s. '
        'Most of the parting happens between 3 s and 10 s; from 10 s to 95.8 s another 10 points part, and from 95.8 s to 958 s only one more. '
        '(Numbers: §15.3 and its Data note 15.1.)', 'fig-15-1')],
    ('17', '17.1', 'end'): [lambda: film(R2 + '2026-12-08/films-ruler/09-a-ruler-for-the-pendulum.mp4', '../images/fig13/films/13.webp', 1080, 1920,
        'Film 13', '<i>A ruler for the pendulum</i>, 9:03, 40 scenes: the machine and its energies with the numbers computed on screen, the '
        'breathing ellipse, the fixed dome, the strobe islands, the Jacobi metric derived step by step and tested, the curvature and the beat; '
        'it tells §17.2 to §17.5 as one story. Its 3-D scenes, the dome (from scene 15, "Add the height", near 3:00), say on screen that '
        'the height is \\(Z = \\sqrt{V}\\), the square root of the height energy, raised upward, so \\(\\tilde X^2 + \\tilde Y^2 + Z^2 = E\\) '
        '<a href="#eq-17-4">(17.4)</a>; its unit is \\(\\sqrt{\\mathrm J}\\), which the film shows only through the sums in joules. Colour there names the two motions, '
        'blue and pink, and does not code the height; the green dashed ring is the highest pose, \\(Z = \\sqrt{39.2}\\). Its on-screen letters are those of the earlier page: its \\(J\\), \\(K\\), \\(\\mu\\) and \\(R\\) are this '
        'chapter\'s \\(\\xi\\), \\(\\kappa\\), \\(\\vartheta\\) and \\(\\mathrm{Rot}_0\\). Index <code>notes/fig13/runs/r2/films-ruler.json</code>.', key='film-13'), WATCH_13],
    ('15', '15.6', 'end'): [WATCH_14],
    ('B', 'B.4', 'end'): [lambda: svgfig(STORY('fig-catch-phases.svg'), 'Figure B.1',
        'The phases of the catch program, <code>Run.prototype.ctrl</code> in <code>public/simulations/fig13/pendulum.js</code> (and '
        '<code>catch_anywhere</code> in <code>tools/fig13/butterfly_control.py</code>). Arrows carry the condition that changes the phase (chapter 14).', 'fig-b-1')],
    ('0', '0.3', 'end'): ['<p><b>Handles in the Data notes.</b> Where a Data note cites "page sec. N", "the page\'s (N)" or "page Fig. N", it means the '
        'earlier version of this page, before the story replaced its note (55 sections, equations (1) to (94)); it is kept in the repository at '
        '<a href="%s">commit %s</a>. Figures of that page that are drawn here carry new numbers: Figure 8.1 is now Figure 9.1, 42.1 is 15.1, '
        '50.1 is 18.1, 53.1 and 53.2 are 10.1 and 10.2, 54.1 to 54.3 are 20.1, 20.3 and 20.4.</p>' % (OLD_URL, OLD_COMMIT)],
    ('C', None, 'end'): ['<h4 id="ch-c-links">Links kept from the earlier page</h4>\n<ul class="prefs">\n'
        '<li>Drew\'s Campfire, "Pushing Simulations to the LIMIT to Turn Chaos into Order" (row 10): <a href="https://www.youtube.com/watch?v=8jVogdTJESw">https://www.youtube.com/watch?v=8jVogdTJESw</a>.</li>\n'
        '<li>K. J. Åström and K. Furuta, "Swinging up a pendulum by energy control", <i>Automatica</i> 36 (2000) 287–295: <a href="https://doi.org/10.1016/S0005-1098(99)00140-5">doi:10.1016/S0005-1098(99)00140-5</a>.</li>\n'
        '<li>E. Ott, C. Grebogi and J. A. Yorke, "Controlling chaos" (row 18): <a href="https://doi.org/10.1103/PhysRevLett.64.1196">doi:10.1103/PhysRevLett.64.1196</a>.</li>\n'
        '<li>On this site: <a href="../Double%20Pendulum.html">Fig. 2, the point-mass double pendulum</a>; <a href="../driven-oscillator.html">Fig. 9, the driven oscillator</a> '
        '(proportional, integral and derivative control as physical parts). The butterfly dashboard, the hunt for periodic orbits and catching the butterfly '
        'were once pages of their own; they are now the stations <a href="#butterfly">of chapter 11</a>, <a href="#hunt">of chapter 12</a> and '
        '<a href="#catch">of chapter 14</a>, and their old addresses lead there. Their notes became chapters 11 to 14.</li>\n</ul>'],
}


def films_index():
    """The list of all fifteen films under the sheet: each links to its place in the story."""
    where = {13: '17', 14: '15', 15: None}
    for (ch, _), groups in FILM_PLACES.items():
        for g in groups:
            for k in g: where[k] = ch
    names = {13: ('A ruler for the pendulum: ellipse, dome, islands', '9:03'), 14: ('One kick, one map, one book: the parting time', '6:22'),
             15: ('A swing you can’t predict: start here', '9:04')}
    li = []
    for k in range(1, 16):
        t, n = (FILMS[k][0], FILMS[k][1]) if k in FILMS else names[k]
        at = 'chapter %s' % where[k] if where[k] else 'top of the page'
        li.append('<li><a href="#film-%d"><b>%d</b><span>%s</span><time>%s</time><em>%s</em></a></li>' % (k, k, t, n, at))
    return ('<!-- films-index: written by tools/fig13/story_build.py -->\n            <details class="films-index" id="films">\n'
            '                <summary>All fifteen films, each in its chapter</summary>\n'
            '                <p>Every film plays in the chapter it illustrates, with what it shows and what to watch for. Films 1 to 13 are drawn live in your '
            'browser while they play; 13, 14 and 15 are also recordings. Tap one to go to it.</p>\n                <ol>\n                    '
            + '\n                    '.join(li) + '\n                </ol>\n            </details>\n            <!-- /films-index -->')


def size_si(n):
    """bytes as kB, MB or GB (SI, 1 kB = 1000 B)"""
    for u, f in (('GB', 1e9), ('MB', 1e6), ('kB', 1e3)):
        if n >= f: return ('%.1f %s' % (n / f, u)).replace('.0 ', ' ')
    return '%d B' % n


DATA_GROUPS = [  # (title, what it holds, test on the index name); the first group that matches takes a data set
    ('Kaggle runs and sweeps', 'The raw output of every long computation: arrays of parting times, final states, logs.',
     lambda n: n.startswith(('kaggle-', 'control-', 'topology-', 'one-cpu'))),
    ('Derived arrays and studies', 'What was computed from the raw runs: merged arrays, borders, indicators, tests.',
     lambda n: n.startswith(('derived-', 'borders', 'open-problems', 'z3-', 'live-'))),
    ('Films and film data', 'Every recorded film, its versions, and the data each was drawn from.',
     lambda n: n.startswith(('film', 'eye-', 'islands-film', 'sweeps-films'))),
    ('Pictures and maps', 'Painted maps, previews, contact sheets and the colour-scale tests.',
     lambda n: n.startswith(('pictures-', 'sweeps-', 'scale-', 'fig13-scale'))),
    ('Documents', 'The PDFs: the story, the short book, the Kaggle computations.', lambda n: n.startswith('fig13-')),
]


def data_sets():
    """Every data set stored in R2, from its index file in notes/fig13/runs/r2/ (one file per data set, written when it was stored)."""
    import json
    rows = []
    for f in sorted((ROOT / 'notes/fig13/runs/r2').glob('*.json')):
        d = json.loads(f.read_text(encoding='utf8'))
        files = d.get('files', []) if isinstance(d, dict) else []
        def sz(x):
            try: return int(x.get('size') or x.get('bytes') or 0)
            except (TypeError, ValueError, AttributeError): return 0
        size = d['total_bytes'] if isinstance(d.get('total_bytes'), int) else sum(sz(x) for x in files)
        what = str(d.get('note') or d.get('what') or d.get('description') or '')
        m = re.search(r'20\d\d-\d\d-\d\d', json.dumps(d))
        rows.append((f.stem, len(files), size, m.group(0) if m else '', what))
    return rows


def datalog_parts():
    """The record of every data set the computations left in R2: (their number, their size, the section for the data-log page)."""
    rows, groups = data_sets(), []
    left = list(rows)
    for title, say, test in DATA_GROUPS:
        mine = [r for r in left if test(r[0])]
        left = [r for r in left if not test(r[0])]
        groups.append((title, say, mine))
    if left: groups.append(('Other', 'Data sets that fit none of the groups above.', left))
    total = sum(r[2] for r in rows)
    GH = 'https://github.com/Numa1997/SiteTest/blob/main/notes/fig13/runs/r2/'
    det = []
    for title, say, mine in groups:
        if not mine: continue
        li = ''.join('<li><code translate="no">%s</code><span class="dlog__n" translate="no">%s%d files · %s</span><span class="dlog__w" translate="no" lang="en">%s</span>'
                     '<a href="%s%s.json">index</a></li>\n' % (n, (d + ' · ') if d else '', k, size_si(z), html.escape(w), GH, n)
                     for n, k, z, d, w in sorted(mine, key=lambda r: (r[3] or '9', r[0])))
        det.append('<details class="dlog"><summary><b>%s</b><span>%d data sets · %s</span></summary>\n<p>%s</p>\n<ol class="dlog__list">\n%s</ol>\n</details>'
                   % (title, len(mine), size_si(sum(r[2] for r in mine)), say, li))
    body = ('<section class="f13sec f13sec--hub" id="data-sets-sec">\n'
        '<h3 class="dlog__h" id="data-sets">The data sets</h3>\n'
        '<p>%d data sets, %s in all, are stored once in Cloudflare R2. Each has an index file in the repository that lists its files, their sizes and '
        'SHA-256 checksums, and how it was made. The descriptions are the ones written when the data were stored, in English.</p>\n'
        % (len(rows), size_si(total)) + '\n'.join(det) + '\n</section>\n')
    return len(rows), size_si(total), body


def datalog_door(n, size):
    """Section 6 of the story page: a door to the data-log page (Appendix D and the data sets)."""
    return ('<section class="f13sec f13sec--hub" id="data-log" aria-labelledby="dlog-title">\n'
        '<header class="f13sec__head"><p class="f13sec__k">6 · Data log</p><h2 id="dlog-title">The record of every computation</h2>\n'
        '<p class="f13sec__say">Where each number on this page was computed, and every data set the computations left behind.</p></header>\n'
        '<ul class="f13cards">\n'
        '<li><a href="fig13/data-log.html#ch-d"><b>The Kaggle runs</b><span>Appendix D: the 35 recorded jobs (Table D.1), the machine they ran on, the eye run in full.</span></a></li>\n'
        '<li><a href="fig13/data-log.html#data-sets"><b>The data sets</b><span>%d data sets, %s in all, stored once in R2, each with its checksums.</span></a></li>\n'
        '<li><a href="fig13/computing.html#ch-a"><b>The page’s own computing</b><span>Appendix A: what your browser computes while you watch, and its checks.</span></a></li>\n'
        '<li><a href="/r2/data/fig13/kaggle-pdf/2026-12-14/fig13-kaggle-computations.pdf"><b>The computations as a document</b><span>Every run, its code and its results, 162 kB PDF.</span></a></li>\n'
        '</ul>\n</section>\n') % (n, size)


CATS = [('start', 'Watch'), ('explore', 'Explore'), ('story', 'Understand'), ('derivations', 'Derivations'), ('computing', 'Computing'),
        ('data-log', 'Data log'), ('downloads', 'Downloads')]


def contents(b):
    """The contents panel under the page's menu: the seven sections, and inside Understand the parts and chapters."""
    titles = {num: re.sub(r'<[^>]+>', '', Inline(b)(t.replace('★', '').strip())) for num, t, _ in b.chapters}
    wk = lambda r: 'fig13/working-%s.html' % r
    sub = {
        'start': [('film-start', 'Film 14: the eye appears'), ('film-15', 'Film 15: the story in plain words'), ('films', 'All fifteen films')],
        'explore': [('sheet', 'The live sheet'), ('stations', 'Five stations')],
        'derivations': [(wk(r), '%s · %s' % (PART_OPEN[c][0], PART_OPEN[c][1])) for c, r in STORY_PARTS],
        'computing': [('fig13/computing.html#ch-a', 'Appendix A'), ('fig13/computing.html#ch-b', 'Appendix B'), ('fig13/computing.html#ch-c', 'Appendix C')],
        'data-log': [('fig13/data-log.html#ch-d', 'The Kaggle runs'), ('fig13/data-log.html#data-sets', 'The data sets')],
    }
    link = lambda x: ('<li><a href="%s">%s</a></li>' % (x[0] if '.' in x[0] else '#' + x[0], x[1]))
    out = []
    for i, (cid, name) in enumerate(CATS, 1):
        li = []
        if cid == 'story':
            for num, _t, _x in b.chapters:
                if not num.isdigit(): continue
                if num in PART_OPEN:
                    r, t0 = PART_OPEN[num][:2]
                    li.append('<li class="f13toc__part"><a href="#story-part-%s">%s%s</a></li>' % (num.lower(), (r + ' · ') if r else '', t0))
                li.append('<li><a href="#ch-%s"><span>%s</span>%s</a></li>' % (num.lower(), num, titles[num]))
        else:
            li = [link(x) for x in sub.get(cid, [])]
        out.append('<li class="f13toc__cat"><a href="#%s"><i>%d</i>%s</a>%s</li>' % (cid, i, name, ('\n<ol>\n' + '\n'.join(li) + '\n</ol>') if li else ''))
    return ('<!-- f13toc: written by tools/fig13/story_build.py -->\n'
            '<div class="f13toc" id="f13toc" hidden>\n<div class="f13toc__panel" role="dialog" aria-modal="true" aria-labelledby="f13toc-title">\n'
            '<div class="f13toc__top"><p id="f13toc-title">Contents</p><button type="button" class="f13toc__close" data-toc-close>Close</button></div>\n'
            '<ol class="f13toc__tree">\n' + '\n'.join(out) + '\n</ol>\n</div>\n</div>\n<!-- /f13toc -->')


def hubs(b):
    """Derivations, Computing and Downloads: the last three sections of the page, after the story."""
    titles = {num: re.sub(r'<[^>]+>', '', Inline(b)(t.replace('★', '').strip())) for num, t, _ in b.chapters}
    rows = []
    for c, r in STORY_PARTS:
        pg = 'fig13/working-' + r + '.html'
        rows.append('<h3 class="f13dpart"><i translate="no">%s</i><a href="%s">%s</a></h3>\n<ol class="f13rows">' % (PART_OPEN[c][0], pg, PART_OPEN[c][1]))
        for num, _t, _x in b.chapters:
            if num.isdigit() and b.work.get(num, 0) and WORK_PAGE[num] == 'fig13/working-' + r:
                rows.append('<li><a href="%s#wk-%s"><b>%s</b><span>%s</span></a></li>' % (pg, num, num, titles[num]))
        rows.append('</ol>')
    R = '/r2/data/fig13/'
    return ('<!-- hubs: written by tools/fig13/story_build.py -->\n'
        '<section class="f13sec f13sec--hub" id="derivations" aria-labelledby="deriv-title">\n'
        '<header class="f13sec__head"><p class="f13sec__k">4 · Derivations</p><h2 id="deriv-title">Every equation, derived</h2>\n'
        '<p class="f13sec__say">All the algebra is written out, chapter by chapter, on six pages, one for each part of the story. Every chapter’s working is a set of closed parts: open one with a tap.</p></header>\n'
        '<p><a class="btn btn--ghost" href="fig13/straightening-derivation.pdf">The eye derived in 17 pages (PDF)</a> '
        '<a class="btn btn--ghost" href="#film-12">The same derivation as a film</a></p>\n'
        + '\n'.join(rows) + '\n</section>\n'
        '<section class="f13sec f13sec--hub" id="computing" aria-labelledby="comp-title">\n'
        '<header class="f13sec__head"><p class="f13sec__k">5 · Computing</p><h2 id="comp-title">How every number was made</h2>\n'
        '<p class="f13sec__say">The code the page itself runs, the table from each equation to the screen, and the sources. The Kaggle runs and the data they left are in the Data log.</p></header>\n'
        '<ul class="f13cards">\n'
        '<li><a href="fig13/computing.html#ch-a"><b>Appendix A</b><span>How the page computes: the integrator, the steps, the checks.</span></a></li>\n'
        '<li><a href="fig13/computing.html#ch-b"><b>Appendix B</b><span>From each equation to the code line and the pixel.</span></a></li>\n'
        '<li><a href="fig13/computing.html#ch-c"><b>Appendix C</b><span>The sources, and how far each was checked.</span></a></li>\n'
        '<li><a href="#data-log"><b>Data log</b><span>The Kaggle runs (Appendix D) and every data set they left.</span></a></li>\n'
        '</ul>\n</section>\n' + datalog_door(b.dl[0], b.dl[1]) +
        '<section class="f13sec f13sec--hub" id="downloads" aria-labelledby="dl-title">\n'
        '<header class="f13sec__head"><p class="f13sec__k">7 · Downloads</p><h2 id="dl-title">Take it with you</h2>\n'
        '<p class="f13sec__say">The story as a PDF, the shorter book, the computation document and the films as files.</p></header>\n'
        '<ul class="f13cards f13cards--files">\n'
        '<li><a href="' + R + 'book/short-2026-12-13/fig13-short-book.pdf"><b>The short book</b><span>91 pages, 16 MB: the story’s main line, typeset.</span></a></li>\n'
        '<li><a href="' + R + 'pdf/2026-12-12/fig13-story.pdf"><b>The whole story as a PDF</b><span>Every chapter, 29 MB (12 December edition).</span></a></li>\n'
        '<li><a href="' + R + 'kaggle-pdf/2026-12-14/fig13-kaggle-computations.pdf"><b>The Kaggle computations</b><span>What was computed, where, and how, 162 kB.</span></a></li>\n'
        '<li><a href="fig13/straightening-derivation.pdf"><b>The eye derived</b><span>17 pages, from the Lagrangian to the 60° lines.</span></a></li>\n'
        '<li><a href="' + R + 'fractal-time/runs/film-combined-v2/fig13-one-kick-one-map-one-book-v2.mp4"><b>Film 14 (MP4)</b><span>One kick, one map, one book, 6:22.</span></a></li>\n'
        '<li><a href="' + R + 'fractal-time/2026-12-07/film-c/fig13-a-swing-you-cant-predict.mp4"><b>Film 15 (MP4)</b><span>A swing you can’t predict, 9:04.</span></a></li>\n'
        '<li><a href="' + R + 'fractal-time/2026-12-08/eye-in-time/eye-in-time-v4-1024.mp4"><b>The eye over an hour (MP4)</b><span>Figure 20.4, 3 900 s of pendulum time.</span></a></li>\n'
        '</ul>\n</section>\n<!-- /hubs -->')


# ---------------------------------------------------------------- the subpages (20 December 2026)
SUB_TITLES = {'fig13/computing': ('Computing', 'How every number was made'), 'fig13/data-log': ('Data log', 'The record of every computation')}
SUB_DESC = 'The derivations, appendices and data behind Fig. 13, Spirographs in Momentum Space: every equation written out, how every number was made, every data set.'


def sub_header():
    """The top bar of the story page (logo, figure links, language switch), re-aimed one folder down."""
    page = PAGE.read_text(encoding='utf8')
    h = page[page.index('<header class="sim-top">'):page.index('</header>', page.index('<header class="sim-top">')) + len('</header>')]
    return re.sub(r'(href|src)="(?!https?:|#|/|data:|mailto:)([^"]*)"', r'\1="../\2"', h)


def sub_page(pg, b):
    """One subpage of the story: the working of a part (working-i ... vi), the appendices (computing) or the data log. Same shell as the
    story page: the shared stylesheet, fold.js (every chapter's working is a closed fold), sim.js (the formulas), fig13-where.js (links
    to ids that live on another page)."""
    body, items = b.subs[pg]
    name = pg.split('/')[1]
    if name.startswith('working-'):
        r = name[8:]
        c = [c for c, x in STORY_PARTS if x == r][0]
        h1 = 'The working'
        lede = 'The algebra behind the chapters of this part of the story, written out. Every part below is closed: tap one to open it; each chapter links back to its place in the story.'
        ttl = 'The working of Part %s, %s · Spirographs in Momentum Space' % (PART_OPEN[c][0], PART_OPEN[c][1])
        toc = ''.join('<li><a href="#wk-%s"><span>%s</span>%s</a></li>\n' % (n, n, t) for n, t in items)
    else:
        h1, lede = SUB_TITLES[pg]
        lede = {'fig13/computing': 'The code the page itself runs, the table from each equation to the screen, and the sources.',
                'fig13/data-log': 'Where each number on this page was computed, and every data set the computations left behind.'}[pg]
        ttl = SUB_TITLES[pg][0] + ' · Spirographs in Momentum Space'
        toc = ''.join(('<li><a href="#data-sets">%s</a></li>\n' % t) if n == 'data-sets' else '<li><a href="#ch-%s"><span>%s</span>%s</a></li>\n' % (n, n.upper(), t) for n, t in items)
    bar = ['<a href="../momentum-spirographs.html"><i>←</i>The story</a>']
    for c2, r2 in STORY_PARTS:
        bar.append('<a href="working-%s.html"%s><i>%s</i>%s</a>' % (r2, ' aria-current="true"' if 'working-' + r2 == name else '', PART_OPEN[c2][0], PART_OPEN[c2][1]))
    bar.append('<a href="computing.html"%s><i>5</i>Computing</a>' % (' aria-current="true"' if name == 'computing' else ''))
    bar.append('<a href="data-log.html"%s><i>6</i>Data log</a>' % (' aria-current="true"' if name == 'data-log' else ''))
    first = '<div class="f13menu__cats">' + ''.join(bar) + '</div>'
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n'
            '    <!-- written by tools/fig13/story_build.py from notes/fig13/readability/chapters/: do not edit by hand -->\n'
            '    <meta charset="UTF-8">\n'
            '    <meta http-equiv="Content-Security-Policy" content="default-src \'self\'; script-src \'self\' \'unsafe-inline\'; style-src \'self\' \'unsafe-inline\'; img-src \'self\' data: blob:; font-src \'self\'; connect-src \'self\'; worker-src \'self\'; object-src \'none\'; base-uri \'self\'; form-action \'self\'; upgrade-insecure-requests">\n'
            '    <meta name="referrer" content="strict-origin-when-cross-origin">\n'
            '    <meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
            '    <title>%s</title>\n    <meta name="description" content="%s">\n    <meta name="theme-color" content="#f5f1ea">\n'
            '    <link rel="stylesheet" href="../../styles/motion.css">\n    <link rel="stylesheet" href="../../styles/sim.css">\n'
            '    <link rel="stylesheet" href="../../styles/fold.css"><link rel="stylesheet" href="../../styles/i18n.css"><!--I18N-ALTERNATES--><!--/I18N-ALTERNATES-->\n'
            '    <link rel="icon" href="data:image/svg+xml,%%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 64 64\'%%3E%%3Crect width=\'64\' height=\'64\' rx=\'12\' fill=\'%%237a1f2b\'/%%3E%%3Ctext x=\'32\' y=\'45\' text-anchor=\'middle\' font-family=\'Georgia,serif\' font-size=\'38\' fill=\'%%23f5f1ea\'%%3EN%%3C/text%%3E%%3C/svg%%3E">\n'
            '    <link rel="stylesheet" href="../../styles/fig13-story.css">\n</head>\n'
            '<body data-tex="near" data-bracket-fit data-f13-sub data-f13page="%s">\n    %s\n    <noscript><p style="padding:16px">This figure needs JavaScript.</p></noscript>\n\n'
            '    <main class="sim f13page">\n        <div class="sim__head">\n            <p class="sim__num">Fig. 13 · classical mechanics · chaos</p>\n            <h1>%s<span class="dot">.</span></h1>\n        </div>\n\n'
            '        <nav class="f13menu f13menu--sub" data-fold-bar aria-label="This page">\n            %s\n        </nav>\n\n'
            '        <p class="f13sub__lede">%s</p>\n\n'
            '        <article class="paper" id="paper">\n<div class="paper__grid">\n<nav class="paper__toc" aria-label="Contents">\n<p>Contents</p>\n<ol>\n%s</ol>\n</nav>\n<div class="paper__body">\n\n%s\n</div>\n</div>\n</article>\n    </main>\n\n'
            '    <script src="../../scripts/fold.js"></script>\n    <script src="../../scripts/sim.js"></script>\n    <script src="../../scripts/fig13-where.js"></script>\n</body>\n</html>\n'
            % (ttl, SUB_DESC, name, sub_header().replace('\n', '\n    '), h1, first, lede, toc, body))


def where_json(b):
    """Which page holds each id that is not on the story page (fig13-where.js reads it when a link or address names an id the page lacks)."""
    pages = sorted(set(b.where.values()))
    names = [x.split('/')[1] for x in pages]
    ids = {i: names.index(pg.split('/')[1]) for i, pg in sorted(b.where.items())}
    return json.dumps({'pages': names, 'ids': ids}, separators=(',', ':'), ensure_ascii=False) + '\n'


ANCHOR_MARK = r'[ \t]*\n?% anchor [0-9A-D]+:[\w-]+'


def neutral(t):
    """A generated subpage as the generator writes it, with what tools/i18n/build.py adds between its markers taken out."""
    t = re.sub(r'(<!--I18N-(?:SWITCH|ALTERNATES)-->).*?(<!--/I18N-(?:SWITCH|ALTERNATES)-->)', r'\1\2', t, flags=re.S)
    return re.sub(r'(<link rel="alternate"[^>]*>)', '', t)


def main():
    b = Build()
    # "% anchor N:key" marks an equation for cross-references; once the anchors are read it is dropped, or a mark written on the line
    # after \] would show as words on the page (19 places until 16 December 2026)
    art = re.sub(ANCHOR_MARK, '', b.article())
    for k, (body, items) in list(b.subs.items()): b.subs[k] = (re.sub(ANCHOR_MARK, '', body), items)
    page = PAGE.read_text(encoding='utf8')
    a, e = page.index('<article class="paper"'), page.index('</article>')
    n_eq = len(re.findall(r'\\tag\{', art)) + sum(len(re.findall(r'\\tag\{', x)) for x, _i in b.subs.values())
    subs = {pg: sub_page(pg, b) for pg in b.subs}
    where = where_json(b)
    if '--check' in sys.argv:
        i0, i1 = page.index('<!-- films-index'), page.index('<!-- /films-index -->') + len('<!-- /films-index -->')
        h0, h1 = page.index('<!-- hubs'), page.index('<!-- /hubs -->') + len('<!-- /hubs -->')
        c0, c1 = page.index('<!-- f13toc'), page.index('<!-- /f13toc -->') + len('<!-- /f13toc -->')
        if page[a:e] != art or page[i0:i1] != films_index() or page[h0:h1] != hubs(b) or page[c0:c1] != contents(b): sys.exit('the article in momentum-spirographs.html is not what the chapters give: run tools/fig13/story_build.py')
        for pg, t in subs.items():
            f = ROOT / 'public/simulations' / (pg + '.html')
            if not f.exists() or neutral(f.read_text(encoding='utf8')) != neutral(t): sys.exit('%s.html is not what the chapters give: run tools/fig13/story_build.py' % pg)
        if not WHERE.exists() or WHERE.read_text(encoding='utf8') != where: sys.exit('public/scripts/fig13-where.json is not what the chapters give: run tools/fig13/story_build.py')
        print('article up to date: %d chapters, %d numbered equations, %d subpages' % (len(b.chapters), n_eq, len(subs))); return
    i0, i1 = page.index('<!-- films-index'), page.index('<!-- /films-index -->') + len('<!-- /films-index -->')
    page = page[:i0] + films_index() + page[i1:]
    a, e = page.index('<article class="paper"'), page.index('</article>')
    page = page[:a] + art + page[e:]
    h0, h1 = page.index('<!-- hubs'), page.index('<!-- /hubs -->') + len('<!-- /hubs -->')
    page = page[:h0] + hubs(b) + page[h1:]
    c0, c1 = page.index('<!-- f13toc'), page.index('<!-- /f13toc -->') + len('<!-- /f13toc -->')
    PAGE.write_text(page[:c0] + contents(b) + page[c1:], encoding='utf8')
    for pg, t in subs.items():
        f = ROOT / 'public/simulations' / (pg + '.html')
        old = f.read_text(encoding='utf8') if f.exists() else ''
        # keep what tools/i18n/build.py wrote between its markers
        for m in ('SWITCH', 'ALTERNATES'):
            mm = re.search(r'<!--I18N-%s-->.*?<!--/I18N-%s-->' % (m, m), old, flags=re.S)
            if mm: t = re.sub(r'<!--I18N-%s--><!--/I18N-%s-->' % (m, m), lambda _x: mm.group(0), t, count=1)
        f.parent.mkdir(parents=True, exist_ok=True); f.write_text(t, encoding='utf8')
    WHERE.write_text(where, encoding='utf8')
    print('wrote the article: %d chapters, %d numbered equations, %d bytes, and %d subpages' % (len(b.chapters), n_eq, len(art), len(subs)))


if __name__ == '__main__':
    main()
