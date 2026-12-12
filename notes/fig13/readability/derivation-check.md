# Fig. 13: every derivation checked against an independent rederivation and outside sources

Thread "Check every Fig. 13 derivation against sources", 11 December 2026. Read-only: nothing on the page, its sources or
the site was changed, nothing was simulated, rendered or run on Kaggle.

Page checked: <https://phyeinusul.com/simulations/momentum-spirographs.html> as built on `main` at 082971f
(`public/simulations/momentum-spirographs.html`, made by `tools/fig13/build_page.py` from five sources:
`tools/fig13/fig13_note.html` (Part I, sections 1–14), the butterfly note `tools/fig13/butterfly_note.html` (Part II,
15–25), `tools/fig13/catch_note_body.html` (Part IV, 26–39) and `tools/fig13/organiser/part5.html` (Part V, 40–55)).
55 sections, 94 numbered equations.

Labels, as everywhere in these notes: **Fact** (with a handle you can check), **Inference** (my reasoning from facts,
shown), **Opinion** (my judgement).

## 0. Summary: what is wrong, first

**Wrong (two items).**

1. **Section 9, a wrong cross-reference.** "λ is the length ratio, not the eigenvalues λ± of section 6." The eigenvalues
   λ± are in section 7, equation (12). Fact: the sentence is in section 9 of `tools/fig13/fig13_note.html`; (12) is in
   section 7 (check `(12)` in `check_derivations.out.txt`).
2. **Section 5, an overstated physical claim.** "On this map chaos appears only where a rod can go over the top: as long as
   both rods only rock about the bottom … the twins stay together", and the key result "Below 9.8 J (the pupil) no strike
   is chaotic". As a statement about the pendulum this is false, and the page itself contradicts it:
   - Fact: Rafat, Wheatland and Bedding, *Dynamics of a double pendulum with distributed mass*, Am. J. Phys. 77 (2009),
     open at <https://arxiv.org/abs/0812.0393>, section V: for their compound pendulum the first chaotic orbits appear at
     about E = 4 to 4.5 (in their units), below the energy E1 = 16.97 at which the outer plate can turn over, and
     "global chaos is achieved at energy E ≈ 25 … less than E2 = 37.95 … even without the rotation of the inner plate".
   - Fact: the page's own section 54 says that points parting between 10 and 100 s include "some of them below 9.8 J".
   - Correct form: "On this map, which watches each strike for 6.67 s, no strike below 9.8 J counts as chaotic." Drop
     "only where a rod can go over the top" as a cause. Inference: small chaotic layers exist below 9.8 J, but they are thin
     and slow, so a 6.67 s watch with a 10⁻⁴ rad twin does not see them.

**Contradictions and unclear statements** (details in section 2): the butterfly is "neutral" in one place and "weakly
unstable" in three others; the step size of "every earlier map" is given as 1/2400 s (section 41) and 1/1200 s (section 54);
section 46 calls a nearest-neighbour test "box-counting" and says "an area scores 0.5"; section 46 says a closed loop
"means a second kept quantity"; section 22 "once p₁ matches, p₂ matches too" skips the second root; section 22 det J = 1 is
stated for (θ₂, p₁), which is not a canonical pair; section 44 says the fixed set of the time reversal is one plane, it is
four; section 40 describes the colour scale backwards; "the eye" names two different sets (sections 42 and 54); the tip is
written in three conventions; many letters carry two to four meanings.

**Correct.** Every one of the 94 numbered equations that can be derived was derived again and agrees with the page: 140
SymPy checks, 0 failures (Fact: run the command in section 1). The equations that are definitions, design choices or
measurements are listed in section 3 with what they rest on.

**Not checkable here.** Measured numbers (shares of parted strikes, parting times, tables of runs, catch statistics,
film timings) need integration or the stored data, which this thread was not allowed to run. Their handles are the files
the page cites; section 4 lists them.

## 1. Method, and how to rerun it

- Each equation was derived again from its stated starting point with SymPy, exactly (rationals, symbols) where possible,
  never by reading the page's code or data. The script prints one line per check and exits with 1 on any failure.
- Rerun: `pip install sympy numpy && python3 notes/fig13/readability/check_derivations.py`
  (SymPy 1.14.0, NumPy 2.5.3; about 20 s). Output of 11 December: `notes/fig13/readability/check_derivations.out.txt`.
- Sources: free web tools only (WebSearch, TinyFish fetch), by the skill `web-tool-ladder`; no Firecrawl. Every source
  named "read" below was opened and the cited place found in it. Places I located but did not read are marked so.
- Tags in the tables, e.g. `(13)b`, are the first column of the script's output.

## 2. Section by section

