# Check of Fig. 13, section 9 "Other proportions" and page section #ratios

Checker: repository agent `derivation-checker`, 2 December 2026, branch `fig13-ratio-study` at `6eeabe16`.
Scope: `tools/fig13/fig13_note.html` section `#n-ratios` (equations 34 to 41, the 5 × 5 table of α, all prose numbers);
`public/simulations/momentum-spirographs.html` section `#ratios` (prose, captions); `public/scripts/fig13-ratios.js` (overlays, readouts);
`tools/fig13/kaggle_ratio_study.py` (map computation). The maps are not computed yet.

How it was checked:
- Every equation re-derived in SymPy 1.14 from the rods' positions (centres at l₁/2 and l₁ + l₂/2, own inertia ml²/12), before
  reading `tools/fig13/ratio_study_check.wl` or `state-prompt-b.md`. Script: scratchpad `derive.py` (not in the repository).
- The page's own script run in headless Chrome (Playwright, `/usr/bin/google-chrome`) on a scratch copy of `public/`, with a
  `maps.json` built from the kernel's own `plan()` and `strikes()` (executed from `kaggle_ratio_study.py`) and the painter's row
  formulas. All 25 (μ, λ) settings and all 15 (m, l, g) settings were set through `window.__fig13ratios.set`; the readouts were read
  from the DOM and the SVG overlay coordinates were converted back to (X, Y) or (p₁, p₂) and tested against the formulas.
  No console errors.

## Equations

