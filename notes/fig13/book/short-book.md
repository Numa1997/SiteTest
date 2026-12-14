# The short Fig. 13 book: state (thread "Design the Fig. 13 book beautifully", 13 Dec 2026)

Reread this first after a compaction (CLAUDE.md rule).

## Aim
One short, designed book of the Fig. 13 story as one PDF: story and pictures in front, derivations small at the back,
films as stills plus a code that plays them, readable on a phone. Numa's decisions (via the coordinator, 13 Dec): short
(not 190-260 pages; read as 60-90), one alive look combining scientific typesetting with the site's own designs, more air
around equations, rasters at least 300 dpi at final size and never upscaled, any 3-D picture states its third axis, scale v2
for parting-time colours, website untouched, bachelor level, metric units, no computer code in the book.

## What exists (13 Dec, evening)
- Code: `tools/fig13/book/short/` (README there). Build: `build.sh <work-dir>` after `stills.cjs` has drawn the film stills.
- PDF: 91 pages, 16 × 24 cm, 16 MB. Copy for chat: `/mnt/project-files/pdf/fig13-short-book-2026-12-13.pdf`.
  R2: see the end of this file.
- Checks (Fact, commands in the README): 0 TeX errors; 0 overfull lines; 0 equations shrunk to fit; `check_short.py`:
  0 pages with ink within 6 mm of the paper's edge, 0 nearly empty pages; `pdfimages -list`: every raster 458 dpi or more
  at its printed size (stored maps 458-1026 dpi, film stills 830 dpi, posters 625 dpi). Every page looked at as an image.

