# Plan: the Fig. 13 page, everything in one place (organiser thread, 7 December 2026)

Numa's yes: 7 Dec 23:04 Berlin ("wrap this up ... have it organize it into a proper page, integrate it into the existing page ... fill up
all the holes, all the derivations"). The page stays `public/simulations/momentum-spirographs.html`; nothing on it is removed.

## What changes on the page
1. **Films panel:** film 14 "One kick, one map, one book" (Film A), played from its MP4 in R2 by a small part page
   `public/simulations/fig13/watch-wall.html` that speaks the panel's protocol (`FILM.frames`, `renderFrame`). Film 13 (Film B) is already there.
2. **Lecture note, Part V "The parting time: a fractal in time"**, sections 40 to 53, equations (70) on, both films inline as videos:
   | § | Section | Sources |
   |---|---|---|
   | 40 | The picture: twins and a stopwatch | mother INDEX §1, §6 |
   | 41 | The parting time and the Lyapunov exponent ★ | mother §2; AUDIT items 4, 7 |
   | 42 | The eye at 958 s, and a watch that fakes structure | runs v4, t1, f-eye1/2, A1, ft1, v3; AUDIT shares |
   | 43 | Film: one kick, one map, one book | film-combined.json |
   | 44 | The wall, the floor and the mirror ★ | wall film, strobe film, AUDIT items 2, 3; films/state.md leaf counts; combined data |
   | 45 | Motion and height on a fixed dome | ruler data (physics, kicks.*) |
   | 46 | Islands and the sea | ruler data (strobe.*, bottom_island.*) |
   | 47 | A ruler for the pendulum: the Jacobi metric ★ | ruler data (bend, jacobi, checks) |
   | 48 | Curvature, the swing and the beat ★ | ruler data (swing, floquet, K) |
   | 49 | Film: a ruler for the pendulum | media/fig13-films/README.md |
   | 50 | The Christmas tree and its four trunks ★ | daughter INDEX §6; tree-edges REPORT, lyap_summary.json |
   | 51 | Into a border: a fractal that looks straight ★ | daughter INDEX §3, §6 (z3, z4, controls) |
   | 52 | How we know | AUDIT; RUNS.md; R2 indexes |
   | 53 | Limits, problems and sources | all |
3. Contents (top of page and the note), abstract, films count, the docs page `docs/simulations/fig13-momentum-spirographs.md`.
4. `worker/r2.js`: R2 files of the media kinds served with their own content type (mp4, png, webp, jpg, json), so a browser plays the films.

## Rules kept
Black means "not parted within the watch of N s", never "never" (AUDIT scan). Every number from a stored record, named beside it.
The two films are shown as Numa's main deliverables (his word, 7 Dec), so CLAUDE.md's "judged first" is met by his request.

## Slots for what is still coming (Numa, 7 December 2026, through the coordinator only)
Both arrive as R2 paths from the coordinator, never from the sessions that make them. Storage: R2 only, each file once; the page links
the R2 key, nothing is copied into git (Figure 42.1/50.1 already follow this: `part5_figures.py` reads the branch, keeps no copy).

**Film C (lay film, 9 min, five parts: the unpredictable swing, calm swings, the kick map zoomed, why calm stays calm, catching chaos).**
It is the first thing a reader with no physics should watch, so it goes at the top, not in Part V:
- films panel: film 15, played from R2 like film 14 (a second part page of the `watch-wall.html` kind, or that page with `?src=`);
- the page's opening: one short paragraph and the film, before the live sheet ("start here"); its five parts each link to where the
  note derives them: swing → Part I §1 to 3; calm swings → Part I eye, §46 islands; map zoom → §42 to 44 and §51 border; why calm stays
  calm → §47, 48 (the ruler); catching chaos → Part IV.
- Lay picture first, then derivation: each of those sections gets one line "seen in Film C at m:ss" so the reader walks from picture to maths.

**Curve B (48 kick maps, short heavy lower rod → long light one; slider page `shapes.html`, not yet on main).**
It answers "change the pendulum, keep the question", so it joins section `#ratios` ("Change the pendulum, keep the question") and Part V:
- the slider page goes on the site when its session lands it on main; the Fig. 13 page then embeds it (`?embed=1`, as the dashboard and hunt
  are) inside `#ratios`, beside the 81-ratio study it extends along one curve;
- the note gets one section in Part V after §42 (what the parting-time map does as the lower rod gets longer and lighter), numbered on,
  with its derivation (A, B, C and U1, U2 as functions of the rod ratio) before the pictures are read;
- the 48 maps stay in R2; the page reads their index from R2.
Until each arrives the slots are empty: nothing placeholder goes on the live page.

## Curve B, prepared (7 December 2026, late)
Section 53 written (derivation, eqs 88 to 90), station #shapes wired to R2 (curve B switches itself on), curve_b.py ready. On arrival:
curve_b.py on the stored frames.json, Figure 53.1 and the reading into section 53, build_page.py, PR, merge, live check.
