# Review of the Fig. 13 PDF, page by page (13 December 2026)

The file: R2 `data/fig13/pdf/2026-12-12/fig13-story.pdf`, 493 A4 pages, 29 040 648 bytes (chat copy
`/mnt/project-files/pdf/fig13-story-2026-12-13.pdf`, same file). Read-only review: nothing in the PDF, the page or the build was changed.
Every page was rendered (pdftoppm, 72 and 100 dpi) and looked at as a picture, eight to a sheet, with close-ups where something looked
wrong; the text layer, the bookmarks and a local re-run of the print layout were used to find causes. Every defect is in
[`pages.csv`](pages.csv) (page, block, kind, what, cause key).

## Summary

- **What is cut off.** 36 places lose content: 34 display equations or their numbers are cut at the right edge (pp. 83-353 and the
  hunt subpage), one code block (p. 472), one URL (p. 389). One CSS rule causes almost all of them: on the page every display equation
  sits in a box that scrolls sideways (`public/styles/paper.css:61` and `:126`, `overflow-x: auto; overflow-y: hidden`); on paper
  the part that would scroll is simply not printed. The worst case is (12.12) on p. 244, a whole sentence set as maths of which only
  the first 40 characters print. Nothing runs past the page margins: no ink lies outside the 12 mm side margins on any page (Fact,
  measured on all 493 page images).
- **What is missing.** Six things never reach paper: a closed `<details>` (p. 44), 6 of 7 fractal zoom pictures (p. 52), most of the
  228-drawing catalogue (p. 54), and three empty panels in the subpages (pp. 446, 455, 476).
- **What is broken.** 19 source comments `% anchor …` printed as paragraphs (pp. 183-222, 417); raw notation `Q_i`, `t_b`, `I_s`
  in the symbol tables (pp. 69-78); hex codes split inside the token (p. 294); overprinted rows (pp. 330, 441).
- **Why it is long.** Three things, in this order. (1) The type is big and loose: lecture-note body 13.5 pt with 23.3 pt line pitch
  in a 146 mm column, inside padded boxes, so a full text page holds a median of 1 217 characters (a LaTeX book page at 11 pt holds about
  2 200, Inference below). (2) Pictures and breaks: 26 pages of film stills (8-12 stills a film, every film on a new page), every
  chapter on a new page, figures that do not fit pushed to the next page; together about 39 page-equivalents of white space (Fact,
  measured). (3) The text itself: 550 657 printed characters, of which the lecture note is 427 472 and its data notes and source
  lists about 57 000 (Inference from the measured heights).
- **How small it can get.** Without dropping a word: about **275 A4 pages** at 11 pt (or about 385 A5 pages at 10 pt). With the data
  notes and sources set small in the back: about **260**. With the three subpages and the derivation folded into the chapters that
  already tell the same results: about **240**. Under about 200 A4 pages only if words are cut; that is Numa's call, not a layout
  question. Reasoning, assumptions and the case against are in section 3.

The marks used: **Fact** (measured or read, with the page, file and line or command), **Inference** (reasoned from facts),
**Opinion** (judgement).

## 1. Every cut-off or broken page, grouped by cause

Pages are PDF page numbers (the footer "page n of 493"). Kinds: cut = content lost at an edge; missing = content not printed; raw/broken/overlap = printed wrongly; split/orphan/waste = layout; unreadable = too small to read. Each group ends with the cause and the fix. All entries are Fact (seen on the page image at 72 and 100 dpi; text-layer checks with `pdftotext -layout`), unless the cause says Inference.

### Display equations cut at the right (and a few sliced at the bottom) (36)

