# The Fig. 13 PDF as a small book: design, page arithmetic, samples (13 December 2026)

Thread "Redesign the PDF as a small book". Design and samples only; nothing is built in full until Numa says start. The live page is
untouched. Marks: **Fact** (measured, with the command), **Inference**, **Opinion**.

## 1. How to typeset it

| Option | Main cost | Main risk |
|---|---|---|
| A. Real LaTeX: LuaLaTeX from the chapter Markdown (pandoc), Latin Modern + Latin Modern Math, KOMA book class | a converter (`tools/fig13/book/`, written and working) and a TeX Live install in the container or runner (about 4 min) | two renderers of one story: a chapter feature the converter does not know prints wrongly until the converter learns it |
| B. Print stylesheet on the present Chromium route, Latin Modern web fonts, KaTeX | small: CSS only | Chromium has no line-breaking quality, no float placement and no overflow report; the 34 cut equations came from this route (pdf-review, cause `paper.css:61, :126`) and every fix is by hand |
| C. Paged.js (CSS paged media) on the same HTML | medium | slow and fragile on 240 pages of KaTeX; still no TeX line breaking or maths spacing |

**Pick (Opinion): A.** Mechanism in one line: TeX breaks paragraphs and pages by minimising a badness over the whole paragraph and
*reports* every line that does not fit, so a cut-off becomes a build error instead of something found by eye.
**Strongest case against:** the page and the book can drift; the converter must be run and checked each time the chapters change.

Fact: the whole text (chapters 0-21, appendices A-C) compiles with 0 TeX errors, 0 missing glyphs, 0 lines more than 1 pt into the
margin (`tools/fig13/book/build.sh`, log check `check_log.py`), and `check_pages.py` finds 0 of 240 pages (17 × 24 cm) and 0 of
176 pages (A4) with ink outside the text block. The checks fail on purpose-made overflow (a 150 mm rule and an over-long display in a
test file: both flagged, exit 1).

## 2. How to shrink it without losing a word

Where the 493 pages went (Fact, bookmarks of the 12 Dec PDF): front and films 1-32, page panels and stations 33-63, lecture note
64-440 (377 pages), subpages and derivation 441-493 (53). The review (`notes/fig13/pdf-review/README.md`) measured why: 13.5 pt type
on a 23.3 pt pitch in padded boxes, 1 217 characters a page, and 8-20 stills a film each on new pages.

The book:
- **Page:** 17 × 24 cm (a textbook size), margins 18 mm, text block 134 × 202 mm. Alternative A4, margins 24 mm, block 162 × 251 mm.
- **Type:** 10 pt Latin Modern, 12 pt leading; tables 9 pt, tables of 5 or more columns 8 pt; formulas in Latin Modern Math.
- **Order:** cover, how to read, contents (chapters and sections), Parts I-VI = chapters 0-21 (the six parts of `parts.md`),
  Part VII films and stations, appendices A-C. Chapter numbers, equation numbers and section numbers are those of the page.
- **Films:** 4 stills a film in one row with the time under each, title, running time, the page's sentence, link and QR code: half a
  page. Films A and B (14 and 13) get 8 stills: one page. (Was 8-20 stills, 26 pages.)
- **Stations:** 3 to 5 captures with the page's paragraph and the live link: one page each.
- **Wide formulas:** never cut. A list joined by `\quad` is stacked when it does not fit; a sentence set as maths is set as a sentence;
  anything else is scaled to the line, and the log lists each scale (Fact: 10 displays scaled, smallest 0.76, on 17 × 24; 2, smallest
  0.93, on A4). All 25 numbered equations the review found cut are present with their numbers (Fact: text layer of both builds).

### Page count (arithmetic)

Measured (Fact): sample build = front 8 + Parts I-VI + appendices + 3 films + 1 station = **240** pages at 17 × 24, **176** at A4.

| Add for the full book | 17 × 24 | A4 | Basis |
|---|---|---|---|
| 12 more films at ½ page | +6 | +4 | measured entry height (Inference for A4: 0.7 of it) |
| 4 more stations at 1 page | +4 | +3 | measured |
| figures the page places in chapters (about 14, ⅓ page each) and the 6 items missing from the old PDF (zoom strip, catalogue of 228 drawings as thumbnails, closed details block) | +9 | +6 | Inference |
| **Book without subpages** | **≈ 259** | **≈ 189** | |
| subpages (8 044 words: dashboard 672, hunt 1 839, catch 5 533) at the measured 480 words a page, and the 17-page derivation retypeset (≈ 12) | +29 | +22 | Fact for words, Inference for pages |
| **Book with subpages** | **≈ 288** | **≈ 211** | |

Against 493 now. Below about 190 A4 pages only by cutting words, which is Numa's decision (the review reaches the same bound).

Phone reading (Inference, arithmetic): with the text column zoomed to a 68 mm wide phone screen, 10 pt type shows at
10 × 68/134 = 5.1 pt on the 17 × 24 page and 10 × 68/162 = 4.2 pt on A4, so the smaller page reads about 20 % larger.

**Pick (Opinion): 17 × 24 cm, ≈ 260 pages, subpages as links.** Case against: A4 is about 70 pages shorter.

## 3. Samples (R2, prefix `data/fig13/book/samples-2026-12-13/`)

`fig13-book-samples-17x24.pdf` (29 pages) and `fig13-book-samples-a4.pdf` (23 pages), cut from the two full text builds by
`samples.py`: cover and contents; chapter 1 complete (heavy algebra; (1.15), cut in the old PDF, now stacked in its box); the page of
(12.12), the widest display of the old PDF; Films 13, 14, 15 and the shape station; the register of figures B.6 (6 columns).
`png/NN-*.png`: each 17 × 24 sample page as a picture at 130 dpi, for phones. Contents page numbers are those of the sample build.

## 4. What Numa decides before the full build
1. Page: 17 × 24 cm (≈ 260 pages) or A4 (≈ 190).
2. Subpages and the derivation PDF: typeset as appendices D-F (+ ≈ 29 / 22 pages) or links only.
3. Whether the samples' look is right (Part pages, contents depth, link colour: the dark red #6A0010 of the approved ramp).

## 5. Found while building (for the full build; none changes the live page)
- Chapter 0's symbol tables are written in plain-text notation (`Q_i`, `Γ_Ψ`, `M^{−½}`) in the chapter source; they print as written
  (pdf-review flags the same on the page). Fix is in the chapter text: write each symbol as `$…$`.
- Source comments `% anchor …` outside displays are now dropped by the converter (they leaked into the old PDF, story_build.py:144).
- Film 1's title has Arabic letters: needs an Arabic font as a luaotfload fallback (fonts-noto-core on the runner).
- `/r2/*.pdf` is served as application/octet-stream (`worker/r2.js:117`, no `pdf` entry), so a phone may download the PDF instead of
  showing it; the PNG pages are served as images. Adding `pdf: 'application/pdf'` there is a one-line change to the live worker,
  not made here.

## 6. Skills used
fig13-project-rules, pdf (checks with pymupdf/poppler), phyein-usul-physics-content (house rules for formulas and checks),
verification-before-completion. sympy was not needed: the chapters already hold their formulas as LaTeX. No LaTeX skill exists; one
would have saved about an hour: the container install line (apt-get update first), pandoc-to-LaTeX traps (Unicode Greek and
sub/superscripts in prose drop out of Latin Modern Roman; `%` comments inside displays eat the closing brace; `\tag` needs a
`\label` beside it; texorpdfstring in headings), the fit rules for wide displays, and the two check scripts.
