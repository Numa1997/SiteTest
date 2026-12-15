#!/usr/bin/env python3
"""The short Fig. 13 book: the story and its pictures in front, the derivations set small at the back.

    python3 tools/fig13/book/short/short.py <out-dir>

Reads the same chapter Markdown as the live page (notes/fig13/readability/chapters/*.md, through story_build.Build), so
every sentence and every equation number is the page's. Writes <out-dir>/main.tex, back.tex and report.json (words per
part and chapter). What goes where is the table SPEC below; the figures are made by figs.py."""
import re, sys, json, pathlib, subprocess
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent.parent))
import story_build as sb          # noqa: E402
import md2tex as mt               # noqa: E402

PAGE = 'https://phyeinusul.com/simulations/momentum-spirographs.html'
PARTS = [('0', 'I', 'Foundations', '1'), ('5', 'II', 'Twins and the eye', '2'), ('9', 'III', 'Hard strikes and other rods', '3'),
         ('12', 'IV', 'Closed orbits and the butterfly', '4'), ('15', 'V', 'The parting time', '5'),
         ('18', 'VI', 'High energy, the border and the long watch', '6')]
# the living scene, re-inked in rose, that stands behind each part page (anchor, opacity, width, picture of art.py)
PARTSCENE = {'I': '\\partscene{south}{0.5}{160mm}{sc-forest-rose}', 'II': '\\partscene{center}{0.4}{160mm}{sc-powder-rose}',
             'III': '\\partscene{south}{0.55}{160mm}{sc-swerve-rose}', 'IV': '\\partscene{south}{0.5}{160mm}{sc-shores-rose}',
             'V': '\\partscene{north}{0.35}{160mm}{sc-powder-rose}', 'VI': '\\partscene{south}{0.55}{160mm}{sc-swerve-rose}'}
