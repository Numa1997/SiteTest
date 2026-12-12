# P6 cold read: chapters 00, 18, 19, 20, 21, B

Reader profile: physics bachelor who has seen nothing else of the project. Algebra redone in
`p6_checks.py` (same folder; SymPy + numpy). Equal uniform rods, 1 kg, 1 m, g = 9.8 m/s² gives
A = 4/3, B = 1/3, C = 1/2, I_s = 8/3, I_f = 2/3, U1 = 14.7 J, U2 = 4.9 J.

## Findings

1. **19-fractal-border.md:178-180**, cat 2, **BLOCKER** (wrong maths in a problem answer). Problem 19.3 says f(υ) ≈ 2πrυ/L².
   Under the chapter's own definition of f (shift every strike by υ in *one* direction, count the verdicts that change),
   the strikes that change are the symmetric difference of the disc and the shifted disc. That area is 4rυ, not 2πrυ: two
   crescents, each about 2rυ. γ = 1 still follows. Fix: "Show directly, without boxes, that f(υ) ≈ 4rυ/L² for small υ
   (the disc and its shifted copy differ by two thin crescents of area about 2rυ each), so γ = 1. Why is the factor of
   order one in Step 1 of §19.3 (here 4r against the perimeter 2πr) harmless for γ?"
   SymPy: `lens=2*r**2*acos(d/(2*r))-d/2*sqrt(4*r**2-d**2); series(2*(pi*r**2-lens),d,0,3)` → `4*d*r + O(d**3)`.

2. **18-four-trunks.md:197-201 with 55-56**, cat 4, **MAJOR**. The numbers do not close. At 600 J, 4.3 % of a ring parts but
   only 2.43 % is chaotic. The gap is 1.87 % of 360°, which is 6.7°. That would need about 0.84° of "parts but is not chaotic" at
   each of the 8 trunk edges. The text blames "a band about 0.29° wide", which accounts for at most 8 × 0.29° = 2.3°, about a
   third of the gap. (The check 2.43 % = 2 × 4.375°/360° does close.) Fix: either say the 0.29° band is per edge at a stated
   energy and name what makes up the remaining ~4.4°, or change "these strikes inflated the high-energy counts" to "these
   strikes explain part of the difference; the rest is [X]". Also see item 3, a likely second cause.

3. **18-four-trunks.md:45-47 (and 20-hour-watch.md:73-75, 111-124)**, cat 3, **MAJOR**. Chapter 20 shows that the old step
   (1/1200 s, no projection) let the hardest strikes drift by up to 2.5 % in energy and produced spurious late partings at
   high energy. Chapter 18's rings (to 600 J, 958 s), the trunk-edge run, and the window map's 42.13 % (chapter 0, line 81)
   never say which step or projection they used. A reader who has read chapter 20 cannot tell whether the 4.3 % at 600 J,
   the "soft edge" and its 0.2° shift with watch length are physics or drift. Fix: in §18.2 "The measurement", add "with the
   step Δt = … and [no] energy projection (chapter 20)". If it was the old step, add a sentence on what drift of
   ≲1 % by 958 s does to the high-energy shares.

4. **18-four-trunks.md:105-108 against 197-201**, cat 2/3, **MAJOR**. §18.3 measures the trunk's "soft edge" with the parting
   test: the share falls from 95 % to 5 % over about 1°, and a longer watch moves it out by 0.2°. §18.4 then says that right beside a
   trunk's edge, orderly strikes "part" by slow linear drift without being chaotic. A soft edge that moves out as the watch
   grows is exactly what that drift band would produce. The reader cannot tell whether §18.3 measured the chaotic layer's edge or
   the drift band. Fix: after line 108 add: "Part of this soft edge is not chaos: §18.4 shows a band of orderly strikes about
   0.29° wide beside the edge whose twins drift apart slowly and reach 0.1 within a long watch (Inference: the outward
   shift with watch length is that drift)."

