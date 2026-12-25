# Fig. 3: facts for the lecture note

Source of every number: `tools/sims/double_slit.py` (stored run `2026-12-25-v26`, Kaggle notebook version 26). All are
computations, not measurements. Lengths are px of the page's drawing; only b/λ, d/b and the angle matter.

## Model and assumptions
Two slits S₁, S₂ a distance b apart in a wall; a point P a distance d beyond it, direction α from the slits' midpoint,
on S₁'s side. Assumed: one wavelength, fixed phase relation (coherent), point slits sending the same wave in all
directions, equal amplitudes at P (no weakening with distance), scalar wave.

## Where each term comes from
- P = (−d tan α, d): d is measured perpendicular to the wall, so the slant distance is r = d/cos α.
- L₁,₂ = √((d tan α ∓ b/2)² + d²): Pythagoras. The offset from P to each slit is d tan α minus or plus half the separation.
- δs = L₂ − L₁ = 2 b d tan α/(L₁ + L₂): difference of squares. L₂² − L₁² = 2 b d tan α (the d² and b²/4 cancel).
- E = 2E₀ cos(Δφ/2) cos(k L̄ − ωt), Δφ = 2πδs/λ: sum of two cosines. I ∝ time average of E², so I/I₀ = cos²(πδs/λ),
  where I₀ is the intensity at a maximum (four times that of one slit).
- Far field: L₁ + L₂ → 2d/cos α, so δs → b sin α; bright where b sin θₘ = mλ.

## Steps that need care
1. The expansion behind δs = b sin α [1 − b² cos²α/(8r²) + …]: swapping the sign of ε = b sin α/r swaps the paths, so only
   odd powers of ε survive; the term η = b²/(4r²) is even and enters only through products with ε. r = d/cos α, not d.
2. Do not compute δs as L₂ − L₁ near α = 0 in low precision; the rationalised form is exact there.
3. "Dark at the defaults" means a particular α (9.76°), not the default α = 20°, which is almost exactly bright.
4. b sin θ₁ = λ is the far-field direction; the exact bright point at finite d sits at a slightly larger angle.

## Limiting cases
- α = 0: δs = 0 exactly, I = I₀, for every b, d, λ.
- d → ∞ at fixed α: δs → b sin α (at d = 10⁸ px within 1.8·10⁻¹² px).
- d → 0 at fixed α ≠ 0: δs → 0, because tan α keeps the direction but P closes on the midpoint M.
- On the grid δs ≤ b sin α always: the far-field rule never underestimates.
- λ > b: no first-order bright direction (θ₁ = asin(λ/b) does not exist); λ/2 > b: no dark fringe at all.

## Verified numbers
Defaults d = 200, α = 20°, b = 40, λ = 13.5 unless said. Reproduce with the data finder, or
`python3 tools/sims/double_slit.py /tmp/ds` and the formulas above.
| # | Quantity | Value |
|---|---|---|
| 1 | L₁, L₂ | 206.8507 px, 220.4784 px |
| 2 | δs; δs/λ; I/I₀ | 13.6277 px; 1.00946; 0.99912 |
| 3 | b sin α; excess over δs | 13.6808 px; 0.390 % |
| 4 | with the b²/r² correction | 13.6275 px |
| 5 | first dark fringe, exact α (far field) | 9.761° (9.715°) |
| 6 | first bright fringe, exact α (far field) | 19.805° (19.725°) |
| 7 | b = 80, α = 30°, d = 100 → 300: δs | 38.268 → 39.801 px (far field 40) |
| 8 | far-field excess at d = 125, α = 20°, b = 40 | 0.996 % |
| 9 | state space: geometries; slider states | 747 921; 48 614 865 |
| 10 | stored against the page's old browser formulas, largest difference | 1.1·10⁻¹³ px |

## Where the present note disagrees with the data
The numbers in Sections 3, 4 and 6 to 8 that were checked (206.85, 220.48, 13.6277, 13.6808, 0.39 %, 13.6275, 38.27,
39.80, 1 % beyond d = 125) agree. These sentences become false once the page plays stored data (page change not yet merged):
- Section 3: "The page computes δs from the right-hand side of (3)". The Kaggle model does; the page reads it.
- Section 8, first sentence: "Every quantity has a closed formula and is recomputed whenever a slider moves". L₁, L₂, δs,
  the curve's δs and the bright directions are read from stored files; the page only divides by λ, multiplies and takes cos².
- Section 8: "The calculations use JavaScript's double-precision numbers". The geometry is NumPy float64 on Kaggle.
- Walkthrough: 17 quoted code lines no longer exist in the page (`node notes/walkcheck.cjs`, key `slit`): those that read
  the sliders into d, a, b; P; L1 and L2; deltaS; ff; G; the fringe loop (nm, tm, mS); theta1; and the functions I and Iexact.
