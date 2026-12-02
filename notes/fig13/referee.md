# Referee report · Fig. 13 · "The eye of the double pendulum"

Read as it renders: `notes/fig13/derivation/straightening.pdf`, all 15 pages rasterised at 110 dpi (pages 3 and 13 also at
200 dpi for close reading), with the source `straightening.md` open only to quote sentences and to find where a wrong
reference comes from. plan.md and check.md were not read. Two readers are kept apart below: **[S]** the school student who is
good at mathematics, **[G]** the physics graduate. Every equation was re-checked by hand or with SymPy; the numbers in the note
are right except where stated. The standard is `notes/STANDARD.md` (section 4 and the verdicts of 21 October 2026); the
owner's extra demands are: one story driven by seven questions taken 1, 2, 7, 3, 4, 5, 6 with a summary answering 1 to 7;
everyday experience, then model, then mathematics; no step skipped; after each formula one sentence saying what it means for
the pendulum; no question-and-answer format; SI units.

## 0 · Defects of the rendered page (fix before anything else)

These are build faults, not writing faults, but a reader meets them first and they break trust.

1. **Unresolved reference in (9).** The PDF prints "so by (@T)". Source line 61 has `(@{T})` inside display maths, where
   `build.cjs` does not resolve references. It should read "by (6)".
2. **Wrong equation number, twice.** p. 7: "The minus sign in (5) is −C" and p. 15, answer 3: "turns the upper rod backwards
   (5)". Equation (5) is the lower rod's kinetic energy. Cause: the equation `{#tie}` (20) and the figure `tie` (Figure 5)
   share the id `tie`, so `(@{tie})` resolves to the figure number. Both places should read (20). Rename one of the two ids.
3. **Equation numbers collide with the formula** in three places: (7) runs into the closing bracket of M(θ) (printed
   ")7)"); (11) is printed over "about the pin"; (15) is printed against "4.9 J" ("4.9 J.(15)"). The display lines are wider
   than the column; break them into two lines.
4. **Figure 6 contradicts its own caption.** The caption says the two unit pushes are "drawn so that the square of each length
   is the energy it carries". In `figs/ellipses.svg` both arrows are 110 px long. By (22), G₂₂/G₁₁ = (24/7)/(6/7) = 4, so the
   p₂ arrow must be twice as long as the p₁ arrow. Either redraw (2 : 1) or change the caption to "drawn with equal length".
5. **Figure 11:** the label "strike 55° from spin" is crossed by the black barrier curve, so the "55" is hard to read. Move
   the label right of the crossing.
6. **Orphaned punctuation at line breaks:** p. 4 "(v > 0.5" / "):", p. 10 caption "J" / ", the dashed lines", p. 15 answer 4
   "(" / "det T". Put a non-breaking space or move the KaTeX so the bracket stays with its content.
7. **Page 12 is three-quarters empty** (Figure 10 alone at the top). Minor, but it reads as a mistake.
8. On-image labels in Figures 3 and 12 ("iris", "9.8 J", "29.4 J", "39.2 J") are white boxes with tiny type over the pink
   texture and are barely legible at print size.

## 1 · The owner's demands, checked

- **Order of the questions.** Kept: abstract and act headings take 1, 2, 7 (Act I), 3, 4, 5 (Act II), 6 (Act III); the
  summary answers 1 to 7. Good.
- **One sentence after each formula saying what it means for the pendulum.** Mostly done, with the house phrase "For the
  pendulum…". Missing after **(5)** (goes straight to "Adding (2) and (5)"), **(8)** (followed by a definition of Q_i only),
  **(9)** (followed by "Now integrate"; the meaning comes a page later), **(13)** (numbers only), **(18)** (followed by
  algebra), **(25)** (sentence continues into algebra), **(32)** (followed by "so T = QDS"). The abstract promises this for
  every formula, so it should be true.
- **Everyday first.** Done well in §1 (broom handles), §3 (wind chime), §4 (golf ball), §5 (air-hockey table), §6 (child on
  shoulders), §8 (dancers, skater), §11 (skater). §2, §7, §9, §12 open with mathematics; §2 has the door only after (2).
  §7 and §9 are the two places where the reader most needs a picture (see below).