## Design (Opinion, mine; Numa delegated it)
- Page 16 × 24 cm, warm paper (#FBF8F3), text block 104 mm with a 27 mm margin column (notes, film codes) into which wide
  figures extend; a phone shows a whole page at a readable size.
- Latin Modern Roman 10 pt and Latin Modern Math; titles in Latin Modern Roman Dunhill; labels in Latin Modern Mono Prop
  Light, letter-spaced, in wine; house colours ink #1C1518 and wine #7A1F2B; the films' night #140D10, rose, gold.
- Display skips 13 pt (8 pt short), `\jot` 6 pt: more air than the sample page Numa found too dense.
- Chapter opener: a night band with the rose chapter number, the title, the part as a gold kicker and an emblem computed
  from the model (tip paths, ellipses, the valley curve...). Part openers: whole night pages with a tip path computed for that part.
- Key result of each chapter in a box with a wine rule. Cover: one lap of the butterfly computed from p_B, coloured by tip speed.
- Figures: computed for the book from Hamilton's equations (`engine.py`), or the page's stored pictures, or the page's SVGs;
  each caption says which.

## What moved where
Front: each chapter's opening, its picture section (plus 1.2, 2.2, 2.3 and the abstract) and its key result: 7 717 words.
Back: 19 derivation sections (table below), set 8.6 pt full width: 7 533 words; sources whole (2 246 words).
Fact (`report.json`): the book carries 17 496 of the chapters' 84 776 words (21 %); the rest stays on the page, which every
chapter opener links. This is the price of "short" and the largest choice in the book (Opinion). Appendix B (the page's
register of code and figures) is web only. Old pages: a full-text build of all chapters at 17 × 24 cm without figures or films
(`tools/fig13/book/`, 13 Dec) = 235 pages.

| Ch. | Title | Old pages (full text, 17 × 24) | New: front | New: back | Front holds | Back holds | Web page only |
|---|---|---|---|---|---|---|---|
| 0 | What you are looking at | 9 | 2 | 1 | opening, Abstract, 0.1, 0.2, key result | 0.4 | 0.3, 0.5 |
| 1 | The machine | 11 | 3 | 5 | opening, 1.1, 1.2, key result | 1.4, 1.5, 1.7, 1.9, 1.11 | 1.3, 1.6, 1.8, 1.10, 1.12 |
| 2 | The strike and the sheet of strikes | 6 | 4 | 1 | opening, 2.1, 2.2, 2.3, key result | 2.5 | 2.4, 2.6, 2.7, 2.8, 2.9 |
| 3 | Small swings | 7 | 2 | 1 | opening, 3.1, key result | 3.3 | 3.2, 3.4, 3.5, 3.6 |
| 4 | Phase space in one chapter | 10 | 2 | 0 | opening, 4.1, key result | none | 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8 |
| 5 | How to tell order from chaos: twins | 9 | 2 | 2 | opening, 5.1, key result | 5.5 | 5.2, 5.3, 5.4, 5.6, 5.7, 5.8, 5.9 |
| 6 | The eye: pupil and iris | 6 | 2 | 1 | opening, 6.1, key result | 6.3 | 6.2, 6.4, 6.5 |
| 7 | Why the eye leans | 7 | 2 | 1 | opening, 7.1, key result | 7.3 | 7.2, 7.4, 7.5, 7.6, 7.7, 7.8 |
| 8 | Spin and fold: the eye straightened | 9 | 2 | 1 | opening, 8.1, key result | 8.3, 8.6 | 8.2, 8.4, 8.5, 8.7, 8.8, 8.9, 8.10, 8.11, 8.12 |
| 9 | Gravity off: the streaks at 60° | 12 | 2 | 3 | opening, 9.1, key result | 9.4, 9.6 | 9.2, 9.3, 9.5, 9.7, 9.8, 9.9 |
| 10 | Other rods: two numbers, not five | 10 | 2 | 1 | opening, 10.1, key result | 10.3 | 10.2, 10.4, 10.5, 10.6, 10.7, 10.8, 10.9, 10.10, 10.11 |
| 11 | What the tip draws | 8 | 1 | 1 | opening, 11.1, key result | 11.2 | 11.3, 11.4, 11.5, 11.6 |
| 12 | Closed orbits and their stability | 12 | 2 | 0 | opening, 12.1, key result | none | 12.2, 12.3, 12.4, 12.5, 12.6, 12.7, 12.8 |
| 13 | The butterfly | 9 | 2 | 0 | opening, 13.1, key result | none | 13.2, 13.3, 13.4, 13.5, 13.6, 13.7 |
| 14 | Catching the butterfly | 14 | 2 | 0 | opening, 14.1, key result | none | 14.2, 14.3, 14.4, 14.5, 14.6, 14.7, 14.8, 14.9 |
| 15 | The parting time as a map | 8 | 2 | 0 | opening, 15.1, key result | none | 15.2, 15.3, 15.4, 15.5, 15.6, 15.7, Problems, Data and checks, Sources used |
| 16 | Where the strikes sit among all motions | 11 | 2 | 0 | opening, 16.1, key result | none | 16.2, 16.3, 16.4, 16.5, 16.6, 16.7, 16.8, 16.9, Problems, Data and checks, Sources used |
| 17 | Why calm motions stay calm | 14 | 2 | 3 | opening, 17.1, key result | 17.2 | 17.3, 17.4, 17.5, 17.6, 17.7, Problems, Data and checks, Sources used |
| 18 | High energy: the four trunks | 9 | 2 | 2 | opening, 18.1, key result | 18.3 | 18.2, 18.4 |
| 19 | Into a border: a fractal that looks straight | 6 | 2 | 0 | opening, 19.1, key result | none | 19.2, 19.3, 19.4, 19.5, 19.6, 19.7 |
| 20 | The disc map watched for an hour | 7 | 1 | 0 | opening, 20.1, key result | none | 20.2, 20.3, 20.4, 20.5, 20.6 |
| 21 | Limits and open questions | 6 | 1 | 0 | opening, 21.1, key result | none | 21.2, 21.3, 21.4, 21.5, 21.6 |
| A | How the page computes | 8 | 1 | 0 | opening, A.1, key result | none | A.2, A.3, A.4, A.5, A.6, A.7, A.8, Problems, Data and checks, Sources used |
| B | Equation to screen | 9 | 0 | 0 | none | none | all (the register of code and figures) |
| C | Sources | 17 | 0 | 4 | none | all, one paragraph per source | none |

New book: front matter 5 pages, Parts I-VI 52 (with 6 part pages), films 6, derivations 22, sources 5, colophon 1 = 91.

## Films
Films 1-13 are live: three stills each at 18 %, 50 % and 82 % of the film, drawn by the film page itself from `public/`
(`stills.cjs`). Films 14 and 15 are recordings in R2, which the container cannot reach (proxy 403). With Numa's yes on the
decision card (13 Dec), a temporary workflow `book-fetch.yml` (run 49164483863, green) downloaded both MP4s from
https://phyeinusul.com/r2/<key> and cut three frames each with ffmpeg at 18/50/82 % (film 14: 68.8, 191.0, 313.2 s of 382 s;
film 15: 97.9, 272.0, 446.1 s of 544 s; 1080 x 1920 scaled to 640 px wide). They were copied into the work directory's
`films/` with entries in `stills.json`; neither the workflow nor the frames are on main. Rebuilt book: 91 pages, 0 ink at the
edge, 0 overfull, lowest raster 458 dpi; PDF 16 503 698 bytes, SHA-256 25f768b4edbb6d88...