Verdicts: **C** correct; **C−** correct, steps missing (listed); **U** unclear or ambiguous; **W** wrong; **N** could not
check here. "Own" means the result is the project's own; then I say what it rests on.

### Part I, the sheet of strikes (sections 1–14)

| Sec | Item | Check tag | Verdict | Steps the reader needs / note | Outside source |
|---|---|---|---|---|---|
| 2 | (1) T, V of two rigid rods; A = 4/3, B = 1/3, C = 1/2 kg m², U₁ = 14.7 J, U₂ = 4.9 J | (1,2), (1)n | C− | T is stated. Missing: centres of the rods, König's split T = ½mv_c² + ½I_cθ̇², I_c = ml²/12, the cross term via cos(θ₁−θ₂). The sample rewrite (sample-machine.md) supplies all of it, checked below. | Heyl, *The Double Pendulum Fractal* (2008), eq. 4 (same A, B, C form), <https://www.famaf.unc.edu.ar/~vmarconi/fiscomp/Double.pdf>; Rafat et al., arXiv:0812.0393, eqs. 1–3; Tong, *Classical Dynamics*, §3.3 eq. (3.30) (T = ½MṘ² + ½ωIω), <https://www.damtp.cam.ac.uk/user/tong/dynamics/three.pdf> |
| 2 | (2) momenta p = Mθ̇ | (3a) | C− | Missing: p_i = ∂ℒ/∂θ̇_i written out, and what p₁+p₂ and p₂ are (angular momenta about the pin and about the elbow). | Heyl eqs. 5–6; Tong §4.1 |
| 2 | (3) Hamilton's equations | (3a), (3b), (3s) | C− | "Solving for the angular speeds and writing H … gives" skips the inversion of M, the positivity of AB − C²cos²Δ, and ∂H/∂θ = −∂ℒ/∂θ. | Heyl eqs. 7–10; Tong §4.1 |
| 2 | strike rule Δp_i = Ĵ ∂x/∂θ_i | S1.16 | C− | Stated as "the rule". Missing: generalised force Q_i = F·∂r/∂θ_i, integrate over the blow, the ℒ-term vanishes as ε → 0. | LibreTexts, Cline, *Variational Principles in Classical Mechanics*, §6.12 "Impulsive forces", eq. 6.79 |
| 2 | (4) strike energy K = (Bp₁² − 2Cp₁p₂ + Ap₂²)/2(AB−C²) = 6/7 p₁² − 18/7 p₁p₂ + 24/7 p₂² | (4), (4)n | C− | K = ½pᵀM₀⁻¹p and the inverse of M₀; two lines. | Heyl eqs. 5–7 give the same quadratic form; Rafat et al. eq. 3 |
| 3 | (5) tip position; mirror symmetry (θ, p) → (−θ, −p) | (3s) | C | | Tong §2.4 (symmetries) |
| 4 | (6) colour by d = 1000^(−v); 16 000 steps of 0.417 ms = 6.67 s | (6), (6)s | C | | |
| 4 | 1 ms blow, error "< 4.3 × 10⁻⁵" | note after (9)a | C− | The bound holds (my estimates 1.1 × 10⁻⁵ if the speeds are reached at once, 3.5 × 10⁻⁶ for a linear ramp) but the blow's shape is not stated. Say which shape the bound assumes. | |
| 4–5 | (7) thresholds 9.8, 29.4, 39.2 J | (7) | C− | Missing: "raising rod i from down to up changes cos θ_i from 1 to −1 and costs 2U_i"; and that these are necessary, not sufficient, energies. | Heyl eq. 12 (flip energies; the lower rod needs less) |
| 5 | pupil semi-axes 5.49, 1.57; Example 5.1 | (5.), Ex5.1 | C | | |
| 5 | "chaos only where a rod can go over the top", "below 9.8 J no strike is chaotic" | — | **W** | See section 0, item 2. | Rafat et al., arXiv:0812.0393, §V |
| 6 | dL/dt = gravity torque only | (6)L | C− | One line: add the two ṗ equations, the C terms cancel. | Rafat et al. §III.B ("no torque … total angular momentum is conserved") |
| 6 | (8) fold condition K > L²/2I_f, I_f = A + B − 2C = 2/3 | (8)If, (8) | C− | Why I_f is the inertia of the folded pendulum: e = (1,1) at Δ = π, I_f = eᵀM(π)e. | Own; rests on (6)L and energy |
| 6 | (9) lines p₁ = (19 ∓ 4√21)p₂, 1.53° and 56.19° | (9), (9)a | C | | Own |
| 6 | cell count: 60 lobes, 38 rings, 2 pupil | (6)c | C | | Own |
| 7 | (10)–(14) speeds, strike examples, G = M₀⁻¹/2, eigenvalues (15 ± 9√2)/7, tilt 22.5°, axis ratio 3.49, α = 138.59° | (10)–(14), (10)v, (10)u, (11), (12), (13), (13)b, (14), (4)e | C | λ± named here; section 9 wrongly points to section 6. | Principal axes of a quadratic form: any linear-algebra text; Tong §2.6 (normal modes use the same diagonalisation) |
| 7 | (15)–(19) spin/fold coordinates; I_s = 8/3, μ = 7/96, p_Δ = (11p₂ − 5p₁)/16 | (16-17), (17), (18), (19) | C− | The choice a = −(B+C)/I_s that kills the cross term deserves its one line of algebra. | Own; standard idea: centre-of-mass / relative coordinates (Tong §2.5) |
| 7 | (20) K = L²/2I_s + p_Δ²/2μ for any A, B, C | (20), (20)Y | C | | Own |
| 7 | (21)–(24) straightening map T, TᵀT = G, det T = 3/√7, rotation Q of −62.11° | (21), (21)G, (22), (22)g, (Q), (23), (24), Pr13.6 | C | | Own; rests on (20) |
| 7 | (25)–(28), Example 7.1, elbow motor, C = 0 | (25), Ex7.1, Ex7.1p, (26), (27), (28) | C | | |
| 8 | (29)–(33) energy in (θ₁, Δ), μ(Δ), I(π) = I_f, streaks at exactly ±60° from pure spin | (29), (30), (30)L, (31), (31)0, (32), (33), (33)L | C | A strong result: the two lines (9) are the rays ψ = ±60°, exactly, because I_s/I_f = 4 for equal rods. | Own; rests on (8) and (20) |
| 8 | Example 8.1 and the turning bend | Ex8.1, Ex8.1b | C | | |
| 9 | (34)–(41) dimensionless μ, λ; thresholds, a, tilt, cos²α = I_f/I_s, 25-entry table of α, λ_max, worked example | (35)–(41)+, Ex9 | C− | "Setting the derivative to zero gives P = 2μλ²" skips the derivative; tan 2θ = 2C/(A−B) is stated without the diagonalisation. | Dimensionless Hamilton equations of the double pendulum: Jiménez-López and García-Garrido, arXiv:2403.07000 (read: abstract and set-up only) |
| 9 | "not the eigenvalues λ± of section 6" | — | **W** | Section 7. | |
| 12 | Poincaré section that mirrors backward passes to (−θ₂, −p₂) | — | U | Mirroring the backward passes lays an orbit and its mirror image on one plot. Say that this is what the picture shows, or show only one direction. | Poincaré sections: ChaosBook (Cvitanović et al.), <https://chaosbook.org>, chapter "Invariants" (read) and its chapter on Poincaré sections (located) |

