# Audit of Fig. 5 (circular water waves), 27 December 2026, Berlin time

Audited: `main` at feb5493 (PR 362). Nothing on the site, in Kaggle or in the stored data was changed.
"Verified" means measured here; "inferred" means read from the code and not run.

## Verdict

The stored data, the physics, the drawing and the handling of bad files pass. The faults are in the documentation and in
what the automated checks do not cover.

## Findings, worst first

1. **Medium, verified. The figure's doc still describes the page that computed.** `docs/simulations/fig05-water-wave.md`,
   "How the code computes it" (from line 85): "closed-form expressions, evaluated afresh every frame", "Precomputation and
   caching. None.", `omegaT += 2 * Math.PI * f() * dt`. Its line links were written for the old file. Only the last section
   says the page plays stored data.
2. **Medium, verified. The data test does not read `phase.bin`.** `tools/sims/test_water_wave.cjs` reads `common.bin`,
   `amp.bin` and `free.bin`. With every stored sine multiplied by 1.3 it passes. The position of every parcel comes from
   that table. (The model's own check computes its blend error from `np.sin` in memory, not from the file.)
3. **Medium, verified. No automated check runs the page on its stored data.** CI rebuilds the data locally and compares it
   with formulas; `wire_test.cjs` is in no workflow; the registry has `"pages": []` for `water_wave`, so the engine's live
   check opens no page. Its last run (27 December, 00:11 Berlin) was also before the page was wired.
4. **Low, verified. On a refused file the data panel claims a mismatch.** Values are dashes, and each parameter row is marked
   "Stored and recomputed differ"; "not defined now" is what is meant. The round line reads "T = NaN s". Same with the
   `player.js` of ad86749. Inferred: other figures on the shared panel do this too.
5. **Low, verified, probably older than PR 362. A depth label can cover parcels.** 390 px wide, A = 50 px, λ = 400 px: the
   label "z = −0.56 m" is painted over three surface parcels, and the panel's read-back fails on them.
6. **Gap, verified.** Fig. 5 has no data finder (no `finder` in the play sheet).

Fixed since the audit began: the data test passed a NaN in an array with rounding errors (`decay`, `stokes`); `main` at
ad86749 fails it, checked here with a NaN in `decay`.

## What passed (verified)

- **Run identity.** Run `2026-12-26-v35`, notebook `numakoudsie/phyein-usul-simulations`, code f5c0192 (model unchanged
  since). GitHub run 52010151822: all 5 files match after download from Kaggle, each read back from R2 after upload, and
  all 5 fetched through `/r2/` of the live site with matching SHA-256.
- **Reproducible.** Python 3.13, NumPy 2.1.3, SciPy 1.16.3, AVX-512 kernels off: the four `.bin` files are bit for bit the
  stored ones (SHA-256). `water_wave.json` differs only in `wall_s` and in the last digits of the integrated drift paths.
- **Physics.** An independent 80-bit calculation agrees with every stored array over the whole grid: relative difference at
  most 3e-15, group speed (by numerical derivative) 3e-13. Crest fraction matches the sampled trochoid. The Stokes drift
  matches an integrated parcel path, gap 3.6 % at ak = 0.2 and 0.2 % at ak = 0.05.
- **Drawing and panel**, built site in headless Chromium: 316 settings at 1600 px and 116 at 390 px, including all corners
  and phases up to 128 rad. Readouts, stored scalars and parcel arrays match the formulas (positions within 2.6e-5 px,
  allowance 6e-5; ξ, ζ within 1.9e-5 px, allowance 2e-5, the phase table's blend error). No panel Check differs
  (173 704 at 1600 px). The surface line is inked at every sampled point.
- **The panel's Check can fail.** With a table altered and its fingerprint updated, Check says DIFFER for k, k_m, ω, f, T, c,
  c_g, decay, a, ak, Stokes drift, surface speed, crest fraction and for sine or cosine off by 2 parts in 100 000.
  The read-back cannot: it shows that the picture matches the store, not that the store is right.
- **Bad files.** One flipped bit in each of the four files, a missing `phase.bin` and a short `amp.bin`: empty canvas, dashes,
  a notice, no page error, also after moving controls. With a 4 s delay the figure says "Loading stored data…" and then draws.
  The walkthrough shows dashes (inferred from `sim.js:392`).
- The builder's `wire_test.cjs` repeats: 309 positions, largest difference 7.6e-5, 0 pixels. German and Arabic pages load
  without console errors; `tools/i18n/build.py --check` reports nothing untranslated.

## Computed in the browser (all of it)

ωt; kX − ωt per point; the linear blend between two rows of the sine table; r = a × stored decay; ξ, ζ, u, w; X₀, screen
scales and pixel positions; the orbit circles; λ in metres, periods, the cap flag, followed index, deepest layer depth,
r₁ = a × stored decay; with dispersion off, surface speed ω a, Stokes drift ω k a² and c_g = c/2. The stored `a_cap` is
not used by the page.

## Not verified

The live page and today's bytes in R2 (phyeinusul.com is blocked from cloud sessions), the Kaggle notebook itself (only the
run log), Firefox, Safari, touch, Record and Save, the lecture note's and walkthrough's text and line quotes.
