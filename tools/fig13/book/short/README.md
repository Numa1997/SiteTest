# The short Fig. 13 book

A book of about 250 pages (16 × 24 cm) made from the same chapter Markdown as the live Fig. 13 page
(`notes/fig13/readability/chapters/*.md`; since 15 December 2026 including appendix D, "How it was computed on Kaggle", set in the main text after appendix A): every chapter with its whole working (problems, data notes and per-chapter sources stay on the page), six plates each followed by a page that says how to read it,
the fifteen films as stills with codes that play them, the sources at the end. State and decisions:
`notes/fig13/book/short-book.md`.

| File | Does |
|---|---|
| `engine.py` | Hamilton's equations (1.15) of the equal-rod pendulum, fourth-order Runge-Kutta; checked against the butterfly's stored lap (energy 410.3777 J kept, θ₁ to ±156.7°, 24 lower-rod turns) |
| `style.py` | matplotlib in the book's fonts (Latin Modern) and the house colours; vector PDF, rasters at 600 dpi |
| `figs.py <fig-dir> [name ...]` | every figure, chapter emblem, part picture and the cover. Computed from `engine.py`, or the page's stored pictures (`public/images/fig13/`, brought down to 450 dpi at print size, never up), or the page's SVG figures set in Latin Modern |
| `stills.cjs <base-url> <out>` | three stills of each live film, drawn by the film page itself (serve `public/` locally: `python3 -m http.server 8765` in `public/`) |
| `scenes.cjs <base-url> <out>` | still instances of the site's living background scenes: runs `public/scripts/bg-scenes.js` at its designed 630 px width with the canvas at 3 times the pixels (300 dpi at 160 mm), saves each canvas as a transparent PNG |
| `art.py <scenes> <fig-dir> [<maps>]` | the scenes as one ink (wine or rose): foot strips, whole scenes, bands; the plates' pictures from `public/images/fig13/` with their own pixels; the chapter-end ornament (closed orbit 24.42, 0) |
| `short.py <tex-dir>` | the chapters to LaTeX: `SPEC` says which sections go in front, which to the back; `FIGS` places the figures with their captions; writes `report.json` (words per chapter, front, back, web only) |
| `films.py <stills> <tex> <fig>` | Part VII from `stills.json` and `tools/fig13/pdf/films.json`; a recorded film without stills is shown by its poster |
| `short.tex`, `tex/plates.tex`, `tex/reading.tex` (how to read each plate: the colour rules), `tex/front.tex`, `tex/backintro.tex`, `tex/colophon.tex` | the design: page, fonts, the foot-scene layer, openers, containers, part pages, the six plates, night film pages, the back |
| `build.sh <work-dir>` | all of the above, then LuaLaTeX three times (`SKIP_FIGS=1` reuses the figures) |
| `check_short.py <pdf>` | from the PDF's text, pictures and drawings: nothing within 6 mm of the paper's edge except full-width grounds (night pages are looked at by eye), and nearly empty pages named |

Needs: `texlive-luatex texlive-latex-extra texlive-science texlive-fonts-recommended lmodern pandoc poppler-utils`,
Python with `numpy matplotlib pillow cairosvg pymupdf`, Node with Playwright for the stills. Build time about 4 min
for the figures, 1 min for the book.