## A LaTeX house-style skill should hold
1. The page (16 × 24 cm, margins, margin column), the fonts and their roles, the colour names and values, as one preamble file.
2. The openers, part pages, key-result box, figure macro (text or wide) and caption label style, as macros with examples.
3. The rules: display skips; `\fitmath` for any display; equation numbers kept from the page; figure sources in captions;
   rasters at 300 dpi or more at printed size, brought down and never up; 3-D pictures state axis, unit, up and colour.
4. The checks to run and their pass conditions: TeX log (errors, missing glyphs, overfull), `check_short.py`, `pdfimages -list`,
   a contact sheet of every page looked at by eye.
5. Matplotlib style for figures (`style.py`): Latin Modern via `font_manager`, pdf.fonttype 42, transparent background.

## Art edition (14 Dec 2026)
Numa on the 91-page book (14 Dec, 02:29 Berlin): okay but not beautiful; use our data, our frames, the design templates
(curved lines and straight ones, containers for paragraphs) and a still instance of the site's background simulations.
What changed (text unchanged: 7 717 words in front, same derivations and sources):
- **Living scenes.** `scenes.cjs` runs the site's own `public/scripts/bg-scenes.js` in headless Chromium at its designed
  630 px width with one patch (canvas 3 times the pixels, so 1890 px = 160 mm at 300 dpi) and saves the canvas of motes,
  swerve, shores, powder, harp, mix, seeds, forest, roots, atlas (spin, wind and chip need stored data or longer and are
  not used). `art.py` turns each into one ink (wine on paper, rose on night) and cuts foot strips, whole scenes and bands.
  Every day page carries a scene at its foot (five scenes in turn, mirrored on even pages, opacity 0.5); chapter openers
  carry it stronger; a chapter that ends with more than 105 mm free gives the space to a large scene (powder or motes);
  title page, "How to read", contents, part pages, films and colophon each have their own.
- **Plates.** One night page after each part page (`tex/plates.tex`), full bleed, the site's stored pictures with their own
  pixels: sheet and eye; the eye as struck plus three frames of film 10; spin/fold and the unrolled eye; petals and
  stability colours; the window map on scale v2 plus frames of films 14 and 15; the six zooms into the border. Captions
  carry the numbers of `docs/simulations/fig13-momentum-spirographs.md`. The v2 map and the frames of films 14 and 15 are
  not in git: they come from the work directory (`maps/`, `films/`), fetched from R2 as described under Films.
- **Curves and containers.** Opener band ends in a swing curve with a gold and a wine line; section numbers are filled wine
  badges; the abstract sits in a wine-edged container; key results have a filled tab and a rounded corner; back-section
  pointers are small rounded cards; chapters open with a wine drop capital and close with the closed orbit (24.42, 0)
  between hairlines; the films are on night pages with QR codes on paper cards.
