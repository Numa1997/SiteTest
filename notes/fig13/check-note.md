# Fig. 13 lecture note, Part I, sections 5 to 8: independent check

Checked 1 December 2026 by the `derivation-checker` agent. Scope: `#n-eye` (5), `#n-x` (6), `#n-straight` (7), `#n-sixty` (8) of
`public/simulations/momentum-spirographs.html`, equations (7) to (33), and equation (3) with its new Δ = θ₂ − θ₁. Source text:
`tools/fig13/fig13_note.html`; lines 74 to 255 of it are identical to lines 845 to 1026 of the page (diff empty). `notes/fig13/plan.md`
was not read. `tools/fig13/derivation_numbers.py` was opened only after all derivations below were finished, and only for the origin
of one number (the 1 ms bound of section 6).

## How it was checked

1. **Algebra**: every numbered equation re-derived in SymPy 1.14 (`python3 -I`), with A, B, C, U₁, U₂ kept as symbols and the equal
   rods (A = 4/3, B = 1/3, C = 1/2 kg m², U₁ = 14.7, U₂ = 4.9 J) put in at the end as exact fractions.
2. **Numbers**: recomputed in headless Chromium 158 (Playwright) on the served page. The inline script of the page was taken from the
   loaded document and its own physics code run unchanged: `par`, `setPar`, `deriv`, `rk4`, `rk4n`, `H = 1/4500 s`, `strikeKE`,
   `foldsThrough`, `mapValue`, the fold-line formula of `drawAnat`, and the map picture `images/fig13/chaos-map-rods-P20.png`
   decoded as the page decodes it (v = (alpha/255)^1.25). No page error was raised.
3. **Map picture against the equations**: 1500 random pixels (250 per energy band) recomputed from equation (6) with the page's own
   `rk4n` (16 000 steps of 6.67/16000 s, twin δθ₁ = 10⁻⁴). The class "chaotic" (v > 0.5) agreed with the picture on 1500 of 1500;
   the mean difference in v was below 0.001 in every band. The picture is therefore a faithful store of what (6) gives.
4. **Typesetting**: with the note scrolled into view, KaTeX set all maths of sections 2 and 5 to 8 without one error; the displayed
   tags are (1) to (4), (7), (8), (9), (10) to (28), (29) to (33), in order, none missing or doubled.

## Result in one paragraph

All 28 equations, (3) and (7) to (33), are algebraically right except one clause of (33), whose inequality points the wrong way. Of the numbers, two rows
are wrong: the sentence of section 6 that gives all 38 "ring" cells a tip that never reaches the pin (true on the table, false for 6 of
them on the hanging pendulum the page shows), and the printed arithmetic of Example 5.1 (the line as printed gives 6.27, not 6.26).
Everything else is verified. Nothing was unverifiable.

## Wrong rows