### Part II, the butterfly (sections 15–25)

| Sec | Item | Check tag | Verdict | Note | Source |
|---|---|---|---|---|---|
| 15–17 | (42)–(45) tip as z = x + ih, rotation on screen | (44), (45) | C | Three conventions for the tip, see section 2.6. | |
| 18–19 | butterfly speeds −25.30, 74.59 rad/s; K = 410.38 J; E* = 390.78 J; two blows (12.21, −8.65); gravity 1/20.9 of K | (46), (46)K, (19)b, (19)g | C | | Own |
| 18, 19, 28 vs 23 | butterfly "weakly unstable" (multiplier 1.0198 per lap) vs "neutral" (trace 2.000) | (23)tr, (56)m | U | Same numbers: 1.01977 + 1/1.01977 = 2.00038, "2.000" by the 0.01 rule of section 22, unstable by (56). Use one word: "weakly unstable, too weakly for the trace test of section 22 to see". | |
| 19 | "an error grows by 1.0198 (section 27)" | — | W (minor) | The multipliers are in section 28, (56). Found by the readability audit; confirmed. | |
| 20 | (47) e^{iθ₁} + e^{iθ₂} = 2cos(Δ/2)e^{iψ} with Δ = θ₁ − θ₂ | (47) | C | Δ has the opposite sign to Part I (Δ = θ₂ − θ₁). | |
| 20 | (48) δ/2π = q/k closure condition | — | C (definition) | | |
| 21 | (49) fold cost, = (8) | (49)E, (49), (24)e | C | "every term of the kinetic energy scales with λ²": add one line, the equations are homogeneous of degree 2 in time derivatives, so θ(λt) solves them at λ²-scaled energy. | Tong §2.4 (scaling symmetry is not stated there; this is a one-line derivation) |
| 22 | (50) "once p₁ matches, p₂ matches too" | (50) | C− | At θ = 0 the energy is quadratic in p₂: with p₁ fixed it allows p₂ and p₂′ = ¾p₁ − p₂ (the roots are symmetric about p₂ = 3/8 p₁, opposite signs of θ̇₂). Add the sign argument that picks the right root. | Own |
| 22 | Example 22.1, E = 689.02 J = 17.58 × 39.2 J | Ex22.1 | C | Closure to 1.8 × 10⁻¹¹: N. | |
| 22 | det J = 1 on the section (θ₂, p₁) | R22a–c | U | See 2.6.1. The statement is not true in general in these coordinates; the stability test is still right at fixed points. | ChaosBook, "Invariants", §5.3 (marginal multiplier from energy) and §8.4 (pairs of multipliers); Tong §4.2 (Liouville), §4.4 (canonical transformations) |
| 23 | Poincaré–Birkhoff: closed orbits come in stable/unstable pairs | — | C− | No source on the page. | Sussman and Wisdom, *Structure and Interpretation of Classical Mechanics*, §4.5 ("typically … half linearly stable and half linearly unstable"), open online (MIT Press, 2nd ed.) |
| 18–24 | garden tables, traces 1.96 and −14.8, closure errors | — | N | Measured. | |

