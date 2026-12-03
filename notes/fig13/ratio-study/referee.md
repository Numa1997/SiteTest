# Referee · Fig. 13, ratio study (note §9 "Other proportions" and page section #ratios)

Read as rendered, 2 December 2026, branch `fig13-ratio-study`, page served from `public/` and opened in headless Chromium
(1440 × 1000 and 390 × 850). Every slider was moved and the readouts recorded. KaTeX: 159 formulas in §9, no errors. No console
errors; no horizontal scroll at 390 px. The maps were judged only as present or absent (they were drawn for every setting tried).
Note on the server: port 8765 was already held by another session's server serving a copy of `public/` in the scratchpad
(`scratchpad/site`). My own `http.server` could not bind, so the page was read from that copy. `diff -rq` against `public/` shows
only `images/fig13/ratios/maps.json` differs, so every finding below about text, captions, CSS and controls applies to `public/`.
Two readers: a school student good at mathematics (S) and a physics graduate (G). plan.md and check.md were not read.

Screenshots: `/tmp/claude-0/-home-user-SiteTest/1c12404a-a910-5155-b389-b69ad4e58af2/scratchpad/referee/`
(`ratios-default.png`, `ratios-mu4-lam4.png`, `ratios-other.png`, `ratios-units-text.png`, `ratios-phone.png`, `n-ratios.png`).

Numbers checked by hand or with NumPy: (35), (36), (37), (38), (39), (40), (41) and the whole α table are right. The time unit
√(l₁/g) is exactly the time to fall l₁/2. 20.87 = 6.67·√9.8. The caption's 16 and 66 are right (edge at 4 radii; corner at
√(7.11² + 4²) = 8.16 radii, 8.16² = 66.6).

---

## A · Page section #ratios "Change the pendulum, keep the question"

### A1. The explanation under the two figures cannot be read (rendering defect)
The two paragraphs "Why the units seem to matter" and "What the shape does" are set in the card's light text colour,
`rgba(245,241,234,0.9)`, on the page's cream background `rgb(245,241,234)`. In the screenshot only a ghost of the bold titles
shows; the text is invisible. These are the paragraphs that explain the right-hand figure, so as rendered the reader gets
no explanation at all. (`ratios-units-text.png`, `ratios-default.png` below the cards.)

### A2. The claim about the lean contradicts what the reader sees
"The shear that leans the eye is C/B = 3/(2λ) and does not depend on μ: a short lower rod leans the eye hard."
(Also in note §9: "A short lower rod leans the eye hard; a long one stands it nearly upright.")
Measured as section 7 measures the lean (the long axis of the energy ellipse in (p₁, p₂), eq. 12–13), in the pendulum's units:

| μ \ λ | 1/4 | 1 | 4 |
|---|---|---|---|
| 1/4 | 3.1° | 13.3° | 63.4° |
| 1 | 5.4° | 22.5° | 67.5° |
| 4 | 6.6° | 26.6° | 68.4° |

A short lower rod gives an eye that lies almost flat on the p₁ axis; a long one tilts it to 63–68°. The tilt also depends on μ
(13° to 27° at λ = 1). So the sentence says the opposite of the picture the reader will form, and "does not depend on μ" is
false for the visible lean. What is true is narrower: the amount of the shear S in the factorisation 𝒯 = QDS, (24), is 3/(2λ).
Section 7 itself called that factorisation "one way to animate it and no more", so the shear is not "the lean". The physical
picture of what C/B means (the strike that leaves the upper rod still, (11): p₁/p₂ = C/B) is the one to give instead.

