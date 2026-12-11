# Fig. 13 page: the reader's audit

Read on 11 December 2026 at `main` 082971f, as a bachelor physics student who has never seen this project.
The page: <https://phyeinusul.com/simulations/momentum-spirographs.html>, built by `tools/fig13/build_page.py` from five
sources (Part I `tools/fig13/fig13_note.html`; Part II `public/simulations/butterfly-dashboard.html` + `tools/fig13/butterfly_note.html`;
Part III `public/simulations/flower-hunt.html`; Part IV `tools/fig13/catch_note_body.html`; Part V `tools/fig13/organiser/part5.html`).
Section and equation numbers below are those of the live page.

How the text was read: the article was cut out of the built page and its tags stripped (KaTeX source kept), then read
in order. Subpages: the visible text and the scene captions of every page under `public/simulations/fig13/`.

Labels: **Fact** (with a handle you can check), **Inference** (my reasoning from facts, shown), **Opinion** (my judgement).
Codes in the section table: **U** term used before it is defined, **S** algebra step skipped, **J** claim without
justification or source, **F** figure or film whose axes, units or colours are not explained, **O** order forces a jump
ahead or back, **G** jargon or internal names, **L** longer than its content, **E** error or contradiction.

Not done here (by the rules of this step): no derivation was checked against outside sources (the sibling thread does
that), nothing was computed, nothing on the page was changed.

---

## 1. Global problems (they cut across many sections)

### 1.1 One symbol, many meanings (Fact: equation numbers given)
A reader cannot keep a symbol fixed for more than a few sections. The worst cases:

| Symbol | Meanings on the page |
|---|---|
| μ | inertia of bending, (18); mass ratio m₂/m₁, (34) (the bending inertia is renamed μ_f there); Floquet multiplier, (56); turning angle per beat, (82) |
| λ | eigenvalues of G, (12); length ratio l₂/l₁, (34); time-scale factor, section 21; eigenvalue of the Hill monodromy, section 48 |
| α | angle 138.6° between the momentum axes, (14); angle of the eye's lines, (41); direction of a kick, section 21; uncertainty exponent, (86) |
| φ | angle of the pendulum as a whole, (15)–(17); turning angle of the view, (45); torus angles φ₁, φ₂, (72); angle from pure spin on an energy ring, sections 46 and 50 |
| ψ | angle from pure spin, (33); mean angle (θ₁+θ₂)/2, (47); turn of a rotating orbit, (68) |
| Δ | θ₂ − θ₁ (section 2, (3)); θ₁ − θ₂ (section 20, (47)) |
| τ | trail memory, section 11; time-axis coordinate, section 17; motor torque, Part IV; natural clock √(l/g), section 41 |
| J | Jacobian of the flow, sections 28 and 41; Jacobian of the lobe map, section 22; gap between geodesics, (81) |
| K | strike energy, (4); Gaussian curvature, (81) |
| P | half-width of the sheet, P = 20, sections 4 and 11; total angular momentum p₁+p₂ in Part IV (called L in Part I); 1 + 3μ + μλ², section 9 |
| g | gravity; gradient ∇H, (93); the Jacobi metric g_J, (80) |
| s | state vector, (55) and (70); length on the Jacobi ruler, (80); shape parameter of curve B, (88) |
| R | time reversal, section 44; a fixed rotation, section 45; radius √600 J, (91) |
| X, Y | fixed spin and fold coordinates at the hanging pose, (20)–(21); pose-dependent coordinates of the moving ellipse, section 45 |
| M | mass matrix; 2400 control steps, (62); monodromy 𝖬, section 48 |
| Q | rotation, (24); distance weights, (61); cost matrix, (64) |
| I | moments of inertia; actions I = (I₁, I₂), (72) |

Also: the angle from pure spin is called ψ (section 8), α (section 9) and φ (sections 46, 50): three names for one thing.
The energy has three zeros: V = −U₁cosθ₁ − U₂cosθ₂ (2), "E = K − 19.6" (section 19), and V = U₁(1−cosθ₁) + … from
section 45 on.

### 1.2 Contradictions (Fact)
1. **Colour scale direction.** Section 40 says dark red parts fastest and pale yellow parts at 958 s
   (`part5.html` line 12). Section 54, the eye-live station and the shape station say yellow parts first and dark red last
   (`part5.html` line 216; `public/simulations/fig13/eye-live.html`; `shapes.html`). The approved Fig. 13 scale v2 is
   yellow = earliest (project memory, 8 December). Section 40 describes the old scale.
