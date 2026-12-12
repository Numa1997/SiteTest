# P2 cold read: chapters 00, 05, 06, 07, 08

Reader: physics bachelor, no knowledge of the project. Only the five chapter files were read. All algebra was redone in
SymPy: `p2check.py` and `p2check2.py` in this folder. The numbers below come from those scripts.

## Findings

1. **00-reading-guide.md:20-22**, cat 1, **MAJOR**. The abstract says "no twins part on this short map" and "64 % part".
   Table 0.4 defines *parted* as "the gap reached 0.1 within the watch". The 63.8 % (Table 6.1) is a different test:
   chaotic by the glow, v > 0.5, which means the mean gap d̄ > 0.032. §5.7 shows the two tests agree only roughly, and
   only for a pure exponential gap. So the first paragraph a reader sees uses a word the chapter defines in another sense.
   The Data note (line 237, "none of them parts") repeats it.
   Fix: "In its dark pupil, strikes below 9.8 J, too weak to throw the lower rod over the top, none is chaotic by the glow
   on this short map. Between 29.4 and 39.2 J, where a rod can flip while gravity still decides which way, 64 % are."

2. **00-reading-guide.md:21**, cat 5, MINOR. The sentence "In its dark pupil, strikes below 9.8 J, …, no twins part" has
   no grammatical subject. Item 1's fix also fixes this.

3. **00-reading-guide.md:83 with 08-spin-and-fold.md:23, 47-48, 132, and the table rows at 00:167, 169, 171-173**, cat 1,
   **MAJOR**. *Fold* has two meanings:
   - In chapter 8 it is any bending motion of the elbow. The pattern **n**_b "changes the bend: a fold", and Y² is "the
     fold energy".
   - In chapter 0 it is the folded-back pose Δ = π: I_f is the "inertia folded back on itself", and the abstract's elbow
     "just fails to fold through".

   Bend motion also has two names: the table calls **n**_b the "bend direction", I_b the "inertia of the bend" and p_Δ
   the "bend momentum", but Y is the "fold coordinate". This breaks the guide's own rule "one word, one sense". It will
   hurt in chapter 9, where both meanings are used together.
   Fix: use one word for the motion, for example "bend" everywhere (bend energy Y², bend coordinate Y, "spin and bend").
   Keep *fold* only for the pose Δ = π and for "fold through". Or do the reverse, but choose one.

4. **00-reading-guide.md:39, 59, and every "(Fact: page sec. N)" in chapters 5-8**, cat 5, MINOR. "The page" is never
   defined for the reader. The guide says a Fact "names where it can be checked", but nothing says which web page, or that
   its sections are numbered.
   Fix, add to §0.3: "*page sec. N* is section N of the Fig. 13 page on phyeinusul.com."

5. **00-reading-guide.md:53-55**, cat 4, MINOR. The guide promises every chapter "a worked example checked two ways" and
   "one sentence on why the result holds". Chapter 5 has no worked example section. In chapter 7 the worked example is a
   single line in Checks (§7.7, "Two routes to one energy").
   Fix: soften to "most chapters", or add a worked example to chapter 5. The slope-0.829 strike of §5.5-5.6 is a natural
   one.

6. **00-reading-guide.md:58-60**, cat 6, MINOR. "Unmarked text is derived on the page" is false for several unmarked
   claims in chapter 6 (items 24, 25 and 27). Either mark those claims or change this rule.

7. **00-reading-guide.md:77**, cat 5, MINOR. "|p₁| ≤ 35.56, |p₂| ≤ 20 kg m²/s" gives a unit for p₂ only. The same happens
   in 05:77. Neither chapter says why 35.56.
   Fix: "|p₁| ≤ 35.56 kg m²/s, |p₂| ≤ 20 kg m²/s".

8. **00-reading-guide.md:80**, cat 1, MINOR. "Chaotic (by the glow) | bright on the 6.67 s glow map" does not give the
   threshold.
   Fix: "glow value v > 0.5 on the 6.67 s glow map (mean capped gap above 0.032); a statement about the map, not about
   the pendulum".

9. **00-reading-guide.md:82 against 06-pupil-and-iris.md:114, 121**, cat 1, MINOR. The iris is defined as the energy
   band 9.8-39.2 J (00:82, 06:114). In 06:24-26 it is "a bright ring", and 06:121 says "The ring does not stop at
   39.2 J". The 39.2-78.4 J band is 32 % chaotic and visibly bright. So the word means both an energy band and the
   bright region.
   Fix, at 06:121: "The bright region does not stop at the iris's outer edge, 39.2 J."

