# Cold read P2: fixes to chapters 5–8 (12 December 2026)

Editor for 05-twins.md, 06-pupil-and-iris.md, 07-lean.md, 08-spin-and-fold.md. Findings 1–2 (chapter 0 abstract) belong to
another editor. Chapter-0-only findings are marked "open (not my file)" with the fix proposed for the lead.

**Word chosen for the bending motion: "fold".** "Bend" is the angle Δ; a "fold" is a motion that changes the bend (the
direction **n**_b, the coordinate Y, the fold energy Y², a pure fold); "folded" is the pose Δ = π; "fold through" is Δ passing
π. This is the use of notation.md §7 ("spin, fold", "fold through") and of chapters 9–20, appendix B and the film titles
("Spin and fold in a real pendulum"), so renaming the motion "bend" would have meant changing a dozen files and film titles.
Chapter 8 §8.1 now states the three words once. Chapter 0 can match by adding that sentence to its vocabulary; its rows
"bend direction", "inertia of the bend", "bend momentum" (things of the angle Δ) and "fold coordinate" (the motion) are then
consistent and can stay.

## Findings

3. **fixed** (my files). Ch. 8 §8.1 defines bend / fold / folded / fold through; §8.2 notes "b is for bend". See the note
   above for chapter 0.
4. **fixed** (my files; the definition itself was added to ch. 0 by the lead). Story sentences no longer depend on the page:
   ch. 5 "The first number the page draws" → "The first of the two numbers"; ch. 6 "Pin one on the page" → the station; ch. 6
   "This page's own long watch" → "The long watch of chapter 20".
5. **fixed.** New ch. 5 §5.8 worked example: strike (−6, 2), 75.43 J, t* = 5.99 s, checked two ways (through (5.9): σ = 1.153,
   d̄ = 0.0283, v = 0.48; and the four stored map pixels around it, v = 0.44, 0.48, 0.59, 0.61), with the fitted slope's
   v = 0.22 as the contrast and the calm (4, −3) at the same energy, v = 0. Checks moved to §5.9 (no other file cites §5.8).
   New ch. 7 §7.7 worked example (strike (3.03, 4.03): speeds by the columns of M₀⁻¹ and by the shear, −5.169 rad/s both;
   energy by (1.18) and (7.8), 32.15 J both); Checks moved to §7.8 (no file cites §7.7).
6. **fixed** in my files: the claims of items 24, 25, 27 are now marked (Inference / Opinion / Fact with data note).
   Chapter 0's rule itself is the lead's.
7. **fixed** at 05:77 (unit on both bounds, and 35.56 = 20 × 16/9, the 16 : 9 window). Ch. 0:77 is the lead's (same fix).
8. **open (not my file).** Ch. 0:80, proposed: "glow value v > 0.5 on the 6.67 s glow map (mean capped gap above 0.032)".
9. **fixed.** Ch. 6 §6.1 now says the bright ring and names only its inner part, 9.8–39.2 J, the iris; 06:121 → "The bright
   region does not stop at the iris's outer edge, 39.2 J."
10. **open (not my file).** Ch. 0:123, the reader is right; proposed: "R | mirror-time reversal: the mirror (1.19) followed by
    time reversal, (θ, p, t) → (−θ, p, −t)".
