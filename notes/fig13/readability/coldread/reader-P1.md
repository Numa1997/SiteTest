# P1 cold read: chapters 00–04 and appendix C (Fig. 13, part 1)

Reader: physics bachelor, saw only the six files. Algebra redone in SymPy: `p1check.py` in this folder (output quoted below).

## Findings

1. **04-phase-space.md:285–287** · cat. 2 · **BLOCKER**. Problem 2 says a det-1, trace-2.5 matrix "sends a small circle to an ellipse whose axes are stretched and squeezed by Λ = 2 and 1/Λ = ½ along its eigenvectors". That is false unless the matrix is symmetric. The ellipse's semi-axes are the singular values, not the eigenvalues, and its axes are not the eigenvectors (which need not be perpendicular). Counter-example: [[2, 1], [0, ½]] has eigenvalues 2 and ½ but singular values 2.248 and 0.445. The problem also has no answer. **Fix:** "Show that a 2 × 2 matrix with determinant 1 and trace 2.5 has multipliers Λ = 2 and 1/Λ = ½: a small displacement along one eigenvector doubles, one along the other halves, and a small circle goes to an ellipse of the same area. (The ellipse's semi-axes equal 2 and ½ only when the eigenvectors are perpendicular.) Why can a map of the leaf never have both multipliers below 1? (Answer: their product is det D𝒫 = 1, (4.9).)" SymPy: `M=Matrix([[2,1],[0,Rational(1,2)]]); M.eigenvals(), M.singular_values()` → {2, 1/2}, [2.248, 0.445].

2. **02-strike-and-sheet.md:178–179** · cat. 2/3 · **BLOCKER** (wrong physics in an answer). The answer says p₁ costs less "because p₁ alone sets the whole pendulum turning about the pin, a large inertia". Problem 3 of the same chapter shows the opposite: p = (1, 0) gives θ̇ = (1.71, −2.57), so the lower rod spins backwards. The pendulum does not turn as a whole. The real reason is the effective inertias: p₁ alone meets det M₀/B = A − C²/B = 7/12 kg·m², and p₂ alone meets det M₀/A = B − C²/A = 7/48 kg·m², four times less. **Fix:** "(… A strike with p₂ = 0 costs K = p₁²/(2·7/12); a strike with p₁ = 0 costs K = p₂²/(2·7/48). p₂ is the angular momentum of the light lower rod about the elbow, and its inertia there is small (B = 1/3, less still once the upper rod is held back), so a unit of p₂ needs a fast spin and much energy. The ratio of inertias is 4, so the ellipse is twice as wide as it is tall at the axes.)" SymPy: `1/(2*K.coeff(p1,2)), 1/(2*K.coeff(p2,2))` → 7/12, 7/48.

3. **01-machine.md:350–351** · cat. 2 · **MAJOR**. "the motion after the blow is the mirror image of the motion that, played forwards, would have arrived at the hanging pose with momenta p" leaves out the time reversal. From R: θ_after(t) = −θ_before(−t). The traces are mirror images as sets of points, but as motions one runs backwards. Chapter 16 builds on this sentence. **Fix:** "For a strike: the motion after the blow is the motion that would have arrived at the hanging pose with exactly the momenta **p**, mirrored and played backwards. So the tip's path after the blow is the mirror image of its path before, run in the opposite direction."

4. **00-reading-guide.md:46** · cat. 4/6 · **MAJOR**. "the gentle swings that are always predictable (3)" contradicts §3.6, which says chaotic layers exist below 9.8 J and that the short map just does not resolve them. The header of chapter 3 says it removed exactly this claim. **Fix:** "the gentle swings, regular in the linear picture, and where that picture stops being true (3)".

5. **04-phase-space.md:72–83 with 150** · cat. 5 · **MAJOR**. §4.3's "More than volume" is marked ★ ("later chapters do not need it"). But it ends "This is what §4.5 uses", and §4.5's proof that det D𝒫 = 1 rests entirely on the Poincaré–Cartan invariant. A reader who skips ★ as told cannot follow (4.8), which (4.9) and chapter 12 rely on. **Fix:** drop the ★ from §4.3's second part, or state the result (4.4) and the Poincaré–Cartan sentence outside the ★ and keep only the proof inside it.

