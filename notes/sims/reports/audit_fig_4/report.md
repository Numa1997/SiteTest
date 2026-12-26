# Audit of Fig. 4 (transverse and longitudinal waves), 26 December 2026

Audited: `main` at 1a856b7 (PR 348). Nothing on the site, in Kaggle or in the stored data was changed.
The data and the physics pass. The page does not behave as it says when a file is refused, and it computes more in the browser
than PR 348 lists. "Verified" means measured here; "inferred" means read from the code and not run.

## Findings, worst first

1. **High, verified. A refused file leaves the old picture standing.** Load the page, then move λ to a range whose file is
   damaged (305 px, one bit flipped in `kx_300.bin`). The caption says "No stored data: nothing is drawn" and the readouts
   show dashes, but the picture of λ = 220 px stays (identical pixels), and the data panel still lists λ = 220, its values and
   `kx_220.bin` as current (`refused.png`). Cause: `blank()` in `scripts/player.js` empties texts only; it clears neither the
   canvas nor the store. While the clock runs, `draw()` calls it again every frame (186 notices re-added in 3 s; no new
   downloads). On a fresh load the refusal is correct: empty canvas for a damaged, missing or short file.
   *Inferred:* other figures wired through the same player behave alike.
2. **Medium, verified. "Page draws only stored data" is not true in the strict sense.** From storage: sin kX, cos kX, the sine
   and cosine of the phase, k, ω, T, the cap, L/λ, the slope angle, rest positions. Proof: altered tables with correct
   fingerprints change the picture and readouts accordingly. Computed in the browser:
   - composing sin(kX − ωt) and cos(kX − ωt), with linear blending in the phase table; the running phase ωt;
   - v = fλ, A_L = min(A, cap), Ak, A_L k, Aω, ρ_max, ρ_min, the followed particle's index, periods = ωt/2π;
   - per particle: kX − ωt, ξ, ∂ξ/∂t, s, x = X + s, ∂s/∂t, ρ = 1/(1 + A_L k cos), the shade value;
   - **the crest and compression triangles**, ((π/2 + ωt)/k) mod λ and ((π + ωt)/k) mod λ. PR 348 does not list these.
     With the stored k raised by 10 % the triangles move (first crest at 50 px) while the wave, from the sine tables, does not (55 px);
   - screen scales and pixel positions.

   No sine, cosine or arctangent is taken to draw. The numbers are right either way; whether this meets "plays only stored
   data" is the owner's call.
3. **Low, verified. The data panel still says the page computes stored values.** The group note reads "computed by the page from
   the parameters" and k and ω carry a "formula" badge, although k, ω, T, L/λ and the slope angle are read from files.
4. **Low, verified. While a new file loads, the old wave stays without a sign.** With the file delayed 3 s the slider says
   305 px, picture, readouts and panel still show 220 px, and moving A does nothing until the file arrives.
5. **Low, verified, older than PR 348.** The panel's Check shows λ without decimals: for λ = 220.3 it prints "λ 220 px", so a
   reader redoing 2π/λ by hand gets another number.
6. **Gap, verified.** Fig. 4 has no data finder (no `finder` entry in the play sheet).

## What passed (verified)

- **Run identity and fingerprints.** Run `2026-12-25-v27`, notebook `numakoudsie/phyein-usul-simulations`, code fb47bb8 (the
  model has not changed since). GitHub run 51858666136 logs "all 32 files match their SHA-256", each file read back after upload,
  and a second job that fetched all 32 through `/r2/` of the live site with matching SHA-256 (25 December, 23:43 Berlin time).
- **Reproducible.** With Python 3.13, NumPy 2.1.3 and the AVX-512 kernels off, the repository model gives all 31 binary files
  bit for bit (51 683 592 bytes with the manifest). The manifest differs only in its `wall_s` timing.
- **Physics.** `indep.py` (80-bit, written from the physics, no model code) agrees with every stored value at all 3001
  wavelengths; largest difference 6e-14 (rest positions), 1.2e-14 in sin/cos. Counting displaced particles reproduces ρ/ρ₀
  within 0.15 % (bin width); crest and compression positions match a brute-force maximum.
- **Drawing and panel**, built page in headless Chromium: 477 slider positions at 1600 px and 157 at 390 px (every file
  boundary, all 16 corners, random ones, phase up to 152 rad), plus 25 live frames each. Every drawn bead, triangle, curve
  point and shade stop matches an independent formula; position errors at most 1.2e-5 px, from the phase table. All panel
  checks agree (145 436 at 1600 px). 215 scalar rows and 231 array cells shown in the panel equal the stored, drawn values.
- **Loosened check tolerances** are justified: largest real error against allowance, ξ 1.5e-5 / 2e-5 px, ∂ξ/∂t 1.9e-4 /
  2.5e-4 px/s, ρ 7.6e-6 / 2e-5.
- The builder's own `wire_test.cjs` gives the numbers it reported (317 positions, 100 921 numbers, 2.8e-14, 0 pixels).
  German and Arabic pages load without console errors; `i18n/build.py --check` reports nothing untranslated.

## Not verified

- The live page and today's bytes in R2: phyeinusul.com is blocked from cloud sessions. The Cloudflare build of 1a856b7 reports success.
- The Kaggle notebook itself (only the run log), Firefox, Safari, touch, Record and Save, the lecture note and walkthrough text.

## Suggested fix for 1 and 4 (not applied)

In `player.js`, `blank()` should clear the figure's canvases and mark the panel's values as absent, once per refusal; `ready()`
should do the same, with "loading", while a file is on its way.

## Repeat

`python3 tools/sims/transverse_longitudinal.py $AUDIT_DIR/data`, a build in `$AUDIT_DIR/site/dist`, then
`node t1.cjs` (drawing and panel), `node t2.cjs` (refusal, slow and altered files), `python indep.py` from `$AUDIT_DIR`.