| # | Item | Verdict |
|---|------|---------|
| 34 | μ = m₂/m₁, λ = l₂/l₁ | verified (definitions) |
| 35 | M = [[l₁²(m₁+3m₂)/3, ½l₁l₂m₂cos(θ₁−θ₂)], [same, l₂²m₂/3]] | verified: SymPy Hessian of T from the rods' centres and own rotation equals it exactly |
| 35 | V = −(g/2)[l₁(m₁+2m₂)cosθ₁ + l₂m₂cosθ₂] | verified (SymPy, difference 0) |
| 35 | 1 kg, 1 m rods: A = 4/3, B = 1/3, C = 1/2, U₁ = 14.7 J, U₂ = 4.9 J | verified |
| — | strike gives p = M(0)θ̇, angles fixed during it | verified (impulse of zero duration; consistent with section 2) |
| — | units: momentum m₁√(g l₁³), energy m₁gl₁, time √(l₁/g); "time a stone takes to fall about half a rod's length" | verified: m₁l₁²/√(l₁/g) = m₁√(g l₁³); g t²/2 at t = √(l₁/g) is l₁/2 (exactly half, "about" is not needed) |
| 36 | A = (1+3μ)/3, B = μλ²/3, C = μλ/2, U₁ = (1+2μ)/2, U₂ = μλ/2 | verified (each difference 0) |
| 37 | K = 6(λ²μp₁² − 3λμp₁p₂ + (1+3μ)p₂²)/(λ²μ(4+3μ)) | verified: equals ½pᵀM₀⁻¹p; det M₀ = μλ²(4+3μ)/36 |
| 37 | μ = λ = 1: (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂² | verified |
| 38 | 2U₂ = μλ, 2U₁ = 1+2μ, 2(U₁+U₂) = 1+2μ+μλ | verified |
| 38 | equal rods: 1, 3, 4 = 9.8, 29.4, 39.2 J | verified |
| 38 | "μλ small shrinks the pupil" | verified: pupil energy is μλ |
| 39 | a = (A+C)/(A+B+2C) = (2+3(2+λ)μ)/(2+2(3+3λ+λ²)μ) | verified: the cross term of WᵀM₀W vanishes exactly for this a, with θ₁ = φ−(1−a)Δ, θ₂ = φ+aΔ. Remark: section 7 uses the letter a for −(B+C)/I_s = −5/16 (eq. 15–17), here a = (A+C)/I_s = 11/16; same blend, different letter meaning. Worth one clause in the text. |
| 39 | equal rods a = 11/16 | verified |
| — | I_s = A+B+2C, μ_f = (AB−C²)/I_s, L = p₁+p₂, p_Δ = a p₂ − (1−a)p₁, K = X²+Y² | verified (SymPy, all differences 0) |
| 40 | C/B = 3/(2λ) | verified (algebra) |
| 40 | "The lean of the eye on the page's own axes comes from the shear …; the mass ratio has dropped out. A short lower rod leans the eye hard; a long one stands it nearly upright." | wrong, because the lean of the eye (the angle β of the energy ellipses' long axis from the p₁ axis, the 22.5° of section 7, eq. 13) is tan 2β = 2C/(A−B) = 3μλ/(1+3μ−μλ²), which depends on μ, and it goes the other way: a short lower rod makes the eye lie almost flat along p₁ (β → 0 as λ → 0; β = 5.4° at μ = 1, λ = 1/4), a long one turns it towards p₂ (β = 67.5° at μ = 1, λ = 4, → 90° only as λ → ∞). At λ = 1, β runs from 13.3° (μ = 1/4) to 26.6° (μ = 4). C/B is free of μ, but it is only the first factor of the shear–stretch–turn split (24); the stretch and turn depend on μ too. Correct statement: "C/B = 3/(2λ) is free of μ, but the lean is not: tan 2β = 3μλ/(1+3μ−μλ²). A short lower rod lays the eye nearly flat along p₁ and makes it long and thin (axis ratio about 12 to 13 at λ = 1/4); a long one turns it towards p₂." Table of β (axis ratio) below. |
| 40 | "As λ shrinks to zero the shear grows without bound" | verified (C/B = 3/(2λ)) |
| 40 | C = μλ/2 never zero; C = 0 is a different machine (lower rod hung at its middle) | verified, with a remark: as λ → 0, C → 0 too (with B → 0 faster), so the no-tie machine is not reached in shape (C/B → ∞, and cos²α → 1, α → 0), which is what the sentence means. Consistent with eq. 28 of section 7. |
| — | least energy to bend to Δ at angular momentum L is L²/2I(Δ), I(Δ) = A+B+2C cosΔ; folds through when K > L²/2I_f, I_f = A+B−2C | verified: min of ½θ̇ᵀMθ̇ at fixed eᵀMθ̇ = L is L²/(2eᵀMe), and eᵀM(Δ)e = A+B+2C cosΔ (SymPy); C > 0, so the maximum of the floor is at Δ = π |
| — | "energy gravity can give or take" = 1+2μ+μλ | verified: max V − min V = 2(U₁+U₂) |
| 41 | cos²α = I_f/I_s = (1+3μ+μλ²−3μλ)/(1+3μ+μλ²+3μλ) | verified (SymPy, difference 0); with K = X²+Y², X² = L²/2I_s the border is cos²ψ = I_f/I_s |
| 41 | numerator 1+μ(λ²−3λ+3) > 0, λ²−3λ+3 has no real root, α < 90° | verified (discriminant −3) |
| 41 | limits | verified: cos²α → 1 (α → 0) as λ → 0, as λ → ∞, as μ → 0; μ → ∞ gives (λ²−3λ+3)/(λ²+3λ+3) |
| — | (μ, λ) = (1, 1) and (1, 4) both at 60°, I_s = 4I_f | verified: (1,4): I_f = 8/3, I_s = 32/3 |

## The 5 × 5 table of α (rows μ, columns λ = 1/4, 1/2, 1, 2, 4)

Recomputed from (41) in SymPy and read from the page's readout ("streak angle α") in headless Chrome; all 25 agree to the
printed 0.1° (largest difference between the readout and the exact value 0.046°, the rounding).

| μ \ λ | 1/4 | 1/2 | 1 | 2 | 4 |
|---|---|---|---|---|---|
| 1/4 | 26.0° verified | 35.8° verified | 47.6° verified | 57.2° verified | 55.9° verified |
| 1/2 | 30.5° verified | 41.8° verified | 54.7° verified | 63.4° verified | 58.5° verified |
| 1 | 33.9° verified | 46.2° verified | 60.0° verified | 67.8° verified | 60.0° verified |
| 2 | 36.1° verified | 49.1° verified | 63.4° verified | 70.5° verified | 60.8° verified |
| 4 | 37.4° verified | 50.8° verified | 65.5° verified | 72.1° verified | 61.2° verified |

For the correction of (40): lean β of the eye on the (p₁, p₂) axes and the ratio of its long to short axis (SymPy, eigenvectors of G = ½M₀⁻¹).

| μ \ λ | 1/4 | 1/2 | 1 | 2 | 4 |
|---|---|---|---|---|---|
| 1/4 | 3.1° (12.9) | 6.3° (6.5) | 13.3° (3.37) | 31.7° (2.03) | 63.4° (2.18) |
| 1/2 | 4.3° (12.1) | 8.8° (6.2) | 18.4° (3.32) | 40.3° (2.27) | 66.3° (2.81) |
| 1 | 5.4° (12.2) | 10.9° (6.3) | 22.5° (3.49) | 45.0° (2.65) | 67.5° (3.49) |
| 2 | 6.2° (12.7) | 12.4° (6.6) | 25.1° (3.76) | 47.4° (3.02) | 68.1° (4.12) |
| 4 | 6.6° (13.2) | 13.3° (6.9) | 26.6° (4.00) | 48.6° (3.32) | 68.4° (4.59) |

## Numbers in the prose and captions

| Item | Verdict |
|------|---------|
| Note: right figure, a fixed strike is p/(m√(g l³)) in natural units; heavier or longer rods make it gentler, eye grows on paper | verified |
| Note: watch 6.67 s is 6.67√(g/l) in natural time; stronger g or shorter rods give longer watch | verified; page readout gives 20.87 (default), 29.51 (l = 0.5 m and g = 19.6), 14.76 (l = 2 m and g = 4.9), matching 6.667·√(g/l) |
| Note/page: the gap adds radians to kg·m²/s | verified: the kernel's gap is √(Δθ₁²+Δθ₂²+Δp₁²+Δp₂²) |
| Page: "Make both twice as heavy and nothing changes but the size of the push"; "gravity sets only the clock"; "twice as long: larger and slower" | verified (scaling of (35) by m, l, g) |
| Page: "The shear that leans the eye is C/B = 3/(2λ) and does not depend on μ: a short lower rod leans the eye hard" | wrong, because the lean depends on μ and a short lower rod lays the eye nearly flat: tan 2β = 3μλ/(1+3μ−μλ²); see (40) above |
| Page: "The lean of the eye, its width and the angle of its two lines are all set by μ and λ" | verified |
| Page: lines where the strike carries more than I_s/I_f times its spin energy; 4 and 60° for equal rods | verified |
| Left caption: X = (p₁+p₂)/√(2I_s), Y = p_Δ/√(2μ_f), both in √(m₁gl₁); circles μλ, 1+2μ (dashed), 1+2μ+μλ | verified: units p/√I = √energy; the script dashes k = 1, which is 2U₁ = 1+2μ |
| Left caption (new): window R = 8√((1+2μ+μλ)/4), largest circle a quarter of the way to the top edge | verified: kernel `r_nat` is exactly this; in Chrome the largest circle's radius over the window's half height is 0.2500 for all 25 maps |
| Left caption (new): "16 times its top energy at the edge" | verified: R²/E = 16 exactly |
| Left caption (new): "66 times in the corners" | wrong, because R²(1+(16/9)²)/E = 16·337/81 = 66.57, which rounds to 67 (write "about 67" or "66.6") |
| Left caption (new): swing through gravity's highest point costs 1/16 of the energy or less | verified for strikes on or beyond the top edge (E/K ≤ 1/16 there); inside the window the share is larger, which the sentence's "very hard kicks … there" allows |
| Left caption: watch τ in √(l₁/g); 20.87 is the 6.67 s | verified: 16000 · (0.05/120) s · √9.8 = 20.870; slider labels 10.43, 20.87, 83.48 verified (τ/2, τ, 4τ; nat watch = steps·h = τ exactly) |
| Left caption: other watch times and the other offset only for equal rods | verified (`plan()`, and the script resets μ, λ) |
| Right caption: p₁ ±35.6, p₂ ±20 kg·m²/s; both rods share m, l; 6.67 s; offset 0.0001 rad; one knob at a time | verified (`SI_P·ASPECT` = 35.56; watch = steps·h = 6.667 s for every si map; `OFFSET0` = 1e-4 added to θ₁; `plan()`) |
| Right caption: ellipses mgl, 3mgl, 4mgl, dashed 3mgl | verified: 2U₂ = mgl, 2U₁ = 3mgl, 2(U₁+U₂) = 4mgl; readout 9.8, 29.4, 39.2 J at default |
| Readout "streak angle 60.0° (always)" on the right | verified: A, B, C scale by ml² and det by (ml²)², so the fold-line quadratic is unchanged by m, l, g; Chrome read k = 0.6697 and 37.34 (exact 0.6697, 37.330; the gap is the 0.1-px rounding of a near-vertical line) for all 15 settings |
| Readout "shear C/B" | verified: 6.000, 3.000, 1.500, 0.750, 0.375 for λ = 1/4 … 4, every μ |
| Readout energies (m₁gl₁) | verified for all 25 (e.g. μ = 4, λ = 4: 16, 9, 25) |
| sayNat "Folded, the pendulum keeps … % of its straight moment of inertia" | verified (100·I_f/I_s = 100 cos²α) |
| sayNat offset "100 times closer (1e-6 rad)" | verified |
| Every chaotic share (readout, sayNat, saySi) and the look of each map | unverifiable, because the maps are not yet computed |
| Note: "Every formula … is checked symbolically in ratio_study_check.wl" | verified as a statement about that file (compared after my own derivation); note that it checks C/B = 3/(2λ) but not the lean angle, which is why the error in (40) passed it |

## Overlays drawn by `fig13-ratios.js`

| Item | Verdict |
|------|---------|
| Left (spin/fold): circles of radius √T_k in (X, Y) | verified: follows from K = X²+Y² (39); in Chrome every vertex lies on its circle to 0.0033 in X units (the 0.1-px rounding of the path), all 25 maps |
| Left: two lines at ±α from the X axis | verified: follows from (41); measured angles within 0.002° of α |
| Left: the SVG box maps x_half to 640 px and y_half to 360 px; with x_half = 16/9·y_half the scale is equal on both axes, so circles stay round | verified |
| Right (p₁, p₂): ellipse r(φ)² = 2T det/(B cos²φ − 2C cosφ sinφ + A sin²φ) | verified: follows from (37) in SI form K = (Bp₁² − 2Cp₁p₂ + Ap₂²)/(2(AB−C²)); every vertex gives K/T_k − 1 within 1.1 % (path rounding to 0.1 px on a 20-px pupil) |
| Right: fold lines from (BI_f − det)k² − 2(CI_f + det)k + (AI_f − det) = 0, p₁ = k p₂ | verified: it is K = (p₁+p₂)²/(2I_f) with p₁ = kp₂; equal rods give k² − 38k + 25 = 0, k = 19 ± √336 = 0.6697, 37.330, the lines (9) of section 8 |
| Script header comment: K and fold border formulas | verified |

## Numerical method (kernel) against the descriptions

| Item | Verdict |
|------|---------|
| Hamiltonian and `deriv_c`/`deriv_g`: θ̇ᵢ = ∂H/∂pᵢ, ṗ₁ = −CW₁W₂sin(θ₁−θ₂) − U₁sinθ₁, ṗ₂ = +CW₁W₂sin(θ₁−θ₂) − U₂sinθ₂ | verified: SymPy, all four differences 0 |
| `coef` = (36) with g = 1 for 'nat', (35) at θ = 0 for 'si' | verified |
| `strikes` 'nat': L = X√(2I_s), p_Δ = Y√(2μ_f), p₂ = p_Δ + (1−a)L, p₁ = L − p₂ | verified: inverse of L = p₁+p₂, p_Δ = ap₂ − (1−a)p₁ |
| Window R = 8·√((1+2μ+μλ)/4) | verified (`r_nat`); R per map from 5.000 (μ = λ = 1/4) to 20.000 (μ = λ = 4), 8.000 for equal rods |
| Step h = H_NAT0·min(1, √(μ_f/μ_f0)·8/R), h = τ/n with n = ⌈τ/h⌉ | verified: matches line 68 and gives steps from 16000 to 47986 (μ = 1/4, λ = 1/4). Remark: the code comment says the fastest bend turns at √(2K_max/μ_f) with K_max at the corner; the fastest bend at the start is at the top edge, Δ̇ = √2·R/√μ_f (the corner's extra energy is spin). Both scale as R/√μ_f, so the rule is the same; only the comment is loose. |
| 'si' step: n = ⌈16000/min(1, ml²)⌉, watch 6.667 s | verified (e.g. m = 0.5: 32000 steps; l = 0.5: 64000) |
| twin offset on θ₁, gap capped at 1, mean over all steps | verified (as in the header) |
| The stored preview `public/images/fig13/ratios/maps.json` (untracked, 160 × 90, from a run without a GPU) | unverifiable as a result, and stale: it was made before commit 6eeabe16 and still has y_half = 8 and the old steps for every 'nat' map (e.g. μ = λ = 1/4: y_half 8, 76778 steps; the current kernel gives 5.000 and 47986). Its overlays would not show the "quarter of the way" circle. It must be regenerated, or replaced by the Kaggle run, before publishing. |

## Summary

87 rows: 82 verified (57 equation, prose, overlay and method rows, and the 25 cells of the α table), 3 wrong, 2 unverifiable (every chaotic share and map picture; the stale preview maps.json).

Wrong:
1. Note, (40) paragraph and Key result "its lean is the shear 3/(2λ), free of μ": the lean is tan 2β = 2C/(A−B) = 3μλ/(1+3μ−μλ²), which depends on μ (β = 13.3° to 26.6° at λ = 1). A short lower rod lays the eye nearly flat along p₁ (β = 5.4° at μ = 1, λ = 1/4), it does not lean it hard; a long one turns it towards p₂ (67.5° at λ = 4). C/B = 3/(2λ) itself is right and free of μ.
2. Page, "What the shape does": the same sentence, same correction.
3. Left caption, "66 times in the corners": 16·(1 + (16/9)²) = 66.57, about 67.
