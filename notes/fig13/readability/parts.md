# Fig. 13 story: the parts for parallel writers

Shared ground for the rewrite threads (12 December 2026). Numa approved `outline.md` as the story and `sample-machine.md`
as the style. This file cuts the story into six parts that can be written at the same time, says what each part must
contain, fix and cite, and gives the house style in one page. Read with `notation.md` (symbols and words), `audit.md`,
`derivation-check.md` and `outline.md`.

Labels: **Fact** (with a handle), **Inference** (reasoning shown), **Opinion** (judgement). "Page" = the live page
`public/simulations/momentum-spirographs.html` at `main` c61756a, its sections "sec. 22" and equations "(53)".

## 1. Rules every part follows

1. **Drafts only.** Write Markdown drafts under `notes/fig13/readability/chapters/`, one file per chapter, names fixed
   below. Do not touch the live page, its HTML sources under `tools/fig13/`, figures, films, stations or data.
2. **No computing.** No integration runs, no rendering, no Kaggle, nothing on Numa's computer, nothing in R2. Algebra by
   hand or SymPy is fine (like `check_derivations.py`). Measured numbers are copied from the page with the handle the page
   gives (a file, a JSON key); a number you cannot trace is marked "not checked here".
3. **Web:** load the skill `web-tool-ladder` first and follow it; free tools only; **never Firecrawl**. Cite only what you
   have opened and found at the place you name (the sources below were read that way by the derivation-check thread).
4. **Symbols and words** exactly as `notation.md`. A new quantity: take a free letter from its section 6 and list it under
   "Notation added" in your draft's header.
5. **Cite other chapters by anchor, never by guessing their text.** Write `{4:liouville}` for "the equation of chapter 4
   whose anchor is liouville"; the assembly step turns anchors into numbers. Chapter 1's numbers are already fixed by the
   sample, (1.1) to (1.18), so cite those directly. Each part must define every anchor listed under "Provides" for its
   chapters, as a `\tag` with the anchor in a comment: `\tag{4.3} % anchor 4:liouville`.
6. **Each result is derived once**, in the chapter that provides it. Later chapters cite it and do not restate it.
7. **Apparatus goes to notes.** Run names (A1, v4, t1, f-eye1, r1, w1, z3…), file paths, JSON keys, machines and the
   history of a run go into a numbered "Data and checks" note at the chapter's end, never into a sentence the student must
   read.
8. **Commits** authored as Numa Koudsie, no attribution lines (CLAUDE.md). One PR per part, notes only; merge it yourself.
9. **Report** one line per finished chapter in your thread, then a final report: PR link, chapters done, notation added,
   anything left open.

## 2. The six parts at a glance

| Part | Chapters | Theme | New material it must write | Rough size (Opinion) |
|---|---|---|---|---|
| 1 | 0, 1, 2, 3, 4 and appendix C | Foundations: reading guide, machine, strike and sheet, small swings, phase space; the source list | reading guide, ★ legend, reader's notation table, abstract (ch. 0); small swings (ch. 3); phase space (ch. 4) | 4 sample-lengths |
| 2 | 5, 6, 7, 8 | Twins and the eye | Lyapunov exponent defined; how v and t* relate (ch. 5) | 4 |
| 3 | 9, 10, 11 | Hard strikes, other rods, what the tip draws | separatrix-chaos source and argument (ch. 9) | 4 |
| 4 | 12, 13, 14 | Closed orbits, the butterfly, the catch | pin-force formula (ch. 13); LQR from scratch (ch. 14) | 4.5 |
| 5 | 15, 16, 17 and appendix A | Long watches I: the parting-time map, the wall, why calm stays calm; how the page computes | the one honest table of integrators and steps (A) | 4 |
| 6 | 18, 19, 20, 21 and appendix B | Long watches II: the trunks, the fractal border, the hour-long watch; limits; equation to screen | layer-width source and argument (ch. 18) | 4 |

Why these cuts (Opinion). Each part starts where the story turns to a new question: what the machine is (1); how to tell
order from chaos and what the eye is (2); what happens when the strike is hard or the rods change (3); the special,
periodic motions and how to hold one (4); what long watches show about the strikes among all motions (5); what is left at
high energy, at the border, and after an hour (6). A part needs earlier parts' *results*, which are all already on the
page and fixed here by anchor, never their *text*.

## 3. The parts in detail

Each part: its chapters with file names; the page sections it draws on (verdicts from `outline.md`); what it must add;
what it must fix (audit `audit.md` §, derivation check `derivation-check.md` §); the sources to cite; what it may assume;
and the anchors it provides.

---

### Part 1 · Foundations (chapters 0 to 4, appendix C)

| Ch. | Title | File | Page sections |
|---|---|---|---|
| 0 | What you are looking at | `chapters/00-reading-guide.md` | 1 (shortened); abstract rewritten |
| 1 | The machine | `chapters/01-machine.md` | 2 (first half); 27 (51)–(54) merge here; 44 "the mirror" moves here; `sample-machine.md` is the draft |
| 2 | The strike and the sheet of strikes | `chapters/02-strike-and-sheet.md` | 2 (second half), 3; 44 (74)–(75) move here |
| 3 | Small swings | `chapters/03-small-swings.md` | new; (90) of 53 |
| 4 | Phase space in one chapter | `chapters/04-phase-space.md` | new; gathers 12 ("Section"), 22, 28, 44 (strobe, leaf, book), 46 ("Why a loop") |
| C | Sources | `chapters/C-sources.md` | 14, 25, 39, 55 (sources) |