2. **Step size.** Section 41 says every map used h = 0.05/120 s = 0.417 ms "(or 2h)" (`part5.html` line 22). Section 54 says
   "the step of every earlier map, 1/1200 s" (0.833 ms) and that halving it to 1/2400 s was new (`part5.html` line 205).
3. **How long the eye was watched.** The abstract says "watched for up to 958 s" (made by `build_page.py`); the lead of
   Part V and section 54 say 3900 s.
4. **Wrong cross-reference.** Section 19: "an error in the state grows by the factor 1.0198 (section 27)". The Floquet
   multipliers are in section 28, (56); section 27 is the machine (`tools/fig13/butterfly_note.html` line 10).
5. **"The eye" is two different sets.** Section 42: 8 294 400 strikes of the p-sheet window, 42.13 % parted by 958 s.
   Section 54: 823 471 points of a disc to 600 J on the spin and fold axes, 16.93 % parted by 3900 s. Both are called "the
   eye"; a reader will compare the percentages and be confused.
6. **Three conventions for the tip.** (5): x right, y = l cos θ positive downwards. (44): z = x + ih with h positive upwards.
   (47): complex number with the real axis pointing down.
7. **"Box-counting" is not box counting.** Section 46 reports "a box-counting test … 0.94 for the calm one (a curve scores 1)
   and 0.50 for the wild one (an area scores 0.5)". The code computes the slope of the median nearest-neighbour distance
   against the number of dots, which is 1/D (`tools/fig13/kaggle_islands_film_data.py` lines 153–159). A box-counting
   dimension of an area is 2, not 0.5.

### 1.3 The foundation is missing from the text (Fact)
- The kinetic energy (2) and the potential energy are stated, not derived. The derivation exists, step by step, in the film
  "The eye, derived step by step" (`public/simulations/fig13/derive.html`, scenes "centres" to "T") and in
  `notes/fig13/derivation/straightening.md`, but not in the article.
- The Lagrangian appears for the first time in section 27 (51), in Part IV. The Hamiltonian is written out only at (53).
  Part I uses Hamilton's equations (3) from section 2 with "Solving for the angular speeds and writing H … gives".
- Why a sideways blow changes p_i by Ĵ ∂x/∂θ_i (section 2) is stated as "the rule", without the generalised-impulse argument.
- The meaning of p₁ + p₂ (total angular momentum about the pin) and of p₂ (angular momentum of the lower rod about the elbow)
  is in the film (scene "pmean") but derived nowhere in the text; section 6 uses it.
- Phase space, energy surface, Liouville's theorem, Poincaré section, integrability and non-integrability are used from
  section 12 on (the "Section" view) and in sections 22, 28, 44, 46, but never introduced as one piece of theory.
- The Lyapunov exponent is defined only in passing (section 41, as "the largest rate the motion offers"); the finite-time
  measure v of section 4 and the parting time t* of section 41 are two measures of one idea, and the page never relates them.
- The small-oscillation normal modes of the hanging pendulum appear only at (90) in section 53, though the pupil (section 5)
  rests on "two coupled swings".

### 1.4 The same result derived or told more than once (Fact)
- Fold-through condition: (8) in section 6, (32)–(33) in section 8, (49) in section 21, (84) in section 50.
- The model: (1)–(3) section 2; (35)–(36) section 9; (51)–(54) section 27; (73) section 44; (76) section 45.
- The butterfly's strike and numbers: sections 10, 18, 19, 23 (Example 23.1), Part IV lead, 28.
- The skater picture: sections 6, 8, 21, 34.
- Strike energy K: (4), section 21 again in words, (37), (83).

### 1.5 Order: the reader must jump ahead (Fact)
Section 6 uses Example 7.1 and promises sections 7 and 8; section 10 uses δ, defined in section 20; section 18 uses "2 %
per lap", explained in section 28; section 41 uses tori and actions, explained in section 46; section 42 uses "box
dimension", explained in section 51; Part II talks about "the dashboard above" and "the plane on the left of the figure",
which the text never shows; film 14 (section 43) shows sections 44 and 45 before they are read.

