#!/usr/bin/env python3
"""Turn the Fig. 13 story chapters (notes/fig13/readability/chapters/*.md) into LaTeX chapters for the book.

The chapters are the same Markdown that tools/fig13/story_build.py turns into the live page; this script reuses that
build's chapter list and anchor table, so the book and the page cannot disagree about which equation {N:key} names.

    python3 tools/fig13/book/md2tex.py <out-dir> [chapter-name ...]

Writes <out-dir>/ch-<name>.tex (one \\chapter each, via pandoc) and <out-dir>/chapters.tex (the \\include list).
"""
import re, subprocess, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import story_build as sb  # noqa: E402


# the six parts of the story (notes/fig13/readability/parts.md), named for the reader
PARTS = {'0': 'Foundations', '5': 'Twins and the eye', '9': 'Hard strikes and other rods',
         '12': 'Closed orbits and the butterfly', '15': 'The parting time', '18': 'High energy, the border and the long watch'}


def eqlabel(n):
    return 'eq:' + n


def top_level(s):
    """s with every \\begin{..}..\\end{..} and {..} group removed: what is left is the display's top level."""
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r'\\begin\{(\w+\*?)\}(?:(?!\\begin\{).)*?\\end\{\1\}', ' ', s, flags=re.S)
        s = re.sub(r'\{[^{}]*\}', ' ', s)
    return s


def split_list(s):
    """The items of a display that is a list joined by \\quad or \\qquad at its top level, or None."""
    top = top_level(s)
    if not re.search(r'\\q?quad', top): return None
    parts, depth, cur, i = [], 0, '', 0
    while i < len(s):                                   # split only where the braces and environments are closed
        m = re.match(r'\\begin\{|\\end\{', s[i:])
        if s[i] == '{' and (i == 0 or s[i - 1] != '\\'): depth += 1
        elif s[i] == '}' and (i == 0 or s[i - 1] != '\\'): depth -= 1
        if m: depth += 100 if m.group(0).startswith('\\begin') else -100
        q = re.match(r'\\q?quad(?![a-zA-Z])', s[i:])
        if q and depth == 0:
            parts.append(cur); cur = ''; i += q.end(); continue
        cur += s[i]; i += 1
    parts.append(cur)
    parts = [re.sub(r'(\\[ ,;:!]|[\s,;])+$', '', p).strip() for p in parts]
    parts = [p for p in parts if p]
    return parts if len(parts) > 1 else None


def fit(s):
    """A display that may be wider than the line never runs into the margin. A list joined by \\quad goes one item per
    line, but only when it does not fit on one (\\fitalt measures it); anything else wider than the line is shrunk to it
    (\\fitmath). A \\boxed{} around the whole display is kept around the stacked list."""
    top = top_level(s)
    if '\\\\' in top or '&' in top:
        env = 'aligned' if '&' in top else 'gathered'
        return '\\fitmath{\\begin{%s}%s\\end{%s}}' % (env, s, env)
    words = re.findall(r'\\text\{([^{}]*)\}', s)
    if sum(len(w) for w in words) > 0.6 * len(s) and len(s) > 80:
        # a sentence set as maths: set it as a sentence in a centred block, its maths inline
        out = []
        for k, seg in enumerate(re.split(r'\\text\{([^{}]*)\}', s)):
            if k % 2: out.append(seg)
            elif seg.strip(): out.append('$' + seg + '$')
        return '\\parbox{0.82\\linewidth}{\\centering ' + ''.join(out) + '}'
    box = re.fullmatch(r'\\boxed\{(.*)\}\s*([.,;]?)', s, flags=re.S)
    inner, punct = (box.group(1).strip(), box.group(2)) if box else (s, '')
    parts = split_list(inner)
    if parts:
        stack = '\\begin{gathered}' + ' \\\\\n'.join(parts) + '\\end{gathered}'
        if box: stack = '\\boxed{' + stack + '}' + punct
        return '\\fitalt{%s}{%s}' % (s, stack)
    return '\\fitmath{%s}' % s


GREEK = dict(zip('αβγδεζηθικλμνξπρστυφχψωϑΓΔΘΛΞΠΣΥΦΨΩ',
    r'alpha beta gamma delta varepsilon zeta eta theta iota kappa lambda mu nu xi pi rho sigma tau upsilon varphi chi psi '
    r'omega vartheta Gamma Delta Theta Lambda Xi Pi Sigma Upsilon Phi Psi Omega'.split()))
