# Fig. 10 audit, wind turbine control (27 December 2026)

Audited: `main` at 98abb6e (PR 349), data `wind_turbine/2026-12-26-v34`. Report only; no page, model or data file is changed.
The live site is blocked from the cloud session, so the page was served locally from `public/` with the rebuilt data.

## Verdict

The stored data and the physics hold. Since PR 349 the data panel reports the energy book as unbalanced in ordinary
settings, and there are smaller faults in the handling of refused files, in the Kaggle check, in the texts and in the tests.

## What holds (computed or measured here)

- **Data:** rebuilt all 28 controller settings (342 188 runs) with `tools/sims/wind_turbine.py`, NumPy 2.1.3, Python 3.13,
  AVX-512 off. All 56 `.pack` and `.idx` files (607 MB) match the SHA-256 and length in `generations.json`.
  `wind_turbine.json` was not compared (it records the run time).
- **Physics:** an independent scipy solution of the written equations (`indep.py`, 18 settings) agrees with the stored ω to
  9·10⁻⁵ rad/s or better; in 17 of them to 6·10⁻⁶ rad/s, which is the storage step.
- **What the page shows between stored samples** (`interp.py`, every setting, 4-point cubic from 5 Hz against the same RK4 at
  50 Hz), largest differences: rotor speed 0.0046 rpm, rotor angle 0.006°, generator torque 12 kN m, generator power 27 kW
  (turbulent wind, 20.5 rpm, 9.5 m/s, Δv 3.9 m/s), energies 0.0012 kWh, air travel 8 mm, run minimum and maximum 0.0017 rpm.
- **Refused files:** a missing, short, altered or whole-file (HTTP 200) answer is refused with a message and nothing new is
  drawn. On first load the canvas stays empty.
- **Walkthrough:** all 13 steps quote lines that are still in the page.
- **Curves:** the four built-in examples solve in the browser; 18 panel values checked in each agree.
- **Phone (390 px), German, Arabic:** load without script errors.
- **Tests run:** `redirects.py --check`, `inventory.py --check`, `i18n/build.py --check`, `test_gate.py`, `test_worker.mjs`,
  `test_simdata.cjs` pass.

## Findings

1. **The energy book says "Not balanced" (high).** At the default settings, t = 1.0 s: residual −74 J, 7.0·10⁻⁶ of the
   flows against a tolerance of 10⁻⁶ (`unbalanced.png`); 887 of 6 001 samples are over. With follow the wind, turbulent,
   5 m/s: 3 485 samples, up to 2.7·10⁻⁵. Cause: the book adds energies stored in steps of 100 J and ω in steps of 10⁻⁵ rad/s;
   the tolerance in `ledger/wind-turbine.js` was set for the browser's own solve. The data are not wrong. Fix: give the stored
   path a tolerance that follows from the storage steps (10⁻⁴ covers every case seen), or store finer and recompute.
2. **Same cause, smaller:** `K0` comes from the exact start speed but ω(0) from the rounded store, so the panel Check of `K0`
   says they differ (4 934 802.2 J against 4 934 825.3 J at the defaults). The energy-balance readout is now about 10⁻⁷,
   while the note (section 8) still says about 10⁻¹².
3. **A failed index file cannot be retried (medium).** After a 404 or a bad hash on `wt_cCC.idx`, pressing Solve again fails
   until the page is reloaded: `blockstore.js` and `simdata.js` keep the rejected promise. A failed `.pack` block does retry.
4. **The failure notice stays** under the figure after a later successful load.
5. **A refused block is not recorded** in `window.__simData` (`sha_ok` stays true, `err` null), because `blockstore.fail`
   only draws the notice. On first load the live check still does not pass, since `run` stays empty.
6. **After a refused file, the old run stays on screen while the buttons show the new choice.** The status line names the
   error, not which run is shown.
7. **The Kaggle energy check skips most batches.** 5 760 runs have no aerodynamic energy at all, so their relative balance
   is 0/0. `max(worst, nan)` returns `worst`, so each batch holding one such run is dropped: 65 of 112. Recomputed here
   without those runs: worst 6·10⁻¹¹, so the data are fine; the check is not.
8. **Those 5 760 runs show a physical limit of the model** (older than PR 349): low wind with a high target speed, for
   example 4 m/s and 21 rpm (λ ≈ 22). cₚ is cut off at zero, so the rotor turns for ever with no drag and no torque. The
   readout shows "Infinity" for the energy balance and the operating point leaves the cₚ chart. The note does not say this.
9. **No test covers Fig. 10** (none for the model, `blockstore.js` or the stored path). `test_played.cjs` covers Figs. 3–7.
10. **Stale or wrong texts.**
    - Walkthrough intro: "Pressing Solve integrates the two minutes" (known).
    - `docs/simulations/fig10-wind-turbine.md`: the upper sections still describe solving in the browser, checks by RK4 rerun,
      an energy residual of 1.5·10⁻¹³ and balance 8·10⁻¹³. Its last section bounds the cubic error at 2·10⁻⁴ rad/s; over all
      settings it is 4.8·10⁻⁴ rad/s (0.0046 rpm).
    - The page calls the 6 001 samples "stored samples" and the status line says "Computed on Kaggle … 6001 samples". The
      stored file holds 601; the rest are filled in by the browser. The panel's "about" text does say this.
11. **`cv_set` (known, `curve.js`, older than PR 349):** before any curve has run its Check returns nothing, and after the
    wind slider is moved its read-back shows a false difference (slider 14.0, stored 8.0).

## Computed in the browser: is it justified?

| Quantity | Verdict |
|---|---|
| cₚ curve, λ_opt, cₚ,max, K_opt | Justified: closed formulas, not tied to a run. |
| Wind v(t), K_p, K_i, τ₀, chart limits | Justified: closed formulas of the settings. |
| rpm, v_tip, λ, cₚ, both torques and powers | Justified: formulas of the stored ω and I; errors above. |
| Samples between the 0.2 s ones | Justified for the picture; it breaks the old tolerances (findings 1, 2). |
| Mean power, captured share, balance | Justified: from the last stored samples. |
| RK4 for a curve you draw or edit | Justified: no grid can hold it. |
| RK4 for the four built-in curve examples | **Not forced by size:** four fixed runs are tiny and could be stored. Numa's decision. |
| RK4 rerun in the data panel | Used only for curve runs; justified with them. |

## To repeat

Build the data, then run `indep.py` and `interp.py <0..3>` from a folder holding a copy of `wind_turbine.py` and the files
in `data/` (`indep.py` needs scipy).
