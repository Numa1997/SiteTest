# Endless eye watch: error control, and why a late parting is physics (8 Dec 2026)

## What can and cannot be corrected
- Chaotic divergence cannot be "killed". The twin starts 1e-4 rad away on purpose; its separation growing like e^(lambda t) is the quantity
  measured. Any term that held two chaotic paths together would erase the physics. Tao (2016) states it for integrators: for systems with
  positive Lyapunov exponents a pathwise error bound "is generally impossible"; only statistics converge.
  [arXiv:1609.02212](https://arxiv.org/abs/1609.02212), Phys. Rev. E 94, 043303.
- Shadowing: a computed chaotic orbit stays close to SOME true orbit started nearby (Hammel, Yorke, Grebogi 1987, J. Complexity 3, 136;
  revisited for modern machines in [arXiv:1612.02153](https://arxiv.org/abs/1612.02153), which warns the guarantee is weaker than often quoted).
  So a parting time is the parting time of a true kick within rounding of the grid point, not necessarily of the exact grid point.
- What can be corrected, physically: drift off the energy surface. Energy is exactly conserved by the pendulum, so projecting the state
  back onto E = E0 is a valid correction (projection methods, Hairer-Lubich-Wanner, Geometric Numerical Integration, ch. IV.4). Use it only
  if the measured drift matters; at h = 0.83 ms the check below decides.

## Why rounding cannot fake a parting (inference, tested by checks.py)
- Rounding is ~1e-16 relative per step; the twin's head start is 1e-4 rad. In a chaotic region both are stretched by the same factor
  e^(lambda t) (same tangent dynamics), so their ratio stays near 1e-12 / step-count growth; the parting step moves by at most a few steps.
  Evidence: two T4 GPUs and a CPU (different last bits in sin/cos) gave identical parting steps on 256 kicks (kaggle-eyetime1.json
  checks.gpu_cpu); checks.py repeats it on 4,000 stored kicks with this kernel.
- On a regular torus (black region) rounding and truncation errors grow only linearly (symplectic) or quadratically (RK4, through energy
  drift that changes the frequency) — Calvo and Hairer, "Accurate long-term integration of dynamical systems", Appl. Numer. Math. 18 (1995)
  ([preprint](https://www.unige.ch/~hairer/preprints/halle94.html)). RK4's energy error at h = 0.83 ms is measured by checks.py (expected
  far below 1e-8 at 2000 s); the engine stops above 1e-8.

## The physics of a late parting in the black (inference, to be measured)
- On a regular orbit (KAM torus) pendulum and twin sit on neighbouring tori with slightly different frequencies (twist). Their phase gap
  grows LINEARLY: gap(t) ~ 1e-4 + (d omega / d I) dI t. Reaching 0.1 needs growth x1000, so stable kicks with a strong twist and a large
  swing can part after thousands of seconds without any chaos. Kicks with a swing smaller than ~0.05 rad-or-momentum can never part.
- Chaos: gap ~ 1e-4 e^(lambda t). Lyapunov exponents of the double pendulum in the chaotic sea are of order 0.1-1 per natural time unit
  (Stachowiak and Okada 2006, 0.179 in units of sqrt(l/g) at their chaotic energy, Bulirsch-Stoer;
  [HAL](https://hal.archives-ouvertes.fr/hal-01389907/file/MSTO.pdf)), so a chaotic kick parts within tens of seconds.
  A kick that parts after 2000 s is therefore almost surely either sticky chaos (trapped near island edges, then escaping) or twist drift.
- The engine records log10(gap) of every kick every 100 s. Slope of log gap against log t near 1 = twist drift; growing slope = chaos.
  The 1,024-kick Lyapunov sample (twin renormalised to 1e-8 every second) gives lambda directly: tends to 0 like ln(t)/t for regular kicks.
- Stachowiak and Okada also note the double pendulum is regular in both limits, zero energy and infinite energy (then total angular
  momentum is nearly conserved) — matching the black outer ring of our 600 J map.

## Integrator choice
- Kept: classical RK4, h = 0.83 ms, float64 — the same as every stored Fig. 13 run, so 148k kicks can be checked step for step against
  storage, and the 2000 s map continues without a seam. Its energy drift is measured, not assumed.
- Considered: explicit symplectic for non-separable H (Tao 2016, extended phase space; bound O(T h^l omega) on integrable systems), implicit
  midpoint / Gauss collocation. Better for decades of drift, but they would change every parting step against storage. Opinion: switch only
  if the measured RK4 energy error ever approaches 1e-8.

## Telling shear from chaos for every parting (added 8 Dec, coordinator's brief from Numa's 15:11 Berlin message)
- The kernel records three first-crossing steps of the twin gap: t1 at 1e-3, t2 at 1e-2, t3 at 1e-1 (the parting). The growth ratio
  r = (t3 - t2)/(t2 - t1) is 1 for exponential growth (each factor 10 takes the same ln 10 / lambda), 10.0 for linear growth from 1e-4
  ((0.0999 - 0.0099)/(0.0099 - 0.0009)), 10^(1/p) for growth like t^p. Stored per kick with the parting step.
  Class: chaos r <= 2, shear r >= 5, between otherwise. Shear partings are never painted as chaos.
- The parting threshold 0.1 is kept unchanged (continuity with every stored Fig. 13 run); the class flag carries the distinction.
- Shear onset, first estimate (to be replaced by the measured gaps at 2000 s): the twin starts 1e-4 rad ahead in the upper angle with the
  same momenta, so its energy differs by U1 (1 - cos 1e-4) = 7.4e-8 J. Its frequency differs by (d omega / d E) x 7.4e-8. For a swing with
  omega ~ 3 rad/s at E ~ 10 J, d omega / d E ~ 0.3 /(J s) gives 2e-8 rad/s, so a phase gap of 0.1 takes ~5e6 s; for whirling at 600 J
  (omega ~ 25 rad/s, d omega / d E ~ omega / 2E) ~ 7e7 s. Near island edges and separatrices d omega / d E grows without bound, so shear
  partings appear there first, possibly within 1e4 s. Measured estimate per kick at 2000 s: t_shear ~ 2000 s x 0.1 / gap(2000 s).
