# Fig. 8, draw and decompose: study and state

## Aim and rules (25 December 2026)
The numbers of Fig. 8 that can be known in advance are computed once on Kaggle, stored in R2, checked, and listed by shape
and K. This thread stops before the page: the player and the data finder follow Fig. 3 (the pilot) once the owner has judged
it. Page, lecture note and walkthrough are not touched. Over 100 MB or any GPU time: ask first.

## Inventory of what the page computes
| Quantity | Depends on | Decision |
|---|---|---|
| Preset points, their 256 resampled and centred samples z_n, L, x̄, ȳ, ⟨\|z\|²⟩ | shape | stored (`<shape>.bin`) |
| Coefficients c_k for k = −60 … 60, k ≠ 0: Re, Im, \|c_k\|, arg c_k, sorted by \|c_k\| (also the spectrum of Fig. 8b) | shape | stored |
| kept, Parseval error, measured error, kept share, outer radius, overshoot | shape, K | stored, 120 rows |
| K-term sum at the 256 sample times, and the error at each sample | shape, K | stored |
| K-term curve at 601 phases. Row K at phase t is also joint K of the arm chain at t | shape, K, t | stored (`<shape>_full.bin`) |
| Arm chain, pen and trail between two of the 601 phases | t (continuous) | drawing: the page shows the nearest stored phase, or turns the stored arms. It must not blend two phases: that is off by up to 0.012 units (open wave, large K) |
| Hand-drawn stroke: everything above | the visitor's drawing | **live by nature** |
| Time per loop, zoom, pan, follow, switches, screen positions, colours, spectrum bar pixels | view | drawing |

## What cannot be stored
A hand-drawn curve does not exist until the visitor draws it, so its samples and transform cannot be computed in advance.
The browser must keep `resamp()`, `dft()` and `rebuild()` for this one case.
Proposal for the page change, not built: a line in the figure caption that says which of the two is on screen.
Preset: "stored: computed once on Kaggle". Drawing: "computed in your browser from your drawing".
The data finder offers the six presets only.

## Axes and files
Six presets exist (heart, star, square, figure eight, trefoil, open wave), so none is added. Zoom and time per loop change
only the view. Axes: shape (6), K (1 … 120), sample n (0 … 255), phase i (0 … 600, t = 2πi/600).
Per shape: `<shape>.bin` (coefficients, per-K table, sums at the samples) about 0.8 MB and `<shape>_full.bin`
(120 × 601 × 2) 1.2 MB, both float64; `draw_decompose.json` with parameters and checks. In total 11.6 MB (computed).
Binary layout as Fig. 3: 4 bytes `DRD1`, uint32 header length, JSON header, little-endian float64 arrays.

## State (25 December 2026)
Computed on Kaggle (notebook version 28, code 17a19fc, run `2026-12-25-v28`, 13 files, 11 575 730 bytes in R2), live check
passed. The 12 `.bin` files have the same SHA-256 as the files compared locally with the page's code (largest difference
6.8e-12 over 1 444 156 numbers); `draw_decompose.json` differs only in its wall time. theory.md is written.
Left: the page player and data finder, after Fig. 3 has been judged.