| Page | Part | Kind | What |
|---|---|---|---|
| 83 | Ch. 1 | cut | Display "C = 1·1·½ = ½ kg m²" cut at the right after "k" |
| 86 | Ch. 1 | cut | (1.11): words inside the display cut, "the angular momentum of the whole pendulum abo[ut the pin]" |
| 88 | Ch. 1 | cut | (1.15): third member "ṗ₁ = +C sin Δ …" cut at the right (967 px of maths in a 488 px box) |
| 92 | Ch. 1 | cut | (1.19): sentence in the display; number cut to "(" |
| 93 | Ch. 1 | cut | (1.20): same; number cut to "(" |
| 102 | Ch. 2 | cut | K = … /(2(AB − C²)): last member cut, closing bracket missing |
| 112 | Ch. 3 | cut | (3.8): "ιᵢωᵢ² = ΥᵢᵀUΥ[ᵢ]" end and the number cut |
| 125 | Ch. 4 | cut | (4.10): number cut to "(4.1" |
| 152 | Ch. 6 | cut | K = 6/7(3.556)² − … result cut at the right |
| 158 | Ch. 7 | cut | (7.2): "Bp₁ = Cp₂, p₁ = 3/2 p₂ (equal rods; the line of …" text and number cut |
| 162 | Ch. 7 | cut | (7.8): cut at the right after "= 7/12" and its denominators sliced at the bottom (overflow-y: hidden) |
| 189 | Ch. 9 | cut | (9.12): number cut to "(9.1" |
| 203 | Ch. 10 | cut | (10.4): last fraction U₂ = μ/2 and the number cut |
| 205 | Ch. 10 | cut | (10.7): number cut to "(10." |
| 207 | Ch. 10 | tight | (10.11): number touches the fraction |
| 211 | Ch. 10 | cut | (10.13): number cut to "(10" |
| 212 | Ch. 10 | cut | (10.15): number jammed against "(ω in 1/t₀)" and cut |
| 221 | Ch. 11 | cut | (11.4): "q, k whole numbers with no common facto[r]" and number cut |
| 232 | Ch. 12 | cut | (12.2): number cut off entirely |
| 235 | Ch. 12 | cut | (12.6): number cut to "(1" |
| 236 | Ch. 12 | cut | Display "∮p·dθ = ∮L dθ₂ = the area enclosed by the loop in the (θ₂, L)" cut at the right |
| 238 | Ch. 12 | cut | (12.10): number cut to "(12.10" against the text |
| 244 | Ch. 12 | cut | (12.12): a whole sentence set as display maths; only "For each fraction q/k at which the map twists, a small d…" prints (1378 px in a 478 px box). The Poincaré-Birkhoff statement is lost |
| 257 | Ch. 13 | cut | (13.2): number cut to "(" |
| 271 | Ch. 14 | cut | (14.5): weight vector "w = (1, 1, 0.05, 0.0[5])" and number cut |
| 274 | Ch. 14 | cut | (14.8): number cut to "(14.8" |
| 275 | Ch. 14 | cut | Step-4 display "(Φₙδzₙ + bₙτₙ…" cut at the right (bracket and Π factor missing) |
| 305 | Ch. 16 | cut | (16.3a): number cut to "(16.3" |
| 308 | Ch. 16 | cut | (16.7) and the K_min display: right ends and the number cut |
| 310 | Ch. 16 | tight | (16.10): number touches the maths |
| 321 | Ch. 17 | cut | V(θ) display "0 ≤ V ≤ 2U₁ + 2U₂ =" cut; heading "17.2 The breathing ellipse…" orphaned at the foot |
| 348 | Ch. 18 | cut | "χ = 60°, 120°, 240°, 300° (that is ±χs and 180° ± χs" closing and number cut |
| 352 | Ch. 18 | cut | (18.4): number cut |
| 353 | Ch. 18 | cut | (18.5): number cut to "(18.5" |
| 450 | Hunt | cut | Hunt note (1): number cut to "(1" |
| 451 | Hunt | cut | Hunt note (2): "q, k whole numbers with no common factor. (" number cut |

**Cause and fix.** public/styles/paper.css:61 gives .katex-display overflow-x:auto and overflow-y:hidden; paper.css:126 gives .eq-rows__math overflow-x:auto, overflow-y:hidden. On screen the reader scrolls; on paper the overflow is simply not drawn. book.cjs CSS (tools/fig13/pdf/book.cjs:21-70) does not override either. Fix: in the print CSS set overflow:visible on both and let a too-wide display break (KaTeX \begin{aligned}/multline) or scale it; and move sentences out of display maths (12.12, 11.4, 1.19, 1.20).

### Rows of one display overprint (1)

