# P4: cold read of 00-reading-guide.md, 12-closed-orbits.md, 13-butterfly.md, 14-catch.md

Reader: bachelor in physics who has seen nothing of the project. Only these four files were read.
Scratch scripts: /tmp/claude-0/-home-claude/48a64524-7df1-5067-8ab0-fb51696dbbde/scratchpad/reads/p4_check.py and p4_check2.py.

## Findings

1. **13-butterfly.md:79–81** · cat 2/3 · **BLOCKER**. The text says "Gravity cannot stop a rod or decide which way it turns", but the same section (line 73) says the upper rod swings out to ±156.7° and back, so it stops twice a lap. Gravity causes that swing: with g = 0, L is conserved and there is no slow pendulum. The energy bound (39.2 J of 410 J) also does not stop the *lower* rod from stopping. A state with θ̇₂ = 0 and θ̇₁ = √(2·371/A) = 23.6 rad/s has K = 371 J, which energy allows. §13.5 (line 130) repeats the claim, and §14.3 (line 84) echoes it. Fix: "At most 39.2 J of the 410 J can move between motion and height, under a tenth. So gravity cannot change the energy of the motion much. It can, and does, turn the slow upper rod round at its turning points. That the lower rod never reverses is measured (44.7 to 74.6 rad/s all lap; Fact, page sec. 19), not forced by energy." In 13.5, change "held by the energy argument of §13.3" to "held because the spinner keeps turning (measured)".

2. **12-closed-orbits.md:294–297** (with 14-catch.md:266–269) · cat 2/4 · **MAJOR**. The 40 released pendulums stay within 0.1 for 403 s median (151.5 laps). The text calls this "shorter than 588 laps" and explains the gap by uneven stretching ("can grow twenty times"). The 588 laps assumed a starting error of 10⁻⁶. But §14.7 releases at d_B < 0.005. From 0.005, ln(0.1/0.005)/ln 1.01977 = **153 laps = 407 s**, which is the measured median, so there is nothing to explain. "Grow twenty times in the first few laps" also contradicts §14.7: four free laps after release the median distance is 0.0017, *smaller* than at release. Check: `math.log(20)/math.log(1.01977)*2.659405` → 406.9 s. Fix: "Released at a distance below 0.005, the error needs ln(20)/ln Λ₊ ≈ 153 laps, 407 s, to reach 0.1; the measured median is 403 s." Delete the "twenty times" sentence, or reconcile it with the 0.0017 of §14.7.

3. **Timescales across chapters** · cat 4 · **MAJOR**. The time for the free butterfly to drift is given five ways:
   - 12:283: 26 min (from 10⁻⁶);
   - 12:295: 403 s median;
   - 13:129: "lost within minutes";
   - 13:217: "drift after a minute or two";
   - 14:30: "for minutes on its own".

   From the stated closure 10⁻¹¹ it is 52 min (`log(1e10)/log(1.01977)*2.659405/60` = 52.1). 13:131 also says a run kept its wings for 1500 laps (66.5 min), which is longer than every one of these, and does not say whether that run was free or held by the motor. Fix: state once, in 12.6, "time to 0.1 ≈ (ln(0.1/ε₀)/0.0196) laps", and quote it with ε₀ named everywhere else. Say whether the 1500-lap run was free. If it was, say what "lost" means when the wings stay within 0.28°.

4. **14-catch.md:71–78 and 13-butterfly.md:111–115** · cat 2 · **MAJOR**. "L is the momentum of the slow pendulum." On the butterfly L runs from 1.23 to 15.77 and never changes sign (14:74). The momentum of a symmetric ±156.7° swing would pass through zero. In fact L = (A + C cos Δ)θ̇₁ + (B + C cos Δ)θ̇₂. Averaged over a whirl this is ≈ Aθ̇₁ + B⟨θ̇₂⟩ plus a mean-cosine term, which is the slow swing *plus a large offset from the spinner*. At the strike L = 3.557 + 12.211 = 15.768 = L_reach,B, which shows the offset. So L̇ ≈ −U₁ sin θ₁ is a pendulum equation only if ⟨θ̇₂⟩ is constant, and the text does not say that. Fix: "L = Aθ̇₁ + (spinner's share, nearly constant over a swing); its swing about a mean of about 8.5 kg·m²/s follows L̇ ≈ −U₁ sin θ₁ … L_reach = max|L| measures mean + amplitude, so a larger L_reach means a wider swing at a fixed spin." Keep the Inference mark.

