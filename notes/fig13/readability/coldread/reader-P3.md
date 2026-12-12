# P3 — cold read of chapters 00, 09, 10, 11 (Fig. 13)

Reader: bachelor in physics, no other file opened. Scratch algebra: `p3_check.py`, `p3_check2.py` in this folder (all SymPy).
Severity counts: BLOCKER 0 · MAJOR 11 · MINOR 22.

## Findings

1. **00:20–21** · cat 5 · MINOR. The sentence "In its dark pupil, strikes below 9.8 J, too weak to throw the lower rod over the top, no twins part on this short map." does not parse.
   Fix: "Its dark pupil holds the strikes below 9.8 J, too weak to throw the lower rod over the top; on this short map no twins there part."

2. **00:22–23** · cat 4 · MAJOR. The abstract says "Two streaks hold strikes whose elbow just fails to fold through." Chapter 9 says the opposite: the streaks are the borderline itself (§9.5, l. 249–251). Strikes on *both* sides of it linger and turn chaotic (§9.7 l. 352–354, §9.8). Folding through is decided afresh at each passage.
   Fix: "Two streaks hold the strikes that carry just enough energy to fold the elbow through, on either side of the border."

3. **00:58–60, and throughout 09/10/11** · cat 5 · MAJOR. "The page" is never defined, but it carries the evidence: "page sec. 14", "Unmarked text is derived on the page", "page Figure 8.1" (09:205), "the page's (8), (32), (49) and (84)" (09:219–220, 280–281), "(59)" in the symbol table (00:197–198), "page section 6/9/21/24/53". A cold reader cannot tell whether "the page" is this text, a website or a draft. The page's own equation numbers ((59), (84)) clash with the chapter numbering (9.8).
   Fix: in 0.3 add "**The page** is the web page of Fig. 13 on phyeinusul.com, whose numbered sections and equations this story rewrites; 'page sec. 6' points there." Change "Unmarked text is derived on the page" to "Unmarked text is derived here." Replace "(59)" in the table by the chapter-14 equation number. Move the "page's (8), (32), (49), (84)" sentences (09:219–220, 280–281) to Data notes.

4. **00:80 with 09:409–420** · cat 1/5 · MAJOR. "Chaotic (by the glow)" means "bright on the glow map", but no brightness threshold is given anywhere. It is also unclear whether "chaotic" = "parted": the abstract says "64 % part", and 09's table has a "Chaotic" column. The 09 table also does not say (a) which map, (b) which watch, or (c) in which plane "angle from the nearer line" is measured. The sheet angle atan2(p₂,p₁) and χ differ by the nonlinear-in-angle map 𝒯, so 0.02 rad means different things in each.
   Fix: in the 00 word table write "chaotic (by the glow) | glow value v ≥ [threshold] on the 6.67 s glow map". Head 09's table "…on the glow map (921 600 strikes, 6.67 s); angle measured on the sheet, atan2(p₂, p₁) [or: in χ]; 'chaotic' = v ≥ …".

5. **00:90 ("One symbol has one meaning")** · cat 1 · MINOR (grouped). This promise is broken locally in several places:
   - r: the struck-point distance in the table, but p₁/p₂ in 09:236 and 3μλ/(1+3μ+μλ²) in 10:237;
   - c: the time-scale factor in the table, but cos Δ in 09:196 and a matrix entry in 10:177;
   - a: the a₁, a₂ of the table, but a matrix entry in 10:177;
   - R: time reversal in the table, but the rotation R(β) in 10:175, where the table says Rot(·);
   - δ: the lobe turn, but also used as a variation prefix (δΔ, δE in 09:318–354, δθ in d(t));
   - m: mass, but m(β) is an inertia in 10:193;
   - tilde: dimensionless quantity in 10:62–64, but the dome coordinate X̃ in the table.
   Fix: in 09 use ρ = p₁/p₂ (or s); write cos Δ directly in 09:196–197; in 10:177 use (g₁₁, g₁₂, g₂₂) and Rot(β); in 10:237 use κ_s or ρ; write I_e(β) for m(β); in 10 use a hat or subscript * for dimensionless quantities.