| Page | Part | Kind | What |
|---|---|---|---|
| 330 | Ch. 17 | overlap | (17.11): the two rows of the display overprint (denominators of row 1 run into numerators of row 2) |

**Cause and fix.** paper.css:128 .eq-rows__row line-height 2.1: stacked fractions in two rows of one display are taller than the line. Fix: line-height normal plus a row gap, or one KaTeX aligned block.

### Code cut at the right (1)

| Page | Part | Kind | What |
|---|---|---|---|
| 472 | Catch | cut | Controller pseudo-code: lines cut at the right ("until the reade[r]", "-> wait when /E", "catch w…") |

**Cause and fix.** butterfly-catch.html:220 <pre style="… overflow-x:auto">: long code lines are cut in print. Fix: white-space: pre-wrap in print.

### A URL cut at the box edge (1)

| Page | Part | Kind | What |
|---|---|---|---|
| 389 | Ch. 21 | cut | URL "https://folk.ntnu.no/…/papers/031[2.pdf]" cut at the box edge |

**Cause and fix.** Long URLs in sources are not allowed to break; in tables they break at every letter (book.cjs:60). Fix: break URLs only after / and ., or print them as short DOI/arXiv ids.

### Closed details box (1)

| Page | Part | Kind | What |
|---|---|---|---|
| 44 | Act II | missing | <details> "The transformation, exactly" printed closed: its content is not in the PDF |

**Cause and fix.** momentum-spirographs.html:664 <details class="story__more"> is closed in print. Fix: open every <details> before printing (book.cjs evaluate step).

### Only one picture of a series printed (1)

| Page | Part | Kind | What |
|---|---|---|---|
| 52 | Act IV | missing | Fractal zoom shows "Picture 1 of 7" only: 6 of the 7 zoom pictures are not printed |

**Cause and fix.** scripts/fig13-families.js:110 shows one zoom picture at a time ("Picture k of 7"); the print shows the current one. Fix: print all 7 as a strip.

### Catalogue clipped to its scroll box (1)

| Page | Part | Kind | What |
|---|---|---|---|
| 54 | Act V | missing | Catalogue shows only the first rows of its 228 closed drawings; the side panel wraps one word a line; select "by energy" and button "half speed" printed |

**Cause and fix.** momentum-spirographs.html:233 .cat__grid {max-height: 720px; overflow-y: auto}: the grid of 228 drawings is clipped to 720 px in print (local print layout: 560 of 6107 px shown). Fix: a print table of all 228 drawings (thumbnails in a dense grid) or a stated selection.

### Empty panels in the subpages (3)

| Page | Part | Kind | What |
|---|---|---|---|
| 446 | Dashboard | missing | Empty beige panel filling 75 % of the page |
| 455 | Hunt | missing | Empty beige panel, 30 % of the page |
| 476 | Catch | missing | Empty beige panel, 35 % of the page |

**Cause and fix.** Inference: an element at the end of each subpage that holds nothing on paper (probably the paper__toc side column, which capture.cjs:154 does not hide, or a canvas box left at its screen height). Check: print the subpage with .paper__toc hidden.

### Source comments printed (1)

| Page | Part | Kind | What |
|---|---|---|---|
| 183 | Ch. 9 | raw | Source comment "% anchor 9:epsilon" printed as a paragraph; 19 such lines on pp. 183, 186-189, 192, 203-204, 207-209, 211, 220-222, 417 |

**Cause and fix.** The chapters write "% anchor N:key" on its own line after the closing $$ (e.g. notes/fig13/readability/chapters/09-gravity-off.md:107). tools/fig13/story_build.py:144 strips anchors only inside maths, so the line reaches the page as a paragraph (momentum-spirographs.html:2997, 3009, 3060 …). Fix: strip the comment line in story_build.py, or move the anchors inside $$.

### Raw notation in the symbol tables (1)

| Page | Part | Kind | What |
|---|---|---|---|
| 69 | Ch. 0 | raw | Symbol tables pp. 69-78 print plain-text notation: Q_i, ∂r_P/∂θ_i, t_b, I_s, χ_s, Γ_n, b_n … (not KaTeX) |

**Cause and fix.** Chapter 0 symbol tables are plain Markdown text, not $…$: story_build.py passes "Q_i" etc. through as text. Fix: wrap the symbol cells in $…$.