5. **18-four-trunks.md:156 against 183, and 21-limits.md:50**, cat 1, **MAJOR**. The letter *c* has three meanings, against
   chapter 0's rule "One symbol has one meaning" (00:90). Within the single section 18.4 it is first the time-scale factor of
   {11:scaling} ("a strike c times harder"), then the unknown constant of the log law, χ_w ∝ ε ln(c/ε). In chapter 21 it is a
   third thing, the linear drift rate d ≈ d₀ + c t. Fix: keep c for the scaling factor (chapter 0's table). Rename the log
   constant ε_c (χ_w ∝ ε ln(ε_c/ε), "ε_c ≈ 20") in (18.5), Problem 18.3 and 21:101. Rename the drift rate v_d or ḋ (d ≈ d₀ + ḋ t)
   in 21:50-51.

6. **18-four-trunks.md:170, 172**, cat 1, **MAJOR**. "(χ² = 2.4 for 4 degrees of freedom)" sits beside χ_w(E) and χ, the
   strike angle. A reader parses χ² as the square of the angle. Fix: "(chi-square 2.4 for 4 degrees of freedom)", or write
   the statistic as $X^2_{\rm fit}$ and define it once.

7. **19-fractal-border.md:136-138**, cat 2/3, **MAJOR**. The control "Sixty smooth random stripes give a fitted γ = 0.34"
   contradicts §19.3 ("A smooth border has γ = 1"). Adding 0.5 % random verdicts raises the fit to 0.71. That is also
   counter-intuitive: isolated noisy verdicts flip under any shift, which adds a floor to f and should *lower* γ. With no
   explanation the reader concludes either that the method is broken or that the text is wrong. Fix: say why. Probably the
   stripes' widths and spacings span the fitted range of υ, so f(υ) crosses from the υ¹ regime into saturation and a single
   power-law fit returns a meaningless number. Then: "a single fitted number over a range that includes a crossover is not
   a dimension; the local slope shows the crossover as a bend". Give the local-slope range for the two controls, as is done
   for the window map.

8. **19-fractal-border.md:99-109**, cat 2, **MAJOR**. A box dimension does not depend on direction. For the chapter's own
   picture (straight stripes, Cantor set × line, §19.5 and §19.7), a shift in *any* direction not parallel to the stripes
   gives the same exponent: f ∝ (υ sin θ)^γ. So γ = 0.47 along χ and 0.40 along E cannot both be "the" γ of one border. Either
   the stripes are not straight over the range, or the spread 0.07 is the measurement's error. The text averages the two
   into D = 1.55 ± 0.05 without saying which. Fix: add after line 109: "A dimension cannot depend on the direction of
   the shift, so the two values measure one D; their difference, 0.07, is a measure of the error (Inference), and the ±0.05
   spans it."

9. **18-four-trunks.md:60-62**, cat 2/4, **MINOR**. "never more than 8 of the 2048 on one ring, so every share above holds to
   the digits given". 8/2048 is 0.39 percentage points, enough to change "8.4 %" at 200 J in its last digit. The
   conclusion only follows if the quoted shares already include the follow-up, or if the rings near 200 J gained far fewer.
   It is also unclear that the 1 994 237 were the strikes *not parted by 95.8 s*. Fix: "Of the 1 994 237 strikes below
   200 J that had not parted by 95.8 s, a second watch to 958 s parted 1 007 more (0.05 %; at most 8 of 2048 on any ring).
   The shares above include them." Also move this paragraph before "Each was watched … to 958 s" (line 47), which as it
   stands contradicts it.

10. **18-four-trunks.md:193**, cat 4, **MINOR**. "whether four widths with standard errors of about 0.02 in the exponent
    could see a drift of 0.07". "4 degrees of freedom" for a 2-parameter fit means **six** widths (600, 1200, …, 19 200 J). The
    0.02 is the exponent's error, not the widths'. Fix: "whether six widths, which fix the exponent to ±0.021, could see the
    slope drift by 0.07 across the range has not been checked."

11. **18-four-trunks.md:116-119, 216**, cat 1/5, **MINOR**. χ_w is defined as "the width … of the chaotic layer" (singular) and
    then turns out to be the sum of two layers. Problem 18.1 says "The layer is 4.375° wide". The text also never says why only
    the 60° and 120° trunks are measured. (The mirror (θ, p) → (−θ, −p) of B.2.4 sends χ to χ + 180°, so 240° and 300° are
    copies, while 60° and 120° are not related by any symmetry, which is why their widths differ: 2.333° against 2.042°.)
    Fix, line 117: "χ_w is the width of the 60° layer plus that of the 120° layer. The layers at 240° and 300° are their
    mirror images ((θ, p) → (−θ, −p) turns χ by 180°, appendix B.2.4) and need no separate count. Nothing relates 60° to
    120°, and their widths differ." In Problem 18.1 write "The two layers together are 4.375° wide".

12. **18-four-trunks.md:121**, cat 1, **MINOR**. "not the parting test of the rest of Part V". These chapters are Part 6 per
    their headers, and chapter 0 never introduces parts. Fix: "not the parting test used in the rest of chapters 15 to 20".

13. **18-four-trunks.md:132, 0-reading-guide line 188**, cat 1, **MINOR**. q is the closure numerator of chapter 11 (table) and
    the fold margin here. Fix: call the margin m_f or ϱ.

14. **18-four-trunks.md:122-125**, cat 3, **MINOR**. "the width is a count, not a fit". At 600 J the counts are 56 and 49 cells
    of 1/24° (2.3333 = 56/24, 2.0417 = 49/24). By (18.4), at 19 200 J the summed width is 0.22°, about 2.6 cells per layer at
    that cell size, so quantisation would dominate. The text does not give the cell size at high energy or say how long the σ
    estimates ran ("to the end of its run"). Fix: state the window spacing per energy, and the watch used for σ.

15. **18-four-trunks.md:201, 212**, cat 6, **MINOR**. "The trunks never end" is measured only to 19 200 J (chapter 21 table:
    "beyond that it is an extrapolation"). Mark it: "The trunks thin but, as far as measured (to 19 200 J) and by (18.3)
    and (18.5), do not end (Inference)."

16. **18-four-trunks.md:146-152**, cat 3, **MINOR**. Shevchenko's "slowly pulsating separatrix" limit (half-width 2ε) applies
    when the shake is slow against the elbow's rhythm. Step 3 shows only that the frequency ratio is *constant*, not that
    it is small. The 2ε quote is therefore irrelevant or misleading here. Shevchenko's model is also a 1½-degree-of-freedom pendulum with
    a time-periodic push, whereas the double pendulum is autonomous; the reduction is unstated. Fix: drop the slow-shaking
    clause or add "(whether the shake here is slow has not been checked)". Add one sentence: "Treating the spin as a clock
    that shakes the elbow's pendulum-like motion is itself an Inference."

17. **18-four-trunks.md:69, 81**, cat 5, **MINOR**. The display tags "(9:epsilon)" and "(9:chis)" show the reader internal anchor
    names where equation numbers belong. Fix: render as "(9.x)" with chapter 9's number, or drop the tag and write
    "(chapter 9)".

18. **All five chapters (e.g. 18:71, 88, 119, 142; 19:77, 108, 123; 20:39, 42, 98; 21:49; B:91, 110, 131)**, cat 5, **MINOR**.
    Check names in backticks ("check `18.eps`") run through the prose. These are code names and belong in the Data notes.
    The same goes for references to "the page" as a second author ("the page calls it", 18:50; "The page says 6.3", 18:177; "the page's 1.55", 19:108;
    "Inference: the page names the island", 19:39). These are editor talk in lecture notes. Fix: replace each inline check by
    a superscript note number pointing to the Data note, and state results as results ("6.38 standard errors").

19. **19-fractal-border.md:37-40**, cat 5, **MINOR**. Where the island is remains vague. It lies "near the pure fold (χ ≈ 90°)"
    and the window 88.5°–97.5° is "on its right edge", yet the window contains 90°. The reader cannot picture where the island
    is or how wide. The geometric statement is marked "Inference" only because it reinterprets the page. Fix: "The island
    spans roughly χ = …° to …° at these energies; the windows lie across its edge on the side of larger χ" (give the
    numbers), and drop the meta-Inference.