### Part IV, the catch (sections 26–39)

| Sec | Item | Check tag | Verdict | Note | Source |
|---|---|---|---|---|---|
| 27 | (51) ℒ, (52) A, B, C, (53) H by Legendre transform, (54) with torque τ | (53), (52) | C | (51) restates (1); (54) is (3) with τ on p₁. The Lagrangian should appear in Part I (readability audit 1.3). | Tong §2.1 (Hamilton's principle, Euler–Lagrange), §4.1 (Legendre transform, Hamilton's equations) |
| 28 | (55) the butterfly orbit closes, T = 2.659405 s | — | N | Needs integration. | |
| 28 | (56) multipliers 1.01977 and 0.98062 multiply to 1; 587 laps, 26 min from 10⁻⁶ to 0.1 | (56), (56)m | C | | ChaosBook "Invariants" §5.3, §8.4 |
| 29 | (57) dH/dt = τθ̇₁, (58) dP/dt = τ − U₁sinθ₁ − U₂sinθ₂ | (57), (58) | C | | Åström and Furuta, *Swinging up a pendulum by energy control*, IFAC 1996, §3 "Energy control", <https://www.control.utoronto.ca/~broucke/ece1653s/Intro/ast_fur96.pdf> |
| 30 | (59) control law (design), (60) V = (E − E*)²/2 decreases | (60) | C | (59) is a design choice, (60) proves its energy part. | Åström and Furuta §3 |
| 31 | (61) weights; mirror butterfly with −τ | (61), (31)m | C | | |
| 32 | (62) linearisation, (63) controllability Gramian, (64) cost, (65) periodic Riccati recursion | (65)K, (65)P | C | (62)–(64) are definitions; (65) checked by one dynamic-programming step. | Boyd, EE363 lecture "Discrete-time LQR", <https://ee363.stanford.edu/lectures/015_dlqr.pdf> (located, not read whole) |
| 34 | (66) fitted model, (67) a, b, (68) steering law, (69) ψ̇ = −k_ψψ | (67), (69) | C | (66), (68) are model and design choices. | Own |
| 35–36 | strike direction keeps K (dK/dp = θ̇), problem of section 38 (E = 18.11 J, 372.7 J, 0.62 s at 600 W) | (34)c, Pr38 | C | | |
| 36 | catch rates, hold times, forces (pin force 4.3 kN), tables | — | N | Measured; handles in the page's Fact notes. | |
| 39 | OGY named | — | C (citation only) | | Ott, Grebogi, Yorke, PRL 64 (1990) 1196 (not open); open overview: Wikipedia "Control of chaos" |

### Part V, the parting time (sections 40–55)

