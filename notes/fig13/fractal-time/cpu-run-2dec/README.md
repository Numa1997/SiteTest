# Fig. 13 parting-time fractal: the CPU run of 2–3 December 2026

A second, independent computation of the parting-time map. It was made in a Claude chat workspace on two CPU cores, without
Kaggle, at the user's request ("no kaggle, just you"), on 2 December 2026 between 23:19 and 23:59, Berlin time. It
uses the same pendulum, kick, twin, step, threshold and watch as the Kaggle runs A1 and A2 in `../state.md`, at much lower
resolution: 480 × 270 kicks per picture. It covers three windows, and one of them (`edge1`) is a window that A1 and A2 do not
have: it was chosen automatically to sit on the border.

## Where the data and the film are (since 3 December 2026)

The three `.npz` arrays and the MP4 are no longer in the repository. They are in Cloudflare R2, bucket `phyein-usul-runs`, under
`data/fig13/fractal-time/2026-12-03/cpu-run-2dec/`, served at `https://phyeinusul.com/r2/data/fig13/fractal-time/2026-12-03/cpu-run-2dec/<file>`. `r2-index.json` beside this README lists each key with its
size and SHA-256; every object was downloaded again after upload and matched. `measurements-cpu.json` and `film/fractal-time/data.json` stay here.

## What one number means

For each kick (p₁, p₂), given to the pendulum while it hangs still, the run integrates:

- the pendulum, starting at (θ₁, θ₂, p₁, p₂) = (0, 0, p₁, p₂);
- its twin, which starts with θ₁ = 1e-4 rad and is otherwise the same.

The pendulum is two equal uniform rods, m = 1 kg and l = 1 m each, with g = 9.8 m/s². The equations are those of
`public/scripts/fig13-sheet-worker.js`, stepped with RK4 at h = 0.05/120 s.

**t\*** is the first time the gap √(Δθ₁² + Δθ₂² + Δp₁² + Δp₂²), not capped, reaches 0.1. The watch is 100 natural units
√(l/g), which is 31.944 s or 76,666 steps. A kick whose gap never reaches 0.1 within that watch is stored as **−1** (never parts).
This is the same definition as A1 and A2 at threshold 0.1.

## Files

| File | What it holds |
|---|---|
| `code/kern.py` | The integrator: numba on the CPU, float64, one pair per kick, stopping at t\*. Run as `python3 kern.py NAME c1 c2 width height nx ny`. |
| `code/render.py` | The painter (`picture`) and the border measures (`fractal_numbers`, see below). Needs the house fonts as `.ttf`, converted from `public/fonts/*.woff2` with fontTools. |
| `data/eye_tstar_s.npz` (in R2) | The eye: centre (0, 0), 28.8 × 16.2 kg·m²/s. |
| `data/zoom1_tstar_s.npz` (in R2) | A window inside the chaotic region: centre (2.046805, 3.987946), 1 × 0.5625. This is the centre of A1's zoom 1, but with a different width; A1's zoom 1 is 8 wide. |
| `data/edge1_tstar_s.npz` (in R2) | A window on the border: centre (−12.09, −4.56), 1 × 0.5625. Chosen automatically as the 17 × 10-pixel block of the eye with the most border pixels and a never-part share nearest 50 % (`edge1` scores 0.52). |
| `data/measurements-cpu.json` | All numbers quoted below, plus the parting time of the example kick. |
| `pictures/*.png` | The three pictures with the fixed colour scale described below. |
| `film/fractal-time-cpu.html` | The film page "When does the twin part?". It reads `film/fractal-time/` (pictures and `data.json`). Its relative paths to fonts and to the published map assumed `tools/fig13/gift/`, so it plays from there only. |
| `media/fig13-when-does-the-twin-part.mp4` (in R2) | The rendered film: 262 s, 1920 × 1080, 8 scenes, all 9 in-page checks passing. |

Each `.npz` holds:

| Field | Meaning |
|---|---|
| `tstar_s` | float32, shape (270, 480), t\* in seconds, −1 = never parts. |
| `centre` | (p₁, p₂) of the window centre. |
| `width_height` | The window's width and height in kg·m²/s. |
| `h`, `t_max_s`, `threshold`, `twin_dtheta1` | The step, the watch, the threshold and the twin's offset. |

Row 0 is the top (largest p₂) and column 0 the left (smallest p₁). Pixel centres sit at
p₁ = c₁ + ((i + ½)/480 − ½)·width and p₂ = c₂ + (½ − (j + ½)/270)·height. This is the same convention as A1 and A2.

## Measured numbers (from `measurements-cpu.json`)

| Window | Never parts | Uncertainty exponent α (pixel method) | Fat-fractal fit μ(0), β |
|---|---|---|---|
| eye | 61.19 % (A1 at 3840 × 2160: 61.2 %) | 0.559 | 2.75 %, 0.666 |
| zoom1 (inside) | 2.79 % | 0.510 (few border pixels; not reliable) | not fitted |
| edge1 (border) | 44.43 % | 0.245 | 22.0 %, 0.528 |

Other measured facts:

- **Centre of the eye.** Below 9.8 J, where the lower rod cannot pass the top, 95.88 % of kicks never part.
- **Example kick.** The 25 J kick in direction 70° of the (p₁, p₂) plane has t\* = 2.6208 s. The film integrates it again in the
  browser and gets the same value.
- **Speed.** 1.69 × 10⁷ pendulum steps per second on 2 CPU cores. Wall times: eye 806 s, zoom1 254 s, edge1 802 s.

**How the "pixel method" differs from A1's measure.** A kick counts as uncertain at distance k pixels (k = 1, 2, 4, 8, 16) if
moving it k pixels left, right, up or down changes its verdict (parts or never parts). α is the slope of log(uncertain share)
against log k. The fat-fractal fit μ(ε) = Aε^β + μ(0) is made on that same share, with ε = k × pixel width. A1's
`render_fractal_time.py measure` instead counts the share of kicks within ε pixels of the border. The two measures are not the
same quantity, so their μ(0) values (CPU 2.75 % against A1 0.89 % for the eye) cannot be compared directly.

**Known weaknesses of this run.**

- **Resolution.** 480 × 270 is far too coarse. The eye's pixel is 0.06 kg·m²/s wide, and the border holds structure much finer
  than that: single-pixel specks fill `edge1`.
- **Exponents.** α differs between windows (0.56, 0.25), and A1 at 8 times the resolution gives 0.48 for the eye and 0.18 in
  zooms 3–6. Pixel-based exponents at this resolution are biased and must not be quoted as results.

## The colour scale used here (it made the border visible)

Each colour is fixed, the same for every picture, and depends on log t\* only:

- t\* ≤ 1.5 s is cream (255, 246, 234);
- then, evenly in log t\* up to 31.94 s: gold (242, 196, 109), rose (226, 162, 170), wine (176, 72, 92), blue (70, 90, 170)
  and cyan (140, 230, 255);
- "never" is the night ground (20, 13, 16).

The latest-parting kicks, which lie along the border, are cyan against black. That is why the border is visible in these
pictures, while in A1's single-hue pictures "late" and "never" look nearly the same.

## Credit

The momentum map and the twin measure come from 2swap. Colouring by time follows Heyl (2008). See `../sources.md`.