| Where | The note says | Verdict |
|---|---|---|
| (33), last clause | "for any rods: cos²ψ > I_f/I_s" as the condition that the elbow folds through | **wrong, because** (32) is E > (I_s/I_f) X² and cos²ψ = X²/(X² + Y²) = X²/E, so folding through is **cos²ψ < I_f/I_s** (equivalently tan²ψ > I_s/I_f − 1, ψ > arccos√(I_f/I_s)). For the equal rods this is cos²ψ < 1/4, ψ > 60°, as the first three statements of (33) correctly say; the general clause contradicts them. The border angle arccos√(I_f/I_s) quoted in the text and in the key result is right. |
| Section 6, after the second table | "on the side where (8) holds the tip draws lobes through the pin (60 of the hundred cells), on the other side rings that never reach the pin (38 cells)" | **wrong, because** the counts 60 / 38 / 2 are right as a sorting by (8) (`foldsThrough`: 60 true, 40 false, 2 of the 40 in the pupil), and on the table (g = 0, 20 s each at the page's step) all 60 fold through and all 38 never do; but on the hanging pendulum the page shows (g = 9.8), **6 of the 38 do fold through and their tips pass through the pin**: (±10.67, ±2), K = 56.4 J, first at 0.68 s; (±17.78, ±2), K = 193.2 J, first at 2.49 s (map value 0.54 to 0.56, chaotic); (±10.67, ±6), K = 56.4 J, first at 12.59 s (smallest tip distance 2·10⁻⁴ m). Correct statement: with gravity, 60 cells draw lobes, **32** draw rings, 6 cells on the ring side near the 1.5° line or at low energy fold through now and then. (All 60 lobe cells pass the fold within 3 s with gravity, so that half of the sentence holds.) |
| Example 5.1 | "K = 6/7 (3.56)² − 18/7 (3.56)(2) + 24/7 (2)² = 6.26 J" | **wrong, because** the line as printed evaluates to 6.2688 = **6.27 J**. The value 6.26 belongs to the true cell centre p₁ = 32/9 = 3.5556: K = 6.2646 J (page: `strikeKE` = 6.26455). Either print 3.556 or write 6.27. The conclusion (inside the pupil, K < 9.8 J) is not affected. |

## Equations

| Eq. | Content | Verdict | Check, units, limits |
|---|---|---|---|
| (3) | Hamilton's equations, Δ = θ₂ − θ₁ | verified | From (2): solved p = ∂T/∂θ̇ for θ̇, formed H, took −∂H/∂θᵢ. θ̇₁, θ̇₂ as printed (cos Δ is even, so the sign of Δ does not matter there); ṗ₁ = +C θ̇₁θ̇₂ sin Δ − U₁ sin θ₁ and ṗ₂ = −C θ̇₁θ̇₂ sin Δ − U₂ sin θ₂ hold **only** with Δ = θ₂ − θ₁ (the other sign convention fails the SymPy test). Matches the code: `deriv` uses d = θ₁ − θ₂ = −Δ, e = C w₁w₂ sin d, ṗ₁ = −e − U₁ sin θ₁, ṗ₂ = +e − U₂ sin θ₂, the same thing. Units: C θ̇² in kg m²/s² = N m. Limit C = 0: two uncoupled equations. Remark: the comment block above `deriv` writes "sin(D)" with D = θ₁ − θ₂, the opposite sign to the note's Δ; code and note agree, only the comment's letter differs. |
| (7) | 2U₂ = 9.8, 2U₁ = 29.4, 2(U₁ + U₂) = 39.2 J | verified | V(0, π) − V(0, 0), V(π, 0) − V(0, 0), V(π, π) − V(0, 0) from (2) = 49/5, 147/5, 196/5 J. Page: 9.8, 29.4, 39.2. |
| (8) | K > (p₁ + p₂)²/2I_f ⇔ 3p₁² − 114p₁p₂ + 75p₂² > 0 | verified | I_f = A + B − 2C from (2) at θ₂ = θ₁ + π, θ̇₂ = θ̇₁; = 2/3 kg m². 28·(K − L²/2I_f) = 3p₁² − 114p₁p₂ + 75p₂² exactly. Both sides energy. Same expression as the page's `foldsThrough`. |
| (9) | p₁ = (19 ∓ 4√21) p₂; 0.6697 (56.2°), 37.33 (1.5°) | verified | Roots 19 ∓ 4√21 = 0.669697, 37.3303; angles 56.190°, 1.5345°. The page draws its fold lines at 0.66970 and 37.33030. |
| (10) | M₀⁻¹(0, 1) = (−C, A)/(AB − C²) = (−18/7, 48/7) = (−2.57, 6.86) rad/s | verified | Exact. (kg m²/s)/(kg m²) = rad/s. Elbow −2.571 m/s, tip +4.286 m/s; twist (1, 0) gives (12/7, −18/7). Limit C = 0: no backward kick. |
| (11) | Bp₁ − Cp₂ = 0 ⇔ p₁ = (3/2) p₂ | verified | M₀⁻¹(1.5, 1) = (0, 3) rad/s exactly. |
| (12) | G = ½M₀⁻¹ = ((6/7, −9/7), (−9/7, 24/7)); λ± = (15 ± 9√2)/7 = 3.961, 0.3246 | verified | tr G = 30/7, det G = 9/7; eigenvalues 3.96113, 0.324583. Unit 1/(kg m²). |
| (13) | tan 2β = 1, β = 22.5°, axis ratio 3.49 | verified | 2G₁₂/(G₁₁ − G₂₂) = (−18/7)/(−18/7) = 1; the direction 22.5° put into G gives λ₋ exactly, so it is the long axis; √(λ₊/λ₋) = 3.4934. The page's own ellipse routine has its longest radius at 22.50°, ratio 3.4934. |
| (14) | cos α = −C/√(AB) = −3/4, α = 138.6° | verified | G₁₂/√(G₁₁G₂₂) = −C/√(AB) for any rods (square checked symbolically, sign negative); α = 138.590°. Limit C = 0: 90°. |
| (15) | θ₁ = φ + aΔ, θ₂ = φ + (1 + a)Δ; e = (1, 1), w = (a, 1 + a) | verified | θ₂ − θ₁ = Δ identically; the time derivative is linear. |
| (16) | T = ½(eᵀM₀e)φ̇² + (eᵀM₀w)φ̇Δ̇ + ½(wᵀM₀w)Δ̇² | verified | Expansion of the quadratic form with M₀ symmetric. |
| (17) | a = −(B + C)/I_s; φ = (11θ₁ + 5θ₂)/16; w = (−5/16, 11/16) | verified | Solved eᵀM₀w = 0 for a. Weights (A + C)/I_s = 11/16 and (B + C)/I_s = 5/16 add to 1. Limit C = 0: weights A/(A + B), B/(A + B). |
| (18) | I_s = A + B + 2C = 8/3; μ = (AB − C²)/I_s = 7/96 kg m²; T = ½I_sφ̇² + ½μΔ̇² | verified | Both exact; the bracket identity A(B + C)² − 2C(B + C)(A + C) + B(A + C)² = (AB − C²) I_s holds. Stick check ⅓(2m)(2l)² = 8/3. Limit C = 0: μ = AB/(A + B), the reduced-mass form. |
| (19) | p_φ = p₁ + p₂ = L; p_Δ = (−(B + C)p₁ + (A + C)p₂)/I_s = (11p₂ − 5p₁)/16 | verified | Wᵀp with W = (e w); det W = 1. |
| (20) | K = L²/2I_s + p_Δ²/2μ = X² + Y²; Y = √(μ/2)(θ̇₂ − θ̇₁) | verified | Identity with (4) for any rods; Y form checked with θ̇ = M₀⁻¹p. X, Y in kg^½ m/s = √J. |
| (21) | 𝒯 = ((√3/4, √3/4), (−5√21/28, 11√21/28)) = ((0.4330, 0.4330), (−0.8183, 1.8003)) | verified | Exact entries; 0.43301, 0.43301, −0.81832, 1.8003. 𝒯ᵀ𝒯 = G for any rods. Unit 1/√(kg m²) = √J/(kg m²/s). |
| (22) | det 𝒯 = 1/(2√(AB − C²)) = 3/√7 = 1.134; 𝒯⁻¹ = ((11√3/12, −√21/12), (5√3/12, √21/12)) = ((1.5877, −0.3819), (0.7217, 0.3819)) | verified | det general and = 3√7/7 = 1.1339; inverse exact; 1.5877, −0.38188, 0.72169, 0.38188. |
| (23) | K = B/(2(AB − C²)) (p₁ − (C/B)p₂)² + p₂²/2B = (6/7)(p₁ − (3/2)p₂)² + (3/2)p₂² | verified | Identity with (4); coefficients 6/7 and 3/2 (they carry the unit 1/(kg m²)). |
| (24) | S, D, Q with 𝒯 = QDS; Q = ((√14/8, 5√2/8), (−5√2/8, √14/8)), turn by −62.11° | verified | Q = 𝒯(DS)⁻¹ comes out exactly as printed; QᵀQ = 1, det Q = +1, angle −62.114°. |
| (25) | p₁ − (C/B)p₂ = (A − C²/B) θ̇₁ = (7/12) θ̇₁ | verified | Exact; 7/12 kg m². |
| (26) | r/l₁ = (B + C)/(A + C), r = (5/11) l = 0.455 m, 16/11 l = 1.45 m; X = (4√3/11) Ĵl = 0.630 Ĵl, Y = 0 | verified | 5/11 = 0.4545; X/(Ĵl) = (16/11)/√(16/3) = 4√3/11 = 0.62984; Y = 0 exactly. Remark on units: 0.630 is not a pure number, it carries 1/√(2I_s) and holds for the 1 kg, 1 m rods (unit kg^−½ m⁻¹). |
| (27) | X = 0, Y = Λ/√(2μ) = (4√21/7) Λ = 2.62 Λ | verified | p_Δ(−Λ, Λ) = Λ for any rods; 1/√(7/48) = 4√21/7 = 2.6186. Same unit remark as (26). |
| (28) | C = 0: K = p₁²/2A + p₂²/2B; ṗ₂ = 0, θ̇₁ = p₁/A, ṗ₁ = −U₁ sin θ₁ | verified | (4) and (3) with C = 0, U₂ = 0. |
| (29) | T = ½[I(Δ)θ̇₁² + 2(B + C cos Δ)θ̇₁Δ̇ + BΔ̇²], I(Δ) = A + B + 2C cos Δ | verified | Substitution θ₂ = θ₁ + Δ in (2). I(0) = I_s, I(π) = I_f. |
| (30) | L = ∂T/∂θ̇₁ = I(Δ)θ̇₁ + (B + C cos Δ)Δ̇ | verified | Equal to p₁ + p₂ of the old description, identically. |
| (31) | E = L²/2I(Δ) + ½μ(Δ)Δ̇², μ(Δ) = B − (B + C cos Δ)²/I = (AB − C² cos²Δ)/I | verified | Both forms; μ(0) = μ of (18); μ(Δ) > 0 because AB > C². By simulation on the table (page's `rk4n`, g = 0, 20 s): L constant to 2·10⁻¹³, energy to 3·10⁻⁹ J. |
| (32) | E > L²/2I_f = (I_s/I_f) X² | verified | I_s/I_f = 4 for the equal rods; in X, Y the quantity K − L²/2I_f is exactly Y² − 3X². |
| (33) | X² + Y² > 4X² ⇔ Y² > 3X² ⇔ ψ > 60° | verified | See also the lines row below: (9) maps to ψ = ±60.0000000°, Y/X = ±√3 exactly. |
| (33) | "for any rods: cos²ψ > I_f/I_s" | **wrong** | See "Wrong rows": correct is cos²ψ < I_f/I_s. |

## Numbers

Columns: what the note prints, what the recomputation gives, verdict. "Page" means the page's own code in Chromium.

### Section 5

| Number in the note | Recomputed | Verdict |
|---|---|---|
| Pupil semi-axes 5.49 and 1.57 kg m²/s, tilt 22.5° | √(9.8/λ∓) = 5.4948, 1.5729 (SymPy); page's ellipse: 5.4948, 1.5729, 22.50° | verified |
| Pupil is 0.96 % of the sheet, 0.0 % chaotic | map picture: 8810 of 921 600 pixels = 0.956 %, 0 chaotic; area formula πK/√(det G) over 71.11 × 40 gives 0.9546 % | verified |
| Table row 9.8 to 29.4 J: 1.91 %, 42.4 % | 1.908 %, 42.40 % (area formula 1.909 %) | verified |
| Table row 29.4 to 39.2 J: 0.95 %, 63.8 % | 0.954 %, 63.80 % | verified |
| Table row 39.2 to 78.4 J: 3.82 %, 32.2 % | 3.818 %, 32.20 % | verified |
| Table row 78.4 to 196 J: 11.45 %, 8.6 % | 11.453 %, 8.56 % | verified |
| Table row above 196 J: 80.91 %, 2.3 % | 80.910 %, 2.33 % (the 196 J ellipse reaches p₁ = ±22.9, p₂ = ±11.4, inside the sheet) | verified |
| 78.4 and 196 J are 2 and 5 times 39.2 J | exact | verified |
| "Two cells in the pupil", (3.56, 2) and (−3.56, −2) | page: exactly two cells have K < 9.8 J, (±3.5556, ±2) | verified |
| K = 6.26 J for these cells, with the arithmetic printed with 3.56 | cell centre 32/9: 6.2646 J; the printed line with 3.56: 6.2688 J | **wrong, because** the printed line gives 6.27 (see "Wrong rows") |
| Mirror partners (3.56, −2), (−3.56, 2): K = 42.8 J | 42.836 J (page: 42.83598) | verified |
| "just outside the 39.2 J ellipse, where a third of the strikes are still chaotic" | 42.8 > 39.2; band 39.2 to 78.4 J is 32.2 % chaotic | verified |
| "the map calls both chaotic" | page's `mapValue`: 0.831 and 0.829, both > 0.5 | verified |
| Key result: "up to 64 %", "only 2.3 %", "five times 39.2 J" | 63.8 %, 2.33 %, 196 J | verified |
| Lead: "Press Energy limits to see the curves of this section on the figure" | the button draws the 9.8 J and the 39.2 J ellipse and the two fold lines; the middle threshold of (7), 29.4 J, is not drawn | verified (two of the three curves) |

### Section 6

| Number in the note | Recomputed | Verdict |
|---|---|---|
| d(p₁ + p₂)/dt = −U₁ sin θ₁ − U₂ sin θ₂ | sum of the last two of (3), exact | verified |
| The *Gravity* slider reaches 0 | `<input id="g" min="0" max="25" step="0.1">` | verified |
| I_f = A + B − 2C = 2/3 kg m² | exact; page: 0.6667 | verified |
| Blow of 1 ms, Example 7.1: gravity adds "less than 4.3 × 10⁻⁵ kg m²/s" against 7.06 | Constant force over 1 ms with gravity on (page's `deriv` plus the force, RK4): ΔL from gravity = −3.5 × 10⁻⁶. Whole impulse at the first instant, then 1 ms free (page's `rk4n`): −1.06 × 10⁻⁵, the largest any one-directional blow can give. The 4.3 × 10⁻⁵ is the bound (U₁\|θ̇₁\| + U₂\|θ̇₂\|) τ²/4 = 4.33 × 10⁻⁵, which assumes θ ≤ θ̇t/2 (true for a constant force). | verified (as an upper bound; the real figure is 4 to 12 times smaller) |
| 2(U₁ + U₂) = 39.2 J | exact | verified |
| Second table, within 0.02 rad (1.1°): 2.06 %, 65.9 % | 18 950 pixels = 2.056 %, 65.87 % (0.02 rad = 1.146°) | verified |
| 0.02 to 0.05 rad: 3.08 %, 13.6 % | 3.084 %, 13.64 % | verified |
| 0.05 to 0.10 rad: 5.14 %, 2.2 % | 5.143 %, 2.21 % | verified |
| More than 0.10 rad (5.7°): 70.63 %, 0.0 % | 650 904 pixels = 70.628 %, 0 chaotic (0.10 rad = 5.73°). The four shares add to 80.91 %, the "above 196 J" row. | verified |
| "60 of the hundred cells … 38 cells … the remaining two" as a sorting by (8) | `foldsThrough`: 60 true, 40 false of which 2 in the pupil | verified |
| The same sentence as a description of what the cells draw | g = 0: 60 lobes, 38 rings. g = 9.8: 60 lobes, 32 rings, 6 ring-side cells fold through | **wrong, because** 6 of the 38 reach the pin with gravity on (see "Wrong rows") |
| Key result: "within 0.02 rad 66 %, beyond 0.1 rad none" | 65.87 %, 0 of 650 904 | verified |

### Section 7

| Number in the note | Recomputed | Verdict |
|---|---|---|
| (10): elbow −2.57 m/s, tip +4.29 m/s | −18/7 = −2.571, 30/7 = 4.286 | verified |
| Twist (1, 0) gives (12/7, −18/7) rad/s | exact | verified |
| Strike (1.5, 1): θ̇₂ = 3 rad/s, upper rod still | (0, 3) exact | verified |
| G₁₁ + G₂₂ = 30/7, det G = 9/7 | exact | verified |
| Semi-axes 5.49 and 1.57 from √(K/λ) at 9.8 J | 5.4948, 1.5729 | verified |
| "β = 112.5° is the short axis; 22.5° gives λ₋ = 0.3246" | exact | verified |
| Pure spin along M₀e ∝ (11, 5), 24.4° above the p₁ axis | M₀e = (11/6, 5/6); 24.444° | verified |
| Pure fold along (−1, 1), 135°; the two 110.6° apart on paper | 110.556° | verified |
| (11, 5) G (−1, 1)ᵀ = 0 | exact 0 | verified |
| Inverse change of angles θ₁ = φ − (5/16)Δ, θ₂ = φ + (11/16)Δ, det W = 1 | exact | verified |
| Example 7.1: K(3.03, 4.03) = 32.15 J, in the iris | 32.1530 J (page: 32.15297); between 29.4 and 39.2 | verified |
| Example 7.1: θ̇ = (−5.17, 19.84) rad/s | page's `deriv`: (−5.1686, 19.8429) | verified |
| Example 7.1: elbow back at 5.17 m/s, tip forward at 14.67 m/s | 5.169, 14.674 | verified |
| Example 7.1: L = 7.06, p_Δ = 1.824 kg m²/s | 7.06, 1.8237 | verified |
| Example 7.1: X² = 7.06²/(16/3) = 9.35 J, Y² = 1.824²/(7/48) = 22.81 J, sum 32.15 J | 9.3457, 22.807 (22.814 from the rounded 1.824), sum 32.153 | verified |
| Example 7.1: X = 0.4330 × 7.06 = 3.057, Y = −0.8183 × 3.03 + 1.8003 × 4.03 = 4.776 √J | 3.0571, 4.7757 (with the rounded coefficients 3.0570, 4.7758) | verified |
| (26): 0.455 m, 1.45 m, 0.630 | 0.4545, 1.4545, 0.62984 | verified |
| (27): 2.62 | 2.6186 | verified |
| Propeller: a₂ = 0 gives C = 0, U₂ = 0, B = ml²/12 | from (1) | verified |
| Key results: 22.5°, 3.49, 138.6°, det 𝒯 = 3/√7, shear 3/2 = C/B | as in (11) to (14), (22), (24) | verified |

### Section 8

| Number in the note | Recomputed | Verdict |
|---|---|---|
| I(0) = I_s = 8/3, I(π) = I_f = 2/3 kg m², I_s = 4I_f; folded check 2 · ⅓ml² | exact | verified |
| Figure 8.1 caption: I_s/I(Δ) = (8/3)/(5/3 + cos Δ), 1 straight, 4 folded | exact: 8/(5 + 3 cos Δ) | verified |
| Figure 8.1 as drawn: curve, dashed levels, turning points | 361 plotted points agree with (8/3)/(5/3 + cos Δ) to 0.002 (the rounding of the coordinates); dashed lines at 3.039 and 5.598; open circles at Δ = ±142.11° | verified |
| The lines of (9) lie at +60.000° and −60.000° | 𝒯(0.6697, 1) and 𝒯(37.33, 1): ψ = +60.0000000°, −60.0000000°; Y/X = ±√3 exactly | verified |
| Example 8.1, 55°: X = 3.628, Y = 5.181 √J; strike (3.781, 4.596) | 3.6276, 5.1808; (3.7812, 4.5964); page: K = 39.999 J | verified |
| Example 8.1, 55°: E/X² = 3.04; I(Δ) = 0.877 kg m²; cos Δ = −0.789; Δ = ±142.1° | 3.0396; 0.8773; −0.7894; 142.13° | verified |
| Example 8.1, 55°, by simulation | page's `rk4n`, g = 0, 20 s: largest bend 142.12°, the elbow never folds, the tip never comes nearer the pin than 0.649 m (a ring) | verified |
| Example 8.1, 65°: strike (2.055, 4.118); E/X² = 5.60 | (2.0548, 4.1179); 5.5989; page: K = 40.000 J | verified |
| Example 8.1, 65°, by simulation | g = 0, 20 s: Δ keeps turning (16 469° in 20 s), the tip passes the pin (smallest distance 2·10⁻⁵ m) | verified |
| Example 7.1 lies at ψ = 57.4°, "just inside the line", 32 J, in the iris | atan(4.7757/3.0571) = 57.375°; `foldsThrough` false; map value there 0.92 (chaotic) | verified |
| Other rods: arccos√(I_f/I_s) | follows from (32); 60° for the equal rods | verified |

## The method as the note describes it, against the code

Sections 5 to 8 make these statements about what the page computes; each was compared with the lines of the page's script.

| Statement in the note | Code | Verdict |
|---|---|---|
| The page integrates the four equations (3) | `deriv` (and its unrolled copy `rk4n`): w₁ = (Bp₁ − C cos d p₂)/det, w₂ = (Ap₂ − C cos d p₁)/det, det = AB − C² cos² d, ṗ₁ = −C w₁w₂ sin d − U₁ sin θ₁, ṗ₂ = +C w₁w₂ sin d − U₂ sin θ₂ with d = θ₁ − θ₂ = −Δ | verified: term by term the same as (3) |
| A, B, C, U₁, U₂ of (1) for equal uniform rods | `setPar`: 1.3333, 0.3333, 0.5, 14.7, 4.9 | verified |
| The energy of a strike is (4) | `strikeKE` = (Bp₁² − 2Cp₁p₂ + Ap₂²)/(2(AB − C²)) | verified |
| The curves of *Energy limits* are ellipses of (4) at the thresholds (7) | `ellipse(2U₂)` and `ellipse(2(U₁ + U₂))`; 2U₁ is not drawn | verified for the two drawn |
| The streak lines are (9), from condition (8) | `drawAnat`: a = B/det − 1/I_f, b = −2C/det − 2/I_f, c = A/det − 1/I_f, roots of a k² + b k + c = 0; gives 0.66970 and 37.33030. `foldsThrough` is (8). | verified |
| "On the page [the table] is the Gravity slider at 0" | slider `g` has min 0; with g = 0 `setPar` gives U₁ = U₂ = 0 and the readout uses `foldsThrough` | verified |
| The hundred cells are the strikes ±3.56, ±10.67, ±17.78, ±24.89, ±32 by ±2, ±6, ±10, ±14, ±18 | `build`: 3.5556, 10.6667, 17.7778, 24.8889, 32 by 2, 6, 10, 14, 18 | verified |
| The map numbers are "measured on the map" with chaotic = v > 0.5 | read from the picture the page loads, pixel centres p₁ = ((x + ½)/1280 − ½)·71.11, p₂ = (½ − (y + ½)/720)·40; spot check of 1500 pixels against (6) with the page's RK4: 1500 agree | verified |

## Count

29 equation rows (equation 3 and equations 7 to 33, with (33) split in two): 28 verified, 1 wrong.
58 number rows: 56 verified, 2 wrong. 8 method rows: 8 verified. No row unverifiable.
