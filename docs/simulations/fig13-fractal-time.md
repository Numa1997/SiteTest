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
