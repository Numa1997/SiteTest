# Fig. 13: the parting-time fractal (tools and data)

Work on branch `fig13-fractal-time`, 2–6 December 2026; not on the site yet. The question: for every kick of the double pendulum
(two equal rods, 1 m, 1 kg, g = 9.8 m/s²), how long until a twin started 1e-4 rad apart is 0.1 away in (θ₁, θ₂, p₁, p₂)? That time is the
parting time t*.

## Chain
1. **Compute on Kaggle** (two T4, float64, RK4): `tools/fig13/kaggle_fractal_deep.py` (maps, border windows, energy rings, the leaf, tails
   to 3000 units = 958 s), `kaggle_sweep.py` (mass and length ratio sweeps), `kaggle_fractal_time.py` (run A2). Each run checks the GPU
   against the processor on its own sample.
2. **Download, check, store**: `fractal_deep_post.py`, `sweep_post.py`; arrays go to Cloudflare R2 (bucket `phyein-usul-runs`, served at
   `/r2/<key>`), one index per group in `notes/fig13/runs/r2/`. `one_compare.py` compares a Kaggle run with its processor copy.
3. **Paint**: `measure_fractal_deep.py paint`, `sweep_post.py paint` (`paint_fractal_deep.py` is the older viridis painter), one start per pixel on the scale of `watch_scale.py` (dark red 0.3 s to pale yellow
   958 s, black = not parted), every picture read back against the stored t*.
4. **Films**: data scripts (`film_*_data.py`, `wall_data.py`, `gift/crowds_data.py`) and pages in `tools/fig13/gift/` (`fractal-*.html`,
   `crowds.html`, `dome.html`, `ellipse.html`, `trajectory.html`, `fractal-watch.html` with `film_watch_data.py`), rendered by `gift/render_film_fps.cjs`
   or on Kaggle by `kaggle_film_launch.py` + `kaggle_film_render.py` (the renderer uses the page's FILM.fps, else 30; large data can be fetched
   from an R2 index instead of packed into the notebook).
5. **Live prototype**: `gift/fractal-live.html` with tiles from `live_data.py`.

## Where everything is listed
- `notes/fig13/collection/`: the wrap-up of both sessions (`mother/INDEX.md`, `daughter/INDEX.md`), the starting point for the subpage.
- `notes/fig13/RUNS.md`: one row per computation; `notes/fig13/PLOTS.md`: every stored picture.

## The full tails and the combined film (7 December 2026)
- The audit of 7 December (`notes/fig13/collection/films/audit/AUDIT.md`) found that runs t1, r1, z1, z2 and t2 followed to 3000 units only the
  starts within 8 grid points of a parted start (t2: every second one); all other starts not parted at 300 units were never watched past
  95.8 s yet were labelled 958 s. `kaggle_tails_launch.py` builds the mask of exactly those starts (never one already computed) and the
  Kaggle GPU request; `kaggle_fractal_deep.py` has the jobs `f-eye1`, `f-eye2` (mask jobs on the eye) and `f-r200` (new job kind `ringsmask`).
  Run card: `notes/fig13/collection/films/runcard-full-tails.md`.
- `kaggle_cpu_launch.py` runs any data script on a Kaggle CPU session with its inputs fetched from R2 (SHA-256 checked); the first use is
  `film_combined_data.py` (stored: `notes/fig13/runs/r2/film-combined-data.json`).
- `gift/fractal-watch-wall.html` is the combined film: the three films play unchanged in iframes, scene by scene; the page hides their captions,
  writes its own (corrected per the audit), draws the new scenes on an overlay canvas from stored data, and joins all checks. Until the full
  tails are merged it refuses a final render; `?draft=1` (from `kaggle_combined_launch.py ... draft`) renders stills only, stamped DRAFT.
  `kaggle_film_render.py` stops after the stills when the page sets `FILM.stillsOnly`.