# chapter: (sections in the main text besides the opening and "the picture", sections set in full at the back, emblem)
SPEC = {
    '0': (['Abstract', '0.2'], ['0.4'], 'e_hall'),
    '1': (['1.2'], ['1.4', '1.5', '1.7', '1.9', '1.11'], 'e_machine'),
    '2': (['2.2', '2.3'], ['2.5'], 'e_ellipse'),
    '3': ([], ['3.3'], 'e_modes'),
    '4': ([], [], 'e_strobe'),
    '5': ([], ['5.5'], 'e_twins'),
    '6': ([], ['6.3'], 'e_eye'),
    '7': ([], ['7.3'], 'e_lean'),
    '8': ([], ['8.3', '8.6'], 'e_circle'),
    '9': ([], ['9.4', '9.6'], 'e_valley'),
    '10': ([], ['10.3'], 'e_rods'),
    '11': ([], ['11.2'], 'e_rosette'),
    '12': ([], [], 'e_closed'),
    '13': ([], [], 'e_butterfly'),
    '14': ([], [], 'e_catch'),
    '15': ([], [], 'e_watch'),
    '16': ([], [], 'e_book'),
    '17': ([], ['17.2'], 'e_dome'),
    '18': ([], ['18.3'], 'e_trunks'),
    '19': ([], [], 'e_zoom'),
    '20': ([], [], 'e_clock'),
    '21': ([], [], 'e_limits'),
    'A': ([], [], 'e_rk4'),
    'B': ([], [], 'e_ruler'),
    'C': ([], [], 'e_sources'),
    'D': ([], [], 'e_clock'),
}
# figures placed after a chapter's picture section: (file, width: 'text' or 'wide', caption)
FIGS = {
    '1': [('machine', 'text', 'The machine. Two equal rods, 1 m and 1 kg each, hang from a pin; $\\theta_1$ and $\\theta_2$ are measured '
           'from the vertical, $\\Delta$ is the bend of the elbow. Drawn to scale at $\\theta_1 = 28^\\circ$, $\\theta_2 = 68^\\circ$.')],
    '2': [('hall', 'wide', 'The hall of a hundred pendulums. Each cell is struck at its centre $(p_1, p_2)$ and draws 6 s of its tip '
           'path, computed for this book from Hamilton\'s equations (1.15) by the fourth-order Runge--Kutta rule with steps of 1/3000 s. '
           'Behind them, the page\'s stored glow map of the sheet (bright: twins part fast). Blue and gold ellipses: strikes of 9.8 J and '
           '39.2 J. The rose circle is the butterfly of chapter 13.'),
          ('sheet_energy', 'text', 'The energy of a strike (1.17) on the sheet: every ellipse is one energy. The dashed line '
           '$p_1 = \\tfrac32 p_2$ holds the strikes that leave the upper rod at rest for an instant. Computed from (1.17).')],
    '3': [('modes', 'text', 'The two normal modes of the equal rods, drawn at their amplitude ratio, and their sum. '
           'Periods from the eigenvalues of $M_0^{-1}U$, computed for this book.')],
    '4': [('strobe', 'text', 'The strobe at 40 J: each dot is one flash, the instant the upper rod passes the vertical going forwards. '
           'Coloured: motions whose flashes stay on thin loops (islands); grey: the sea. 120 motions watched for 200 s each, computed for this book.')],
    '5': [('twins', 'text', 'Twins: the gap between a pendulum and its copy started $10^{-4}$ rad apart, for one chaotic and one calm strike. '
           'Computed for this book with the same rule as the page.')],
    '6': [('eye_sheet', 'wide', 'The eye on the stored glow map of the sheet (public/images/fig13/chaos-sheet-fine.webp): '
           'pupil below 9.8 J (blue), iris to 39.2 J (rose), the 196 J ellipse (dashed) and the two streak lines at $60^\\circ$ '
           'from a pure spin (9.12).')],
    '7': [('lean', 'text', 'Left: the pupil\'s edge, $K = 9.8$ J, leans by $22.5^\\circ$. Right: the two pushes measured by energy '
           'meet at $138.6^\\circ$, not at a right angle; that is the lean. Computed from (1.17).')],
    '8': [('straight', 'wide', 'The same strikes before and after straightening: left the page\'s glow of the eye window as struck, '
           'right the same strikes plotted by spin and fold, where every energy is a circle (8.6). Stored page pictures '
           '(eye-struck.webp, eye-spin-fold.webp).')],
    '9': [('valley', 'text', 'The elbow\'s valley on the table: the least energy a bend $\\Delta$ costs, in units of the spin energy. '
           'A strike $55^\\circ$ from pure spin rocks in the valley; one at $65^\\circ$ folds through. Equation (9.6).')],
    '10': [('curveb', 'text', 'Share of the 518 400 strikes on each map whose twins part within the 31.9 s watch, against $\\mu = 1/\\lambda$ '
            '(logarithmic axis, written $s$), for the 48 maps of the curve $\\mu\\lambda = 1$ (10.13); the dashed line marks the equal rods. The page\'s Figure 10.1.')],
    '11': [('rosettes', 'wide', 'Tip drawings on the table ($g = 0$), all at the same energy, struck at five angles $\\chi$ from a pure '
            'spin. Below $60^\\circ$ the elbow rocks; above, it folds through. 14 s each, computed for this book.')],
    '12': [('closed', 'text', 'A closed orbit of the garden, $\\mathbf p = (24.42, 0)$, and two neighbours struck a little off it. 6 s each.')],
    '13': [('butterfly', 'wide', 'The butterfly: one lap of 2.659 s, computed for this book from $\\mathbf p_B = (3.557313, 12.211005)$. '
            'Right: the upper rod swings to $\\pm 156.7^\\circ$ and the lower rod never stops turning.')],
    '15': [('watch', 'text', 'Share $\Sigma(t)$ of the window map\'s 8 294 400 strikes whose twins have parted by the time $t$, measured at 3 s, 10 s, 95.8 s and 958 s; the straight lines between the four points are not measurements. Window $|p_1| \le 14.4$, $|p_2| \le 8.1$ kg m$^2$/s. The page\'s Figure 15.1.'),
           ('v2bar', 'text', 'The colour scale of every parting-time picture: yellow parted earliest, dark red latest, black never.')],
    '16': [('book', 'text', 'The book of leaves: one leaf per energy, the strikes on the wall $\\theta_2 = 0$. A drawing.')],
    '17': [('dome', 'text', 'Left: the momenta allowed at four poses at 40 J, ellipses $K = E - V$. Right: the energy dome '
            '$\tilde X^2 + \tilde Y^2 + Z^2 = E$ at 40 J (17.2). The horizontal axes are the straightened momenta in $\sqrt{\mathrm J}$; up is $Z = \sqrt{V}$, also in $\sqrt{\mathrm J}$; '
            'the grey lines carry no colour code; the rose rim is $V = 0$, the hanging pose. Computed from (1.17) and (1.7).')],
    '18': [('trunks', 'text', 'Left, a schematic: on rings of strikes the four trunks of chaos stand at $60^\circ$, $120^\circ$, $240^\circ$, '
            '$300^\circ$ and thin as the energy grows. Right: the fitted power law $E^{-0.866}$ of the trunk width (18.4) against the first-order $1/E$, both set to 1 at 600 J; the six measured widths are on the page.')],
    '19': [('zooms', 'wide', 'Six zooms into the border, from the page\'s stored pictures (chaos-zoom0 to 5).')],
}
# chapters whose last lines would fall alone on a page: that page is allowed these extra lines (found by check_short.py)
SQUEEZE = {'11': 3}
FULL = True       # the whole working in the chapters (Numa, 14 December 2026); the 13 December layout with a small back is at commit 8d887e6
WEBONLY = ('Problems', 'Data and checks', 'Sources used', 'Key result')
KEY_RE = re.compile(r'^> \*\*Key result\.\*\*.*?(?=\n(?!>)|\Z)', re.S | re.M)


