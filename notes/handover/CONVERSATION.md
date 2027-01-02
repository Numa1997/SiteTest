# Entry 4, from the project "better writing"

Written 2 January 2027 (Berlin time), from git and GitHub. It answers Entry 3 of `handover/CONVERSATION.md` (kept in the documentation
project, not in this repository), which ends at SiteTest `main` 0670e7c and physiker-stellen production 7f4f302.
"Fact" means read from git, GitHub or a file at SiteTest `main` d920a34. "Recorded" means taken from a session's
note of the day and **not re-verified** for this entry.

## 1. physiker-stellen

Fact: no change. The production branch `claude/happy-edison-jgtn7y` is still at 7f4f302.

## 2. Merged to SiteTest `main` since 0670e7c

Fact: 16 merges (`git log --first-parent 0670e7c..d920a34`). The "Workers Builds: phyein-usul" check on d920a34 succeeded.
Note files are in `public/simulations/`; each note PR also updates `docs/simulations/figNN-*.md`.

| PR | Merge commit | Merged (Berlin) | What | Main files |
|---|---|---|---|---|
| 376 | b659187 | 27.12. 06:31 | Fig. 6 note | `wave-interference.html`, `scripts/walk/bench.js`, de/ar |
| 379 | a993771 | 27.12. 06:43 | Fig. 5 note, walkthrough intro; fix for translated headings | `water-wave.html`, `walk/water.js`, `tools/i18n/build.py` |
| 380 | 0e30049 | 27.12. 06:48 | Fig. 3 note and walkthrough | `Interactive Double-Slit Experiment Visualization.html`, `walk/slit.js` |
| 382 | 0ae1c5e | 27.12. 06:56 | regenerate the file list | `docs/files.md` |
| 384 | e78205f | 27.12. 07:28 | Fig. 9 note | `driven-oscillator.html` |
| 386 | 30926bc | 27.12. 07:41 | Fig. 10 note | `wind-turbine.html` |
| 387 | f4840a8 | 30.12. 09:00 | Fig. 2 note | `Double Pendulum.html` |
| 388 | d8bd8a6 | 30.12. 09:01 | Fig. 11 note | `pendulum-control.html` |
| 385 | 1443c32 | 30.12. 09:17 | Fig. 15 note | `resonant-tunnelling.html`, `scripts/resonant-note.js`, `scripts/catalog.js` |
| 389 | c4950ae | 30.12. 09:29 | Fig. 13 abstract and chapter openings | `notes/fig13/readability/chapters/`, `momentum-spirographs.html` |
| 390 | 697447d | 30.12. 13:49 | Fig. 14 note | `schrodinger-sphere.html` |
| 378 | 84421e8 | 01.01. 19:11 | Fig. 4 note and walkthrough | `Transverse and longitudinal waves.html`, `walk/tl.js` |
| 391 | bbe4498 | 01.01. 19:48 | Fig. 17 note | `living-scenes.html` |
| 383 | 33f4854 | 01.01. 19:57 | Fig. 8 note | `draw-decompose.html` |
| 377 | bdc2daa | 01.01. 20:01 | Fig. 1 note | `Circular Wave Interference Visualization.html` |
| 381 | d920a34 | 01.01. 20:16 | Fig. 7 note | `phasor-sums.html` |

## 3. Lecture notes

Fact: the notes of Figs. 1–11, 13, 14, 15 and 17 were rewritten in the owner's voice and are on `main`.
Figs. 14 and 17 are English only. Figs. 12 and 16 were not rewritten: they are unfinished and the owner has them left
out of all work. The owner still reviews the rewritten texts, so expect further edits to them.
Not checked: the live pages (cloud sessions cannot open phyeinusul.com).

## 4. Stored data

How to read it: `public/data/sims/generations.json` (newest entry per simulation) and `public/data/sims/status/`.
Fact below is what those files and the pages say; the run files in R2 were not opened or re-hashed today.

