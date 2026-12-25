# Fig. 5 · theory notes for the lecture-note rewrite (facts, not prose)

25 December 2026. Numbers come from `tools/sims/water_wave.py` (run it: `python3 tools/sims/water_wave.py /tmp/ww`, read
`/tmp/ww/water_wave.json`). All are computations; none is a measurement on real water.

## Model and assumptions
2D cross-section, long straight crests. Incompressible, inviscid, irrotational; small amplitude (ak ≪ 1, Airy); deep water
(depth > λ/2); gravity and pressure only. g = 9.81 m/s²; 100 px = 1 m.

## Where each term comes from, and the steps that need care
1. Incompressible → u_x + w_z = 0. Irrotational (Kelvin: constant density, no viscosity, potential force) → u = ∇φ → ∇²φ = 0.
2. Kinematic condition η_t + u η_x = w at z = η. Dropping uη_x and moving to z = 0 are both first order in ak: say so each time.
3. Dynamic condition from unsteady Bernoulli, air pressure and the time function absorbed into φ; drop ½|∇φ|²; gives φ_t + gη = 0.
4. φ = Z(z) sin(kx − ωt) → Z'' = k²Z → e^{±kz}; only e^{kz} dies at depth. Then (4) gives amplitude aω/k, (5) gives ω² = gk.
5. Parcel: velocity is evaluated at the rest position, not where the parcel is. That single step makes the circle; the first
   correction gives the Stokes drift U_S = a²ωk e^{2kz₀} (second order, decays twice as fast as the circles).
6. In the Stokes derivation the correction ξ∂u/∂x + ζ∂u/∂z is constant (sin² + cos² = 1) and u at rest averages to zero.
7. Trochoid: x = x₀ − a sin θ, η = a cos θ; dx/dx₀ = 1 − ak cos θ → cusp at ak = 1. Page caps a at 0.9/k.

## What producing the data showed
- The whole figure factors: everything that needs a root or exponential depends on λ alone (2801 values) plus layer (5).
  Amplitude enters linearly (u_S quadratically) after the cap a = min(A, 0.9/k). Time enters only through θ = kX₀ − ωt.
- Two modes. Switch on: ω² = gk holds. Switch off: f is free; the dynamic condition is violated (at λ drawn from 1.2 to 4 m and
  f = 0.5 Hz the residual reaches 0.79 of g a). c = fλ still describes the picture; c_g = c/2 and U_S = ωka² are then meaningless,
  yet the data panel still shows both numbers.
- Nothing is integrated by the page. RK4 is only behind the note's Figure 4; DOP853 reproduces its numbers.
- The exaggerated default, ak = 0.580, is beyond breaking (about 0.44), so default-state numbers such as U_S = 0.68 m/s are not
  predictions for real water.

## Limiting cases
ak → 0: trochoid → cosine, drift → 0. z₀ → −∞: motion → 0 (λ/2 down: 4.3 %; λ down: 0.19 %). Finite depth h: ω² = gk tanh kh
(at h = λ/2 the speed is 0.19 % lower); shallow: c → √(gh). Very short waves: ω² = gk + σk³/ρ, crossover λ = 1.71 cm.

## Verified numbers (default λ = 2.6 m, a = 0.24 m)
| Number | Value | How to reproduce |
|---|---|---|
| k, f, T, c | 2.4166 rad/m, 0.7749 Hz, 1.2905 s, 2.0148 m/s | `common.bin`, row λ = 260 px |
| layer radii | 24, 6.20, 1.60, 0.414, 0.107 px | 24 × `decay` of that row |
| c at λ = 1.2 and 4.0 m | 1.369 and 2.499 m/s | `common.bin` |
| drift, ak = 0.2, surface | path 0.08348 m/s, formula 0.08059 m/s (+3.6 %); loop 1.043 T; 11.24 cm per loop | `checks.stokes_paths` |
| same gap at ak = 0.1, 0.05 | 0.93 %, 0.24 % (about ×4 smaller per halving) | `checks.stokes_paths` |
| drift at z₀ = −0.56 m, ak = 0.2 | path 5.394 mm/s, formula 5.381 mm/s | `checks.stokes_paths` |
| cap at λ = 2.6 m | 37.24 px (requested 50 px would be ak = 1.21) | `a_cap` |

## Present lecture note against the data
- The numbers of Sections 02, 05, 06, 07 (including Figure 4) that were recomputed here agree to the digits printed: defaults,
  speed table rows for 1.2, 2.6, 4.0 m, radii, cap, Stokes path values.
- Not rechecked here: the storm arrival times, capillary, finite-depth and viscosity figures of Sections 05 and 10, the
  Figure 2 and 3 drawings, and the further-reading items.
- Abstract says the note "measures" the Stokes drift; it computes it.
- Section 05 says c_g = c/2 "no longer applies" with dispersion off; the page's data panel still stores c_g and U_S in that mode.
- The Controls table of `docs/simulations/fig05-water-wave.md` said the λ slider steps 5 px; corrected to 0.1 px.