| Sec | Item | Check tag | Verdict | Note | Source |
|---|---|---|---|---|---|
| 40 | colour scale "dark red … through orange, to a pale yellow for one that holds 958 s" | — | **U (contradiction)** | The approved scale v2 is yellow = earliest, dark red/black = latest (project memory, 8 December; section 54's "In the first second a few points light up, yellow", `part5.html` line 216). Section 40 describes the old, reversed scale. Confirmed from the readability audit. | |
| 41 | (70) τ = √(l/g) = 0.31944 s; 100 τ … 3000 τ; (71) ln 1000 = 6.908, 8.3 s, e^0.6 = 1.82; (72) twist δφ grows linearly | (70), (71) | C | (72) is the standard action-angle shear. "Largest Lyapunov exponent" needs its limit definition. | Tong §4.5 (action-angle variables); ChaosBook chapter "Lyapunov exponents" (located) |
| 41 vs 54 | step h = 0.05/120 s = 0.417 ms "(or 2h)" vs "the step of every earlier map, 1/1200 s" | (6)s, (92) | **U (contradiction)** | 0.05/120 s = 1/2400 s. Section 54 says 1/1200 s was the earlier step and 1/2400 s new. Both cannot be true; and section 11 names a third step, 1/4500 s. The data files must decide (N here). | |
| 42 vs 54 | "the eye": the window map, 8 294 400 strikes of the sheet window, 42.13 % parted by 958 s (section 42; corrected in the seam repair, 12 Dec: the 4 361 866 first written here are the strikes still together at 95.8 s that were followed on to 958 s, not the base of the 42.13 %) vs 823 471 points of a disc to 600 J, 16.93 % by 3900 s (section 54) | (91) | U | Two different sets under one name; a reader compares the percentages. Fact: both numbers in the page text. Name them differently. | |
| 44 | (73) leaf energy, roots split by the sign of θ̇₁; (74) θ̇₁ = 12/7 p₁ − 18/7 p₂; (75) K_min = 3/2 p₂² | (73), (74), (75) | C | | |
| 44 | reversal R: (θ, p, t) → (−θ, p, −t) maps solutions to solutions | R | C | | Lamb and Roberts, *Time-reversal symmetry in dynamical systems: a survey*, Physica D 112 (1998) (abstract read at <https://www.imperial.ac.uk/~jswlamb/papers/survey.abs>) |
| 44 | "Its fixed points, the states with θ = −θ, are exactly θ₁ = θ₂ = 0" | R44 | **U (inexact)** | Angles live on a circle: θ = −θ (mod 2π) also at θ = π. The fixed set is the four planes (θ₁, θ₂) ∈ {0, π}²; the strikes are one of them. On the leaf the mirror lines are θ₂ = 0 and θ₂ = π. The paragraph's conclusion stands. Confirmed from the readability audit. | |
| 45 | (76) det M = 4/9 − ¼cos²Δ ∈ [0.194, 0.444], tilt ≤ 22.5°, ellipse area 2π(E−V)√det M; (77) X² + Y² + Z² = E | (76), (76)t, (76)a | C− | Add the one line: the ellipse pᵀM⁻¹p = c has area πc√det M. Energy zero changes silently to V = U₁(1−cosθ₁) + U₂(1−cosθ₂). | |
| 46 | "box-counting test … 0.94 … (a curve scores 1) and 0.50 … (an area scores 0.5)" | R46 | **U (misnamed)** | The code (`tools/fig13/kaggle_islands_film_data.py` lines 153–159, function `nn_slope`) fits the slope of ln(median nearest-neighbour gap) against ln N. For N dots spread over a set of dimension D the gap scales as N^(−1/D), so the slope is 1/D: 1 for a curve, ½ for an area. It is not box counting, whose value for an area is 2. Correct form: "a nearest-neighbour test: the gap between dots shrinks as N^(−1/D); slope 0.94 (D ≈ 1.06, a curve) and 0.50 (D ≈ 2, an area)". | Box-counting dimension: Wikipedia "Minkowski–Bouligand dimension" (located) |
| 46 | "a closed loop means a second kept quantity" (Liouville–Arnold) | — | U (overstated) | The double pendulum is not integrable; there is no global second integral. A closed loop on the section is a KAM torus. Correct form: "the motion stays on a surface, as if a second quantity were kept". | Tong §4.5 (Liouville–Arnold, integrable systems); SICM §4.6 (KAM, located) |
| 47 | (78) p·θ̇ = 2T; (79) p·dθ = √(2T) dl; (80) Jacobi metric g_J = 2(E − V)M | (78), (79) | C | Clear, complete algebra; model for other sections. | Casetti, Pettini, Cohen, *Geometric approach to Hamiltonian dynamics and statistical mechanics*, Phys. Rep. 337 (2000), arXiv:cond-mat/9912092, §III.A.1 eqs. (9)–(11) |
| 48 | (81) Jacobi equation; (82) arccos(0.201) = 78.40°, problem 78.46° | (82) | C | | Casetti et al. eq. (27); Hill's equation and Floquet: ChaosBook "Invariants" (located) |
| 50 | (83) X, Y as (21); (84) cos²φ = ¼ at 60°, 120°, 240°, 300°; (85) 6.38σ, 2^−0.866 = 0.549 | (83), (84), (85) | C | | |
| 50 | "first-order theory: width ∝ ε" of the chaotic layer | note after (85) | C− (Inference) | Theory of separatrix chaos: the layer width in energy can exceed the simple estimate by logarithmic factors. That supports the page's own suspicion of a "logarithmic correction". Inference: a width ε ln(1/ε) makes the fitted exponent shallower than −1. The problem's two answers (0.0655° by (85), 0.0342° by 1/E) show how much the exponent matters. | Soskin, Mannella, Yevtushenko, arXiv:0711.4827 (abstract and introduction read); Shevchenko, arXiv:1312.7099 (abstract read) |
| 51 | (86) D = 2 − α, problem 4.67 × finer, Cantor ln 2/ln 3 = 0.6309; (87) D = 1.55 ± 0.05 | (86), (86)c | C | (87): α is measured (N). | Wikipedia "Uncertainty exponent" (D₀ = N − γ; Grebogi, McDonald, Ott, Yorke 1983) |
| 53 | (88) μλ = 1 ⇔ m₂l₂ = m₁l₁; (89) A, B, C, U on that curve; top energy 2 + 2s; (90) normal-mode frequencies, roots for s = 1, ¼, 4 | (89), (89)e, (90)a, (90), (90)r | C | | Tong §2.6.1 (small oscillations of the double pendulum) |
| 54 | (91) grid of 823 471 points | (91) | C | The grid runs from −R + 2R/1024 to +R, shifted half a cell; a centred grid would hold 823 592. Fine, worth one sentence. | |
| 54 | (92) 9 360 000 steps of 1/2400 s = 3900 s, error ∝ h⁴; (93) energy projection; (94) t* = k*/2400 s | (92), (93) | C | (93): one projection step leaves H − E₀ of second order (checked on a test function). | Hairer, Lubich, Wanner, *Geometric Numerical Integration*, §IV.4 (projection methods) (lecture notes located at <https://courses.cs.washington.edu/courses/cse590b/02au/hairer2002.pdf>, not read whole) |
| 42–55 | shares parted, parting-time curves, film data, run times | — | N | Measured. | |

### 2.6 Notes behind the U and W verdicts

**2.6.1 Section 22, det J = 1 (relayed from the readability audit; independently checked: true).**
The change of variables (θ₁, θ₂, p₁, p₂) → (θ₁, Δ = θ₂ − θ₁, L = p₁ + p₂, p₂) keeps p·dθ: p₁dθ₁ + p₂dθ₂ = L dθ₁ + p₂ dΔ
(check `R22a`). So (θ₁, L) and (Δ, p₂) are canonical pairs. On the alignment section Δ = 0 (where θ₁ = θ₂) the area form
is dθ₂ ∧ dL. With p₂ fixed by the energy, p₂ = p₂(θ₂, p₁), one has dL = (1 + ∂p₂/∂p₁)dp₁ + (∂p₂/∂θ₂)dθ₂, so in (θ₂, p₁)
the kept area carries the weight

  ρ = 1 + ∂p₂/∂p₁ = 1 − θ̇₁/θ̇₂ = Δ̇/θ̇₂ (check `R22b`; e.g. ρ = 4 at p = (3, 1), `R22c`).

Hence det J = ρ(x)/ρ(F(x)) in (θ₂, p₁), which is 1 at a fixed point F(x) = x. The trace is unchanged by the smooth change
of coordinates at a fixed point (similar matrices). So the stability test of the page is right, but the sentence "Its
Jacobian J has determinant 1, because Hamiltonian motion keeps phase-space area" holds only in (θ₂, L), or at fixed points.
Sources: Tong §4.4 (canonical transformations keep the symplectic form), §4.2 (Liouville). Correct form: "In the canonical
coordinates (θ₂, L) the map keeps area, so its Jacobian has determinant 1; at a closed orbit the same is true in (θ₂, p₁)."

**2.6.2 Sections 18/19/23/28, neutral or unstable.** Same orbit, same multiplier 1.01977. The trace test of section 22
(|tr J| within 0.01 of 2 → "neutral") classifies it as neutral; the multiplier says unstable, slowly (e-folding in 51 laps).

**2.6.3 Section 44, fixed set of R.** Check `R44`. The conclusion (strikes are R-symmetric, hence islands straddle the
mirror line) is unaffected.

## 2.7 Notation that clashes (Fact: page text; the readability audit's table has the same and more)

| Letter | Meanings on the page |
|---|---|
| μ | mass ratio m₂/m₁ (section 9); fold inertia (18); Floquet multipliers (28); turn angle in (82) |
| λ | eigenvalues λ± (12); length ratio (9); time scaling (21); multipliers |
| α | 138.6° (14); line angle (9); kick direction (21); uncertainty exponent (86) |
| φ, ψ | spin angle (17); ring angle (Part V); rhythms (41); angle from spin ψ (8) also called α (9) and φ (50); mean angle (20) |
| Δ | θ₂ − θ₁ (Part I) vs θ₁ − θ₂ (section 20) |
| K | strike energy; curvature (81); feedback gains (65); number of lobes |
| a | weight in (17)/(39); gains in (66) |

The tip is written three ways: (5) y = l cos θ positive downwards; (44) z = x + ih, h up; (47) complex number with the
real axis down. All three are consistent (checked `(44)`, `(47)`), but a reader must translate each time.

## 3. Numbered equations that are definitions, design choices or measurements

Not "derived", so not "checked" in the sense above; each rests on what is listed.

- Definitions: (42), (43) tip as a complex number; (48) closure condition; (62) linearised step; (63) Gramian; (64) cost;
  (77) coordinates on the energy sphere; (88) the curve μλ = 1 (with μ = m₂/m₁, λ = l₂/l₁ it is m₂l₂ = m₁l₁ at sight);
  (94) t* from the step count.
- Restatements: (51) = (1) as a Lagrangian, checked through (53); (54) = (3) with the motor torque, checked through (57),
  (58); (15) the spin/fold change of variables, checked as (17).
- Design choices: (59) controller (its energy part proven by (60)); (66) fitted model; (68) steering law.
- Standard results quoted: (72) action-angle twist (Tong §4.5); (80) Jacobi metric and (81) Jacobi equation (Casetti et
  al. eqs. (9)–(11), (27)).
- Measured: (55) the butterfly period T = 2.659405 s; (87) D = 1.55 ± 0.05.

## 4. Could not check here (measured or stored numbers)

They need the integrator or the stored data, which this thread was not allowed to run. The page cites a handle for most.
Shares of parted strikes and parting times (sections 4–5, 10, 40–54; handles `notes/fig13/collection/films/state.md`,
`notes/fig13/runs/r2/*.json`, `tools/fig13/wall_data.py`); the garden of closed orbits and its traces (22–23); catch
statistics, hold times, forces, tip speeds, the 4.3 kN pin force (36); film timings and eye counts (42–43, 49, 54);
agreement percentages of wall and leaf (44); the box dimension 1.68–1.71 of run A1 (42). Opinion: a later check could
recompute a dozen of these from R2 in minutes, with Numa's start, since nothing needs a GPU.

## 5. The rewritten section 2 (`sample-machine.md`, readability thread): algebra and sources

**Algebra: correct throughout.** Fact: checks `S1.*`, plus `(1,2)`, `(3a)`, `(3b)`, `(4)n` for (1.5)–(1.18).

- (1.1)–(1.7), (1.13), (1.15), (1.17), (1.18): same forms as the page's (1)–(4), checked.
- (1.12): AB − C² = (m₁a₁² + I₁)B + m₂l₁²I₂ > 0, and 7/36 for equal rods (`S1.12`, `S1.12n`).
- (1.11): e_i × e_j′ = −cos(θ_i − θ_j); lower rod about the elbow = p₂; whole pendulum about the pin = p₁ + p₂
  (`S1.11x`, `S1.11a`, `S1.11b`). The sign convention (count positive in the sense of increasing θ, which in the y-down
  frame is the negative of the plain cross product) is handled correctly.
- (1.16): Δp = (Ĵl₁, Ĵr) for a blow at r below the elbow (`S1.16`); problem 2, a couple: Δp₁ = 0, |Δp₂| = Ĵd (`S1.pr2`).
- Worked example p = (3.03, 4.03): speeds (−5.169, 19.843) rad/s, K = 32.153 J, E = 12.553 J (`S1.ex`).
- Problem 1, point masses: A = 2ml², B = C = ml², U₁ = 2mgl, U₂ = mgl, AB − C² = m²l⁴ (`S1.pr1`).
- Problem 3, p = (0, 1): (−2.571, 6.857) rad/s, elbow −2.57 m/s, tip +4.29 m/s, K = 3.43 J (`S1.pr3`).
- "No tie, no coupling": C = m₂l₁a₂ = 0 needs a₂ = 0, which also makes U₂ = gm₂a₂ = 0. Correct.

One wording point (Opinion): in 1.11, "the angles … do not change during the blow" is the limit ε → 0; say "change by an
amount that vanishes with ε", so the reader sees why the first integral and the change of ∂r/∂θ both drop out.

**Sources for the "[source]" places** (each read at the place named):

| Placeholder | Open source and exact place |
|---|---|
| König's theorem, T = ½m v_c² + ½I_c θ̇² (1.2) | Tong, *Classical Dynamics* (Cambridge lecture notes), ch. 3 "The motion of rigid bodies", §3.3, eq. (3.30): T = ½MṘ² + ½ω_a I_ab ω_b, "the dynamics separates into the motion of the centre of mass … together with rotation about the centre of mass". <https://www.damtp.cam.ac.uk/user/tong/dynamics/three.pdf>. The rod's I = Ml²/12: same chapter, §3.2, eq. (3.23); also Wikipedia "List of moments of inertia", thin rod about its centre. |
| Hamilton's principle and the Euler–Lagrange equations (1.9) | Tong, ch. 2 "The Lagrangian formalism", §2.1 "The principle of least action", in the full notes <https://www.damtp.cam.ac.uk/user/tong/dynamics/clas.pdf>. |
| Hamilton's equations (1.14) | Tong, ch. 4 "The Hamiltonian formalism", §4.1 (Legendre transform and Hamilton's equations), in clas.pdf. Worked for this very pendulum: Heyl, *The Double Pendulum Fractal* (2008), eqs. 5–10, <https://www.famaf.unc.edu.ar/~vmarconi/fiscomp/Double.pdf>. |
| Generalised impulse (1.16) (not marked in the sample, but needs one) | LibreTexts, D. Cline, *Variational Principles in Classical Mechanics*, §6.12 "Impulsive forces", eq. 6.79 (Δp_j = Σ P̃·∂r/∂q_j). |
| Angular momentum of a rigid body about a point (1.11) | Tong ch. 3, §3.2.2, eq. (3.27). |

## 6. Background a bachelor reader needs that the page does not derive

One open source each; all read at the place given unless marked "located".

| Topic | Where the page uses it | Open source |
|---|---|---|
| Lagrangian mechanics, Euler–Lagrange | sections 2, 27 | Tong, *Classical Dynamics*, §2.1 |
| Rigid-body kinetic energy, moment of inertia | 2 | Tong §3.2 (eq. 3.23), §3.3 (eq. 3.30) |
| Legendre transform, Hamilton's equations | 2, 27 | Tong §4.1 |
| Generalised force and impulse | 2 (strike) | LibreTexts, Cline, §6.12, eq. 6.79 |
| Quadratic forms, principal axes | 5, 7, 45 | Tong §2.6 (diagonalising T and V for normal modes) |
| Small oscillations, normal modes | 53 | Tong §2.6, §2.6.1 (the double pendulum) |
| Symmetry and conservation (Noether) | 6, 21 | Tong §2.4 |
| Liouville's theorem, canonical transformations | 22, 44 | Tong §4.2, §4.4 |
| Integrable systems, action-angle variables | 41, 46 | Tong §4.5 |
| Poincaré sections, Floquet multipliers, why they pair | 12, 22, 28, 44 | ChaosBook (Cvitanović et al.), chapter "Invariants", §5.3, §8.4, <https://chaosbook.org> |
| Poincaré–Birkhoff, KAM | 23, 46 | Sussman and Wisdom, SICM, §4.5 (read), §4.6 (located) |
| Lyapunov exponents | 41 | ChaosBook, chapter "Lyapunov exponents" (located) |
| Chaos onset in the compound double pendulum | 5 | Rafat, Wheatland, Bedding, arXiv:0812.0393, §V; Cabrera, Leonel, Marti, arXiv:2312.13436 (chaotic fraction against energy; abstract read) |
| Separatrix chaotic layer | 50 | Soskin, Mannella, Yevtushenko, arXiv:0711.4827; Shevchenko, arXiv:1312.7099 |
| Reversible maps | 44 | Lamb and Roberts, Physica D 112 (1998) (abstract read) |
| Jacobi metric, Jacobi equation | 47–48 | Casetti, Pettini, Cohen, arXiv:cond-mat/9912092, §III.A.1, eqs. (9)–(11), (27) |
| Hill's equation | 48 | ChaosBook (located); Wikipedia "Hill differential equation" (located) |
| Uncertainty exponent, fractal basin boundaries | 51 | Wikipedia "Uncertainty exponent" (Grebogi et al. 1983) |
| Runge–Kutta error, projection onto the energy surface | 11, 54 | Hairer, Lubich, Wanner, *Geometric Numerical Integration*, §IV.4 (located) |
| Energy-based swing-up control | 29–30 | Åström and Furuta 1996, §3 |
| Discrete LQR, Riccati recursion | 32 | Boyd, EE363 "Discrete-time LQR" (located) |
| Control of chaos (OGY) | 39 | Wikipedia "Control of chaos" (located) |

## 7. Files

- `notes/fig13/readability/derivation-check.md`: this report.
- `notes/fig13/readability/check_derivations.py`: the 140 checks. `check_derivations.out.txt`: their output.
- `notes/fig13/readability/derivation-check-state.md`: the thread's state file.
