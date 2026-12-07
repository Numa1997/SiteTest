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

- 7 Dec, later: Numa does not yet trust my judgment and asked for a full audit of the mother session's films and data before any new film,
  and for a new film with deeper insights, simpler steps, more time, no jumped steps, no invented objects. Audit done:
  `audit/AUDIT.md` (+ scripts `audit/*.py`). Data sound (1,200 exact recomputations, 17/17 checksums, all shares). Seven corrections and
  three missing geometric steps listed there. The combined storyboard (`combined-storyboard.md`) is superseded: rewrite it from the audit.
- Mother session pushed `notes/fig13/runs/r2/sweeps-films-mu48.json` (the smooth mass-ratio film is stored).

- 7 Dec 14:48: message from the big-space session (daughter): it is combining its three films in `notes/fig13/collection/islands-film/`
  and `tools/fig13/gift/islands-combined.html`, and will not touch `notes/fig13/collection/films/`. Do not touch its files. Its two
  corrections (in `notes/fig13/bigstructure/state.md`): on island B of the 40 J section the lower rod spins backwards (about 2.6 turns/s,
  phase-locked), it does not swing; the claim "transfer costs 7.00 vs 9.51" is withdrawn.

- 7 Dec ~15:30 Berlin: Numa: "Redo all computations on Kaggle", nothing computed locally, no money spent. LAUNCHED (code c113805):
  Kaggle `numakoudsie/numakoudsie-fig-13-full-tails-eye1` v1 (kernelId 150287022) and `...-eye2` v1 (150287031), two T4 each, the 4,361,866
  eye starts never followed past 300 units, to 3000 units; expected about 2.9 h each. `...-r200` (1,994,237 ring starts) was REFUSED:
  Kaggle allows 2 GPU sessions at once; push it (`push_r200.json`, rebuilt by `tools/fig13/kaggle_tails_launch.py r200 ...`) when one
  finishes. Download each output before anything else is pushed to that notebook. Then: store in R2, merge into new full-watch arrays,
  recount every share, update films and audit. Rest of the run card (rings600, z1, z2, t2) after the quota refresh on 12 Dec.
- No more local physics computation (Numa, 7 Dec): the audit's local recomputations stay as they are; everything new runs on Kaggle.

- 7 Dec 16:21 Berlin: reminder set for 19:15 Berlin (trigger trig_01CNu92wFpZAczibLEAjtC4Q): collect eye runs, store, launch r200.
  Numa: keep working on the film meanwhile; never wait idle on a computation (now in CLAUDE.md). Film numbers that depend on the full
  tails are placeholders until the runs land.

- 7 Dec: storyboard v2 written (`combined-storyboard.md`): 40 scenes, about 6 min 20 s, three films (watch, strobe, wall) + new scenes;
  numbers marked ⟨f⟩ wait for the full tails. Still to audit before building: the strobe film's 24 orbits and probes (S5-S7).

- 7 Dec ~17:30 Berlin: combined film page built: `tools/fig13/gift/fractal-watch-wall.html` (three films in iframes, own captions,
  overlays for scenes 7, 9, 29, 34-36; 41 scenes, 382 s). Data of scenes 34-36 computed on Kaggle CPU (`fig-13-film-combined-data`),
  stored (`notes/fig13/runs/r2/film-combined-data.json`): 22 of 2,414 black regions cross the middle line and hold 57 % of the black.
  Draft stills rendering on Kaggle CPU: `numakoudsie/fig-13-film-combined` v1 (launcher `tools/fig13/kaggle_combined_launch.py ... draft`).
  After the full tails: merge job (sets combined/data.json eye_full_watch; regenerates watch/strobe/wall data on merged arrays), then the
  final render. The privacy hook refuses a command that holds the git email next to a curl: keep commits and web calls in separate calls.