- **No question-and-answer format.** Broken in four places: the heading of §10 is a question, "Does the pendulum change?",
  and its first word is "No."; §8 "How are they related to p₁ and p₂?"; §10 "So what is the straightened picture,
  physically?"; §3 "does a hair matter?". The STANDARD also bans rhetorical questions. Summary answer 5 is headed "Does the
  system change?" (and its wording differs from §10's heading). The act subtitles that name the questions are fine, since the
  owner asked for a story driven by questions; the headings and openings that answer them are not.
- **SI units.** Kept throughout (J, kg m²/s, rad/s, m, √J). One slip: p. 6 "against the strike's 3.03 + 4.03 = 7.06" has no
  unit.
- **Every formula first written for symbols.** Broken in (35) and (36), see §10 below: the numerical forms drop m and l and
  are dimensionally wrong as symbolic formulas.

## 2 · The STANDARD, checked as a whole

- **★ convention: absent.** No passage carries ★. The heavier parts (Lagrange's equations in §3, Hamilton's equations (18),
  the eigenvalue/tilt formulas (22), the change of momenta J^T in (28), the decomposition T = QDS) are where [S] will stop;
  they should be starred, with their results restated unstarred (STANDARD verdict of 21 Oct, point 4).
- **Numbered worked examples "Example N · …": absent.** The iris strike (3.03, 4.03) is used as a running example and works
  well, but it is never set apart as an example.
- **Item 5, the numerical method as the code does it: absent.** The note says only "followed … with the full equations of
  motion". The tools (`tools/fig13/kaggle_fractal.py`, `chaos_map.py`) use RK4 with h = 0.05/120 s, 64-bit, distance in
  (θ₁, θ₂, p₁, p₂) capped at 1. None of this, nor the expected error, is in the note.
- **Item 7, limits of the model and the next model: absent.** Nothing on rigid ideal rods, frictionless joints, an
  instantaneous blow (the 1 ms estimate is the only touch), or what a fuller model would add.
- **Item 8, further reading with working links: not met.** §16 "Sources" has no link at all. The arXiv number for Rafat,
  Wheatland and Bedding is correct (arXiv:0812.0393, checked; the paper does say a system with two degrees of freedom and
  the two conservation laws cannot exhibit chaos, and that total angular momentum is conserved without gravity). Heyl (2008),
  Dullin (Z. Phys. B 93, 1994), Shapiro's Rutgers notes and 2swap's video and repository need links.
- **Problems** should be a `.pbox.pbox--ex` titled "Problems" at the end of the last section; here it is a separate section 15.
  The four problems themselves are good and use the page's numbers.
- **Key-result boxes:** three, all correct and well placed.
- **One symbol, one meaning: broken** (this is the single biggest source of confusion for [G]; see Top five, item 2):
  - **T** is the kinetic energy in (2)–(6), (25), (27), (38) and the straightening matrix in (30), (31), the key result and
    the summary. In §8 the two meanings appear on the same page.
  - **J** is the impulse J_i in (10), the matrix J = (e w) in (28), the angular impulse J̄ in (36) (printed "J" without bar in
    Figure 10), and the unit joule (√J) in the same lines.
  - **Q** is the generalised force Q_i in (8) and the rotation Q in §8 and (33).
  - **F** is a force in (8)–(10) and an impulse in (35).
  - **s** is the distance from the elbow along the lower rod (p. 3) and the depth below the pin (35).
  - **E**, **K** and **H** are three names for energies; on the table E = K, but this is never said, and (41) uses E = X² + Y²
    while (29) wrote K = X² + Y². (42) then switches back to K.
  - **c** = cos Δ next to the constant C in (38).
