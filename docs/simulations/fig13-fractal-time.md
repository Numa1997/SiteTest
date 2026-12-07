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