10. **00-reading-guide.md:123**, cat 1, MINOR. R = (θ, p, t) → (−θ, p, −t) is called "time reversal". Plain time
    reversal is (θ, p, t) → (θ, −p, −t). R is time reversal combined with the mirror p → −p, θ → −θ of (1.19).
    Fix: "R | mirror-time reversal: the mirror (1.19) followed by time reversal, (θ, p, t) → (−θ, p, −t); …".

11. **00-reading-guide.md:145**, cat 1, MINOR. The units of d(t) are "mixed (see note 4.1)", but the units discussion is
    §5.2, "A word on units". Point to §5.2.

12. **00-reading-guide.md (symbol table) with 08-spin-and-fold.md:48**, cat 1, MINOR. Chapter 8 introduces P, the
    change-of-angles matrix, but P is not in the chapter 0 table. It also sits close to 𝒫 (the return map) and to the
    subscript in **r**_P (a struck point).
    Fix: add the row "P | matrix (**n**_s **n**_b) of the change of angles, det P = 1 | 1 | 8".

13. **05-twins.md:21**, cat 4, MINOR. "0.1 mm …, less than the thickness of a hair". A human hair is about 0.02-0.18 mm
    thick, typically 0.07 mm, so 0.1 mm is *about* one hair.
    Fix: "about the thickness of a hair".

14. **05-twins.md:48-49 (with 171-174)**, cat 4, MINOR. "Section 5.5 shows why this barely matters … the parting time
    moves by a small, known amount." The parting-time part is in §5.6, not §5.5. There it is up to 2.3 s for a factor-10
    change of units at σ = 1/s, which is a third of a 6.67 s watch, not "small".
    Fix: "Sections 5.5 and 5.6 show that the exponent σ does not depend on the units at all, and that the parting time
    moves by at most |ln c|/σ, a known amount."

15. **05-twins.md:63**, cat 1, MINOR. In (5.2), δψ, ∂Ω/∂J and δJ look like scalars. They are a 2-vector, a 2 × 2 matrix
    (the twist) and a 2-vector. The text also never says why a linear drift of the torus angles ψ gives a linear gap d in
    (θ, p).
    Fix: write δ**ψ**(t) = δ**ψ**(0) + (∂**Ω**/∂**J**) δ**J** t, and add: "Since θ and p are smooth, bounded functions of
    the angles on the torus, the gap d grows at most in proportion to t."

16. **05-twins.md:65**, cat 2, MINOR. "A time of order 1000/(growth rate)": the growth rate is never defined.
    Fix: "If d(t) ≈ d₀(1 + t/t_g), a thousandfold growth needs t ≈ 1000 t_g."

17. **05-twins.md:66-68**, cat 3, MINOR.
    - The text says "the largest gap" without saying which. It presumably means the largest d(t) over the watch.
    - "Even slower than (5.2)" cannot be judged from the text, because no growth time is given. The evidence, a log-log
      slope of about 0.35 (a straight line in time would give 1), appears only in Data note 3.

    Fix: "the largest value of d(t) over the watch grew only seventeenfold … On a log-log plot d(t) rises with slope about
    0.35, less than the slope 1 of (5.2), because …"

18. **05-twins.md:86-88**, cat 2, MINOR. "v = 1 when d̄ → 1: they ended as far apart as two unrelated pendulums" misreads
    the formula. d̄ is a time mean that starts at 10⁻⁴, so d̄ → 1 needs the capped gap to sit at 1 for almost the whole
    watch. That means the twins parted almost at once, not "ended" apart. Twins that only end far apart have v well
    below 1.
    Fix: "It approaches v = 1 only when the capped gap sits at 1 for nearly the whole watch, i.e. the twins parted almost
    at once; twins that part late in the watch get a middling v."