- **Symbols and words used before they are defined:**
  - Figure 1 legend: "state: (θ₁, θ₂, p₁, p₂)"; p is defined only in (9).
  - Figure 2 caption and p. 4: "the iris strike"; the iris is defined on p. 6.
  - Figure 5 legend: ω = (…) rad/s; ω never appears in the text, which writes θ̇.
  - (22): λ± are never said to be the eigenvalues of G.
  - (26): I_s is used before (27) says what it is (the straight stick's inertia); the subscript s is never explained, nor f in I_f.
  - p. 9: "L of (11)"; (11) does not name L, it is named in (28).
  - §9: "For the films" — no film has been mentioned; [S] does not know what films.
  - p. 4: "2swap's swaptube code" — who 2swap is and what swaptube is comes only in the source list.

## 3 · Section by section

### Abstract (p. 1) — verdict: clear, leave it (one fix)
States the picture, the three acts, the seven questions in the owner's order, the rods and g, and the tools. The promise
"after each formula a sentence says what it means for the pendulum" is not yet kept (see §1 above); either keep it or drop it.

### §1 The machine (p. 2) — verdict: clear, leave it (one fix)
The broom handles give the motion before any symbol; the model, its neglects (friction, thickness) and (1) are stated, and the
sentence after (1) gives its meaning. Fix: the Figure 1 legend uses p₁, p₂ before they exist; write "state: two angles and,
later, two momenta" or drop the line.

### §2 The energy of motion (pp. 2–3) — verdict: needs work
- [S] "A thin rod turning about one end has the moment of inertia ml²/3", and later "about its own centre ml²/12": both
  are given bare. One line, ∫₀ˡ s²(m/l) ds = ml²/3, closes the gap for [S] and is the same integral used on p. 3.
- [S] "squaring gives (4)": the step |a + b|² = |a|² + |b|² + 2a·b with a·b = (l θ̇₁)(l/2 θ̇₂) cos(θ₁−θ₂) is skipped; the
  factor 2 · ½ = 1 in front of the last term is exactly where a student goes wrong. One displayed line fixes it.
- No sentence after (5).
- Rendering: (7) collides with the matrix bracket.
- Good: König's theorem is named and stated in words; "M is called the mass matrix. Each of its numbers is a physical
  inertia" is the right sentence; the door after (2) works.

### §3 A strike, and what one point of the map is (pp. 3–4) — verdict: needs work
- [S] Lagrange's equations (8) arrive from nowhere: "To see what a blow does to the pendulum, write Lagrange's equations of
  motion." This is the heaviest step for a school student and is not starred, not motivated and not derived. Star it, and
  restate its result in words ("a blow leaves the rods where they are and sets their two momenta", which (10) already says).
- [G] (8) is written with T only, with all forces in Q_i. Gravity therefore sits inside Q_i, but this is never said; a reader
  looking for V does not find it until §4. One clause: "gravity too is such a force; during the blow it is finite and drops out".
- "(@T)" in (9): broken reference (§0, item 1).
- "What p₁ and p₂ are": the sentence "the elbow's motion, of speed l θ̇₁ at the angle θ₁ − θ₂ to the rod, gives … cos(θ₁ −
  θ₂)" is misleading. The elbow's velocity is square to the upper rod, so its angle to the lower rod is 90° + (θ₁ − θ₂). A
  cross product with a vector at angle θ₁ − θ₂ would give a sine, not a cosine. Say "at the angle θ₁ − θ₂ to the rod's
  normal" or "whose component square to the lower rod is l θ̇₁ cos(θ₁ − θ₂)".
- [G] "The same integration over both rods about the pin gives p₁ + p₂." Skipped step and the fact the whole later story
  rests on (L = p₁ + p₂). Either show it, or give the one-line reason: turning both angles together by the same amount is a
  rigid rotation about the pin, and the momentum belonging to that rotation is ∂T/∂θ̇₁ + ∂T/∂θ̇₂ = p₁ + p₂.
- (11) number printed over the text.
- "The colour of a point": [G] "the distance between the two in the four-dimensional state space" mixes radians and
  kg m²/s; the reader needs to be told it is the plain Euclidean distance of the numbers, unit-less, which is a choice of the
  measure and not physics. "clip(…)" needs its range ([0, 1]). "6.67 s for the whole sheet" is true for the sheet, but
  Figure 3 directly below says "watch 26.67 s" (the eye picture is computed with the longer watch, per
  `tools/fig13/kaggle_fractal.py`); say which picture uses which watch, or the reader thinks one of the two is a misprint.
  "does a hair matter?" is a rhetorical question. "2swap's swaptube code" needs one clause of introduction.
- Good: the wind chime; the limit τ → 0 is argued properly; (12) and "One point of the map is one such strike" is the
  clearest sentence of Act I; Figure 2 is excellent.

### §4 Where gravity is (pp. 5–6) — verdict: needs work
- (15) number collides with "4.9 J".
- [S] (16) "The total energy, written with the momenta (the Hamiltonian)": the reason to write energy with momenta instead
  of velocities is not given, and "Hamilton's equations" are then quoted bare. Star (16)–(18) and keep (19) unstarred with its
  meaning.