- 7 Dec ~17:45: draft 3 of the combined film: all checks pass, 41 stills look right (scene 34 label moved since). Final render waits for:
  PIPELINE AFTER THE EYE RUNS (all on Kaggle; the reminder at 19:15 starts it):
  1. download outputs of numakoudsie-fig-13-full-tails-eye1/-eye2 (files F_F1_eye4k_fulltail_a|b_{index,tsteps,gapmax}.npy + .json, params,
     timing, progress.log); store in R2 under data/fig13/fractal-time/runs/kaggle/f-eye1/ and f-eye2/ (notes/fig13/fractal-time/r2_store.py),
     indexes notes/fig13/runs/r2/kaggle-f-eye1.json, kaggle-f-eye2.json.
  2. launch the wall run: tools/fig13/kaggle_tails_launch.py r200 <F_R1_rings200_tstar_s.npy> <F_R1_rings200_B_index.npy> numakoudsie/fig-13-full-tails-r200 OUT.
  3. merge (CPU): kaggle_cpu_launch.py tools/fig13/merge_full_tails.py numakoudsie/fig-13-full-tails-merge OUT derived-deep.json:eye_t_3000.npy
     kaggle-f-eye1.json:<its 4 files> kaggle-f-eye2.json:<its 4 files> (+ r200 later); store out/ as derived-full.json.
  4. refresh (CPU): kaggle_cpu_launch.py tools/fig13/film_data_refresh.py numakoudsie/fig-13-film-data-refresh OUT derived-full.json:eye_t_full.npy,merge.json
     kaggle-r1.json:F_R1_rings200_tstar_s.npy,F_R1_rings200_E.npy,F_R1_rings200_phi.npy derived-leaf.json:sheet_E91_4k_t.npy
     kaggle-s1.json:F_L1_sheet_E91_4k.json,F_L1_sheet_E91_4k_index.npy,F_L1_sheet_E91_4k_tsteps.npy film-strobe.json:assets/data.json=strobe_data.json
     film-combined-data.json:data.json=combined_data.json --pack tools/fig13/wall_data.py,tools/fig13/film_watch_data.py,tools/fig13/film_strobe_data.py,tools/fig13/watch_scale.py
     store out/watch, out/wall, out/strobe, out/combined in R2 as new film-data indexes; point kaggle_combined_launch.py at them.
  5. final render (CPU, all frames): kaggle_combined_launch.py numakoudsie/fig-13-film-combined-final OUT <stills>; check, contact sheet, store MP4.
  When r200 lands: repeat 3-5 with rings (the wall in scenes 28-33 and the clock on the wall).

- 7 Dec 19:30 Berlin: f-eye1 and f-eye2 COMPLETE (finished 18:48; GPU = CPU on 1,024; none parted within 300 units; 0.075 % of
  their starts parted by 958 s, about 3,270 kicks). Stored: notes/fig13/runs/r2/kaggle-f-eye1.json, kaggle-f-eye2.json. Wall run LAUNCHED:
  numakoudsie/fig-13-full-tails-r200 v1 (1,994,237 starts, about 2.7 h). Eye merge LAUNCHED on CPU: numakoudsie/fig-13-full-tails-merge v1.
  Status calls were rate-limited (429) for a while: poll at most every few minutes; ListKernelSessionOutput still answered.

- 7 Dec 19:40: eye merged (42.129 %), films' data rebuilt (film-data-full-eye.json), draft 4 checked (contact sheet
  notes/fig13/collection/films/draft4-contact-sheet.jpg). Reminder trig_011pyDedK82vSqzuYHejFWzY at 22:25 Berlin: collect r200, merge eye +
  rings, refresh, FINAL render (fig-13-film-combined-final), store MP4, send to Numa.

- 7 Dec 21:51: the mother says the daughter session (session_01DGmqiqQw4gA9VCdrUa4Zv5) will revise fractal-strobe, fractal-sheet,
  fractal-shapes, the sweep films and fractal-time; fractal-watch and fractal-wall stay mine. I told the daughter what my combined film needs
  from fractal-strobe.html (scene keys, leaf geometry, globals, strobe/ data) and asked it to keep them or tell me first (or keep a v1 copy).
  Before the final render: check git log of tools/fig13/gift/fractal-strobe.html for changes since 43e13e4.

- 7 Dec ~22:00: Numa: CANCEL the wall run (f-r200) - not worth the GPU quota. I cannot cancel it: the session's Kaggle key lacks
  kernelSessions.cancel (connector and REST both 403); Numa cancels it on kaggle.com. Reminder trig_011pyDedK82vSqzuYHejFWzY deleted.
  The wall keeps run r1's rings; scene 'clock' says "wall black: 958 s near the edges, 95.8 s deep inside"; the rings gate replaced by a
  check that this disclosure is on screen. My mistake, said to Numa: I pushed computing over the free option (relabel) without offering both.
  FINAL render launched on Kaggle CPU: numakoudsie/fig-13-film-combined-final v1.

- 7 Dec ~23:00 Berlin: Numa: Kaggle generates DATA only; videos render here. The combined film rendered in this container (render script
  /tmp scratch render.cjs: 4 browsers, 14.2 min, 22,920 frames, 144/144 checks) and SENT to Numa; stored: notes/fig13/runs/r2/film-combined.json.
  The Kaggle render fig-13-film-combined-final is redundant (cannot be cancelled from here). Wall job f-r200: almost certainly never ran
  (empty status, no log, no quota used); not relaunched, waiting for Numa ("1" run it, "2" keep the label). Task B: book3d.html done.
  Task C: shapes.html done (lam48, mu48 repainted: sweeps-curves.json); curve A (cdiag48) computing on Kaggle GPU fig-13-curve; then paint
  frames on Kaggle CPU and render its film HERE with tools/fig13/sweep_film.py.

## Left to do
- A: rewrite the storyboard from the audit (v2), show Numa; read a source on reversible maps (Roberts and Quispel 1992 or Lamb and Roberts 1998); build
  `tools/fig13/gift/fractal-watch-wall.html`; check; contact sheet; render on Kaggle CPU; MP4 to R2; index in `notes/fig13/runs/r2/`.
- B, C: not started.

## Files and commits of this session
- `notes/fig13/collection/films/state.md` (this file), `combined-storyboard.md`.