5. **12-closed-orbits.md:304–334** · cat 2/3 · **MAJOR**. The Poincaré–Birkhoff argument is applied to the wrong twist. The butterfly sits at the 0/1 resonance (13:105–107): its lobe direction *librates* about straight down, one swing per 24 lobes. That libration exists *because of* gravity (13:109–115), so it is not a small disturbance of the gravity-free twist of chapter 11. The twist that matters is the libration rate against amplitude inside that island ("one swing takes 10 to 45 lobes", 13:118). P–B applied there, at rotation number 1/24, gives the pair. The Inference at 333–334 ("39.2 of 410.4 J, which is small") uses the wrong smallness test. Fix: in "Applied here", add "For the butterflies the twist is that of the slow swing: one swing takes 10 to 45 lobes depending on the strike (chapter 13), so the swing rate changes with amplitude, and at 1 swing per k lobes the theorem predicts a stable and an unstable k-lobe orbit." Drop the 39.2/410.4 argument.

6. **13-butterfly.md:117** · cat 4 · **MAJOR**. "Every strike from p₂ = 7.0 to 17.9 swings like this: 89 of 161 strikes 0.1 apart." The interval 7.0 to 17.9 holds round((17.9 − 7.0)/0.1) + 1 = **110** strikes at 0.1 spacing, not 89. So "every strike" and "89" cannot both be true, and 161 points at 0.1 span 16.0, not 10.9. Fix: "Of 161 strikes 0.1 apart along p₁ = 3.556 (p₂ from … to …), 89 swing like this, all between p₂ = 7.0 and 17.9." Give the range of the 161 strikes from the page.

7. **13-butterfly.md:125–126, 12-closed-orbits.md:301, 365 vs 14-catch.md:279–280, 351–357** · cat 4 · **MAJOR**. Chapters 12 and 13 name unstable butterflies of **12, 14 and 16** lobes (traces 2.39, 2.17, 2.04). Chapter 14 names butterflies of **12, 18, 24, 32** turns and tabulates them. A reader cannot tell whether these are different orbits. Data note 13.2 admits this is unresolved. It also contains an instruction to "the cold read" to check code, which a reader cannot do. Fix: settle it from `hunt.py` before release. Until then, add one sentence in 14.8: "These are the motor's list; the 14- and 16-lobe butterflies of chapter 13 are a different search and are not in it."

8. **12-closed-orbits.md:277–280** · cat 3/6 · **MAJOR**. The Inference "the computer's rounding and tolerance can produce a split of this size" is not supported by its own arithmetic. With tolerance 10⁻¹², √ε ≈ 10⁻⁶, more than 1000 times smaller than 0.0017. A split of 0.0017 needs a perturbation of 0.0017² = 2.9×10⁻⁶ of the block (for a block entry c ≈ 1; even for c = 1000 the √(cε) split is only 3×10⁻⁵). Check: `sqrt(1e-12)`=1e-6; `0.0017**2`=2.89e-6. Fix: give the size of the off-diagonal entry c, or rerun at two tolerances and show that the split scales as √tol. Otherwise write "cause unknown; not √(tolerance), which is 10⁻⁶".

9. **13-butterfly.md:129–131** (heading "Why it is not chaos") · cat 3/6 · **MAJOR**. A hyperbolic closed orbit in a non-integrable two-degree-of-freedom system has a chaotic layer along its stable and unstable manifolds. Nearby free motion leaves along the unstable direction into that layer. Calling it "not chaos" is a judgement, and it is not marked. Fix: retitle "Why the shape survives"; mark "Opinion/Inference: the drift stays inside a thin layer round the resonance, so the drawing keeps its wings"; say the run is free or held (see item 3).