- Pages: front matter 6, Parts I-VI 59 (6 part pages, 6 plates), films 9, derivations 23, sources 5, colophon 1 = 103
  (was 91: 6 plates, 3 film pages, 1 front, 1 chapter page, 1 derivation page more). Reading text is the same.
- Checks (14 Dec): 0 overfull lines, 0 missing glyphs; `pdfimages -list` lowest raster 300 dpi (the scenes; plates 305-511);
  `check_short.py` (now on PDF objects, not pixels): one picture bleeds off the right edge on page 4 on purpose (the powder
  scene), pages 20 and 63 are short chapter ends filled by a scene; every page looked at on contact sheets.
- PDF 30 928 277 bytes, SHA-256 40fe8528ba24f144fe5380d89ce847633a8725bda1cb141c9e0ebbdfcf3ac4d4.

## Full edition with plate readings (14 Dec 2026, morning)
Numa on the art edition (14 Dec, 09:27 Berlin): much better, proud of it; it needs more text and more pages are fine as long
as the complicated steps are thoroughly explained; he saw the coloured pictures (the plates) for the first time and does not
understand what they represent: formalise what the colours are and how they are produced; and an animation of the colours
moving as other parameters change.
- **The whole working is in the chapters** (`short.py`, `FULL = True`): every numbered section at full size in page order;
  only each chapter's Problems, Data and checks and Sources used stay on the web page. 66 679 of the 84 885 chapter words
  (was 7 717 in front + 9 779 small at the back). No back section of derivations any more; sources stay at the end.
  Text block 126 mm (was 104 mm + margin column) so that long equations are not shrunk. The 13 December layout is at 8d887e6.
- **How to read Plate N** (`tex/reading.tex`): a day page after each plate: what a point is, what is measured, the colour rule
  as a formula with the ramp drawn, the script that painted it, what to look for. Rules taken from the painting scripts:
  glow v = clip(ln(1000 d)/ln 1000) on the six-stop ramp of `render_fractal.py`; spin/fold `spin_fold.py`; lobes
  |n1 - n2| on the hues of `fig13-families.js`; stability index s = tr - 2 with the thresholds of `render_stability.py`;
  parting time on scale v2 (15.5).
- **Found while checking (Fact, 14 Dec):** recomputing the family lines (`tools/fig13/families_film/`) and reading (n1, n2)
  on them shows that the long red lines left and right of the eye in `families-petals.webp` are the families n1 = n2
  (1,1), (2,2), (3,3): zero lobes, painted in the red of one lobe. The page's legend does not say so. The painter of that
  picture is not in the repository. The book's caption and reading page say it; the stored picture is not repainted.
- Pages: front 6, Parts I-VI 229 (with 6 part pages, 6 plates, 7 reading pages), films 9, sources 5, colophon 1 = 250.
- Checks: 0 overfull lines, 0 missing glyphs, lowest raster 300 dpi, `check_short.py`: page 4 scene bleeds on purpose,
  pages 21 and 49 are short chapter ends filled by a scene; contact sheets looked at. Known: some long displays are still
  shrunk by `\fitmath` (for example 14.3); working sections carry no figures beyond the book's own.
- PDF 31 679 529 bytes, SHA-256 3273d5618c92b57508a84934367e6c8680a211689a0e818a80b0018607044b8e.
- **Film of the colours** (`tools/fig13/families_film/`): `sweep.py` recomputes the family lines for a changed machine
  (gravity 0 to 9.8 m/s^2 in 48 steps; lower rod's mass 0.25 to 4 kg in 49 steps; 1280 x 720 strikes, first 4 passes, 3 s),
  `paint.py` paints them by lobes with the page's hues. State of the film: see `notes/fig13/families-film/state.md`.

## Open
- (done 13 Dec) R2: PDF and 9 previews in `data/fig13/book/short-2026-12-13/`, read back and checked at the public address (run 49171583242); index `notes/fig13/runs/r2/fig13-short-book.json`.