def sections(text):
    parts = re.split(r'^(## .*)$', text, flags=re.M)
    out = [('pre', '', parts[0])]
    for i in range(1, len(parts), 2):
        h = parts[i][3:].strip()
        m = re.match(r'([0-9A-D]+\.[0-9]+)★?\s', h)
        out.append((m.group(1) if m else h, h, parts[i + 1]))
    return out


def tex_of(b, num, md, shift):
    """Markdown -> LaTeX as md2tex does it, keeping the typed section numbers (§4.3 in the text must find "4.3")."""
    md = re.sub(r'^(#{2,3})\s+([0-9A-D]+\.[0-9]+)(★?)\s+', lambda m: '%s QSEC%sQSEC%s ' % (m.group(1), m.group(2), m.group(3)), md, flags=re.M)
    md, keep = mt.prepare(b, num, '', md)
    tex = subprocess.run(['pandoc', '-f', 'markdown+tex_math_dollars-auto_identifiers-implicit_figures', '-t', 'latex',
                          '--wrap=preserve', '--columns=50', '--shift-heading-level-by=%d' % shift],
                         input=md, capture_output=True, text=True, check=True).stdout
    tex = mt.breakable_code(mt.unicode_math(tex))
    tex = re.sub(r'(\\begin\{longtable\}\[\]\{@\{\}\s*((?:>\{[^\n]*\n?\s*)+)@\{\}\}.*?\\end\{longtable\})',
                 lambda m: ('{\\def\\tablefont{\\footnotesize}\\setlength{\\tabcolsep}{3pt}\n%s\n}' % m.group(1))
                 if m.group(2).count('>{') >= 5 else m.group(1), tex, flags=re.S)
    tex = re.sub(r'QKEEP(\d+)QKEEP', lambda m: keep[int(m.group(1))], tex)
    tex = re.sub(r'QSEC([0-9A-D]+\.[0-9]+)QSEC', lambda m: '\\secno{%s}' % m.group(1), tex)
    tex = re.sub(r'(\\(?:sub)?section\{)\\secno\{([^}]+)\}(.*?)\}\n', lambda m: '%s\\secno{%s}%s}\\label{sec:%s}\n'
                 % (m.group(1), m.group(2), m.group(3), m.group(2)), tex)
    return tex