SYMS = {'′': "'", 'ℓ': r'\ell', '∂': r'\partial', '∈': r'\in', '∓': r'\mp', '±': r'\pm', '∝': r'\propto', '∫': r'\int',
        '≈': r'\approx', '≤': r'\le', '≥': r'\ge', '⋯': r'\cdots', '★': r'\bigstar', '✓': r'\checkmark', '⟨': r'\langle',
        '⟩': r'\rangle', '𝒥': r'\mathcal{J}', '𝒫': r'\mathcal{P}', '𝒯': r'\mathcal{T}', '𝓛': r'\mathcal{L}', 'ℒ': r'\mathcal{L}',
        '∞': r'\infty', '→': r'\to', '≠': r'\ne', '∼': r'\sim', '≡': r'\equiv', '∇': r'\nabla', '·': r'\cdot', '⇒': r'\Rightarrow',
        '√': r'\surd', '∑': r'\sum', '≪': r'\ll', '≫': r'\gg', '∠': r'\angle', '⊥': r'\perp', '∧': r'\wedge', 'ħ': r'\hbar'}
SUP = dict(zip('⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ᵀⁿ', '0123456789-+Tn'))
SUB = dict(zip('₀₁₂₃₄₅₆₇₈₉₋₊ₖᵢⱼₙ', '0123456789-+kijn'))
RUN = re.compile('[%s]+' % re.escape(''.join(GREEK) + ''.join(SYMS) + ''.join(SUP) + ''.join(SUB)))


def unicode_math(tex):
    """Greek letters, maths signs, super- and subscript digits typed as Unicode in the prose become LaTeX maths, so
    they are set in Latin Modern Math instead of falling out of Latin Modern Roman, which has no such glyphs."""
    def run(m):
        out, i, t = [], 0, m.group(0)
        while i < len(t):
            c = t[i]
            for table, op in ((SUP, '^'), (SUB, '_')):
                if c in table:
                    j = i
                    while j < len(t) and t[j] in table: j += 1
                    out.append('%s{%s}' % (op, ''.join(table[x] for x in t[i:j])))
                    i = j; break
            else:
                out.append('\\' + GREEK[c] + ' ' if c in GREEK else SYMS[c] + ' ')
                i += 1
        return '\\texorpdfstring{\\ensuremath{%s}}{%s}' % (''.join(out).strip(), t)
    tex = re.sub(r'√([A-Za-z0-9]+)\b', lambda m: '\\texorpdfstring{\\ensuremath{\\sqrt{\\mathrm{%s}}}}{sqrt %s}' % (m.group(1), m.group(1)), tex)
    tex = tex.replace('★', '\\starmark{}').replace('✓', '\\tickmark{}')
    return RUN.sub(run, tex)


def breakable_code(tex):
    """Long paths in \\texttt may break after / _ . - so that no line runs into the margin."""
    def f(m):
        return '\\texttt{' + re.sub(r'(/|\\_|\.|-)', r'\1\\allowbreak{}', m.group(1)) + '}'
    tex = re.sub(r'\\texttt\{((?:[^{}]|\{[^{}]*\})*)\}', f, tex)
    return re.sub(r'\\_(?!\\allowbreak)', r'\\_\\allowbreak{}', tex)          # plain-text indices such as N_lap


def table_widths(text):
    """Pandoc sizes the columns of a long pipe table by the dashes of its separator row. The chapters draw equal dashes,
    which gives a one-word column as much room as a sentence; redraw the dashes in proportion to each column's text."""
    lines = text.split('\n')
    i = 0
    while i < len(lines):
        if lines[i].startswith('|') and i + 1 < len(lines) and re.fullmatch(r'\|(\s*:?-+:?\s*\|)+\s*', lines[i + 1]):
            j = i + 2
            while j < len(lines) and lines[j].startswith('|'): j += 1
            rows = [[c.strip() for c in l.strip().strip('|').split('|')] for k, l in enumerate(lines[i:j]) if k != 1]
            n = len(rows[0])
            def size(c):
                c = re.sub(r'\$([^$]*)\$', lambda m: 'x' * max(1, len(re.sub(r'\\[a-zA-Z]+|[{}_^ ]', '', m.group(1)))), c)
                return len(c)
            w, words = [], []
            for col in range(n):
                cells = sorted(size(r[col]) for r in rows if col < len(r))
                word = max((size(wd) for r in rows if col < len(r) for wd in r[col].split()), default=3)
                w.append(max(word + 2, cells[int(0.8 * (len(cells) - 1))]))  # a long cell wraps; the 80th percentile sets the room
                words.append(word)
            # no word may stick out of its cell: a line of small type holds about 75 characters
            f = [x / sum(w) for x in w]
            for _ in range(20):
                f = [max(fi, (wd + 3) / 75) for fi, wd in zip(f, words)]
                f = [fi / sum(f) for fi in f]
            lines[i + 1] = '|' + '|'.join('-' * max(3, round(200 * x)) for x in f) + '|'
            i = j
        else:
            i += 1
    return '\n'.join(lines)


