# Audit of Fig. 6, wave interference bench (26 December 2026)

Scope: PR 354 as merged (`99cdda0`), run `wave_bench` 2026-12-25-v31. Independent audit; nothing on the site, the model or
the stored data was changed. "Verified" means I ran it; "inferred" means I read it in the code and did not run it.

## Verdict

The data and the physics are correct. Five things around them are not as they should be.

## Findings, most severe first

1. **The automated data check for Fig. 6 cannot fail on wrong numbers** (verified). `tools/sims/test_wave_bench.cjs` prints the
   largest errors but never compares them with a limit. With every stored sine halved it reported errors up to 20 px and
   exited 0, so the step "Stored figure data against the pages' formulas" in `.github/workflows/test.yml` would pass. It stops
   only on a missing function, a wrong file label or a wrong number of spectrum lines. The five sibling tests do end with a
   verdict. Fix: limits per error (sine 3.1e-8, one wave 2.5e-6 px, sum 1.2e-5 px) and a non-zero exit. The model also writes
   no `checks_passed` flag (`checks_passed: null` in the run index).
2. **With a damaged or missing file the walkthrough's "Now" column shows wrong values** (verified, en, de, ar). With two waves
   on the bench it says "no waves", the sum reads "0.00 px" and the range "undefined px". The figure, spectrum, readouts and
   data panel are handled correctly. Cause: `Sim.live()` falls back to 0 or "no waves" when the store is empty. The time `t`
   in the panel also keeps counting.
3. **The lecture note still says the curves are computed exactly** (verified in en and de; ar not read). Section 07: "Each wave
   is evaluated exactly at every sample", "exact to ... about 16 significant digits", "calls the sine". Since PR 354 each sine
   is read from a float32 table (about 7 digits, up to 2e-6 px at 40 px amplitude). The note and the panel's "How the numbers
   and the picture are tied" text do not mention the table. The panel's Check of `y_comp` reads the same table, so it cannot
   detect a wrong table (inferred from the code).
4. **"Loading stored data…" does not appear on the first load** (verified with a 6 s delay). The figure is blank and the
   readouts show a dash with no words until the file arrives. PR 354 says the figure "is cleared and says so". The message
   code runs only after something has been drawn (`player.js`, `shown &&`).
5. **5.29 of the 5.36 MB stored are never read by the page** (verified: only `tables.bin` is requested, and the page uses only
   its `sine` array). `unit.bin`, `ref_one/beats/square.bin` and the other arrays of `tables.bin` serve checks only.

Smaller: the builder's `wire_test` moves only the four sliders of the first wave, so several waves and the presets were not
covered by it (this audit covers them). The panel's pixel read-back of a component curve reports a mismatch where curves
cross (11 of 1266 points for Beats, 97 of 2532 for Square wave); the page before PR 354 does this too (12 and 70), so it is
older than the wiring.

## What was confirmed

- **Reproducible** (verified): the model at run commit `17a19fc` is unchanged on `main`. Rebuilt with Python 3.13.18, NumPy
  2.1.3, SciPy 1.16.3 and AVX-512 off, all five `.bin` files match the recorded SHA-256. `wave_bench.json` differs only in
  its timing field `wall_s`.
- **Run identity** (verified): the log of Actions run 51859792686 shows the six files written to R2 and read back with
  matching SHA-256 on 25 December 2026, 23:59 (Berlin); data commit `0aafd8a`.
- **Builder's numbers** (verified): `wire_test` gives 317 positions, 794 402 numbers, largest difference 0.0000039, 0 pixels
  differing, no console errors.
- **Physics** (verified against equations written separately with `Math.sin`): in headless Chromium at 1600, 1100 and 390 px,
  presets, six waves, 200 random settings of all sliders, running and paused. Largest difference: one wave 1.9e-6 px, sum
  4.5e-6 px, spectrum line 2.1e-6 px; frequencies and beat numbers agree to 1e-12. Ink of the sum curve was found where
  the separate calculation puts it at every sampled point. Removing all waves works.
- **Data panel** (verified): at four slider settings, every single-number row of the 71 rows matched the store to its shown
  digits; the run and file rows name `2026-12-25-v31` and `tables.bin`.
- **Damaged file** (verified, one flipped bit and HTTP 404): the figure and spectrum are empty, the message and the reason
  appear, readouts show a dash, panel numbers go empty, and presets or sliders do not bring a picture back.
- Square preset: cards show 4 px for wave 4 while the curve uses 4.3 px; the note says so.

## What the browser still computes

The builder named sums, peaks, spectrum line lengths and beat numbers. The full list:

| Computed in the browser | Could it reasonably be stored? |
|---|---|
| Angle `f (X/200 - s t) + phi/2pi`, straight-line blend between table entries, times `A` | No: `t` is continuous |
| Sum of waves, `peak`, `peak/sum A`, values at X = 400 px | No for free sliders; yes for the three presets (already in `ref_*.bin`, not played; needs blending in X and t) |
| Spectrum: grouping equal `f s`, adding phasors, the length (`hypot`); `cos`, `sin` come from the table | Only the presets |
| `sum A`, panel ranges `R`, `Rc` | Sum over free cards: no |
| `k`, `omega`, `lambda`, `v`, `nu` | Yes, small tables, no gain |
| Beat length and period, envelope and carrier speed | Yes (two to four sliders each), no gain |
| Repeat time (greatest common divisor), pixel positions, clock, frame rate | No gain |
| Parameter-curve slider paths and the phase shift `dphi2` (`curve.js`, own sines and cosines) | Not looked at further |

## Not verified

- The live site and the files now in R2 (blocked from cloud sessions; the latest evidence is the run log above).
- Firefox, Safari, a physical phone; Record and Save in the panel; the parameter curves specifically; an undamaged German or
  Arabic page (only the damaged case was run there).

## Repeat it

`audit.cjs` in this folder; the header gives the commands.
