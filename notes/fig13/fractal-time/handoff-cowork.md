# Handoff: Fig. 13 divergence-time fractal, for a Cowork session (3 December 2026)

Read this file first, then the files it names, in the order given. It says what was built, where every piece lives, what was
measured, and how the colours are made, so that a new session can learn the work, show back what it learnt, and then design a
better view. Nothing here is on the site or on `main`.

## 1. Where everything is

Repository `numa1997/SiteTest`, branch **`fig13-fractal-time`** (latest commit on that branch; not merged).

| What | Exact place | Notes |
|---|---|---|
| State of the work: aim, runs, results, deletions, rules | `notes/fig13/fractal-time/state.md` | The full log. Read second. |
| Film storyboard (16 scenes, agreed by the user) | `notes/fig13/fractal-time/storyboard.md` | |
| Sources, each read in full | `notes/fig13/fractal-time/sources.md` | Heyl 2008; Bender et al. 2009; Parker et al. 2021; 2swap 2025. |
| All fractal numbers, machine-readable | `notes/fig13/fractal-time/measurements.json` | Box dimension, uncertainty exponent, fat fit, per window. |
| GPU computation (Kaggle) | `tools/fig13/kaggle_fractal_time.py` | numba-CUDA, float64, RK4; t* and flip time per kick. |
| Painter, measurer, film-data maker | `tools/fig13/render_fractal_time.py` | Subcommands `paint`, `measure`, `film`, `adopt`. Colours: lines 20–56. |
| The film (HTML, rendered to MP4) | `tools/fig13/gift/fractal-time.html` | Colours: lines 103–104 (a copy of the painter's). |
| Colours this palette was copied from | `tools/fig13/render_fractal.py` | The published Fig. 13 painter. |
| House design (fonts, colours) | `docs/styles.md` | Paper `#f5f1ea`, ink `#1c1518`, wine `#7a1f2b`; three fonts only. |
| The arrays (never in the repository) | Kaggle dataset `numakoudsie/fig13-divergence-time-fractal`, **private**, version 2 | 33 files, 531 MB. `A1_*` and `A2_*`, see §3. |
| Kaggle notebooks | `numakoudsie/fig-13-divergence-time-and-ratio-study` (run A1), `numakoudsie/fig-13-fractal-time` v2 (run A2) | Private. |
| PNGs and the MP4 | **Only in the chat** where they were sent (3 December 2026), and in the cloud container that made them | Not yet stored anywhere durable; see §6. |

There is no page under `docs/` for this work yet: the docs describe `main`, and nothing of this is on `main`.

## 2. What the picture is

- The machine: two equal uniform rods, m = 1 kg, l = 1 m, g = 9.8 m/s², hanging straight down. Each point (p₁, p₂) of the plane is one
  kick (angular momenta, kg·m²/s) given to the hanging pendulum. Kick energy K = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂² J.
- Its twin gets the same kick with the upper rod turned 1e-4 rad. Gap d(t) = √(Δθ₁² + Δθ₂² + Δp₁² + Δp₂²), not capped.
- **Parting time t\*** = first time d ≥ 0.1. Watched to T_max = 100 √(l/g) = 31.944 s. If never, the kick is "never".
- **Flip time** (Heyl's measure) = first time either rod angle reaches ±π (passes upright).
- Integration: RK4, h = 0.05/120 s, 76,666 steps. GPU against CPU identical on 1,024 kicks in both runs.
- Windows: whole map ±35.56 × ±20 kg·m²/s; the eye ±14.4 × ±8.1; six nested zooms, each about 8 times closer (widths 8, 1, 1/8, 1/64,
  1/512, 1/4096), the last 291,271 times closer than the map. Centres and widths: `kaggle_fractal_time.py`, top of file.

## 3. The data (Kaggle dataset, private)

- `A1_<window>_tstar.npy`: float32, shape (H, W, 3), t* in seconds, −1 = never; last axis = gap 0.01, 0.1, 1. `sheet` = whole map
  (3840 × 2160); eye 3840 × 2160; zooms 1920 × 1080. Pictures use index 1 (gap 0.1).
- `A2_<window>_tstar_s.npy`, `A2_<window>_tflip_s.npy`: float32, (H, W), seconds, −1 = never. Map 1920 × 1080, eye 3840 × 2160,
  zooms 1920 × 1080.
- `A1_measures.json`: the fractal measures. `A*_params.json`, `A*_results.json`, `A*_timing.json`, `A*_progress.log`: run records.
- Row 0 of each array is the **top** of the picture (largest p₂); column 0 the left (smallest p₁); pixel centres at
  p = centre + ((i + ½)/N − ½) · 2 · half (`kaggle_fractal_time.py` line 146, `grid`).

## 4. What was measured (all from the arrays)

- Never parts within 31.94 s: map 90.6 %, eye 61.2 %, zooms 1–6: 51.6, 32.9, 21.5, 14.8, 15.0, 14.2 %.
- Median t\* of kicks that part: map 4.86 s, eye 5.51 s, zooms 4.92, 17.18, 21.04, 21.97, 22.26, 22.50 s.
- Eye never-share when watched 10 / 30 / 100 units: 94.3 / 69.5 / 61.2 %.
- Border between "parts" and "never": box dimension in zooms 3–6: 1.714, 1.689, 1.693, 1.679; uncertainty exponent α 0.178, 0.175,
  0.184, 0.186, steady over a factor 512 in scale, so a fractal border. Eye: box dimension 1.274, α 0.482, fat-fractal fit
  μ(0) = 0.89 % ± 0.16 % of the eye's area, β = 0.596 ± 0.016 (μ(ε) here = share of kicks within ε pixels of the border).
- Runs A1 and A2 give the same t\* in every pixel of the eye and all six zooms.
- Flip time, eye: median 0.176 s; 54.6 % of kicks flip but never part; 0.59 % part but never flip. Never flips: map 1.18 %, eye 7.19 %.
  On the plane of kicks the flip time mostly follows the kick's energy and shades smoothly; the parting time shows the fractal.

## 5. How the colours are made now (the part the user called bad)

Code: `tools/fig13/render_fractal_time.py` lines 20–56; the film copies it at `tools/fig13/gift/fractal-time.html` lines 103–104.

- One hue only: a dark-to-cream ramp through wine. Stops (position, R, G, B): (0, 20 13 16) night, (0.25, 46 18 28),
  (0.5, 122 31 43), (0.72, 196 96 112), (0.88, 226 162 170), (1, 255 240 226) cream. Copied from the published Fig. 13 painter.
- Position u = 0.22 + 0.78 · (1 − log(t\*/t_lo) / log(T_max/t_lo)), clipped: early parting = cream, late = dark wine; never = u 0 = night.
- t_lo = 1.2 s on the map and the eye; each zoom uses its own fastest 1 % of kicks (so the bars differ between pictures, labelled).
  The flip picture starts at its fastest 1 % of flips, 0.052 s.
- Known weaknesses (seen in the pictures):
  1. "Late" (dark wine, u ≈ 0.22–0.3) and "never" (night) are nearly the same colour: the border, the very thing measured, is hard
     to see.
  2. A single hue over a 26-fold range of times gives few distinguishable steps; most of the deep zooms (median t\* 17–22 s) sit in
     one narrow band of dark wine.
  3. Per-picture bar starts make the zooms impossible to compare by eye.
  4. The flip picture is a pale pink wash: most flips happen in under 0.2 s.
- What must stay: house fonts (Instrument Serif titles, IBM Plex Sans text, IBM Plex Mono labels); the colour bar in seconds with
  "never" as its own swatch; colours computed from the stored t\* only (never recomputed); a read-back test (alpha, then colour)
  showing the "never" share of the pixels equals the stored share.

## 6. Gaps a new session should know

- PNGs and the MP4 are not stored durably. A copy can go into the same private Kaggle dataset as version 3 (needs a yes).
- The film does not yet show the flip-time comparison.
- Nothing on the site or `main` until the user has judged the pictures and film.

## 7. Prompt to paste into the Cowork session

> Read `notes/fig13/fractal-time/handoff-cowork.md` on branch `fig13-fractal-time` of `numa1997/SiteTest`, then every file it names in
> §1, in order. Then show me what you learnt, in your own words and with your own checks: (a) what one pixel means; (b) how t\* and
> the flip time are defined and computed; (c) the measured numbers in §4, each with the file that holds it; (d) exactly how a t\*
> becomes a colour now, and why the four weaknesses in §5 follow from that code. Load one zoom from the private Kaggle dataset
> `numakoudsie/fig13-divergence-time-fractal` and reproduce one number (for example zoom 6 never parts 14.2 %) before anything else.
> Do not design yet. When I agree you have understood, propose two or three better colour schemes (each with its main cost and
> risk), render each on the eye and on zoom 6 from the stored arrays, with the read-back test, and wait for my choice.
