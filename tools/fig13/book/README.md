# The Fig. 13 story as a typeset book (LuaLaTeX)

Builds the lecture note of https://phyeinusul.com/simulations/momentum-spirographs.html as a book set in Latin Modern (text) and
Latin Modern Math (formulas), from the same chapter files the page is built from (`notes/fig13/readability/chapters/*.md`, via
`tools/fig13/story_build.py`'s chapter list and anchor table). It replaces the Chromium printout of `tools/fig13/pdf/` once Numa
has judged the samples (13 December 2026: samples only; the design and the page arithmetic are in `notes/fig13/book/design.md`).

| File | Does |
|---|---|
| `md2tex.py <dir>` | each chapter to `ch-*.tex` with pandoc; `chapters.tex` with the six parts and Part VII |
| `media.py <spec.json> <dir>` | `media.tex`: the films as stills (4 a film, 8 for Films 13 and 14) and the stations as captures, each with link and QR code |
| `book.tex` | the class (KOMA `scrbook`), fonts, page (17 × 24 cm, or A4 with `\def\bookformat{a4}`), cover, contents |
| `build.sh <dir> <spec> [a4]` | all of the above, three LuaLaTeX passes, then `check_log.py` |
| `check_log.py <log>` | fails on a TeX error, a glyph the font lacks, a line more than 1 pt into the margin, a display shrunk below 0.75 |
| `check_pages.py <pdf> <side-mm>` | renders every page and fails on ink outside the text block or an empty page |
| `samples.py <pdf> <out.pdf> <png-dir>` | cuts the sample pages (cover, contents, chapter 1, (12.12), films and station, register B.6) |
| `sample.json` | the media spec of the samples (Films 13, 14, 15 and the shape station, pictures taken out of the 12 Dec PDF) |
| `upload.py`, `land.yml` | R2 upload through a temporary branch `film-transit-book-*` (copy `land.yml` to `.github/workflows/` there only) |

How a wide formula is kept on the page (`md2tex.py: fit`, `book.tex: \fitmath, \fitalt`): a list joined by `\quad` or `\qquad`
stays on one line when it fits and is stacked one formula per line when it does not (TeX measures it); a sentence set as maths
(12.12) becomes a centred sentence; anything else wider than the line is scaled to the line, and the log names every such display
and its scale. Equation numbers sit outside the box and are never touched.

Container set-up (the cloud container has no TeX): `apt-get update && apt-get install -y --no-install-recommends texlive-luatex
texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended texlive-science lmodern`, about 4 minutes; pandoc 3.1 is
already there. Same lines on the GitHub runner `ubuntu-24.04`.

Known gaps before a full build: the figures that the page inserts into chapters (`story_build.py: FIGS, INSERTS`) and the six items
missing from the old PDF (notes/fig13/pdf-review) are not placed yet; Film 1's title needs an Arabic font (fonts-noto-core, as a
luaotfload fallback); chapter 0's symbol tables are written in plain-text notation (`Q_i`, `t_b`) in the chapter source itself.
