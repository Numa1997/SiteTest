# public/scripts/fig13-where.js

| | |
|---|---|
| File | [public/scripts/fig13-where.js](../../public/scripts/fig13-where.js), with its data [public/scripts/fig13-where.json](../../public/scripts/fig13-where.json) |
| Loaded by | the Fig. 13 story page `simulations/momentum-spirographs.html` and the eight pages in `simulations/fig13/` (six working pages, `computing.html`, `data-log.html`), after `sim.js`; German and Arabic copies load it too |
| Written by | `tools/fig13/story_build.py` (the JSON is regenerated with the pages; `--check` verifies it) |

Since 20 December 2026 the Fig. 13 article is nine pages, not one. The English text still says `#eq-5-3` or `#ch-9`, as it did when everything sat on one page, so the translations stay valid. This script makes those links work across the nine pages.

## How it works

Picture a library whose books were moved to different rooms while the catalogue cards still say only "shelf mark eq-5-3". The script is the porter: it reads one small index, [fig13-where.json](../../public/scripts/fig13-where.json) (`pages`: the nine addresses; `ids`: for each id the index of its page), and walks the reader to the right room.

1. A click on `a[href^="#"]` whose target is not on this page (capture phase, so before the browser's own jump): the script fetches the index and sets `location.href` to the page that holds the id, with the hash. Ids not in the index fall back to the story page.
2. On hover, focus or touch the link's `href` is rewritten to its real address, so copy-link and open-in-new-tab are right.
3. On load and on `hashchange`, a hash that is missing on the page is redirected the same way.
4. On a working page the script scrolls to the target again at 350, 900 and 1 800 ms, unless the reader has moved, because the layout settles while formulas are typeset.

A link inside a closed fold opens the fold first (`fold.js`), so a link into the working lands on visible text.

## Checks

`node tools/fig13/shrink_check.cjs <url> <1280|390> <dir>` clicks a cross-page `#eq-` link and asserts that the right page opens with the target in view, and that no link in the nine pages is dead.
