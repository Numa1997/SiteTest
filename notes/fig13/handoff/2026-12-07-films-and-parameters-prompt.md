# Hand-off, 7 December 2026: Fig. 13 films, a 3-D viewer, and the map changing with the pendulum's shape

From the mother session "Fig. 13 fractal time" (its context is nearly used up) to a new session. Repository Numa1997/SiteTest, branch
`fig13-fractal-time`. Read this file whole, then the files it names, before doing anything.

## 0. Who you are working for, and how
- Numa holds a BSc in physics (computational and theoretical). Explain from first principles, with physical pictures, slowly, in short
  sentences, metric units, Berlin time. Mark each statement as Fact (with a source you can point to), Inference, or Opinion.
- Read `CLAUDE.md` and `AGENTS.md` first; they are binding. In short: commits are authored as Numa Koudsie only, with no co-author or
  session lines; every computation runs on Kaggle (a run card and Numa's yes before every GPU launch); everything is saved (Cloudflare R2
  plus an index in git); nothing goes on `main` or the site without Numa's yes; a picture only reads stored values and is read back.
- No multi-agent workflow unless Numa asks for one in those words. At most one background agent, for reading.
- Keep a state file current and pushed: `notes/fig13/collection/films/state.md` (create the folder `films/`). After a compaction, reread it first.
- Lesson from 5 December: download a Kaggle run's outputs before anyone pushes a new version of the same notebook (Kaggle keeps only the latest
  version's output). Give each run family its own notebook name.

## 1. What exists (read these)
- `notes/fig13/collection/README.md`, then `collection/mother/INDEX.md` (everything the mother session did) and `collection/daughter/INDEX.md`
  (the big-space session: energy rings r1, zooms z1-z4, the Christmas tree, its films).
- `notes/fig13/RUNS.md`: every computation, one row each, with its R2 index. `notes/fig13/PLOTS.md`: every stored picture.
- `docs/simulations/fig13-fractal-time.md`: the tool chain (Kaggle kernels, post-processing, painters, films, renderer).
- Physics of every run: two uniform rods, m = 1 kg, l = 1 m, g = 9.8 m/s²; a kick starts both rods straight down with momenta (p1, p2);
  twin: upper rod + 1e-4 rad; t* = first time the gap √(Δθ₁² + Δθ₂² + Δp₁² + Δp₂²) reaches 0.1; RK4 float64, step 2 × 0.05/120 s.
  Colour: `tools/fig13/watch_scale.py` (dark red 0.3 s → pale yellow 958 s; black = not parted).

## 2. Numa's verdict on the films (7 December): "gorgeous", "exactly how construction looks"
The films, newest first (pages in `tools/fig13/gift/`, MP4s in R2):
1. **The watch runs** (`fractal-watch.html`, 141 s, 60 fps; storyboard `notes/fig13/collection/mother/growth-film-storyboard.md`; MP4 index
   `notes/fig13/runs/r2/film-watch-v3.json`). A clock hand lights each kick when its twins part. Numa: great.
2. **The wall and the floor** (`fractal-wall.html`, 99.5 s; data `tools/fig13/wall_data.py`; MP4 index `notes/fig13/runs/r2/film-wall.json`).
   How the kick map sits in the space (θ₂, p₂, E): the wall θ₂ = 0, the leaf at 91.06 J as a floor, one shared line. Numa did not understand it
   without the context of film 1; now that he has it, he likes it.
3. **One pendulum, many shapes** (`fractal-shapes.html`, 128.5 s; `notes/fig13/runs/r2/film-shapes.json`) and the smooth length-ratio film
   `lam48-kick-smooth.mp4` (`notes/fig13/runs/r2/sweeps-films.json`, made by `tools/fig13/sweep_film.py`). Numa loved the rod-length film.
   The mass-ratio twin `mu48-kick-smooth.mp4` was made on 7 December by the mother session (index `notes/fig13/runs/r2/sweeps-films-mu48.json`
   if it finished; else run `python3 tools/fig13/sweep_film.py <mu48 dir> mu48 kick out.mp4` on the stored sweep, R2 `kaggle-mu48.json`).
4. Older: The strobe (`fractal-strobe.html`), One line of a larger picture (`fractal-sheet.html`), How long until the twins part
   (`fractal-time.html`); the daughter's films (What a trajectory is, Two crowds, the dome, the ellipse): see the two INDEX files.

## 3. Your tasks, in this order (one at a time; show each result to Numa before the next)