**Must add.** Ch. 0: the one question (strike once; when can you predict, and why?); how to read the page (★ = skippable,
Fact/Inference/Opinion marks, films as illustrations); the reader's notation table (the reader-facing rows of
`notation.md` §2, no apparatus rows); an abstract of about 120 words. Ch. 1: take `sample-machine.md` and apply the three
changes of `notation.md` §5 (det M for D, t_b for ε, V = 0 hanging); add the two symmetries, (1.19) mirror (left-right)
(θ, p) → (−θ, −p) with the one-line check, (1.20) time reversal R with its fixed set of four planes. Ch. 3: normal modes
of the hanging pendulum for any rods: linearise (1.15) at θ = 0, det(U − ω²M₀) = 0 with U = diag(U₁, U₂); equal rods
ω = 0.856 and 2.295 √(g/l); the two mode shapes; why gentle strikes are regular (two coupled swings), stated with its
limits (chapter 6 uses it). Ch. 4: state space, flow, floor (energy surface), Liouville's theorem, the strobe (Poincaré
section) and leaf, return map 𝒫 and why its multipliers come in pairs, integrable versus not, tori, actions J and angles ψ,
the twist (72), KAM in words with its source. One picture per idea. Appendix C: one list, every source with the place
cited, marked read or located.

**Must fix.**
- Abstract: 958 s against 3900 s (audit 1.2.3). Say which map: the window map was watched to 958 s, the disc map to 3900 s
  (`notation.md` §7). "None of them chaotic" for the pupil becomes "none chaotic on the 6.67 s glow map" (derivation
  check §0 item 2). Drop "2swap's idea" without saying who 2swap is, or say it.
- Sec. 2: everything the sample fixed (audit sec. 2; derivation check §2 rows for sec. 2). Sec. 3: the sign-change
  symmetry gets its one-line check (audit sec. 3). The tip (5) in the convention of `notation.md` rule 8.
- Sec. 3/4: "the range P = 20" becomes the window |p₁| ≤ 35.56, |p₂| ≤ 20.
- Sec. 44's "fixed points are exactly θ₁ = θ₂ = 0": four planes (audit 1.10.2; derivation check 2.6.3). Also the page's
  Part V problem 3 ("the strikes, and only they"): fix it where it lands (ch. 16 owns the problem; ch. 1 owns the fact).
- Sec. 12: "Poincaré section" defined inside a UI list; it becomes the strobe of ch. 4. The section mirrors backward passes
  onto (−θ₂, −p₂): say so where the picture is described (derivation check §2, sec. 12, verdict U); the description
  itself belongs to appendix B (part 6), the fact to ch. 4.
- Sec. 46 "a closed loop means a second kept quantity": in ch. 4 state that the double pendulum has no second global
  integral and that a loop is a KAM torus (derivation check §2, sec. 46).
- Sec. 22 det J = 1: ch. 4 states Liouville and area-keeping of 𝒫 *in canonical coordinates*; ch. 12 (part 4) applies it.

**Sources.** Tong, *Classical Dynamics* (clas.pdf): §2.1 Hamilton's principle; §2.4 symmetries; §2.6, §2.6.1 small
oscillations, the double pendulum; §3.2 eq. (3.23), §3.3 eq. (3.30) König; §3.2.2 eq. (3.27) angular momentum; §4.1
Legendre and Hamilton; §4.2 Liouville; §4.4 canonical transformations; §4.5 action-angle, Liouville–Arnold. Heyl, *The
Double Pendulum Fractal* (2008) eqs. 4–10, 12. Rafat, Wheatland, Bedding, arXiv:0812.0393, eqs. 1–3. LibreTexts, Cline,
*Variational Principles in Classical Mechanics* §6.12 eq. 6.79 (impulse). ChaosBook, chapter "Invariants" §5.3, §8.4
(multipliers in pairs). Sussman and Wisdom, SICM §4.5 (Poincaré–Birkhoff), §4.6 (KAM, located). Lamb and Roberts 1998
(reversal; abstract read).

**May assume.** Nothing; part 1 is the base.

**Provides.** (1.1)–(1.18) as in the sample; (1.19) `1:mirror`; (1.20) `1:reversal`; `2:tip` (tip position);
`2:sheet` (sheet = slice θ = 0); `2:ellipse` (equal-energy ellipse, β quoted, derived in ch. 7); `2:sides` (θ̇₁ = 0 on
the line Bp₁ = Cp₂, p₁ = (3/2)p₂ for equal rods, which splits the sheet); `2:Kmin` (K_min = (3/2)p₂², the cheapest
strike leaves the upper rod still); `3:modes` (normal-mode equation, general and equal rods); `3:t0` (t₀ = √(l₁/g));
`4:floor`; `4:liouville`; `4:strobe` (definition, the leaf's energy (73) and its two roots); `4:return-map` (𝒫, D𝒫,
det D𝒫 = 1 in canonical coordinates); `4:pairs` (multipliers Λ and 1/Λ); `4:tori` (actions, angles); `4:twist` (72);
`4:kam` (in words).

---

### Part 2 · Twins and the eye (chapters 5 to 8)

