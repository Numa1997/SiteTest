# Fig. 13 · referee report on the lecture note, sections 5 to 8

Date: 1 December 2026. Agent: `referee`. This report is about the lecture note inside
`public/simulations/momentum-spirographs.html` (source `tools/fig13/fig13_note.html`). It is separate from
`notes/fig13/referee.md`, which is an earlier report on a different document and was not touched.

Scope: sections 05 `#n-eye`, 06 `#n-x`, 07 `#n-straight` and 08 `#n-sixty`. Sections 01 to 04 were read only to know which
symbols are already defined. `plan.md` and `check.md` were not read.

## How the note was read

The built page was served from `public/` and opened in headless Chromium (Playwright, 1280 × 900). Each of the four fold
cards was opened and photographed from top to bottom (14 screenshots), and Figure 8.1 once more on its own. KaTeX rendered
everything: 0 error nodes, no raw `\(` or `\[` left, no equation wider than its box at 1280 px or at 390 px. Every number
and formula in the four sections was then recomputed by hand. The two readers are a school student who is good at
mathematics (S) and a physics graduate (G).

The measured shares in the two tables could not be re-measured here (that needs the map data). They were checked for
consistency only: the six shares of the section 5 table add to 100.00 %, each agrees with the area of its ellipse ring to
0.02 percentage points, the four shares of the section 6 table add to the 80.91 % of the last row of the section 5 table,
and their weighted chaotic share gives the 2.3 % of that row. The cell counts 60 + 38 + 2 were recounted from (9) and are
right. The quotation from Rafat, Wheatland and Bedding was checked only against the arXiv page of the paper, which
confirms that its section III B treats g = 0, the missing torque and the conserved angular momentum; the paper's full text
was not read here.

## Errors (things that are wrong, not just unclear)

**E1 · equation (33), section 8: the inequality for general rods points the wrong way.** The note prints
"for any rods: cos²ψ > I_f / I_s". The condition (32) is X² + Y² > (I_s/I_f) X². Dividing by X² + Y² gives
1 > (I_s/I_f) cos²ψ, so the elbow folds through when **cos²ψ < I_f / I_s**. The equal-rod case in the same line (ψ > 60°,
so cos²ψ < 1/4) and the later "arccos √(I_f/I_s)" are right; only the sign in the general statement is wrong.

**E2 · the definition of ψ, section 8, breaks on half the sheet and contradicts the next paragraph.** The note defines
"tan ψ = |Y|/X". For strikes with X < 0 (negative angular momentum, the left half of the straightened map) this gives a
negative tangent, and "ψ > 60°" no longer means what is intended. It should be |Y|/|X|. Two paragraphs later the note says
the lines lie "at +60.000° and at −60.000°", which uses a signed angle and so contradicts the |Y| in the definition. One
definition is needed, used both times. The same paragraph speaks of "the two rays at ±60°"; on the sheet they are two full
lines, that is four rays (±60° and ±120°).

**E3 · "both rods must be pushed", section 7 before (11).** The note says that to keep the upper rod still "both rods must
be pushed, in the proportion" p₁ = (3/2) p₂. By the note's own rule in section 2, one sideways blow on the lower rod at the
distance r below the elbow gives (p₁, p₂) = (Ĵ l, Ĵ r), which has p₁/p₂ = 3/2 when r = 2l/3. So a single blow on the
lower rod, two thirds of the way down it, leaves the upper rod still. Both *momenta* must be non-zero; both *rods* need not
be pushed. This is also a missed everyday picture: it is the sweet spot of a bat, the place where a hit gives no jolt to
the hands.

**E4 · "a push on one rod drives the other backwards, (10)", key result "the lean" (and the same wording in the
abstract).** Equation (10) is about a twist (a couple) on the lower rod, not a push. For a push the sentence is false in
general: a single blow on the lower rod above r = 2l/3 sets the upper rod moving *forwards* (θ̇₁ ∝ B p₁ − C p₂ =
Ĵ(l/3 − r/2) > 0). The correct statement is the one made under (14): "each twist drives the other rod backwards". The lead
of section 7 (the child on the shoulders) has the same weakness: it describes a shove, which is a push, as the picture for
what the note then proves only for a twist.

