# Audit of Fig. 7, Phasor Sums (26 December 2026)

Independent audit of main at `1517724` (PR 355). Nothing on the site, in the stored data or on Kaggle was changed.
"Verified" means run or read here. "Inferred" means concluded from the code without seeing it happen.

## Verdict

The stored data is genuine and the physics is correct. The wiring draws from the stored table and hides the figure when the
file is bad. One defect came in with PR 355 (finding 1), and there are five smaller ones.

## Findings, most serious first

1. **The data panel reports a failed check on |ż| (pen speed). Verified in a browser.** `zdot` is stored using the table
   (`cs()`), but its Check recomputes it with `Math.sin` and `Math.cos`. The panel's tolerance is 1e-9 relative, so the reader
   sees "Stored and recomputed DIFFER by 2.10e-8" ([screenshot](check-differ.png)). PR 355 changed one side only.
   Fix: use `cs()` in the check too, or give the check a tolerance of about 1e-7.
2. **The walkthrough's "Now" values are wrong while the file is loading or refused. Verified from `Sim.live()`, the source of
   that column.** It returns x = 0.0000, |z| = 0.0000, ΣA² = 0.0000, G and M "undefined", n "NaN" (refused) and "no circles"
   although two circles are listed. The readouts and canvas correctly show nothing. Fig. 6's audit found the same kind of fault.
3. **The panel's checks for the arm parts and the final path cannot catch a wrong table. Verified by reading the code.**
   `vx`, `vy`, `final_x`, `final_y` are recomputed with the same `cs()` that produced them, while the formula shown reads
   "A′ cos θ". The protection against a wrong file is the SHA-256 check, not these rows.
4. **The lecture note is out of date. Verified.** Section 7 says the page "evaluates N cosines and N sines" and that points are
   exact up to rounding. It now reads a table blended between rows (error at most about 4e-8 per unit of arm length), and the
   page text never says so; only the panel's "Stored data" rows do.
5. **No loading message on first load. Verified with a 2.5 s delay.** The figure is blank and the caption empty until the file
   arrives ("Loading stored data…" appears only on later loads).
6. **`presets.bin` is stored and never read. Verified.** For all ten presets the browser computes the final path of 1501
   points, which equals every 8th stored point within 1.4e-7. That part could be played from storage.

## Data and run identity (verified)

- Running `tools/sims/phasor_sums.py` here (Python 3.13, NumPy 2.1.3) gives all three files **byte-identical** to the SHA-256 in
  `generations.json`: `unit.bin` `d5e0e458…`, `presets.bin` `947ba509…`, `phasor_sums.json` `195bd753…`.
- The model file is unchanged since the run's commit `17a19fc2`.
- GitHub Actions run 51859792686 (that commit) pushed the notebook, got run `2026-12-25-v29` and logged "stored and read back,
  SHA-256 matches" for R2, then matched the three hashes again through the live site's `/r2/` at 00:03 on 26 December (Berlin).
- Kaggle dataset `numakoudsie/fig7-phasor-sums` lists `v29/` with the three files at the same byte sizes. Their bytes and the
  Kaggle notebook log were not downloaded.

## Physics (verified)

- Checked against a separate calculation with `mpmath` at 30 digits over the ten presets, three random lists, an added circle
  and an edited frequency (all at t = 0), plus one running frame at t = 5.3 s: joints, pen position and final path agree within
  8e-8; pen speed within 3e-8 relative; period, closing and rotational symmetry q are right.
- `test_phasor_sums.cjs` passes, and fails as it should when one table value is changed by 1e-6.
- `wire_test.cjs` against the page before wiring reproduces the builder's numbers: 309 positions, 1 878 720 numbers, largest
  difference 5.6e-8, 0 pixels differing, no console errors.

## What the browser still computes

Not storable, because the arms are the reader's own (any radius, rate and phase, any number of circles): the joint and pen sum,
|z|, |z|², |ż|, ΣA², the beat period, gcd structure (period, q-fold), the final path for edited or random lists, morphing, trail,
screen scales, the angle θ = ωt + φ and its reduction to one turn.

Also computed, beyond what the builder named:
- the final path, period and q of the ten **presets**, which are stored (`presets.bin`, `phasor_sums.json`);
- the dance's easing curves (`Elastic`, `Sine`) and the parameter curves in `curve.js`, which call `Math.sin`/`Math.cos`, so
  "every cosine and sine comes from the table" holds for the arms only. Storing these would gain nothing (inferred).

## Built page in a browser (verified, headless Chromium, `npm run build` plus a local `/r2/`)

- English 1600 px and 390 px, German 1600 px, Arabic 390 px: figure drawn, no sideways scroll, no console errors.
- Altered byte, shortened file, missing file: canvas empty, readouts "—", the caption and a notice state why, the panel says
  "a stored file is missing or altered"; presets and Final shape stay empty.
- Panel "Stored data" shows run `2026-12-25-v29` and `unit.bin`. The 309-position comparison covers the slider corners and
  random positions of speed, zoom and span.

## Not verified

- phyeinusul.com itself (blocked from cloud sessions), so the deployed page after PR 355 and its R2 delivery are unchecked here.
- Audio, Auto Dance, record/replay and the parameter curves were not exercised.