19. **05-twins.md:119-130 (5.6)**, cat 2, **MAJOR**. The directions **u**_k and stretches s_k are those of Φᵀ(t)Φ(t), so
    they change with t, and so do the c_k. The argument then treats c₁ as fixed: "(1/t) ln|c₁| tends to 0". That step
    fails if c₁(t) could shrink exponentially. It is closed only by the fact that the **u**_k(t) settle to fixed directions
    as t → ∞ (Oseledets). A careful reader will stop here.
    Fix, insert after "the four stretches of a small ball of starting states after time t": "The directions **u**_k
    depend on t, but for long times they settle to fixed directions (Oseledets' theorem; ChaosBook ch. 6), so the c_k
    settle to fixed numbers too." Also add the bound that makes the limit work without the bracket expansion:
    |c₁| s₁ ≤ d/d₀ ≤ s₁.

20. **05-twins.md:146-147**, cat 3, MINOR. "Stick near an island … its growth rate dips towards zero [ChaosBook, §6.2, the
    paragraph after eq. (6.11)]." This is a very specific pointer for a statement about sticky islands in mixed phase
    space. I doubt the Lyapunov chapter's §6.2 makes it at that place. That chapter is about definitions and the
    linearised flow; stickiness is usually treated under intermittency.
    Fix: re-check the location, or cite it as Inference with a general reference on stickiness.

21. **05-twins.md:166-169**, cat 4, **MAJOR**. "The average slope sets the parting time to within a burst or two." The
    chapter's own numbers contradict this:
    - Predicted parting: 6.91/0.829 = 8.34 s. Observed: 5.99 s, 2.35 s earlier.
    - Burst scatter is a factor e^0.6 in the gap, which is 0.6/0.829 = 0.72 s in time. So 2.35 s is more than three burst
      widths.
    - In the gap it is a factor e^(0.829 × 2.35) = 7.0, against the stated burst factor of 1.8.

    `p2check.py` line "5.8" gives 8.335 s, a gap factor of 6.99 and a burst time of 0.724 s. The likely cause is that the
    least-squares line through ln d(t) does not pass through ln d₀ at t = 0 (an early jump or transient). The text
    implicitly assumes d(t) ≈ d₀e^(σt) with the intercept fixed at d₀.
    Fix: "(5.8) predicts 8.3 s; the twins actually part at 5.99 s, 2.3 s early, about three burst widths. Part of the
    difference is that the fitted line does not start at d₀ [give the fitted intercept from the stored run]; (5.8) gives
    the parting time to within a few seconds, not more closely." Mark this Inference until the intercept is read from the
    run.

22. **05-twins.md:176-177**, cat 5/4, MINOR. "Watches are counted in t₀ …" arrives with no reason and does not fit the
    watches in use:
    - The glow watch is 6.67 s = 20.9 t₀.
    - The disc watch is 3900 s = 12 209 t₀.
    - It lists 31.9 s and 319 s, which are not among the t_w of 00:151 (6.67, 95.8, 958, 3900 s).

    Fix: move it to chapter 15 or 20, where those watches are used, or say "the long-watch maps of chapters 15-20 run
    for 300 and 3000 t₀ (95.8 and 958 s)".

23. **05-twins.md:214**, cat 5, MINOR. "clip(ln 0.1/ln 1000) = 0" drops the bounds.
    Fix: "clip(ln 0.1/ln 1000, 0, 1) = clip(−1/3, 0, 1) = 0".

24. **06-pupil-and-iris.md:94-95 (and 104-107)**, cat 3/6, **MAJOR**. "Near the borders between families of tori a
    nonlinear pendulum has thin chaotic layers, and the double pendulum has them below 9.8 J" is stated as unmarked fact
    about *this* pendulum. None of the three bullets establishes it:
    - Rafat et al. treat two plates, a different machine with different thresholds.
    - Cabrera et al. give a chaotic fraction against energy; the abstract alone does not give 9.8 J for equal rods.
    - Parting between 10 and 100 s does not prove chaos. A calm twin with a strong twist reaches d = 0.1 linearly in that
      time (the definition in §5.6 says nothing about how the gap grew).

    Fix: "Inference: the double pendulum very likely has such layers below 9.8 J: [bullets]." Better, add the one measured
    fact that would settle it, for example a finite-time σ > 0 from a sub-9.8 J strike that parts within 100 s, if
    chapter 20 has one.