- Film 14 on scale v2 (12 December 2026): the combined film was painted with the 5 December scale of `watch_scale.py` (dark red fast, pale
  gold slow), opposite to the approved scale v2 (yellow soonest, very dark red latest). `film14_v2/paint.py` recolours every picture of the
  film (watch `*_rgb.bin`, `points.bin`, `wall.png`, `leaf.png`, `eye.webp`, and the 256-entry `lut` of each `data.json`) from the stored
  parting times with v2 (R2 `data/fig13/scale-tests/2026-12-08/fig13-scale-v2.json`), after proving the old colours are exactly the old
  scale of the same times. When `data.json` carries `scale.legend`, the watch film's colour bar prints it; the combined page states on
  screen in its 3-D scenes (stand, floor, line, floors, fold) that height is energy in joules, up = more, and colour is parting time, not
  height, and checks that all three films' data are on v2. `film14_v2/run.sh` renders it in parallel browsers (`film14_v2/render.cjs`
  pipes frames straight into ffmpeg). State: `notes/fig13/film14-v2/state.md`; stored: `notes/fig13/runs/r2/film-combined-v2.json`.
- `merge_full_tails.py` (Kaggle CPU) writes `eye_t_full.npy` and `rings200_tstar_full.npy`; `film_watch_data.py`, `wall_data.py` and
  `film_strobe_data.py` read them instead of the old arrays when present, and the watch film then drops its "watched 95.8 s" label.

## The endless eye watch (8 December 2026)
- `tools/fig13/eye_live/` follows every kick of the straightened eye to 600 J (205,892 kicks on a 512 x 512 grid; pixel (i, j) is pixel
  (3i+1, 3j+1) of the stored 1536 grid) with its twin, without end, on the processor of a Claude cloud container. `engine.py RUN [--pictures]`
  runs it; a file RUN/PAUSE stops it after the next checkpoint, and starting it again resumes from the newest checkpoint whose SHA-256 matches.
- Integrator: RK4 at 0.42 ms (half the stored step) with a projection onto the energy surface after every step. The stored step lost up to
  2.5 % of the energy by 2000 s on regular orbits (`checks.py`, test 4), which shifts their frequencies; with the projection the error stays
  near 3e-12. Chaotic divergence itself is measured, never corrected (`notes/fig13/eye-live/error-control.md`).
- `dp_kernel.c` records the first crossings of the twin gap at 1e-3, 1e-2 and 1e-1. The growth ratio (t3 - t2)/(t2 - t1) is 1 for
  exponential growth and 10 for linear growth: class 1 at 2 or less, class 2 ("shear") at 5 or more, class 3 between. The class is
  stored, but no page shows it any more.
  Checked on 9 December 2026 and found wrong for most shear flags (`lyap_check.py`, results in R2 under
  `eye-live/v1/checks/lyap-check-2026-12-09/`): over 0 to 2100 s, 400 shear-flagged points have median Lyapunov exponent 1.11/s,
  400 chaos points 1.22/s, 400 never-parted points 0.024/s; 86 % of the shear flags lie above 0.2/s, where only 1 of the 400
  never-parted points lies. Mechanism: when the gap crosses 1e-3 and 1e-2 within one swing, the crossing times follow the swing,
  not the growth law. The class field is still written as before (the merge with the 1024 fill relies on the same fields); since
  9 December 2026 the live player colours every parting by its time on scale v2 and shows no class.
- Every 100 s of pendulum time: a read-only checkpoint (8 float64 per kick, the three crossing steps, class, energies, gaps) and, with
  `--pictures`, `picture.py` draws one portrait picture on the frozen Fig. 13 scale v2. Every 500 s `store.py` sends the new checkpoints
  (one per 500 s), pictures and the log to R2 under `data/fig13/fractal-time/eye-live/v1/` (each key once).
- `live.py` runs beside the engine, in its own process, and never touches it. From each pair of checkpoints it writes one chunk of the
  parting stream, `stream/c<seq>.bin` (the starting points that parted in that 100 s: uint32 pixel, uint32 parting step, uint8 class,
  sorted by step) and `stream/c<seq>.json` (the stretch, the counts, the wall-clock time of the checkpoint, the compute rate, the last upload
  latency), plus `pics/t<s>.json`, the numbers of each picture; then sends what is new to R2 with `store.py`, one upload at a time.
