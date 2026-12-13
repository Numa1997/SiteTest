# The short Fig. 13 book

A book of about 90 pages (16 × 24 cm) made from the same chapter Markdown as the live Fig. 13 page
(`notes/fig13/readability/chapters/*.md`): the story and its pictures in front, the derivations set small at the back,
the fifteen films as stills with codes that play them, the sources at the end. State and decisions:
`notes/fig13/book/short-book.md`.

| File | Does |
|---|---|
| `engine.py` | Hamilton's equations (1.15) of the equal-rod pendulum, fourth-order Runge-Kutta; checked against the butterfly's stored lap (energy 410.3777 J kept, θ₁ to ±156.7°, 24 lower-rod turns) |
| `style.py` | matplotlib in the book's fonts (Latin Modern) and the house colours; vector PDF, rasters at 600 dpi |
| `figs.py <fig-dir> [name ...]` | every figure, chapter emblem, part picture and the cover. Computed from `engine.py`, or the page's stored pictures (`public/images/fig13/`, brought down to 450 dpi at print size, never up), or the page's SVG figures set in Latin Modern |
| `stills.cjs <base-url> <out>` | three stills of each live film, drawn by the film page itself (serve `public/` locally: `python3 -m http.server 8765` in `public/`) |
| `short.py <tex-dir>` | the chapters to LaTeX: `SPEC` says which sections go in front, which to the back; `FIGS` places the figures with their captions; writes `report.json` (words per chapter, front, back, web only) |
| `films.py <stills> <tex> <fig>` | Part VII from `stills.json` and `tools/fig13/pdf/films.json`; a recorded film without stills is shown by its poster |
| `short.tex`, `tex/front.tex`, `tex/backintro.tex`, `tex/colophon.tex` | the design: page, fonts, openers, key-result box, part pages, the back |
| `build.sh <work-dir>` | all of the above, then LuaLaTeX three times (`SKIP_FIGS=1` reuses the figures) |
| `check_short.py <pdf>` | every page as a picture: no ink within 6 mm of the paper's edge (night pages excepted), and nearly empty pages named |

Needs: `texlive-luatex texlive-latex-extra texlive-science texlive-fonts-recommended lmodern pandoc poppler-utils`,
Python with `numpy matplotlib pillow cairosvg pymupdf`, Node with Playwright for the stills. Build time about 4 min
for the figures, 1 min for the book.