### 1.6 Internal names and process in the running text (Fact; that it hurts reading is Opinion)
Run names (A1, v3, v4, t1, f-eye1, f-eye2, r1, r200, w1, z3, z4, canti48), "two Kaggle T4 graphics cards", "11-hour
guard", "GitHub's computers", "a Claude cloud container", "the session 'the edges of the Christmas tree'" (section 50),
JSON keys (jacobi.K_min, strobe.jlc_ratio_median_sea) and repository paths inside "(Fact: …)" brackets in the prose of
Part V. For a student these are noise; they belong in a numbered note at the end of each section or in the "How we know"
appendix.

### 1.7 Interface text inside the physics (Fact)
Sections 11, 12, 35, 37 and parts of 5 ("Press Energy limits"), 53 ("the shape station") describe buttons, panels and
code (`Run.prototype.ctrl`, `design()`, `PEND.design()`). Useful, but they interrupt the story; they belong in a
"How to use the figure" box per figure, or an appendix.

### 1.8 The ★ is never explained on the page (Fact)
Eight section headings carry ★ (8, 32, 41, 44, 47, 48, 50, 51), and one paragraph of section 7. The house convention ("heavier parts carry ★: a school student can skip them") is in
`notes/STANDARD.md`, not on the page. Grep: `grep -c 'skip' public/simulations/momentum-spirographs.html` finds only an
unrelated use.

### 1.9 Textbook claims without a textbook (Fact that no source is given; whether each claim is right is for the sibling thread)
Lagrangian and Hamiltonian mechanics (no textbook named anywhere); Liouville's theorem (sections 28, 22); "chaos appears
first in a thin layer around separatrices" (section 6) and "the first-order theory of such a layer gives a width
proportional to ε" (section 50); Poincaré–Birkhoff (section 23); KAM (section 46); Floquet theory and Hill's equation
(sections 28, 48); the periodic LQR and Riccati recursion (section 32); "Shiriaev and co-workers" (section 38, no reference).
Sources cited and listed: Heyl; Rafat–Wheatland–Bedding; Åström–Furuta; Ott–Grebogi–Yorke; Arnold; Casetti–Pettini–Cohen;
Grebogi–McDonald–Ott–Yorke; Lamb–Roberts.

### 1.10 Two physics points worth a second look (Inference, algebra shown; for the sibling thread to confirm)
1. **Section 22: "Its Jacobian J has determinant 1, because Hamiltonian motion keeps phase-space area."** The lobe map is
   written in the coordinates (θ₂, p₁) at the moments when the arms line up. On that section θ₁ = θ₂ + 2πn, so dθ₁ = dθ₂
   and the symplectic form ω = dθ₁∧dp₁ + dθ₂∧dp₂ restricts to dθ₂∧d(p₁ + p₂) = dθ₂∧dL. On the energy surface p₂ = p₂(θ₂, p₁),
   so ω = (1 + ∂p₂/∂p₁) dθ₂∧dp₁. The map keeps the area with the weight ρ = 1 + ∂p₂/∂p₁, not plain area in (θ₂, p₁);
   hence det J = ρ(x)/ρ(F(x)), which is 1 at a fixed point (so the stability test of a periodic orbit is right) but not in
   general. The canonical coordinates on this section are (θ₂, L).
2. **Section 44: "Its fixed points, the states with θ = −θ, are exactly θ₁ = θ₂ = 0."** Angles live on a circle, so
   θ = −θ (mod 2π) also holds for θ = π. The fixed set of the reversal is the four planes θ₁, θ₂ ∈ {0, π}; the strikes are
   one of the four. The conclusion of the paragraph is unaffected.

---

## 2. Section by section

Each line: codes, then the problem. Sections not listed under a code have no problem of that kind that I found.

### Abstract and contents
- **E** "watched for up to 958 s" (see 1.2.3). **L/Opinion** 330 words, names every result before any is explained;
  a student cannot use it. **G** "2swap's idea" with no word on who 2swap is until section 14.

### Part I · The sheet and the eye
**1 The picture.** Good everyday opening (wind chimes). **U** "rotating orbit", "lobes" before section 10/20.
**O** promises sections 4 to 8.

**2 The machine and the strike.** **S** (2) stated, not derived; momenta stated; "Solving … gives Hamilton's equations"
skips the inversion of M and the derivative of H; (3) mixes p and θ̇ on the right without saying θ̇ is a function of p.
**J** "adds Ĵr₁ to p₁" (impulse rule, no argument). **U** "conjugate momenta", "Hamilton's equations" undefined for a
student who has not met them. **S** (4): the inverse of M₀ and the eigenvalues 0.3246 and 3.961 are quoted, worked in
section 7 only. → Chosen as the style sample (`sample-machine.md`).