### Words broken inside the token (1)

| Page | Part | Kind | What |
|---|---|---|---|
| 294 | Ch. 15 | broken | Colour-stop table: hex codes broken inside the token ("#6a0/010", "#d0/102/0", "#ff6/b5e") |

**Cause and fix.** book.cjs:60 .paper td a, .paper td code {word-break: break-all}: breaks hex codes, file names and URLs at any letter.

### The closing page (1)

| Page | Part | Kind | What |
|---|---|---|---|
| 441 | Closing | overlap | The three older-film-page links under the captures overprint each other; part set in IBM Plex Sans, not the note's serif |

**Cause and fix.** book.cjs:224 closing(): grid captions are links with no wrapping; .pdf-part uses IBM Plex Sans (book.cjs:40).

### Film stills: too many, too small, split (7)

| Page | Part | Kind | What |
|---|---|---|---|
| 8 | Films 1-15 | unreadable | On-screen text inside the stills is about 1 mm high (4 portrait stills a row, 43 mm wide each); captions 7.5 pt mono |
| 9 | Film 1 | split | Third row of stills spills to its own page, 71 % blank (same on 11, 13, 16, 18, 23, 25) |
| 30 | Film 14 | broken | Still at 1:26 is a black frame (probably a fade in the film; pick another time) |
| 61 | Stations | unreadable | Station captures: text inside them about 1 mm high |
| 377 | Ch. 20 | split | Eye-live station: 5 captures split 2 + 3 over pp. 377-378 (p. 378 60 % blank); captures unreadable |
| 380 | Ch. 20 | split | Figure 20.4 stills split over pp. 380-381; caption 7.9 pt |
| 457 | Catch | unreadable | Station photo: its labels about 1 mm high |

**Cause and fix.** book.cjs:74 and :138 put portrait stills 4 to a row (about 43 mm wide), 8-12 stills a film; .pdf-film + .pdf-film {break-before: page} (book.cjs:37) starts every film on a new page, so the third row spills alone. Fix: one row of 4-6 stills a film, several films a page, no forced break.

### Films printed twice (2)

| Page | Part | Kind | What |
|---|---|---|---|
| 295 | Ch. 15 | dup | Film 14 shown again as 12 stills (pp. 296-297) after pp. 30-31; p. 295 45 % blank; caption 7.9 pt |
| 337 | Ch. 17 | dup | Film 13 shown again as 12 stills (pp. 337-338) after pp. 28-29 |

**Cause and fix.** The lecture note embeds the same recordings (stills.json) that the film entries already show.

### Near-empty heading pages of the films part (2)

| Page | Part | Kind | What |
|---|---|---|---|
| 6 | Films panel | waste | Films-panel heading box alone on the page, 73 % blank |
| 7 | Films | waste | "The fifteen films" introduction alone, 84 % blank |

**Cause and fix.** .pdf-films-head, .pdf-part {break-before: page} (book.cjs:38) plus the films panel box: two near-empty pages.

### Figures pushed to the next page, leaving blank space; captions split from figures (9)

| Page | Part | Kind | What |
|---|---|---|---|
| 35 | Act I | split | Lower two thirds blank: the twin-test figure is pushed to p. 36, its caption ends on p. 37 (figure split from caption) |
| 49 | Act IV | waste | Lower half blank: the lobes figure is pushed to p. 50; its caption ends on p. 51 with "Tap the picture to pin" |
| 53 | Act V | waste | Lower half blank before the catalogue |
| 56 | Act VI | waste | Two lines, then a blank page (96 % blank): the box "The shape" is pushed to p. 57 and still splits onto p. 58 (85 % blank) |
| 213 | Ch. 10 | waste | Figure 10.1 then 60 % blank; Figure 10.2 stills on p. 214, its caption on p. 215 in 7.9 pt |
| 379 | Ch. 20 | waste | Figure 20.3 alone, 55 % blank |
| 442 | Dashboard | waste | Title, then 70 % blank (the dark dashboard picture goes to p. 443) |
| 447 | Hunt | split | Garden of 14 orbits split over pp. 447-448; heading "The bench" orphaned at the foot of p. 448 |
| 456 | Catch | waste | Title, then 70 % blank (the station photo goes to p. 457) |