11. **open (not my file).** Ch. 0:145 should point to §5.2 ("A word on units"), not note 4.1.
12. **open (not my file).** Ch. 0 symbol table: add "P | matrix (**n**_s **n**_b) of the change of angles, det P = 1 | 1 | 8"
    (it is in ch. 8's header as notation added; also in notation.md if missing). Also add N_sh (chapter-local, ch. 8 §8.9).
13. **fixed.** "about the thickness of a hair".
14. **fixed.** §5.2 now: §5.5 for σ, §5.6 for the parting time, "moves by at most |ln c|/σ"; "small" dropped.
15. **fixed.** (5.2) written with the columns **ψ**, **Ω**, **J** and the 2 × 2 twist ∂**Ω**/∂**J**; sentence added: smooth,
    bounded functions of the torus angles, so d grows at most in proportion to t.
16. **fixed.** "If d(t) ≈ d₀(1 + t/t_g), a thousandfold growth needs t ≈ 1000 t_g" (t_g was already used in §5.7).
17. **fixed.** "the largest value of d(t) over the watch"; the log-log slope 0.35 now in the prose, marked as an estimate
    from one sample per second, compared with slope 1; the wobble reading marked Inference.
18. **fixed.** v comes close to 1 only when the capped gap sits at 1 for nearly the whole watch; late partings get a middling v.
19. **fixed.** Added after "the four stretches…": the **u**_k(t) settle (Oseledec, via ChaosBook remark 6.1, re-read: "the limits
    in (6.7)–(6.11) exist for almost all points"), so c₁ settles; and the bracket-free bound |c₁|s₁ ≤ d/d₀ ≤ s₁ (redone:
    d²/d₀² = Σc_k²s_k² lies between c₁²s₁² and s₁²Σc_k² = s₁²). Oseledec 1968 added to Sources as "not read".
20. **rejected.** Re-read ChaosBook ch. 6 (WebFetch of chaosbook.org/chapters/Lyapunov.pdf, 12 Dec): §6.2 after eq. (6.11)
    says a Hamiltonian chaotic trajectory "gets captured in the neighborhood of an elliptic island every so often" and the
    finite-time exponent "can dip arbitrarily close to 0+". The citation is exact. Sources entry now quotes it.
21. **fixed (claim withdrawn; cause open).** The reader is right: 6.91/0.829 = 8.33 s against 5.99 s is 2.34 s, 3.2 burst
    widths (0.6/0.829 = 0.72 s), a factor e^(0.829×2.35) = 7.0 in the gap. Searched the repo: the run is
    `notes/fig13/collection/films/audit/a4_gaps.py` (fit over 0–5.99 s, 7191 steps of 1/1200 s); it prints slope, predicted
    time and scatter, never the intercept, and no output file is stored. No rerun allowed, so §5.6 now gives the miss in
    numbers, says (5.8) assumes the line starts at d₀, says the split between an early jump and a late burst is open, and
    states "(5.8) gives the parting time to within about a third, not to within a burst". Key result reworded. Data note 3
    records the search. Header Open line updated.
22. **fixed.** The t₀ paragraph now ties t₀ to the watches actually used: 95.8 s and 958 s are 300 and 3000 t₀; 6.67 s ≈ 21 t₀
    (20.88). The 31.9 s and 319 s are gone.
23. **fixed.** clip(ln 0.1/ln 1000, 0, 1) = clip(−1/3, 0, 1) = 0.
24. **fixed.** "the double pendulum has them below 9.8 J" → "Inference: … very likely has them … none of them proves it";
    the third bullet now says a parting alone does not prove chaos (a calm twin can reach 0.1 by the drift of (5.2)); the
    closing paragraph says "if such layers exist"; key result "very likely exist". No measured σ below 9.8 J was found in
    the chapters (ch. 20 only repeats "some of them below 9.8 J").
25. **fixed.** Iris mechanism prefixed "Inference (chapter 9 makes the same argument exact … at high energy)".
26. **fixed.** Restricted to "below 39.2 J" and marked Opinion.
27. **fixed.** Now Fact from the stored map: of the chaotic strikes above 196 J, 71.7 % lie within 0.02 rad of the nearer
    line (9.10), 94.0 % within 0.05 rad, 100 % within 0.10 rad (same arrays and conventions as `recount_shares.py`; Data
    note 2).
28. **fixed.** Counted on the stored map: 8 810 strikes with K < 9.8 J, none with v > 0.5, the brightest v = 0.306. Text says so.
29. **fixed.** "of third order (sin Δ times a product of two speeds)".
30. **fixed.** "(1.7), as in the symbol table of chapter 0".
31. **fixed.** Heyl re-read (WebFetch of the PDF, 12 Dec): eq. 12 is H₀ = −½mgl(3cosθ₁ + cosθ₂) > −mgl for "two identical
    thin rods (I = Ml²/12)" released from rest; the flip of the lower rod needs less energy. Text now: "the same energy
    argument that Heyl uses for two equal rods released from rest … here the energy comes from a strike". (The fetch also
    flagged that Heyl's eq. 13 inequality looks sign-flipped as printed; we do not quote eq. 13.)
32. **rejected.** arXiv:2312.13436 abstract re-read (WebFetch, 12 Dec): regular trajectories predominate at low energy, chaos
    becomes abundant, and further increase of energy brings regular trajectories back to dominance. The citation stands;
    marked "re-read 12 December 2026".
33. **fixed.** Path and line moved to new Data note 4 of ch. 6; prose cites "page sec. 54; Data note 4; chapter 20".
34. **fixed** (= item 9).
35. **fixed.** "On the drawing of the sheet the two momentum axes are at 90°; by energy … 138.6° (cos η = −3/4), closer to
    opposite than to square"; "paper" removed from §7.5.
36. **fixed.** §7.6 now pictures both terms exactly: A − C²/B is the upper rod's inertia with the lower rod free (p₂ = 0,
    θ̇₂ = −(C/B)θ̇₁, so p₁ = (A − C²/B)θ̇₁; 7/12 against 4/3 kg m²); p₂²/2B is the lower rod spinning about a held elbow.
    SymPy: both identities hold for general A, B, C.