**E5 · rendering: the fold band of section 7 says "24 equations"; the section has 19, numbered (10) to (28).** The band
counts every `\[` in the section's HTML, and five row spacers `\\[2pt]` / `\\[3pt]` inside the matrices of (12), (17),
(21), (22) and (24) are counted as equations. The other three bands are right (1, 2 and 5).

**E6 · rendering: Example 8.1 shows "at ψ = 65°" followed by a line break and then ", the strike (2.055, 4.118)".** The
comma starts a line on its own at 1280 px.

**E7 · Example 5.1: the printed arithmetic does not give the printed result.** With the printed 3.56 the sum is 6.27 J,
not 6.26 J; 6.26 comes from the unrounded 3.5556. The same holds for nothing else in the four sections; all other worked
numbers reproduce as printed.

## Section 05 · The eye: pupil and iris

Verdict against STANDARD.md: **needs work, moderate.** The numbers are right and the table carries the argument, but the
section starts without an everyday picture, the one formula is not derived, and the central claim rests on the measurement
alone.

1. **No everyday picture.** The lead is "The eye is drawn by energy. Press *Energy limits* …". The owner asks for everyday
   experience first. The picture is at hand and missing: a child on a swing who wants to go over the bar must be pushed
   hard enough to be carried up to the top, and a push that is just enough leaves the swing hanging at the top, undecided.
   That one picture would prepare (7), the iris and the separatrix of section 6.
2. **The button is not called what the note calls it.** The note says "Press *Energy limits*". The button on the page
   reads "Energy"; "Energy limits" is only its hidden label and tooltip. A reader looks for a button that is not there.
3. **Equation (7) is stated, not derived.** "From (2), with the pendulum hanging at V = −(U₁ + U₂)" skips the whole
   argument: the total energy K + V stays constant because there is no friction; the kinetic energy T cannot be negative;
   so the pendulum can only reach a position whose V is at most K − (U₁ + U₂); then V is evaluated for the three
   positions (for "lower rod up, upper rod down" V = −U₁ + U₂, a rise of 2U₂). S cannot fill this in. It is also not
   said why "lower rod up, upper rod down" is the cheapest way to get the lower rod over, nor that the three conditions
   are necessary and not sufficient.
4. **"Over the top" is never defined.** In this section it means a rod pointing straight up (θ = π). In section 6
   "folding through" means the bend Δ passing π. These are different events and the note never says so; a reader takes
   them for the same thing.
5. **"(The first threshold is Heyl's energy argument for a flip; …)"** names a person the reader has not met. No
   reference mark, no link, no word on who Heyl is; the source appears only in section 13.
6. **Unsupported claim:** "as long as both rods only rock about the bottom, the motion stays close to two coupled swings,
   and the twins stay together". At 9 J the lower rod can swing almost to the top, far from the small swings for which
   "two coupled swings" is true. What supports the sentence is the measured 0.0 %, and the text should say that the
   statement is an observation on this map, not a theorem.
7. **"semi-axes 5.49 and 1.57 kg·m²/s, tilted by 22.5°"** arrive with no working. They come from eigenvalues that
   section 2 only quotes and section 7 derives. A pointer ("worked out in section 7") is missing here; it stands only in
   section 7, pointing backwards.
8. **"for its size"**: the size of a strike, √(p₁² + p₂²), is used but never defined.
9. **Example 5.1, "Pin one: its tip only rocks below the pin."** The word "pin" is used twice in one sentence with two
   meanings: to pin a cell (a function of the page that the note has not explained) and the pin the pendulum hangs from.
   Both readers stumble.
10. **The iris has two different extents.** The key result says "Between 9.8 and 39.2 J (the iris)", the text above says
    "The iris does not stop at the 39.2 J ellipse". One definition is needed.