**Cause and fix.** .pfig, figure {break-inside: avoid} (book.cjs:56) moves a figure taller than the rest of the page to the next page and leaves the gap blank; captions sit outside the figure box in the Acts, so they split from it. Fix: float figures to the top of the next page (or scale them to fit), keep caption inside figure.

### Boxes broken mid-sentence (1)

| Page | Part | Kind | What |
|---|---|---|---|
| 43 | Act II | split | Spin-and-fold box crosses the page break mid-sentence ("with I_s =" … continues on p. 44); maths in the caption is plain text |

**Cause and fix.** Dark .story__plate boxes are allowed to break; the break falls mid-sentence. Acceptable in a book only with a "continued" mark; better: keep caption boxes whole.

### Headings and kickers alone at the page foot (5)

| Page | Part | Kind | What |
|---|---|---|---|
| 33 | Act I | orphan | Kicker "ACT I · WHAT THE MAP IS" alone at the page foot, its heading on p. 34 |
| 45 | Act III | orphan | Kicker "ACT III · WHY 60°" alone at the page foot |
| 60 | Stations | orphan | Station kicker "captured … in 5 states" at the page foot, captures on p. 61 |
| 266 | Ch. 14 | orphan | Heading "14.2 The motor in the equations" and an empty box top alone at the page foot |
| 415 | App. B | orphan | Run-in heading "The films panel" alone at the page foot |

**Cause and fix.** Kickers (.pdf-k, act kickers) and some h4 are not kept with what follows; book.cjs:67 keeps h2-h4 with the next block but not the kicker or the fold box top. Fix: break-after: avoid on kickers and wrap kicker + heading + first paragraph in one unbreakable block.

### Every chapter on a new page (2)

| Page | Part | Kind | What |
|---|---|---|---|
| 64 | Note | orphan | Lecture-note title at the page foot; p. 65 holds only the abstract (57 % blank) because every chapter starts a new page |
| 392 | Ch. 21 | waste | One line of sources on the page, 92 % blank |

**Cause and fix.** section.psec {break-before: page} (book.cjs:68): every chapter and appendix starts a new page, so each chapter tail (often 1-10 lines of sources) leaves most of a page blank: pp. 79, 97, 107, 155, 166, 265, 320, 344, 359, 384, 392, 407, 424 are 65-92 % blank.

### Tables that waste pages (2)

| Page | Part | Kind | What |
|---|---|---|---|
| 417 | App. B | waste | Register B.6: 6 pages (417-422) for 29 rows; cells 2-4 words a line |
| 425 | App. C | waste | Sources table C: 16 pages (425-440) for 33 entries; every page 25-50 % blank because rows may not break; URLs broken every few characters ("htt/p://www.scholarpedi/a.org") |

**Cause and fix.** .ptab tbody tr {break-inside: avoid} (book.cjs:61) with tall rows (a source entry is 10-30 lines in a 4-column table 150 mm wide) leaves up to half a page blank per page. Fix: sources as a bibliography (hanging-indent list), the register as a compact list.

### Contents (1)

| Page | Part | Kind | What |
|---|---|---|---|
| 3 | Contents | waste | Contents run 9 lines onto a second page; 83 % of the page blank |

**Cause and fix.** #pdf-toc li line-height 1.32 at 12.5 px (book.cjs:49) with 65 entries: a 9-line overflow.

### On-screen controls printed (2)

| Page | Part | Kind | What |
|---|---|---|---|
| 5 | Sheet | print-ui | Sheet printed with its on-screen buttons (Pause, Restart, Zoom, Whole, Energy, Rods) and chips |
| 36 | Act I | print-ui | Printed instructions "Tap the graph to pin an energy" and a slider track |

**Cause and fix.** Interactive controls and touch instructions are not hidden: book.cjs hides only main/article buttons without an image (book.cjs:165); chips, selects, sliders and "Tap/Press" sentences remain.

### Diagram too small (1)

| Page | Part | Kind | What |
|---|---|---|---|
| 416 | App. B | unreadable | Figure B.1 (phases of the catch program): labels 6.8 pt in a 60 mm wide diagram |

