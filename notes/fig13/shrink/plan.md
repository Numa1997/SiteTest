# Shrink and reorder the Fig. 13 page: measurements and plan (20 December 2026)

Thread "Shrink and reorder the Fig. 13 page". Owner's decision: the whole page is too big and too disorganised; make it smaller and
better ordered, losing nothing. Branch `claude/project-thread-ituyuc` from main 4ad9e1f.

## Measured before (Fact; headless Chromium on `dist/`, local server without compression, `tools/fig13/speed_check.cjs`)
| | English page | German | Arabic |
|---|---|---|---|
| HTML size | 1 135 973 B | 1 238 957 B | 1 457 379 B |
- Words in the page: 113 782 in the article plus about 7 000 outside it. Of the article, **80 340 words (71 %, 590 kB) sit in 288 closed
  "The working" parts**; the open story text is about 33 000 words. Appendices A to D: 18 188 words (218 kB, D alone 142 kB); the
  data log: 5 046 words (55 kB).
- Rendered: 63 713 px tall at 1280 px wide (71 screens), 14 808 DOM nodes, 13 film blocks, 5 stations, 40 figures, 22 chapters,
  4 appendices, 78 `.psec` cards, 288 `h4` parts, 4 340 inline and 275 display formulas.
- Load: 2 343 kB received at load (uncompressed); desktop load event 0.53 s; phone (4x slower CPU, 1.6 Mbit/s) load event 13.1 s,
  16 formulas-per-screen typesetting blocks the main thread 14.5 s in total while scrolling 30 screens.

## What is wrong (Inference from the numbers)
1. Seven sections, but four of them (Derivations, Computing, Data log, and in effect the working of every chapter) are
   reference material that sits in the same file as the story: 71 % of the page is closed folds that most readers never open, yet
   every reader downloads, parses and lays them out.
2. The reading order has two ends: the story stops at chapter 21, then appendices and the data log follow *inside* the same
   article, so "Understand" is 2.5 screens of story followed by 120 screens of reference.
3. Four hubs repeat what the contents panel already lists (22 chapter rows under Derivations, four cards under Computing).

## The new order (one story, then doors)
Main page `momentum-spirographs.html`: 1 Watch, 2 Explore, 3 Understand (chapters 0 to 21, the open text only: opening, picture,
films, stations, key result), 4 Derivations, 5 Computing, 6 Data log, 7 Downloads. The names, numbers and the contents panel stay.
Sections 4 to 6 become short doors on the main page; their content moves to subpages:
| Subpage | Holds | Words (before) |
|---|---|---|
| `fig13/working-i.html` ... `working-vi.html` | the "The working" parts of the chapters of Part I ... VI, each chapter under its own heading, parts closed folds | 80 340 together |
| `fig13/computing.html` | Appendices A, B, C | 10 107 |
| `fig13/data-log.html` | Appendix D, the data sets | 13 127 |
At the end of every chapter's open text: one line "The working of this chapter" linking to that chapter on its working page; at the head
of each subpage: a link back to the same chapter in the story.
Lose nothing: every part, equation, figure, film, table and data item keeps its id and appears exactly once, on the main page or a
subpage. A check lists every id of the old page and finds it again.
**Links across pages.** About 2 500 in-text links (`#eq-5-3`, `#s-7-2`, `#ch-9` ...) point from a text to an id that is now on another
page. The English text stays as it is (so no translation goes stale): a small script, `fig13-where.js`, on all these pages sends a
link or a shared `#id` whose target is not on the page to the page that holds it, using a map built with the pages. Opening an old
address such as `momentum-spirographs.html#eq-5-3` therefore still lands on the equation.

## German and Arabic
Same generator, same tables: each new page gets its own table seeded from the main page's table (the English pieces are the same), plus
the few new door sentences, translated by hand. `python3 tools/i18n/build.py --check` must pass.

## Checks (before the PR)
`story_build.py --check`; id-preservation check (old page ids all found); `story_check.cjs` at 390 and 1280 on the main page;
a new `shrink_check.cjs` on every subpage (formulas typeset, no dead link even across pages, no overflow, folds open on a link);
`speed_check.cjs` desktop and phone, before and after; screenshots at 390 and 1280; `npm run build`; docs and `tools/inventory.py`.

## Not in this job
No compute, no Kaggle, no renders; no colour change (scale v2 untouched); no change to any film or the 3-D film rule.
