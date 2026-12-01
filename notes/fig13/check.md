# Check of the Fig. 13 lecture note "The eye of the double pendulum"

Checked note: `notes/fig13/derivation/straightening.md` (42 numbered equations, typeset as `straightening.pdf`, 15 pages).
Checker: repository agent `derivation-checker`, 1 December 2026. `notes/fig13/plan.md` was not read.

## How the check was done

- **Equations.** Every numbered equation was re-derived independently in SymPy 1.14 (script kept outside the repository,
  `/tmp/dc13/derive.py`): positions and velocities differentiated symbolically, kinetic energies and angular momenta integrated
  along the rods (`∫ … (m/l) ds`), the mass matrix, its inverse, the Hamiltonian derivatives, the change of angles, `T`, `T⁻¹`,
  `det T`, the factorisation `T = QDS`, the hammer, the motor, the valley `E(Δ)` and the fold lines, each first for general
  `A, B, C` where the note states a general formula, then for `m = 1 kg, l = 1 m, g = 9.8 m/s²`. Units and limiting cases were
  checked by hand for each row (noted in the comment column).
- **Numbers from the page's own code, in headless Chromium** (Playwright, Node 22, local server on the repository root):
  the film `tools/fig13/gift/eye.html` (its own `FILM.runs`, `FILM.at`, `FILM.tip` and `FILM.checks()`) for the twin distances;
  the page `public/simulations/momentum-spirographs.html` with its map image `public/images/fig13/chaos-map-rods-P20.png`,
  decoded the page's way (`v = (α/255)^(1/0.8)`, chaotic when `α/255 > 0.5^0.8`, exactly as `scripts/fig13-eye.js` does) for the
  shares; the page engine `scripts/fig13-engine.js` (`Fig13.Model`, `rk4`, `energy`) with `g = 0` for the table runs at 40 J.
- **Numerical method.** The note's description of the map (twin, cap, average, brightness, watch times) was compared line by line
  with `tools/fig13/chaos_map.py`, `tools/fig13/kaggle_fractal.py`, `tools/fig13/map_png.py`, `tools/fig13/spin_fold.py` and
  `scripts/fig13-eye.js`.
- **Figures.** The 12 SVGs in `notes/fig13/derivation/figs/` were parsed (lines, polylines, circles, ticks) and every drawn number,
  angle, length ratio and position was measured against the equations; the two raster maps they embed were sampled along the
  expected line directions; the typeset PDF was looked at page by page.
- Only after all of the above was `tools/fig13/derivation_numbers.py` opened, to compare one bound (row N10); it agrees.
  `tools/fig13/derivation_figs.py` was not opened.

## 1. The 42 numbered equations