**Cause and fix.** SVG diagram drawn for a 700 px screen, printed at 60 mm width.

### The derivation PDF (1)

| Page | Part | Kind | What |
|---|---|---|---|
| 477 | Derivation | unreadable | Derivation PDF (pp. 477-493) set at 8.1 pt with 12.2 pt leading: half the size of the rest; pp. 489, 492 half blank |

**Cause and fix.** The derivation is an existing PDF (simulations/fig13/straightening-derivation.pdf) appended as it is (assemble.py:17); it was typeset at 8.1 pt.

## 2. Page budget

Fact: pages from the bookmarks (pypdf outline), characters = non-space characters of `pdftotext -layout` per page (footer removed), blank = sum over the pages of the unused height (1 − distance from first to last inked row ÷ text height), measured on the 72 dpi page images. Pictures = image objects on the pages (pdfplumber).

| Block | Pages | Count | Blank (page-equivalents) | Characters |
|---|---|---|---|---|
| Cover  contents | 1-3 | 3 | 1.5 | 2 792 |
| Start  sheet  films panel | 4-6 | 3 | 1.3 | 1 724 |
| 15 films as stills | 7-32 | 26 | 9.5 | 6 457 |
| Acts I-VI above the note | 33-59 | 27 | 6.0 | 28 619 |
| Stations (4 in place) | 60-63 | 4 | 0.1 | 3 673 |
| Note title  abstract | 64-65 | 2 | 0.6 | 1 886 |
| Chapter 0 | 66-79 | 14 | 0.3 | 13 095 |
| Chapter 1 | 80-97 | 18 | 0.7 | 19 726 |
| Chapter 2 | 98-107 | 10 | 0.7 | 11 434 |
| Chapter 3 | 108-117 | 10 | 0.1 | 11 684 |
| Chapter 4 | 118-131 | 14 | 0.1 | 17 784 |
| Chapter 5 | 132-145 | 14 | 0.2 | 17 950 |
| Chapter 6 | 146-155 | 10 | 0.9 | 11 386 |
| Chapter 7 | 156-166 | 11 | 0.9 | 10 697 |
| Chapter 8 | 167-179 | 13 | 0.3 | 13 767 |
| Chapter 9 | 180-200 | 21 | 0.3 | 24 997 |
| Chapter 10 | 201-218 | 18 | 0.0 | 19 421 |
| Chapter 11 | 219-229 | 11 | 0.1 | 13 773 |
| Chapter 12 | 230-249 | 20 | 0.1 | 26 785 |
| Chapter 13 | 250-265 | 16 | 0.9 | 20 312 |
| Chapter 14 | 266-286 | 21 | 0.1 | 27 757 |
| Chapter 15 | 287-302 | 16 | 0.4 | 17 584 |
| Chapter 16 | 303-320 | 18 | 0.9 | 20 485 |
| Chapter 17 | 321-344 | 24 | 0.8 | 27 014 |
| Chapter 18 | 345-359 | 15 | 0.7 | 18 653 |
| Chapter 19 | 360-369 | 10 | 0.8 | 11 486 |
| Chapter 20 | 370-384 | 15 | 0.7 | 13 914 |
| Chapter 21 | 385-392 | 8 | 0.9 | 8 310 |
| Chapter A | 393-407 | 15 | 0.8 | 18 227 |
| Chapter B | 408-424 | 17 | 0.8 | 16 580 |
| Chapter C | 425-440 | 16 | 0.5 | 12 765 |
| Closing part | 441-441 | 1 | 0.3 | 1 012 |
| Subpage: dashboard | 442-446 | 5 | 1.6 | 3 412 |
| Subpage: hunt | 447-455 | 9 | 0.6 | 8 864 |
| Subpage: catch | 456-476 | 21 | 1.3 | 24 291 |
| Derivation PDF | 477-493 | 17 | 3.4 | 42 341 |
| **All** | 1-493 | **493** | **39.2** | **550 657** |

Grouped (Fact, from the table): front matter 6 pages; films as stills 26; the six Acts above the note 27; stations 4 (the fifth,
eye-live, sits in chapter 20); lecture note 377 (chapters 0-21: 309, appendices A-C: 48, title and abstract 2); closing page 1;
subpages 35 (dashboard 5, hunt 9, catch 21); derivation 17.