6. **00:123** · cat 1 · MINOR. "R | time reversal, (θ, p, t) → (−θ, p, −t)" is not the textbook time reversal, which is (θ, −p, −t). It is that map composed with the mirror. A bachelor reader will think this is a typo.
   Fix: "R | reversing symmetry: time reversal (θ, p, t) → (θ, −p, −t) combined with the mirror (θ, p) → (−θ, −p)".

7. **00:56–57 vs 09 §9.7/§9.8, 10 §10.8** · cat 5 · MAJOR. "★ … later chapters do not need" is false for three starred passages:
   - §9.7 ★ holds (9.15). The chapter's Key result (09:447) uses it, and §11.4 (11:139) uses it.
   - §9.8 ★ holds the answer to the chapter's own question ("why the streaks are bright"), the measured table, and the reason for {18:width}.
   - §10.8 ★ holds λ_max, which is in the Key result of 10 (10:371–372) and in the symbol table.
   Fix: un-star §9.8 and the result (9.15) of §9.7. Keep the star only on the asinh derivation. Un-star (10.12), or take it out of the Key result.

8. **00:86, 00:243–244** · cat 5/3 · MINOR. "notation.md §7" in the reading guide is a file name in running text. The 2swap attribution (00:37–39) rests on a video "not watched in this thread".
   Fix: "The full list … is in the notation sheet (Appendix B)". Add "(Inference: attribution taken from the page, the video itself was not checked)", or watch 7:08–7:20.

9. **09:94, 09:370, 09:332** · cat 1 · MAJOR. "Gravity can … give or take at most 2(U₁+U₂) of the energy E of the motion" and "it also changes the energy of motion by up to εE" contradict the definition in 00:121: E = T + V is conserved. Gravity moves energy between T and V; it changes T, not E. The same slip affects δE "the strike's energy above the hilltop" once gravity is back (§9.8): the quantity that matters is T − L²/2I_f.
   Fix 09:93–94: "…so gravity can move at most 2(U₁ + U₂) between the kinetic energy T and the height energy; the total E stays fixed." Fix 09:370: "it also shifts the kinetic energy T by up to εE."

10. **09:105** · cat 4 · MINOR. "The iris, where the strike and gravity are a match (ε near 1)". In the iris (9.8–39.2 J), ε = 39.2 J/E runs from 4 down to 1.
    Fix: "(ε between 1 and 4)".

11. **09:133** · cat 2 · MINOR. "Its motion is confined to a torus and is regular for every starting point". The separatrix motions themselves (the strikes on the lines, §9.5) lie on no torus.
    Fix: "…confined to a torus (except on the separatrices of §9.5, which are regular but not tori)…".

12. **09:245** · cat 4 · MINOR. "outside the narrow wedge between the two lines". The wedge runs from 1.534° to 56.19°, so it is 54.7° wide.
    Fix: "outside the wedge between the two lines (1.5° to 56.2° above the p₁ axis, and its opposite)".

13. **09:35–36, 09:257** · cat 1 · MINOR. "Pure spin" is used from §9.1 on but never said in plain words.
    Fix at 09:257: "…the angle χ from a **pure spin**, the strike with Y = 0 (p_Δ = 0), which turns the straight pendulum as one stick: X = √E cos χ…".

14. **09:395–396** · cat 4 · MINOR. "The hilltop rate ω_f and gravity's swing rate |L|/I_f … their ratio, √(I_b(π)/C) = 0.764". Read in the order stated, ω_f / (|L|/I_f) = √(C/I_b(π)) = √(12/7) = 1.309. The 0.764 is the inverse ratio.
    Fix: "the ratio of gravity's swing rate to the hilltop rate, √(I_b(π)/C) = √(7/12) = 0.764". SymPy: `sqrt((Rational(7,24))/Rational(1,2))` → 0.7638.

15. **09:382** · cat 6 · MINOR. "Two twins … disagree at the first such decision." This is asserted, not derived or measured.
    Fix: prefix "*Inference.*", or cite a measured parting time.

16. **09:419–420** · cat 3/6 · MAJOR. "away from them the hard strikes are regular without exception" breaks the reading guide's own rule (00:80): a 0.0 % row on a 6.67 s map is a statement about the map, not the pendulum.
    Fix: "…beyond 0.1 rad none is chaotic by the glow on this 6.67 s map."