| # | Key | Statement | Verdict | How checked: derivation, units, limiting cases |
|---|---|---|---|---|
| 1 | `pos` | elbow and centres `r_e`, `r_1`, `r_2` | verified | Geometry with y up, angles from straight down; at θ = 0 the centres lie at −l/2 and −3l/2. Units m. |
| 2 | `T1` | `T₁ = ½(ml²/3)θ̇₁²` | verified | `∫₀ˡ ½(m/l)(sθ̇₁)² ds` in SymPy. J. |
| 3 | `v2` | `ṙ₂ = lθ̇₁(cos θ₁, sin θ₁) + (l/2)θ̇₂(cos θ₂, sin θ₂)` | verified | `d/dt` of (1) in SymPy, difference is the zero vector. m/s. |
| 4 | `v2sq` | `\|ṙ₂\|² = l²θ̇₁² + (l²/4)θ̇₂² + l² cos(θ₁−θ₂)θ̇₁θ̇₂` | verified | SymPy. Rods aligned: (lθ̇₁ + lθ̇₂/2)², as it must be. |
| 5 | `T2` | König: `½m\|ṙ₂\|² + ½(ml²/12)θ̇₂²` | verified | Equal to `∫ ½(m/l)\|ṙ\|² ds` along the lower rod (SymPy). |
| 6 | `T` | `T = ½[Aθ̇₁² + 2C cos(θ₁−θ₂)θ̇₁θ̇₂ + Bθ̇₂²]` | verified | (2)+(5) simplified in SymPy; same as `spin_fold_check.wl`. |
| 7 | `ABC` | `A = 4/3 ml², B = 1/3 ml², C = 1/2 ml²`, `M(θ)` | verified | Read off (6); each a kg m² inertia. |
| 8 | `lagr` | Lagrange's equations with `Q_i = F·∂r/∂θ_i` | verified | Standard form; Q_i has units of torque (N m) for an angle coordinate. |
| 9 | `p` | `p = M(θ)θ̇`, components | verified | `∂T/∂θ̇_i` in SymPy. kg m²/s. |
| 10 | `blow` | θ unchanged, `Δp_i = J_i` | verified | Integrating (8) over τ: `∂T/∂θ_i` bounded, contributes O(τ); angles change by O(τ). Limit τ → 0 as stated. |
| 11 | `pmean` | `p₂` = ang. mom. of lower rod about elbow; `p₁ + p₂` = total about pin | verified | `∫ (r − r_e) × ṙ dm` and `∫ r × ṙ dm` integrated along the rods in SymPy, for any θ₁, θ₂: differences to `p₂` and `p₁ + p₂` are 0. (See row S1 for a wording slip in the prose before it.) |
| 12 | `state` | `(0,0,0,0) → (0,0,p₁,p₂)` | verified | Follows from (10). |
| 13 | `M0` | `M₀ = [[4/3, 1/2],[1/2, 1/3]]`, `det = 7/36`, `M₀⁻¹ = [[12/7, −18/7],[−18/7, 48/7]]` | verified | SymPy exact. Units kg m² and 1/(kg m²). |
| 14 | `K` | `K = (Bp₁² − 2Cp₁p₂ + Ap₂²)/(2(AB−C²)) = 6/7 p₁² − 18/7 p₁p₂ + 24/7 p₂²` | verified | General A, B, C and numeric, SymPy. Limit C → 0: `p₁²/2A + p₂²/2B`. (kg m²/s)²/(kg m²) = J. No g, as the note says. |
| 15 | `V` | `V = −(3/2)mgl cos θ₁ − (1/2)mgl cos θ₂`, `U₁ = 14.7 J`, `U₂ = 4.9 J` | verified | `mg(y₁ + y₂)` from (1) in SymPy. |
| 16 | `H` | `H = ½pᵀM(θ)⁻¹p + V` | verified | Legendre transform of (6) − (15). |
| 17 | `thr` | `2U₂ = 9.8 J`, `2U₁ = 29.4 J`, `2(U₁+U₂) = 39.2 J` | verified | V(0,π), V(π,0), V(π,π) minus V(0,0); also minimised over the other angle on a 20 001-point grid: the cheapest way to put the lower rod up costs 9.8 J, the upper 29.4 J, so "K < 9.8 J can never send any rod over the top" holds. |
| 18 | `pdot` | `ṗ₁ = −∂T/∂θ₁ − U₁ sin θ₁`, `ṗ₂ = −∂T/∂θ₂ − U₂ sin θ₂` | wrong as written, because the sign of the ∂T/∂θ term depends on what is held fixed and the note does not say. It is right only if T means the kinetic energy written in (θ, p), `½pᵀM(θ)⁻¹p` (∂ at fixed p). With T as defined in (6), a function of θ̇, Lagrange's (8) gives the opposite sign. Correct, unambiguous form: `ṗ₁ = −C sin(θ₁−θ₂) θ̇₁θ̇₂ − U₁ sin θ₁`, `ṗ₂ = +C sin(θ₁−θ₂) θ̇₁θ̇₂ − U₂ sin θ₂` (or write `−∂H/∂θ_i` with `T(θ, p)` named explicitly). | SymPy: `−∂H/∂θ₁` equals `+∂T/∂θ₁│θ̇ − U₁ sin θ₁` and `−∂T/∂θ₁│p − U₁ sin θ₁`; it differs from `−∂T/∂θ₁│θ̇ − U₁ sin θ₁`. The code is right: `chaos_map.py`/`fig13-engine.js` use `−e − U₁ sin q₁` with `e = C w₁w₂ sin(q₁−q₂)`; the film uses `−∂T/∂θ│p`. Eq. (19) is unaffected. |
| 19 | `Ldot` | `d(p₁+p₂)/dt = −U₁ sin θ₁ − U₂ sin θ₂ = −(mgl/2)(3 sin θ₁ + sin θ₂)` | verified | Sum of `−∂H/∂θ_i` in SymPy for general A, B, C. g → 0: L conserved. Units N m. |
| 20 | `tie` | `M₀⁻¹(0,1) = (−18/7, 48/7) = (−2.57, 6.86) rad/s` | verified | SymPy exact. Tip speed `l(θ̇₁+θ̇₂) = 30/7 = 4.29 m/s`, elbow −2.57 m/s. C → 0: θ̇₁ = 0 ("no tie, no kick"). |
| 21 | `still` | `Bp₁ − Cp₂ = 0 ⇔ p₁ = (C/B)p₂ = 3/2 p₂` | verified | `M₀⁻¹(1.5, 1) = (0, 3)` rad/s exactly: "3 rad/s" right. |
| 22 | `tilt` | `G`, `λ± = (15 ± 9√2)/7 = 3.961, 0.3246`, tilt 22.5°, axis ratio 3.49 | verified | SymPy eigen-decomposition; eigenvector of λ₋ (long axis) at +22.50° from the p₁ axis; `√(λ₊/λ₋) = 3.4934`. |
| 23 | `alpha` | `cos α = G₁₂/√(G₁₁G₂₂) = −C/√(AB) = −3/4`, α = 138.6° | verified | SymPy: −3/4 both ways, α = 138.590°. Dimensionless. C → 0: 90°. |
| 24 | `chg` | `θ₁ = φ + aΔ`, `θ₂ = φ + (1+a)Δ`, `e`, `w` | verified | Inverts to `Δ = θ₂ − θ₁`, `φ = θ₁ − aΔ`. |
| 25 | `Tchg` | expansion of `½θ̇ᵀM₀θ̇` in `φ̇, Δ̇` | verified | Expanded in SymPy for general A, B, C. |
| 26 | `angles` | `a = −(B+C)/I_s`, `φ = (11θ₁ + 5θ₂)/16`, `w = (−5/16, 11/16)` | verified | `eᵀM₀w = 0` solved in SymPy. Also `eᵀM₀w = 0` means the fold pattern has L = 0, as the text says. |
| 27 | `Tsplit` | `I_s = 8/3 ml²`, `μ = (AB−C²)/I_s = 7/96 ml²`, `T = ½I_sφ̇² + ½μΔ̇²` | verified | SymPy: `JᵀM₀J = diag(I_s, (AB−C²)/I_s)` for general A, B, C; the stick check `⅓(2m)(2l)² = 8/3 ml²` holds. |
| 28 | `pnew` | `p_φ = p₁ + p₂ = L`, `p_Δ = (−(B+C)p₁ + (A+C)p₂)/I_s = (11p₂ − 5p₁)/16` | verified | `(p_φ, p_Δ) = Jᵀp`, SymPy, general and numeric. |
| 29 | `XY` | `K = L²/2I_s + p_Δ²/2μ = X² + Y²`, `X = (p₁+p₂)/√(2I_s)`, `Y = p_Δ/√(2μ) = √(μ/2)(θ̇₂−θ̇₁)` | verified | SymPy, general A, B, C: `X² + Y² − K = 0`; `p_Δ/√(2μ) − √(μ/2)(ω₂−ω₁) = 0` with `ω = M₀⁻¹p`. Units √J. |
| 30 | `Tmat` | `T = [[√3/4, √3/4],[−5√21/28, 11√21/28]] = [[0.4330, 0.4330],[−0.8183, 1.8003]]` | verified | Jacobian of (29), SymPy exact; equals `spin_fold.py`'s numeric T and the film's `matrix(1,1,1)` (film check: 2.0e-13). |
| 31 | `detT` | `det T = 1/(2√(I_sμ)) = 1/(2√det M₀) = 3/√7 = 1.134`, `T⁻¹` | verified | SymPy: `det T = 3√7/7` and, for general A, B, C, `1/(2√(AB−C²))`; `T⁻¹ = [[11√3/12, −√21/12],[5√3/12, √21/12]] = [[1.5877, −0.3819],[0.7217, 0.3819]]`; `det J = 1`. |
| 32 | `Kcs` | `K = B/(2(AB−C²))(p₁ − (C/B)p₂)² + p₂²/2B = 6/7(p₁ − 3/2 p₂)² + 3/2 p₂²` | verified | SymPy, general and numeric. |
| 33 | `QDS` | `S = [[1, −3/2],[0, 1]]`, `D = diag(√(6/7), √(3/2))`, Q = turn by −62.11° | verified | `Q = T(DS)⁻¹ = [[√14/8, 5√2/8],[−5√2/8, √14/8]]`, `QᵀQ = 1`, `det Q = 1`, angle −62.114433°. |
| 34 | `shear` | `p₁ − (C/B)p₂ = (A − C²/B)θ̇₁ = 7/12 θ̇₁` | verified | SymPy, general A, B, C. Units kg m²/s. |
| 35 | `hammer` | `s = l I_s/(A+C) = 16/11 l = 1.45 m`, `X = 4√3/11 Fl = 0.630 Fl`, Y = 0 | verified | `J = F(l, s−l)`; solved `(s−l)/l = (B+C)/(A+C)` in SymPy; `p_Δ = 0` exactly at that s. `l < s < 2l` holds. "0.45 m below the elbow": 0.4545 m. |
| 36 | `motor` | `p = (−J̄, J̄)`, `X = 0`, `Y = √(48/7)J̄ = 2.62J̄` | verified | `L = 0`, `p_Δ = J̄` for general A, B, C (so "every double pendulum" holds); `1/√(2μ) = 4√21/7 = 2.6186`. |
| 37 | `notie` | lower rod hung at its middle: `C = 0`, `B = ml²/12`, `U₂ = 0`, `K = p₁²/2A + p₂²/2B` | verified | Kinetic energy integrated along the rod from −l/2 to l/2 about the elbow in SymPy: `T = (2/3)ml²θ̇₁² + (1/24)ml²θ̇₂²`, i.e. A = 4/3 ml², B = 1/12 ml², no cross term. H then separates (integrable). |
| 38 | `TD` | `T = ½[I(Δ)θ̇₁² + 2(B + C cos Δ)θ̇₁Δ̇ + BΔ̇²]`, `I(Δ) = A + B + 2C cos Δ` | verified | Substitution `θ₂ = θ₁ + Δ` in (6), SymPy; `L = ∂T/∂θ̇₁ = Iθ̇₁ + (B + C cos Δ)Δ̇` also checked. |
| 39 | `E` | `E = L²/2I(Δ) + ½μ(Δ)Δ̇²`, `μ(Δ) = (AB − C²cos²Δ)/I(Δ)` | verified | Completed square in SymPy; the identity `BI − (B+Cc)² = AB − C²c²` checked; Δ = 0 gives (27). |
| 40 | `fold` | folds through when `E > L²/2I_f = (I_s/I_f)X²` | verified | `I(Δ)` is smallest at Δ = π, so the valley's top is `L²/2I_f`; `I_f = 2/3 ml²`, `I_s/I_f = 4`; also run numerically (row N25). |
| 41 | `sixty` | `X² + Y² > 4X² ⇔ Y² > 3X² ⇔ \|Y/X\| > √3 ⇔ more than 60° from the spin axis` | verified | `arccos√(I_f/I_s) = π/3` exactly; general rods `arccos√(I_f/I_s)` follows from (29) and (40). |
| 42 | `lines` | `3p₁² − 114p₁p₂ + 75p₂² = 0`, `p₁ = (19 ∓ 4√21)p₂ = 0.6697p₂ (56.2°)`, `37.33p₂ (1.5°)` | verified | SymPy: 28·(K − (p₁+p₂)²/2I_f) gives exactly that quadratic; roots 0.669697 and 37.3303; directions 56.190° and 1.534°; mapped by T they lie at +60.000° and −60.000°. |

