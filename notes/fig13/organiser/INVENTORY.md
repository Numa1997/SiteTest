# Fig. 13 inventory: everything in R2 and where it is shown

Written 9 December 2026 by the organiser thread from a full listing of the bucket `phyein-usul-runs`
under `data/fig13/` (GitHub Actions run 48409984956, branch film-transit-organiser-survey-213049, which deleted itself).
Links read `https://phyeinusul.com/r2/<key>`.

- Keys: 5675, 9.66 GB. Every key is covered by an index file on main (checked by a script: 0 uncovered).
- Index files: `notes/fig13/runs/r2/*.json`, plus older `*r2-index.json` files under `notes/fig13/` and the ratios index
  `public/data/fig13/ratios/index.json` (an index, not data).
- Indexes brought to main on 9 Dec: eye-in-time-film (now lists v2, v3, v4, stills and test sheets), eye-in-time-preview,
  fig13-scale-test, fig13-scale-v2, kaggle-canti48, kaggle-eyetime1, sweeps-curves-canti48, sweeps-films-canti48,
  kaggle-full-tails-r200 and kaggle-trunk-edge-w1 (the two recovered GPU sets), and the GPU audit (`notes/fig13/gpu-audit/`).
- Indexes written on 9 Dec: eye-live-v1, sweeps-yr, sweeps-v2-checks, scale-tests-shape-slider.

## Shown on the page (phyeinusul.com/simulations/momentum-spirographs)

