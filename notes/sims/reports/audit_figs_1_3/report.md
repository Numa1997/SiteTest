# Audit of Figs. 1 and 3 (26 December 2026)

Independent check of the pages as on `main` at `87f0b2b8` (Fig. 3 publish: PRs 334 and 338). Nothing on the site was changed.

**Verdict:** the stored numbers and the physics of both figures are right. The faults are in what the pages still compute
themselves, in what the Fig. 3 data panel says about its numbers, and in two failure cases.

## What was checked (all computations, verified here)

| Check | Fig. 1 | Fig. 3 |
|---|---|---|
| Kaggle run | notebook version 4, code `708802d`, Actions run 45255022407: "all 290 files match their SHA-256" | notebook version 26, code `2b3307e`, Actions run 51857492266: all 124 files matched and were read back from R2 |
| Rebuilt from the model in the repo (NumPy 2.1.3, AVX-512 off) | 288 of 290 files byte-identical; the other 2 differ only in the run time `wall_s` | all 123 `.bin` files byte-identical; the JSON holds the run time |
| Independent physics | page's field against the exact sum in the browser, 42 states at 3 window sizes: largest difference 0.00049 (ψ lies in −1…1) | two complex phasors at 40 digits, 65 states: δs within 6·10⁻¹⁵ px, I/I₀ within 8·10⁻¹⁶ |
| Drawn picture | 8 400 sampled pixels of the field image follow the colour table | P, the δs bar, the dot and the dashed curve agree to the SVG's two decimals |
| Data panel against the store | λ, γ, N agree in every state where the panel was open | 8 numbers and the verdict agree in all 65 states; finder CSV (90 rows) within 2·10⁻¹⁵ |
| Console errors | none | none (also German, Arabic, 390 px wide) |

`tools/sims/wire_test.cjs double_slit` (317 positions, against the page before wiring) was rerun and passes, as do
`walkcheck.cjs` (912 of 912), `test_worker.mjs` and `test_simdata.cjs`. The Kaggle dataset `fig3-double-slit` exists
(private, 48.0 MB).

## Findings, most serious first

1. **Both pages still compute in the browser** (verified, from the code). This does not meet "only stored data".
   - Fig. 3 reads L₁, L₂, δs, the δs(θ) curve and θₘ. It computes: P, Q, S₁, S₂ and the unit vector; δs/λ, Δφ, I/I₀, the
     verdict; b sin α; the whole solid far-field curve; cos² of the dashed curve; the fringe marks' x positions; θ₁;
     fringe spacing; the wavelet arcs. One slider step calls `Math.hypot` about 2 400 times.
   - Four stored arrays are never read: `tan_alpha`, `sin_theta`, `tan_theta_m`, `theta_1`.
   - Fig. 1 reads ring angles, heights, distances and a cosine table. It computes: k, the two blends, the sum over
     sources (C, S), A, cos ωt, sin ωt, ψ, the colours, v, ω, T. This is its design; its note says so.
2. **Fig. 3 data panel gives the wrong origin for stored numbers** (verified). L₁, L₂, δs are described as
   "computed in compute()" with formulas, and I_exact as computed in `drawPattern()` from x = d tan θ. They are looked up.
3. **Fig. 1 keeps the old picture after refusing a file** (verified, one byte altered). The message says "the field stays
   empty", but the field goes on animating the previous wavelength (30 px) while the slider shows 64 px.
4. **Fig. 3 panel keeps old values when the figure is blank** (verified). With `geom_b41.bin` altered the figure is
   correctly emptied, but the panel still shows b = 40 and L₁ = 206.8507 while the slider says 41. While a file is
   loading, the readouts likewise show the previous b. A failed file is not asked for again until reload (from the code).
5. **One red check on a fresh load** (verified): p_set, "Stored and recomputed differ", on both figures before any curve
   is played. The page before wiring shows it on Fig. 3 too; it is in `scripts/curve.js`.
6. **Fig. 1 note overstates its error bound** (verified). "C and S differ by at most 0.00065" at every setting was tested
   for two source sets only. One source at γ = 0.01 gives 0.0010 on a tall screen. Not visible.
7. **Small text and loader points.** Fig. 1's panel names the old data set `wave_interference`. Fig. 3's panel text says
   a curve puts values between slider steps; all four Fig. 3 knobs keep their steps. Fig. 1's own loader takes the last
   list entry and ignores `live_ok: false`, unlike `scripts/simdata.js` (from the code). Fig. 1 has no data finder.

## Not verified

- The live site: blocked from cloud sessions. All browser tests ran on `npm run build` output served locally, with the
  locally rebuilt data files (same SHA-256 as the records).
- The bytes now in R2, and Kaggle's output files (`kaggleusercontent.com` is blocked). The evidence for both is the
  workflow log plus the byte-identical rebuild.
- Browsers other than Chromium; "Read values", "Record" and "Save" in the data panel.