37. **fixed (proof added; citation kept).** ChaosBook §6.1 re-read: before eq. (6.2) it defines "proper orthogonal if det R = +1"
    and uses R as the rotation of the polar decomposition, so the citation is accurate for the definition. The header's
    promised proof is now in §8.9 (orthonormal columns → (cos α, sin α) and ±(−sin α, cos α); det +1 picks +). Sources in
    ch. 7 and 8 say which part is ChaosBook's and which is ours.
38. **rejected.** The fenced header blocks are writers' notes that are not shown to readers (task brief: leave them, update
    "Open:" and add a "Cold read" line). Done in all four files.
39. **fixed.** "At the hanging pose, by (8.4), also p_φ = I_sφ̇ and p_Δ = I_bΔ̇; at other bends p_φ = L still holds, but the
    two speeds mix again (chapter 9)."
40. **fixed.** "diag" is no longer a name: the stretch is written diag(√(6/7), √(3/2)) with a gloss; the product is
    N_sh = diag(·)S, one of the N of §8.8 (Σ is taken by ch. 15, Q by Q_i, D by the dimension, so a subscript on the
    chapter-local N was used, per notation.md §6); the unknown factor is 𝒯N_sh⁻¹ until it is shown to be Rot(−62.11°).
    SymPy: N_shᵀN_sh = G, 𝒯N_sh⁻¹ = [[√14/8, 5√2/8], [−5√2/8, √14/8]], orthogonal, det 1, angle −62.114°. (8.9) unchanged.
41. **fixed** by 40 (the sentence ending in "and" is gone).
42. **fixed.** "up to swapping its two axes or reversing their sense"; mirrors O with OᵀO = 1 named, and the eight signed
    permutations identified as exactly the changes that keep the two axes; our choice stated (spin across, fold up).
43. **fixed.** "the lower rod keeps for ever the spin the strike gave it".
44. **fixed.** Key result: "A hammer on the lower rod, 16/11 m = 1.45 m below the pin (5/11 of the lower rod below the elbow)".

Counts: fixed 35 (3–7, 9, 13–19, 21–31, 33–37, 39–44), rejected 3 (20, 32, 38), open 4 (8, 10, 11, 12: chapter 0 only,
not my file).

## Algebra redone (SymPy, scratch, 12 Dec)

K(−6, 2) = K(4, −3) = 528/7 = 75.43 J; σ = ln 1000/5.9925 = 1.153, σt_w = 7.685, d̄ = 0.02829, v = 0.484, d(t_w) = 0.218;
σ = 0.829: σt_w = 5.527, d̄ = 0.00453, v = 0.219; 0.6/0.829 = 0.724 s; e^(0.829×2.35) = 7.02; 6.908/0.829 = 8.333 s;
20 × 16/9 = 35.56; 958/t₀ = 2999, 95.8/t₀ = 299.9, 6.67/t₀ = 20.88; ch. 7 §7.7 θ̇ = (−5.1686, 19.843), (12/7)(3.03 − 6.045)
= −5.1686, K = 32.153 = 7.792 + 24.36; ch. 7 §7.6 identities p₁ = (A − C²/B)θ̇₁ and T = ½(A − C²/B)θ̇₁² at p₂ = 0;
ch. 8 §8.9 as in item 40. Proposed new lines for `check_part2.py` (not my file to edit): tags 5.ex (these ch. 5 numbers),
7.ex (§7.7), 7.free (the two identities), 8.9N (N_sh).

Check scripts: `python3 check_part2.py` → **0 failures**; `python3 part1_checks.py` → 0 failures (unchanged values).

## For the lead editor

- 00-reading-guide.md: add to the vocabulary "bend = the angle Δ; fold = a motion that changes it; folded = Δ = π; fold
  through = Δ passes π" (matches notation.md §7 and chapters 8–20); fix rows at :80 (item 8), :123 (item 10), :145 (item 11),
  add P and N_sh rows (item 12), and give p₁ its unit at :77 (item 7).
- 00-reading-guide.md:53–55 promise ("worked example checked two ways" in every chapter) is now true for ch. 5 (§5.8) and
  ch. 7 (§7.7); ch. 6 (§6.5) and ch. 8 (§8.10) already had one.
- check_part2.py: add the four check groups listed above; ch. 6's streak/pupil counts could join `recount_shares.py` (two
  extra prints) so Data note 2 of ch. 6 has a stored output instead of "no new script kept".