20. **19-fractal-border.md:171-173 and B-equation-to-screen.md:239**, cat 4, **MINOR**. Problem 19.1 and register row 13 use
    γ = 0.45, while the chapter measures 0.47 (χ) and 0.40 (E). Fix for row 13: "the factor 1.37 is 2^0.45, the page's
    rounded γ (chapter 19 measures 0.47 along χ and 0.40 along E)". In Problem 19.1 add "(the page's rounded value)".

21. **20-hour-watch.md:84-92**, cat 2 (units), **MINOR**. z − f∇H with one scalar f is not dimensionally consistent: the θ entries
    of ∇H are J/rad and the p entries are rad/s, so |∇H|² adds unlike units. Line 105 admits this only after the fact.
    Fix: write it with a weight matrix W from the start, z → z − (H − E₀) W∇H / (∇Hᵀ W∇H), and say "the code uses W = 1 in SI
    numbers". SymPy confirms the landing to second order for any W (`proj residual` 1.2e-7 for a 1e-3 error with W = 1).

22. **20-hour-watch.md:90**, cat 5, **MINOR**. "Choose f to cancel the first-order term against the error" is opaque. Fix: "Choose
    f so that the first-order change −f|∇H|² cancels the error H(z) − E₀:".

23. **20-hour-watch.md:22, 109, 190-191**, cat 4, **MINOR**. The energy error "3.8×10⁻¹¹" has no unit (relative? J?) and is quoted at
    2000 s. The key result says it "stays at 3.8×10⁻¹¹" over the whole 3900 s, which was not reported. Fix: "a relative
    energy error of 3.8×10⁻¹¹ at 2000 s [and … at 3900 s]".

24. **20-hour-watch.md:149-150 and 21-limits.md:108**, cat 4, **MINOR**. "each further hour would add of the order of 3000 to 4000
    points, 0.4 to 0.5 %". At the measured paces 1.07 to 1.22 per s, one hour is 3 850 to 4 390 points, 0.47 to 0.53 %
    (3000 points would be 0.36 %). Fix: "about 3 900 to 4 400 points, 0.47 to 0.53 % of the disc", and the same in 21:108.

25. **20-hour-watch.md:192-193**, cat 4, **MINOR**. "almost all of it from strikes above 300 J": 1818/2266 = 80 %. Fix: "four in
    five of them from strikes above 300 J".

26. **20-hour-watch.md:38**, cat 4, **MINOR**. "Either count differs … by about 100 points": the differences are 79 (823 471)
    and 42 (823 592). Both grid counts were recomputed and are exact. Fix: "by 79 and 42 points".

27. **20-hour-watch.md:113-124**, cat 3, **MINOR**. Only the disc map's old pictures are re-examined. The window map's 42.13 %
    (958 s, old step) and the rings of chapter 18 are not, although line 124 says "For times past a few hundred seconds this
    chapter's numbers replace the older ones". Fix: add a sentence saying whether the window map's and the rings' late
    partings at high energy are affected, or point to where this is done (see item 3).

28. **21-limits.md:24**, cat 3, **MAJOR**. "A real pendulum loses energy, so a calm motion stays calm" is wrong as a general
    statement. A hard strike (calm, beside a trunk) that loses energy slowly passes down through the chaotic iris
    (9.8–39.2 J), where 96 % of a ring parts (chapter 18). Fix: "A real pendulum loses energy, so a long watch drifts down
    through the energies of the maps, possibly into the chaotic iris; the long-watch results (chapters 15 to 20) describe
    the ideal pendulum only."

29. **21-limits.md:70 and B-equation-to-screen.md:161**, cat 1, **MINOR**. Λ is the Floquet multiplier (chapter 0 table) and here
    the winding's inductance. I is inertia (I₁, I_s, I(Δ)) and here the current. Fix: inductance L_m (or ℒ_m), current i_m;
    "supply voltage = R_m i_m + L_m di_m/dt + k_t θ̇₁".

30. **21-limits.md:35-37**, cat 4/5, **MINOR**. "The ratio sweeps … (48 shapes each, mass ratio and length ratio)" reads as two
    sweeps. Appendix B (B.4, row 24) says four lines of 48, with Figure 53.1 on the μλ = 1 line. "9.7 % at a length ratio of
    0.25" does not say which line. "The leaves are two energies: the book adds one leaf at 91.06 J" cannot be followed: a book
    is a stack of leaves. Fix: "four lines of 48 shapes (B.4); on the μλ = 1 line 9.7 % parted at λ = 0.25 and 23.2 % at
    λ = 1.56". For the leaves: "Tori and islands are shown on two leaves only, E = 91.06 J (the book's added leaf) and E = 40 J".

31. **00-reading-guide.md:20-22**, cat 5, **MINOR**. Broken sentence: "In its dark pupil, strikes below 9.8 J, too weak …, no
    twins part on this short map." "29.4 J" is used with no meaning (it is 2U₁, the energy to put the upper rod straight up).
    Fix: "In its dark pupil (strikes below 9.8 J, too weak to throw the lower rod over the top) no pair of twins parts on this
    short map. Between 29.4 J, enough to put the upper rod straight up, and 39.2 J, enough for both, 64 % part."

32. **00-reading-guide.md:82 against 18-four-trunks.md:53-54**, cat 4, **MINOR**. Chapter 0 defines the pupil as "strikes below 9.8 J".
    Chapter 18 says "Below about 5 J almost nothing parts … This is the pupil". Chapter 20:165 says some strikes below 9.8 J
    part between 10 and 100 s. Fix in 18:53: "Below about 5 J almost nothing parts even in 958 s; between 5 and 9.8 J, the
    outer pupil, a few strikes part on this long watch that did not part in 6.67 s."

33. **00-reading-guide.md:23**, cat 1, **MINOR**. "Two streaks hold strikes whose elbow just fails to fold through", whereas
    chapter 18 calls the streak the separatrix, the strike that *just reaches* the fold, and the streaks hold strikes on both
    sides. Fix: "Two streaks hold strikes whose elbow only just reaches the folded position."

34. **00-reading-guide.md:123**, cat 1, **MINOR**. R is called "time reversal, (θ, p, t) → (−θ, p, −t)". A Hamiltonian-trained
    reader expects (θ, −p, −t). This R is that reversal composed with appendix B's mirror. Fix: "R: the reversing symmetry
    (θ, p, t) → (−θ, p, −t), i.e. the usual reversal p → −p, t → −t followed by the mirror of B.2.4".

35. **00-reading-guide.md:148 vs 228**, cat 1, **MINOR**. The glow value v and the aim error υ (upsilon) look nearly
    identical in most fonts. Both appear in chapters about the same maps. Fix: rename the aim error (e.g. ϵ_a or "s" for
    shift) or the glow value.

36. **00-reading-guide.md:151 (t_w row)**, cat 4, **MINOR**. t_w is listed as 6.67, 95.8, 958, 3900 s. The chapters also use
    31.9 s (ratio sweeps, 19:139), 319 s (19:140) and 26.67 s (B row 8). Fix: "(6.67 s for the glow map; 31.9, 95.8, 319, 958 s
    = 100, 300, 1000, 3000 t₀; 3900 s for the disc map; others named where used)". The 100/300/1000/3000·t₀ pattern
    checks numerically and helps the reader.

37. **B-equation-to-screen.md:114-119**, cat 1, **MINOR**. Δt_frame is "the time between two frames", but the next sentence
    says "after t_trail of model time". On a slow device (B.2.5) model time and wall time differ. Fix: "Δt_frame, the model time
    between two frames".

38. **B-equation-to-screen.md:184**, cat 5, **MINOR**. "the lever within 3 of 15.77" has no units and no symbol. Fix:
    "|L_reach − 15.77| < 3 kg·m²/s (the butterfly's lever L_reach,B, chapter 14)".

39. **B-equation-to-screen.md:171-177, 221-223**, cat 5, **MINOR**. Code names (`PEND.design()`, `Run.prototype.ctrl`) and the
    page path with commit hash sit in running prose, although the header says interface text was moved out. Fix: "The
    design step (run once before the film starts…)" and "The phase machine…", with the code names moved to Data note B.1.

40. **20-hour-watch.md:68, 99-101, 236-238**, cat 3, **MINOR**. Both Hairer–Lubich–Wanner citations are "located, text not read".
    One of them backs the name "projection method" and a page number. The other is invoked for when error growth is linear;
    §X.3 is about symplectic methods on integrable systems, not RK4 energy drift, so it may not say what it is cited for.
    Fix: cite it only as "for the name", and drop the §X.3 citation or state that it concerns symplectic integrators.

## Checked and correct (redone in p6_checks.py)

- A, B, C = 4/3, 1/3, 1/2; I_s = 8/3, I_f = 2/3, I_b = 7/96; U₁ = 14.7, U₂ = 4.9; 2U₂ = 9.8, 2U₁ = 29.4, 2(U₁+U₂) = 39.2 J.
- G = ½M₀⁻¹ eigenvalues 3.961, 0.3246; long axis at 22.5°; η = 138.59°; butterfly K(3.557, 12.211) = 410.385 J (and 390.78 + 19.6 = 410.38; 60 + 19.6 = 79.6).
- ε = 0.0653 at 600 J, 0.00204 at 19 200 J; fold-through E > (I_s/I_f)X² ⇔ cos²χ < 1/4; χ_s = 60°, four roots.
- (18.2): dq/dχ at χ_s = 2√(I_s/I_f − 1) = 2√3 = 0.0605 per degree.
- 2^−0.866 = 0.549; (1 − 0.866)/0.021 = 6.38; (18.5) slope −1 + 1/ln(c/ε) (SymPy); E_mid = 3394 J, ε = 0.01155, ln = 7.46, c = 20.1; slopes −0.825 / −0.891; Problem 18.1 (0.0655°, 0.0342°); Problem 18.3 (ε = 4.1e-8, E ≈ 9.5e8 J).
- 2.43 % = 2 × 4.375°/360° (four trunks); rings ≈ 5.74 M strikes; 1007/1 994 237 = 0.05 %.
- 19: grid spacings 0.01 J, 0.005°; the fine and coarse grids do coincide on 110 × 180 points; (19.1) f ∝ υ^{2−D}; 2^{1/0.47} = 4.37, 1 − 2^−0.47 = 0.278; log₁₀300 = 2.48; Cantor ln2/ln3 = 0.631; Problem 19.1 (4.67, 0.27), 19.2 (0.5, 1.5, 0.5); (19.3) γ = 1 − D_cut; Daza's N_k/N ∝ ε^{D−D_k}.
- 20: grid of (20.1) holds exactly 823 471 points, the centred grid 823 592, π/4·1024² = 823 550; 9 360 000 steps; 16.935 %; 72 %, 94.5 %; rates 1.07, 1.22, 1.16 /s; 1120 + 1223 + 1043 consistent; (20.2) t·Δt⁴; projection (20.3) residual second order (numerical check on the full equal-rod H); Problem 20.1 (16, ×2, 8); Problem 20.3 (0.0478 √J, 1.66 J).
- 21: t* = 5.76 s, +0.58 s, +1.92 s; linear case doubles t*.
- B: mirror invariance H(−θ, −p) = H(θ, p) (SymPy, 0) and the Hamilton-equation argument; 4500/5 = 900; e⁻¹ = 37 %; 31.9 s = 100 t₀; 20.88 t₀ = 6.67 s; 2^{1/4} = 1.19 and 17 values from 1/4 to 4; 2^{0.45} = 1.37; t_lap/2400 = 1.108 ms, /4 = 0.277 ms; 24 turns / 2.659 s = 9.0 per s; glow grid 1280 × 720 = 921 600 at 0.0556 kg·m²/s; pure-spin strike point 16/11 m; row 11 turning point 142.1° at χ = 55°; row 15 energies μλ, 1+2μ, 1+2μ+μλ in m₁gl₁; k_t·24 A = 60 N·m.

## Verdict

A bachelor reader can get through chapters 18 to 21 and B: the algebra is sound and almost every number recomputes.
The single worst problem is in chapter 18. The parting-based numbers there (4.3 % at 600 J, the soft trunk edge) do not close against the Lyapunov-based width.
The text never says which integration step the ring runs used, although chapter 20 shows the old step makes spurious high-energy partings (items 2 to 4).