- `public/simulations/fig13/eye-live.html` replays the recorded eye (redesign of 9 December, Fig. 13 colours: ink, muted, line and the rose
  accent; scale v2 colours appear only in the eye and its colour bar). It reads `stream1024/` (the same layout with N = 1024) when
  its first chunk exists, otherwise `stream/` (N = 512). It finds the newest chunk with HEAD requests, loads all of them, and
  (since 9 December 2026, the watch being finished: by default it loads `stream1024/` c000001 to c000039 directly, with no HEAD probes and
  so no 404 answers; `?live=1` restores the probing for a growing recording; `?embed=1` makes it the station #eye-live of the Fig. 13
  page, without its title, telling the page its height) it then
  lights each pixel at its parting time in scale v2, whatever its class. The eye is drawn from an N x N offscreen picture into a canvas at the
  screen's own pixel count, without smoothing, so each starting point stays a sharp square. Phone: the eye spans the full width, a horizontal
  colour bar with ticks below it, then the clock and controls; desktop: the eye (at most 720 px), a vertical colour bar, and the clock and
  controls to the right. Controls: Play/Pause, "Restart from 0 s", speed "real time", "10x faster" (default), "100x faster". The clock counts
  pendulum seconds and the speeds are pendulum seconds per second (1, 10, 100), not multiples of the compute rate: the old page scaled them
  by the compute rate (0.045 s/s on Kaggle), so its buttons seemed to do nothing. It stops at the end of the recording, and Play then starts
  again from 0 s. Clock and count text are rewritten every 250 ms.
  If the container restarts, the engine and live.py must be started again (engine.py resumes from the newest checkpoint).
  State of the run: `notes/fig13/eye-live/state.md`.
- From 2100 s to 7200 s (Numa, 8 December: stop at 7200 s; run on Kaggle CPU, resumed from R2), because the container is shut down
  a few minutes after its thread goes quiet. `transit.py store LOCAL=REL` puts a file in R2 (the 2100 s checkpoint went first);
  `kaggle_launch.py` builds the Kaggle script from `kaggle_watch.py`, which clones this repository at a pinned commit, downloads setup,
  checkpoint and scale v2 from R2 with SHA-256 checks, runs `engine.py --no-upload --stop-s 7200` (asking it to stop at a checkpoint
  before Kaggle's 12 h limit), runs `live.py` once with `EYELIVE_NO_UPLOAD=1 EYELIVE_ONCE=1`, and writes `land.json` (file, key, SHA-256).
  After the run, `transit.py kaggle OWNER/KERNEL TAG` stores those files in R2 under the same keys as before (checkpoints every 500 s and
  the last, pictures and their numbers, stream chunks, log, timing); the player then catches up in one step.
- The 1024 fill (Numa, 9 December: compute only the points the 512 run does not have; the result must slot into the 512 data; nothing
  runs before the CPU run has landed, and the fill ends at the pendulum time that run reached). `fill.py` defines the shared lattice
  x_k = -R + (k + 1)/1024 · 2R: the 512 run's points are its even (row, column) points, bit for bit, and the fill computes the other
  617,579 disc points. It also holds the integrator of `dp_kernel.c` written once in Python and compiled by numba for the GPU and for
  the processor (same RK4 step, energy projection, gap marks, stop at parting; checked against the C kernel: identical parting steps).
  `fill_launch.py` builds the Kaggle GPU script from `kaggle_fill.py`, which with CARDS=strong64 refuses cards slow in 64-bit arithmetic
  (it runs only on P100, V100, A100, H100; CARDS=any also takes a T4, same float64, slower), shares the points out over every card of
  the machine (interleaved groups, stepped in lockstep; identical to one card), checks the lattice against the 512 setup, integrates 500 known points from the start and compares parting
  steps, gap marks and classes with the stored CPU checkpoint (stops unless at least 95 % share the step, 99 % within 1 s, 98 % the
  class), then fills the new points to the CPU run's last step with the engine's checkpoint fields every 100 s (keeping the ones of every
  500 s and the newest), runs the merge at that step, and writes `land.json` (keys under `fill1024/`: setup, test, state every 500 s,
  `eye1024/eye1024-k<step>.npz` and its report). Before computing anything it runs the merge dry on the landed CPU files. `fill_merge.py` joins a 512 checkpoint and a fill checkpoint of the same step into one 1024 eye (copying
  every number, refusing on any mismatch of step, physics or lattice, or on any non-finite state) and lists the test points whose result
  differs from the CPU; `--dry` checks the plumbing with a stand-in fill.
  The lattice centre (row = col = 511, X = Y = 0) starts at rest, where the energy projection divides 0 by 0; `fill.rest_fix` sets that
  pendulum to exact rest before any check or save (its twin is unaffected and never parts), its energy error is measured against the
  twin's energy and it is left out of the 1e-8 stop test (float64 rounding alone reads 1.6e-8 on the twin's 7e-8 J). The kernels are
  untouched: a guard inside the fast-math kernel was tried and changed the last bits of every other point.
  The same fill can run on GitHub's runners with the 512 run's own C kernel (no GPU): `fill_gh_launch.py` makes a branch
  `fill1024-<tag>` carrying `fill_workflow.yml` and `transit/fill.json`; the workflow fetches the inputs from their R2 addresses with
  SHA-256 checks (`fill_inputs.sh`), runs the same 500-point test (`fill_shard.py --test`, stops everything on failure), splits the new
  points into interleaved shards, one runner each (`fill_shard.py`, state saved every 500 s), joins them into the engine's checkpoint
  format and runs the merge (`fill_gather.py`), stores every file in R2 once under the same `fill1024/` keys as the Kaggle route plus
  `logs/fill-<tag>.log`, `runs/<tag>-timing.json` and `runs/<tag>-land.json` (`fill_store.py`), and deletes its branch.
  `stream1024.py EYE1024.npz OUTDIR` turns the merged eye into the player's 1024 stream (`stream1024/c<seq>.bin` and `.json`, the layout of
  `stream/` with N = 1024 and pixel = row * 1024 + column), one chunk per 100 s, copied from the stored parting steps; the live player uses
  it as soon as `stream1024/c000001.json` exists in R2. `transit.py stream1024 URL SHA256` runs it in a transit job (the merged eye is
  downloaded from its R2 address and checked by SHA-256 there, because the container cannot reach R2) and stores the chunks.

