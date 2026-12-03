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
Since 3 December 2026 (Numa's yes): PR #233, squash commit e954b9d on `main`, authored Numa Koudsie, no attribution lines; live on
https://phyeinusul.com/simulations/momentum-spirographs.html about 135 s after the merge. Verified live: inventory diff against the
before-inventory says nothing removed (`inventory-live.json`, `inventory-report-live.md`); `layout_check.cjs` at 1440 and 390 px:
all 81 positions load their R2 picture and overlay, pointer sweep changes nothing, 6 word rewrites in 1.3 s (shortest gap 249 ms),
film chips 3-9 open their films, no overflow, no errors; live sim.js has the ResizeObserver filter.

## Done on the branch (3 Dec)
- Inventory before (live), after (branch, local and built `dist/`): nothing removed (`inventory-report.md`); diff catches 3 of 3 planted faults.
- Contents list in page order + `#sixty` link + comment marking the fractal-time link's place.
- Ratio sliders: name/value row, scale of stops (tap to go there), 2 a row when wide, fill follows thumb, `change` throttled to 4/s.
- Films 4–9 chips on the butterfly station, film 3 on the catch station.
- `sim.js` line 230: no stop banner for the ResizeObserver-loop message (seen 1 in 6 live loads at 1440 px).
- Checks (`tools/fig13/layout_check.cjs`) pass at 390 and 1440 px on `public/` and on built `dist/`: 81 positions, scale taps, pointer
  sweep unchanged, 6 rewrites in 1.3 s (gap ≥ 249 ms), film chips, no overflow, no errors.
- Merged main cbd4bf9; `npm run build` ok; `tools/inventory.py --check` ok.
- Pre-existing on main, not touched: `tools/i18n/build.py --check` (6 missing de/ar strings, catalog.js and fold.js);
  `tools/redirects.py --check` (`public/_redirects` out of date).
- Screenshots and a 24.6 s recording in the scratchpad `show/` folder, sent to Numa.

## Main moved (3 Dec, evening)
- PR #230 (merge fd1445a): the #ratios pictures live in Cloudflare R2 under /r2/, shown as blob: URLs with img.dataset.map; the repository
  keeps public/data/fig13/ratios/index.json. Merged into this branch; only docs/files.md conflicted (regenerated).
- Tests now name pictures by dataset.map; local servers proxy /r2/ to the live site (scratchpad serve.cjs). All checks pass on public/
  and dist/ at 390 and 1440 px. Before-inventory retaken from the live page with #230 (old one kept as inventory-before-11ca5dc.json):
  nothing removed.
- Rule (notes/history-removal/STATE.md, line 30): commits carry Numa's name, no co-author line or session link. My earlier branch
  commits carry those lines; rewriting them needs Numa's yes, so the plan is a squash merge with a clean message (main never sees them).

- PR #231 (ff153aa, attribution off) merged in too (d674a6a); it touched nothing under public/, so the page tests above still hold.

## Coordination
- 3 Dec: message sent to the fractal session (branch, files). Reply: subpage `public/simulations/fig13/fractal-time.html`, title
  provisional; it will not edit the main page itself. Agreed: I merge first and leave the link out; the fractal session adds the
  contents link (at the marked comment) and the pointer paragraph at #zoom-title in its own merge. Its title is a question: flagged.

## What is left
- Nothing of this task. The fractal-time link is added by the fractal session in its own merge.
- Pre-existing on main, not touched: `tools/i18n/build.py --check` (6 de/ar strings) and `tools/redirects.py --check`.
- This record sits on branch `fig13-layout-record` (from main after #233), not yet on main. The old branch `fig13-page-layout`
  is merged (squash) and left as it is.

## Commits
- state file; 3c11e22 the layout work; b29fe8c merge main.
