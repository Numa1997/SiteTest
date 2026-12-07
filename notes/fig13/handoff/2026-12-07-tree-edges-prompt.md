# Prompt: the edges of the Christmas tree (Fig. 13, 7 December 2026)

You are a new session with one task, given by Numa: **flip the Christmas tree and push it to more energies and longer watches, to find
where the black ("this expanding universe") goes: is it bounded, does it end, what is at its edges.** Work on branch `fig13-fractal-time` of
Numa1997/SiteTest. Read `CLAUDE.md` first, then this file, then the sources below. Write your own state file
`notes/fig13/tree-edges/state.md` before anything else and keep it current (commit and push it at every step).

## What exists (read these; do not recompute what is stored)
- The tree: run r1, `tools/fig13/kaggle_fractal_deep.py` (VERSION r1, job kind `rings`), Kaggle GPU `numakoudsie/fig-13-fractal-time` v7.
  Kicks on whole energy rings, 0–200 J every 0.1 J and 200.5–600 J every 0.5 J, × 2048 spin/fold angles φ, colour = parting time t*
  (twin θ₁ + 1e-4 rad, gap 0.1), watch 300 units (95.8 s) for all, then a tail to 3000 units (958 s) ONLY for unparted starts with a parted
  start within 8 grid points. So much of r1's black was watched only 95.8 s. Index: `notes/fig13/runs/r2/kaggle-r1.json`; pictures
  `kaggle-r1-pictures.json`; 3-D `kaggle-r1-3d.json`. Summary: `notes/fig13/collection/daughter/INDEX.md` sections 2–3; every number:
  `notes/fig13/RUNS.md` (row r1); history: `notes/fig13/bigstructure/state.md`.
- Share of a ring parting within 958 s: 73 % at 10 J, 96 % at 22.5 J, 50 % at 80 J, 19 % at 120 J, 8.4 % at 200 J, 6.3 % at 300 J,
  5.1 % at 400 J, 4.6 % at 500 J, 4.3 % at 600 J, still falling. Fit on 150–600 J (`notes/fig13/bigstructure/falloff_fit.json`):
  s = 0.036 + 487 E^-1.73 (a floor of 3.6 % is a fit, not a measurement). Shear test (`notes/fig13/bigstructure/shear_test.json`): at
  500–600 J about 18 % of the partings look like slow linear drift (shear), not chaos.
- "Flipped": the stack drawn with energy running the other way (see `notes/fig13/PLOTS.md` lines about "unrolled stack flipped and upright").
  Ask Numa which orientation he means if the pictures leave it open.
- Kick on a ring: X = (√3/4)(p₁ + p₂), Y = (√(3/7)/4)(11p₂ − 5p₁), K = X² + Y² = E, X = √E cos φ, Y = √E sin φ; inverse
  p₁ = (11X − √7Y)/(4√3), p₂ = (5X + √7Y)/(4√3). Machine: equal uniform rods, m = 1 kg, l = 1 m, g = 9.8 m/s².

## The questions
1. Above 600 J, does the parting share keep falling (black taking over), level off at a floor, or turn back? To what energy must you go to
   tell? (Numa: "I'd like to see the edges of it. I don't know if it's bounded.")
2. Does a longer watch (958 s → about 2000 s or more) eat into the black, and how much, at a few chosen energies? Report the share against
   watch time, not just one number.
3. What do the edges look like: where the trunks end, where black meets colour at high energy.

## Traps you must handle (measure, do not assume)
- **Step size at high energy.** r1 used a fixed step 2h = 0.8333 ms. Angular speeds grow like √E (at 5000 J roughly 200 rad/s), so a
  fixed step loses accuracy. Scale the step (for example ∝ 1/√E) and prove it: energy drift and a halved-step comparison of t* on a sample.
- **Watch length in physical units.** At high energy the motion is fast; decide whether to watch fixed seconds or a fixed number of turns,
  and say which on every picture.
- **Tail.** Follow EVERY unparted start in the long watch (`tail_all`, as z3/z4), or black is not "calm", only "not followed".
- **Physics expectation (an inference to test, not a fact):** at very high energy gravity is a small perturbation of two freely spinning
  rods, a nearly integrable system, so most motions may become regular (KAM). Shear between nearly equal spin rates can still part twins
  slowly. Separate exponential from linear growth (the shear test method) before calling anything chaos.

## Rules (Numa's)
- Everything heavy runs on Kaggle (GPU quota: check `get_accelerator_quota` first; 39,740 of 108,000 s were used this week by 6 Dec).
  Before spending GPU hours, write a run card (what, grid, step, watch, expected time, cost) and wait for Numa's yes.
- Everything is saved: data to R2 with an index in git (`notes/fig13/fractal-time/r2_store.py PREFIX/ INDEX NOTE local=rel ...`; PREFIX must
  start `data/fig13/fractal-time/` and end with `/`); the repository keeps indexes, scripts and pictures' indexes.
- Every number measured, never estimated or typed from memory. Mark statements Fact (with the command), Inference, Opinion. When wrong, say
  so in one line and fix it.
- Do NOT launch subagents or workflows. Do the work yourself, one step at a time; if you think you need agents, ask Numa first.
- Do not message other sessions unless Numa asks. Commits are authored as Numa Koudsie with no attribution lines (git config holds it; do not
  pass the e-mail on the command line). Nothing goes to `main` or the site without Numa's yes. Metric units; Berlin time.
- End every turn with "Where we are: …" and "Next, if you say yes: …".
