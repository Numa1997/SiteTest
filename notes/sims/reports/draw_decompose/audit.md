# Fig. 8 audit, 27 December 2026 (Berlin)

Independent check of PR 360 (main at be7a029). Nothing on the site, in Kaggle or in the stored data was changed.
**Verdict: the numbers are right. The faults are in what happens when a stored file fails or is slow, and in what the automatic tests cover.**

"Verified" means I ran it or read the line that decides it. "Inferred" means it follows from the code and was not run.

## Findings, most severe first

1. **Medium-high, verified. After a refused file, old numbers come back.** Play Heart, damage the Star files, click Star: the figure
   empties and says "No stored data". Then move K: the **Heart** spectrum is drawn again, the store holds Heart's `err` and `K`
   again, and the caption says "heart" while Star is selected. Cause: `rebuild()` calls `fromStore()` with the previous shape's `D`
   although another shape is `pending` (`fromStore` and `rebuild` in the page).
2. **Medium, verified. Your own drawing stays half-blank after a failed or slow load.** After a refused file, or if you decompose a
   drawing while a preset is still loading: the drawing plays, but `N` in the data panel stays empty (256 on a healthy load), the
   red "could not be loaded" box stays under your own drawing, and `Sim.play.missing()` stays true. Because of that last one the
   walkthrough's live numbers are empty (inferred from `scripts/sim.js` line 392). Cause: the player puts the emptied values back
   only in `ready()`, which a drawing never calls. This is in the shared `scripts/player.js`, so other wired figures may be touched.
3. **Medium, verified. The test on pull requests does not test what the page now does.** `test_draw_decompose.cjs` switches the
   page to its own computing path, so it compares model with formulas, not the stored-data path. I broke the lookup (read row K
   instead of K−1): that test still passed (exit 0). `wire_test.cjs` caught it, but `.github/workflows/test.yml` does not run it.
4. **Low-medium, verified. That test lets a stored NaN through.** With `kept` or a curve point set to NaN in the stored file it
   exits 0, because `NaN > x` is false. A change of 1e-6 is caught. Fix: fail on any non-finite difference.
5. **Low, verified by reading. No live check opens the page.** `tools/sims/registry.json` has `"pages": []` for this simulation, so
   the engine checks the files but never the page. The one `live_ok` (25 December) is older than the wiring.
6. **Low, verified. One sentence of the lecture note is off.** It says measured and Parseval error agree within 3 parts in 10^10 for
   the heart. The stored numbers differ by up to 1.6 parts in 10^9 (K = 119). "About 2 parts in 10^9" is right.
7. **Low, verified on this page. A false cross in the panel.** After moving K by hand, the curve tool's `cv_set` read-back disagrees
   with the slider. It comes from the shared `scripts/curve.js` (inferred: other figures with the tool have it too).

## What holds

- **Run identity and reproducibility.** Run `2026-12-25-v28`, Kaggle version 28, code `17a19fc`, model unchanged since. I rebuilt the
  run from the repository (numpy 2.5.3; Kaggle used 2.1.3): all 12 data files match the SHA-256 in `generations.json` bit for bit.
  `draw_decompose.json` differs only in its wall time.
- **Physics, against my own calculation** (own shape formulas, `numpy.interp` for arc length, FFT, complex exponentials): all six
  shapes, every K from 1 to 120, agree to 6e-13 or better (samples, coefficients, curves, errors, kept share, overshoot, radius).
  Largest radius first holds. Numbers quoted in the curve tool's texts (errors against K, Gibbs overshoot 0.10, 0.13, 0.16,
  corner gap 0.017 to 0.025) match. The first and last sample are the same point, so a closed curve counts it twice; the lecture
  note already says so.
- **Page against store.** 6 shapes × K = 1, 2, 7, 24, 61, 119, 120: 4320 Check entries (first, second, one-third and last index of
  arrays) agree to 1e-8, readouts equal the stored file, read-back found no miss (curve-tool entries left out, see finding 7).
- **Existing tests** pass: data test 720 rows, largest difference 6.8e-12; wiring test 305 settings, no differing pixel.
- **Panel checks can fail.** With wrong numbers served under a matching hash, `err`, `kept`, `errP`, captured share and outer radius
  are flagged. Arrays such as `zr` are flagged only when the reader opens the value (the check disagrees then).
- **Damaged files at first load** (flipped bit, truncated, 404): nothing is drawn for the preset, readouts show dashes, the reason
  is named. A slow file shows "Loading stored data…" and recovers.
- English at 1600 and 390 px, German at 1100 px, Arabic at 390 px: same numbers, no console errors, no sideways scroll.

## Still computed in the browser for a preset

The angle of each arm (k t + phase); each arm as the difference of two stored joints, and their running sums; screen positions, the
view's relaxing scale and the spectrum bar positions; the trail (history of stored pen positions); the "⟨|z|²⟩ kept" readout
(100 × stored `kept` / stored `E`, not the stored `cap`); the panel's Check recomputations (that is their purpose). Your own drawing
is computed entirely in the browser.

## Not verified

The live site (blocked from cloud sessions), so neither the published page nor the R2 copies. The Kaggle notebook output and
dataset themselves. Browsers other than Chromium, real touch devices, and the panel's Record, Save and Read values tools.

## How to repeat

`python3 tools/sims/draw_decompose.py /tmp/dd`, compare SHA-256 with `public/data/sims/generations.json`;
`node tools/sims/test_draw_decompose.cjs /tmp/dd`; `node tools/sims/wire_test.cjs draw_decompose <page before 0d59f0f> --data /tmp/dd`.
For finding 1, serve `public/` with `/r2/` mapped to `/tmp/dd` and flip one byte of `star.bin`.