10. **12-closed-orbits.md:73, 80, 95–96, 124–125, 189–191, 285–286, 349; 13-butterfly.md:33, 65, 81–83, 123–125, 135–136, 176–178; 14-catch.md:46, 97, 124, 131, 149–151, 163, 178, 204, 215, 262, 273, 280, 285, 337, 344–345** · cat 5 · **MAJOR**. The running prose is full of editorial material:
    - quarrels with "the page": "The page's sentence should read…", "the page should say so", "that is why the page once calls it neutral";
    - audit and derivation-check numbers: "audit 1.10.1", "derivation check 2.6.2", "notation.md §3";
    - code lines: `pendulum.js:72`, `butterfly_control.py:280`, "kI*0.05*zE", `Qd`;
    - check names: "check 12o", "check 14e".

    The reading guide (0.3) promises that these live only in the Data notes. A student does not know what "the page" is: 00 never defines it, and line 60 "derived on the page" reads as "in this text". Fix: move every code and audit pointer to the Data notes; replace "Fact, `pendulum.js:77`, `eTol: 5`" with "Fact (Data note 14.2)"; replace "the page writes X" with nothing, keeping the corrected statement only. Define "the page" once in 0.3 if it must stay.

11. **14-catch.md:206–207** (and 202–203) · cat 2 · **MAJOR**. "Only their signs and their order carry meaning." Rescaling the state units (rad against kg·m²/s) is W → SWS with S diagonal. That keeps positivity but can reorder eigenvalues and turn eigenvectors. So "the smallest belongs to a change of energy … within 8° of ∇H" is unit-dependent too. Fix: "only their signs (all positive: every direction can be reached) are independent of units; which direction is dearest depends on how angles are weighed against momenta. In the weights w of (14.5) the dearest direction lies within 8° of ∇H."

12. **14-catch.md:204–205** · cat 2 · MINOR. "The page's sum (63) has **b**ₙ**b**ₙᵀΔt where (14.7) has /Δt" compares b with g. If the page also sums gₙgₙᵀ, the factor is Δt² as claimed; if it sums bₙbₙᵀ, the matrices differ and the "constant factor" claim fails. Fix: write "gₙgₙᵀΔt" if that is what the page has; otherwise drop the factor claim. Numbers check: 3.5e-8/Δt² = 0.0285, 2.6e-7 → 0.212, 2.0e-5 → 16.3, 4.0e-5 → 32.6 with Δt = 1.10809 ms.

13. **14-catch.md:211–215** · cat 2 (units) · MINOR. In (14.8), Σwᵢδzᵢ²Δt has units of s, but w_ττ² is dimensionless if w_τ is in (N·m)⁻². Then w_τ/Δt would be in (N·m)⁻²s⁻¹, as written. For 𝒥 to be one quantity, w_τ must be 10⁻³ s·(N·m)⁻², and w_τ/Δt = 0.90 (N·m)⁻². Fix: give w_τ the unit s·(N·m)⁻² here and in the 00 table (row w_τ), and the per-second weight the unit (N·m)⁻².

14. **12-closed-orbits.md:324** (12.12) · cat 2 · MINOR. "An even number of closed orbits": the crossing argument counts *fixed points of 𝒫ᵏ*. Each closed orbit gives k of them, so the even count is of points, not orbits. Fix: "…leaves at least two closed orbits (typically 2k fixed points of 𝒫ᵏ), alternately stable and unstable."

15. **13-butterfly.md:105–107** · cat 2 · MINOR. "Between two flashes the lower rod gains almost exactly one turn on the upper rod": by definition of a flash, Δ gains *exactly* 2π between flashes. What is small is how far the upper rod moves between flashes. Fix: "between two flashes the upper rod comes back almost to where it was, so successive lobes point almost the same way: δ/2π ≈ 0, the one-lobe resonance."

