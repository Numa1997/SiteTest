# Fig. 4, transverse and longitudinal waves: what is stored (25 December 2026)

Page: `public/simulations/Transverse and longitudinal waves.html`. Model: `tools/sims/transverse_longitudinal.py`.
Sliders: A 5…40 px step 1 (36), f 0.1…2 Hz step 0.05 (39), λ 100…400 px step 0.1 (3001), N 10…40 (31): 130 610 124 combinations.

## Why factored

`sin(kX − ωt) = sin kX cos ωt − cos kX sin ωt`. A multiplies; f enters only through ωt. So the large table needs only λ and
the point X (the N particle rows, the 215 points of the drawn curve, the 65 shading stops: 1 055 points).

## Stored or drawing

| Quantity on the page | Class | From the stored columns |
|---|---|---|
| X = i·640/(N−1) | stored | `X`, `N_start` |
| k, L/λ, cap 0.8λ/2π | stored per λ | `k`, `L_over_lambda`, `cap` |
| steepest angle atan(Ak) | stored per λ, A | `slope_deg` |
| ω, T | stored per f | `omega`, `T` |
| sin kX, cos kX | stored per λ, X | `sin_kx`, `cos_kx` |
| ξ, s, ∂ξ/∂t, ∂s/∂t | composed | S = sin_kx·C − cos_kx·Sw, Co = cos_kx·C + sin_kx·Sw, with C, Sw = cos ωt, sin ωt (`cos_phase`, `sin_phase`); ξ = A·S, s = A_L·S, velocities −Aω·Co and −A_L ω·Co |
| A_L, cap active, Ak, A_L k, Aω, v = fλ | arithmetic | A_L = min(A, cap); products with k, ω |
| ρ/ρ₀, ρmax, ρmin, shading | arithmetic | 1/(1 + A_L k·Co), 1/(1 ∓ A_L k), max(0, −Co) |
| x = X + s, phase kX − ωt | arithmetic | |
| first crest, first compression | arithmetic | λ·frac(1/4 + ωt/2π), λ·frac(1/2 + ωt/2π) |
| ωt | clock | ωt ← ωt + ω Δt |
| screen scale, rest lines, pixels, colours, triangles | drawing only | |

## Files

`common.bin` (X, N_start, omega, T, the 3 600-step phase table) and 30 files `kx_100.bin` … `kx_390.bin`, each 100 wavelengths
(the last also λ = 400), about 1.7 MB each; float64; 51.7 MB in all.

## Between the stored values

The page's curve knobs put A, f and λ between slider steps. A and f only enter by arithmetic (ω = 2πf), so they are exact,
except `slope_deg`, which is stored at whole A. λ between steps must be taken as the nearest step or blended between two:
blending sin kX and cos kX over a 0.1 px step errs by at most (ΔkX)²/8 ≈ 2·10⁻⁴ at λ = 100 px (0.008 px at A = 40).
