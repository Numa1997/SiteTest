# Fig. 13 as one story: proposed outline

Opinion throughout (this is a proposal for Numa to judge), built on the facts in `audit.md`.

## The shape of the story

One question carries the whole page: **strike a hanging double pendulum once; when can you predict what it does, and
why?** Every chapter answers one step of it, from first principles to the newest measurement. Each chapter follows the
house standard: an everyday picture, the model, the full algebra (heavier parts under ★, which the page now explains), one
sentence on why the result holds, a worked number, checks, and problems at the end.

Three rules for the rewrite threads:
1. **One symbol, one meaning, for the whole page**, fixed in a notation table at the top (draft below). Angles measured from
   straight down, Δ = θ₂ − θ₁ everywhere, one tip convention, one zero of the potential.
2. **Physics in the text, apparatus in notes.** Run names, file paths, JSON keys and the history of the computing go in a
   numbered "Data and checks" note at the end of each chapter (or the appendix), never in a sentence the student must read.
3. **Each result derived once**, at its first use; later chapters cite the equation.

## Chapters

Legend for existing sections: **stays**, **moves** (to a new place), **merges** (into another), **splits**, **new** (missing
today), **appendix**.

| Ch. | Title | Content | Existing sections |
|---|---|---|---|
| 0 | What you are looking at | The picture of Fig. 13 (hall of wind chimes); the one question; how to read the page (★, Fact/Inference marks, films as illustrations); notation table | 1 stays (shortened); abstract rewritten to 120 words; **new**: reading guide with ★ legend; **new**: notation table |
| 1 | The machine | Two rods: positions of the centres, kinetic energy from first principles, potential energy, Lagrangian, momenta and what they mean (angular momenta), Hamiltonian, Hamilton's equations, energy conservation, the two symmetries (mirror (θ,p)→(−θ,−p), time reversal) | 2 (first half) **splits**; 27 eqs (51)–(54) **merge** here; 44 "the mirror" **moves** here; **new**: derivation of T, V, p, H (the style sample, `sample-machine.md`) |
| 2 | The strike and the sheet of strikes | Impulse → momentum jump (generalised impulse); the sheet as the slice θ = 0 of the state space; energy of a strike, the ellipse (4); the cheapest strike (74)–(75) | 2 (second half), 3 stay; 44 (74)–(75) **move** here |
| 3 | Small swings | Normal modes of the hanging pendulum, the two rhythms (0.856 and 2.295 √(g/l) for equal rods); why gentle strikes are regular | **new**, using (90) of 53 at s = 1 |
| 4 | Phase space in one chapter | State, flow, energy surface, Liouville's theorem, the Poincaré section ("strobe"), integrable and non-integrable, tori, KAM stated in words with a source | **new**; gathers the pieces now in 12 ("Section"), 22, 28, 44 (strobe, leaf, book), 46 ("Why a loop") |
| 5 | How to tell order from chaos: twins | Two leaves in a stream; gap growth linear vs exponential; Lyapunov exponent (definition as a limit); the finite-time glow v (6) and the parting time t* (70)–(72), one as a quick verdict and one as a clock | 4 and 41 **merge**; 40 stays (picture); **new**: the definition of σ and how v and t* relate |
| 6 | The eye: pupil and iris | Thresholds (7), the shares table, why the pupil is calm (ch. 3), why the iris is wild | 5 stays |
| 7 | Why the eye leans | The tie C, the backward kick, the tilted ellipse, the skew axes | 7 **splits**: first part (to (14)) here |
| 8 | Spin and fold: the eye straightened | Change of angles (15)–(22), why this map, shear–stretch–turn, the two strikers, the propeller machine | 7 second part here |
| 9 | Gravity off: the streaks at 60° | Air-hockey table, L conserved, the elbow's valley (31), fold-through (32)–(33), separatrix, gravity back on: the chaotic layer, with a source for separatrix chaos | 6 and 8 **merge**; (49) of 21 and (84) of 50 **become citations** |
| 10 | Other rods: two numbers, not five | Scaling, μ and λ, energies, tilt (with the diagonalisation shown), the lines (41), curve B and its normal modes | 9 stays; 53 **moves** here |
| 11 | What the tip draws | Lobes, the lobe turn δ, closure q/k, rings, butterflies, tangles; gravity-free scaling | 20, 21 (without (49)), 10 **merge** |
| 12 | Closed orbits and their stability | Newton's method on (50), the lobe map and its Jacobian (with the correct area argument), trace test, Floquet multipliers, Poincaré–Birkhoff | 22, 28 (stability part) **merge** |
| 13 | The butterfly | The 24-lobe orbit: strike, speeds, forces, why a butterfly, why not chaos; the dashboard's drawing (wheel, waves, turning the paper) as a short illustrated box | 18, 19, 23 **merge**; 15–17 **shrink** to one box "How the dashboard draws it" |
| 14 | Catching the butterfly | The picture; energy and angular-momentum levers; pump, wait, catch (LQR introduced from scratch, with a textbook source), let go; rotating orbits | 26, 28 (target), 29–34 stay; 27 removed (now ch. 1) |
| 15 | The parting time as a map | The eye at 958 s; the short watch that faked structure; the film of the map growing | 42, 43 stay; run history to notes |
| 16 | Where the strikes sit among all motions | Wall, leaf, book; why the strikes' wall is darker (reversible maps) | 44 (wall part) stays |
| 17 | Why calm motions stay calm | Dome, islands and sea, the Jacobi metric, curvature and the beat; film 13 | 45, 46, 47, 48, 49 stay (notation fixed: K→𝒦 curvature, J→ξ gap, μ→ϑ turn) |
| 18 | High energy: the four trunks | The tree, the 60° trunks (cites ch. 9), the width law (85) with source | 50 stays (process language removed) |
| 19 | A fractal border | Uncertainty exponent, z3/z4 measurement (renamed "coarse" and "fine" windows), controls, Cantor picture | 51 stays |
| 20 | The eye watched for an hour | The longest watch, the finer clock (projection), what it changes | 54 and "Play the hour back" **merge** (the block gets a number) |
| 21 | Limits and open questions | One list for the whole page | 13, 38, 55 (limits), 24 ("not shown yet") **merge** |
| A | Appendix: how the page computes | Integrators and steps (one table: live cells 1/4500 s, bench 1/9000 s, maps, eye watch 1/2400 s, controller 1.108 ms), 64-bit vs 32-bit, checks, data locations | 11, 24, 35, 36, 52 **move** here; 54 "why the clock was made finer" cross-cited |
| B | Appendix: equation to screen | Every figure and station: what each mark is | 12, 37 **move** here |
| C | Sources | One list | 14, 25, 39, 55 (sources) **merge**; **new**: a mechanics textbook, a chaos textbook, an LQR textbook, Shiriaev's paper |

