# public/scripts/bracket-fit.js

| | |
|---|---|
| File | [public/scripts/bracket-fit.js](../../public/scripts/bracket-fit.js), 289 lines, 20.8 kB (16 December 2026) |
| Loaded by | [sim.js:423](../../public/scripts/sim.js#L423) `loadKatex()`, before KaTeX, on pages whose `<body>` carries `data-bracket-fit` (Fig. 13 and its German and Arabic copies) |
| Defines | `window.BracketFit = { tex, check, labels, fit }` ([bracket-fit.js:288](../../public/scripts/bracket-fit.js#L288)) |
| Scanner | [tools/fig13/bracket_scan.cjs](../../tools/fig13/bracket_scan.cjs) |
| Styles | `.paper .katex.bf-scroll` at the end of [styles/paper.css](../../public/styles/paper.css) |

A bracket must hold what is inside it. On the Fig. 13 page before 16 December 2026 it often did not: a fraction stood taller than
the plain `(` around it, and a long inline formula could break between its `(` and its `)`, leaving the two halves on two lines.
The scanner counted 158 such places at 390 px (79 too tall, 77 split, 2 labels). This file makes the fit systematic: it changes
how the TeX is set before KaTeX sees it, measures what KaTeX drew, and mends what still does not fit.

## 1. Before typesetting: `tex(src, force)` ([bracket-fit.js:43](../../public/scripts/bracket-fit.js#L43))

KaTeX's auto-render is given `preProcess: BracketFit.tex` ([sim.js:418-430](../../public/scripts/sim.js#L418-L430)), so every
formula passes through it on the way to KaTeX. The TeX of the notes is never changed.

- It reads the formula token by token, tracks brace depth, and skips brackets inside `\text{…}`, `\mbox`, `\operatorname` and the like.
- It pairs the plain brackets `( [ \{ \langle | \|` and their partners. A pair already sized (`\left`, `\bigl` …) is left alone; so is
  the `[` of `\sqrt[3]` and of `\\[2pt]`.
- A pair that holds something tall (`\frac`, `\sum`, `\int`, `\sqrt`, a matrix, `cases`, `aligned` …) is written as
  `\left( … \right)`, so KaTeX grows the bracket to its content. With `force`, every pair is.
- Inside a bracket, `\nobreak` follows each relation and operator at the top level, so an inline formula never breaks between a
  bracket and its partner. Breaks outside brackets stay allowed, which keeps long inline formulas wrapping.

## 2. After typesetting: `check(root, fresh)` ([bracket-fit.js:185](../../public/scripts/bracket-fit.js#L185))

For each formula on screen it pairs KaTeX's `.mopen` and `.mclose` boxes and measures **ink**, not boxes: a text box is as tall
as its font whatever the letters, so each piece of text is measured with the canvas (`measureText`, actual ascent and descent)
on its own baseline ([bracket-fit.js:90](../../public/scripts/bracket-fit.js#L90)); fraction bars, rules and drawn delimiters
count with their boxes; accents (a dot or hat over a letter) are skipped, as they sit in the head room in print too. It reports:

| kind | meaning |
|---|---|
| `split` | the two halves of one bracket pair on different lines |
| `tall` | what the pair holds reaches more than 0.15 em above or below the bracket |
| `escape` | the content sticks out sideways |
| `wide` | a display formula wider than its box, or an inline one wider than its block |
| `tag` | the equation number lies over the equation ([bracket-fit.js:135](../../public/scripts/bracket-fit.js#L135)) |

A formula whose KaTeX font has not arrived yet is not measured: it would be measured in a stand-in font. It is left unmarked, the
font is requested, and it is measured once the fonts are in (`out.unready` counts these). With `fresh`, only formulas not yet
measured are looked at, and each one measured gets `data-bf="ok"` or `"mended"`.

`labels(root)` ([bracket-fit.js:203](../../public/scripts/bracket-fit.js#L203)) does the same for words: any element with its own
border or background, up to 120 px tall, whose text leaves its box, is reported as `label`.

## 3. Mending: `fit(root, fresh)` ([bracket-fit.js:246](../../public/scripts/bracket-fit.js#L246))

1. A `tall` or `split` formula is set again from its own TeX (KaTeX keeps it in the annotation) with `tex(src, true)`, every
   bracket sized; it is marked `data-bf="redone"` and never redone twice.
2. A `wide` formula is set smaller, to fit its box, down to 0.7 of the text size; if even that is too wide it scrolls in its own
   space (class `bf-scroll`).
3. An equation over its number is set smaller in steps of 5 % until the number stands clear, down to 0.7.

4. Before all this, `glue()` keeps a full stop, comma, colon or closing bracket that follows an inline formula on the formula's
   line. A browser may break a line after any inline formula (KaTeX draws each piece as an inline block, and no word joiner or
   `nowrap` stops that in Chromium, tested), so the mark is drawn inside the formula's last piece (`span.bf-punct`, in the text
   font) and the text mark stays in the page for screen readers, out of sight (`span.bf-sr`).
   On a right-to-left page (Arabic, since 17 December 2026) the mark stands on the formula's left, outside KaTeX's left-to-right
   drawing, so formula and mark (with the right-to-left mark U+200F that follows an Arabic comma) go together into one unbreakable
   inline box, `span.bf-glue.bf-rtl` (`display: inline-block; white-space: nowrap`, in `paper.css`). Only a formula that fits on
   its line is glued: one that fits at 90 % of its size or more is glued and then set smaller by step 2 (`wide` now measures a
   glued formula with its mark, against the line, on both sides); one with a single unbreakable piece wider than the line anyway is
   glued if 70 % of it fits; any longer one keeps its own line breaks. In a table cell the cell grows instead (its table scrolls).
   A formula not laid out yet (closed fold) or measured before the fonts arrive is glued later (`late`, after `document.fonts.ready`);
   a glued formula set again by step 1 is measured again, and if it is now far too long its glue is taken apart.

`puncts(root)` is the check for this: an inline formula on screen whose following mark begins a later line than the formula's last
line is reported as `punct`. The scanner adds it to `check()` and `labels()`.

`sim.js` runs `fit(document, true)` in idle time after each `typeset` event (formulas are set lazily as they come near) and again
after a change of width, when the marks are cleared.

## The scanner

`node tools/fig13/bracket_scan.cjs <url> <width> [out.json] [--shots dir]` opens the page in Chromium, presses Expand all (in any
language: the first `button.fold-tool`), opens every `<details>`, sets every formula, waits for the fonts, runs `check()` and
`labels()` and prints the failures by kind; it exits with 1 if there is any. `--shots` saves a crop of each failure.

Measured on 16 December 2026, Fig. 13 page, 6 110 formulas:

| | 390 px | 1440 px |
|---|---|---|
| main before this change (English) | 158 failures (79 tall, 77 split, 2 label) | not measured |
| after, English | 0 | 0 |
| after, German | 0 | 0 |
| after, Arabic | 0 | 0 |

Punctuation (`punct`, 17 December 2026, 6 111 formulas): main before, Arabic, 22 at 390 px and 14 at 1440 px; after, 0 in English,
German and Arabic at both widths. One sum in §7 (equation (7.8) worked for the strike) was split in two at its "=" in
`notes/fig13/readability/chapters/07-lean.md`, because at 564 px it was too long for a phone line even at 70 %.

The count of formulas fell from 6 785 to 6 110 because the equation rows ([sim.md](sim.md), "Long equations") no longer keep a
third form that broke inside brackets; no formula of the notes was lost (0 KaTeX errors, no raw TeX left on the page).
