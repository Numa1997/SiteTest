# Handoff: Fig. 13 films, explaining why the chaos map looks as it does

Repository `Numa1997/SiteTest`. This handoff and the work it names are on the branch `fig13-handoff`. The live site is
built from `main` (Cloudflare, about a minute after each push). Read `CLAUDE.md`, `AGENTS.md` and
`notes/fig13/cowork-state.md` before anything else.

## Step 0: stop and report first

Read this file, the state file, the page and the user's words quoted below. Then write the user, in plain connected prose,
three things. First, what you understand his question to be. Second, your answer to it, as physics, with the measurements that
back it. Third, a storyboard for film 1: what the viewer sees in each scene and the full text they read. Wait for his yes before
building any film. Two complete films have been rejected after being built without this step.

## The task

The page is https://phyeinusul.com/simulations/momentum-spirographs.html, and Fig. 13 is a chaos map of a double pendulum
made of two equal uniform rods (m = 1 kg, l = 1 m, g = 9.8 m/s²). Each pixel is a strike (p₁, p₂) given to the pendulum while
it hangs still. A twin is struck the same way with its upper rod turned by 1e-4 rad. Both are run for 6.67 s with RK4 at
0.05/120 s per step. The brightness of the pixel is v = log(1000·d̄)/log 1000, clipped to the range 0 to 1, where d̄ is the
mean gap in (θ₁, θ₂, p₁, p₂), each gap capped at 1. The code is in `public/scripts/fig13-sheet-worker.js` and
`public/scripts/fig13-eye.js`.

The user wants films that explain the mechanism, one film at a time, each delivered as an MP4. He judges each film before
the next one is made. His questions, in his own words from 2 December:

- "Why do some points converge and why do some other points not? What makes this point this way and another point that way?
  What makes it red?"
- "Why does it happen that some random-ass initial condition along a certain geometry is producing this chaotic motion?"
- "What generates the painting?"
- "Do they live along such a curve? Did you make up this curve?" (the white energy ellipses drawn over the map)

He does not care about "the eye" or "acts" as framing. He found spin and fold, the strike's decomposition into a common
turning of both rods and a folding at the elbow (`tools/fig13/derivation_numbers.py`, the page note sections 5–8), insightful.
He did not understand the air-hockey-table picture of "gravity off". Do not use it.

## His verdicts so far

- Films A–C plus D (`tools/fig13/gift/act1.html`, `act2.html`, `act3.html`, `derive2.html`): "awful". He named clipped
  captions that were not proper English, too many skipped steps, and a video sitting in a narrow column with empty space on
  both sides.
- Film 1 (`tools/fig13/gift/film1.html`, 240 s, 1920 × 1080, text in the side columns): "still terrible. Terrible language,
  terrible display, terrible understanding."
  - What it contained: three strikes, gentle (3, 0), middle (3.03, 4.03) and hard (20, 0), each with its twin. It derived
    δ̈ = −(3g/2l) cos θ · δ for a single rod, giving τ = 0.26 s. It reported the measured stays near upright for the middle
    strike (0.85 s with the gap ×4.5, then 0.57 s with ×29) and for the hard strike (0.07 s each, 25 passes).
  - The measurements are reusable and their scripts are in `tools/fig13/film1-measure/`. Treat the explanation itself as
    rejected, and find out from him what was wrong with it before reusing any of it.
- Do not copy his terse prompting voice. He wants a considered teaching voice, in full sentences, written for a viewer who
  knows some physics and mathematics but nothing of this work. No step may be skipped.

## Rules

- Work and test everything in your own workspace. Push to GitHub only when the whole thing works and he has approved it.
  Never iterate on GitHub. Nothing goes on the live site until he has watched and approved the film.
- Be open about how the work was actually done. No apologies and no accounts of why something went wrong.
- Use metric units. Keep parameters as symbols in derivations.
- Every number on screen is computed, never estimated. Check films with `.claude/skills/explainer-film/scripts/check_film.cjs`
  and render them with `render_film.cjs` (add `--size 1920x1080` for wide films).
- Renders and test runs for these films happen in the workspace, not on Kaggle; the user agreed to this for this task.
- Never merge `fig13-study-bundle`. No file over 24 MB under `public/`. Never write any description of the user as a person
  into a file.
- When film work is done and approved, replace the old films 10–12 on the page and update
  `docs/simulations/fig13-momentum-spirographs.md`.