Note the bookmark order is wrong in one place (Fact, pypdf outline): "Inside Fig. 13" (p. 62) is listed before "Interactive
stations" (p. 60), and the eye-live station bookmark jumps to p. 377 inside chapter 20.

### Where the pages go

1. **Big, loose type in a narrow box.** Fact (pdfplumber on pp. 100 and 478): the lecture-note body is LM Roman 10 at 13.5 pt with a
   23.3 pt line pitch (1.73), text from x = 91 to 506 pt, a 146 mm column; every subsection sits in a bordered, padded box, every
   display in a shaded box with 14 px padding. A full text page of the note holds a median of 1 217 non-space characters (342 pages
   measured). Inference: at 11 pt with 1.24 line pitch the same column holds about 1.8 times as much.
2. **The films part (26 pages for 15 films).** Fact: 184 image objects; each film starts a new page (`book.cjs:37`) and has 8-12
   portrait stills, 4 a row, so 7 films spill a single row onto a page of their own that is 70 % blank (pp. 9, 11, 13, 16, 18, 23, 25).
   Inference: one row of 4-6 stills with a 4-line text per film fits 3 films a page: 5-6 pages.
3. **Films shown twice.** Fact: Film 14 (pp. 30-31 and 296-297), Film 13 (pp. 28-29 and 337-338), Figure 20.4 (eye film, pp. 380-381)
   and Figure 10.2 (pp. 214) repeat recordings at 12 stills each. Inference: about 5 pages.
4. **A new page for every chapter and appendix** (`book.cjs:68`). Fact: chapter tails pp. 79, 97, 107, 155, 166, 265, 320, 344, 359,
   384, 392, 407, 424 are 65-92 % blank; about 8 page-equivalents in all.
5. **Figures pushed whole to the next page** (`book.cjs:56`, `break-inside: avoid` on figures taller than what is left): pp. 35, 49,
   53, 56-58, 213, 379, 442, 456 are 45-96 % blank. About 6 page-equivalents.
6. **Tables that cannot break inside a row** (`book.cjs:61`): sources table C 16 pages for 33 entries, register B.6 6 pages for 29
   rows. Inference: as a bibliography list and a compact register, 5-6 pages together; saves about 15.
7. **Data notes and source lists.** Fact (local print layout of the note, `measure2.cjs` below): of 331.7 pages of note content,
   "Data and checks" sections take 33.4, "Sources used" 11.0, "Problems" 13.0, "Key result" boxes 2.1. These are file paths, line
   numbers and run names, set at full body size.
8. **Parallel texts.** The three subpages (35 pages) and the derivation (17 pages) tell results the chapters also tell (dashboard:
   chapter 13 and appendix B; hunt: chapters 11-12; catch: chapter 14; derivation: chapters 1, 6-9). Fact: they share few words with
   the note (6-word sequences also in the note: dashboard 6 %, hunt 9 %, catch 18 %, derivation 6 %); Inference: the overlap is of
   topic and results, not of text, so folding them in means editing, not deleting.

## 3. How small the book can get without losing the story

**Assumptions** (each one would change the number if false):

- A1. The text stays as it is: 550 657 non-space characters (Fact, above).
- A2. A well-set page holds about 2 200 non-space characters of this mathematical text at A4, 11 pt Computer Modern, 13.6 pt leading,
  150 × 235 mm text block; about 1 570 at A5, 10 pt, 12 pt leading, 110 × 175 mm. Inference: raw capacity (characters per line × lines
  × 0.83 non-space share) times 0.65, the share the current note actually fills on its full text pages (1 217 of about 1 860); 0.65
  allows for displays, headings and paragraph breaks.
- A3. Pictures kept at a readable size, packed: films 1/3 page each (one row of stills), stations 1/3 page, figures as now but
  without blank gaps; about 25.5 A4 pages of pictures in all.
- A4. Data notes and sources (about 57 000 characters) set in a back section at 8.5 pt, two columns, about 5 000 characters a page.

