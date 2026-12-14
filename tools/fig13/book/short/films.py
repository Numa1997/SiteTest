#!/usr/bin/env python3
"""Part VII of the short book: each of the fifteen films as three stills, what it shows, and a link that plays it.
    python3 films.py <stills-dir> <tex-dir> <fig-dir>
Stills of the live films come from stills.cjs (drawn by the film page itself); the recorded films 14 and 15 get three frames
cut by ffmpeg from their MP4 in R2 at 18, 50 and 82 % of their length (entries with "src" = the R2 key in stills.json); a film with
no stills at all falls back to its poster from public/images/fig13/films/. The words are tools/fig13/pdf/films.json."""
import sys, json, pathlib, re
from PIL import Image
REPO = pathlib.Path(__file__).resolve().parents[4]
ST, TEX, FIG = (pathlib.Path(a) for a in sys.argv[1:4])
words = json.load(open(REPO / 'tools/fig13/pdf/films.json'))['panel']
stills = {s['part']: s for s in json.load(open(ST / 'stills.json'))}
URL = 'https://phyeinusul.com/simulations/fig13/gallery.html?part=%d'


def esc(s):
    s = s.replace('&', '\\&').replace('%', '\\%').replace('’', "'")
    s = s.replace('رِيمْ', '\\raisebox{-0.25ex}{\\includegraphics[height=1.15em]{fig/reem}}')
    s = s.replace('فَرَاشَتُكِ', '\\raisebox{-0.3ex}{\\includegraphics[height=1.3em]{fig/farashatuki}}')
    return re.sub(r'(\d) (J|s)\b', r'\1\\,\2', s)


def main():
    import cairosvg
    for n in ('reem', 'farashatuki'):
        cairosvg.svg2pdf(url=str(REPO / ('public/images/fig13/%s.svg' % n)), write_to=str(FIG / (n + '.pdf')))
    out = ['\\bookpart[\\partscene{south}{0.5}{160mm}{sc-forest-rose}]{VII}{The films}{part-7}\n'
           '\\phantomsection\\addcontentsline{toc}{chapter}{The fifteen films}\\markboth{The fifteen films}{}\n'
           '\\begin{tikzpicture}[remember picture,overlay]\\partscene{south}{0.95}{160mm}{sc-swerve-rose-band}\\end{tikzpicture}%\n'
           '{\\fontsize{22}{26}\\selectfont\\dunhill\\color{paper}The fifteen films\\par}\\vspace{2mm}\n'
           '{\\small\\color{paper!82!night}A film cannot play on paper. Each film is shown here by three frames: for the live films, drawn by the '
           'film page itself at the times written under them; for the two recorded films, 14 and 15, cut from the recording. '
           'The code on the card plays the film on the page; on a screen, tap it.\\par}\\vspace{6mm}\n\n']
    rep = []
    for k in range(1, 16):
        w = words[str(k)]; s = stills.get(k, {})
        imgs = []
        if s.get('stills'):
            for st in s['stills']:
                src = ST / st['file']; dst = FIG / ('film%d-%s.jpg' % (k, st['file'].split('-')[1].split('.')[0]))
                im = Image.open(src).convert('RGB')
                if im.width > 720: im = im.resize((720, round(im.height * 720 / im.width)), Image.LANCZOS)   # brought down, never up
                im.save(dst, quality=88)   # 720 px across 29 mm: 630 dpi, room to zoom on a phone
                imgs.append((dst.name, '%.0f\\,s' % st['t'], Image.open(dst).size))
        else:
            src = REPO / ('public/images/fig13/films/%d.webp' % k); dst = FIG / ('film%d-poster.jpg' % k)
            Image.open(src).convert('RGB').save(dst, quality=92)
            imgs.append((dst.name, 'poster', Image.open(src).size))
        W, H = imgs[0][2]; wide = W > H
        cell = '29mm' if not wide else '42.6mm'             # night pages, the full width of the page (132 mm)
        dpi = imgs[0][2][0] / (float(cell[:-2]) / 25.4)
        rep.append(dict(film=k, stills=len(imgs), px=imgs[0][2], width_mm=cell, dpi=round(dpi)))
        row = '\\hfill'.join('\\begin{minipage}[t]{%s}\\centering\\includegraphics[width=\\linewidth]{fig/%s}\\\\[-0.3ex]'
                             '{\\labelfont\\tiny\\color{muted}%s}\\end{minipage}' % (cell, f, t.upper()) for f, t, _ in imgs)
        out.append('\\filmentry%s{%d}{%s}{%s}{%s}{%s}\n' % ('wide' if wide else '', k, esc(w['title']), row, esc(w['see']), URL % k))
    (TEX / 'films.tex').write_text(''.join(out), encoding='utf8')
    json.dump(rep, open(TEX / 'films-report.json', 'w'), indent=1)
    print('\n'.join('film %(film)d: %(stills)d stills, %(px)s px at %(width_mm)s = %(dpi)d dpi' % r for r in rep))


if __name__ == '__main__':
    main()