**3 Why they sit on one sheet.** Clear. **U** "four-dimensional space" of states used before phase space is introduced.
**J** "equations (3) are unchanged when all four variables change sign" (true, a one-line check could be shown).
**E (minor)** range ±35.6 × ±20 here, "the range P = 20" in section 4 (P never defined).

**4 What the glow measures.** **U** "Runge–Kutta" (defined in section 11), "2swap's program". **J** d adds radians to
kg·m²/s; the unit problem is admitted only in section 9. **F** the colour of v (wine to rose) is in section 12, not here.
**S** v > 0.5 ⇔ d > 0.032 (fine, one line could show it: ln(1000d) = ½ ln 1000).

**5 The eye: pupil and iris.** **J** "as long as both rods only rock about the bottom, the motion stays close to two
coupled swings" — the normal modes behind it are not derived (they appear at (90)). **J** table of shares: measured,
fine, but no handle to the data (`chaos_map.py` is named only in section 11). **G** "Press Energy limits".

**6 The two streaks.** **O** relies on Example 7.1 and on section 8. **J** "a pendulum with that many conserved
quantities moves regularly for every strike" (Liouville integrability, unnamed, no source). **J** "chaos appears first in
a thin layer around its separatrices" (no source). **U** "separatrix" defined well, but only after use in the table
context. **L** the air-hockey table paragraph and the "fair stand-in" paragraph together are long; good content.

**7 Why the eye leans.** Strong section. **S** "(12) … the roots of λ² − (G₁₁+G₂₂)λ + det G" fine; "Q = 𝒯(DS)⁻¹ keeps every
sum of squares, and its determinant is +1: it is a rotation" skips why (an orthogonal matrix with det +1).
**L** spin/fold, straightening, shear-stretch-turn, two striking machines and the propeller machine in one section of
~2000 words; should be split (see outline). **E (notation)** φ, a, μ, α all reused later with other meanings.

**8 The streaks at 60°.** Clear derivation. **J** "That decision is what makes the two lines bright" (Inference on the page,
not marked). **E (notation)** ψ here, α in section 9, φ in Part V for the same angle.

**9 Other proportions.** **S** tan 2θ = 2C/(A−B) stated without the diagonalisation step; λ_max: "Setting the derivative
to zero gives P = 2μλ²" skips the derivative. **L/U** a paragraph renaming four symbols (μ→μ_f, λ, α, a) — the symptom
of 1.1. **F** the table refers to "the figure Change the pendulum, keep the question" without saying where it is.

**10 Reading the cells.** **O** uses δ and q/k (section 20) and the butterfly (sections 18–23). **U** "rosette" here,
"rotating orbit" and "flower" elsewhere: three words for one thing.

**11 How the page computes it.** **G** belongs with the other method sections (24, 36, 52, 54). **E** see 1.2.2 on
steps (this one is 1/4500 s for the live cells, a different, third step).

**12 Equation to screen.** **G** interface. **U** "Poincaré section" is defined here, inside a UI list, and is a key idea
of Parts III–V.

**13 Limits.** Fine. **14 Sources.** **J** no textbook for the mechanics.

### Part II · One cell becomes the butterfly
**15 The plane the motion lives in.** **F/O** describes "the figure" (the dashboard) that the text never shows. **E** a
third tip convention (1.2.6). **L** the wheel-and-torch picture is good but the section serves the animation, not the story.

**16 The waves and the straight lines.** **F/G** pure description of panels. **L.**

**17 Turning the paper.** **E (notation)** φ for the view angle, τ for a time coordinate. **F/G** animation geometry.

**18 What the butterfly needs.** **O** "see The Hunt for Periodic Orbits" (Part III), "grows by about 2 % per lap"
(section 28). **U** "Newton's method".

**19 The butterfly as a machine.** Good bench numbers. **E** "(section 27)" should be 28. **J** "pulls with about 0.9 kN
on average and with up to 4.3 kN": no formula for the pin force is given (Opinion: a short derivation from the centre-of-mass
acceleration would make it checkable). **S** (46) repeats (10)'s method; fine.

### Part III · The flower hunt
**Lead.** **L** abstract-style lead repeats the results.

