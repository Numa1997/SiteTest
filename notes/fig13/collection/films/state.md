# State: Fig. 13 films and parameters (session started 7 December 2026)

Reread this first after any compaction. Brief: `notes/fig13/handoff/2026-12-07-films-and-parameters-prompt.md` (read whole).
Branch `fig13-fractal-time`. Commits authored as Numa Koudsie only, no co-author or session lines.

## Aim
Three tasks from the mother session "Fig. 13 fractal time", one at a time, each shown to Numa before the next:
- A. One combined film: "The watch runs" (`tools/fig13/gift/fractal-watch.html`) then "The wall and the floor" (`fractal-wall.html`), overlap
  removed, plus scenes answering Numa's question "why does the floor, seen from above, show so much less black?".
- B. A 3-D viewer the reader can rotate: wall, floor, energy stack, from stored data only.
- C. The map changing as length ratio and mass ratio change together along a curve: film, then an interactive (mu, lambda) database.
  Kaggle GPU: run card with measured costs, then Numa's explicit yes before any launch.

## Rules in force (from CLAUDE.md, AGENTS.md, Numa's constitution)
- Nothing on `main` or the site without Numa's yes. Every GPU launch needs a run card and a yes. Kaggle outputs downloaded before a new version.
- A picture only reads stored values; numbers measured, never estimated. Fact / Inference / Opinion marked.
- No multi-agent workflow; at most one background agent, for reading.
- Films: skills explainer-film, film-storyboard, film-check-and-render; storyboard shown to Numa before building.

## Where things stand
- 7 Dec: state file written. Task A storyboard written: `combined-storyboard.md`. Waiting for Numa's verdict on it.
- Measured today (leaf `sheet_E91_4k_t.npy`, downloaded from phyeinusul.com/r2/..., SHA-256 matches `derived-leaf.json`):
  parted share on the middle line theta2 = 0: 40.4 % (brief said 40.1 %; same array, I count the one column nearest 0);
  0.01 rad aside 51 %, 0.02 rad 73 %, 0.05 rad 76 %, 0.1 rad 80 %, 0.2 rad 84 %, 0.5 rad 96 %; whole leaf 95.9 % of 8,062,820 states.
  Mirror theta2 -> -theta2: same verdict on 99.81 % of states (direct evidence of the reversing symmetry).

## Left to do
- A: Numa's verdict on the storyboard; read a source on reversible maps (Roberts and Quispel 1992 or Lamb and Roberts 1998); build
  `tools/fig13/gift/fractal-watch-wall.html`; check; contact sheet; render on Kaggle CPU; MP4 to R2; index in `notes/fig13/runs/r2/`.
- B, C: not started.

## Files and commits of this session
- `notes/fig13/collection/films/state.md` (this file), `combined-storyboard.md`.