| Ch. | Title | File | Page sections |
|---|---|---|---|
| 5 | How to tell order from chaos: twins | `chapters/05-twins.md` | 4 and 41 merge; 40 (picture) stays |
| 6 | The eye: pupil and iris | `chapters/06-pupil-and-iris.md` | 5 |
| 7 | Why the eye leans | `chapters/07-lean.md` | 7 up to (14) |
| 8 | Spin and fold: the eye straightened | `chapters/08-spin-and-fold.md` | 7 from (15): (15)–(27), Example 7.1, the two strikers, the propeller machine |

**Must add.** Ch. 5: the Lyapunov exponent σ as a limit, σ = lim (1/t) ln(d(t)/d(0)) for d(0) → 0, and why almost every
small gap grows at the largest rate (the gap turns towards the fastest-stretching direction); the finite-time glow v (6)
and the parting time t* (70)–(71) as two measures of one idea: v is a quick verdict over a fixed 6.67 s watch, t* a clock,
t* ≈ ln 1000/σ; regular twins part linearly (cite `4:twist`). Ch. 6: none beyond fixes. Ch. 8: one line on why Rot is a
rotation (orthogonal, det +1); one line on the choice of u that kills the cross term (derivation check §2, sec. 7).

**Must fix.**
- Sec. 4: d adds radians to kg·m²/s (`notation.md` note 4.1); v > 0.5 ⇔ d̄ > 0.032 with its one line
  (ln(1000 d̄) = ½ ln 1000); "Runge–Kutta" and "2swap's program" defined or moved to notes (audit sec. 4).
- Sec. 40: **the colour scale is described backwards**. The approved scale is yellow = earliest parting, dark red = latest,
  black = not parted (audit 1.2.1; derivation check §2, sec. 40; `part5.html` line 216). Ch. 5 describes the stopwatch
  picture; it must not describe the colours (ch. 15 owns the scale) or must describe them the approved way.
- Sec. 41 vs 54 step size: ch. 5 does not quote a step; it cites appendix A (`A:steps`).
- Sec. 41: "largest Lyapunov exponent" given as a phrase; τ = √(l/g) is t₀ (`3:t0`); tori and actions cited from `4:tori`.
- **Sec. 5's false claim** "on this map chaos appears only where a rod can go over the top … below 9.8 J no strike is
  chaotic" becomes "**on this 6.67 s map no strike below 9.8 J counts as chaotic**", and the cause "only where a rod can go
  over the top" is dropped. Cite Rafat et al., arXiv:0812.0393, §V (first chaotic orbits below the energy at which a rod
  can turn over) and the page's own sec. 54 (partings between 10 and 100 s include some below 9.8 J). Inference to state:
  chaotic layers below 9.8 J are thin and slow, so a 6.67 s watch with a 10⁻⁴ rad twin does not see them (derivation
  check §0 item 2). The pupil's calm is then argued from `3:modes` with that limit.
- Sec. 5: the share table gets its data handle in the "Data and checks" note; "Press Energy limits" moves to appendix B.
- Sec. 5 (7): add "raising rod i from down to up changes cos θ_i from 1 to −1 and costs 2U_i", and say these energies are
  necessary, not sufficient (derivation check §2, sec. 4–5).