**20 Where a lobe comes from.** Clear algebra. **E** Δ = θ₁ − θ₂ here, θ₂ − θ₁ in Part I; ψ = (θ₁+θ₂)/2 clashes with ψ of
(33); complex plane with real axis down (1.2.6).

**21 Without gravity, one number decides.** **E (notation)** λ as a time-scale factor, α as kick direction. **L** (49)
repeats (8). **F/U** "the bench's chart" — the bench is not on this page. **J** "every term of the kinetic energy scales with
λ²" — true; the step θ(λt) solves the equations because they are homogeneous of degree 2 in time derivatives; one line.

**22 With gravity: closed orbits.** **J** "Energy is conserved, so once p₁ matches, p₂ matches too": the energy is
quadratic in p₂, so it fixes p₂ only up to two roots; a sign argument is missing. **J/E?** det J = 1 in (θ₂, p₁): see
1.10.1. **U** "DOP853", "relative tolerance", "Jacobian" (of a map, not yet defined), "finite differences".

**23 The butterfly.** **J** Poincaré–Birkhoff with no source. **F** "a cell of the video's grid": which video?

**24 How we know.** **G** method details mixed with results; fine as an appendix.

**25 Sources.** Repeats section 14.

### Part IV · Catching the butterfly with a motor
**Lead.** **L** a full abstract again.

**26 The picture.** Good (swing, juggler).

**27 The machine and its equations.** **L/O** third statement of the model; the Lagrangian should come in chapter 1, not
here. **S** "Solving this linear pair … gives the Hamiltonian" (same skip as section 2).

**28 The target.** **E (notation)** μ for Floquet multipliers. **U** "monodromy matrix", "Jordan block", "stable manifold"
(later). **J** "the 0.0017 is the numerical splitting of that block" (Inference on the page, not marked).

**29 The motor's two levers.** Clear. (57) is fully written: model for other sections.

**30 Pump and steer.** **J** the factor 1/20 in the energy integral term of (59) is unexplained. **U** "PID control of
Fig. 9" (another page).

**31 Wait, and the mirror butterfly.** Fine. **J** weight 0.05 justified by "about as much as" (Opinion offered as reason).

**32 The catch ★.** **U** Gramian, Riccati recursion, dynamic programming — named and written, but a bachelor reader needs a
paragraph on what an LQR is and why the cost (64) leads to (65). **J** no textbook source for LQR.

**33 Hold, let go, and miss.** Fine.

**34 Rotating orbits.** **G** `design()` in prose. **E (notation)** ψ, a, b reused. **L** the measured box is dense.

**35 The program.** **G** code and state machine; appendix material.

**36 Checks.** **G** a good table, appendix material. **(extraction)** the basin row reads cleanly on the page.

**37 Equation to screen.** **G** interface. **38 Limits.** **J** "Shiriaev and co-workers" without a reference.
**39 Further reading.** Fine.

### Part V · The parting time
**Lead.** **E** "watched for up to 3900 s" (against the abstract's 958 s). **G** "films above".

**40 The picture: twins and a stopwatch.** Good leaves-in-a-stream opening. **E** colour scale reversed (1.2.1).
**F** "film 15, part 1, from 0:00": the reader must find the films panel.

**41 The parting time and the Lyapunov exponent ★.** **E** step size (1.2.2). **E (notation)** τ as natural clock; J; φ₁, φ₂
and I for torus angles and actions. **O** uses tori (section 46). **U** "largest Lyapunov exponent" given as a phrase, not a
definition (needs the limit definition and why "almost every small gap" grows at the largest rate). **G** "(Fact:
notes/fig13/collection/films/audit/a4_gaps.py)" in prose.

**42 The eye at 958 s.** **G** run names A1, v3, v4, t1, f-eye1, f-eye2; "Kaggle T4". **O/U** "box dimension" (section 51).
**F** Figure 42.1 caption is about storage, not about what the axes mean in physics. **E** "the eye" here ≠ "the eye" of
section 54 (1.2.5).