| Version | A4, 11 pt | A5, 10 pt |
|---|---|---|
| Every word kept, typeset properly, pictures packed, no duplicate stills | about 275 | about 385 |
| … and data notes and source lists in small type at the back (A4) | about 260 | about 365 |
| … and subpages and derivation folded into their chapters (half their words kept) | about 240 | about 340 |
| Now | 493 | — |

**Mechanism in one line.** Page count = characters ÷ characters per page + pictures; typesetting raises the characters per page by
about 1.8 and packing the pictures removes about 50 pages, but the characters themselves (about 250 A4 pages' worth) stay.

**Opinion.** The biggest single lever is typography (A2), the second the films part and the tables; layout alone gets the book to a
little over half its length. A "small book" of 120-150 pages is possible only by cutting words: for example the data notes left on the
web with one link per chapter (about 26 A4 pages), and the subpages and derivation not reprinted (about 36). That is an editorial
decision for Numa.

**The case against.** A2 may be pessimistic: if the rebuild sets displays without boxes and the 0.65 fill rises to 0.75, every
number above falls by about 13 % (A4: 240, 225, 210).

**How to check A2 in ten minutes.** Typeset one chapter (chapter 6: 11 386 characters, 10 pages now) in the new design and count its
pages: the estimate says 5.2 A4 pages at 11 pt.

## 4. Typography seen on the pages (for the redesign; Fact unless marked)

- Seven type families in one book (pdfplumber font names): LM Roman (note), IBM Plex Sans (cover, films, Acts, closing, subpages),
  Instrument Serif (headings), IBM Plex Mono (kickers, captions), DejaVu Sans Mono (code in the note: the browser's fallback, so IBM
  Plex Mono did not load for code; pp. 213, 297, 416), KaTeX fonts (subpages), Helvetica (the footer, `assemble.py`).
- Sizes: body 13.5 pt (note), 12 pt (Acts, subpages), 8.1 pt (derivation); captions 7.9-8.2 pt; still captions 7.5 pt mono; Figure B.1
  labels 6.8 pt; the footer 7.5 pt.
- Every subsection is a bordered beige card with a dark-red rule; every display a shaded box with a red left rule: on paper these
  frames cost width and add visual noise (Opinion).
- Interactive text survives in print: "Tap the graph to pin an energy" (p. 36), "Press 'Spin and fold'" (p. 43), "Tap the picture to
  pin" (p. 51), buttons and selects (pp. 5, 54).

## 5. Method, and how to repeat it

All in a scratch folder; nothing here needs the network.

```
pdftoppm -r 72  -png fig13-story.pdf p72/p      # 493 page pictures (14 s on 4 cores)
pdftoppm -r 100 -png fig13-story.pdf p100/p
pdftotext -f N -l N -layout fig13-story.pdf txt-N.txt
```

- Margin test: dark pixels (grey < 235) in the outer 32 px of each 72 dpi page, and text-layer characters outside the page box: none
  on any page.
- Clipped glyphs: each text-layer character checked against the 100 dpi picture (is anything drawn there?): only 12 stray combining
  marks; a glyph clipped by `overflow` is dropped from the text layer altogether, so cut equation numbers were found as lines ending in
  "(", "(n", "(n." and by the 18 of 185 `\tag` numbers that never appear at a line end, then confirmed on the page images.
- Causes: the page served locally (`python3 -m http.server` in `public/`), the CSS of `book.cjs` added, print media emulated at the
  printed column width (703 px), every element with `scrollWidth > clientWidth` or `scrollHeight > clientHeight` and overflow not
  visible listed: 31 `.eq-rows__math` (3 too wide, 28 sliced 3-8 px at the bottom), the catalogue grid (560 of 6 107 px shown), one
  fold box in chapter 21. `measure2.cjs` measured each chapter's height per section kind (data, sources, problems, text). Pictures from
  R2 do not load locally, so those heights are for text and SVG only.
- Every page was looked at, eight to a sheet (62 sheets), with close-ups at 100 dpi of pp. 43-44, 72, 112, 162, 330.

## 6. Not checked

- Links: not clicked (the build's check.py reported 1 858 internal links fine).
- Whether each still shows the right moment of its film.
- The empty panels on pp. 446, 455, 476: the element is inferred, not identified.
- Whether the equations that print whole are mathematically right (that was the derivation-check thread).