| index | keys | MB | prefix | where |
|---|---:|---:|---|---|
| `eye-in-time-film.json` | 18 | 312.6 | `data/fig13/fractal-time/2026-12-08/eye-in-time/` | v4 film + still in section 54 (approved by Numa 12 Dec 2026); v1-v3 and preview not shown |
| `eye-live-v1.json` | 274 | 1049.2 | `data/fig13/fractal-time/eye-live/v1/` | Station eye-live (stream/, stream1024/); section 54 from 9 Dec |
| `fig13-scale-v2.json` | 3 | 0.9 | `data/fig13/scale-tests/2026-12-08/` | Colour scale read by shapes.html and eye-live.html |
| `film-c.json` | 1 | 191.1 | `data/fig13/fractal-time/2026-12-07/film-c/fig13-a-swing-you-cant-predict.mp4` | Page top (#start) and film 15 (watch-wall.html?which=c) |
| `film-combined.json` | 3 | 72.9 | `data/fig13/fractal-time/runs/film-combined/` | Film 14 and Part V (watch-wall.html, films panel) |
| `films-ruler.json` | 1 | 53.1 | `data/fig13/fractal-time/2026-12-08/films-ruler/09-a-ruler-for-the-pendulum.mp4` | Film 13 (films panel) |
| `kaggle-canti48.json` | 51 | 99.6 | `data/fig13/fractal-time/runs/kaggle/canti48/` | Figure 53.1 data (section 53, read by tools/fig13/organiser/curve_b.py) |
| `kaggle-full-tails-r200.json` | 8 | 47.9 | `data/fig13/fractal-time/runs/kaggle/full-tails-r200/` | Section 50 (wall to 958 s), numbers only |
| `kaggle-trunk-edge-w1.json` | 14 | 20.2 | `data/fig13/fractal-time/runs/kaggle/trunk-edge-w1/` | Section 50 (trunk edge), numbers only |
| `sweeps-curves-canti48.json` | 49 | 10.5 | `data/fig13/fractal-time/runs/sweeps-curves-canti48/canti48/` | Figure 53.1 (curve B fractions) |
| `sweeps-films-canti48.json` | 2 | 69.9 | `data/fig13/fractal-time/runs/sweeps-films-canti48/` | Figure 53.2, section 53 (curve B film) + contact sheet link |
| `sweeps-v2-previews.json` | 477 | 5.9 | `data/fig13/fractal-time/runs/sweeps-v2-previews/` | Station #shapes (shapes.html, previews) |
| `sweeps-v2.json` | 482 | 70.3 | `data/fig13/fractal-time/runs/sweeps-v2/` | Station #shapes (shapes.html, maps) |
| `index.json` | 202 | 366.4 | `data/fig13/ratios/2026-12-03/` | Station #ratios (fig13-ratios.js) |

Films 1 to 12 in the films panel are drawn live by their pages (public/simulations/fig13/*.html); they have no R2 file.

## Indexed, not shown

Kept on purpose: raw Kaggle output, derived arrays, working pictures, superseded films. Each stays in R2 once and stays indexed.

| index | keys | MB | prefix | note |
|---|---:|---:|---|---|
| `runs/r2/borders.json` | 2 | 1.1 | `data/fig13/fractal-time/runs/borders/` |  |
| `runs/r2/control-40J-v4.json` | 2 | 1.0 | `data/fig13/fractal-time/2026-12-07/control-v4/` |  |
| `runs/r2/control-40J.json` | 2 | 1.1 | `data/fig13/fractal-time/2026-12-06/control-v3/` |  |
| `runs/r2/derived-bigspaceX.json` | 7 | 2.5 | `data/fig13/fractal-time/runs/derived/bigspace/X/` |  |
| `runs/r2/derived-deep.json` | 23 | 200.3 | `data/fig13/fractal-time/runs/derived/deep/` |  |
| `runs/r2/derived-full.json` | 3 | 33.2 | `data/fig13/fractal-time/runs/derived/full/` |  |
| `runs/r2/derived-indicator.json` | 60 | 4.4 | `data/fig13/fractal-time/runs/derived/deep/indicator/` |  |
| `runs/r2/derived-leaf.json` | 9 | 52.8 | `data/fig13/fractal-time/runs/derived/leaf/` |  |
| `runs/r2/derived-longwatch.json` | 51 | 41.8 | `data/fig13/fractal-time/runs/derived/deep/longwatch/` |  |
| `runs/r2/derived-master.json` | 13 | 21.0 | `data/fig13/fractal-time/runs/derived/master/` |  |
| `runs/r2/derived-num.json` | 38 | 0.1 | `data/fig13/fractal-time/runs/derived/deep/num/` |  |
| `runs/r2/derived-shell3d.json` | 2 | 2.6 | `data/fig13/fractal-time/runs/derived/shell3d/` |  |
| `runs/r2/fig13-scale-test.json` | 3 | 0.8 | `data/fig13/scale-tests/2026-12-08/` |  |
| `runs/r2/film-combined-data.json` | 2 | 0.2 | `data/fig13/fractal-time/runs/film-combined-data/` |  |
| `runs/r2/film-data-full-eye.json` | 15 | 24.4 | `data/fig13/fractal-time/runs/film-data-full-eye/` |  |
| `runs/r2/film-shapes.json` | 198 | 64.4 | `data/fig13/fractal-time/runs/film-shapes/` |  |
| `runs/r2/film-strobe.json` | 6 | 24.8 | `data/fig13/fractal-time/runs/film-strobe/` |  |
| `runs/r2/film-wall.json` | 8 | 41.3 | `data/fig13/fractal-time/runs/film-wall/` |  |
| `runs/r2/film-watch-v1.json` | 2 | 23.9 | `data/fig13/fractal-time/runs/film-watch-v1/` |  |
| `runs/r2/film-watch-v2.json` | 2 | 23.9 | `data/fig13/fractal-time/runs/film-watch-v2/` |  |
| `runs/r2/film-watch-v3.json` | 2 | 23.9 | `data/fig13/fractal-time/runs/film-watch-v3/` |  |
| `runs/r2/film-watch.json` | 8 | 17.4 | `data/fig13/fractal-time/runs/film-watch/` |  |
| `runs/r2/films-combined-v2.json` | 2 | 40.7 | `data/fig13/fractal-time/2026-12-07/films-combined-v2/` |  |
| `runs/r2/films-combined.json` | 2 | 40.7 | `data/fig13/fractal-time/2026-12-07/films-combined/` |  |
| `runs/r2/films-crowds-ellipse.json` | 31 | 30.7 | `data/fig13/fractal-time/runs/films/` |  |
| `runs/r2/films-dome-ellipse-fixed.json` | 6 | 15.8 | `data/fig13/fractal-time/2026-12-06/films-fixed/` |  |
| `runs/r2/films-fixed-dome.json` | 14 | 12.0 | `data/fig13/fractal-time/runs/films/fixed-dome/` |  |
| `runs/r2/films-islands.json` | 2 | 16.2 | `data/fig13/fractal-time/2026-12-06/films-islands/` |  |
| `runs/r2/films-tree-cpu-preview.json` | 1 | 12.1 | `data/fig13/fractal-time/2026-12-08/films-tree-cpu-preview/fig13-christmas-tree-turntable-cpu-preview.mp4` |  |
| `runs/r2/films-what-a-trajectory-is-v1.json` | 16 | 34.5 | `data/fig13/fractal-time/runs/films/what-a-trajectory-is/v1/` |  |
| `runs/r2/films-what-a-trajectory-is-v2.json` | 3 | 32.7 | `data/fig13/fractal-time/2026-12-06/films-what-a-trajectory-is-v2/` |  |
| `runs/r2/islands-film-data-v4.json` | 2 | 5.6 | `data/fig13/fractal-time/2026-12-08/islands-film-data-v4/` |  |
| `runs/r2/islands-film-data.json` | 2 | 5.0 | `data/fig13/fractal-time/2026-12-07/islands-film-data/` |  |
| `runs/r2/kaggle-A1.json` | 12 | 348.4 | `data/fig13/fractal-time/runs/kaggle/A1/` |  |
| `runs/r2/kaggle-A2.json` | 20 | 182.5 | `data/fig13/fractal-time/runs/kaggle/A2/` |  |
| `runs/r2/kaggle-cdiag48.json` | 52 | 99.6 | `data/fig13/fractal-time/runs/kaggle/cdiag48/` |  |
| `runs/r2/kaggle-eyetime1.json` | 8 | 16.6 | `data/fig13/fractal-time/runs/kaggle/eyetime1/` |  |
| `runs/r2/kaggle-f-eye1.json` | 8 | 52.4 | `data/fig13/fractal-time/runs/kaggle/f-eye1/` |  |
| `runs/r2/kaggle-f-eye2.json` | 8 | 52.4 | `data/fig13/fractal-time/runs/kaggle/f-eye2/` |  |
| `runs/r2/kaggle-ft1.json` | 11 | 116.1 | `data/fig13/fractal-time/runs/kaggle/ft1/` |  |
| `runs/r2/kaggle-grid17.json` | 574 | 2193.1 | `data/fig13/fractal-time/runs/kaggle/grid17/` |  |
| `runs/r2/kaggle-lam48.json` | 100 | 199.2 | `data/fig13/fractal-time/runs/kaggle/lam48/` |  |
| `runs/r2/kaggle-mu48.json` | 100 | 199.2 | `data/fig13/fractal-time/runs/kaggle/mu48/` |  |
| `runs/r2/kaggle-one.json` | 6 | 4.2 | `data/fig13/fractal-time/runs/kaggle/one/` |  |
| `runs/r2/kaggle-r1-3d.json` | 10 | 53.8 | `data/fig13/fractal-time/runs/kaggle/r1/pictures/` |  |
| `runs/r2/kaggle-r1-pictures.json` | 6 | 2.7 | `data/fig13/fractal-time/runs/kaggle/r1/pictures/` |  |
| `runs/r2/kaggle-r1.json` | 23 | 174.4 | `data/fig13/fractal-time/runs/kaggle/r1/` |  |
| `runs/r2/kaggle-s1.json` | 7 | 161.3 | `data/fig13/fractal-time/runs/kaggle/s1/` |  |
| `runs/r2/kaggle-t1.json` | 7 | 12.6 | `data/fig13/fractal-time/runs/kaggle/t1/` |  |
| `runs/r2/kaggle-t2.json` | 12 | 49.7 | `data/fig13/fractal-time/runs/kaggle/t2/` |  |
| `runs/r2/kaggle-v3.json` | 8 | 199.1 | `data/fig13/fractal-time/runs/kaggle/v3/` |  |
| `runs/r2/kaggle-v4.json` | 6 | 199.1 | `data/fig13/fractal-time/runs/kaggle/v4/` |  |
| `runs/r2/kaggle-v5.json` | 13 | 597.2 | `data/fig13/fractal-time/runs/kaggle/v5/` |  |
| `runs/r2/kaggle-z1.json` | 17 | 73.1 | `data/fig13/fractal-time/runs/kaggle/z1/` |  |
| `runs/r2/kaggle-z2.json` | 17 | 186.0 | `data/fig13/fractal-time/runs/kaggle/z2/` |  |
| `runs/r2/kaggle-z3.json` | 23 | 81.5 | `data/fig13/fractal-time/runs/kaggle/z3/` |  |
| `runs/r2/kaggle-z4.json` | 24 | 85.4 | `data/fig13/fractal-time/2026-12-06/kaggle-z4/` |  |
| `runs/r2/live-tests-958.json` | 6 | 2.6 | `data/fig13/fractal-time/runs/live/tests-2026-12-05b/` |  |
| `runs/r2/live-tests.json` | 2 | 1.5 | `data/fig13/fractal-time/runs/live/tests-2026-12-05/` |  |
| `runs/r2/live-tiles-3000.json` | 5 | 33.2 | `data/fig13/fractal-time/runs/live/tiles-3000/` |  |
| `runs/r2/live-tiles.json` | 5 | 33.2 | `data/fig13/fractal-time/runs/live/tiles-300/` |  |
| `runs/r2/one-cpu.json` | 3 | 4.1 | `data/fig13/fractal-time/runs/one-cpu/` |  |
| `runs/r2/open-problems-6dec.json` | 4 | 0.1 | `data/fig13/fractal-time/2026-12-06/open-problems/` |  |
| `runs/r2/pictures-deep.json` | 26 | 64.9 | `data/fig13/fractal-time/runs/pictures/deep/` |  |
| `runs/r2/pictures-ft1.json` | 14 | 41.9 | `data/fig13/fractal-time/runs/pictures/ft1/` |  |
| `runs/r2/pictures-misc.json` | 157 | 99.6 | `data/fig13/fractal-time/runs/pictures/misc-2026-12-05/` |  |
| `runs/r2/scale-tests-shape-slider.json` | 2 | 0.4 | `data/fig13/scale-tests/2026-12-08/` |  |
| `runs/r2/sweeps-curves-cdiag48.json` | 49 | 9.4 | `data/fig13/fractal-time/runs/sweeps-curves-cdiag48/cdiag48/` |  |
| `runs/r2/sweeps-curves-previews.json` | 192 | 3.3 | `data/fig13/fractal-time/runs/sweeps-curves-previews/` |  |
| `runs/r2/sweeps-curves.json` | 99 | 20.6 | `data/fig13/fractal-time/runs/sweeps-curves/` |  |
| `runs/r2/sweeps-films-cdiag48.json` | 2 | 63.1 | `data/fig13/fractal-time/runs/sweeps-films-cdiag48/` |  |
| `runs/r2/sweeps-films-mu48.json` | 1 | 64.2 | `data/fig13/fractal-time/runs/sweeps-films-mu48/mu48-kick-smooth.mp4` |  |
| `runs/r2/sweeps-films.json` | 1 | 56.5 | `data/fig13/fractal-time/runs/sweeps-films/lam48-kick-smooth.mp4` |  |
| `runs/r2/sweeps-grid17-previews.json` | 285 | 1.7 | `data/fig13/fractal-time/runs/sweeps-grid17-previews/grid17/` |  |
| `runs/r2/sweeps-grid17.json` | 286 | 16.1 | `data/fig13/fractal-time/runs/sweeps-grid17/grid17/` |  |
| `runs/r2/sweeps-pictures.json` | 212 | 215.3 | `data/fig13/fractal-time/runs/sweeps-pictures/` |  |
| `runs/r2/sweeps-v2-checks.json` | 2 | 0.3 | `data/fig13/fractal-time/runs/sweeps-v2-checks/` |  |
| `runs/r2/sweeps-yr.json` | 959 | 50.8 | `data/fig13/fractal-time/runs/sweeps-yr*/` | superseded colouring (yellow-red), replaced by sweeps-v2 |
| `runs/r2/topology-40J.json` | 8 | 19.6 | `data/fig13/fractal-time/2026-12-06/topology-40J/` |  |
| `runs/r2/z3-fractal-tests.json` | 2 | 0.2 | `data/fig13/fractal-time/2026-12-06/z3-fractal-tests/` |  |
| `bigstructure/rings-preview-r2-index.json` | 29 | 58.6 | `data/fig13/fractal-time/runs/cpu/rings-preview/` |  |
| `bigstructure/rings-preview-red-r2-index.json` | 13 | 21.5 | `data/fig13/fractal-time/runs/cpu/rings-preview/pictures-red/` |  |
| `bigstructure/zoom1-r2-index.json` | 10 | 24.9 | `data/fig13/fractal-time/runs/cpu/zoom1/zoom1/` |  |
| `fractal-time/cpu-run-2dec/r2-index.json` | 4 | 20.2 | `data/fig13/fractal-time/2026-12-03/cpu-run-2dec/` |  |
| `fractal-time/deep/media/film-sheet-r2-index.json` | 5 | 21.0 | `data/fig13/fractal-time/2026-12-04/film-sheet/` |  |
| `fractal-time/kaggle-run-r2-index.json` | 1 | 67.7 | `data/fig13/fractal-time/2026-12-03/kaggle-run/fractal-time.mp4` |  |
| `master/bigspace/bowls-r2-index.json` | 6 | 4.3 | `data/fig13/fractal-time/2026-12-05/bowls/` |  |
| `master/bigspace/interactive-r2-index.json` | 1 | 5.7 | `data/fig13/fractal-time/2026-12-05/interactive/two-faces-interactive.html` |  |
| `master/bigspace/plots-r2-index.json` | 4 | 2.3 | `data/fig13/fractal-time/2026-12-05/bigspace/` |  |
| `master/plots-r2-index.json` | 23 | 30.3 | `data/fig13/fractal-time/2026-12-05/plots/` |  |
| `master/plots/plots-r2-index.json` | 61 | 35.2 | `data/fig13/fractal-time/2026-12-05/plotsets/` |  |

## Superseded eye films (kept, indexed, not on the page)

- v1 `data/fig13/fractal-time/2026-12-08/eye-in-time/eye-in-time-3d.mp4` (66.6 MB, to 2000 s)
- v2 `.../eye-in-time-2d-3d.mp4` (84.5 MB), preview `.../eye-in-time-3d-preview-958s.mp4` (38.9 MB)
- v3 `.../eye-in-time-v3-512.mp4` (51.9 MB, 512 grid)
- v4 `.../eye-in-time-v4-1024.mp4` (40.9 MB, sha 2dc2caae…) is the one placed in section 54, approved by Numa 12 Dec 2026.

## Recovered data and the films

- r200 (the 0-200 J wall watched to 958 s): 1,007 of 1,994,237 black starting points parted (0.05 %); ring shares unchanged to
  4 digits. The wall scenes of film 14 and Film C show the 95.8 s watch for those points; with r200 they would look the same
  (Inference: 0.05 % of the black points, at most 8 per ring of 2,048). No re-render needed; noted here only.
- w1 (trunk edge, 100-150 J, 64.5-67.5 degrees): the edge sits near 65.8-66.2 degrees and moves out by about 0.2 degrees between
  95.8 s and 958 s. No film shows this edge as its subject; no scene needs it.

## Deleted (Numa's consent, 10 Dec 2026)

- R2 `data/fig13/fractal-time/runs/sweeps-yr/` (482 keys, 46,964,889 bytes) and `runs/sweeps-yr-previews/` (477 keys, 3,883,148 bytes):
  the dropped yellow-red colouring, replaced by sweeps-v2. Deleted by transit run on branch film-transit-organiser-del-1330; a listing
  afterwards found 0 keys under either prefix. Their index `runs/r2/sweeps-yr.json` is kept as the record of what was there.
- Branches film-transit-grid17-raw-1339, film-transit-grid17-scaleget-1407, film-transit-grid17-scaleget-1417 and
  film-transit-eyelive-s1024-165800: each deleted itself.
