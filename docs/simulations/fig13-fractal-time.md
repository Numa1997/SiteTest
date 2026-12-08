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
- `merge_full_tails.py` (Kaggle CPU) writes `eye_t_full.npy` and `rings200_tstar_full.npy`; `film_watch_data.py`, `wall_data.py` and
  `film_strobe_data.py` read them instead of the old arrays when present, and the watch film then drops its "watched 95.8 s" label.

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
  Kaggle `numakoudsie/fig-13-curve`. `paint_sweep_frames.py` repaints sweep kick maps on the warm scale; `gift/shapes.html` is the slider page;
  `sweep_film.py` now draws the pendulum at each shape and names both ratios; `sweep_film_job.py` runs it on Kaggle CPU.
  `canti48` ran as Kaggle `numakoudsie/fig-13-curve-b` (8 Dec). `sweep_land.py SWEEP KERNEL [--dry]` takes a finished sweep to R2 in one command:
  a temporary branch `transit-sweep-*` runs `sweep_land.yml` / `sweep_land_act.py` on GitHub Actions (Kaggle download, checks, R2 store with read-back,
  then the branch deletes itself), the frames are painted in the container, and `sweep_land_test.cjs` tests `gift/shapes.html` in headless Chromium.
  The slider page has four curves and scales the pendulum so the longest lower rod of a curve fits.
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