### Task A. One combined film: "The watch runs", then "The wall and the floor"
- Read both storyboards: `growth-film-storyboard.md` and the scene list `SC` at the top of `tools/fig13/gift/fractal-wall.html` (its captions
  are its storyboard). Write one storyboard (skill `film-storyboard`) into `notes/fig13/collection/films/combined-storyboard.md`: film 1 whole, then
  film 2, with the overlap removed (film 1's scenes 14-15 already show the wall and the floor; let film 2 take them over in 3-D rather than
  show them twice). Show the storyboard to Numa, then build from the two pages (skill `explainer-film`), check (`check_film.cjs`, contact sheet),
  render on Kaggle CPU with `tools/fig13/kaggle_film_launch.py` + `kaggle_film_render.py` (the renderer uses the page's `FILM.fps`; data larger
  than a few MB is fetched from an R2 index: see the launcher's header). Store the MP4 in R2.
- Add one new scene that answers Numa's question (section 4 below): why the floor, seen from above, shows so much less black than our map.

### Task B. A 3-D viewer the reader can turn
- A page where the reader rotates and zooms the space (θ₂, p₂, E): the wall (kick map with energy up, run r1, from `wall_data.py`), the floor
  (leaf at 91.06 J), and, as a second layer, the daughter's energy stack (the "Christmas tree", rings 0-200 J, index `kaggle-r1.json`,
  `kaggle-r1-3d.json`). Draw from stored data only, one start per point, colours on the fixed scale; a slider for the watch (which starts are lit);
  a click-to-pin probe that reads the stored t* (CLAUDE.md: nothing reacts to the pointer merely crossing).
- Use the house design (`docs/styles.md`; Instrument Serif titles, IBM Plex Sans text, IBM Plex Mono labels). A library from cdnjs with an exact
  version (three.js or Plotly) is fine. Test in headless Chromium, screenshot several angles, show Numa.

### Task C. The map changing as the pendulum's shape changes along a curve (the big one; Kaggle GPU)
Numa's wish: let the length ratio λ = l₂/l₁ and the mass ratio μ = m₂/m₁ change together along a curve, parameterised by one parameter s, and
see the whole map change in an animation; then let the reader change them interactively.
- What exists: the sweeps lam48 (λ = 0.25…4, μ = 1) and mu48 (μ = 0.25…4, λ = 1), 48 frames each, kick map 960 × 540 and angle map 720 × 720,
  watched 100 units (31.9 s), so colours stop at orange; GPU = CPU identical (`kaggle_sweep.py`, `sweep_post.py`). And the older ratio study:
  81 maps on a 9 × 9 grid of (μ, λ) (`notes/fig13/ratio-study/`, R2 `data/fig13/ratios/2026-12-03/`, index `public/data/fig13/ratios/index.json`).
- Costs, measured (not guessed): lam48 took 5,457 s on two T4 for 96 maps (48 kick + 48 angle) at 100 units, so about 57 s per 960 × 540 map at
  100 units. A watch of 300 units costs about 3 times that for the starts that do not part early; the 3000-unit tail is extra.
- Step 1 (film): propose one or two curves in (μ, λ), e.g. a circle in (log μ, log λ) through (1, 1), or μ = λ (both grow together), with
  48-96 frames, kick map only. Write the run card (cost from the numbers above, quota from `get_accelerator_quota`), wait for Numa's yes, run
  on a new notebook (`fig-13-curve`), check, store, paint with read-back, and make the smooth film with `sweep_film.py` (extend it to take a
  curve instead of one ratio, with both numbers on its number line).
- Step 2 (interactive): a database on a grid in (μ, λ), e.g. 17 × 17 = 289 maps at 480 × 270 (a quarter of the pixels, so about a quarter of
  the cost: about 15 s each at 100 units, about 1.2 h of GPU in all, on two T4 about 40 minutes). A page with two sliders shows the stored map
  nearest to the chosen (μ, λ), or blends the four nearest and says so. Explain to Numa plainly, before running, what the grid can and cannot
  show (a blend is not a computed map).
- Be honest about the watch: at 100 units the slow fringes (amber to yellow) are missing; say so on every frame, as the sweep films do.

## 4. Numa's question, answered (put this into film A and the 3-D viewer)
"When you look at the floor from above, there is much less black. Why?"
- Fact (counted on the stored leaf, run s1, watch 319 s): along the leaf's middle line θ₂ = 0, where all our kicks lie, 40.1 % of states part.
  Step 0.05 rad to the side and it is 76.2 %; at 0.5 rad 96.3 %; over the whole leaf 95.9 %.
- Inference (to check against a source): the motion has a mirror symmetry (swap left and right and run time backwards), and on the leaf that
  mirror is the line θ₂ = 0. In such "reversible" systems the calm islands sit on the mirror line, centred on it. Our kicks all start on that line
  (both rods straight down), so the kick map cuts each calm island through its middle, where it is widest: it oversamples calm.
  Physical picture: the calm motions are near the pendulum's own swinging patterns (both rods together, or against each other), and those
  pass through the straight-down position; a kick from straight down lands you near them.
- How to check: count the parted share on lines parallel to the middle line (the numbers above); find a symmetric periodic orbit and show it
  crosses θ₂ = 0; read a source on reversible maps (e.g. Roberts and Quispel, "Chaos and time-reversal symmetry", Physics Reports 1992).

## 5. Reporting
Write `notes/fig13/collection/films/INDEX.md` in the shape of `collection/README.md` as you go. Tell Numa after each task. When all is done,
message the organiser session ("Fig. 13 page: organise and present everything, lose nothing", session_01DGmqipomDeAB6DKu4FipMC) with the
folder and commit, as the mother and daughter sessions did.
