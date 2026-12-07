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
- [x] Numa, 16:4x: no GPU for this; it is a test for upper bounds / further bifurcations. Do it on the container CPU (4 cores).
- [x] Read the r1 kernel (`tools/fig13/kaggle_fractal_deep.py`): physics, RK4, thresholds 0.01/0.1, unit sqrt(l/g) = 0.3194 s, step 2h.
- [x] Wrote `tools/fig13/tree_edges/ring_cpu.py`: same physics on CPU (numba), one ring, EVERY start to the end of the watch,
      also stores energy drift. Timing: 128 starts x 300 units at 600 J = 4.6 s incl. compile.
- [x] r1 600 J data fetched from the site store (phyeinusul.com/r2/...), sha256 matches the index.
- [ ] RUNNING: 600 J full ring, 2048 starts, 3000 units (958 s), step 2h -> scratchpad r600_full.npz. Compare start by start with r1.
- [ ] Then: step test at high E (drift, halved step), then a few energies above 600 J (1000, 2000, 5000 J) and share vs watch time.
- [ ] Later reading: `RUNS.md` r1, `INDEX.md` 2-3, `bigstructure/state.md`, `shear_test.json`, `PLOTS.md` (flipped).

## Facts so far
- Stored r1 share parted by 958 s at 600 J: 0.042969 = 88/2048 (`falloff_fit.json` share_at).
- Correction of my chat estimate: the pure power-law fit (c E^-b, b = 0.79) predicts 0.70 % at 5000 J and 2.5 % at 1000 J
  (`falloff_fit.json` extrapolate_*), not 0.1 %. Still far from the floor fit's 3.6 %, so a few hundred starts per energy separate them.
- Energy drift at 600 J, step 2h, 95.8 s, 128 starts: median 8.2e-5, max 1.35e-3 (relative).

## What is live
Nothing new. No runs launched, nothing on `main` or the site from this session.

## Files and commits of this session
- `notes/fig13/tree-edges/state.md` (this file).