17. **09:412–417** · cat 5 · MINOR. The "Share of the sheet" column sums to 2.06 + 3.08 + 5.14 + 70.63 = 80.91 %, with no explanation of the remaining 19.09 %.
    Fix: add "(the remaining 19.09 % of the sheet are strikes below 196 J)" or the equivalent.

18. **09:456–458 (Problem 3) vs 09:255, 10:138** · cat 1 · MAJOR. Problem 3 calls p₂ "the momentum of Δ". §9.6 and §10.5 use p_Δ = (1+u)p₂ + u p₁ = (11p₂ − 5p₁)/16 ≠ p₂ as "the bend momentum". These are momenta conjugate to Δ in two different coordinate pairs, (θ₁, Δ) and (φ, Δ). A reader doing Problem 3 will conclude that Y = p₂/√(2I_b), which is wrong.
    Fix: "…is p₂. (This is not the bend momentum p_Δ of chapter 8: the momentum of Δ depends on which angle is held fixed with it, θ₁ here, φ there.)" SymPy: p_Δ − I_b(0)Δ̇ = 0 and ∂T/∂Δ̇ = p₂ = 5θ̇₁/6 + Δ̇/3 at Δ = 0 (`p3_check2.py`).

19. **09:436–438 vs 10:158–159** · cat 4 · MINOR. With C = 0, 09 says "the streaks fall onto the spin axis", then "which has no streaks". 10 says the untied machine's map "has no streaks (§9.9)".
    Fix: pick one wording: "the fold border collapses onto the spin axis, so no streak stands out in the sheet."

20. **File names, run names and check tags inside the running prose** · cat 5 · MAJOR. The reading guide (00:65–66) promises these stay in the Data notes. They appear in the prose at:
    - 09:89 `notes/fig13/check-note.md`, line 103;
    - 09:287 "tags 9.8 in the check script";
    - 09:364 `dopePRELIM.pdf`;
    - 09:409 `tools/fig13/fig13_note.html`, lines 112–117;
    - 10:220 "check tag 10.13", 10:259 "check tag 10.14b", 10:327 "check tags 10.17r";
    - 10:330–332, the Kaggle run `numakoudsie/fig-13-curve-b` and two paths;
    - 11:113 "check tag 11.4g", 11:138 "check tag 11.5";
    - 11:145–149 `tools/fig13/hunt.py`, `public/simulations/flower-hunt.html`, "lines 134–136 and 379–400".
    Fix: replace each with "(Data note n)" and move the handle down.

21. **09:83, 09:255, 10:54, 11:33, 11:170 etc.** · cat 5 · MINOR. Raw anchor keys such as {7:backward}, {8:strikers}, {3:t0}, {2:tip} are unreadable to a reader. Make sure the build turns them into "(7.12)" or "§8.3". If they ship as is, the reader is lost.

22. **09:486–487** · cat 3 · MINOR. "Shevchenko, arXiv:1312.7099, Phys. Lett. A 372, 808 (2008)". An arXiv number from December 2013 paired with a 2008 journal article is possible (a late upload) but looks like a mismatch. Check that the two are the same paper and that the quoted phrase "exponentially thin with the ratio of perturbation frequency…" is in §1.

23. **10:156–159** · cat 2/4 · MAJOR. "No member of this family comes close to the machine with no tie" contradicts 10:262–264 and 10:363–364. Those lines show that λ → 0, μ → 0 and λ → ∞ give χ_s → 0 and a tilt of 0 or 90°, which are exactly the untied machine's signatures. Only the shear C/B stays large. The dimensionless coupling C²/(AB) = 9μ/(4(1+3μ)) → 0 as μ → 0 (SymPy, `p3_check2.py`).
    Fix: "As λ → 0 the tie shrinks but the shear C/B = 3/(2λ) grows. What matters for the streaks is C beside A + B, and that does vanish for a very short, very long or very light lower rod. There the map approaches the untied machine's: the streaks fall onto the spin axis (§10.8)."

24. **10:330–335** · cat 5 · MINOR. The curve-B maps: it is not said whether the 31.9 s watch is in seconds for m₁ = l₁ = 1, g = 9.8 (it equals 100 t₀), what "part" means on them (threshold 0.1 in which momentum unit), or how "each map's window grows". This matters for the claimed trend, given §10.10's three unit effects.
    Fix: "…watched 31.9 s = 100 t₀, gap measured with momenta in m₁√(gl₁³), window scaled to [rule]…".