11. **"near-miss" in the text, "near miss" in the key result.** One spelling.
12. Table, row 5, "2 to 5 times the 39.2 J" is a label about numbers, in a column headed "What it allows". The other
    rows say what the pendulum can do.

What is good and should stay: the table, the sentence on why the pupil is long along 22.5°, Example 5.1's contrast of
(3.56, 2) with (3.56, −2).

## Section 06 · The two streaks

Verdict: **needs work, moderate.** The air-hockey table is the best physical picture of the four sections and the
honest paragraph on where the table is a fair stand-in is exactly what the standard asks. But the central inequality (8)
is reached in jumps, three claims have no support, and the reader is never told which side of the lines is which.

1. **Lead.** "Chaos should be gone." At this point nothing has been said that makes the reader expect that; the reason
   (two conserved quantities) comes two paragraphs later. Together with "Yet two bright streaks … like lashes" it reads
   as a hook, which the standard rules out. The lead also has no everyday picture; the table comes in the next paragraph.
2. **The table cannot be built as described.** Two rods lying on one table cannot "fold through each other"; they collide
   at the fold. The picture needs one clause: the lower rod rides above the upper one, on its own layer. The same holds for
   the hanging pendulum. Without it S pictures a collision exactly at the moment the section is about.
3. **"the total angular momentum L = p₁ + p₂"** is asserted. Nothing shows that p₁ + p₂ is the angular momentum about the
   pin. A one-line check would do: let the pendulum turn as a straight stick at the rate ω; then p₁ + p₂ = (A + C)ω +
   (B + C)ω = I_s ω. The same gap returns under (19).
4. **"the torque of gravity about the pin"** for −U₁ sin θ₁ − U₂ sin θ₂ is also asserted. One sentence on why
   (weight of each rod times the sideways distance of its centre from the pin) is missing.
5. **Unsupported claim:** "With the energy K that makes two conserved quantities for two angles, and a pendulum with that
   many conserved quantities moves regularly for every strike." This is the theorem the whole section stands on, given in
   one subordinate clause without a reason or a source. S has no way to see why; G wants the name (integrability) and a
   reference. The reason is in fact given in section 8 (the motion reduces to one angle in a valley) and should be
   pointed to here.
