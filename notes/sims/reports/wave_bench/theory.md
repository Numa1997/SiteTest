# Fig. 6, wave bench: what producing the data taught (facts for the lecture note)

## Model and assumptions
- Six or fewer sine waves on an 800 px line: y_i = A sin(2 pi f (X/200 - s t) + phi). Linear, lossless, endless medium; lengths in px.
- The speed factor s is set by hand per wave. There is no dispersion relation and no energy transport in the model.
- f/200 px is the spatial frequency, nu = f s the frequency in time: k = 2 pi f / 200, omega = 2 pi f s, v = omega / k = 200 s px/s.
- The spectrum is the arrow sum at X = 0 of the waves with equal nu; it is computed from the slider values, not from the curve.

## Steps that need care
- Superposition needs a linear equation. Waves of different s do not share one wave equation; the page adds them anyway.
- Beats: A sin a + A sin b = 2A cos((a-b)/2) sin((a+b)/2) needs equal amplitudes. The envelope is |cos|, so its period is half
  that of the cosine: length 200/|f1 - f2|, time 1/|nu1 - nu2|.
- For nu = 0 the stem is |sum A sin phi| (a constant offset), not the arrow length, and its mean square is the square itself,
  not half of it (Parseval).
- Equal nu with different f are merged with their phase difference at X = 0; elsewhere it differs.

## Limiting cases
- phi2 - phi1 = pi: equal waves cancel. The slider's nearest value 3.15 rad leaves |20 + 20 e^(3.15 i)| = 0.168 px.
- f1 -> f2: beat length and period -> infinity. s = 0: standing shape, stem at nu = 0.
- Square wave, many terms: first crest -> (2/pi) Si(pi) = 1.17898 of the flat level H.

## Verified numbers (all computations, not measurements)
| Number | Value | How to reproduce |
|---|---|---|
| Beats preset: length, period, envelope zero in view at t = 0 | 800 px, 4 s, X = 400 px | `python3 tools/sims/wave_bench.py out` (checks beats_*) |
| Sum-to-product identity, largest difference | 6e-14 px | beats_identity_max_err_px |
| Gibbs peak / flat level, 4, 16, 64, 256 terms | 1.1842, 1.1793, 1.1790, 1.17898 | gibbs_* |
| Square preset peak at t = 0; flat level H = 30 pi/4 | 27.907 px; 23.562 px | square_preset_* |
| Square preset with wave 2 at phi = 3.15 | peak 41.70 px, same stems | sum (1) over X in 0.01 px steps |
| Parseval: mean y^2 at X = 0 for one, beats, square | 200, 324, 527.245 px^2 | parseval |
| Error of a wave read from the sine table, A = 40 px | 1.93e-6 px | `node tools/sims/test_wave_bench.cjs out` |

## The present lecture note against the data
Checked: the numbers of the square-wave table, 41.7 px, 28.0 px, 0.17 px, 527.245 px^2, the Beats lengths and the envelope and
carrier speeds of Exercise 4.1 (formula). No numeric disagreement found.
- The square preset's wave 4: card shows "4 px", curve uses 4.3 px. The note already says so (section 8).
- The phase slider ends at 6.25 rad, not 6.28: the slider's max is off its 0.05 step. The note says "about 2 pi".
- Not checked: the screen measurements in section 7 (plot widths, samples per frame), which depend on the layout.
- Once the page plays stored data, section 7 ("the page simply evaluates it") and the data panel's formulas need rewriting.