25. **11:74** · cat 2 · MINOR. "At each alignment Δ = 0".
    Fix: "Δ ≡ 0 (mod 2π)". The same fix applies at 11:126 for the start of each fold-through.

26. **11:88–89** · cat 1 · MINOR. "On the table, with q ≠ 0, its lobe direction goes all the way round: a turning rosette." On the table every rosette with q ≠ 0 does this, so the term separates nothing here. The 00 table uses Ψ for "a turning rosette" as if it were a distinct kind of drawing.
    Fix: define it once, by contrast: "a **turning rosette**, whose lobes visit all k directions in turn (as opposed to the butterfly of §11.5, whose lobe direction swings back and forth)".

27. **11:172–174 vs 11:62–63, 162–164** · cat 4 · MAJOR. Rings are described as "the arm stays nearly straight … The tip stays near the 2 m circle." Worked example 11.1, a ring at 55°, has the elbow bending to 142° and the tip coming in to 0.65 m. Only strikes near the spin axis (χ near 0) stay nearly straight.
    Fix: "The elbow does not fold through; it rocks, and the tip stays outside a circle of radius 2l cos(Δ_max/2), which is 2 m near the spin axis and shrinks towards the pin as the strike approaches a streak (0.65 m at 55°)."

28. **11:181–188** · cat 4/5 · MAJOR. The counts do not add up for the reader:
    - "Tangles … Six of the hundred strikes" and "six of those 38 cells fold through all the same … 60 lobes, 32 rings and these six" read as the same six, but they cannot be. Of the tangles, (3.56, 6) at χ = 62.3° and (−3.56, 2) at χ = 95.9° fold through by (9.9), so they are among the 60, not among the 38.
    - "On the table … the remaining two are the pupil's" mixes g = 0 (where there is no pupil, and those two cells are rings by (9.9)) with g ≠ 0.
    - The four kinds (rings, rosettes, butterflies, tangles) do not map onto the three counts.
    I recomputed 60/38/2 on the 10×10 cell centres (`p3_check2.py`): 60/38/2 is right.
    Fix: a small table, kind × count, that says which cells are tangles, which are "rings by (9.9) that fold with gravity", and where the butterfly column sits.

29. **11:183** · cat 4 · MINOR. "The last pair sits on the flat streak". (17.78, 2) lies at sheet angle 6.42°; the flat line is at 1.53°. In χ it is −52.0°, against −60°. That is 0.085 rad on the sheet, in the 0.05–0.10 band where 09's table gives 2.2 % chaotic.
    Fix: "lies near the flat streak (8° from it in χ), at 193 J, where ε ≈ 0.2 and the layer is wide."

30. **11:160–166 (Worked example 11.1)** · cat 2/5 · MINOR. Both strikes are 40 J. §9.8 (09:422–424) says the table "predicts nothing" there (ε ≈ 0.98), yet the example presents the drawings as what the pendulum draws.
    Fix: head the example "on the table (g = 0)", and add "With gravity, at 40 J, the real drawing differs; at 160 J and above the table is a fair guide."

31. **11:179–180** · cat 6 · MINOR. "Tuned to (3.557, 12.211) it closes after 24 lobes" has no Fact marking or pointer. My own check: K = 410.39 J, which matches E_B in the 00 table.
    Fix: "(Fact: chapter 13, {13:…})".

32. **11:242–244, 11:239–241** · cat 3 · MINOR. Bocci & Mingari Scarpello is cited from the abstract only, and Landau & Lifshitz §10 is "not opened". By the project's own rule, read them or drop them.
    Fix: keep Fowler as the source; cite L&L as "via Fowler"; read Bocci §2 before claiming (11.6) is "such a quadrature".

33. **09:353–354** · cat 2 · MINOR. "A strike just below the streak (δE < 0) lingers just as long before it rolls back." (9.15) does not cover δE < 0: Δ̇_top² < 0 and the asinh form fails.
    Fix: add one line: "for δE < 0 the elbow turns back at |δΔ| = √(2|δE|/I_b(π))/ω_f, and the same integral gives (2/ω_f) acosh(ω_f δΔ₀/|Δ̇_top|) ≈ (1/ω_f) ln(4ω_f²δΔ₀²/|Δ̇_top|²) for each half."