16. **13-butterfly.md:92–96** · cat 2 · MINOR. "24 alignments" needs Δ to increase monotonically, and the reason is missing. It follows from the quoted ranges: θ̇₂ ≥ 44.7 > 33.1 ≥ θ̇₁, so Δ̇ ≥ 11.6 rad/s > 0. Add that clause. "Flashes come at a nearly even rate" is not supported: Δ̇ can range from about 12 to about 107 rad/s by the same numbers. Fix: drop "nearly even", or quote the measured spread of flash intervals.

17. **12-closed-orbits.md:47–48 and header line 10** · cat 1/2 · MINOR. The flash is defined by "θ̇₂ of a fixed sign". A Poincaré section needs crossings of Δ = 0 (mod 2π) in one direction, Δ̇ > 0, and that is what makes ρ = Δ̇/θ̇₂ nonzero (Problem 2). Fix: "…at those moments when Δ passes a multiple of 2π increasing (Δ̇ > 0); of the two roots of (12.1), the one with θ̇₂ of the starting sign is the motion."

18. **12-closed-orbits.md:112–113, 115** · cat 3 · MINOR. "Each step roughly squares the remaining error" holds for exact derivatives. With finite-difference Jacobians, convergence is quadratic only until the difference error dominates. Add: "(with finite-difference derivatives, nearly so until the step size limits it)."

19. **14-catch.md:117–119** · cat 3 · MINOR. "(14.4) is the proof that … brings E to E_B unless the upper rod stops for good." A falling function proves only that the error does not grow. Convergence needs LaSalle's invariance principle: the error can stall only on motions with θ̇₁ ≡ 0. Also, "used such functions to prove that a state is approached": here it is an energy level, not a state. Fix: "…together with LaSalle's principle (the error can stop falling only if θ̇₁ stays zero) it shows…". Note that the 60 N·m clip keeps the sign, so (14.4) survives it.

20. **14-catch.md:86–87** · cat 2 · MINOR. "A saddle is never reached by free motion from outside": states on the stable manifold approach it, though never in finite time. Fix: "never reached in finite time; only motions on its stable manifold approach it at all."

21. **14-catch.md:260–262 vs 359** · cat 4 · MINOR. The basin test gives a hold from 0.6 "about one time in three" (62/200 = 31 %). The live test says the 24-turn butterfly's first catch holds "in about six tries of ten". Say why they differ: real approaches are not random states at d_B = 0.6, they are biased towards the stable manifold. Mark that as Inference.

22. **14-catch.md:288** · cat 4 · MINOR. "L stays within 1 to 8 % of its lap mean (standard deviation 0.3 to 0.8 against means of 7.6 to 27.3)". A standard deviation is not a "within" bound, and 0.8/7.6 = 10.5 % if those two go together. Fix: "its standard deviation over a lap is 1 to 8 % of the mean (…)" and give the pairs, or quote max deviation.

23. **14-catch.md:273–274** · cat 6 · MINOR. "At 80 J the double pendulum is chaotic, and chaos scrambles the next approach" has no Fact mark or source. Nothing in these chapters measures 80 J; the guide only gives the 29.4–39.2 J share. Mark it "Fact (glow map share at 80 J: …)" or "Inference".

24. **14-catch.md:135–138, 442–443** · cat 3 · MINOR. The OGY idea is cited from Wikipedia's summary, not from the PRL paper, and Data notes say only the overview was read. That is fine for "wait until it comes near", but say so in the text ("as summarised in…") or read the paper; it is four pages.

25. **14-catch.md:337–339** · cat 3 · MINOR. "The inner loop is about twice as fast as the outer one" (1.5 against 0.8 s⁻¹) is offered as the reason the cascade works. A factor 2 is a weak time-scale separation. Say "measured to work" (Fact, table) rather than imply the factor guarantees it.