6. **Symbols for the energy.** The conserved energy on the table is called K here, E in section 8 and T in (29) to (31).
   K was defined as the energy the strike supplies. One sentence ("on the table the energy stays what the strike gave,
   so E = K") appears only in section 8.
7. **"(a lobe)"** is used as a term without being defined; "a ring" likewise. **"the tip passing through the pin"** is
   true only because the two rods are equally long; not said.
8. **"It behaves like a pendulum of its own"** is asserted three paragraphs before any argument and one section before
   the derivation. Flag it as a preview.
9. **Forward reference with an unexplained number.** "the strike of Example 7.1 picks up less than 4.3 × 10⁻⁵ kg m²/s of
   angular momentum from gravity, against the 7.06 kg m²/s the hammer gives it." Example 7.1 comes a section later, so the
   reader does not know the strike; and the 4.3 × 10⁻⁵ comes with no working. I could not reproduce it from a simple
   estimate (a torque that grows from zero to |U₁θ₁| + |U₂θ₂| = 0.17 N m in 1 ms gives between 3 and 9 × 10⁻⁵ depending
   on how the blow is spread). Show the line of arithmetic or drop the figure; the argument "sin θ₁ = sin θ₂ = 0" is enough
   by itself.
10. **"the stick"** appears for the first time ("the stick must pass the folded position") without having been
    introduced; "straight stick" is explained only in section 7.
11. **I_f.** "(set θ₂ = θ₁ + π in (2) …)" is half the step. One must also let both rods turn at the same rate ω; then
    T = ½(A + B − 2C)ω². And "Spinning there with the angular momentum L costs L²/2I_f" uses T = L²/2I without the two
    lines behind it (T = ½Iω², L = Iω).
12. **Equation (8), the logic.** Why can the pendulum not pass the fold with less than L²/2I_f? Because at the fold its
    energy is L²/2I_f plus the energy of bending, which cannot be negative. The note admits the gap ("the skater's
    picture") and repairs it in section 8, which is fair, but then (8) should be called a preview where it stands, not
    twelve lines later.
13. **Equation (8), the algebra, is skipped.** From K > (p₁ + p₂)²/2I_f to 3p₁² − 114p₁p₂ + 75p₂² > 0 nothing is shown.
    The steps are: put in (4) and I_f = 2/3, multiply by 28, collect. Likewise (9): divide by p₂², solve
    r² − 38r + 25 = 0 for r = p₁/p₂. The standard says every algebraic step.
14. **Which side is which is never said.** "on the side where (8) holds" leaves the reader to work out that the rings lie
    in the two narrow wedges between the lines (p₁ and p₂ of the same sign, 0.67 < p₁/p₂ < 37.3) and the lobes everywhere
    else. This is the single most useful sentence the section lacks. A statement of what the lines mean for real blows is
    also missing: the line at 1.5° is almost the p₁ axis, a blow on the upper rod alone; the line at 56.2° has p₂ > p₁,
    which no single hammer blow can give.
15. **Overclaim:** "The lines also sort the cells: … lobes through the pin (60 of the hundred cells) … rings (38 cells)".
    The count is right as a count of (8), but the sorting is derived for hard strikes on the table. Some of the 60 are
    iris cells; Example 5.1 has just called (3.56, −2) chaotic. Say "by (8)" or restrict to the hard strikes.
16. **Unsupported claim:** "This is the general rule for a regular system that is slightly disturbed: chaos appears first
    in a thin layer around its separatrices." A general rule needs a source; section 13 has none for it.
17. **"beyond 0.1 rad none"** (key result) and "regular without exception" rest on a rounded "0.0 %". Give the count
    (0 of how many strikes) or say "0.0 %".
18. **No figure.** The folded and the straight pendulum, side by side with their moments of inertia, is the picture of
    this section, and the note has none. (The page has drawings of this kind in its story part above; the note does not
    point to them.)
19. The skater appears here and again, at full length, as the lead of section 8, and the separatrix paragraph is repeated
    almost word for word in the last paragraph of section 8.

## Section 07 · Why the eye leans, and how to read it straight

Verdict: **needs work, substantial.** The mathematics is correct throughout (every number of (10) to (28) and of
Example 7.1 was recomputed and agrees; Q D S = 𝒯 was multiplied out). The trouble is the reader. The section is 8 570 px
long, has 19 equations and no figure, uses matrix algebra from its second paragraph without a star, re-uses four symbols,
and breaks several equations in the wrong place.

**Level and the star**

1. **The star does not mark what is hard.** The unstarred first half uses the transpose, the inverse of a matrix,
   eigenvalues, eigenvectors and an inner product. None of these is defined, and S has met none of them. The inverse of a
   2 × 2 matrix is used silently in (10). All of the first half can be said without matrices, since (3) with cos Δ = 1
   already gives the two angular speeds; the note even says so, then uses the matrix anyway.
2. **Where the star ends is not marked.** The ★ sits at the end of an introductory paragraph. "Without the star:" eleven
   paragraphs later is the only sign that it has ended. After that the unstarred text is heavier than the starred text:
   det W, W^⊤, "R^⊤R = G", "Q𝒯 for every rotation Q", "Q = 𝒯(DS)⁻¹ … its determinant is +1". The rule in STANDARD.md
   (a school student can skip the starred parts and never lose the thread) is not met in this section.
3. **"eigenvalues" and "tan 2β = 2G₁₂/(G₁₁ − G₂₂)"** are bare formulas. The second is exactly the "it can be shown" the
   standard forbids: no line says where it comes from (turn the axes by β, write out the cross term, set it to zero).
   "Along an eigenvector of G the ellipse reaches out to √(K/λ)" is likewise asserted.

**Symbols**

4. **a has two meanings.** Section 2 defines a_i as the distance of a rod's centre of mass below its upper pin and uses
   a = l/2. Equation (15) introduces "a number a to be chosen", which turns out to be −5/16. Later in the same section the
   propeller paragraph uses a₂ = 0 in the first meaning again. STANDARD.md: one symbol, one meaning.
5. **Three T's.** T is the kinetic energy, 𝒯 the straightening map, ⊤ the transpose. "K = T on the sheet" stands a few
   lines from "a linear map 𝒯 of the strike". In print the three differ; read aloud or by a tired reader they do not.
6. **Q has two meanings**: any rotation in "Why this 𝒯", one particular rotation in (24). **I** is the moment of inertia
   of one rod about its centre in section 2 and then I_s, I_f, I(Δ) and (section 8) a bare I for I(Δ).
7. **M₀**: the subscript 0 (the hanging position) is not explained. **"momentum map"** is used as if it were a known term;
   S does not know it and G knows it as something else (the moment map of a symmetry). **"unit twist"**, **"twist"**,
   **"push"**, **"strike"**, **"blow"**: five words for what goes into (p₁, p₂), not kept apart (see E3 and E4).
8. S and D are named in the sentence before (24) defines them.

**Steps and claims**

9. **(15), "Written the other way round".** The step from "φ is a weighted mean of θ₁ and θ₂" to θ₁ = φ + aΔ is skipped
   (φ = θ₁ + wΔ with w the weight of θ₂, so a = −w).
10. **"The paper draws the two momentum axes at 90°; by energy they stand at 138.6° … That mismatch between the paper
    and the pendulum is the lean."** The note never shows how 138.6° leads to 22.5°, and it does not by itself (the lean
    also depends on G₁₁ ≠ G₂₂). "The lean" is now three different things in one section: the joint ("that joint is why
    the eye leans"), the 22.5° ("This is the lean of the eye") and the 138.6° mismatch. "more than half opposed" is not a
    measure. The step "Energy gives every strike a length … and so it also gives an angle" hides the definition of the
    angle (cos α = ⟨p, q⟩ / (|p| |q|)).
11. **22.5° and 24.4° are never set against each other.** Section 5 says the long axis of the ellipses lies at 22.5°;
    this section says the pure spin lies at 24.4°. They are two degrees apart, and every reader will ask whether the long
    axis *is* the spin direction. It is not, and the note should say in one sentence why (the 22.5° depends on drawing
    p₁ and p₂ at right angles and to the same scale; the 24.4° is a motion of the pendulum).
12. **"φ is the direction of the pendulum as a whole"** and **"the total angular momentum L about the pin"** (under (19))
    are asserted; see section 6, point 3.
13. **"its determinant is +1: it is a rotation"** is not shown (det 𝒯 = 3/√7 and det D = 3/√7, det S = 1). "turn by
    −62.11°": the sign convention is not given.
14. **"which is one way to animate it and no more"** refers to an animation on the page that the note never names. A
    reader of the note does not know what is animated.
15. **Overclaim:** "Among all the straightening maps, 𝒯 is the one whose axes are motions of the real pendulum." Every
    direction on the sheet is a motion of the real pendulum, and (25) has just shown that the sheared axis is one too
    (the upper rod's own angular speed). What singles 𝒯 out is that one axis is the quantity the table conserves and the
    other the bend; say that.
16. **(26), "Struck there, the pendulum swings off as one straight stick."** True for the first instant on the hook and
    for ever on the table. On the hook gravity bends it afterwards. Not said.
17. **Unsupported:** "its map is upright and dark everywhere" for the propeller pendulum. No such map is shown or
    measured, and near the strike that just carries the upper rod to the top (K = 2U₁) twins of a plain pendulum also
    part quickly. "Dark except on that one curve" is what the argument gives.
18. **Units.** 𝒯⁻¹ and det 𝒯 in (22), λ± in (12), and the factors 0.630 in (26) and 2.62 in (27) are printed without
    units, while (21) and the matrix G carry theirs.
19. **Example 7.1 is called "the iris strike"**, as if the reader knew it. It is the strike of the page's story part; in
    the note it is new (apart from the forward reference in section 6).

**Form**

20. **Question-and-answer format:** "**Does the pendulum change?** No." The owner and STANDARD.md both rule this out.
21. **Prose the standard rules out.** "𝒯 of (21) is not a trick done to the picture. It is the momentum map …" (twice: in
    "Without the star" in other words, and in the key result) is the "It is not X. It is Y." pattern. "The mathematics
    leaves one angle free; physics fixes it." and "There is a sharper way to say the same thing." are slogans where a
    plain sentence would do.
22. **No figure in the longest section.** At least three are needed by the standard ("with pictures") and by the owner:
    the pendulum with θ₁, θ₂, φ and Δ marked; the sheet with one energy ellipse, its long axis, the spin axis and the fold
    axis; the hammer at 1.45 m and the motor at the elbow. The page's story part above has drawings of the first two, and
    the note neither shows nor cites them.
23. **Equations that break in the wrong place at the note's width (760 px).** (19): the value of p_Δ starts a new line
    with "=" directly under p_φ, so it reads as a second value of p_φ. (20): "= √(μ/2)(θ̇₂ − θ̇₁)" starts a new line under
    K and reads as a value of K. (12): "= 3.961, 0.3246" is separated from λ±. (18): "= 7/96 kg m²" is separated from μ.
    (26): the line breaks inside the bracket, "(that is l₁ + r = 16/11 l" / "= 1.45 m below the pin)". (15), (17), (21),
    (22), (24) push their last matrix to a second line. Each of these displays holds two or three statements; one
    statement per display would cure all of them.
24. **A sentence on what the formula means for the pendulum** follows every display except (12) (followed by more
    mathematics; the meaning comes after (13)) and (16) (followed by the next step). Both are acceptable.

What is good and should stay: the tie paragraph with (10) and the elbow and tip speeds; the check of I_s against a uniform
stick; Example 7.1; the striking machine with two strikers; the propeller pendulum as the machine without a tie.

## Section 08 · The streaks at 60° from pure spin ★

Verdict: **close; needs the error E1 and E2 fixed and five small repairs.** This is the best of the four sections: an
everyday lead, a derivation in which every line follows from the one before, a figure drawn from the formula, a check of
I_f by a second route, and a worked example whose numbers all reproduce. Figure 8.1 renders cleanly.

1. E1 and E2 above.
2. **The same symbol ∂T/∂θ̇₁ now gives a different quantity.** Section 2 defines p₁ = ∂T/∂θ̇₁. Equation (30) writes
   L = ∂T/∂θ̇₁ = p₁ + p₂. Both are right, because the derivative in (30) holds Δ̇ fixed and the one in section 2 holds θ̇₂
   fixed. The note says "in this description", which G will understand and S will not. One sentence is needed.
3. **Why θ₁ and Δ, when section 7 has just built φ and Δ?** The reader expects φ. The reason (φ separates the energy only
   at the hanging position; away from it the cross term returns) is not given.
4. **"With no potential energy on the table"** and, two sentences later, **"a potential L²/2I(Δ)"**. The second is a
   potential only in effect; the valley picture that follows makes this clear, but the word needs "acts as".
5. **"A folded stick is four times easier to turn, so turning it with the same angular momentum costs four times the
   energy."** To S this sounds like a contradiction: easier, so dearer. The missing link is the speed: with the same L a
   stick of a quarter the inertia turns four times as fast (ω = L/I), and the energy ½Lω is four times as large.
6. **(29), "and collecting terms"**: the line before collecting is not shown. **(30)** is the one display in this section
   with no sentence on what it means for the pendulum (the angular momentum has a part from turning and a part from
   bending).
7. **The star.** The whole section is starred in its title, yet it contains "Without the star:" in the middle. It is not
   clear whether Example 8.1 and the last paragraph belong to the starred part.
8. **"computed exactly, the line … lies at +60.000°"**: the two lines are the same condition written twice ((8) and
   (33)), so they agree identically; "computed exactly" with three decimals suggests a numerical coincidence.
9. **Last paragraph.** "gravity changes L a little during every turn" leaves out that gravity also changes the kinetic
   energy, by up to 39.2 J; both move the pendulum across the border. "Far from 60° that changes nothing" should be
   "nothing of this kind". "The strike of Example 7.1, for instance" introduces a strike that is *not* an instance of what
   was just said; "for instance" misleads. G will also ask whether the bright layer gets thinner as the strike gets
   harder; the note measures one width (the table in section 6, all strikes above 196 J together) and does not say.
10. Figure 8.1 draws the 55° and the 65° strike but not the border itself, the level 4 at which the elbow just reaches
    the fold. A third dashed line would show the separatrix.
11. Duplication with section 6: the skater and the separatrix paragraph (see section 6, point 19).

## The owner's requirements, section by section

| Requirement | 05 | 06 | 07 | 08 |
|---|---|---|---|---|
| Everyday experience first | no (opens with a button) | second paragraph (air-hockey table) | yes (child on shoulders, but see E4) | yes (skater) |
| Then the model, then the mathematics | yes | yes | yes | yes |
| No step skipped | (7) not derived | (8), (9), I_f skipped | tan 2β, inverse matrix, (15), det Q | nearly; (29) |
| A sentence on the meaning after each formula | yes | yes | yes, bar (12), (16) | yes, bar (30) |
| No question-and-answer format | yes | yes | no: "Does the pendulum change? No." | yes |
| SI units | yes | yes | some numbers without units | yes |
| Plain words, no AI-sounding prose | mostly | lead is a hook | three slogans, "not a trick … It is" | yes |
| Pictures | none | none | none | one, good |

## Summary

The five most important places a reader gets lost:

1. **Section 8, (33) and the definition of ψ (E1, E2).** The general condition is printed with the inequality reversed,
   and tan ψ = |Y|/X fails for the half of the sheet with X < 0 and contradicts the "+60°, −60°" two paragraphs on.
2. **Section 7, level and symbols.** Matrices, inverses, eigenvalues and an inner product come unstarred and undefined;
   the star ends without a mark and the heaviest algebra follows it; a, T, Q and I each carry two or three meanings.
   The school student is lost from the second paragraph; the graduate is slowed by the symbols.
3. **Section 6, equation (8) and the lines (9).** The inequality is reached without the reason why less energy cannot
   pass the fold, without the algebra to 3p₁² − 114p₁p₂ + 75p₂² and to (9), and without ever saying which side of the lines
   holds the rings and which the lobes. The claims "two conserved quantities, so regular" and "chaos appears first around
   separatrices" stand without reason or source.
4. **Section 7, push, twist and the lean (E3, E4, point 10).** "A push on one rod drives the other backwards" is false for
   a push on the lower rod above two thirds of its length; "both rods must be pushed" overlooks the single blow at 2l/3;
   and "the lean" names three different things, with the 138.6° never tied to the 22.5°, nor the 22.5° set against the
   24.4° of pure spin.
5. **Section 5, equation (7), and the missing pictures.** The three thresholds are stated with "From (2)" and no energy
   argument; "over the top" (a rod pointing up) is never told apart from "folding through" (the elbow passing π).
   Sections 5, 6 and 7 have no figure in the note, and several displays of section 7 break so that a value lands under
   the wrong symbol ((19), (20)).

Verdict per section, against notes/STANDARD.md:

- **05 The eye: pupil and iris: needs work, moderate.** Correct; lacks the everyday picture, the derivation of (7) and
  a definition of "over the top".
- **06 The two streaks: needs work, moderate.** Good physical picture and honest limits; (8) and (9) skip their steps,
  three claims are unsupported, no figure.
- **07 Why the eye leans: needs work, substantial.** Mathematically correct; fails the standard on "one symbol one
  meaning", on the star rule, on pictures, on question-and-answer format and on two physical statements (E3, E4).
- **08 The streaks at 60°: close.** Fix the reversed inequality and the definition of ψ, then five small repairs.