def prepare(build, num, title, text):
    """Markdown of one chapter, with cross-references turned into raw LaTeX that pandoc passes through."""
    keep = []
    text = table_widths(text)
    # anchor notes outside displays are for the page build, not the reader
    text = re.sub(r'`% anchor [0-9A-D]+:[\w-]+`|<!-- anchor [0-9A-D]+:[\w-]+ -->|\(anchor [0-9A-D]+:[\w-]+\)|^% anchor [0-9A-D]+:[\w-]+\s*$',
                  '', text, flags=re.M)

    def put(s):
        keep.append(s)
        return 'QKEEP%dQKEEP' % (len(keep) - 1)

    # displayed and inline maths: drop the "% anchor" notes, give each \tag a \label
    def disp(m):
        s = re.sub(r'(?<!\\)%.*$', '', m.group(1), flags=re.M).strip()   # "% anchor N:key" and other comments
        tag = re.search(r'\\tag\{([^}]+)\}', s)
        s = re.sub(r'\\tag\{[^}]+\}', '', s).strip()
        tail = '\\tag{%s}\\label{%s}' % (tag.group(1), eqlabel(tag.group(1))) if tag else ''
        return put('\n\\begin{equation*}\n' + fit(s) + tail + '\n\\end{equation*}\n')
    text = re.sub(r'\$\$(.+?)\$\$', disp, text, flags=re.S)
    text = re.sub(r'(?<![\\$])\$((?:[^$\n]|\n(?![ \t]*\n))+?)\$', lambda m: put('$' + m.group(1) + '$'), text)

    def anc(m):
        key = m.group(1)
        assert key in build.anchor and build.anchor[key], 'anchor {%s} does not resolve' % key
        kind, n = build.anchor[key]
        if kind == 'eq': return put('\\eqref{%s}' % eqlabel(n))
        if kind == 'table': return put('Table~%s' % n)
        return put('\\S\\,%s' % n)
    text = re.sub(r'\s?\(?\{([0-9A-D]+:[\w-]+)\}\)?', lambda m: ' ' + anc(m), text)
    text = re.sub(r'(?<![\w.])\(([0-9]{1,2}|[ABCD])\.([0-9]{1,2}[a-z]?)\)',
                  lambda m: put('\\eqref{%s}' % eqlabel(m.group(1) + '.' + m.group(2)))
                  if m.group(1) + '.' + m.group(2) in build.tags else m.group(0), text)
    # headings: "## 1.3 Where the parts are" -> section without the typed number (LaTeX numbers them itself)
    text = re.sub(r'^(#{2,3})\s+[0-9A-D]+\.[0-9]+(?:\.[0-9]+)?\s+', r'\1 ', text, flags=re.M)
    return text, keep


def convert(build, num, title, text):
    md, keep = prepare(build, num, title, text)
    tex = subprocess.run(['pandoc', '-f', 'markdown+tex_math_dollars-auto_identifiers-implicit_figures', '-t', 'latex',
                          '--wrap=preserve', '--columns=50', '--shift-heading-level-by=-1'],
                         input=md, capture_output=True, text=True, check=True).stdout
    tex = breakable_code(unicode_math(tex))
    # a table of five or more columns is set one size smaller
    tex = re.sub(r'(\\begin\{longtable\}\[\]\{@\{\}\s*((?:>\{[^\n]*\n?\s*)+)@\{\}\}.*?\\end\{longtable\})',
                 lambda m: ('{\\def\\tablefont{\\footnotesize}\\setlength{\\tabcolsep}{3pt}\n%s\n}' % m.group(1))
                 if m.group(2).count('>{') >= 5 else m.group(1), tex, flags=re.S)
    tex = re.sub(r'QKEEP(\d+)QKEEP', lambda m: keep[int(m.group(1))], tex)
    title = unicode_math(title.replace('&', '\\&'))
    head = '\\appchapter{%s}{%s}' % (num, title) if num in 'ABCD' else '\\storychapter{%s}{%s}' % (num, title)
    return head + '\n\\label{ch:%s}\n' % num + tex


def main():
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    only = set(sys.argv[2:])
    b = sb.Build()
    names = []
    for name, (num, title, text) in zip(sb.CHAPTERS, b.chapters):
        if only and name not in only and num not in only: continue
        (out / ('ch-%s.tex' % name)).write_text(convert(b, num, title, text), encoding='utf8')
        names.append(name)
    lines = []
    for n in names:
        num = n.split('-')[0].lstrip('0') or '0'
        if num in PARTS: lines.append('\\part{%s}\n' % PARTS[num])
        if num == 'A': lines.append('\\part{Films and stations}\n\\input{media}\n')
        lines.append('\\input{ch-%s}\n' % n)
    (out / 'chapters.tex').write_text(''.join(lines), encoding='utf8')
    print('wrote %d chapters to %s' % (len(names), out))


if __name__ == '__main__':
    main()
