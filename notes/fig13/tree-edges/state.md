# State: the edges of the Christmas tree (Fig. 13)

Session started 7 December 2026, 16:32 Berlin. Branch `fig13-fractal-time`. Reread this file first after any compaction.
Brief: `notes/fig13/handoff/2026-12-07-tree-edges-prompt.md`. Method: `CLAUDE.md`.

## Aim (Numa)
Flip the Christmas tree (the Fig. 13 energy stack of kicks, run r1) and push it to more energies and longer watches, to find where the
black goes: is it bounded, does it end, what is at its edges.

## Questions
1. Above 600 J: does the parting share keep falling, level off, or turn back? How high must we go to tell?
2. Does a longer watch (958 s → ~2000 s or more) eat into the black, and how much? Share against watch time at a few energies.
3. What the edges look like: where trunks end, where black meets colour at high energy.

## Numa's rules for this task
- No subagents, no workflows. One step at a time; end each turn with "Where we are" / "Next, if you say yes".
- Heavy work on Kaggle. Check GPU quota first. Run card (what, grid, step, watch, time, cost) and Numa's yes BEFORE any GPU hours.
- Data to R2 via `notes/fig13/fractal-time/r2_store.py` (prefix `data/fig13/fractal-time/.../`), indexes in git.
- Every number measured; mark Fact (with command) / Inference / Opinion. Metric units, Berlin time.
- Commits as Numa Koudsie, no attribution lines. Nothing to `main` or the site without Numa's yes. No messages to other sessions.
- "Flipped" orientation: check `notes/fig13/PLOTS.md`; ask Numa if the pictures leave it open.

## Traps to handle (from the brief)
- Fixed step 2h = 0.8333 ms loses accuracy at high E (speeds ∝ √E). Scale step (∝ 1/√E), prove by energy drift + halved-step t* check.
- Watch in seconds or in turns: decide, and label every picture.
- Tail every unparted start (`tail_all`), not only neighbours of parted ones.
- KAM expectation at high E is an inference to test; separate exponential from linear (shear) growth.

## Status
- [x] Read CLAUDE.md and the brief.
- [x] Branch checked out at origin tip df54582. Repo-local git author set to Numa Koudsie (global config said "Claude").
- [x] This state file written.
- [ ] Read sources: `tools/fig13/kaggle_fractal_deep.py`, `notes/fig13/RUNS.md` (r1), `notes/fig13/collection/daughter/INDEX.md` §2–3,
      `notes/fig13/bigstructure/state.md`, `falloff_fit.json`, `shear_test.json`, `notes/fig13/PLOTS.md` (flipped).
- [ ] Check Kaggle GPU quota.
- [ ] Small local step-size test at high E (drift, halved step).
- [ ] Run card for Numa.

## What is live
Nothing new. No runs launched, nothing on `main` or the site from this session.

## Files and commits of this session
- `notes/fig13/tree-edges/state.md` (this file).
