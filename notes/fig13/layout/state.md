# Fig. 13 page layout: state of this chat

Session: layout session started 3 December 2026 by the mother session of the Fig. 13 ratio study, on Numa's request.
Branch: `fig13-page-layout` (from `main` 11ca5dc, the merge of PR #226). Reread this file first after any compaction.

## Aim
Organise `public/simulations/momentum-spirographs.html` (Fig. 13): present the films (live films in `simulations/fig13/gallery.html`)
and the parameterised figures with their sliders so they look good and are easy to use. **Nothing may be lost**: every section,
heading, figure, picture, canvas, input, link, equation number, paragraph, script and test hook on the page now must still be there.

## Rules (from the task and CLAUDE.md)
- Inventory before (`inventory-before.json`, from the live page in headless Chromium) and after (`inventory-after.json`), and a diff
  report (`inventory-report.md`). Moved = present, removed = failure. Rewritten text only where the report shows old and new side by side.
- Keep `window.__fig13`, `window.__fig13ratios` and every element id used by scripts or other pages.
- All 81 μ, λ slider positions must load their picture (test as in `notes/fig13/ratio-study/state-prompt-b.md`).
- House design and fonts only (`docs/styles.md`); nothing reacts to the pointer merely crossing a running figure; words under figures
  rewritten at most 4 per second; lecture-note style; no question-and-answer format; no file over 24 MB under `public/`; language
  versions consistent (Fig. 13 is English only: `ENGLISH_ONLY` in `tools/i18n/build.py`).
- Do not hand-edit the built lecture note (`<article id="paper">`, built by `tools/fig13/build_page.py` from `tools/fig13/fig13_note.html`).
- Do not build the fractal-time subpage (fractal session `session_01DGmqim5wwj4D1hdtFbGUn1`, branch `fig13-fractal-time`); leave a place and link.
- **Do not merge on my own.** Finished = merged with latest main, `npm run build`, tested at 390 and 1440 px; show Numa screenshots,
  a short recording and the inventory report; wait for Numa's yes; then PR via `gh api` (REST), wait for Cloudflare, verify live.
- Turns end with "Where we are:" / "Next, if you say yes:". Fact / Inference / Opinion marked. Metric units.

## What is live
`main` 11ca5dc at https://phyeinusul.com/simulations/momentum-spirographs.html. Nothing from this branch is live.

## Coordination
- 3 Dec: message sent to the fractal session with branch name and files touched (page outside the built note, maybe
  `scripts/fig13-ratios.js` layout, the Fig. 13 doc, these notes). Awaiting its subpage path; placeholder `simulations/fig13/fractal-time.html`.

## What is left
1. Inventory before (live page).  2. Plan the layout.  3. Build.  4. Inventory after + report.  5. Tests (81 positions, pointer, rate).
6. Merge latest main, build, screenshots 390/1440, recording.  7. Show Numa, wait for yes.  8. PR, deploy, live inventory.

## Commits
(none yet)