## Islands, the Jacobi metric and the film "One pendulum, one ruler" (big-space session, 6–7 December 2026)
- `kaggle_topology.py` (Kaggle CPU, run `fig-13-topology`): at 40 J the strobe section θ₁ = 0, ω₁ > 0 of 290 motions (the calm and wild
  kicks from hanging, plus 288 starts on the strobe plane), 600 s each, with twin rates; the Jacobi metric g = 2(E − V)M, its Gaussian
  curvature (sympy, checked by finite differences) and the check that its geodesic retraces the real path; film series of both kicks.
  Stored: `notes/fig13/runs/r2/topology-40J.json`. Its twin rate uses unwrapped angles, which reads island orbits up to 0.04 /s
  (sea 0.88 /s and up, so the split stands).
- `kaggle_control.py` (Kaggle CPU, run `fig-13-control`): carries the pendulum from the top island (lower rod spinning forward) to the
  bottom island (lower rod spinning backwards) with an exit kick, a free drift through the sea and an entry kick, each a vertical step on the
  strobe that keeps 40 J; checks the hold, the same run without the entry kick, and the cost per success counting failed tries. v4 wraps the
  twin's angles and restores 40 J at each landing on the strobe. Stored: `notes/fig13/runs/r2/control-40J.json` (v3).
