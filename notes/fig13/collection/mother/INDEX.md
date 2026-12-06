# Mother session: everything it did (Fig. 13, the parting-time fractal)

Session "Fig. 13 fractal time", branch `fig13-fractal-time`, 2 to 6 December 2026. Written 6 December 2026 for the organiser session.
Nothing here is on `main` or the site yet. Full running log: `notes/fig13/fractal-time/deep/state.md`.

## 1. Aim
Fig. 13 of Phyein Usul shows the chaos map of the double pendulum. The question of this work: **how long does a hair's difference take to
matter?** For every kick we measure the parting time t*, the time until a twin that started a hair apart is clearly elsewhere, and we map
it. The map turned out to be a fractal in time: calm islands whose edges part later and later. This session computed it on Kaggle, stored
every number, made films and a live in-browser version, and found where the kick map sits inside the larger space of all motions.

## 2. The physics shared by every run
- Machine: two equal uniform rods, m = 1 kg, l = 1 m, g = 9.8 m/s² (A, B, C = 4/3, 1/3, 1/2; U₁, U₂ = 14.7, 4.9 J).
- Kick: both rods straight down, angular momenta (p₁, p₂) in kg m²/s; energy E = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂² J.
- Twin: θ₁ + 1e-4 rad. Gap √(Δθ₁² + Δθ₂² + Δp₁² + Δp₂²); t* = first time the gap ≥ 0.1.
- RK4 in float64, step h = 0.05/120 s or 2h. Time unit √(l/g) = 0.31944 s: 100 / 300 / 1000 / 3000 units = 31.9 / 95.8 / 319 / 958 s.
- Colour: `tools/fig13/watch_scale.py`, OKLCH warm scale even in log t*: #6e000f 0.3 s, #bd211f 3 s, #f25a1f 20 s, #ff9d51 96 s,
  #ffca83 300 s, #fff2bf 958 s; black = not parted within the watch.

## 3. Computations (details and every number: `notes/fig13/RUNS.md`, section 1)
All on Kaggle, two T4, float64; every run checked GPU against CPU on its own sample (identical unless stated).

| Run | What | Result in one line | R2 index (`notes/fig13/runs/r2/`) |
|---|---|---|---|
| A1 | map, eye, six zooms, 100 units | never within 31.9 s: map 90.6 %, eye 61.2 % | `kaggle-A1.json` |
| ft1 | t* slices of A1 | the zooms' box dimension 1.68–1.71 was the watch's edge, not a border | `kaggle-ft1.json` |
| A2 | map, eye, zooms; t* and flip time | t* identical to A1 in every pixel | `kaggle-A2.json` |
| v3 | A1's zoom 4, 300 units | A1's black stripes were the short watch: 99.77 % part within 95.8 s | `kaggle-v3.json` |
| v4 | **the eye**, 3840×2160, 300 units | not parted within 95.8 s: 58.90 %; median t* 5.76 s | `kaggle-v4.json` |
| t1 | the eye's border kicks to 3000 units | 0.729 % part 96–300 s, 0.266 % 300–958 s | `kaggle-t1.json` |
| v5 | three nested border windows | each about 50 % parted at 95.8 s; the black near the border is slow chaos | `kaggle-v5.json` |
| t2 | borders 2 and 3 to 3000 units | border3 parted 50.1 / 87.3 / 90.7 % at 95.8 / 319 / 958 s | `kaggle-t2.json` |
| s1 | **the leaf**: section θ₁ = 0, E = 91.06 J, 3840×2160, 1000 units | 95.9 % of 8,062,820 states parted within 319 s | `kaggle-s1.json` |
| lam48 | 48 shapes, length ratio 0.25…4 | 96/96 frames; parted 9.7 % (λ 0.25) … 23.2 % (λ 1.56) | `kaggle-lam48.json` |
| mu48 | 48 shapes, mass ratio 0.25…4 | 96/96 frames | `kaggle-mu48.json` |
| one-r | the published machine on the sweeps' grids (rerun 6 Dec; v5's copy lost to notebook reuse) | identical to the CPU copy on 1,036,799 of 1,036,800 starts, one start one step apart | `kaggle-one.json`, `notes/fig13/runs/one/kaggle-vs-cpu.json` |

Derived arrays (merges, borders, leaf, live tiles): `RUNS.md` section 2. Earlier ratio study (81 maps over μ × λ): `notes/fig13/ratio-study/`.

## 4. Films and pages (all on this branch, none on the site)
| Film | Page | Length | Teaches | Stored (index) |
|---|---|---|---|---|
| How long until the twins part? | `tools/fig13/gift/fractal-time.html` | 141 s | what t* is; the map coloured by it | `notes/fig13/fractal-time/kaggle-run-r2-index.json` |
| One line of a larger picture | `tools/fig13/gift/fractal-sheet.html` | 148 s | the leaf (Poincaré section) | `notes/fig13/fractal-time/deep/media/film-sheet-r2-index.json` |
| One pendulum, many shapes | `tools/fig13/gift/fractal-shapes.html` | 128.5 s | the map changing with mass and length ratio | `notes/fig13/runs/r2/film-shapes.json` |
| The strobe | `tools/fig13/gift/fractal-strobe.html` | 127 s | how a section is made: flash when the upper rod passes down | `notes/fig13/runs/r2/film-strobe.json` |
| The wall and the floor | `tools/fig13/gift/fractal-wall.html` | 99.5 s | the kick map is the wall θ₂ = 0 of (θ₂, p₂, E); the leaf is a floor; they share one line | `notes/fig13/runs/r2/film-wall.json` |
| Sweep films (λ, μ) | `tools/fig13/sweep_post.py film` | short | the map morphing with a ratio | `notes/fig13/runs/r2/sweeps-films.json` |
| Still figure: how the kick map sits in the book of leaves | `tools/fig13/wall_figure.py` → `relation.png` | — | panels A–D | `notes/fig13/runs/r2/film-wall.json` |
| Live page (prototype) | `tools/fig13/gift/fractal-live.html` | — | stored 64-bit map to 958 s plus live WebGPU zoom, probe, proof | `notes/fig13/runs/r2/live-tiles-3000.json`, `live-tests-958.json` |
| The watch runs | `tools/fig13/gift/fractal-watch.html` (storyboard `collection/mother/growth-film-storyboard.md`) | 141 s, 60 fps | the map grown by a clock hand: fast chaos first, slow fringes last; wall and floor | data `notes/fig13/runs/r2/film-watch.json`; MP4 final cut `notes/fig13/runs/r2/film-watch-v3.json` (v1, v2 kept: `film-watch-v1.json`, `film-watch-v2.json`), rendered on Kaggle CPU (`fig-13-film-watch` v1–v3) |

