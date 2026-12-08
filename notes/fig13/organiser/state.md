# State: Fig. 13 page, organise and present everything (organiser thread, from 7 December 2026)

Reread this first after any compaction. Branch `claude/project-thread-8tgbro` (from `main` 1bd67f7). Commits as Numa Koudsie, no attribution lines.

## Aim (Numa, 7 Dec 23:04 Berlin)
One beautiful, complete Fig. 13 page that reads like a novel of mathematics, integrated into the live page
`public/simulations/momentum-spirographs.html` (layout of PR #233), losing nothing. Fill every hole, above all the derivations: physical
picture first, then the formal mechanism, every step derived. The two films are the centrepieces:
- Film A "One kick, one map, one book" (`tools/fig13/gift/fractal-watch-wall.html` on `fig13-fractal-time`), MP4 in R2:
  `data/fig13/fractal-time/runs/film-combined/fig13-one-kick-one-map-one-book.mp4` (72.35 MB, 6:22, index `notes/fig13/runs/r2/film-combined.json` on the branch).
- Film B "A Ruler for the Pendulum" (`tools/fig13/gift/ruler.html`), live as film 13 since 51e6a9e; MP4
  `data/fig13/fractal-time/2026-12-08/films-ruler/09-a-ruler-for-the-pendulum.mp4` (53.1 MB, 9:03).

## Rules
- Numa: wrap up; no questions on routine steps (PR, merge). Ask only real decisions. Never message or interrupt other sessions.
- `fig13-fractal-time` reaches main only by squash; this branch takes nothing from it but reads its notes. Files go to R2, not the repo.
- Metric units. Fact / Inference / Opinion in replies. House design (docs/styles.md); lecture-note style, no question-and-answer.
- This page has no German or Arabic version (tools/i18n/build.py lists none), so no translation tables are touched.

## Plan
See `PLAN.md` in this folder.

## Done
- 7 Dec: read the old organiser session, the collection indexes (mother, daughter), films/state.md, films/audit/AUDIT.md,
  tree-edges/REPORT.md, ruler data `public/simulations/fig13/ruler/islands_combined.json`.

## Left
Everything in PLAN.md.

## 7 December 2026, late
- Part V is now a fifth source of `tools/fig13/build_page.py` (it was written into the page by `integrate.py` once; `build_page.py --check` passes).
- `lyap_summary.json` copy removed: `part5_figures.py` reads it from `origin/fig13-fractal-time` (each file once, Numa).
- Browser check `part5_check.cjs`: ALL PASS at 1440 and 390 px. `layout_check.cjs` cannot run here (R2 unreachable).
- `tools/redirects.py --check` was already failing on main before this work; left alone.
- Coming through the coordinator: Film C and curve B; slots planned in PLAN.md.
- Next: commit, PR, squash-merge, live check.

## Film C start-here (7 December 2026, 23:5x Berlin)
- Prepared on branch claude/project-thread-8tgbro, NOT merged: the coordinator asked to wait until Numa has judged Film C.
- #start card + five parts with times and links; film 15 = watch-wall.html?which=c; poster 15.webp; psec__seen lines in Part V.
- Checks: start links all resolve, no overflow, film 15 opens in the panel and reports ready (1440 and 390 px); part5_check ALL PASS.
- Curve B: still on Kaggle; slot in PLAN.md.

## Curve B prepared (7 December 2026, late)
- Section 53 (eqs 88-90), station #shapes reading R2 (curve B switches on by itself), curve_b.py checks + figure. Waiting for canti48 frames in R2.

## 8 December 2026: curve B read
- canti48 landed (coordinator, 00:52 UTC). Shares taken from the Kaggle run log of numakoudsie/fig-13-curve-b (R2 and the site are not
  reachable from the cloud container; the temp-workflow route was refused). `curve_b.py --log` passes; Figure 53.1 = fig-curveb.svg.
- Section 53: expectation then reading: 29.0 % (s = 1/4) → 20.4 % (s = 0.97) → 9.9 % (s = 4), falling at every step.
- Left: confirm live that the slider's canti48 button is enabled (needs a browser that reaches phyeinusul.com).
