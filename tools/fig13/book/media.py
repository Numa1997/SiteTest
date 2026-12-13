#!/usr/bin/env python3
"""Write media.tex, the book's Part VII: the films as stills and the interactive stations as captures.

    python3 tools/fig13/book/media.py <spec.json> <out-dir>

spec.json: {"films": [{"n", "title", "runtime", "kind", "see", "play", "stills": [{"file", "t"}], "per_row"}],
            "stations": [{"key", "title", "text", "live", "captures": [{"file", "label"}], "per_row"}]}
The words of each film ("see") are those of tools/fig13/pdf/films.json; the pictures are frames of the film itself and
captures of the live station (tools/fig13/pdf/stills.py and capture.cjs make them). Nothing is redrawn here.
"""
import json, re, sys, pathlib
from md2tex import unicode_math

GAP = '2mm'


def tex(s):
    s = s.replace('\\', '\\textbackslash{}')
    for a, b in (('&', '\\&'), ('%', '\\%'), ('#', '\\#'), ('_', '\\_'), ('$', '\\$')):
        s = s.replace(a, b)
    return unicode_math(re.sub(r'(?<=\d) (?=\d{3}\b)', '\\\\,', s))          # 921 600 -> 921\,600


def grid(items, per_row, label):
    w = '\\dimexpr(\\linewidth-%d\\dimexpr%s\\relax)/%d\\relax' % (per_row - 1, GAP, per_row)
    rows = [items[i:i + per_row] for i in range(0, len(items), per_row)]
    out = ['\\begin{center}']
    for r in rows:
        out.append(('\\hspace{%s}' % GAP).join('\\still{%s}{%s}{%s}' % (it['file'], w, tex(label(it))) for it in r))
        out.append('\\par\\vspace{2mm}')
    out.append('\\end{center}')
    return '\n'.join(out)


def film(f):           # one block: a film entry is never split across two pages
    return '\\par\\noindent\\begin{minipage}{\\linewidth}\n' + '\n'.join([
        '\\section*{Film %s\\enskip %s}' % (f['n'], tex(f['title'])),
        '\\addcontentsline{toc}{section}{Film %s\\enskip %s}' % (f['n'], tex(f['title'])),
        '\\label{film:%s}' % f['n'],
        '{\\small\\scshape %s \\textperiodcentered{} %s\\par}\\smallskip' % (f['runtime'], tex(f['kind'])),
        '\\noindent\\textit{What you will see.} %s' % tex(f['see']),
        grid(f['stills'], f.get('per_row', 4), lambda s: s['t']),
        '\\playlink{%s}{Play the film in the browser:}' % f['play']]) + '\n\\end{minipage}\\par\\bigskip'


def station(s):
    return '\\par\\noindent\\begin{minipage}{\\linewidth}\n' + '\n'.join([
        '\\section*{%s}' % tex(s['title']),
        '\\addcontentsline{toc}{section}{%s}' % tex(s['title']),
        '\\label{station:%s}' % s['key'],
        tex(s['text']),
        grid(s['captures'], s.get('per_row', 3), lambda c: c['label']),
        '\\playlink{%s}{Use it live:}' % s['live']]) + '\n\\end{minipage}\\par\\bigskip'


def main():
    spec = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf8'))
    out = pathlib.Path(sys.argv[2])
    parts = ['\\chapter*{The films}\\addcontentsline{toc}{chapter}{The films}\\markboth{The films}{The films}',
             'Each film is shown by frames of the film itself; the time under each frame is where it stands in the film.',
             *[film(f) for f in spec.get('films', [])],
             '\\chapter*{The interactive stations}\\addcontentsline{toc}{chapter}{The interactive stations}'
             '\\markboth{The interactive stations}{The interactive stations}',
             'Each station is shown in a few states, captured from the live page; the words are those of the page.',
             *[station(s) for s in spec.get('stations', [])]]
    (out / 'media.tex').write_text('\n\n'.join(parts) + '\n', encoding='utf8')
    print('wrote media.tex: %d films, %d stations' % (len(spec.get('films', [])), len(spec.get('stations', []))))


if __name__ == '__main__':
    main()
