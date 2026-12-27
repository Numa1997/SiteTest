# Fig. 9, Driven Oscillator: police audit

27 December 2026. Report only: no page, script or data was changed. Audited `main` with PR 349 merged, stored run
`driven_oscillator/2026-12-26-v33`.

## Verdict

The stored data and the physics pass. The data panel does not: it stays empty after a normal load (finding 1), and its energy
book now reports a miss (finding 2).

## What passed

- **Data.** A local rebuild with `tools/sims/driven_oscillator.py` (Python 3.13, NumPy 2.1.3) gives `g.pack` and `g.idx` with
  the SHA-256 listed in `generations.json`; `driven_oscillator.json` differs only in `wall_s`. The R2 copy itself was not
  downloaded (the live site is not reachable from the cloud session); `status/driven_oscillator.json` says `live_ok`.
- **Physics, stored runs.** 859 slider settings (all 256 corners, 600 random, 3 presets; part of them restarted from the middle
  of a run) were solved by the page in Chromium and compared with an exact matrix-exponential solution written separately. 803
  came from the store. Error in x: median 9e-6 m, 99 % below 1.2e-4 m, worst 4.7e-3 m (0.6 % of the swing; k = 3.8 N/m,
  ζ = 0.86, F0 = 0.9 N, f = 1.41 Hz, r = 0.36 m, Kp = 7, Ki = 37, Kd = 10.2, restarted). The page's "Shown vs exact" readout
  never understated the error by more than a factor of 2.
- **Physics, growing runs** (56 settings, RK4 in the browser): relative error 1.3e-7 at most before the stop at |x| = 1000 m.
- **Damaged files.** A flipped byte in `g.idx` or in a block of `g.pack`, a 404, a truncated block and a server that ignores
  the byte range are all refused with a message. No wrong number is shown. After a good run, a refused one leaves the old run
  on screen with its old values and Solve marked as due. No JavaScript errors.
- **Languages and widths.** DE and AR load the stored run; no sideways scroll at 390 px; `i18n/build.py --check` passes.

## Findings, most serious first

### 1. The data panel stays empty after the page loads

On a 1600 px wide screen the panel is open by itself. Every value reads "—", the round says "1/f = NaN s", it says "the
simulation is paused", and both books show a cross, while the figure plays. Seen at 2.5, 6.5 and 14.5 s, in EN, DE and AR. One
click anywhere fills it. The page before PR 349 does not do this.

Cause: `solve()` calls `clk.set(false)` while it fetches. `scripts/datalog.js` repaints only while the clock runs or for 1.5 s
after an input (`wanted()`, `poke()`), so its loop stops during the fetch and nothing restarts it when `clk.set(true)` follows.
A fix in `datalog.js` (or a `clock.onChange` that wakes it) would cover every page that fetches before it plays. Fig. 10 was
not checked for this.

### 2. The energy book reports a miss, and the note's figure is no longer true

The panel's tolerance is 1e-6. With the default settings it showed "energy misses by 1.8×10⁻⁶" at one instant and 5.6e-6 at
another; with the PID preset 1.7e-5. The page before PR 349 gave 1.1e-12 and 4.2e-11. Of 803 stored runs, 755 have a whole-run
balance above 1e-6 (median 3.0e-4). The work and heat integrals are now summed by cubics from 10 ms samples of a blended
table, not carried by RK4.

The lecture note still says equation (8) "holds to 1.3×10⁻¹² of W_in". The default run now gives 8.5e-7.

Choice for the owner: a looser tolerance with the text saying why, or W_in and W_loss computed more accurately.

### 3. The panel's Check of x and v on a stored run cannot fail

`storedCheck()` returns `storedState(stored, t)`, the same function with the same 16 nodes that produced the stored sample. The
browser's RK4 value is computed and listed among the inputs, but it is not what is compared. An independent check would compare
with the RK4 or exact value within the stored table's accuracy (about 1e-3 relative).

### 4. Eigenvalues are wrong for about 0.3 % of settings (older than PR 349)

`eigen()` finds the real root of the cubic by Newton's method from −a0/a1 and does not check that it converged. Example:
k = 48.77 N/m, ζ = 0.61, Kp = 0, Ki = 52.5, Kd = 5.1 gives −2.27, −8.71, −2.64 and "stable node". The true roots are −8.72 and
−2.45 ± 0.099i, a stable focus. 556 of 200 000 random settings return roots that do not satisfy the cubic. The wrong values
reach the phase portrait's caption and the panel.

### 5. A failed load stays failed, and its notice never goes away

- If `g.idx` or `driven_oscillator.json` fails once (even a single 404), every later Solve fails until the page is reloaded,
  and the message does not say to reload. A failed block of `g.pack` is retried and recovers.
- After a recovery the red notice "could not be loaded" stays on the page.
- The notice sits about 2280 px down the page; the status line beside Solve is the only message in view.

### 6. Text that describes the old page

- `docs/simulations/fig09-driven-oscillator.md` says the page solves the whole run with RK4; no mention of the store, and its
  line links have moved.
- The walkthrough `scripts/walk/driven.js` has no step for the stored table, and its live "steps" value is now 0. Its code
  excerpts still match the page. Changing it needs the owner's yes.

### 7. No test for Fig. 9

There is no `test_driven_oscillator.cjs` and no play sheet, and `.github/workflows/test.yml` runs nothing for this figure. A
break in the page's stored path would pass CI.

### Small

- The panel's `cv_set` Check returns nothing when no curve is playing. While a curve plays it returns the right value
  (0.309333). The code treats the idle value as an input, but after a curve has stopped the slider still holds a curve value
  and has no check.
- At 390 px the phase portrait's last x tick runs into the axis label.
- Some picture read-backs ("drawn") fail because something else covers the point; the page before PR 349 fails the same ones.

## What is still computed in the browser

| Computed in the browser | Justified? |
| --- | --- |
| Steady swing, phase lag, equilibrium, frequency curves | Yes: closed formulas, exact. |
| Eigenvalues | Yes in principle; the solver needs finding 4 fixed. |
| Sum of steady swing and stored free motion | Yes: the equation is linear, and this keeps the store at 100 MB. |
| Forces, energies, powers | Yes: algebra on stored x and v. |
| z, W_in, W_loss by cubic sums | Partly: cheap, but the cause of finding 2. |
| Parameter curves (RK4) | Yes: the input is an arbitrary, even hand-drawn, function of time. |
| Growing motion (RK4) | Acceptable: values grow without bound, error 1.3e-7. |
| Exact solution `xex` | Yes: it only grades the run. |

## Not checked

The live site and the R2 objects; a real phone; screen readers; Fig. 10.