- `kaggle_islands_film_data.py` (Kaggle CPU, run `fig-13-islands-film-data`): every number of the film from one source (topology v3), with
  31 checks: the algebra in sympy (p = Mω, Maupertuis, the ellipse as the metric's unit circle, what p₁ + p₂ and p₂ are), the curvature
  re-derived by Brioschi, the dome map, the Floquet test of the calm swing, one bottom-island motion. Writes `gift/islands_combined.json`
  (gitignored; `notes/fig13/runs/r2/islands-film-data.json`).
- `gift/islands-combined.html`: the film "One pendulum, one ruler" (23 scenes, 365 s): the machine and its momenta, the breathing ellipse,
  the dome, the strobe and its islands, the Jacobi metric (light, Maupertuis, geodesic, "the ellipse was the ruler"), curvature, the swing and
  why islands hold (a steady beat that misses resonance). It reads only the data file; FILM.checks() recomputes the claims. Rendered by
  `kaggle_film_launch.py` with the R2 index. `gift/islands.html`, `ellipse.html` and `dome.html` are superseded by it (their errors are
  listed at their tops). Storyboard, verification of every corrected claim and the check scripts: `notes/fig13/collection/islands-film/`.
- `gift/book3d.html` (task B, 7 December 2026): a 3-D viewer of the stored wall, floor and kick bowl (data folder `watch/`, R2 index
  `film-data-full-eye.json`); tested in headless Chromium at 1400 and 390 px: point counts equal the stored starts, the probe reads the stored t*.
- Task C (7 December 2026): `kaggle_sweep.py` has the curves `cdiag48` (mu = lam, 1/4 to 4) and `canti48` (mu = s, lam = 1/s); `cdiag48` runs as
  Kaggle `numakoudsie/fig-13-curve`. `paint_sweep_frames.py` repaints sweep kick maps on the warm scale; `public/simulations/fig13/shapes.html` (moved from `gift/shapes.html` on 7 December 2026) is the slider page, the station `#shapes` of the Fig. 13 page;
  `sweep_film.py` now draws the pendulum at each shape and names both ratios; `sweep_film_job.py` runs it on Kaggle CPU.
- `tree_edges/`: scripts of the tree-edges study (the edges of the Christmas tree): CPU ring and window runs, long watches, Lyapunov and
  window analyses and their plots. Results, errors and how to continue are in `notes/fig13/tree-edges/HANDOFF.md`.
- `media/fig13-films/README.md` (repository root): the list of every Fig. 13 film with its R2 link and index; no MP4 is kept in git.
- `gift/swing.html`: Film C, "A swing you can't predict" (7 December 2026; 50 scenes, 544 s, 1080 × 1920, 30 fps), for a viewer with no
  physics and no context, in five parts: a swing you can't predict, some swings are calm, a map of every kick (with a dive into its border),
  why calm swings stay calm, why it matters and catching chaos. Like `fractal-watch-wall.html` it plays six films unchanged in iframes
  (`catch.html?auto=1`, `fractal-watch.html` with the fully watched map of `film-data-full-eye.json`, `crowds.html`,
  `divestage/fractal-dive.html` made by `notes/fig13/ratio-study/film/make_stage.sh`, `ruler.html`, `trajectory.html`), hides their titles,
  captions and lower panels, and writes its own captions and readouts. New on screen, counted in the page from the watch film's stored array:
  the parted share by kick energy (below 4 J 1 of 12,304 kicks; 4 to 9.8 J 22 %, none within 6.67 s; 9.8 to 40 J 89.5 %; above 200 J 0.27 %),
  drawn as ellipses of equal energy on the map. The border's dimension 1.55 ± 0.05 is quoted from run z4. Its checks join every source film's
  checks; state in `notes/fig13/collection/film-c/state.md`. The rendered MP4 (191 MB) is in R2 only, index
  `notes/fig13/runs/r2/film-c.json`.
- `gift/ruler.html`: the film "A ruler for the pendulum" (40 scenes, 543 s), the rework after Numa rejected `islands-combined.html`. One step per
  scene: the machine, V, T and p computed on a frozen pose with its numbers; the momentum ellipse; round momenta and the dome; the strobe and
  its islands; the map of poses; one real step's action p·dθ shown equal to weight × plain length, which defines the ruler
  ds² = 2(40 − V) dθᵀM dθ (drawn as small ellipses over the map); the real path measured against 380 bent copies; neighbours, curvature, and
  the swing's portrait. Reads `islands_combined.json` of `kaggle_islands_film_data.py` run v4 (adds the bent paths, the fans, the swing).