## 2. Numbers in the text, tables and captions

| # | Where | Number in the note | Verdict | Recomputed value and how |
|---|---|---|---|---|
| N1 | §3, fig. strike, §14 | iris strike (3.03, 4.03): K = 32.15 J | verified | 32.153 J from (14); film check `energy(SB)` 32.15. 32.15 J lies between 29.4 and 39.2 J: iris. |
| N2 | §3 | strike (3.53, 1.97): K = 6.10 J | verified | 6.1047 J; film check 6.10. Below 9.8 J: pupil. |
| N3 | §3 | twin turned by 10⁻⁴ rad on the upper rod | verified | `twin_dtheta1=1e-4` on θ₁ in `chaos_map.py`, `kaggle_fractal.py`, film. |
| N4 | §3 | watch 6.67 s for the whole sheet | verified | `chaos_map.py`: 16 000 steps × 0.05/120 s = 6.667 s; `kaggle_fractal.py` `sheet_watch` the same. |
| N5 | fig. map | watch 26.67 s | verified | `kaggle_fractal.py` `eye_watch=26.67` for the eye map, which `spin_fold.py` draws as `eye-struck.webp`. |
| N6 | §3 | distance in 4-D state space, capped at 1, averaged over the watch; `v = clip(log(1000 d̄)/log 1000)`; bright = v > 0.5 | verified | `twin_map`/`advance`: Euclidean distance of (θ₁, θ₂, p₁, p₂), `min(d, 1)` after every RK4 step, mean over all steps; `map_png.py`/`spin_fold.py` `bright`; v > 0.5 is the threshold used by `fig13-eye.js` and `spin_fold.py`. (The method description matches the code line by line; the 4-D distance adds radians and kg m²/s, as the code does.) That it is "the measure of 2swap's swaptube code" is unverifiable, because swaptube was not read here; `chaos_map.py` cites the file and kernel. |
| N7 | §3 | iris twins: tips 0.13 m apart after 2 s, 2.4 m after 4 s | verified | Film's own runs in Chromium: 0.1297 m at 2 s, 2.379 m at 4 s (RK4, h = 1/2400 s, same as the map). |
| N8 | §3 | strike (3.53, 1.97): twins stay within 0.0002 m | verified | Largest tip gap over 0–6.67 s, sampled every 1 ms: 1.57 × 10⁻⁴ m. Map at both strikes (`chaos-map-rods-P20.png`, pixels (694, 287) and (703, 324)): v = 0.922 and 0.000, i.e. bright and dark as stated. |
| N9 | §3 | "Doing this for 921,600 strikes gives Figure @{map}" | wrong, because 921,600 = 1280 × 720 is the whole-sheet map `chaos-map-rods-P20.png` (\|p₁\| ≤ 35.56, \|p₂\| ≤ 20, watch 6.67 s), whereas Figure @{map} is `eye-struck.webp`, drawn by `spin_fold.py` from the fine eye map of `kaggle_fractal.py`: 3840 × 2160 = 8,294,400 strikes over \|p₁\| ≤ 14.4, \|p₂\| ≤ 8.1, watch 26.67 s (the caption's own watch time). Correct: "Doing this for 8,294,400 strikes (3840 × 2160, watch 26.67 s) gives Figure @{map}", or say that the 921,600-strike map is the one the shares in §4 and §13 are counted on. | `kaggle_fractal.py` PAR `eye_px=(3840, 2160)`, `eye_half=(14.4, 8.1)`; docs table row for `kaggle_fractal.py` confirms the eye ran at 3840 × 2160; PNG size read: 1280 × 720. |
| N10 | §5 | 1 ms blow on the iris strike turns the rods by about 0.01 rad; gravity adds less than 4.3 × 10⁻⁵ kg m²/s, against 7.06 | verified | After the blow `θ̇ = M₀⁻¹p = (−5.169, 19.843)` rad/s; with a constant force the angles reach (−0.0026, 0.0099) rad. Bound `(mgl/2)(3\|θ̇₁\| + \|θ̇₂\|)τ²/4 = 4.33 × 10⁻⁵` (angles bounded by (θ̇/2)t): a valid upper bound; for a constant force the integral is 2.9 × 10⁻⁵ with absolute values, 3.5 × 10⁻⁶ with signs. 3.03 + 4.03 = 7.06. Same bound as `derivation_numbers.py` line 107 (compared afterwards). |
| N11 | §4 | `V(0) = −(U₁ + U₂) = −19.6 J` | verified | 14.7 + 4.9. |
| N12 | §4 table | K < 9.8 J: 0.0 % chaotic | verified | Page decoding of `chaos-map-rods-P20.png` in Chromium: 0 of 8 810 pixels. |
| N13 | §4 table | 9.8–29.4 J: 42.4 % | verified | 42.40 % of 17 588 pixels. |
| N14 | §4 table | 29.4–39.2 J: 63.8 % | verified | 63.80 % of 8 794 pixels. |
| N15 | §4 table | 39.2–78.4 J: 32.2 % | verified | 32.20 % of 35 188 pixels. |
| N16 | §4 table | 78.4–196 J: 8.6 %; "2 to 5 times what gravity can trade" | verified | 8.56 % of 105 550 pixels; 78.4/39.2 = 2, 196/39.2 = 5. |
| N17 | §4 table | above 196 J: 2.3 % | verified | 2.33 % of 745 670 pixels. (All six shares are counted on the 6.67 s whole-sheet map, not on the 26.67 s map of Figure @{map}; the table's heading "the map of Fig. 13" is right, but a reader may take it for Figure @{map}.) |
| N18 | §6 | elbow −2.57 m/s, tip +4.29 m/s | verified | −18/7, 30/7. |
| N19 | §6 | push (1, 0): θ̇ = (12/7, −18/7) = (1.71, −2.57) rad/s | verified | SymPy. |
| N20 | §6 | strike (1.5, 1): upper rod still, lower at 3 rad/s | verified | `M₀⁻¹(1.5, 1) = (0, 3)`. |
| N21 | §8 | iris strike: X² = 9.35 J spin, Y² = 22.81 J fold, sum 32.15 J | verified | 9.3457 and 22.8073 J. |
| N22 | §9, fig. twelve | 20 J pure spin (7.10, 3.23), ratio 11:5; pure fold (−1.71, 1.71) | verified | `√(20/K(11,5))·(11,5) = (7.100, 3.227)`; `√(20/K(−1,1))·(−1,1) = (−1.708, 1.708)`. |
| N23 | fig. barrier | 55° from spin: E = 3.04X², turns back at Δ = ±142°; 65°: 5.60X²; at the fold 4 | verified | `1/cos²55° = 3.0396`, `I(Δ) = I_s/3.0396` gives Δ = 142.13°; `1/cos²65° = 5.5989` > 4. Page engine with g = 0: the 55° strike at 40 J reaches max \|Δ\| = 142.126°. |
| N24 | §11 | `I_f = 2/3 ml²`, a quarter of `8/3 ml²` | verified | SymPy. |
| N25 | §12 | table pendulum at 40 J: 50°, 55°, 58° swing back; 62°, 65°, 70° fold through | verified | Page engine (`Fig13.Model`, rods, g = 0, RK4 h = 1/4800 s, 30 s), both signs of the fold: max \|Δ\| = 124.4°, 142.1°, 156.6° (swing back); 62°, 65°, 70° pass Δ = 180° repeatedly. Also 59.5°: 168.4°, back; 60.5°: folds. Energy drift < 6 × 10⁻⁹ J, L drift < 4 × 10⁻¹³. |
| N26 | §13 table | strikes above 196 J within 0.02 rad (1.1°) of a fold line: 65.9 % chaotic | verified | 65.87 % of 18 950 pixels, angle measured between the strike's direction in the (p₁, p₂) plane and the nearer line of (42), lines taken through the centre in both directions. 0.02 rad = 1.15°. |
| N27 | §13 table | 0.02–0.05 rad: 13.6 % | verified | 13.64 % of 28 418 pixels. |
| N28 | §13 table | 0.05–0.10 rad: 2.2 % | verified | 2.21 % of 47 398 pixels. |
| N29 | §13 table | more than 0.10 rad (5.7°): 0.0 % | verified | 0 of 650 904 pixels. (Measured in the straightened plane instead, the shares would be 73.2 / 18.7 / 1.0 / 0.04 %: the table's angles are in the struck plane, as its heading "from the nearer line (42)" implies.) |
| N30 | §13 | mirrored strikes (Y → −Y) get the same verdict 97 % of the time above 196 J and 69 % in the iris | unverifiable, because the numbers come from `spin_fold.py` run on the fine whole-sheet array `sheet.npy` (3840 × 2160), which is not in the repository (docs: "The arrays (113 MB) are not in the repository"). Consistent: `spin_fold.py`'s own method (unrolled grid, bilinear sampling) run on the 1280 × 720 map gives 97.4 % above 196 J and 70.6 % for 9.8–39.2 J; counting pixels directly gives 98.1 % and 64.6 %. | `/tmp/dc13/mirror.py` (spin_fold's lines copied, input the PNG's v); page-decoded PNG in Chromium for the pixel count. |
| N31 | §13 | on the table the straightened map would be an exact mirror image | verified | On the table T depends on Δ only through cos Δ, so (φ, Δ) → (φ, −Δ) is an exact symmetry; Y → −Y is p_Δ → −p_Δ at fixed L. Gravity breaks it: `V = −U₁cos(φ − 5Δ/16) − U₂cos(φ + 11Δ/16)` is not even in Δ. |
| N32 | §15 problem | push (1, 0) starts the tip backwards at 0.86 m/s | verified | `l(θ̇₁+θ̇₂) = −6/7 = −0.857 m/s`. (For the problem's second part, p = (2, 1): +18/7 = 2.57 m/s, forwards.) |
| N33 | §1 | "The figures ... Every number was computed by derivation_numbers.py (exact arithmetic)" | unverifiable, because the agent was told not to read that script before finishing its own derivations; afterwards only the bound of N10 was compared (agrees). |

## 3. Statements in the derivations

| # | Where | Statement | Verdict | Comment |
|---|---|---|---|---|
| S1 | §3 "What p₁ and p₂ are" | "the elbow's motion, of speed lθ̇₁ at the angle θ₁ − θ₂ to the rod, gives ∫ s (m/l) ds · lθ̇₁ cos(θ₁−θ₂)" | wrong, because the elbow's velocity makes the angle θ₁ − θ₂ with the **normal** to the lower rod, not with the rod (when the rods are straight the elbow moves square to the rod). The cross product keeps the component square to the rod, `lθ̇₁ cos(θ₁−θ₂)`. Correct wording: "of speed lθ̇₁, at the angle θ₁ − θ₂ to the normal of the lower rod". The result (11) is right. | SymPy: `û₂ × n̂₁ = cos(θ₁−θ₂)`, `û₂ · n̂₁ = sin(θ₂−θ₁)`. |
| S2 | §2 | the two unit vectors in (3) make the angle θ₁ − θ₂ | verified | `n̂₁ · n̂₂ = cos(θ₁−θ₂)`. |
| S3 | §4 | "T depends on the angles only through θ₁ − θ₂", so the ∂T/∂θ terms cancel in the sum | verified | True at fixed θ̇ and at fixed p; holds regardless of row 18. |
| S4 | §8 | `det J = (A + C + B + C)/I_s = 1`, so `Jᵀ` keeps areas | verified | SymPy. |
| S5 | fig. angles | spin: tip twice as fast as the elbow; fold: elbow back, tip forward, L = 0 | verified | Spin rates (1, 1): tip `2lφ̇`. Fold rates (−5, 11)/16: elbow −5/16, tip +6/16; drawn arrows 16.2 and 19.5 px (ratio 1.20 = 6/5). |
| S6 | §10 | the no-tie machine is never chaotic | verified | With C = 0 and U₂ = 0, H = p₁²/2A + p₂²/2B − U₁ cos θ₁ separates into two one-degree systems. |

## 4. The 12 figures in `notes/fig13/derivation/figs/*.svg`

| Figure | What was measured | Verdict |
|---|---|---|
| `machine.svg` | Gold dots at (229.2, 123.9) and (336.9, 218.5): exactly the midpoints of pin–elbow and elbow–tip; rods equal length (150 px). | verified |
| `strike.svg` | Point at (605.5, 129.6), axes origin (560, 190), 15 px per kg m²/s from the ticks: (3.03, 4.03). | verified |
| `map.svg` (embeds `eye-struck.jpg`) | Ticks: −12 … 12 and −8 … 8 at 28.44 px per unit on both axes (equal scale, so drawn angles are true). Sampled the picture along the expected directions: cyan streak lines at 56.2° and 1.5°, grey spin and fold lines at 24.4° and 135°, as (42) and (26) require. Drawing code (`spin_fold.py`) maps the circles and ±60° lines through `T⁻¹`, so the white ellipses are K = 9.8, 29.4, 39.2 J. | verified (but see N9: the picture is the 8.3-million-strike 26.67 s eye map, not 921,600 strikes) |
| `table.svg` | No numbers or proportions beyond labels. | verified (nothing to contradict) |
| `tie.svg` | Velocity arrows 61.7 / 102.9 px (−2.57 / +4.29 m/s), 41.1 / 20.6 px (+1.71 / −0.86), 0 / 72 px (0 / +3.00): one scale, 24.0 px per m/s, in all three panels; printed ω values equal (20), (21). | verified |
| `ellipses.svg`, left | Three closed curves centred on the origin, long axis at 22.52°, axis ratio 3.51 (3.49 exact; the small excess is the polygon sampling), sizes in ratio √9.8 : √29.4 : √39.2; spin line at 24.42° (= atan 5/11, 24.44°), fold line at 135°, grey long-axis line at 22.51°. | verified |
| `ellipses.svg`, right | The two unit pushes are drawn as arrows of **equal length (110 px)** at 138.57°, under the caption "drawn so that length² = energy they carry" (and the note's caption: "the square of each length is the energy it carries"). | wrong, because the unit push on the upper rod carries `G₁₁ = 6/7 J` and the unit push on the lower rod `G₂₂ = 24/7 J`, four times as much, so the p₂ arrow must be **twice as long** as the p₁ arrow (e.g. 55 px and 110 px). The angle 138.6° is right. |
| `angles.svg` | φ line at 36.16° from down for drawn θ₁ = 20.07°, θ₂ = 71.62°: `(11·20.07 + 5·71.62)/16 = 36.18°`. Spin arrows 52 / 104 px (tip twice the elbow); fold arrows −16.2 / +19.5 px (ratio 6/5). | verified |
| `moves.svg` | Panel 1: ellipses tilt 22.52°, ratio 3.51, spin 24.44°, fold 135°. Shear: ellipses axis-aligned, ratio 1.32 (√(1.5/0.857) = 1.32), spin 55.0° (= direction of (3.5, 5)), fold 158.2° (= (−2.5, 1)). Stretch: circles (ratio 1.006), spin 62.13°, fold 152.11° (perpendicular). Turn: circles, spin 0°, fold 90°. Radii of K = 9.8 and 39.2 J in ratio 2. Label "turn by −62.1°". | verified |
| `twelve.svg` | Left: the 12 dots lie on the K = 20 J ellipse (tilt 22.52°, ratio 3.51); gold at 12.5 px per unit = (7.10, 3.23), blue = (−1.71, 1.71). Right: circle r = 134.2 px, dots every 30°, gold on the X axis, blue on the Y axis. | verified |
| `strikers.svg` | Hammer at 174.5 px below the pin on 120 px rods: 1.454 l = 16/11 l; printed p = F·(l, 5l/11) agrees with (35); the propeller rod's middle sits on the elbow. | verified |
| `straight.svg` (embeds `eye-spin-fold.jpg`) | Ticks −8 … 8 at 22.7 px per √J on both axes (R = 8.8 in `spin_fold.py`); the 60° arc runs from the X axis to 59.97°; cyan pixels of the picture fall only at ±60° and ±120° (four groups of 129–181 pixels, none elsewhere). | verified |
| `barrier.svg` | Black curve against `I_s/I(Δ) = (8/3)/(5/3 + cos Δ)`: largest difference 0.0023 units; value 1.000 at Δ = 0, 3.999 at ±180°; horizontal lines at 3.039, 3.999 and 5.600; dots at Δ = ±142.14° on the 3.04 line. | verified |

## 5. Tally

- Equations: 42 rows, 41 verified, 1 wrong as written (row 18, sign convention of ∂T/∂θ in `pdot`).
- Numbers: 33 rows, 30 verified, 1 wrong (N9, 921,600 strikes for Figure @{map}), 2 unverifiable (N30 the 97 %/69 % mirror agreement, whose fine array is not in the repository but which is reproduced as 97.4 %/70.6 % on the coarse map; N33 the provenance claim). N6 is verified except its attribution to swaptube, which was not read.
- Statements: 6 rows, 5 verified, 1 wrong (S1, "at the angle θ₁ − θ₂ to the rod" should be "to the normal of the rod").
- Figures: 13 rows (12 files, `ellipses.svg` in two panels), 12 verified, 1 wrong (`ellipses.svg` right panel: the p₂ arrow must be twice the p₁ arrow).
- In all: 94 rows, 88 verified, 4 wrong, 2 unverifiable.