## What is missing for a complete story (new material)

1. The derivation of T, V, ℒ, p and H, and the meaning of the momenta as angular momenta (chapter 1; sample written).
2. The generalised impulse argument for a strike (chapter 2; in the sample).
3. Small oscillations and normal modes of the hanging pendulum (chapter 3).
4. A phase-space chapter: energy surface, Liouville, Poincaré section, integrability, tori, KAM in words (chapter 4).
5. The Lyapunov exponent as a definition, and how the glow v and the parting time t* relate (chapter 5).
6. A source and a short argument for chaos near a separatrix and for the layer-width law (chapters 9, 18).
7. One honest table of integrators and step sizes (appendix A), which also removes the contradiction of sections 41 and 54.
8. A notation table and a reading guide with the ★ legend (chapter 0).

## Draft notation table (proposal)

| Symbol | Meaning | Unit |
|---|---|---|
| θ₁, θ₂ | angles of the rods from straight down | rad |
| Δ = θ₂ − θ₁ | bend of the elbow | rad |
| m_i, l_i, a_i, I_i | mass, length, centre distance below the upper pin, moment of inertia about the centre | kg, m, m, kg·m² |
| A, B, C | inertias of (1); C the tie | kg·m² |
| U₁, U₂ | height energies of (1) | J |
| p₁, p₂ | momenta conjugate to θ₁, θ₂ | kg·m²/s |
| L = p₁ + p₂ | angular momentum about the pin (replaces P of Part IV) | kg·m²/s |
| K | kinetic energy given by a strike | J |
| E | energy of the motion, zero of V with both rods hanging (one choice for the whole page) | J |
| φ, μ_b | angle of the pendulum as a whole, inertia of bending | rad, kg·m² |
| X, Y | spin and fold coordinates at the hanging pose | √J |
| χ | angle of a strike from pure spin (replaces ψ, α, φ of sections 8, 9, 46, 50) | rad |
| μ_m = m₂/m₁, λ_l = l₂/l₁ | the two shape ratios | 1 |
| σ | largest Lyapunov exponent | 1/s |
| t* | parting time | s |
| τ | motor torque only | N·m |
| T₀ = √(l/g) | natural time unit (replaces τ of section 41) | s |
| 𝒦 | Gaussian curvature of the Jacobi metric | 1/(J·s)² |
| ξ | gap between neighbouring geodesics (replaces J of (81)) | J·s |

The exact letters are for the rewrite threads to settle; the rule that matters is one meaning per symbol.