25. **06-pupil-and-iris.md:114-118**, cat 6, MINOR. The iris mechanism ("near the top a rod is near an unstable balance …
    they part within seconds") is unmarked and not derived. Chapter 0 says unmarked text is derived.
    Fix: prefix "Inference (made exact at high energy in chapter 9):".

26. **06-pupil-and-iris.md:107-110**, cat 6, MINOR. "Going over the top is not the cause of chaos; it is what makes chaos
    fast enough for a 6.67 s watch to see" is a strong general claim. It is in tension with the streaks, which are chaotic
    at high energy because the elbow just fails to fold through, not because of a rod going over against gravity.
    Fix: restrict it to "Below 39.2 J, going over the top …" or mark it Opinion.

27. **06-pupil-and-iris.md:139-140**, cat 6, MINOR. "The last row's 2.3 % lies almost entirely on the two streaks" has no
    marking and no source.
    Fix: "(Fact: page sec. N / Inference from the map, chapter 9)".

28. **06-pupil-and-iris.md:76-77**, cat 4, MINOR. "0.0 %" of about 8 800 pupil strikes (0.954 % of 921 600, measured from
    the ellipse area, see `p2check.py`) allows up to 4 chaotic strikes, so it does not support "**no strike** below 9.8 J
    counts as chaotic".
    Fix: give the actual count, or write "fewer than 1 in 2000 strikes below 9.8 J".

29. **06-pupil-and-iris.md:81-82**, cat 2, MINOR. "The term C sin Δ θ̇₁θ̇₂ is of second order". sin Δ is first order and
    θ̇₁θ̇₂ is second order, so the term is third order. It drops in the linearisation either way.
    Fix: "is of third order (sin Δ times a product of two speeds) and drops".

30. **06-pupil-and-iris.md:36**, cat 1, MINOR. "(1.7) in the form of the symbol sheet" uses *sheet*, which 00:77 reserves
    for the plane of strikes.
    Fix: "(1.7), as in the symbol table of chapter 0".

31. **06-pupil-and-iris.md:59-60**, cat 3, MINOR. Heyl's eq. 12 is, as far as I know, about release from rest (the
    initial-angle fractal), not about a strike. The energy argument carries over, but "the first is Heyl's energy argument"
    overstates it.
    Fix: "the same energy argument Heyl uses for a pendulum released from rest [Heyl, eq. 12]; …". Also confirm eq. 12
    concerns rods and not point masses.

32. **06-pupil-and-iris.md:136-138**, cat 3, MINOR. The chapter cites Cabrera et al. (abstract) for "regular again at
    high energy". Line 102 cites the same abstract only for low-energy behaviour. Check that the abstract really states
    the high-energy return to regularity; if not, mark it as our reading.

33. **06-pupil-and-iris.md:104-105**, cat 5, MINOR. A file path and line number (`tools/fig13/organiser/part5.html`
    line 216) are in running prose. They belong in the Data note.
    Fix: "(Fact: page sec. 54; Data note 4; chapter 20)".

34. **06-pupil-and-iris.md:121**, cat 1, MINOR. See item 9 (the iris as band vs. bright ring).

35. **07-lean.md:142**, cat 5, MINOR. "More than half opposed" is vague for cos η = −0.75, and "the paper" (a sheet of
    paper) can be misread as a cited paper.
    Fix: "On the drawing the two momentum axes are at 90°; by energy they stand at 138.6° (cos η = −3/4), closer to
    opposite than to square, because …".

36. **07-lean.md:168-171**, cat 5, MINOR. "The upper rod moving with an inertia reduced from A by the share the lower rod
    would give back" is hard to picture.
    Concretely: A − C²/B is the upper rod's inertia when the lower rod is left free (p₂ = 0), so that it swings back by
    θ̇₂ = −(C/B)θ̇₁. And p₂²/2B is the energy of the lower rod spinning about a held elbow (θ̇₁ = 0) with the same p₂.
    Fix: say exactly that.

37. **07-lean.md:224-225 and 08-spin-and-fold.md:195, 313-314**, cat 3, MINOR. Two problems with the ChaosBook citation:
    - Citing ChaosBook's *Lyapunov* chapter, §6.1, for "an orthogonal 2 × 2 matrix with det +1 is a rotation" is an odd
      source, and probably not what §6.1 is about.
    - The chapter-8 header promises "its one-line proof", which the text does not give.

    Fix: give the proof. The columns of an orthogonal 2 × 2 matrix are orthonormal, so the first is (cos α, sin α) and
    the second is ±(−sin α, cos α); det = +1 picks the + sign. Drop the citation.

38. **All five files, lines 1-12 (header blocks)**, cat 5, MINOR. The fenced headers hold editorial material that a
    reader must never see: "audit sec. 4", "derivation check §0", "notation.md", "seam repair 12 Dec", "the part's
    report". Strip them before publication, or confirm that they are not rendered.

