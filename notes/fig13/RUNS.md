# Fig. 13 parting-time fractal: every computation, in one place

Branch `fig13-fractal-time`. Written 5 December 2026. Keep it current: one row per computation, added when it starts, completed when it ends.

## How to read the data
- Arrays and media live in Cloudflare R2 (bucket `phyein-usul-runs`), served at `https://phyeinusul.com/r2/<key>`. Send a User-Agent header;
  R2 sends no CORS header. Each group has an index in the repository listing every key with its size and SHA-256.
- The keys of runs that once lived only in a session scratchpad (5 December 2026) are under `data/fig13/fractal-time/runs/`. Their indexes
  are in `notes/fig13/runs/r2/<group>.json` and were written by `notes/fig13/runs/store_all.py`, which uses `notes/fig13/fractal-time/r2_store.py`:
  no key is overwritten, and every upload is read back and compared.
- Common physics of every run: two equal uniform rods, m = 1 kg, l = 1 m, g = 9.8 m/s²; twin θ₁ + 1e-4 rad; threshold 0.1 in the 4-D gap
  (some runs also 0.01 and 1); RK4 at h = 0.05/120 s ("step h") or 2h ("step 2h"), float64. Unit √(l/g) = 0.31944 s:
  10 / 30 / 100 / 300 / 1000 / 3000 units = 3.19 / 9.58 / 31.9 / 95.8 / 319 / 958 s.
- Stored formats:
  - **`tsteps`**: int32, first step at which the gap reached each threshold, −1 = not within the watch; t* = tsteps × step.
  - **`gapmax`**: float32, the largest gap up to each checkpoint.
  - **`*_tstar*.npy`**: float32 seconds.
  - **Grids**: row 0 = largest p₂, column 0 = smallest p₁, pixel centre = centre + ((i + ½)/N − ½) × extent.
- The colour scale used everywhere since 5 December: `tools/fig13/watch_scale.py`, warm OKLCH (dark red 0.3 s, red 3 s, orange 20 s, amber 96 s,
  light amber 300 s, pale yellow 958 s; black = not parted). **Amber to pale yellow appear only with a watch of 300 to 3000 units.** Older rows say blue/green/yellow for the same seconds.

## 1. GPU runs on Kaggle (two T4, about 5.25e8 pendulum steps a second; one T4 2.6e8)