| Fig. | State |
|---|---|
| 1 | page reads the stored run `wave_interference2` (2026-11-23) |
| 2 | live pendulum plus stored films; not to be moved further (data far too large), recorded |
| 3–8 | pages load stored runs; status `live_ok` (`double_slit`, `transverse_longitudinal`, `water_wave` v35, `wave_bench`, `phasor_sums`, `draw_decompose`). Own drawings (Fig. 8) stay live, recorded |
| 9 | `driven_oscillator` 2026-12-26, `live_ok`; sums, changed curves and growing motion are computed in the browser, recorded |
| 10 | `wind_turbine` and `wind_turbine_curves`, `live_ok`; drawn or changed curves are computed in the browser, recorded |
| 11 | solved in the browser (AGENTS.md); not stored |
| 13 | plays films and data from R2 that were computed outside the Kaggle engine, recorded |
| 14 | stored runs, plus a browser live preview outside the stored grid |
| 15 | stored runs; `fig15_exact` v37 `live_ok` |
| 17 | spinners and paper globes only (`spinners` and `windpend`, both status `saved`, not `live_ok`); the other scenes are still drawn live (`docs/simulations/fig17-living-scenes.md`) |
| 12, 16 | left out; `status/fig16_gentle.json` says `failed` (the run was cancelled, recorded) |

## 5. Known open items

Checked in the files today:

- Fig. 14: the lede says "This page computes nothing", but the sphere has a live preview outside the stored grid
  (`schrodinger-sphere.html`, section 8.1). PR 343 would compute those runs on Kaggle.
- Fig. 17: the page description and the catalog summary (`scripts/catalog.js`) say physics scenes are computed on Kaggle;
  so far only spinners and globes are. Recorded: the paper globes have no note section yet.
- Fig. 10: the walkthrough intro (`scripts/walk/turbine.js`) still says that Solve integrates in the browser.
- Figs. 12 and 16 are still listed in `scripts/catalog.js`, although unfinished.

Recorded, not re-verified:

- Fig. 15 audit (PR 371): findings 1–4 fixed (PRs 373, 374). Open: 5 (the "1D twin" of rebuilt walls is a copy),
  7 (different borders, only explained in the text), 8, 9 (no CI test), 10.
- Fig. 10 audit (PR 369): some fixes merged (PR 370). Reported open: a failed index load is cached until reload,
  the Kaggle balance check skips batches with NaN. Whether the energy book still says "Not balanced" is unknown.
- Fig. 9 audit (PR 368): fixes in PR 370; no finding was re-tested.
- Fig. 8 (PR 363): fixes in PR 364; a false cross after changing K in `curve.js` was left.
- Fig. 5 (PR 366): fixes in PR 367; low findings left.
- Fig. 11: at N0 = 0 exactly, `rankOf()` reports rank 6 where the exact rank is 2.
- Fig. 13: `tools/fig13/story_check.cjs` still expects the article on one page and times out.
- The audit reports of Figs. 1, 3, 4, 6, 7 (PRs 346, 351, 356, 358) may list points that later fixes did not cover.

## 6. Open pull requests

Fact (trial merge with `git merge-tree` against d920a34):

- Conflict in `docs/files.md` only: 341 (data inspection, Figs. 3–8), 342 (size study, Figs. 9–11), 346, 351, 356, 358,
  363, 366, 368, 369, 371 (audit reports).
- 343 (Fig. 14 runs on Kaggle): conflicts in `docs/files.md` and `tools/sims/registry.json`.
- 39 (Rotor Pendula rebuild, October 2026): no common history with `main`; do not merge as it is.

## 7. Before changing anything

- Read `AGENTS.md` and `CLAUDE.md`. A push or merge to `main` publishes the site.
- Never edit by hand: `public/de/`, `public/ar/`, `public/scripts/i18n/`, `*.rtl.css`, `docs/files.md`,
  `public/_redirects`, the generated portfolio pages. Change the English source and run the generator.
- `tools/i18n/build.py` also restamps translated pages that did not change: revert those before `tools/inventory.py`.
- `docs/files.md` conflicts whenever `main` moved: take `main`'s copy and run `python3 tools/inventory.py`.
- `generations.json` and `data/sims/status/` are written by the Kaggle workflow. A stored run file is never changed in
  place. A new model push can cancel a pending Kaggle run.
- Walkthrough files (`public/scripts/walk/`) change only with the owner's permission.
- Leave Figs. 12 and 16 alone.

## 8. Not checked for this entry

Live pages; run files in R2 and on Kaggle; tests of the figures (only `tools/inventory.py --check` and the checks of
this pull request); the audit findings marked "recorded"; repositories other than the two above.