## 5. Tools (one line each; all in `tools/fig13/` unless stated)
- `kaggle_fractal_deep.py`: the main Kaggle kernel (maps, windows, rings, sheets, tails); `kaggle_sweep.py`: shape sweeps.
- `fractal_deep_post.py`, `sweep_post.py`: download, check, merge, store, paint with read-back, film, 3-D stack.
- `watch_scale.py`: the colour scale. `live_data.py`: tiles for the live page.
- `film_shapes_data.py`, `film_strobe_data.py`, `wall_data.py`, `wall_figure.py`: data and checks behind the films.
- `one_compare.py`: Kaggle against CPU, start by start. `sweep_shape1.py`: the CPU copy of 'one'.
- `notes/fig13/fractal-time/r2_store.py`: upload to R2 with read-back; `notes/fig13/runs/gallery.py`: writes `PLOTS.md`.
- `notes/fig13/borders/border_from_stored.py`: box counting with local slopes.
- `notes/fig13/live/precision_test.py`, `mixed_test.py`, `delta_test.py`: float32 and mixed-precision tests for the live page.

## 6. Findings
- Fact: the map is not two-valued. Most chaos is fast (eye: 31.0 % parted by 10 s, 42.1 % by 958 s), but the edges of calm islands part
  late: the amber-to-yellow fringes exist only with a watch of 300 to 3000 units. Handle: `eye_t_3000.npy`, counts in
  `collection/mother/growth-film-storyboard.md` section 5.
- Fact: a short watch fakes structure. A1's black stripes and its box dimension 1.68–1.71 came from the 31.9 s watch (v3: 99.77 % part within
  95.8 s). Handle: `RUNS.md` rows ft1, v3.
- Fact: the left-swinging half of the kick map, drawn with p₂ across and E up, is the plane θ₂ = 0 of (θ₂, p₂, E); the leaf at 91.06 J meets it
  on one line, with the same verdict on 98.0–98.2 % of that line; the eye on the wall agrees with run r1 on 97.8 %; the right-swinging half is
  the mirror image (99.95 % same verdict). Handle: `tools/fig13/wall_data.py`, `data.json` keys `leaf_vs_wall`, `eye_on_wall`, `mirror`.
- Fact: box counts of the border bend (local slope 1.2 → 1.8), so no dimension is claimed from them. Handle: `border_from_stored.py`.
- Fact (daughter session, runs z3 + z4, 6 Dec): z4, ten times finer inside z3's most mixed block, agrees with z3 on all 19,800 shared
  starts. z3's noise-like pixels resolve into straight stripes of many widths, and the flip share f(k) of z3 and z4 lies on one power law:
  α ≈ 0.47 along φ over 2.5 decades (0.1 to 30 z3 pixels), α ≈ 0.40 along E until it saturates. So D = 2 − α ≈ 1.55 ± 0.05: the island
  border is fractal over at least 2.5 decades. Still open: the cut dimension is not flat, so α = 1 − D_cut is not met. Handle: `RUNS.md`
  rows z3, z4; `notes/fig13/runs/r2/kaggle-z4.json` (pictures `z3z4_join.png`, `z4_zoom4_fixed.png`); `daughter/INDEX.md` section 6.
- Fact: 32-bit GPU arithmetic gives a wrong map (88 % vs 40 % parted); a double-single main motion with a 32-bit difference gives 99.65 % the
  same verdict. Handle: `notes/fig13/live/*.json`.
- Inference: t* ≈ ln(1000)/σ, so the map is a finite-time Lyapunov exponent map read backwards. Not yet checked kick by kick.

## 7. Open items, and what waits for Numa's yes
- The growth film is built (6 Dec); it waits for Numa's verdict before it goes anywhere.
- A 3000-unit tail for the λ and μ sweeps (they watched 100 units, so their colours stop at orange): needs a yes and a run card.
- Other floors than 91.06 J (only that leaf is computed): a Kaggle run.
- A 4K version of the films, rendered on Kaggle: only when the current work is done (Numa, 5 December).
- The live page is a prototype; it is not on the site.

## 8. Suggested content for the subpage (for the organiser; Numa decides)
1. The question: how long does a hair's difference take to matter? The pendulum, the twin, the stopwatch.
2. The eye at 958 s, with its colour bar and a click-to-pin probe that reads the stored t*.
3. The growth film (when built): the map lit in the order the twins part.
4. The wall and the floor: where the kick map sits among all motions (film and still figure).
5. The shapes: the map changing with mass and length ratios.
6. How we know: the runs, the checks (GPU = CPU, read-backs), and the data links.