6. **00-reading-guide.md:59–60 and throughout (e.g. 01:389, 02:41, 02:181, 03:205, 04:103, 04:159, 04:215, 04:252)** · cat. 1/5 · **MAJOR**. "The page" has two meanings and neither is defined. "Unmarked text is derived on the page" seems to mean this text. Elsewhere "the page's (73)", "page sec. 22" and "the page's Part V, problem 2" mean an older web page with its own section and equation numbers, which the reader does not have. **Fix:** in §0.3 add: "*The page* means the current web page of Fig. 13 on phyeinusul.com, whose sections and equations are cited as 'page sec. n' and 'the page's (n)'; this story replaces its text." Replace "derived on the page" with "derived in the text". Drop references the reader cannot use, such as "the page's Part V, problem 2" (02:181).

7. **03-small-swings.md:205–206** · cat. 1/5 · **MAJOR**. "The page's (90)…with the page's coefficients (89)…at s = 1…tag `3.p90`" cannot be followed: s, (89) and (90) are never given, and a check tag sits in running text. **Fix:** move it to Data note 1, or write the curve out: "On rods with m₂l₂ = m₁l₁, (3.3) becomes [the equation]; for equal rods it gives back 0.856 and 2.295."

8. **04-phase-space.md:133–135** · cat. 5 · **MAJOR**. "(Fact: derivation check, section 2, row for sec. 12, verdict U; …)" is an internal working document and an internal verdict code inside the prose. **Fix:** "Fig. 13's section view draws both passes this way (appendix B)", and move the provenance to Data notes.

9. **02-strike-and-sheet.md:157 vs 203** · cat. 4 · MINOR. The butterfly's strike is p₁ = 3.557 in §2.9 but 3.556 in Data note 2, which calls it a cell centre (35.556/10 = 3.5556). **Fix:** use one value everywhere (3.556 if it is the cell centre), or say that 3.557 is the orbit's refined value.

10. **03-small-swings.md:236 vs 01:402, C:48** · cat. 4 · MINOR. The same paper's first author is "A. Rafat" in chapter 3 but "M. Z. Rafat" in chapter 1 and appendix C. **Fix:** "M. Z. Rafat".