26. **Symbol clashes** · cat 1 · MINOR. Each of these collides with an existing meaning in the 00 table, or is a symbol the table does not hold:
    - 12:314–318: C₀, C₁ (curves) against C, the tie. Rename Γ₀, Γ₁ or 𝒞₀, 𝒞₁.
    - 12:185: h (coordinate change) against h, the height. Rename ψ_h or "the map 𝒽".
    - 12:195 onward: D for D𝒫ᵏ against D, the dimension (ch. 17). Use M_𝒫 or keep D𝒫ᵏ.
    - 12:254: c in the Jordan block against c, the time-scale factor. Use κ_J.
    - 12:176: x for a point of the section against x, horizontal. Use **s** or **u**.
    - 14:190–197: **λ**, λ_W (Lagrange multipliers, eigenvalues) against λ, the length ratio. Use **ν**, μ_W.
    - 14:219: **x** for the error.
    - 14:342: "d of (14.5)" should be d_B; d(t) is the twins' gap.
    - 14:171: Δt here is the controller step (1.108 ms); the 00 table defines Δt as the integration step.
    - 13:40: Δ**p** uses Δ as "change of", but Δ is the bend.
    - 00 table rows L_reach and Γ cite "(59)", a page equation number; they should cite (14.3).

27. **00-reading-guide.md:183–211** · cat 1 · MINOR. These symbols of chapters 12–14 are missing from the table, although 0.5 says "One symbol has one meaning in the whole story": Θ (closure gap, 12.4), Γ_Ė and Γ_L̇, E_R, **F**_pin, **g**ₙ, c_n, ν, t_c, r_w, ω_w (box), and the word "alignment strobe". Add the rows.

28. **00-reading-guide.md:21–22** · cat 5 · MINOR. The sentence is broken: "In its dark pupil, strikes below 9.8 J, too weak to throw the lower rod over the top, no twins part on this short map." Replace with: "In its dark pupil (strikes below 9.8 J, too weak to throw the lower rod over the top) no twins part on this short map."

29. **12:123–125, 13:65, 14:272–273, 285, 344–345** · cat 5 · MINOR. Every energy appears twice, once from each zero ("708.6 J … (The page writes 689.0 J)"; "79.6 J … there '60 J' in the old zero"; "281.6 to 989.6 J (page: 262 to 970 J, old zero)"). A reader who never saw the page gains nothing and stumbles each time. Keep one zero in the text; move the page values to the Data notes (12.3, 13.3 and 14.1 already hold them).

30. **12-closed-orbits.md:125, 215, 301 ("the garden"); 13-butterfly.md:38 ("the dashboard's sheet"), 56 ("the leg's backward pull of chapter 1"), 195–217 (box: "station", "films 4 to 9", "page header")** · cat 5 · MINOR. These are jargon a reader cannot place. Define "garden" once ("the set of closed orbits the page's search found"). Drop "dashboard", "station", "films 4 to 9" from the prose, or keep them only in the box and name the box's audience. In the box (line 211), "time position" is in pixels while x is in metres. Say that both are converted to pixels before the turn.

31. **12-closed-orbits.md §12.4 ★** · cat 5 · MINOR. The guide says ★ passages are not needed later, but §12.5 needs "det D = 1 at a closed orbit" from it, and so does step 3 of §12.7. Add one unstarred sentence at the head of §12.5: "At a closed orbit the return map's Jacobian has determinant 1 (§12.4★ proves this)".

32. **Headers and Data notes: 12:1–14, 13:1–12, 14:1–15, Data note 13.2 (line 250)** · cat 5 · MINOR. Writer metadata sits in the chapter body: "Fixes: audit…", "Open: [both resolved…]", "if the cold read wants F for blows only…", and "the cold read should check `tools/fig13/hunt.py`". Strip it before publication. The 14 header's "Open" is stale (it says resolved, then states the problem).

## Checked and correct (SymPy/NumPy, scripts p4_check.py, p4_check2.py)