### A3. "Gravity sets only the clock" is incomplete, and the units paragraph inherits the gap
"Make both twice as heavy and nothing changes but the size of the push needed. Gravity sets only the clock."
The momentum unit is m₁√(g l₁³), so stronger gravity also needs a harder push for the same motion. On the fixed kg·m²/s axes
the eye grows with g as it does with m and l (the readout confirms it: at g = 19.6 the energies are 19.6, 58.8, 78.4 J).
"Why the units seem to matter" names only mass and length for the first effect ("a heavier or longer pendulum needs a harder
push") and only gravity and length for the second. A student who moves the g slider sees the eye grow and finds no reason given.

### A4. Symbols used before they are defined
- Left caption: "Y = p_Δ/√(2μ_f)": p_Δ is never defined on the page section; it is only in the note, below.
- Left caption: "cos²α = I_f/I_s": I_f is defined only in the paragraph after the figures (which is invisible, A1).
- "What the shape does": "C/B" uses C and B, never defined on the page; a reader of the page alone has no way to know them.
- The readout labels are uppercased by CSS, which turns Greek into capitals that read as Latin: "Μ, Λ" (looks like "M, Λ"),
  "STREAK ANGLE Α" (looks like "A"), "WATCH Τ" (looks like "T"), "ENERGIES (M₁GL₁)". On the right figure "M, L, G" is
  then indistinguishable in kind from the left's "Μ, Λ".

### A5. Readouts that raise questions the text does not answer
- Right figure, "STREAK ANGLE 60.0° (always)": on this figure's axes (p₁, p₂ in kg·m²/s) the lines stand at 56.2° and 1.5°,
  (9), and in the picture they do. The 60° belongs to the spin and fold axes, which this figure does not use. Say "60° from a
  pure spin" or drop the row.
- Right figure, "STEPS 16000" becomes "32000" at m = 0.5 kg. Nothing on the page says why the step count changes, or why mass,
  which "changes nothing but the push", should change the integration.
- "CHAOTIC 3.4 %" (left) and "5.4 %" (right) for the same pendulum, and 0.7 % to 7.7 % across shapes. Since each left window
  is cut to its own pendulum (caption), the percentages depend on the window and are not a property of the shape alone. The
  caption explains the window but no sentence warns against comparing the percentages; the status line invites it.
- Readout "ENERGIES 16.00, 9.00, 25.00" at μ = λ = 4: here μλ > 1 + 2μ, the lower rod's threshold is the larger, and the
  "pupil" is bounded by the upper rod's threshold. Neither the page nor the note says the order of the first two circles can
  swap (it does whenever λ > 2 + 1/μ), and the note's picture of the pupil (§5: "below 2U₂ no strike is chaotic") silently
  changes meaning.
- Moving "watch τ" or "twin offset" resets μ and λ to 1; the note line says so, good.

### A6. Smaller points
- "A photograph taken from twice as far away shows the same street, only smaller." Good picture for length; it does not cover
  mass or time, which the next sentences add. Fine.
- "The two figures below show this from both sides." Clear.
- Left caption, "very hard kicks, for which the swing through gravity's highest point costs 1/16 of the energy or less": true only
  at the edge; near the circles it is up to all of it. "at the edge of the window" would remove the doubt.
- "Other watch times and the other offset were computed for equal rods only." Clear and honest.

**Verdict for #ratios against STANDARD.md:** *needs work.* The picture (photograph, rescaling) is good and the controls are
honest about what was computed. But as rendered the explanatory text is invisible (A1), the lean claim is wrong for what the
reader sees (A2), gravity's effect on the eye's size is missing (A3), and three symbols are used before definition (A4).
Standard item 6 (equation to screen) fails on the right figure's "streak angle 60°" (A5).

---

## B · Note §9 "Other proportions: two numbers, not five" (id n-ratios)

### B1. Symbols that already mean something else in sections 2–8 (the most serious reading problem)
The section warns about μ but not about three other clashes:
- **λ** was the eigenvalue of G in (12)–(13) (λ± = 3.961, 0.3246). Here it is the length ratio. A reader comparing with §7
  meets "λ = 1" and "λ₋ = 0.3246" for the same pendulum.
- **α** was the energy angle between the p₁ and p₂ axes in (14), α = 138.6°. Here "the pair of lines at ±α from the spin axis",
  α = 60° for the same pendulum. Section 8 used ψ for directions from a pure spin; α should not be reused.
- **a** was the centre-of-mass distance a_i in (1), and in (15)–(17) the number a = −(B + C)/I_s = −5/16. Here, in (39),
  "a = (A + C)/(A + B + 2C)" and "For equal rods a = 11/16". The sentence "For equal rods a = 11/16" flatly contradicts §7's
  a = −5/16 for the same symbol and the same pendulum. The two are related (a₉ = 1 + a₇), but the reader is not told.
- "The fold inertia, written μ in sections 7 and 8, is written μ_f here." §7 called μ "the inertia of bending"; §6 and §8 use
  "I_f" for the inertia of the folded pendulum. "Fold inertia" for μ_f next to "folded" for I_f invites confusing the two,
  and both appear in the same paragraph two lines later.

### B2. The lean claim (same as A2)
"The lean of the eye on the page's own axes comes from the shear of section 7, whose amount is C/B = 3/(2λ). The mass ratio
has dropped out. A short lower rod leans the eye hard; a long one stands it nearly upright."
The tilt of the eye on the p₁, p₂ axes depends on μ and goes the other way in λ (table in A2: 3° for λ = 1/4, 68° for λ = 4).
"On the page's own axes" is also unclear: the left figure of #ratios uses X and Y, where there is no lean at all. Unsupported
as stated and contradicted by (12)–(13) applied to (36).

### B3. "C = 0 is not a limit of this family": the "therefore" does not follow
"As λ shrinks to zero the shear grows without bound. The machine with no tie at all, C = 0, is therefore not a limit of this
family: C = μλ/2 is never zero for real rods."
C → 0 as λ → 0 and as μ → 0; what fails is that C/B stays finite only as μ → 0 (C/B = 3/(2λ) fixed). So C = 0 is approached
(μ → 0) but the propeller of (28), with B finite and C = 0, is not. The sentence needs that reason, not "never zero for real
rods", which is true of every quantity here and proves nothing.

### B4. Skipped steps a school student will not bridge
- "every coefficient becomes a number that holds only μ and λ" and "The equations of motion ... are written in A, B, C, U₁, U₂
  alone": the step that shows it (divide H by m₁gl₁ and t by √(l₁/g); (3) keeps its form with the dimensionless A…U₂) is not
  shown. It is the central claim of the section ("That is the whole content of 'two numbers, not five'"); one displayed line
  would carry it.
- The same sentence claims the **twin test** is unchanged. It is unchanged only if the distance d of (6) is also taken in the
  pendulum's units (δp in m₁√(gl₁³)). The last paragraph then says the opposite for the kg·m²/s maps. Say once, in the claim,
  that the left maps measure d in the pendulum's units.
- From "K > L²/2I_f" to "cos²α = I_f/I_s": one line is missing: K = X² + Y², L²/2I_s = X², so Y² > (I_s/I_f − 1) X²,
  tan²α = I_s/I_f − 1, cos²α = I_f/I_s.
- (39) "The right blend is the one that makes the hanging pendulum's mass matrix diagonal" and then a closed form with no
  intermediate line; the student cannot connect it to §7's e^T M₀ w = 0 because the sign convention of a has changed (B1).
- (35): "Adding the motion of each centre and each rod's turning about its centre (1/12 ml²) gives ..." M₁₁ = ⅓l₁²(m₁ + 3m₂)
  comes from ¼m₁l₁² + 1/12 m₁l₁² + m₂l₁²; one line would let S check it. "along the arm" (for l₁ + ½l₂) is unclear: the
  lower rod's centre is not on the upper rod's line unless the elbow is straight.

### B5. Claims without support or without the physical picture
- "A short, light lower rod (μλ small) shrinks the pupil almost to nothing: such a rod goes over the top with a small strike."
  True in energy. Missing: the order of the thresholds can swap (μλ > 1 + 2μ when λ > 2 + 1/μ, e.g. μ = λ = 4: 16 > 9), so
  the "pupil" is then bounded by the upper rod's threshold. See A5.
- The α table is not monotone in λ: at μ = 1, 60° at λ = 1, a peak of 67.8° at λ = 2, back to 60° at λ = 4. The text notes the
  two 60° cases ("by (41) I_s = 4I_f for both") but gives no picture of why. There is a good one: at λ = 2 the folded lower
  rod's centre sits on the pin (l₁ − l₂/2 = 0), so folding removes the most inertia it can. A graduate will ask; a student
  will think it a mistake.
- Limiting cases are not discussed: μ → 0 (cos²α → 1, α → 0: the two lines close onto the spin axis; physically a weightless
  lower rod costs nothing to fold); λ → ∞. STANDARD item 4 asks for at least one limiting case checked in the text.
- "the lines stay below 90°" is shown; the lower bound (does α ever reach 0 for real rods?) is not.
- "Every formula of this section is checked symbolically in tools/fig13/ratio_study_check.wl": a file, not a link the reader
  can open from the page.

### B6. What the units do (last paragraph)
Clear for mass and length. As in A3, gravity is named only for the clock, though "a strike of fixed size in kg·m²/s is
p/(m√(gl³))" shows g in the momentum unit in the same sentence. Make the eye-size effect of g explicit; a student moving
the g slider sees the eye grow.

### B7. Form against STANDARD.md (Taylor verdict of 21 October)
- No numbered worked example with numbers of a non-equal pendulum. The equal-rods checks (a = 11/16, "1, 3 and 4") are
  checks, not an example. One example (say μ = 1/4, λ = 1/2: energies 0.125, 1.5, 1.625; α = 35.8°; a strike's X, Y) would
  carry the section.
- The Key result box is good: it states each result with its equation number.
- No ★ although (39) and (41) are as heavy as §7's starred part; the unstarred restatement exists in the Key result.
- Rendering: the fold's sticky header covered a paragraph in the element screenshot (`n-ratios.png`, around (40)); in normal
  scrolling it did not. In the table, the row headers (1/4, 1/2, …) sit higher than their row of values at 1440 px; they read
  as belonging to the line above.
- "(μλ small)" breaks after the opening parenthesis at 760 px width.

**Verdict for §9 against STANDARD.md:**
1 picture: *clear* (model railway). 2 model: *clear* (uniform rods, the two ratios, the units). 3 derivation: *needs work*:
the scaling step and the line to (41) are skipped, and the symbols λ, α, a clash with §§2–8 (B1). 4 checks: *needs work*:
equal-rods checks present, no limiting case, the λ = 2 peak unexplained. 5 numerical method: not this section's job. 6 equation
to screen: *needs work*: the lean claim (B2) does not match what the maps show. 7 limits: partly (C = 0 argument, B3, is
muddled). 8 reading: not applicable. Overall: *needs work*; the algebra is right, the words around two results are not.

---

## The five most serious problems

1. **The explanation under the figures is invisible.** Page #ratios, the paragraphs beginning "**Why the units seem to
   matter.** The pendulum on the right is always two equal rods …" and "**What the shape does.** The lean of the eye …" are
   drawn in light card text, rgba(245,241,234,0.9), on the cream page, rgb(245,241,234).
2. **The lean claim is wrong for what the reader sees.** "The shear that leans the eye is C/B = 3/(2λ) and does not depend on
   μ: a short lower rod leans the eye hard." (page) and "A short lower rod leans the eye hard; a long one stands it nearly
   upright." (note, after (40)). The ellipse's long axis lies at 3–7° for λ = 1/4 and 63–68° for λ = 4, and changes with μ
   (13°, 22.5°, 27° at λ = 1).
3. **Symbols reused with new meanings.** "For equal rods a = 11/16." (§7 has a = −5/16 for the same pendulum); λ was the
   eigenvalue in (12), α the 138.6° angle in (14). Only μ is flagged.
4. **The central scaling claim is asserted, not shown, and the twin test is not unit-free.** "The equations of motion, the
   strike and the twin test are written in A, B, C, U₁, U₂ alone, so two pendulums with the same μ and λ have the same map
   once their axes and their watch are read in these units." The step is not shown, and d of (6) adds radians to momenta, so
   it holds only if d is also taken in the pendulum's units, which the section's last paragraph itself says matters.
5. **Gravity's effect on the eye's size is left out.** "Gravity sets only the clock." (page) and the units paragraphs, which name
   only mass and length as making "the same point a gentler strike", though the momentum unit m√(gl³) contains g and the g
   slider visibly grows the eye (energies 19.6, 58.8, 78.4 J at g = 19.6).