39. **08-spin-and-fold.md:121**, cat 2, MINOR. "By (8.4) also p_φ = I_s φ̇ and p_Δ = I_b Δ̇" holds only at the hanging
    pose, Δ = 0. p_φ = L holds at every pose, which invites the wrong generalisation. §8.3 says the diagonal form holds
    at Δ = 0 only, but this line does not repeat the condition.
    Fix: "At the hanging pose, by (8.4), also p_φ = I_s φ̇ and p_Δ = I_b Δ̇ (at other bends see chapter 9)."

40. **08-spin-and-fold.md:184-195 (8.9)**, cat 1, **MAJOR**. "diag" is used as the *name of a matrix*: "diag S",
    "(diag S)ᵀ(diag S) = G", "det diag", "Rot = 𝒯(diag S)⁻¹". A bachelor reads "diag S" as "the diagonal of S". Also,
    "Rot" names the unknown matrix before it is shown to be a rotation, while 00:164 defines Rot(·) as a rotation by a
    given angle.
    Fix: name the stretch Σ = diag(√(6/7), √(3/2)) (Σ is free in the table) and write Σ S, (Σ S)ᵀ(Σ S) = G,
    det Σ = √(9/7). Write "𝒯 = Q Σ S with Q = 𝒯(Σ S)⁻¹. **Q is a rotation.** … so Q = Rot(−62.11°)".

41. **08-spin-and-fold.md:188-189**, cat 5, MINOR. The sentence "So 𝒯 = Rot diag S with Rot = 𝒯(diag S)⁻¹, and" ends in
    "and" and runs into a bold heading. Item 40's fix closes it.

42. **08-spin-and-fold.md:166-180**, cat 2, MINOR. The text says "The mathematics leaves one angle free" and "𝒯 is the
    one whose axes are motions of the real pendulum". The freedom also includes reflections, and Rot(90°)𝒯, Rot(180°)𝒯
    and the reflections keep the same two axes (spin and fold swapped or reversed). So 𝒯 is unique only up to these.
    Fix: "… is, up to swapping the axes or reversing their sense, the one whose axes …".

43. **08-spin-and-fold.md:259**, cat 5, MINOR. "A lower rod that spins at the rate it was struck to for ever" is garbled.
    Fix: "the lower rod keeps forever the spin the strike gave it".

44. **08-spin-and-fold.md:282**, cat 5, MINOR. "A hammer at 16/11 of a rod below the pin" is confusing.
    Fix: "A hammer on the lower rod, 16/11 m = 1.45 m below the pin (5/11 of the lower rod below the elbow)".

## Checked and correct (SymPy and numbers, `p2check.py`, `p2check2.py`)

- Equal rods: A = 4/3, B = 1/3, C = 1/2, det M₀ = 7/36, M₀⁻¹ = (36/7)[[1/3, −1/2], [−1/2, 4/3]], U₁ = 14.7 J,
  U₂ = 4.9 J, and K = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂².
- Chapter 5:
  - Numbers: 0.1 mm for 10⁻⁴ rad × 1 m; 1280 × 720 = 921 600; (5.4) d̄ = 0.0316 (316 × d₀); the v = 0 boundary
    (d̄ = 10⁻³, ten times d₀).
  - (5.6) algebra for fixed c_k; the units bound min(1, c)d ≤ d′ ≤ max(1, c)d; e^0.6 = 1.82.
  - (5.8) ln 1000 = 6.908 and 6.91/0.829 = 8.34 s; 2.3 s for a factor 10.
  - t₀ = 0.319438 s and 100/300/1000/3000 t₀ = 31.9/95.8/319/958 s.
  - (5.9)-(5.10): σt_w = 7.813, σ = 1.171 s⁻¹, t* = 5.90 s, d(t_w) = 0.247.
  - Calm gap 631-fold; burst blur 0.6/1.17 = 0.51 s; limit check v = 0; 16 000 × (1/2400) s = 6.67 s.
  - Problems 1-4: 5.76 s and 3.32; 1/3 and 2/3 ↔ 0.01 and 0.1; t = 2.3026 with c₁² + c₂² = 1; 1.151 s.