- Equal rods: A = 4/3, B = 1/3, C = 1/2, AB − C² = 7/36, M₀⁻¹ = (36/7)[[1/3, −1/2], [−1/2, 4/3]], U₁ = 14.7 J, U₂ = 4.9 J. K = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂² (1.18). K_min = (3/2)p₂². G eigenvalues 3.961 and 0.3246, β = 22.5°, η = 138.59°, I_s = 8/3, I_f = 2/3, I_b = 7/96, χ_s = 60°, t₀ = 0.31944 s. 9.8, 29.4 and 39.2 J as 2U₂, 2U₁ and 2(U₁ + U₂).
- (12.2): sum of roots = (3/4)p₁; (12.3) θ̇₂ = (Ap₂ − Cp₁)/(AB − C²). Problem 12.1: p₂′ = −9.543, θ̇₂ = −74.59 rad/s.
- (12.6) canonical pairs; ρ = 1 + ∂p₂/∂p₁|θ,E = Δ̇/θ̇₂ for general poses (symbolic, zero residual); ρ = 4 at **p** = (3, 1); ρ = 1.339 for the butterfly; det D𝒫 = ρ(x)/ρ(𝒫x) logic; similarity at a fixed point.
- Daisy K = 708.62 J, 18.1 × 39.2 J. 7-lobe rosette (7.51, 12.34): K = 332.1 J, consistent with chapter 14's 332.6 J within the rounding of the strike.
- Trace examples: tr 1.96 → 0.98 ± 0.199i, 11.48°; tr −14.8 → −14.732, −0.0679; tr 2.01 → 1.105; tr 2.04 → 1.2210, 11.53 laps to ×10.
- Butterfly multipliers: product 1.0000069; sum 2.00039; Λ + 1/Λ = 2.000383; e-folding 51.08 laps; 10⁻⁶ → 0.1 in 588.1 laps = 26.07 min. Free-rotor Jordan shift 2πδp/p.
- Butterfly: θ̇ = (−25.3015, 74.5852) rad/s, K = 410.378 J both ways, 4.03 and 11.87 turns/s, 24/2.659405 = 9.02 turns/s, 39.2/410.38 = 9.55 %, two blows sum to **p**_B, ratio 3.433, L(0) = 15.768 = L_reach,B, tip speed at strike 49.29 m/s.
- (13.2) pin force: symbolic Newton's law residual zero. θ̈ = 0 at the strike (sin terms and the sin Δ factor vanish). 3761.6 N = 191.9 × weight; 4.3 kN = 219 × weight; Problem 13.2: 1018.6 N; lap mean of the pull = weight.
- (14.1), (14.2) derivations; mirror symmetry with τ → −τ; units of Γ_E, Γ_A, Γ_{I,E}, Γ_{I,A} each give N·m; (14.4); Problem 14.1 (−1500 W), Problem 14.2 (t_E = 0.25 s).
- (14.7) least effort with Lagrange multipliers (numerical check, random gₙ: effort equals δzᵀW⁻¹δz, constraint met). Δt = 1.10809 ms, Δt² = 1.2279×10⁻⁶ s², W eigenvalues 0.0285, 0.212, 16.3, 32.6; w_τ/Δt = 0.9025.
- (14.9) Riccati and gain: random 4×4 check, cost at τ* equals δzᵀΠₙδz and is a minimum. Problem 14.3: Γ = 1/2, Π = 3/2, fixed point (1 + √5)/2.
- (14.10)–(14.11), the variance identity, Problem 14.4 (ratio θ̇₁); (14.13) ⇒ Ψ̇ = −Γ_ΨΨ, 1/Γ_Ψ = 1.25 s; energy-neutral direction δK = 0, δL = θ̇₁ − θ̇₂; pump threshold re-zeroed to 0.6E_R + 7.84 J; +19.6 J shifts; 60/14.7 = 4.08; √0.05 = 0.224; 62/200 = 31 %; 403 s = 151.5 laps; 1500 laps = 66.5 min.

## Verdict

A bachelor reader can follow the algebra of all three chapters; every displayed equation I redid is right.
What stops the reader is the physical story around the algebra: "gravity cannot stop a rod" (13.3), "L is the slow pendulum's momentum" and the Poincaré–Birkhoff smallness argument rest on pictures the chapters' own numbers contradict, and editorial notes about "the page" and code lines sit in the prose.
Single worst problem: §13.3's energy argument ("gravity cannot stop a rod or decide which way it turns"), which contradicts the upper rod's ±156.7° swing and carries the chapter's "why it is not chaos".