- [G] **(18) is ambiguous in sign.** "ṗ₁ = −∂T/∂θ₁ − U₁ sin θ₁" is right only if T is written with the momenta
  (T = ½ pᵀM⁻¹p) and differentiated at fixed p. With T as in (6), differentiated at fixed θ̇ (the form the reader has), the
  sign is plus: from (8), ṗ₁ = +∂T/∂θ₁ − ∂V/∂θ₁. The conclusion (19) is unaffected because the T-terms cancel either way,
  but a careful reader who checks (18) against (8) finds a contradiction. State which T is meant, or write (18) from (8).
- No sentence after (18).
- "A system with two angles is regular, never chaotic, if it has two quantities that never change": supported by the
  Rafat, Wheatland and Bedding citation (checked), but the inline citation should point to the source list with a link.
- The table and the iris paragraph are clear; "the shares below are counted on the map of Fig. 13" should say which picture
  and which watch time.
- Good: the golf ball; "gravity adds the same constant to every point"; the three costs (17) with their physical meaning;
  the key-result box.

### §5 Gravity off: the air-hockey table (p. 6) — verdict: clear, leave it (one fix)
Physical picture, figure, equations ("lying flat is the same as setting g = 0") and the honest statement of where the
replacement is allowed and where not. The 1 ms estimate is checked by the numbers (θ̇₂ ≈ 19.8 rad/s gives about 0.01 rad).
Fix: "3.03 + 4.03 = 7.06" needs its unit.