- Sec. 7: notation per `notation.md` (λ± → G±, α → η, a → u, Q → Rot, D → diag, μ → I_b, Λ → ℓ̂, e/w → **n**_s/**n**_b);
  split into ch. 7 and ch. 8 at (15); "an orthogonal matrix with det +1" for Rot (audit sec. 7).
- "the eye" never names a data set (`notation.md` §7).

**Sources.** Tong §2.6 (principal axes, diagonalising a quadratic form); ChaosBook, chapter "Lyapunov exponents"
(located; read the place before citing); Rafat et al. arXiv:0812.0393 §V; Cabrera, Leonel, Marti arXiv:2312.13436
(chaotic fraction against energy; abstract read); Heyl eq. 12 (flip energies).

**May assume.** (1.5), (1.10)–(1.12), (1.15)–(1.18); `2:sheet`, `2:ellipse`; `3:modes`, `3:t0`; `4:floor`, `4:tori`,
`4:twist`. Chapters 9 and 15 explain the streaks and the long-watch map; point to them, do not explain them.

**Provides.** `5:gap` (d(t)); `5:glow` (6); `5:lyapunov` (σ as a limit); `5:tstar` ((70)–(71)); `6:thresholds` (7);
`6:shares` (the energy table); `7:G` (G, G±, β, (12)–(13)); `7:eta` (14); `7:backward` ((10)–(11), the backward kick);
`7:shear` (23); `8:spinfold` ((15)–(19): φ, u, I_s, I_b, L, p_Δ); `8:XY` ((20): K = X² + Y²); `8:straighten` ((21)–(22),
𝒯); `8:decomp` ((24): 𝒯 = Rot(−62.11°)·diag·S); `8:strikers` ((26)–(27)).

---

### Part 3 · Hard strikes, other rods, what the tip draws (chapters 9 to 11)

| Ch. | Title | File | Page sections |
|---|---|---|---|
| 9 | Gravity off: the streaks at 60° | `chapters/09-gravity-off.md` | 6 and 8 merge; (49) of 21 and (84) of 50 become citations of this chapter |
| 10 | Other rods: two numbers, not five | `chapters/10-other-rods.md` | 9; 53 moves here |
| 11 | What the tip draws | `chapters/11-tip-drawings.md` | 20, 21 (without (49)), 10 merge |

**Must add.** Ch. 9: a source and a short argument for chaos near a separatrix: near the folded position the bend moves
slowly, so a small periodic push from gravity decides each passage; the layer is thin (Soskin, Mannella, Yevtushenko
arXiv:0711.4827; Shevchenko arXiv:1312.7099; Dullin 1994 on the double pendulum's separatrix, cited on the page in
sec. 55, read it before citing). The "fair stand-in" paragraph keeps its 1 ms blow bound but **states the blow's shape**
the bound assumes (derivation check §2, sec. 4, note after (9)a). Ch. 10: the diagonalisation behind tan 2β = 2C/(A − B)
(written in the strike energy's matrix G) and the derivative step behind λ_max (derivation check §2, sec. 9). Ch. 11: the
one line for time scaling: the equations with g = 0 are homogeneous of degree 2 in time derivatives, so θ(ct) is a motion
with c**p** (derivation check §2, sec. 21).

**Must fix.**
- Sec. 6: "a pendulum with that many conserved quantities moves regularly" is Liouville integrability: name it and cite
  `4:tori` (audit sec. 6). Use of Example 7.1 ahead of time: now cite `8:strikers` and `7:backward`.
- Sec. 6: dL/dt one-line proof now cites (1.15) (the C terms cancel); no restatement.
- Sec. 8: ψ → χ; the result (33) streaks at exactly ±60° = χ_s; "That decision is what makes the two lines bright" is an
  Inference, mark it (audit sec. 8).
- Sec. 9: **the wrong cross-reference** "not the eigenvalues λ± of section 6" disappears with the renaming (G± of `7:G`);
  make sure no pointer to "section 6" for the eigenvalues survives (derivation check §0 item 1). The four-symbol renaming
  paragraph is deleted: `notation.md` makes it unnecessary. μ_f → I_b; α → χ_s; θ (tilt) → β; P = 1 + 3μ + μλ² → 3(A + B).
  The table's figure "Change the pendulum, keep the question": say where it is (appendix B).
- Sec. 53: the shape parameter s → μ (λ = 1/μ); normal modes cite `3:modes` instead of deriving them again.
- Sec. 10, 20, 21: "rosette / rotating orbit / flower" → rosette, closed rosette, turning rosette (`notation.md` §7);
  Δ = θ₁ − θ₂ of (47) → Δ = θ₂ − θ₁ (cos is even, so (47) keeps its form with θ̄ for ψ); λ (time scale) → c; α (kick
  direction) → χ; "the bench's chart" (not on this page) is explained or dropped; δ and q/k are defined here before any
  use (audit 1.5: sec. 10 used them before sec. 20).
- The fold-through condition appears once, in ch. 9 as (8) = (32); (49) and (84) become citations (audit 1.4).

**Sources.** Rafat et al. §III.B (no torque, L kept); Soskin et al. arXiv:0711.4827; Shevchenko arXiv:1312.7099; Dullin,
Z. Phys. B 93, 521 (1994) (as cited on the page; read before citing); Jiménez-López and García-Garrido arXiv:2403.07000
(dimensionless equations; abstract and set-up read); Tong §2.4 (symmetry), §2.6.1 (small oscillations, for sec. 53).

**May assume.** (1.5)–(1.18); `2:sheet`, `2:tip`; `3:modes`; `4:tori`, `4:kam`; `5:glow`, `5:lyapunov`;
`6:thresholds`; `7:G`, `7:backward`; `8:spinfold`, `8:XY`, `8:strikers`.

**Provides.** `9:Lkept` (dL/dt = 0 with g = 0); `9:Idelta` ((29)–(31): I(Δ), I_b(Δ)); `9:fold` ((8) = (32): the
fold-through condition); `9:lines` ((9)); `9:chis` ((33): χ_s, 60° for equal rods); `9:separatrix`; `9:epsilon`
(ε = 2(U₁ + U₂)/E); `10:units`; `10:ABC` ((36)); `10:K` ((37)); `10:thresholds` ((38)); `10:chis` ((41)); `10:lmax`;
`10:tilt`; `10:curve` ((88)–(90) on μλ = 1); `11:lobe` ((47)); `11:closure` ((48)); `11:scaling` (θ(ct)).

---

### Part 4 · Closed orbits, the butterfly, the catch (chapters 12 to 14)

| Ch. | Title | File | Page sections |
|---|---|---|---|
| 12 | Closed orbits and their stability | `chapters/12-closed-orbits.md` | 22, 28 (stability part) merge |
| 13 | The butterfly | `chapters/13-butterfly.md` | 18, 19, 23 merge; 15–17 shrink to one box "How the dashboard draws it" |
| 14 | Catching the butterfly | `chapters/14-catch.md` | 26, 28 (target), 29–34; 27 removed (now ch. 1) |

**Must add.** Ch. 12: Newton's method on the closure residual written out; the return map 𝒫 on the alignment strobe and
its Jacobian D𝒫 **with the correct area argument** (below); the trace test; Floquet multipliers Λ± and why they pair (cite
`4:pairs`); Poincaré–Birkhoff with its source. Ch. 13: **a formula for the pin force** from the centre-of-mass
acceleration (the force on the pin is the total mass times the centre of mass's acceleration minus the weight), so the
"about 0.9 kN on average, up to 4.3 kN" can be checked (audit sec. 19); the dashboard box (wheel, waves, turning the
paper) in apparatus symbols. Ch. 14: **an LQR from scratch** for a bachelor reader: linearise along the orbit (62), the
cost (64), one dynamic-programming step gives the Riccati recursion (65), with Lall's EE363 lecture as the source (the slides carry Lall's name, not Boyd's; seam repair, 12 Dec).

**Must fix.**
- Sec. 22: **det J = 1 holds in (θ₂, L), not in (θ₂, p₁).** On the alignment strobe θ₁ = θ₂, the area form is dθ₂ ∧ dL;
  in (θ₂, p₁) the map keeps area with the weight ρ = 1 + ∂p₂/∂p₁ = Δ̇/θ̇₂, so det D𝒫 = ρ(x)/ρ(𝒫(x)), which is 1 at a fixed
  point; the trace test is therefore right for closed orbits. Correct form: "In the canonical coordinates (θ₂, L) the map
  keeps area, so its Jacobian has determinant 1; at a closed orbit the same is true in (θ₂, p₁)." (Audit 1.10.1;
  derivation check 2.6.1, checks R22a–c.)
- Sec. 22: "once p₁ matches, p₂ matches too" skips the second root: at θ = 0 the energy is quadratic in p₂, the roots are
  symmetric about p₂ = (3/8)p₁ for equal rods and have opposite signs of θ̇₂; add the sign argument (derivation check §2,
  sec. 22). DOP853, tolerance, finite differences: define in one line or move to appendix A.
- Sec. 18/19/23/28: **"neutral" vs "weakly unstable"**: one word, weakly unstable, Λ₊ = 1.01977 per lap (e-folding in about
  51 laps), too close to 1 for the trace test (derivation check 2.6.2). Sec. 28's "the 0.0017 is the numerical splitting"
  is an Inference: mark it. Monodromy, Jordan block, stable manifold: define at first use.
- Sec. 19: **"(section 27)" → the multipliers**, now `12:floquet` (audit 1.2.4).
- Sec. 23: Poincaré–Birkhoff gets SICM §4.5; "a cell of the video's grid": say which video or drop.
- Sec. 30: the factor 1/20 in the integral term of (59) explained or marked as a tuning choice; sec. 31: the weight 0.05 is
  a choice, say so (audit sec. 30–31).
- Sec. 32: Gramian, Riccati, dynamic programming explained, Lall's EE363 slides cited (audit sec. 32; derivation check §2, sec. 32).
- Sec. 34: `design()` out of the prose; ψ → Ψ, a, b → α₀, α₁, c_ψ → α_Ψ, k_ψ → Γ_Ψ; "rotating orbits" → turning rosettes.
- Part IV: P → L throughout; τ is the motor torque only; Q → **w** (check in `tools/fig13/catch_note_body.html` and the
  controller code, read only, whether (61) and (64) use the same weights, and say so); σ = ±1 dropped; E*, s* → E_B, **z**_B.
- Sec. 15–17: the third tip convention goes; the dashboard box uses ζ and the apparatus symbols of `notation.md`.

**Sources.** ChaosBook "Invariants" §5.3, §8.4 (marginal multiplier, pairs); Tong §4.2, §4.4; Sussman and Wisdom, SICM §4.5;
Åström and Furuta 1996, §3 (energy control), <https://www.control.utoronto.ca/~broucke/ece1653s/Intro/ast_fur96.pdf>;
S. Lall, EE363 "Linear quadratic regulator: discrete-time finite horizon", <https://ee363.stanford.edu/lectures/015_dlqr.pdf>
(read by part 4: slides 3, 14, 19, 20); Ott, Grebogi, Yorke PRL 64 (1990) 1196 (open overview: Wikipedia "Control of chaos").

**May assume.** (1.5)–(1.18), (1.19); `2:tip`, `2:sheet`; `4:strobe`, `4:return-map`, `4:pairs`, `4:liouville`;
`8:strikers` (two blows reach any strike); `9:fold`, `9:Lkept`; `11:lobe`, `11:closure`, `11:scaling`.

**Provides.** `12:shooting` ((50) in 𝒫 form); `12:area` (canonical (θ₂, L), ρ); `12:trace`; `12:floquet` (Λ±, with the
butterfly's numbers (56)); `12:pb` (Poincaré–Birkhoff); `13:strike` ((46), speeds −25.30, 74.59 rad/s, K = 410.38 J,
E_B = K = 410.38 J with V = 0 hanging; the page's 390.78 J is on the old zero, seam repair 12 Dec); `13:pinforce`; `14:power` ((57) dH/dt = τθ̇₁); `14:Lmotor` ((58)); `14:pump` ((59)); `14:Vdecay` ((60));
`14:distance` ((61)); `14:lqr` ((62)–(65)); `14:lock` ((66)–(69)).

---

### Part 5 · Long watches I and how the page computes (chapters 15 to 17, appendix A)

| Ch. | Title | File | Page sections |
|---|---|---|---|
| 15 | The parting time as a map | `chapters/15-parting-time-map.md` | 42, 43; run history to notes |
| 16 | Where the strikes sit among all motions | `chapters/16-wall-and-mirror.md` | 44 (wall part) |
| 17 | Why calm motions stay calm | `chapters/17-calm-motions.md` | 45, 46, 47, 48, 49 |
| A | How the page computes | `chapters/A-computing.md` | 11, 24 (method part), 35, 36, 52; 54 "why the clock was made finer" cross-cited |

**Must add.** Ch. 15: **the colour scale, stated once and the approved way**: logarithmic in time, yellow for the earliest
partings through orange and red to dark red for the latest, black for strikes not parted within the watch (project's
approved scale v2, 8 December; `part5.html` line 216 and the stations already describe it so). Appendix A: **one honest
table of integrators and steps** (live cells 1/4500 s; the 6.67 s glow map; the window map; the disc map 1/2400 s; the
controller 1.108 ms; the bench), each step settled **from the code that made it, by file and line, read only**; 64-bit
against 32-bit; the checks; where the data live (pointers only).

**Must fix.**
- Sec. 40/42/54 and the abstract: the colour scale (audit 1.2.1), owned here.
- **Sec. 41 vs 54 step size**: "every map used 0.05/120 s = 1/2400 s (or 2h)" against "the step of every earlier map,
  1/1200 s"; and sec. 11's 1/4500 s. Appendix A settles each from the code and states the result; chapters cite `A:steps`
  (audit 1.2.2; derivation check §2, "41 vs 54").
- Sec. 42: "the eye" → the window map; 42.13 % is of 8 294 400 strikes; 4 361 866 is the number followed past 95.8 s
  (`notation.md` §7, last note; the derivation check's table misattributes it). Run names A1, v3, v4, t1, f-eye1, f-eye2,
  "Kaggle T4" to the Data note (audit sec. 42). "Box dimension" before it is explained: point to ch. 19 or drop.
  Figure 42.1's caption says what the axes mean in physics, storage to the note.
- Sec. 43: film 14 shows ch. 16–17 before they are read: place the pointer after ch. 17, or say so; the film's 3-D wall
  needs its axes, units, which way is up and how colour relates to height stated in the caption (Numa's film rule).
- Sec. 44: (73) is (1.13) at θ₁ = 0 (say so); "leaf, book, wall" get one picture; the reversal's fixed set is four planes
  (cite (1.20)); page problem 3 ("the strikes, and only they") fixed: the strikes are one of the four fixed planes.
- Sec. 45: energy zero no longer changes silently (it is V = 0 hanging everywhere); X, Y → X̃, Ỹ; R → Rot₀ (read its angle
  from `part5.html`); S = (M⁻¹/2)^{1/2} → M^{−½}/√2 with the matrix square root explained; the area line: the ellipse
  **p**ᵀM⁻¹**p** = c has area πc√det M (derivation check §2, sec. 45).
- Sec. 46: **"box-counting" → the nearest-neighbour test**, slope of size 1/D: 0.94 (D ≈ 1.06, a curve) and 0.50 (D ≈ 2,
  an area) (audit 1.2.7; derivation check §2, sec. 46; `tools/fig13/kaggle_islands_film_data.py` lines 153–159). **"A closed
  loop means a second kept quantity"** → "the motion stays on a surface, as if a second quantity were kept": a KAM torus,
  not a global integral (cite `4:kam`). φ → χ; "Kaggle run fig-13-islands-film-data v4" to the note.
- Sec. 47: Maupertuis' principle gets the variation it rests on, or a precise pointer (Arnold §45; Casetti et al. §III.A.1).
- Sec. 48: J → ξ, K → κ, μ → ϑ, λ → (Hill) eigenvalue in words, 𝖬 → Φ_ξ; one sentence on "in two dimensions (81) is the
  twins' gap itself" (it is the component across the path, at fixed energy) (audit sec. 48).
- Sec. 54 "why the clock was made finer" and (92): the linear growth in t is an assumption, say so (appendix A).
- Page problems 4 and 5 of sec. 55 go to ch. 17.

**Sources.** Lamb and Roberts 1998 (abstract read); Arnold, *Mathematical Methods*, §45, §49 (as cited on the page);
Casetti, Pettini, Cohen arXiv:cond-mat/9912092 §III.A.1 eqs. (9)–(11), (27); ChaosBook "Invariants" (Hill, located);
Wikipedia "Minkowski–Bouligand dimension" (box counting, located); SICM §4.6 (KAM, located); Hairer, Lubich, Wanner,
*Geometric Numerical Integration* §IV.4 (located; read before citing).

**May assume.** (1.5)–(1.20); `2:sheet`, `2:sides`, `2:Kmin`; `4:floor`, `4:strobe`, `4:return-map`, `4:tori`, `4:twist`,
`4:kam`; `5:gap`, `5:lyapunov`, `5:tstar`; `6:thresholds`; `8:XY`; `9:chis`.

**Provides.** `15:scale` (the colour scale); `15:window` (the window map's shares, 4.68 % by 3 s … 42.13 % by 958 s;
median 5.76 s); `16:wall` (the sheet as the wall θ₂ = 0 of the book; the bowl `2:Kmin`); `16:islands-on-mirror`
(reversible maps: islands straddle the mirror line, Inference with Lamb–Roberts); `17:ellipse` ((76)); `17:dome` ((77));
`17:ruler` ((78)–(80)); `17:jacobi` ((81)); `17:beat` ((82), ϑ = 78.4°); `17:nn-test`; `A:steps` (the table);
`A:checks`.

---

### Part 6 · Long watches II, limits, equation to screen (chapters 18 to 21, appendix B)

| Ch. | Title | File | Page sections |
|---|---|---|---|
| 18 | High energy: the four trunks | `chapters/18-four-trunks.md` | 50 (process language removed) |
| 19 | A fractal border | `chapters/19-fractal-border.md` | 51 |
| 20 | The eye watched for an hour | `chapters/20-hour-watch.md` | 54 and "Play the hour back" merge (the block gets a number) |
| 21 | Limits and open questions | `chapters/21-limits.md` | 13, 38, 55 (limits), 24 ("not shown yet" part) |
| B | Equation to screen | `chapters/B-equation-to-screen.md` | 12, 37; interface text of 5, 11, 35, 53; the stations |

**Must add.** Ch. 18: **a source and a short argument for the layer-width law**: first-order theory gives a width
proportional to the shake ε ∝ 1/E; separatrix-chaos theory allows logarithmic factors, ε ln(1/ε), which make a fitted
exponent shallower than −1 (Inference from Soskin et al. and Shevchenko; derivation check §2, sec. 50). Ch. 19: the one
line behind γ = 1 − D_cut for "a fractal set of points times a line" (audit sec. 51); uncertainty written f(υ) ∝ υ^γ
with υ the shift of a strike on the map grid, not the twins' gap d₀ (`notation.md`; corrected in the seam repair, 12 Dec). Ch. 20: one sentence on the half-cell shift of the grid (91):
823 471 points, a centred grid would hold 823 592 (derivation check §2, sec. 54). Appendix B: every figure and station:
what each mark is, its axes and units, and the colour scale by citation of `15:scale`.

**Must fix.**
- Sec. 50: "Christmas tree" used as a name before the picture is shown; runs r1, r200, w1 and "the session 'the edges of
  the Christmas tree'" to the Data note; (83)–(84) cite `8:XY` and `9:chis` instead of restating; φ → χ, w(E) → χ_w(E);
  three topics (the tree, the 60° trunks, the width law) each get a heading. "Excluded by 6.3 standard errors" stays,
  with σ never used for a standard error.
- Sec. 51: α → γ; z3, z4 → "coarse" and "fine" windows, run names to the note; "the tree's calm island" located on the tree.
- Sec. 54: the eye → **the disc map** (16.93 % by 3900 s), never compared with the window map's 42.13 % without saying they
  are different sets (audit 1.2.5); the history of the run (cloud computer, Kaggle, GitHub, 11-hour guard) to the note;
  (93) g = ∇H written out, its factor without a letter; (94) k* → n*; R = √600 J → √E_max; (92) "∝ t Δt⁴" with the linear
  growth in t marked as an assumption; step size cites `A:steps`.
- "Play the hour back": the colour sentence cites `15:scale`; the block becomes numbered.
- Sec. 38 "Shiriaev and co-workers" needs a real reference (find it with `web-tool-ladder`, free tools only; if none can be
  opened, say "reference not found" rather than citing from memory). It goes to ch. 21 and appendix C (part 1 owns C:
  report the reference in your final message so it can be added). Found by part 6 and added to C in the seam repair:
  Shiriaev, Freidovich, Gusev, Proc. ACC 2009, St. Louis, p. 3039.
- Sec. 13, 38, 55, 24: one list of limits for the whole story, each limit with the chapter it belongs to.
- Page problems 6, 7, 8 of sec. 55 go to ch. 18, 19, 20.
- Appendix B: sec. 12's mirrored backward passes stated (derivation check §2, sec. 12); "Press Energy limits", the shape
  station, `Run.prototype.ctrl`, `PEND.design()` as interface text here, not in the physics.

**Sources.** Soskin, Mannella, Yevtushenko arXiv:0711.4827 (abstract and introduction read); Shevchenko arXiv:1312.7099
(abstract read); Dullin 1994; Cabrera, Leonel, Marti arXiv:2312.13436; Grebogi, McDonald, Ott, Yorke, Phys. Lett. A 99, 415
(1983) and Wikipedia "Uncertainty exponent"; Hairer, Lubich, Wanner §IV.4 (located).

**May assume.** (1.5)–(1.20); `2:sheet`, `2:tip`; `4:strobe`, `4:twist`; `5:gap`, `5:lyapunov`, `5:tstar`; `8:XY`;
`9:fold`, `9:chis`, `9:separatrix`, `9:epsilon`; `15:scale`, `15:window`; `17:nn-test`; `A:steps`.

**Provides.** `18:tree`; `18:width` ((85)); `19:uncertainty` ((86)–(87)); `20:grid` ((91)); `20:error` ((92));
`20:projection` ((93)); `20:tstar` ((94)); `20:disc` (the disc map's shares); `B:figures`.

---

## 4. Where `outline.md` was ambiguous, and how this file resolves it

1. **How many chapters.** The outline's table runs 0 to 21 (22 units) while its prose says "21 chapters"; the README says
   22. Resolved: chapter 0 is the opening, chapters 1 to 21 the story, A to C the appendices, as the coordinator's brief
   reads it.
2. **Where the strike is derived.** The outline puts "impulse → momentum jump" in chapter 2, but the approved sample derives
   the strike (1.16) and its energy (1.17) in chapter 1. Resolved: they stay in chapter 1; chapter 2 builds the sheet, the
   tip drawing, the ellipse and the cheapest strike on them.
3. **The energy zero.** The outline says "zero of V with both rods hanging"; the sample has V = −19.6 J hanging. Resolved:
   V = 0 hanging (`notation.md` §3), applied to the sample by part 1.
4. **The symmetries.** The outline puts the mirror and time reversal in chapter 1 and the reversible-map argument in
   chapter 16. Resolved: chapter 1 states both and the four fixed planes (1.19)–(1.20); chapter 16 uses them.
5. **Section 28 is split three ways** (stability in 12, target in 14, butterfly in 13). Resolved: chapter 12 owns Floquet
   theory and works the butterfly's multipliers (56) as its example (`12:floquet`); 13 and 14 cite it.
6. **Section 24** appears in chapter 21 ("not shown yet") and in appendix A (method). Resolved: its open items go to 21,
   its method to A.
7. **Section 55** is split: limits to chapter 21, sources to appendix C, its eight problems to the chapters they exercise
   (problem 1 → ch. 5, 2 → ch. 2, 3 → ch. 16 with the four-planes fix, 4 and 5 → ch. 17, 6 → ch. 18, 7 → ch. 19,
   8 → ch. 20).
8. **The colour scale** is described in sections 40 and 54 and in the stations. Resolved: chapter 15 owns it; chapter 5
   (the stopwatch picture of sec. 40) and chapter 20 cite it.
9. **Normal modes**: chapter 3 (new) and chapter 10 (section 53, (90)). Resolved: chapter 3 derives them for any rods;
   chapter 10 evaluates them on the curve μλ = 1 and cites `3:modes`.
10. **Section 12** (equation to screen) goes to appendix B, but it holds the only definition of the Poincaré section.
    Resolved: chapter 4 defines the strobe; appendix B describes the picture and its mirrored backward passes.
11. **The draft table's letters.** The outline's draft notation (μ_m, λ_l, μ_b, P→L, T₀, 𝒦, ξ, ϑ) said "the exact letters
    are for the rewrite threads to settle". Resolved in `notation.md`: plain μ and λ (every other μ and λ is renamed, so
    no subscript is needed, and they match the shape station's bars), I_b for the bend inertia (one family of inertias),
    t₀ for the time unit (one family of times), κ for curvature (no calligraphic K beside K), ξ and ϑ as proposed.

## 5. Style sheet (distilled from `sample-machine.md`)

**Order inside a chapter** (sample §1.1 to §1.11):
1. **The picture**: an everyday, bodily experience first (the swinging leg, the door pushed near its hinge), in a short
   paragraph, then one sentence linking it to the pendulum.
2. **The model**: every assumption stated (rigid rods, frictionless pins, no drag, g = 9.8 m/s²), every symbol defined at
   first use in bold, the sign conventions said once.
3. **The algebra, one operation per step**, each named in words: "Differentiate in time", "Square it", "by the addition
   formula", "Add (1.3) and (1.4) and sort by…". No "clearly", no "it can be shown". A step a student might doubt is shown
   (the inverse of a 2 × 2 matrix; why det M > 0).
4. **Meaning after each result**: one or two sentences on what the new quantity is physically ("Each of the three numbers
   is an inertia… C, the tie, exists only because the lower rod hangs from a moving point").
5. **General first, equal rods second**: the formula for any rods, then the equal-rod numbers (A = 4/3, B = 1/3,
   C = 1/2 kg·m²).
6. **Why it holds, in one sentence** after the main result.
7. **Checks**: units; a conservation law; a limit (C = 0, g = 0); each in two to four lines.
8. **Worked example, checked two ways**: the same number by two routes (K by (1.18) and by ½**p**·θ̇: both 32.15 J), and the
   physical reading of a sign (the upper rod starts backwards).
9. **Key result** box: the chapter in three to five lines, with equation numbers.
10. **Problems**: two to four, with answers or with where the answer is checked.

**Writing.** Short sentences, everyday words, no question-and-answer format. Metric units with a space (19.6 J, 9.8 m/s²);
thousands with a thin space (921 600). Equations numbered (chapter.n) with `\tag`. Heavier parts carry ★ in the heading
and can be skipped (say so in chapter 0). Physics in the text, apparatus in the "Data and checks" note.

**Sources.** Cite at the point of use, in brackets, with the exact place: "König's theorem [Tong, *Classical Dynamics*,
§3.3, eq. (3.30)]". Only sources you opened and found at that place; otherwise write "[source needed]" (the sample did
exactly this). Every chapter ends its draft with "Sources used" (full reference, link, read or located).

**Claims.** Algebra needs no label. Any claim beyond algebra is Fact (with a handle: a file and line, a JSON key, a link),
Inference (the reasoning shown) or Opinion; measured numbers are Facts copied from the page with its handle.

**Draft header** (top of every chapter file):

```
Chapter NN · Title · Part P
Draws on: page sections …
Fixes: audit §…, derivation-check §…
Provides anchors: …
Notation added: … (or none)
Open: … (anything not settled)
```

## 6. After the parts

Not part of any rewrite thread (Opinion, for the coordinator): an assembly step replaces anchors by numbers, merges the
"Notation added" notes into `notation.md` and the "Sources used" lists into appendix C; then the cold-read thread of the plan
reads the whole draft as a student would. The live page changes only after Numa has judged the drafts.