11. **01-machine.md:396–397 vs C-sources.md:53** · cat. 3 · MINOR. Chapter 1 says only the *headings* of Tong §2.1 and §4.1 were read. Appendix C marks chapters 2 and 4 as "read here", and chapter 1 cites both sections for content (Hamilton's principle, the Legendre transform). **Fix:** make the statuses agree, and read the places before citing them for content.

12. **01-machine.md:58–60 (and C:53)** · cat. 3 · MINOR. The quote is attributed to Tong §3.3 eq. (3.30) and called "König's theorem". As I remember Tong's notes, §3.3 is Euler's equations, the kinetic-energy split sits in §3.2, and Tong does not use the name König. The quote with its "…" may be stitched together. **Fix:** recheck the section and equation number. Present the name König as ours: "(the split is König's theorem; Tong, §3.x, eq. …)".

13. **03-small-swings.md:203, 231; C:53** · cat. 3 · MINOR (doubt). "Tong's result, §2.6.1" for the point-mass double pendulum. As I recall, Tong's §2.6.1 is the linear triatomic molecule, and the double pendulum is an example in §2.5. **Fix:** check the place and correct the section number.

14. **04-phase-space.md:181–182; C:38** · cat. 3 · MINOR (doubt). ChaosBook "chapter 'Invariants', §5.3 … §8.4". In the ChaosBook versions I know, ch. 5 is "Cycle stability" and ch. 8 is "Hamiltonian dynamics"; I know of no chapter titled "Invariants". **Fix:** give the edition and the chapter titles as printed.

15. **00-reading-guide.md:21–22** · cat. 5 · MINOR. The sentence is broken: "In its dark pupil, strikes below 9.8 J, too weak to throw the lower rod over the top, no twins part on this short map." **Fix:** "Its dark pupil holds the strikes below 9.8 J, too weak to throw the lower rod over the top; on this short map no twins there part."

16. **00-reading-guide.md:28–29 and 02-strike-and-sheet.md:18–24** · cat. 5 · MINOR. "harder on the lower rod towards the back" reads as a blow out of the swing plane. "Fig. 13 is that hall seen from above" also clashes with the picture: seen from above, pendulums swinging in vertical planes show as lines. And the left half of the sheet holds taps to the left, not weaker taps. **Fix (02:24):** "Fig. 13 is a plan of that hall: at each pendulum's place lies the photograph its lamp took." **Fix (00:28):** "…a different tap: rows further back get a harder tap on the lower rod, places further right a harder tap to the right on the upper rod (to the left of centre the tap points left)".

17. **00-reading-guide.md:78** · cat. 1 · MINOR. "twins: a pendulum and its copy started 10⁻⁴ rad further round" does not say which rod. The symbol table (line 146) says θ₁. **Fix:** "…its copy with θ₁ larger by 10⁻⁴ rad".

18. **00-reading-guide.md:123 vs 01:321–327** · cat. 1 · MINOR. The table calls R "time reversal", but chapter 1 defines R as time reversal combined with the mirror and calls plain time reversal something else ("Backwards alone…"). **Fix:** table text "reversal: time reversal followed by the mirror, (θ, p, t) → (−θ, p, −t)".

19. **00-reading-guide.md:159–161, 193** · cat. 1 · MINOR. The "Ch." column is wrong for G, G±, β: they are defined in chapter 2, (2.4), not chapter 7. Λ± first appears in chapter 4, (4.9), not chapter 12. **Fix:** set those entries to 2 and 4.

20. **00-reading-guide.md:197–198** · cat. 1 · MINOR. "the lever of (59)" and "pump-and-steer law (59)" use the page's numbering, while §0.3 promises chapter numbering such as (2.4). **Fix:** cite the chapter-14 equation number or anchor.

21. **03-small-swings.md:47** · cat. 1 · MINOR. U = diag(U₁, U₂) is a new symbol, reusing the letter of U₁, U₂. The header lists the chapter-local symbols but not this one, and it is missing from the symbol table. **Fix:** add it to the header's notation list and to §0.5 ("U | diag(U₁, U₂), the stiffness matrix of small swings | J | 3"), or call it 𝐔.

22. **04-phase-space.md:166–167** · cat. 1 · MINOR. "d" for the determinant clashes with d(t), the twins' gap of the symbol table, and "α" in Λ = e^{±iα} clashes with the α₀, α₁ of chapter 14. **Fix:** write "det D𝒫" for d, and use ν (unused) for the rotation angle.

23. **04-phase-space.md:173–178** · cat. 2/6 · MINOR. "only two kinds of fixed point exist" skips |tr| = 2 (Λ = ±1, the borderline case). "|tr| < 2 … stable" is linear stability only; that the point is nonlinearly the centre of an island is KAM/Moser, an unmarked Inference. **Fix:** "…two kinds of fixed point, apart from the borderline |tr| = 2: … linearly stable (elliptic); with twist it is the centre of an island (§4.8)".

24. **04-phase-space.md:218–219** · cat. 6 · MINOR. "a real pendulum swung wider is slower …, so the double pendulum's calm motions do twist" infers (4.12), and the iso-energetic condition KAM needs, from a single-pendulum fact. Nothing shows it. **Fix:** prefix "Inference:", and add "(not checked here: that the ratio Ω₁/Ω₂ changes from torus to torus on a fixed floor)".

25. **03-small-swings.md:177–179** · cat. 6 · MINOR. "Chaos therefore does not wait until a rod can go over the top" is an Inference from KAM (KAM proves that tori survive, not that chaotic layers exist), and it is not marked. **Fix:** "Inference: chaos therefore need not wait…; Fact: …" (the Rafat sentence then supports it).

26. **03-small-swings.md:180–182** · cat. 3 · MINOR. Rafat's thresholds "E = 4 to 4.5 in their units, below 16.97" do not say the unit, so the reader cannot compare them with this pendulum's 9.8 J. **Fix:** give the unit (e.g. "in units of mgl of their plates" or whatever the paper uses), or say "at about a quarter of the energy at which the outer plate can turn over".

27. **03-small-swings.md:110–111** · cat. 2 · MINOR. In the fast mode "the upper rod hardly moves compared with the lower": the ratio is 1 : 2.1, which is not "hardly". **Fix:** "the upper rod swings half as far as the lower".

28. **03-small-swings.md:95** · cat. 5 · MINOR. "the time a stone takes to fall about half a rod length (½ g t₀² = l₁/2)": the equation is exact. **Fix:** delete "about".

29. **03-small-swings.md:156–159** · cat. 5 · MINOR. The boxed key result sits before §3.6, so the chapter's main point (where regularity stops) is outside the box, against the order §0.3 promises. **Fix:** move the box after §3.6 and add one line: "Gentle strikes stay regular on the short map; chaos can appear below 9.8 J in thin layers."

30. **04-phase-space.md:282–284** · cat. 2 · MINOR. Problem 1's answer: at E = 9.8 J the point (θ₂, p₂) = (π, 0) of the leaf has p₁ = 0 and θ̇₁ = 0, which is the resting equilibrium (0, π). The upper rod does not "pass the bottom at rest"; the whole pendulum stands still there, and a motion only approaches it. **Fix:** "…the only state there is the pendulum at rest in the pose (0, π), a resting pose of (1.20), which a motion of exactly this energy can only approach."

31. **04-phase-space.md:46–47** · cat. 5 · MINOR. "stack of shells … like an onion" misleads: angles are periodic, so above the turning energies a floor wraps round the angle directions like a tube, not a closed shell. **Fix:** "Picture a stack of surfaces, one per energy, that never cut each other."

32. **04-phase-space.md:191–193** · cat. 2 · MINOR. "each bounded set where both are fixed is a torus" needs "compact connected component", and the two quantities must be independent there. **Fix:** "each connected, bounded piece of a set where both are fixed (and where they are independent) is a torus".

33. **01-machine.md:212–217** · cat. 5 · MINOR. The ★ in §1.9 has no end mark. The reader cannot tell whether "So ṗ_i = ∂ℒ/∂θ_i … Therefore (1.15)", which is needed, is inside the skippable part. **Fix:** put the identity in a ★ paragraph and state "ṗ_i = ∂ℒ/∂θ_i at fixed speeds" outside it.

34. **01-machine.md:353–357** · cat. 5 · MINOR. The motor box is ★, but §0.3 says ★ marks what later chapters do not need, and the box says "used from chapter 14 on". **Fix:** drop the ★ and keep it as a boxed aside, or redefine ★ in §0.3 as "not needed in the next chapters".

35. **01-machine.md:303–304** · cat. 5 · MINOR. "enough to lift the lower rod over the top (9.8 J) and the upper rod (29.4 J), not quite both (39.2 J)" can be misread as lifting both together. **Fix:** "enough to lift the lower rod over the top (9.8 J), or the upper rod with the lower one hanging (29.4 J), but not both rods up at once (39.2 J)".

36. **01-machine.md:370–378** · cat. 5 · MINOR. Check tags `S1.pr1`, `S1.pr2`, `S1.pr3` sit in the problem text, and problems 2 and 4 have no answer although §0.3 promises "problems with answers". **Fix:** move the tags to Data notes. Answer to 2: "Δp₂ = −Ĵd, Δp₁ = 0; the upper rod moves because M₀⁻¹ couples them: θ̇₁ = −(C/det M₀)Δp₂ ≠ 0." Give a short answer for 4 as well.

37. **all chapters (01:356, 02:94, 02:104, 02:137, 02:208, 03:167, 03:174, 03:178, 03:188–189, 04:130, 04:135, 04:160, 04:181, 04:216, 04:255)** · cat. 5 · MINOR. Raw cross-reference anchors such as {7:G} and {16:wall} appear in the prose. Fine if the build turns them into links; as text they are noise. **Fix:** check that the renderer replaces them with "(7.x)" or links.

38. **all chapter headers (00:1–12, 01:1–12, 02:1–12, 03:1–15, 04:1–17, C:1–11)** · cat. 5 · MINOR. The fenced editor headers ("Fixes: audit §1.3 …", "seam repair 12 Dec", "verdict U") are full of internal jargon. **Fix:** strip them at assembly; make sure they are not rendered.

39. **C-sources.md:57–60** · cat. 5 · MINOR. The heading "Sources the story does not use" sits over text about derivations and a script name. **Fix:** retitle "What is not sourced", and move `part1_checks.py` to the Data note.

40. **00-reading-guide.md:77** · cat. 1 · MINOR. The window "|p₁| ≤ 35.56, |p₂| ≤ 20 kg m²/s" puts the unit on p₂ only, and 35.56 = 20 × 16/9 is unexplained until a Data note in chapter 2. **Fix:** "|p₁| ≤ 35.56 kg·m²/s (16/9 of 20, the screen's aspect), |p₂| ≤ 20 kg·m²/s".

## Checked and correct (SymPy, `p1check.py`)

- (1.1)→(1.5): T from the positions, with A = m₁a₁² + I₁ + m₂l₁², B = m₂a₂² + I₂, C = m₂l₁a₂ (difference simplifies to 0). Equal rods: A, B, C = 4/3, 1/3, 1/2.
- (1.7): V with U₁ = g(m₁a₁ + m₂l₁), U₂ = g m₂a₂, zero hanging; 14.7 J and 4.9 J; 2U₂, 2U₁, 2(U₁ + U₂) = 9.8, 29.4, 39.2 J.
- §1.8: AB − C² = (m₁a₁² + I₁)B + m₂l₁²I₂ (exact); 7/36.
- (1.13)→(1.15): all four Hamilton equations from H by direct differentiation (differences 0), including the signs ±C sinΔ θ̇₁θ̇₂.
- §1.7 ★: p₂ = angular momentum of rod 2 about the elbow, p₁ + p₂ = about the pin; e_i × e′_j = −cos(θ_i − θ_j).
- (1.16) blow results (Ĵr, 0) and (Ĵl₁, Ĵr); the couple of problem 2 gives Δp₁ = 0 and |Δp₂| = Ĵd.
- (1.18) K = 6/7 p₁² − 18/7 p₁p₂ + 24/7 p₂²; worked example p = (3.03, 4.03): θ̇ = (−5.169, 19.843), K = 32.153 J both ways.
- Ch. 1 problems 1 and 3 (A = 2ml², B = C = ml², AB − C² = m²l⁴; −2.57, 6.86 rad/s, −2.57, +4.29 m/s, 3.43 J).
- §1.12: the mirror and R map (1.15) to itself (parity of each right side checked); the fixed set of R is θᵢ ∈ {0, π}.
- (2.2), (2.3); G± = (15 ± 9√2)/7 = 3.961, 0.3246; long axis at +22.5°; semi-axes at 9.8 J 5.49 and 1.57; axis ratio 3.49.
- (2.5) θ̇₁ = 12/7 p₁ − 18/7 p₂, the line at 33.7°; (2.6) K_min = p₂²/(2B) = 3/2 p₂² and √(2BK) = 2.56 at 9.8 J; two routes at (3, 2): 6.00 J.
- §2.9 butterfly: 410.385 J, 10.47 × 39.2, θ̇ = (−25.30, 74.59), K_min 223.7 J, difference 186.7 J = ½(7/12)θ̇₁².
- Ch. 2 problems 1 (3.38, 1.69), 3 (−0.86 m/s), 4 (√(8K/3) = 5.11); cell centres ±3.556 … ±32.00 and widths 7.11 × 4.
- (3.1)–(3.4): 7ϖ² − 42ϖ + 27 = 0, ϖ = 3 ± 6/√7; ω = 2.679, 7.185 rad/s; periods 2.346, 0.874 s; t₀ = 0.31944 s; ratio 2.68.
- (3.6)–(3.8): Υ₁ = 1.4305, Υ₂ = −2.0972; Υ₁ + Υ₂ = −2/3, Υ₁Υ₂ = −3, orthogonality; ι = 3.446, 0.702; pure-mode directions 0.477, −0.699.
- §3.5 worked example: split 0.290, 1.424; E₁ = 0.145, E₂ = 0.712, sum 0.857 = K; amplitudes 0.108, 0.198; |θ₂| ≤ 0.571 rad; sine error 5.3 %.
- Ch. 3 checks: units of (3.3), the C = 0 limit (3g/2l), point masses ϖ² − 4ϖ + 2; problem 1 Rayleigh ratio 3/4; problem 2 (0.494, 0.236).
- (4.3) divergence 0 and det Φ = 1 argument; (4.4) loop-integral steps; (4.5)–(4.7) roots and θ̇₁ = ±√((2BT − p₂²)/det M); leaf edge = (2.6).
- §4.5 Poincaré–Cartan argument (both vanishing terms); the det = 1 claim for (θ₂, p₁) at a fixed point only (similarity at the fixed point).
- (4.9), problem 3 (J = E/ω, area 2πE/ω); §4.4 worked example: roots 9.06 and 3.03, θ̇₁ = ∓5.17.
- Symbol table spot checks: I_s = 8/3, I_f = 2/3, I_b = 7/96, cos η = −3/4 (138.6°), χ_s = 60°, K_min = 1.5 p₂², Λ₊Λ₋ ≈ 1.

## Verdict

A bachelor reader can get through chapters 1–3 with pencil in hand: the algebra is right everywhere I redid it. Chapter 4 is followable except where the ★ hides the proof it needs.
The reader stumbles mainly on undefined references to "the page", internal codes in the prose, and a few unmarked inferences.
Single worst problem: chapter 4, problem 2 states a false theorem (eigenvalues taken for ellipse axes). Close behind: the wrong physical reason in chapter 2, problem 1, and chapter 1's strike reversal stated without the time reversal.