### §6 The tie (p. 7) — verdict: needs work (small)
- "The minus sign in (5) is −C": wrong number, should be (20) (§0, item 2).
- [S] "The struck lower rod wants to turn about a point inside itself, so its upper end kicks back": a good picture but
  stated without support; half a sentence ("a free rod struck off its centre turns about a point inside itself, which is why
  a bat stings the hands") would anchor it.
- Figure 5 legend uses ω, never defined.
- "will come back as the shear of Section 9": fine as a forward pointer.
- Good: the child on the shoulders, (20), (21), Figure 5 with the measured speeds.

### §7 The lean, measured (pp. 7–8) — verdict: needs work
This is where [S] is most likely to stop.
- (22) gives λ±, tan 2φ_tilt = 2G₁₂/(G₁₁ − G₂₂) and long/short = √(λ+/λ−) as bare formulas. Not said: that λ± are the
  eigenvalues of G; where the tan 2φ formula comes from (rotating the axes until the cross term vanishes); that tan 2φ = 1
  gives both 22.5° and 112.5° and the long axis is the one belonging to the smaller eigenvalue λ−; why the axis ratio is the
  square root of the eigenvalue ratio (on K = λ x², the semi-axis is √(K/λ)). Either show these in a starred block or give the
  one-line reasons. "No bare formula" is the STANDARD's rule.
- No everyday picture before the mathematics. The section could borrow one sentence from §6 (the push on one rod that drives
  the other backwards is why some strikes are cheap).
- (23): the step G₁₂/√(G₁₁G₂₂) = −C/√(AB) is easy but unshown (G = ½M₀⁻¹ so the factor 1/(2 det M₀) cancels).
- "the two pushes are more than half opposed": vague; say "cos α = −3/4".
- Figure 6 right contradicts its caption (§0, item 4).
- Good: the second paragraph ("Energy gives every strike a length…"); "The paper draws them at 90°; the pendulum 'feels' them
  at 138.6°. That mismatch is the lean." is the best sentence of Act II; the key-result box.

### §8 The same pendulum, described by other angles (pp. 8–10) — verdict: needs work
- **T for two things on the same page**: kinetic energy in (25), (27) and the matrix in (30), (31). Rename the matrix (for
  instance S… is taken; use 𝒯, R or N) everywhere, including key result and summary.
- **J for two things**: the matrix J = (e w) in (28), next to the impulse J_i of (10) and the unit J in (29)–(30).
- "How are they related to p₁ and p₂?" is a rhetorical question.
- "L of (11)": (11) has no L.
- I_s used in (26) before (27) says what it is; the subscript s (straight) is never spelled out.
- [S] "The bending inertia μ plays the part of the reduced mass of a two-body problem": [S] does not know a reduced mass and
  [G] gets no reason; either give the reason or drop the sentence.
- No sentence after (25).
- [G] "Why T can be undone… (here θ₁ = φ − 5/16 Δ, θ₂ = φ + 11/16 Δ)": these are the forward formulas (24), not the undoing;
  the undoing is (26). Say "(26) gives the way back".
- [G] "the change of momenta Jᵀ can be undone too, and it keeps areas on the map": true (det J = 1), but then det T = 1.134,
  so T does not keep areas; one sentence should say that the area change comes from the two scale factors only.
- [G] "Why this one": "The mathematics leaves one angle free" — also a reflection; say "one rotation (and a mirror)".
- Checked and correct: a = −5/16, I_s = 8/3 ml², μ = 7/96 ml² (the bracket identity holds, SymPy), p_Δ, X, Y, T, det T,
  T⁻¹, X² = 9.35 J and Y² = 22.81 J for the iris strike. The check of I_s by the stick of length 2l is exactly right.
- Good: the dancers and the skater; the demand "the energy of turning and the energy of bending should not mix"; Figure 7;
  "momenta change with the transpose of the matrix that changes the angles"; the key-result box.

### §9 The same transformation as three moves (p. 10) — verdict: needs work (small)
- "For the films" is undefined: say which films (the page's animations of the eye straightening).
- No sentence after (32).
- [G] "Q = turn by −62.11°" is given without its origin. One line: the spin direction M₀e = (11/6, 5/6) becomes, after S and
  D, (0.540, 1.021), at 62.11° above the axis, so a turn by −62.11° lays it on the horizontal.
- Rendering: caption line starting with a comma.
- Good: (34) and its sentence ("the horizontal axis measures the upper rod's own angular velocity, with the lower rod's drag
  taken out") is a fine physical reading of the shear; Figures 8 and 9.

### §10 Does the pendulum change? (pp. 11–12) — verdict: needs work
- Question-and-answer format: question heading, answer "No.", and "So what is the straightened picture, physically?". Give
  the section a statement heading (for instance "The same pendulum under new names, and a machine that reads them") and
  turn the two questions into statements.
- **(35) and (36) are dimensionally wrong as symbolic formulas.** X = F s/√(2I_s) = (4√3/11) F/√m: the l cancels and a
  1/√m remains. "X = (4√3/11) F l" has units of kg m²/s, not √J; it is right only for m = 1 kg, l = 1 m. Likewise
  Y = J̄/√(2μ) = √(48/7) J̄/(l√m), not √(48/7) J̄. The owner asked that every formula be written for symbols first; here the
  symbolic form is missing and the numeric one carries the wrong unit tag.
- F changes meaning (impulse here, force in (8)–(10)); s changes meaning (depth below the pin here, distance from the elbow
  on p. 3); J̄ in the text is "J" in Figure 10.
- [S] "The striking machine's two dials" — a hammer and a motor have strengths, not dials; say what the dial reads.
- Good: the hammer at 16l/11 is a fine, checkable result (1.45 m, 0.45 m below the elbow, checked); the elbow-motor argument
  ("its two torques cancel there") is exactly the right physics; the no-tie machine and the sentence "Our pendulum's map
  leans because its rods are tied, and the tie is also what lets it be chaotic" close Act II well.

### §11 Spin and fold on the table, at every bend (p. 13) — verdict: clear, leave it (two small fixes)
The skater gives the whole idea before the mathematics; (38), (39) and the algebra line after (39) are complete; the valley
picture and Figure 11 are the clearest part of the note. Checked: I(Δ), μ(Δ), the 3.04 X² and 5.60 X² levels, the turning
point ±142°.
- Fix 1: say that E here is the strike energy K of (14) (on the table nothing else changes it), since (41) and (42) switch
  between E and K.
- Fix 2: "L = ∂T/∂θ̇₁" with Δ fixed needs the same half-sentence as in §3 (turning θ₁ with the bend held is a rigid rotation
  about the pin).
- Figure 11 label overprinted (§0, item 5).

### §12 Why 60° (pp. 13–14) — verdict: clear, leave it
(40), the check of I_f by the folded stick, "A folded stick is four times easier to turn", (41) and the general formula
arccos √(I_f/I_s) are complete and correct; the run at 40 J is a real check; (42) was re-derived (3p₁² − 114p₁p₂ + 75p₂² = 0,
roots 0.6697 and 37.33, 56.2° and 1.5°). The remark that the border depends only on the direction is the right closing
sentence. Only the E/K naming (above) touches this section.

### §13 Gravity back on: why the lashes are bright (p. 14) — verdict: needs work (small)
- "This is the general rule for a regular system slightly disturbed: chaos appears first in a thin layer around its
  separatrices." A claim without support in the text; Dullin (1994) is in the source list and is the right citation here
  (Melnikov's method); cite it at this sentence.
- The table's "angle from the nearer line (42)": the reader cannot tell in which plane the angle is measured (the as-struck
  map, where (42) is written, or the straightened one, where the lashes are at ±60°). Say which.
- [G] "reversing the fold (Y → −Y) changes neither E nor L, so the straightened map would be a mirror image": the reason the
  table motion is mirror-symmetric (I(Δ) and μ(Δ) are even in Δ) is one clause and should be given.
- Good: the separatrix is defined with a picture first ("like a pendulum given exactly enough to stand on its head"); the
  closing paragraph naming pupil, iris, lashes and lean is a fine end of the story.

### §14 Summary: the answers (p. 15) — verdict: needs work (small)
Answers 1–7 in order, each with the equations that carry it, and they agree with the body. Fixes: answer 3 cites "(5)" for
the backwards push (should be (20), §0 item 2); answer 5 is headed with a question and its wording differs from §10's
heading; answer 4 has the orphaned "(" at a line end; answer 4 uses T for the matrix (rename with the body).

### §15 Problems (p. 15) — verdict: clear, leave it (form only)
Four good problems tied to the page's numbers. STANDARD form: a `.pbox.pbox--ex` titled "Problems" at the end of the last
section, not a section of its own.

### §16 Sources (p. 15) — verdict: needs work
No working links (STANDARD item 8). Add: arXiv:0812.0393 (https://arxiv.org/abs/0812.0393, checked), and links for Heyl
(2008), Dullin (Z. Phys. B 93, 1994, with DOI), Shapiro's Rutgers notes, and 2swap's video and the swaptube repository.

## 4 · The five places a reader gets lost most

1. **§3, Lagrange's equations (8) and (9).** [S] meets Lagrange's equations with no motivation, no star and no derivation,
   and the PDF then prints "by (@T)". The angular-momentum meaning of p₁ + p₂, on which the rest of the note stands, is
   asserted ("The same integration … gives p₁ + p₂"), and the one integration that is shown says "at the angle θ₁ − θ₂"
   where the cosine needs the angle to the rod's normal.
2. **One symbol, several meanings.** T is both kinetic energy and the straightening matrix (on the same page in §8); J is an
   impulse, a matrix, an angular impulse and the joule; Q is a generalised force and a rotation; F a force and an impulse;
   E, K, H three energies with E = K never said. [G] loses the thread in §8–§10 because of this alone.
3. **§7, the lean measured (22).** Eigenvalues, the tan 2φ formula and the axis ratio are bare formulas; λ± are not even
   named as eigenvalues; and Figure 6 draws the two pushes with equal length while its caption says length² = energy (should
   be 2 : 1).
4. **Wrong and broken cross-references.** "(5)" for the backwards push (p. 7 and the summary; the eq. id `tie` collides with
   the figure id `tie`), "(@T)" in (9), "L of (11)", "For the films", "6.67 s" in the text against "26.67 s" in Figure 3's
   caption. Each one sends a careful reader looking for something that is not there.
5. **§10, the striking machine.** The section is in question-and-answer form, and (35), (36) are wrong as symbolic formulas:
   X = (4√3/11) F/√m (no l), Y = √(48/7) J̄/(l√m); as printed they carry the wrong units and only hold for 1 kg and 1 m.
   (Close runner-up: (18), whose sign is right only if T is read as a function of the momenta, which the note never says.)

## 5 · Verdicts

| Section | Verdict |
|---|---|
| Abstract | clear, leave it (keep or drop the "after each formula" promise) |
| §1 The machine | clear, leave it (Figure 1 legend: p before definition) |
| §2 The energy of motion | needs work |
| §3 A strike, and what one point of the map is | needs work |
| §4 Where gravity is | needs work |
| §5 Gravity off: the air-hockey table | clear, leave it (one unit) |
| §6 The tie | needs work (small: wrong reference, ω) |
| §7 The lean, measured | needs work |
| §8 The same pendulum, described by other angles | needs work |
| §9 The same transformation as three moves | needs work (small) |
| §10 Does the pendulum change? | needs work |
| §11 Spin and fold on the table, at every bend | clear, leave it (E = K, one half-sentence) |
| §12 Why 60° | clear, leave it |
| §13 Gravity back on: why the lashes are bright | needs work (small) |
| §14 Summary | needs work (small) |
| §15 Problems | clear, leave it (move into a Problems box) |
| §16 Sources | needs work (no links) |
| Whole note against the STANDARD | missing: ★ marks, numbered worked examples, the numerical method (item 5), limits of the model (item 7), working links (item 8) |