**43 Film: one kick, one map, one book.** **O** shows sections 44–45 before they are read. **F** the film's 3-D wall needs
its axes stated in the caption (Numa's film rule: third dimension, units, which way is up).

**44 The wall, the floor and the mirror ★.** **S** (73) is (53) at θ₁ = 0 — say so, instead of "(2) and the inverse of the
mass matrix give". **U** "leaf", "book", "wall" are new words for Poincaré-section objects; need one picture.
**J** "the simplest calm motions are symmetric … islands straddle it" — marked Inference with Lamb–Roberts, good.
**E (minor)** fixed set of R (1.10.2). **L** four ideas in one section (energy surface, strobe, wall, mirror, why the wall is
darker).

**45 Motion and height on a fixed dome.** **E** energy zero changed silently to V = U₁(1−cos θ₁) + …; X, Y redefined
(pose-dependent) and R reused. **S** S = (M⁻¹/2)^{1/2} — matrix square root not explained. **J** "area … proportional to
(E − V)√det M" — one line of algebra (area of an ellipse pᵀM⁻¹p = c is πc√det M) would show it.

**46 Islands and the sea.** **E** "box-counting" (1.2.7). **J** "a second kept quantity" — for a non-integrable system
there is none globally; the loop is evidence of a KAM torus (an invariant torus without a global integral). Opinion:
say "the motion stays on a surface, as if a second quantity were kept". **U** KAM, Liouville–Arnold named but not stated.
**G** "Kaggle run fig-13-islands-film-data v4".

**47 A ruler: the Jacobi metric ★.** Clear, complete algebra (78)–(80): model for other sections. **U** "Maupertuis'
principle" stated without the variation it rests on; source given (Arnold §45).

**48 Curvature, the swing and the beat ★.** **E (notation)** J as geodesic gap, K as curvature, μ as turning angle, λ as
eigenvalue. **J** "In two dimensions (81) is the twins' gap itself" — holds for the component of the gap across the path in
configuration space at fixed energy; worth one sentence. **U** "Gaussian curvature", "Hill's equation", "monodromy".

**49 Film: a ruler for the pendulum.** Fine as a pointer.

**50 The Christmas tree ★.** **U** "Christmas tree" used as a name before the picture is shown. **G** runs r1, r200, w1;
"the session 'the edges of the Christmas tree'". **J** "the first-order theory of such a layer gives a width proportional
to ε" — no source; not checked here. **L** good content, but three topics (the tree, the 60° trunks, the width law).

**51 Into a border ★.** Good analogy (coastline). **G** z3, z4. **U** "tree's calm island" (where is it on the tree?).
**J** α = 1 − D_cut for "a fractal set of points times a line" — one line of argument would help.

**52 How we know.** Appendix material, well done.

**53 Along one curve.** **O** belongs with section 9 (other proportions). **E (notation)** s as shape parameter.
(90) is fully derived: model. **J** cause marked as inference — good.

**54 The eye watched for an hour.** **G** the history of the run (cloud computer, Kaggle, GitHub) is long. **E** (1.2.2),
(1.2.5). **E (notation)** g = ∇H in (93). **J** (92) ΔE ≈ c t h⁴ — the linear growth in t is an assumption (energy error of
RK4 often drifts linearly, but this is Inference; the measured 2.5 % → 3.8×10⁻¹¹ shows it is not only the h⁴ factor).

**"Play the hour back"** (unnumbered block). **F** "Colour as on the scale above" — fine; the block has no section number,
so it cannot be cited.

**55 Limits, problems and sources.** Fine; the problems are good and should be kept at the end of each chapter.

### Subpages (`public/simulations/fig13/`)
- **derive.html** (film, 48 scenes): the step-by-step derivation the article lacks (T from the two centres, V, ℒ, p, H,
  torque, strike, K, G, spin and fold, 60°). Opinion: it is the best existing source for chapter 1 and should be linked
  from there; its text is the skeleton of the style sample.
- **eye.html** (16 scenes), **axes.html** (13 scenes): clear lay versions of sections 5–8; caption "No tie, no shear, and no
  chaos either" is right only because a lower rod hung at its middle also loses U₂ (C = m₂l₁a₂ and U₂ = gm₂a₂ both vanish
  with a₂) — say so.
- **ruler.html** (40 scenes): sections 45–48 as a film; consistent with the text.
- **shapes.html**, **eye-live.html**: stations; their visible text is good. Their HTML comments hold process history
  (not visible). Colour scale stated correctly (yellow first).
- **dive, together, turning, bell, construction, live-*, catch, film, reem, gallery, watch-wall**: film players; visible
  text is a title and a line. Their comments say "Not part of the site" for several (dive, together, turning, bell) although
  they sit under `public/` (Fact: the comments; whether they are reachable from the page I did not check).
- `straightening-derivation.pdf` is linked twice from the page (Fact: grep count 2) and is the printed form of
  `notes/fig13/derivation/straightening.md`.