- Chapter 6:
  - (6.1) thresholds 9.8 / 29.4 / 39.2 J and the scale 1 : 1.73 : 2.
  - Pupil semi-axes 5.495 and 1.573, tilt 22.5°.
  - Normal modes ω = 0.8557 and 2.2952 √(g/l).
  - Table 6.1 shares against the analytic ellipse areas, π E/√det G over a window of 71.12 × 40: 0.954, 1.909, 0.954,
    3.818, 11.453 % (the 196 J ellipse fits inside the window, box ±22.9 × ±11.4).
  - Table 6.1 chaotic shares weighted by area = 5.49 %, which matches the 5.5 % of chapter 5.
  - Worked example: exactly two cells, (±3.556, ±2), in the pupil, at 6.265 J; 42.84 J; ratio 6.84 (≈ 7).
  - Problems: 1 (±3.381, ±1.691); 3 (19.6, 39.2, 58.8 J); 4 (36.576).
- Chapter 7:
  - (7.1) (−18/7, 48/7) rad/s, elbow −2.57 m/s and tip +4.29 m/s; first column (12/7, −18/7).
  - (7.2) p₁ = 3p₂/2 with θ̇₂ = 3 rad/s.
  - (7.3) G = [[6/7, −9/7], [−9/7, 24/7]].
  - (7.4): the off-diagonal entry of Rot(β)ᵀG Rot(β) equals G₁₂cos 2β − ½(G₁₁ − G₂₂)sin 2β, so tan 2β = 1 and β = 22.5°.
  - (7.5) G± = (15 ± 9√2)/7 = 3.9611 and 0.32458; det G = 9/7 = 1/(4 det M₀).
  - The 22.5° direction gives G₋; axis ratio 3.4934.
  - (7.7) cos η = −3/4, η = 138.59°.
  - (7.8) completing the square (symbolic, general A, B, C) and the shear coordinate (7/12)θ̇₁.
  - §7.7 strike (3.03, 4.03) → 32.153 J.
  - Problems: 1 (−0.857 m/s); 2 (3/8, 20.56°); 3 (A = 10/3, B = 1, C = 3/2, β = 26.06°); 4 (3.961).
- Chapter 8:
  - u = −5/16; Pᵀ M₀ P = diag(8/3, 7/96); I_b numerator = (AB − C²)(A + B + 2C) (symbolic); (8.3) weights 11/16 and 5/16.
  - (8.5) p_Δ = (11p₂ − 5p₁)/16.
  - (8.7) 𝒯 entries √3/4 and −5√21/28, 11√21/28 (0.4330, −0.8183, 1.8003); 𝒯ᵀ𝒯 = G exactly (problem 4 entries).
  - (8.8) det 𝒯 = 3/√7 = 1.134, and 𝒯⁻¹ entries.
  - η = 138.59° reproduced from 𝒯's images of the axes.
  - Pure-spin direction 24.44°; G(−1, 1) ⊥ (11, 5).
  - (8.9) Rot = 𝒯(diag S)⁻¹ = [[√14/8, 5√2/8], [−5√2/8, √14/8]], orthogonal, angle −62.114°.
  - §8.10: θ̇ = (−5.169, 19.843); p_Δ = 1.824; X² = 9.346, Y² = 22.807; X = 3.057, Y = 4.776; χ = 57.38°.
  - (8.10): M₀⁻¹(1, 5/11) = (6/11, 6/11), so both rods turn at one rate. Cross-checked independently by impulse balance on
    each rod: r = 5/11 m, and X = 0.6298 Ĵ l₁.
  - (8.11) p_Δ = ℓ̂ and Y = 2.6186 ℓ̂.
  - Problem 3 (u = −2/5, I_s = 5ml², I_b = ml²/5, r/l = 2/3); the "no tie" limits; units of X and Y.
- Chapter 0 table: I_f/I_s = 1/4 → χ_s = 60°, I(Δ), I_b(Δ) and K_min = (3/2)p₂², all consistent with chapters 7-8.

## Verdict

A bachelor reader can get through chapters 7 and 8 without trouble: every equation checks exactly, and the steps are shown.
Chapters 5 and 6 are readable but argue harder than their evidence allows. Their numbers are right; their claims outrun
them (items 21, 24, 19).
Worst single problem: item 21. §5.6 says the slope predicts the parting time "to within a burst or two", but its own
numbers (8.3 s predicted, 5.99 s observed) are three burst widths and a factor 7 in the gap apart.
