# Fig. 13 note, Part I: plan for the straightening chapter (1 December 2026)

Scope (set by the owning session): only `tools/fig13/fig13_note.html` (Part I of the page's note) and this file. The page itself
is built by `tools/fig13/build_page.py` and is not written here; the preview is built in a scratch worktree. Source of the
physics: `notes/fig13/derivation/straightening.md`, Acts II and III. Numbers: the skill `double-pendulum-momentum-map`,
`tools/fig13/derivation_numbers.py`, and a SymPy re-derivation for general A, B, C (`/tmp/f13/check.py`, not kept in the repository).

## Constraints found while reading

- Equations (1)-(9) keep their numbers: the page's own text, `docs/simulations/fig13-momentum-spirographs.md` and
  `tools/fig13/spin_fold.py` cite "(9)" and "section 6". The new equations are (10) onward; no earlier reference shifts.
- `#n-eye` stays section 5 and `#n-x` stays section 6 (the page links them by anchor). New ids: `n-straight` (7), `n-sixty` (8).
- Adding two sections shifts the final number of every later section by 2. Parts III and IV renumber themselves through
  `build_page.py`; `tools/fig13/butterfly_note.html` writes "section 25" in final numbers (Part IV's target orbit), which must become
  27, and the doc cites "the note's section 9" (Equation to screen), which becomes 11. Neither file is mine to change: report.
- One symbol, one meaning. Part I's equation (3) defines Δ = θ₁ − θ₂; the derivation and the page's spin and fold use
  Δ = θ₂ − θ₁. Switch (3) to Δ = θ₂ − θ₁ (the two sin Δ terms change sign; checked). Part III defines its own Δ locally.
  The kinetic energy is T in (2), so the straightening matrix is written 𝒯; the angle-change matrix is W (J is an impulse);
  the motor's angular impulse is Λ; the hammer's impulse is Ĵ, as in section 2.

## Sections

**5 `#n-eye`, the eye: pupil and iris (rework, light).** Keep the thresholds (7), the table and Example 5.1. Add a closing
sentence that hands the reader on: the streaks (section 6) and the lean (section 7). Add a Key result box (pupil, iris).

**6 `#n-x`, the two streaks (rework).** Replace "switch gravity off" by the air-hockey table: the pendulum lying flat, the pin a
vertical axle, weight and cushion parallel to the axle. In the equations g = 0; adding the last two of (3) the C terms cancel
and d(p₁+p₂)/dt = −U₁ sin θ₁ − U₂ sin θ₂, zero on the table: L conserved (Rafat, Wheatland, Bedding, Sec. III.B). When the table is
honest: at the strike (torque zero hanging; a 1 ms blow on the iris strike gains < 4.3e-5 kg m²/s from gravity against 7.06) and for
hard strikes (gravity trades at most 39.2 J); not in the iris. Keep the skater argument, (8), (9), the separatrix and the table of
shares. Rename I_fold to I_f. Point forward: section 8 derives (8) from the elbow's motion at every bend and finds the 60°.
Add a Key result box. Drop the ★ from the heading (the heavy part moves to section 8).

**7 `#n-straight`, why the eye leans, and how to read it straight (new).**
1. Picture: a child on someone's shoulders, pushed in the back. Model: the hanging position, M₀ = [[A, C], [C, B]], the
   speeds just after a strike from the first two of (3) at θ = 0.
2. The tie: p = (0, 1) gives ω = (−C, A)/(AB − C²) = (−18/7, 48/7) rad/s (10); elbow back at 2.57 m/s, tip forward at 4.29 m/s.
   Upper rod kept still: p₁ = (C/B) p₂ = (3/2) p₂ (11).
3. The lean measured: K = pᵀGp, G = ½M₀⁻¹, eigenvalues (15 ± 9√2)/7 = 3.961, 0.3246 (12); tan 2β = 1, β = 22.5°, axis ratio 3.49 (13);
   angle between the p axes by energy, cos α = −C/√(AB) = −3/4, α = 138.6° (14). Key result · the lean.
4. ★ Spin and fold, the same pendulum by other angles (picture: a dancing couple, a skater). θ = eφ + wΔ (15); T split (16);
   no cross term fixes a = −(B + C)/I_s, φ = (11θ₁ + 5θ₂)/16, Δ = θ₂ − θ₁ (17); I_s = 8/3, μ = (AB − C²)/I_s = 7/96 (18) with the check
   (1/3)(2m)(2l)²; momenta by the chain rule: L = p₁ + p₂, p_Δ = (11p₂ − 5p₁)/16, "momenta change with the transpose" (19);
   K = X² + Y², X = L/√(2I_s), Y = p_Δ/√(2μ) = √(μ/2)(θ̇₂ − θ̇₁) (20); the matrix 𝒯 (21). Restated unstarred after the passage.
5. Why 𝒯 can be undone: det W = 1, det 𝒯 = 1/(2√(det M₀)) = 3/√7 = 1.134, 𝒯⁻¹ (22).
6. Why this 𝒯: every Q𝒯 with Q a rotation also makes circles; physics fixes the turn: Y = 0 is pure spin (p ∝ (11, 5), 24.4° on the
   sheet), X = 0 is pure fold (p ∝ (−1, 1), 135°).
7. Shear, stretch and turn as one way to animate it: K completed square (23); S, D, Q, turn −62.11° (24); the shear's meaning
   p₁ − (C/B)p₂ = (A − C²/B)θ̇₁ = (7/12)θ̇₁ (25).
8. Example 7.1 · the iris strike (3.03, 4.03): K = 32.15 J; ω = (−5.17, 19.84) rad/s; L = 7.06, p_Δ = 1.824; X² = 9.35 J spin,
   Y² = 22.81 J fold.
9. Does the pendulum change: no. The striking machine: hammer at r = l(B + C)/(A + C) = 5l/11 below the elbow, 16l/11 below the pin,
   X = (4√3/11)Ĵl = 0.630 Ĵl (26); elbow motor, X = 0 for any rods, Y = Λ/√(2μ) = (4√21/7)Λ = 2.62 Λ (27). The machine with no tie
   (C = 0, lower rod hung at its middle, B = ml²/12, U₂ = 0): K = p₁²/2A + p₂²/2B (28), upright, never chaotic, a different machine.
   Key result · the straightening.

**8 `#n-sixty`, the streaks at 60° from pure spin ★ (new).**
1. Picture: the skater pulling in her arms. On the table L is fixed.
2. T in θ₁ and Δ: I(Δ) = A + B + 2C cos Δ (29); L = I(Δ)θ̇₁ + (B + C cos Δ)Δ̇ (30); completing the square,
   E = L²/2I(Δ) + ½μ(Δ)Δ̇², μ(Δ) = (AB − C² cos²Δ)/I(Δ) (31), with the algebra BI − (B + Cc)² = AB − C²c² shown.
   At Δ = 0 this is (18). The elbow is a ball in a valley of height L²/2I(Δ).
3. Folds through iff E > L²/2I_f = (I_s/I_f)X² (32): this is (8) again. I_f = 2/3 (check: two rods about one end), I_s/I_f = 4.
4. Y² > 3X², more than 60° from pure spin; in general arccos √(I_f/I_s) (33). The lines (9) map to ±60.000° (SymPy).
5. Figure 8.1 (inline SVG, house style, plotted from (31)): I_s/I(Δ) against Δ, with the levels 3.04 and 5.60.
6. Example 8.1 · two strikes of 40 J at 55° and 65° from pure spin: E/X² = 1/cos²ψ = 3.04 (turns back at Δ = ±142.1°) and 5.60
   (folds through); their (p₁, p₂) from 𝒯⁻¹.
7. Gravity back: the separatrix, link back to section 6's table. Key result · the 60°.

**10 `#n-limits`, Problems (additions):** the push on the upper rod alone (tip backwards at 0.86 m/s); a blow on the upper rod at any
depth lies 62.1° from pure spin and so folds through on the table; the lower rod three times as heavy (the page's "Try this"
button): A, B, C, I_s, I_f and the angle of the streaks.

Also: abstract (one sentence on the lean and the 60°, the last sentence kept word for word because `build_page.py` matches it), the
contents list, "Sections 4 to 8" in section 1, a pointer to section 7 at the end of section 2, Rafat et al. in the sources.

## Numbers and how they are measured

- Exact algebra and every equal-rod number above: SymPy with general A, B, C (identities K = X² + Y², det W = 1,
  det 𝒯 = 1/(2√det M₀), the valley (31), the hammer depth, the shear), then substituted. Cross-checked against
  `python3 tools/fig13/derivation_numbers.py` (tilt 22.5°, ratio 3.4934, α = 138.590°, turn −62.114°, bound 4.33e-5, lines 56.19° and 1.53°,
  60.000°).
- Map shares (the tables in sections 5 and 6) are not re-measured: they are the existing, measured values of the note.
- No simulation is run for the 55° and 65° example: the turning angle follows from (31) exactly.
- Rendering: build the page in a scratch worktree, open it in headless Chromium, check that KaTeX renders every new equation
  without errors, that the tags run 1 … N in order, and that the figure and boxes display; screenshot the new sections.