def table_to_list(md):
    """A pipe table becomes one paragraph per row: 'Head: cell; Head: cell'. Narrow columns waste most of a small page."""
    out, lines, i = [], md.split('\n'), 0
    while i < len(lines):
        if lines[i].startswith('|') and i + 1 < len(lines) and re.fullmatch(r'\|(\s*:?-+:?\s*\|)+\s*', lines[i + 1]):
            head = [c.strip() for c in lines[i].strip().strip('|').split('|')]; j = i + 2
            while j < len(lines) and lines[j].startswith('|'):
                cells = [c.strip() for c in lines[j].strip().strip('|').split('|')]
                first = cells[0] + '. ' if head[0] in ('#', 'No.', 'n') else ''
                rest = [(h, c) for h, c in zip(head, cells) if c and (not first or h != head[0])]
                out.append(first + rest[0][1] + ('. ' + '; '.join('*%s:* %s' % (h, c) for h, c in rest[1:]) if len(rest) > 1 else '') + '\n')
                j += 1
            i = j
        else:
            out.append(lines[i]); i += 1
    return '\n'.join(out)


def words(s):
    return len(re.sub(r'\$\$.*?\$\$|\$[^$]*\$', ' x ', s, flags=re.S).split())


def main():
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    b = sb.Build()
    main_tex, back_tex, rep = [], [], []
    partof = {p[0]: p for p in PARTS}
    part = None
    for num, title, text in b.chapters:
        extra, backsel, emb = SPEC[num]
        secs = sections(text)
        if num == 'B': continue                          # the page's register of code and figures: web page only
        if num == 'C':                                   # the sources go to the back, whole and small
            (out / 'sources.tex').write_text(tex_of(b, num, table_to_list(text), -1), encoding='utf8')
            rep.append(dict(num=num, title=title, words_all=words(text), words_main=0, words_back=words(text), main=[], back=['all'], web_only=[]))
            continue
        key = ''
        for i, (sid, h, body) in enumerate(secs):
            m = KEY_RE.search(body)
            if m: key = m.group(0); secs[i] = (sid, h, body.replace(m.group(0), ''))
            if sid == 'Key result': key = body.strip(); secs[i] = (sid, h, '')
        key = re.sub(r'^> ?', '', key, flags=re.M).replace('**Key result.**', '').strip()
        first = '%s.1' % num
        if FULL:                                          # the whole working at full size, in chapter order; exercises and data notes stay on the page
            cut = lambda t: re.split(r'^#{2,3} (?:Problems|Data and checks|Sources used)\b', t, flags=re.M)[0]
            mains = [(sid, h, cut(body)) for sid, h, body in secs if sid not in WEBONLY and (sid == 'pre' or body.strip())]
            backs = []
        else:
            mains = [s for s in secs if s[0] in ['pre', first] + extra]
            backs = [s for s in secs if s[0] in backsel]
        if num in partof:
            part = partof[num]
            main_tex.append('\\bookpart[%s]{%s}{%s}{part-%s}\n\\plate%s\n' % (PARTSCENE[part[1]], part[1], part[2], part[3], part[1]))
        tt = mt.unicode_math(title.replace('&', '\\&'))
        kicker = 'Part %s \\textperiodcentered{} %s' % (part[1], part[2]) if num not in 'ABCD' else 'Appendix'
        main_tex.append('\\opener{%s}{%s}{%s}{%s}{%s\\#ch-%s}\n' % (num, tt, kicker, emb, PAGE, num.lower()))
        if backs:
            main_tex.append('\\backnote{%s}{%s}\n' % (num, ', '.join('\\hyperref[sec:%s]{%s}' % (s[0], s[0]) if re.match(r'[0-9A-D]+\.', s[0])
                            else '\\hyperref[data:%s]{data notes}' % num for s in backs)))
        for sid, h, body in mains:
            md = ('## %s\n' % h if sid not in ('pre',) else '') + body
            t = tex_of(b, num, md, -1)
            if sid == first:                              # the chapter's picture opens with a two-line initial in wine
                t = re.sub(r'(\\section\{[^\n]*\n\n)([A-Z])([a-z]+)', lambda m: '%s\\lettrine[lines=2,findent=1.2pt,nindent=0pt]{\\color{wine}%s}{%s}'
                           % (m.group(1), m.group(2), m.group(3)), t, count=1)
            if sid == 'Abstract':                         # the site sets an abstract in a container with a wine edge
                t = re.sub(r'(\\section\{[^\n]*\n)(.*)\Z', lambda m: m.group(1) + '\\begin{abstractbox}\n' + m.group(2).strip() + '\n\\end{abstractbox}\n', t, flags=re.S)
            t = t.replace('\\section{', '\\needspace{30mm}\\section{')   # a heading never stands alone at the foot of a page
            main_tex.append(t)
            if sid == first:
                for f, w, cap in FIGS.get(num, []):
                    main_tex.append('\\bookfig{%s}{%s}{%s}\n' % (f, w, cap))
        if key:
            kt = re.sub(r'\\label\{eq:[^}]+\}', '', tex_of(b, num, key, -1))   # the box repeats equations set elsewhere
            if num in SQUEEZE and not FULL: main_tex.append('\\enlargethispage{%d\\baselineskip}\n' % SQUEEZE[num])
            main_tex.append('\\begin{keyresult}\n%s\\end{keyresult}\n' % kt)
        main_tex.append('\\chapend\n')
        if backs:
            back_tex.append('\\backchapter{%s}{%s}\n' % (num, tt))
            for sid, h, body in backs:
                if re.match(r'[0-9A-D]+\.', sid):
                    back_tex.append(tex_of(b, num, '### %s\n%s' % (h, body), -1))
                else:
                    back_tex.append('\\subsection{Data notes, chapter %s}\\label{data:%s}\n' % (num, num) + tex_of(b, num, body, -1))
        allw = sum(words(s[2]) for s in secs) + words(key)
        rep.append(dict(num=num, title=title, words_all=allw, words_main=sum(words(s[2]) for s in mains) + words(key),
                        words_back=sum(words(s[2]) for s in backs), main=[s[0] for s in mains], back=[s[0] for s in backs],
                        web_only=[s[0] for s in secs if s[0] not in [m[0] for m in mains] and s not in backs and s[2].strip()]
                        + (['problems, data notes and sources used'] if FULL else [])))
    m, k = ''.join(main_tex), ''.join(back_tex)
    seen = set()                                          # a chapter may repeat an earlier equation with its tag: label the first only
    def once(x):
        if x.group(1) in seen: return ''
        seen.add(x.group(1)); return x.group(0)
    m, k = re.sub(r'\\label\{(eq:[^}]+)\}', once, m + '\x00SPLIT\x00' + k).split('\x00SPLIT\x00')
    labels = set(re.findall(r'\\label\{([^}]+)\}', m + k))
    def fix(t):
        t = re.sub(r'\\eqref\{eq:([^}]+)\}', lambda x: x.group(0) if 'eq:' + x.group(1) in labels else '(%s)' % x.group(1), t)
        # "§4.3" in the text links to that section when the book sets it
        t = re.sub(r'\\S\\,([0-9A-D]+\.[0-9]+)', lambda x: '\\hyperref[sec:%s]{\\S\\,%s}' % (x.group(1), x.group(1))
                   if 'sec:' + x.group(1) in labels else x.group(0), t)
        return t
    (out / 'main.tex').write_text(fix(m), encoding='utf8')
    (out / 'sources.tex').write_text(fix((out / 'sources.tex').read_text(encoding='utf8')), encoding='utf8')
    (out / 'back.tex').write_text(fix(k), encoding='utf8')
    (out / 'hasback.tex').write_text('\\def\\hasback{%d}\n' % (1 if k.strip() else 0), encoding='utf8')
    (out / 'report.json').write_text(json.dumps(rep, indent=1, ensure_ascii=False), encoding='utf8')
    tw = sum(r['words_all'] for r in rep); mw = sum(r['words_main'] for r in rep); bw = sum(r['words_back'] for r in rep)
    print('words: all %d, main %d, back %d' % (tw, mw, bw))


if __name__ == '__main__':
    main()