## Checked and correct (SymPy / numerics, `p3_check.py`, `p3_check2.py`)

- 00: K_min = (3/2)p₂²; G± = 3.961, 0.3246; cos η = −0.75 → 138.6°; I_b = 7/96; I_s = 8/3, I_f = 2/3; t₀ = 0.31944 s; u, 1+u, n_b consistent with θ₁ = φ + uΔ; p_Δ = u p₁ + (1+u)p₂; 10×10 cell centres (3.556, 10.67, 17.78 …; ±2, ±6 …) consistent with the window; units of s, κ, ξ, 𝒯.
- 09: (9.5), (9.6), (9.7) including the det M/I step; I_b(π) = 7/24; Figure 8.1 floor I_s/I(Δ) = (8/3)/(5/3+cos Δ); (9.9) = 3p₁² − 114p₁p₂ + 75p₂²; roots 19 ∓ 4√21 = 0.6697, 37.33 → 56.19°, 1.534°; test points 75 and −36; X = (√3/4)(p₁+p₂), Y = (√21/28)(11p₂ − 5p₁), X² + Y² = K exactly; lines at χ = ±60°; θ̇ = (−5.169, 19.84) for p = (3.03, 4.03), χ = 57.38°, K = 32.15 J; blow bounds 4.33e-5, 8.66e-5, signed 3.54e-6, 1.06e-5 kg·m²/s; ε(196 J) = 0.2, ε(600 J) = 0.0653; Example 9.1 (X, Y, both p, K = 40 J, 3.04, 5.60, cos Δ = −0.789, Δ = 142.1°); Problem 2 (11.42 J, 8.85 rad/s); (9.13) expansion; ω_f = 1.964|L|; asinh antiderivative and large-argument limit of (9.15); folded gravity torque −(U₁−U₂) sin θ₁; Problem 1 (5, 1, 63.43°); all units in §9.9.
- 10: (10.2) coefficients; scaling of H and of Hamilton's equations; t₀ fall = l₁/2; det = μλ²(4+3μ)/36; (10.5); (10.6) and the swap at λ > 2 + 1/μ (16 vs 9); (10.7) and 11/16; (10.8); off-diagonal element ½(c−a) sin 2β + b cos 2β; (10.10); m(β); tilt ranges 3.09°–6.62° (λ = ¼) and 63.4°–68.4° (λ = 4); (10.11) and the discriminant −3; all 25 table entries (max deviation 0.046°); (1,4) gives ¼; dr/dλ, λ_max = √(3+1/μ), (2λ−3)/(2λ+3), 67.79°, 2.65, 1.80; A = B ⇒ β = 45°; Example 10.1 throughout (7/2, 3/2, 3/7, 49.1°, 17/21, 5/126, 12.4°); (10.14), 24.5/39.2/98 J, shear 0.375 → 6; mode equation and the curve coefficients; roots (0.580, 1.453; 0.856, 2.295; 0.960, 4.685) and ratios 2.50, 4.88; Problems 1–4; limits in §10.11.
- 11: (11.1); |ζ|² = l₁² + l₂² + 2l₁l₂ cos Δ; lobe tip along θ₂; ring radius 0.649 m both routes; time scaling (11.5) and its failure with gravity; integrand of (11.6) and its invariance; no-tie limit formula; mirror δ → −δ; edge check 0.0262/0.9791 vs 0.02678/0.98070 rad within one 0.1° step; cell counts 60 fold / 38 ring / 2 pupil; Problems 1–4.

## Verdict

A bachelor reader can get through the algebra of chapters 9–11. Every displayed derivation and number I redid checks out, and the derivations are unusually complete.
They will stumble on what the words and evidence mean: "the page", "chaotic", "energy of the motion", the momentum of Δ, and the ★ marks hide or blur the chapter's main results.
The single worst problem: §9.2/§9.8 let gravity "give or take" the conserved energy E, and §9.8's evidence table never says what "chaotic" or "angle from the line" means. So the chapter's central claim, that the streaks are bright because of the fold decision, rests on an undefined measurement.