| Run | Notebook, version | When (Berlin) | Kernel | What | Key result | Data in R2 (index) |
|---|---|---|---|---|---|---|
| A1 | `fig-13-divergence-time-and-ratio-study` v1 | 2 Dec 23:09 → 3 Dec 02:21, 11,628 s | `kaggle_ratio_study.py` | map 3840×2160, eye 3840×2160, six zooms 1920×1080; step h; 100 units; thresholds 0.01/0.1/1 | never within 31.9 s: map 90.6 %, eye 61.2 %; GPU = CPU on 1,024 kicks | `runs/r2/kaggle-A1.json` (also private Kaggle dataset `numakoudsie/fig13-divergence-time-fractal` v2) |
| ft1 | derived from A1 (gap 0.1 slices) | 3 Dec | — | t* in seconds for map, eye, zooms; uncertainty measures | box dimension of zooms 1.68–1.71 is the watch's edge, not a physical border (deep finding 1) | `runs/r2/kaggle-ft1.json`; film MP4 `fractal-time/kaggle-run-r2-index.json` |
| A2 | `fig-13-fractal-time` v2 | 3 Dec 02:22 → 05:06, 9,876 s | `kaggle_fractal_time.py` | map 1920×1080, eye, six zooms; t* and Heyl's flip time | t* identical to A1 in every pixel; eye: 54.6 % flip but never part | `runs/r2/kaggle-A2.json` (also in the private dataset) |
| v3 | `fig-13-fractal-time` v3 | 3 Dec 06:40 → 06:58, 1,088 s | `kaggle_fractal_deep.py` | A1's zoom 4 at 3840×2160, step 2h, 300 units; E0 check of 4,096 CPU kicks | A1's black stripes were the short watch: 99.77 % part within 95.8 s | `runs/r2/kaggle-v3.json` |
| v4 | `fig-13-fractal-time` v4 | 3 Dec 07:01 → 07:49, 2,897 s | `kaggle_fractal_deep.py` | **the eye**: centre (0, 0), 28.8 × 16.2, 3840×2160, step 2h, 300 units | not parted within 95.8 s 58.90 %; t* median 5.76 s | `runs/r2/kaggle-v4.json` |
| t1 | `fig-13-fractal-tail` v1 | 3 Dec 10:54 → 11:34, 2,376 s | `kaggle_fractal_deep.py` | the 523,947 eye kicks not parted at 300 units with a parted kick within 8 px, to **3000 units** | of the eye: 0.729 % part 96–300 s, 0.266 % 300–958 s (the green and yellow) | `runs/r2/kaggle-t1.json` |
| v5 | `fig-13-fractal-time` v5 | 3 Dec 10:00 → 12:40, 9,593 s | `kaggle_fractal_deep.py` | three nested border windows, widths 1, 1/8, 1/64, 3840×2160, 300 units | each ~50 % parted at 95.8 s; medians 42, 69, 79 s; the black near the border is slow chaos | `runs/r2/kaggle-v5.json` |
| t2 | `fig-13-fractal-tail` v2 | 3 Dec 17:22 → 18:49, 5,176 s | `kaggle_fractal_deep.py` | border windows 3 and 2: every second kick not parted at 300 units, to **3000 units** | parted at 95.8 / 319 / 958 s: border3 50.1 / 87.3 / 90.7 %, border2 50.1 / 79.1 / 82.4 % | `runs/r2/kaggle-t2.json` |
| s1 | `fig-13-fractal-tail` v3 | 3 Dec 21:49 → 22:26, about 2,230 s | `kaggle_fractal_deep.py` (`sheet_grid`) | **the leaf**: Poincaré section θ₁ = 0 at E = 91.06 J, branch −1, 3840×2160, to 1000 units | 8,062,820 reachable points; 95.9 % parted within 319 s; island on the mirror line up to 0.17 rad wide | `runs/r2/kaggle-s1.json` |
| lam48 | `fig-13-fractal-tail` v4 | 5 Dec 02:11 → 03:42, 5,457 s | `kaggle_sweep.py` SWEEP=lam48 | 48 frames, length ratio λ = 0.25…4 (log), μ = 1; kick map 960×540 on spin/fold axes (R = √(4 E_top)) and angle map 720×720; **100 units only (colours to mid blue)**; step 2h | 96/96 frames; GPU = CPU identical on 256 starts of each kind; kick map parted 9.7 % at λ = 0.25, 23.2 % at λ = 1.56, 19.9 % at λ = 4 | `runs/r2/kaggle-lam48.json`; pictures, MP4s, 3-D stack `runs/r2/sweeps-pictures.json` |
| mu48 | `fig-13-fractal-time` v6 | 5 Dec 02:11 → 03:39, 5,263 s | `kaggle_sweep.py` SWEEP=mu48 | 48 frames, mass ratio μ = 0.25…4, λ = 1; same grids; **100 units only** | 96/96 frames; GPU = CPU identical on 256 starts of each kind | `runs/r2/kaggle-mu48.json`; pictures `runs/r2/sweeps-pictures.json` |
| one | `fig-13-fractal-tail` v5 | 5 Dec 05:30 → | `kaggle_sweep.py` SWEEP=one | μ = λ = 1 exactly, kick 960×540 and angle 720×720, 100 units (the films' starting frame; also computed on the CPU in parallel, `tools/fig13/sweep_shape1.py`) | OUTPUT LOST: checked 5 Dec 18:5x Berlin, the notebook was reused for z1–z3 (v6–v8) before v5's files were downloaded; Kaggle's API returns only the latest version's output (a version field is ignored, tried). CPU copy stored: `runs/r2/one-cpu.json`. Rerun done 6 Dec: see row one-r | — |
| one-r | `fig-13-one` v1 (own notebook) | 6 Dec 01:05 → 01:08 Berlin, 166 s | `kaggle_sweep.py` SWEEP=one | rerun of 'one' (μ = λ = 1, kick 960×540, angle 720×720, 100 units) after v5's output was lost | in-run GPU = CPU on 256 starts of each kind, identical; against the stored CPU copy: angle map identical on all 518,400 starts, kick map identical on 518,399 of 518,400, the one other start (row 506, col 647) parts one step (0.83 ms) earlier on the GPU (17.1142 vs 17.1150 s), a threshold crossing within rounding; same verdict everywhere; parted 20.13 % (kick), 74.73 % (angle) | `runs/r2/kaggle-one.json`; comparison `runs/one/kaggle-vs-cpu.json` |
| r1 | `fig-13-fractal-time` v7 | 5 Dec 05:02 → 06:37 Berlin, 5,649 s | `kaggle_fractal_deep.py` VERSION r1 (job kind `rings`), commit 17db60b | **the energy stack of kicks (the Christmas trees)**: rings 0…200 J every 0.1 J (2,001) and 200.5…600 J every 0.5 J (800) × 2,048 spin/fold angles; pass A to 300 units, tail (556,390 + 128,969 starts) to 3000 units; step 2h | GPU = processor identical on 1,024 kicks; K(p) = E to 1.8e-15; same verdict as the CPU preview on 99.97 % of 205,312 shared starts. Share of a ring that parts within 958 s: 73 % at 10 J, 96 % at 22.5 J, 50 % at 80 J, 19 % at 120 J, 8.4 % at 200 J, 6.3 % at 300 J, 5.1 % at 400 J, 4.6 % at 500 J, 4.3 % at 600 J: still falling, more slowly | `runs/r2/kaggle-r1.json`; pictures `runs/r2/kaggle-r1-pictures.json`; 3-D views `runs/r2/kaggle-r1-3d.json`. High-energy fall-off fitted 6 Dec (`bigstructure/falloff_fit.json`): best a + c E^-b with a = 3.6 %, b = 1.73 on 150…600 J; the floor may be shear parting of regular motions, not chaos (untested) |
| z1 | `fig-13-fractal-tail` v6 | 5 Dec 12:17 → 13:00 Berlin, 2,320 s | `kaggle_fractal_deep.py` VERSION z1 (rings with a φ window), commit 4b31e0d | zoom 1 into the energy stack: E 85…135 J (1,200 rows) × φ 38…58° (1,920 columns), 2,304,000 starts; 300 units, tail (332,764 starts) to 3000 units | GPU = processor on 1,024 kicks; K = E to 1.6e-15; tail consistent; same 95.8 s verdict as the CPU zoom 1 on 99.9996 % of 256,000 shared starts; 40.3 % parted within 95.8 s, 106,673 more in the tail; fingers split into thinner fingers with pale late-parting fringes | `runs/r2/kaggle-z1.json` |
| z2 | `fig-13-fractal-tail` v7 | 5 Dec 14:23 → 15:40 Berlin, 4,562 s | `kaggle_fractal_deep.py` VERSION z2 | zoom 2: E 101.67…111.67 J × φ 41.33…45.33°, 1,920 × 3,072 = 5,898,240 starts; 300 units, tail (879,255 starts) to 3000 units | GPU = processor on 1,024 kicks; K = E to 1.5e-15; tail consistent; parted 28.5 % within 95.8 s, 41.3 % within 958 s; 85 % of the tail parted, so the 8-grid-point tail is too narrow at this resolution (black beside the fingers may be unfollowed, not calm) | `runs/r2/kaggle-z2.json` |
| z3 | `fig-13-fractal-tail` v8 | 5 Dec 16:08 Berlin, 4,555 s | `kaggle_fractal_deep.py` VERSION z3 (`tail_all`) | zoom 3: the right edge of the black tree island, E 25…36 J × φ 88.5…97.5°, 1,100 × 1,800 = 1,980,000 starts; 300 units, then every start not parted (900,293) to 3000 units | GPU = processor on 1,024 kicks; K = E to 1.1e-15; tail consistent; 54.5 % parted within 95.8 s, 47,491 more by 958 s. **Fractal test**: uncertainty fraction f(k) ∝ k^α with α = 0.44–0.64 (φ: 0.485, E: 0.502 over k = 1…128, local slopes in the plot): the island border is not smooth; box dimension D = 2 − α ≈ 1.5. **Revised 6 Dec** (`fractal_tests.py`, with controls): the whole-range fit can be faked by many smooth stripes; the local slope is flat at 0.39–0.47 only for k = 1…16 (1.2 decades), D ≈ 1.55 ± 0.1, not proven (`runs/r2/z3-fractal-tests.json`) | `runs/r2/kaggle-z3.json` |
| z4 | `fig-13-fractal-tail` v10 (v9 never ran) | 6 Dec, queued 01:19, ran about 04:13 → 05:49 Berlin, 5,762 s | `kaggle_fractal_deep.py` VERSION z4 (`tail_all`), commit d89b509 | zoom 4: ten times finer than z3 inside its most mixed block, E 32.155…33.254 J every 0.001 J × φ 94.3525…95.252° every 0.0005°, 1,100 × 1,800 starts; 300 units, then every start not parted (1,346,696) to 3000 units | GPU = processor identical on 1,024 kicks; K = E to 1.1e-15; tail consistent (0 tail partings inside 95.8 s); same 958 s verdict as z3 on 100 % of 19,800 shared starts (t* to one step on 99.95 %); parted 32.0 % by 95.8 s, 61.7 % by 958 s. z4 (10× finer, most mixed z3 block): the noise-like z3 pixels resolve into straight stripes of many widths; f(k) of z3 and z4 join into one power law: along φ α ≈ 0.47 from 0.1 to 30 z3 pixels (2.5 decades), along E α ≈ 0.40 until f saturates; local α across 0.42–0.45 for k = 1…16 z4 pixels at 958 s and 319 s. D = 2 − α ≈ 1.55 ± 0.05. Open: the cut dimension is not flat (local 0.23–0.93), so α = 1 − D_cut is still not met; at watches ≤ 95.8 s the z4 block looks different (few partings yet) (`bigstructure/fractal_tests.py`, `bigstructure/z3z4_join.py`) | `runs/r2/kaggle-z4.json` |

Earlier, separate study: the mother session's ratio study, 81 maps over μ × λ (and 16 more), runs `fig-13-ratio-study-maps` v1–v3.
Data are at `data/fig13/ratios/2026-12-03/`, index `public/data/fig13/ratios/index.json` (on main), and notes in `notes/fig13/ratio-study/`.

## 2. Merged and derived arrays (from the runs above; R2 indexes in `notes/fig13/runs/r2/`)

| File | Made by | What | Index |
|---|---|---|---|
| `eye_t_3000.npy` | merge v4 + t1 (`fractal_deep_post.py merge`) | eye t* in s to 958 s, 3840×2160, −1 = not parted (kicks off the border followed to 300 units only) | `derived-deep.json` |
| `border1_t.npy`, `border2_t.npy`, `border3_t.npy` | v5 | border windows, t* in s, 300 units, 3840×2160 | `derived-deep.json` |
| `border2_t3000.npy`, `border3_t3000.npy` | merge v5 + t2 | 1920×1080 sub-grid, t* to 958 s | `derived-deep.json` |
| `z4_t.npy`, `cut_z4_h*.npz`, `cut_summary.npy` | v3; `deep/cut.py` | zoom 4 long watch; the line test of finding 1 (3,072 kicks, h and h/2) | `derived-deep.json` |
| `watch-*.html`, `readback_borders.json` | `watch_viewer.py` | slider viewers (6 watches) and their pixel read-back proof | `derived-deep.json` |
| `deep/indicator/*` | `deep/indicator_cpu.py` (CPU) | chaos indicators: classification, Jacobians, shadowing, laws; note `deep/indicator.md` | `derived-indicator.json` |
| `deep/longwatch/*` | `deep/longwatch_cpu.py` (CPU) | gap growth for offsets 1e-8…1e-2, MEGNO, κ, pilots; note `deep/longwatch.md` | `derived-longwatch.json` |
| `deep/num/*` | kernel unit tests | threshold, never, hit cases | `derived-num.json` |
| `leaf/sheet_E91_4k_t.npy`, `section_E91_480.npz` | s1; `deep/leaf.py` (CPU) | the leaf's t*; CPU section at 480 px; note `deep/leaf.md` | `derived-leaf.json` |
| `ratio/angle_map.npz`, `wind_eye.npz`, `itin_eye.npz`, `out/rescaled.npz` | `notes/fig13/master/*.py` (CPU) | angle map, winding families, itinerary, the 81-map stack rescaled | `derived-master.json` |
| `shell3d/energy-shell-8J.mp4` | `master/shell3d.py` | energy shell at 8 J in 3-D | `derived-shell3d.json` |
| `bigspace/X/*` | `master/bigspace/xperiodic.py`, `xstability.py` | the X as two periodic families, their stability | `derived-bigspaceX.json` |
| live tiles (300 units) | `tools/fig13/live_data.py` (first version) | stored layer of the live page | `live-tiles.json` |
| live tiles (3000 units) | `tools/fig13/live_data.py` | v4 + t1 eye, v5 border1 (300 only), v5 + t2 borders 2 and 3; codes ≥0 step, −1 together at watch, −4 not followed past 95.8 s | `live-tiles-3000.json` |
| pictures | painters | `pictures-deep.json` (eye, borders, zooms, 300 vs 3000 units), `pictures-ft1.json` | — |

Already in R2 before 5 December:
- `fractal-time/cpu-run-2dec/r2-index.json` (the CPU run of 2 December).
- `fractal-time/kaggle-run-r2-index.json` (the 141 s film).
- `fractal-time/deep/media/film-sheet-r2-index.json` (the film "One line of a larger picture", 148 s, and its assets).
- `master/plots-r2-index.json` (23 plots).
- `master/plots/plots-r2-index.json` (61 plots of sets A–F).
- `master/bigspace/bowls-r2-index.json` (the two faces of one energy, 3-D, MP4).
- `master/bigspace/interactive-r2-index.json` (Plotly page).
- `master/bigspace/plots-r2-index.json`.

## 3. CPU experiments (in the session container; results as JSON in the repository)

| Script | Result file | What it found |
|---|---|---|
| `master/overlay.py`, `slices.py` | `master/results-2026-12-04.json` | the 81 maps on energy/E_top and kick direction: walls universal; streaks at u = ±1; pupil edge K/min(2U) median 1.05; calm bay at 1.23 E_top; λ is the main knob |
| `master/itinerary.py` | `itinerary-results.json` | tube borders are not the blue border (chance level 4.9 %) |
| `master/winding.py` | `winding-results.json` | 91 % of black is settled winding; blue lies on borders between winding families |
| `master/angle_map.py` | `angle-map-results.json` | release from rest: parted below 9.8 J 19 %, 9.8–29.4 J 95 %, above 29.4 J 100 % |
| `master/bigspace/xperiodic.py`, `xstability.py` | `xperiodic.json`, `xstability.json` | in-phase family to 35.9 J (stable to 22.4 J), anti-phase to 38.8 J (stable to 8.23 J); stable kicks 100 % black |
| `master/bigspace/gravity_scaling.py` | (in the note) | gravity is a unit: bit-identical under g' = s g |
| `master/bigspace/bowls3d.py`, `faces_plotly.py` | `share_vs_energy.json` | share parted per energy: kicks 50 % at 9.5 J, 96 % at 22.5 J, 66 % at 59.5 J; releases 100 % from 23.5 J; the 3-D stack of faces (Christmas trees) |
| `master/plots/A–F` (workflow of 12 agents with checkers) | each folder's JSON | chaos onset 4.24 J; long blue runs separate families 56–83 %; −ln law only rough (γ ≈ 0.47–0.54); λ carries 75–92 % of the variation |
| `bigstructure/rings_cpu.py`, `paint_rings.py`, `tree_pyvista.py`, `plotly_rings.py`, `crosscheck_eye.py` (big-space session, 5 Dec 03:45 → 04:58 Berlin; pass A 922 s, pass B 3,476 s) | `bigstructure/rings-preview.json`; arrays and pictures in R2, index `bigstructure/rings-preview-r2-index.json` (29 files; red repaint, 13 more: `bigstructure/rings-preview-red-r2-index.json`) | CPU preview of the 3-D energy stack: kicks on whole energy rings 0…200 J every 0.5 J × 512 spin/fold angles (205,312 starts), step 2h; every start to 300 units, tail of 58,807 starts to 3000 units (2,355 parted there). Share of a ring that parts within 958 s: 0.8 % at 5 J, 75 % at 10 J, 95 % at 22.5 J, 87 % at 40 J, 51 % at 80 J, 19 % at 120 J, 11 % at 150 J, 8 % at 200 J: the tree narrows to four thin trunks, no base up to 200 J. Against the stored GPU eye (v4 + t1) on 79,872 shared starts below 77.76 J: same verdict 99.1 %, ring shares within 0.02. |
| `bigstructure/rings_cpu.py W` (big-space session, 5 Dec 05:07 Berlin →) | pass A stored: `bigstructure/zoom1-r2-index.json` | zoom 1 into the energy stack, the fingers left of the 60° trunk: E 85…135 J (400 rows, 0.125 J) × φ 38…58° (640 columns, 0.031°), 256,000 starts; 300 units, then the tail to 3000 units: the tail died at 10.9 % when the container restarted (partial results were in memory only; lesson: long runs must checkpoint); replaced by z1 |
| (zoom 1 on Kaggle) | see section 1, row z1 | the CPU tail of zoom 1 died at 10.9 % when the container restarted (about 05:42 Berlin); replaced by run z1 on Kaggle |
| `notes/fig13/live/precision_test.py`, `mixed_test.py`, `delta_test.py` | the `.json` beside each | 32-bit fails (88 % vs 40 % parted); delta method + double-single main motion: 99.65 % same verdict at border3, 300 units |

## 4. Browser computation (prototype, not on the site)
- `tools/fig13/gift/fractal-live.html`:
  - stored 64-bit layer to 958 s, live WebGPU layer, proof panel;
  - serve with `python3 -m http.server` from the repository root, so the relative paths `../../../public/fonts` and `fractal-live/` resolve;
  - `fractal-live/` is a git-ignored link: fill it from R2 (`live-tiles-3000.json`) or with `tools/fig13/live_data.py`.
- Measured with the software GPU SwiftShader in headless Chromium (results in `notes/fig13/fractal-time/deep/state.md`):
  - double-single arithmetic accurate to 2e-15;
  - border3, 300 units, 256 kicks: GPU against stored, same verdict 256/256, identical step 240/256, at most 3 steps apart;
  - 64-bit JavaScript against stored: 256/256 identical.

Processed with `tools/fig13/sweep_post.py` (check, store, paint with read-back: all 192 frames identical; MP4s; 3-D stacks). A tail run to 3000 units for full colours waits for Numa's yes.

## 5. Films
| Film | Page | Length | Stored |
|---|---|---|---|
| "How long until the twins part?" (A1 data) | `tools/fig13/gift/fractal-time.html` | 141 s | `fractal-time/kaggle-run-r2-index.json` |
| "One line of a larger picture" (the leaf) | `tools/fig13/gift/fractal-sheet.html` | 148 s | `fractal-time/deep/media/film-sheet-r2-index.json` |
| The two faces of one energy (3-D) | `master/bigspace/bowls3d.py` | short | `master/bigspace/bowls-r2-index.json` |
| "Two crowds at one energy" (big-space session) | `tools/fig13/gift/crowds.html` (data `crowds.json` from `crowds_data.py`) | 80 s | `runs/r2/films-crowds-ellipse.json`; not judged by Numa, not on the site |
| "The breathing ellipse" (big-space session) | `tools/fig13/gift/ellipse.html` | 49 s | `runs/r2/films-crowds-ellipse.json`; fixed 6 Dec (v3, trail thicker and brighter, 9/9 checks): `runs/r2/films-dome-ellipse-fixed.json`; not judged by Numa |
| "The fixed dome" (big-space session) | `tools/fig13/gift/dome.html` | 78 s | `runs/r2/films-fixed-dome.json`; fixed 6 Dec (v2, label below the title, 13/13 checks): `runs/r2/films-dome-ellipse-fixed.json`; not judged by Numa |
| "What a trajectory is" v1 (big-space session) | `tools/fig13/gift/trajectory.html` | 160 s | `runs/r2/films-what-a-trajectory-is-v1.json`; superseded by v2 (readouts overflowed, θ₂ unwrapped) |
| "What a trajectory is" v2 (big-space session) | `tools/fig13/gift/trajectory.html` | 160 s, 12 scenes | `runs/r2/films-what-a-trajectory-is-v2.json`; 23/23 checks pass; sent to Numa 6 Dec, not yet judged, not on the site |
| "Islands in a sea" (big-space session) | `tools/fig13/gift/islands.html` | 199 s, 13 scenes | `runs/r2/films-islands.json` (render `fig-13-films-islands` v4, 26/26 checks); SUPERSEDED 7 Dec by "One pendulum, one ruler" (errors V1–V7 in `notes/fig13/collection/islands-film/VERIFICATION.md`) |
| **"A ruler for the pendulum"** (big-space session, 8 Dec): the rework, 40 scenes, algebra computed on screen, Jacobi metric worked through | `tools/fig13/gift/ruler.html` (data `runs/r2/islands-film-data-v4.json`, Kaggle `fig-13-islands-film-data` v4, 37/37) | 543 s, 40 scenes | rendered LOCALLY in headless Chromium, 8 Dec (16 290 frames, 4 parts, no script errors; libx264 crf 18): `media/fig13-films/09-a-ruler-for-the-pendulum.mp4` on branch `fig13-fractal-time`, R2 index `runs/r2/films-ruler.json`; on the site as film 13 (`simulations/fig13/ruler.html`, main 51e6a9e); 57 page checks pass. The Kaggle render `fig-13-films-ruler` v1 is NOT used (Numa: no rendering on Kaggle) |
| "One pendulum, one ruler" (big-space session): ellipse + dome + islands combined and corrected, Jacobi metric act | `tools/fig13/gift/islands-combined.html` (data `islands_combined.json`) | 365 s, 23 scenes | `runs/r2/films-combined.json` (v1 `runs/r2/films-combined.json`; v2 `runs/r2/films-combined-v2.json`, 40/40 checks, readouts measured on every 10th frame); not judged by Numa, not on the site |

## 6. Kaggle CPU runs of the big-space session, 6–7 December (topology, control, film data)

| Run | Notebook, version | Script | What | Key result | Data in R2 (index) |
|---|---|---|---|---|---|
| topology | `fig-13-topology` v3 | `tools/fig13/kaggle_topology.py` | 40 J: strobe section of 2 kicks + 288 strobe starts × 600 s, twin rates, Jacobi curvature (sympy, 1024²), geodesic check, film series | 37 island, 253 sea; geodesic vs path 3.0e-5 rad; JLC rate / twin rate median 0.997 over the sea (a check, V2); twin of unwrapped angles reads islands up to 0.04 /s (limitation, classification unaffected) | `runs/r2/topology-40J.json` |
| control v2 | `fig-13-control` v2 | `tools/fig13/kaggle_control.py` | transfer top island → bottom island with two strobe kicks | 0/336 caught: a bug (a try ended at its first crossing gap) | (not stored; superseded) |
| control v3 | `fig-13-control` v3 | same, gap bug fixed | the same, T_wait 3000 s | 35/336 caught and held 600 s; 0 without the entry kick. Withdrawn: "7.00 vs direct 9.51" (no one-kick route from the calm state; per success 10.7 counting failures). Defects: unwrapped twin, energy drift −0.097 J | `runs/r2/control-40J.json` |
| control v4 | `fig-13-control` v4 | same, wrapped twin, energy restored per landing, 2400 s hold test, fair cost | the same | 30/336 caught and held 600 s, all 30 held 2400 s (wrapped twin ≤ 0.0049 /s); 0 without the entry kick; no one-kick route from any of the 40 calm exit points; impulse per success 12.34 (working kicks, failures counted), 51.5 (all tries); fastest catch 41 s, median wait 1689 s | `runs/r2/control-40J-v4.json` |
| film data | `fig-13-islands-film-data` v2 | `tools/fig13/kaggle_islands_film_data.py` | every number of the combined film from one source (topology v3) | 31/31 checks (sympy algebra, meaning of p₁+p₂ and p₂, Brioschi K, Floquet trace 0.40, bottom island −159.8 turns/60 s); identical to the local smoke run; v1 failed (site answered Python's user agent with 403) | `runs/r2/islands-film-data.json` |
