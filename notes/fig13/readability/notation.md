# Fig. 13 story: one symbol sheet

Shared ground for every rewrite thread (12 December 2026). Read it before writing a line. It fixes, for the whole Fig. 13
story (chapters 0 to 21 and appendices A to C of `outline.md`), one symbol for each quantity and one meaning for each
symbol, and one word for each recurring object.

Labels as in the other notes here: **Fact** (with a handle), **Inference** (reasoning shown), **Opinion** (judgement).
"Page" means the live page `public/simulations/momentum-spirographs.html` at `main` c61756a; its section and equation
numbers are quoted as "sec. 22", "(53)". Chapter numbers are those of `outline.md`.

## 1. Rules

1. **One symbol, one meaning.** No letter in the table below may be used for anything else, in any chapter, including
   problems and figure captions. Need a new quantity? Use a free letter (section 6) and add a line to your draft's
   "Notation added" note; the cold-read thread merges them.
2. **Families.** A letter with a label subscript is a member of a family named in the table, and never means something
   outside it: t (times: t₀, t*, t_w, t_lap, t_b, t_k, t_c, t_trail), N (counts), I (inertias), E (energies), L (angular
   momenta about the pin), d (distances between states), χ (angles from pure spin), ω (angular rates), Φ (linearised
   flows), Γ (feedback gains), α (coefficients of the lock's plant model and torque law), w (weights). Subscripts such as s, f, b in I_s, χ_s, **n**_b are
   labels, not the symbols s, f, b.
3. **Prefixes.** `Δ` written *before* another symbol is a change of it (`Δp₁`, `Δt`); `Δ` alone is the bend of the elbow.
   `δ` before a symbol is a small difference (a twin's offset `δθ₁`, a variation `δr_P`); `δ` alone is the lobe turn.
   Both prefix uses are already in `sample-machine.md` (`Δp_i`, `δθ_i`), so readers meet the rule in chapter 1.
4. **Bar = mean.** `θ̄ = (θ₁+θ₂)/2`, `d̄` the time mean of the capped gap, `L̄` the lap mean of `L`. Nothing else wears a bar.
5. **Bold = the vector of the same letter.** `θ = (θ₁, θ₂)`, `p = (p₁, p₂)`. Bold `z` is the state (section 2).
6. **Calligraphic letters**, only these four: `𝓛` Lagrangian, `𝒯` straightening map, `𝒫` Poincaré (return) map, `𝒥` cost
   of the catch.
7. **Indices.** `i, j ∈ {1, 2}` count rods or components; `n` counts time steps. They are dummy indices, local to one
   equation, and never name a quantity in the text.
8. **Angles from straight down, positive to the right, the same sense for both rods.** Tip and points: `x` to the right,
   `y` downwards, height `h = −y`. One complex form only: `ζ = y + i x` (real axis down). One energy zero: `V = 0` with
   both rods hanging (section 3).
9. **Units are metric** and stated at first use: kg, m, s, rad, J, N·m, N·s. Dimensionless units (chapter 10) are named
   each time they are used: energy in `m₁gl₁`, momentum in `m₁√(g l₁³)`, time in `t₀`.

## 2. The table

Ch. = chapter of first definition (outline numbering). "Replaces" names the old symbol and where the page uses it.

### Machine, strike, energies (chapters 1 to 3)

| Symbol | Meaning | Unit | Ch. | Replaces / note |
|---|---|---|---|---|
| θ₁, θ₂ | angle of the upper, lower rod from straight down | rad | 1 | as sample |
| **θ** | (θ₁, θ₂) | rad | 1 | |
| Δ | bend of the elbow, Δ = θ₂ − θ₁ | rad | 1 | Δ = θ₁ − θ₂ of sec. 20, (47) |
| θ̄ | mean angle, (θ₁ + θ₂)/2 | rad | 11 | ψ of (47) |
| m₁, m₂; l₁, l₂ | masses; lengths of the rods | kg; m | 1 | |
| a₁, a₂ | distance of a rod's centre of mass below its upper pin | m | 1 | |
| I₁, I₂ | moment of inertia of a rod about its centre | kg·m² | 1 | |
| g | gravitational acceleration, 9.8 m/s² | m/s² | 1 | g = ∇H of (93); g_J of (80) (both dropped, section 4) |
| x, y, h | horizontal (right), vertical (down) coordinate; height h = −y | m | 1 | the z = x + ih of (43)–(44) |
| ζ | complex position of a point, ζ = y + i x; tip ζ = l₁e^{iθ₁} + l₂e^{iθ₂} | m | 2 | z of (44), z_tip of (47) |
| **r**_c1, **r**_c2, **r**_e, **r**_P | position of the centres, the elbow, a struck point | m | 1 | as sample |
| **e**_i, **e**′_i | (sin θ_i, cos θ_i), (cos θ_i, −sin θ_i) | 1 | 1 | as sample (★ proof) |
| O | the point about which an angular momentum is taken | | 1 | as sample |
| A, B, C | inertias of T; C is **the tie** | kg·m² | 1 | |
| M(Δ), M₀ | mass matrix; M₀ = M(0), the hanging pose | kg·m² | 1 | the M = 2400 steps of (62)–(63); the monodromy 𝖬 of (82) |
| det M(Δ) | AB − C²cos²Δ | kg²·m⁴ | 1 | **sample's D** (changed, section 5) |
| U₁, U₂ | height energies, U₁ = g(m₁a₁ + m₂l₁), U₂ = g m₂a₂ | J | 1 | |
| T | kinetic energy (T₁, T₂ of each rod) | J | 1 | the period T of (55); 𝒯 is separate |
| V | height energy, **V = U₁(1 − cos θ₁) + U₂(1 − cos θ₂)**, zero hanging | J | 1 | sample's V = −U₁cosθ₁ − U₂cosθ₂ (changed, section 3) |
| 𝓛 | Lagrangian, T − V | J | 1 | |
| p₁, p₂; **p** | momenta conjugate to θ₁, θ₂ | kg·m²/s | 1 | |
| L | p₁ + p₂, angular momentum of the whole pendulum about the pin | kg·m²/s | 1 | P of Part IV (57)–(69) |
| ℓ | angular momentum of one rod about a point (★ proof only) | kg·m²/s | 1 | the dℓ of (79) (dropped) |
| H | Hamiltonian, T + V in (θ, p) | J | 1 | |
| E | energy of the motion, E = T + V (so with V = 0 hanging, **E = K for every strike**) | J | 1 | E = K − 19.6 J of sec. 19; the V-shifted E of sec. 45 |
| **z** | state, (θ₁, θ₂, p₁, p₂) | rad, kg·m²/s | 1 | s of (55), (61)–(65), (70), sec. 44; x of (93) |
| R | time reversal, (θ, p, t) → (−θ, p, −t); fixed set: the four planes (θ₁, θ₂) ∈ {0, π}² | | 1 | R as a fixed turn (sec. 45) and R = √600 J of (91) |
| **F**(t) | force of a blow | N | 1 | as sample; the F of (50) is now 𝒫 |
| Q_i | generalised force, **F**·∂**r**_P/∂θ_i | N·m | 1 | Q rotation (24), Q weights (61), Q cost (64) |
| Ĵ | impulse of a blow, ∫**F** dt (always with the hat) | N·s | 1 | |
| t_b | duration of a blow (t_b → 0) | s | 1 | **sample's ε** (changed, section 5) |
| r | distance of a struck point below the pin or below the elbow | m | 1 | r of (26) (same meaning); radius r of (43) |
| K(p₁, p₂) | energy given by a strike to the hanging pendulum, ½ **p**ᵀM₀⁻¹**p** | J | 1 | K curvature (81); K_k gains (65) |
| K_min(p₂) | cheapest strike with a given p₂, (3/2)p₂² for equal rods | J | 2 | |
| N_c | cells per side of the sheet (10 by default) | 1 | 2 | N of sec. 3 |
| ω₁, ω₂ | normal-mode angular frequencies of small swings, ω₁ < ω₂ | rad/s | 3 | ω of (90) (same meaning, generalised) |
| t₀ | natural time unit √(l₁/g), 0.31944 s for l₁ = 1 m | s | 3 | τ of (70) |

### Phase space and twins (chapters 4 and 5)

| Symbol | Meaning | Unit | Ch. | Replaces / note |
|---|---|---|---|---|
| Φ(t) | Jacobian of the flow, ∂**z**(t)/∂**z**(0) | mixed | 4 | J of sec. 28, 41 |
| 𝒫 | Poincaré (return) map of a strobe | | 4 | F of (50), sec. 22 |
| D𝒫 | Jacobian of 𝒫 | | 4 | J of sec. 22 |
| ψ₁, ψ₂ | angles on a torus (the two rhythms) | rad | 4 | φ₁, φ₂ of (72) |
| Ω₁, Ω₂ | their rates | rad/s | 4 | |
| J₁, J₂ | actions (the kept quantities that label a torus) | J·s | 4 | I = (I₁, I₂) of (72) (clashed with the rods' I_i) |
| d(t) | gap between twins, √(δθ₁² + δθ₂² + δp₁² + δp₂²) in the page's fixed units | mixed (see note 4.1) | 5 | δ(t) of (70) |
| d(0) = d₀ | starting gap of the twins, 10⁻⁴ (a shift of θ₁ by 10⁻⁴ rad) on every map | rad | 5 | |
| d̄ | time mean of min(1, d(t)) over the watch | mixed | 5 | d of (6) |
| v | glow value, clip(ln(1000 d̄)/ln 1000, 0, 1) | 1 | 5 | |
| σ | largest Lyapunov exponent (limit definition in ch. 5) | 1/s | 5 | the mirror sign σ = ±1 of (61) |
| t* | parting time, first t with d(t) ≥ 0.1 | s | 5 | |
| t_w | length of a watch (6.67 s, 95.8 s, 958 s, 3900 s) | s | 5 | |
| Δt | integration step | s | 5 | h of (92) (h is now height); the 0.417 ms "h" of sec. 41 |
| n* | step count at parting, t* = n* Δt | 1 | 20 | k* of (94) |

Note 4.1 (Fact, page (6) and (70)): `d` adds radians to kg·m²/s. It is a number only in the page's fixed units (rad and
kg·m²/s for these rods). Chapter 5 must say so in one sentence, and say that the verdict "parted" barely depends on the
choice because a chaotic gap grows by many powers of ten (Inference).

### The eye, its lean, spin and fold (chapters 6 to 10)

| Symbol | Meaning | Unit | Ch. | Replaces / note |
|---|---|---|---|---|
| G | ½M₀⁻¹, so K = **p**ᵀG**p** | 1/(kg·m²) | 7 | |
| G₊, G₋ | principal values of G (3.961, 0.3246 for equal rods) | 1/(kg·m²) | 7 | λ± of (12) |
| β | tilt of the long axis of an equal-energy ellipse above the p₁ axis (22.5° equal rods) | rad (° in text) | 7 | β of (13) (kept); θ for the tilt in sec. 9 |
| η | angle between the p₁ and p₂ axes when the sheet is drawn on the spin and fold axes, cos η = −C/√(AB) (138.6°) | rad | 7 | α of (14) |
| S | the shear [[1, −C/B], [0, 1]] | 1 | 7 | S of (24) (kept); S = (M⁻¹/2)^½ of sec. 45 (written out instead) |
| Rot(·) | rotation matrix by the angle in brackets | 1 | 7 | Q of (24) is Rot(−62.11°) |
| φ | spin angle, the angle of the pendulum as a whole, φ = [(A+C)θ₁ + (B+C)θ₂]/I_s | rad | 8 | φ of (15)–(17), (39) (kept); view angle φ (45); torus φ₁, φ₂; ring angle φ (sec. 46, 50) |
| u | free weight in the derivation of φ, θ₁ = φ + uΔ; the choice is u = −(B+C)/I_s | 1 | 8 | a of (15); a of (39) is 1 + u |
| **n**_s, **n**_b | spin direction (1, 1) and bend direction (u, 1 + u) in the θ plane | 1 | 8 | **e**, **w** of (15) |
| I_s | A + B + 2C, inertia of the pendulum held straight (8/3 kg·m²) | kg·m² | 8 | |
| I_f | A + B − 2C, inertia folded back on itself (2/3 kg·m²) | kg·m² | 8 | |
| I(Δ) | A + B + 2C cos Δ, inertia about the pin at bend Δ | kg·m² | 9 | |
| I_b, I_b(Δ) | inertia of the bend: (AB − C²)/I_s = 7/96 kg·m²; at any bend det M(Δ)/I(Δ) | kg·m² | 8 | μ of (18), μ(Δ) of (31), μ_f of sec. 9 |
| p_φ, p_Δ | spin and bend momenta; p_φ = L | kg·m²/s | 8 | |
| X, Y | spin and fold coordinates of a strike, X = L/√(2I_s), Y = p_Δ/√(2I_b); K = X² + Y² | √J | 8 | X, Y of sec. 45 (now X̃, Ỹ) |
| 𝒯 | straightening map, (X, Y) = 𝒯**p** | √J/(kg·m²/s) | 8 | |
| ℓ̂ | angular impulse of the elbow motor | N·m·s | 8 | Λ of (27) |
| χ | angle of a strike from pure spin on the (X, Y) axes: X = √E cos χ, Y = √E sin χ | rad (° in text) | 9 | ψ of (33), α of sec. 9 (kick direction), φ of sec. 46 and 50. **Not** the α of sec. 21: the bench's δ-curve is drawn against the sheet angle atan2(p₂, p₁), which is written out and gets no letter (ch. 11); the two are tied one-to-one by 𝒯 |
| χ_s | streak angle, cos²χ_s = I_f/I_s (60° for equal rods); streaks at ±χ_s, π ± χ_s | rad | 9 | α of (41); φ = 60°, 120°… of (84) |
| ε | size of gravity's shake at high energy, ε = 2(U₁ + U₂)/E | 1 | 9 | ε finite-difference step (sec. 35, now in words); sample's ε (now t_b) |
| μ | mass ratio m₂/m₁ | 1 | 10 | μ bend inertia (18), multipliers (56), turn per beat (82); s of (88) |
| λ | length ratio l₂/l₁ | 1 | 10 | λ± (12), time scale (sec. 21), Hill eigenvalue (sec. 48); 1/s of (88) |
| λ_max | length ratio at which the streaks open widest, √(3 + 1/μ) | 1 | 10 | |

The page's P = 1 + 3μ + μλ² (sec. 9) needs no letter: it is 3(A + B) in the units of chapter 10 (Fact: (36)).
The curve of sec. 53 is μλ = 1; its parameter s is μ itself (λ = 1/μ), so no new letter.

### Drawings, closed orbits, butterfly, catch (chapters 11 to 14)

| Symbol | Meaning | Unit | Ch. | Replaces / note |
|---|---|---|---|---|
| δ | lobe turn, the angle between successive lobes | rad | 11 | |
| q, k | closure δ/2π = q/k (no common factor); k = number of lobes of a closed rosette | 1 | 11 | k as a step index ((62)–(65), (86)) |
| c | time-scale factor: θ(ct) is a motion for the strike c**p** when g = 0 | 1 | 11 | λ of sec. 21 |
| N₂ | whole turns of the lower rod after k lobes, θ₂(t_k) = 2πN₂ | 1 | 12 | n of (50) |
| t_k | time of the k-th alignment of the arms | s | 12 | |
| ρ | area weight in (θ₂, p₁) on the alignment strobe, ρ = Δ̇/θ̇₂ | 1 | 12 | new (derivation-check 2.6.1) |
| Λ₊, Λ₋ | Floquet multipliers of a closed orbit (1.01977 and 0.98062 for the butterfly) | 1 | 12 | μ of (56) |
| t_lap | period of a closed orbit (butterfly: 2.659405 s) | s | 12 | T of (55) |
| τ | motor torque at the upper pin | N·m | 14 | τ trail memory (sec. 11), time axis τ (sec. 17), τ = √(l/g) (sec. 41) |
| E_B, **z**_B(t) | energy and state of the target butterfly (410.38 J with V = 0 hanging; the page's 390.78 J is the same energy on the old zero) | J; mixed | 14 | E*, s* of Part IV |
| L_reach, L_reach,B | the angular-momentum lever of (59) and its butterfly value | kg·m²/s | 14 | P_reach, P*_reach of (59) |
| Γ_E, Γ_A; Γ_{I,E}, Γ_{I,A} | gains of the pump-and-steer law (59): energy (s), swing (1/(kg·m²)); energy memory (pure number, 2.5 × 10⁻⁴), swing memory (1/(kg·m²·s), 0.005) | see ch. 14 | 14 | k_E, k_A; the page's one k_I, which carried two units |
| **w** | state weights (1, 1, 0.05, 0.05) in the distance (61) and, if the code confirms it is the same vector, in the cost (64) | mixed | 14 | Q of (61), (64) |
| d_B(**z**) | weighted distance of a state to the butterfly or its mirror | mixed | 14 | d(s) of (61) |
| Φ_n, **b**_n | one-step state map and torque column along the orbit | mixed | 14 | Φ_k, b_k of (62) |
| N_lap | steps per lap of the controller (2400) | 1 | 14 | M of (62)–(63) |
| W | controllability Gramian | mixed | 14 | W of (63) (kept) |
| 𝒥 | cost of the catch | mixed | 14 | 𝒥 of (64) (kept) |
| w_τ | weight of the torque in 𝒥, 10⁻³ s·(N·m)⁻² (each state term carries a step Δt; cold read) | s·(N·m)⁻² | 14 | R of (64) |
| Π_n | Riccati matrix | mixed | 14 | Π_k of (65) |
| Γ_n | LQR gain row, τ_n = −Γ_n δ**z**_n | N·m per unit state | 14 | K_k of (65) |
| α₀, α₁, α_Ψ | α₀, α₁: the two coefficients of the lock's torque law (14.11), computed afresh at every step (not fitted); α_Ψ: the coefficient of the lobe-direction drift, measured once per rosette (fitted) | see ch. 14 | 14 | a, b of (66)–(67); c_ψ of (68) |
| Ψ | direction of the lobes of a turning rosette (the angle it has turned) | rad | 14 | ψ of (68)–(69) |
| Γ_Ψ | gain of the direction lock, 0.8 s⁻¹ | 1/s | 14 | k_ψ of (69) |
| L̄, L_ref | lap mean of L; its reference value in the lock | kg·m²/s | 14 | P̄, P_ref of (68)–(69) |

The mirror sign σ = ±1 of (61) is dropped: write d_B as the smaller of the distances to **z**_B and to −**z**_B.

### Long watches and geometry (chapters 15 to 20)

| Symbol | Meaning | Unit | Ch. | Replaces / note |
|---|---|---|---|---|
| X̃, Ỹ, Z | dome coordinates at any pose: (X̃, Ỹ) = Rot₀ M^{−½}**p**/√2, Z = √V; X̃² + Ỹ² + Z² = E | √J | 17 | X, Y, Z of sec. 45, (77) |
| Rot₀ | the fixed turn of sec. 45 (angle to be read from `part5.html` and stated) | 1 | 17 | R of sec. 45 |
| s | arc length of the Jacobi ruler, ds² = 2(E − V) d**θ**ᵀM d**θ** | J·s | 17 | s of (80) (kept); state s, shape s (dropped) |
| κ | Gaussian curvature of the Jacobi ruler | 1/(J·s)² | 17 | K of (81) |
| ξ | gap between neighbouring geodesics of the ruler | J·s | 17 | J of (81) |
| Φ_ξ | monodromy of the Jacobi equation along a calm orbit | 1 | 17 | 𝖬 of (82) |
| ϑ | turn per beat, cos ϑ = ½ tr Φ_ξ (78.4°) | rad (° in text) | 17 | μ of (82) |
| D | dimension of a set of points (box-counting, or 1/slope of the nearest-neighbour test) | 1 | 17 | D of (86)–(87) (kept); stretch D of (24) and sample's D (dropped) |
| χ_w(E) | full width in χ of the chaotic layer at energy E, as the page measures it: the width of the 60° layer plus that of the 120° layer (4.375° at 600 J) | rad (° in text) | 18 | w(E) of (85) |
| υ | aim error: the shift of a strike on the map grid, in grid steps (0.1 to 30); **not** the twins' gap d₀, which stays 10⁻⁴ for every verdict | grid steps | 19 | k of (86) |
| f(υ) | share of strikes whose verdict changes when every strike is shifted by υ grid steps | 1 | 19 | f(k) of (86) |
| γ | uncertainty exponent, f ∝ υ^γ, D = 2 − γ | 1 | 19 | α of (86)–(87) |
| E_max | 600 J, energy bound of the disc map, X² + Y² ≤ E_max | J | 20 | R = √600 J of (91) |

### Apparatus only (appendix B, the dashboard box of chapter 13)

| Symbol | Meaning | Unit | Replaces |
|---|---|---|---|
| t_trail | trail memory of the drawing plate (1.5 s) | s | τ of sec. 11 |
| Δt_frame | model time advanced between two frames (the plate fades by model time) | s | Δt of sec. 11 |
| Ξ, Ξ₀ | exposure of the plate (passes counted) and its reference | 1 | D, D₀ of sec. 11 |
| ν | turning angle of the view in the dashboard | rad | φ of (45) |
| t_c | centre of the time axis in the dashboard | s | τ_c of (45) |
| r_w, ω_w | radius and rate of the drawing wheel | m, rad/s | r, ω of (43) |

### Chapter-local letters (seam repair, 12 Dec 2026)

Each letter below lives in one chapter only (two where named). They were renamed so that no letter means two things in
the story. The column "Was" gives the draft's letter before the seam repair.

| Symbol | Meaning | Unit | Ch. | Was |
|---|---|---|---|---|
| ϖ | squared rate of a mode, ω²l/g | 1 | 3 | (kept) |
| Υ, Υ₁, Υ₂ | shape ratio of a mode, lower rod's swing over upper rod's | 1 | 3 | (kept) |
| 𝚼₁, 𝚼₂ | mode shapes (1, Υᵢ), bold capital Upsilon | 1 | 3 | bold lower-case υ (now ch. 19's aim error) |
| ςᵢ, ς̂ᵢ; p_ς | mode coordinate and its amplitude; its momentum | rad; kg·m²/s | 3, 4 | (kept) |
| ιᵢ | inertia of a mode | kg·m² | 3 | (kept) |
| U | diag(U₁, U₂) | J | 3 | (kept) |
| ż(**z**) | velocity field of the state, the right-hand side of Hamilton's equations; Dż its Jacobian | mixed | 4, A | **f**(**z**) of ch. 4; f, x of ch. A |
| ż⁽¹⁾ … ż⁽⁴⁾ | the four slopes of one Runge–Kutta step | mixed | A | k₁ … k₄ |
| r | distance of a struck point below the pin or below the elbow (notation.md's r) | m | 7 | s, s′ |
| P | the change matrix (**n**_s **n**_b) | 1 | 8 | W (W stays the Gramian of ch. 14) |
| ω_f | rate of the hilltop of the folded pendulum | rad/s | 9 | k_f |
| δΔ, δΔ₀ | small bend away from the hilltop, its start | rad | 9 | x, x₀ |
| Δ̇²_top | squared bend speed at the top | rad²/s² | 9 | a |
| Θ | closure gap of a near-closed orbit | rad | 12 | Υ |
| F_pin | force of the pin on the pendulum | N | 13 | (kept) |
| Γ_{I,E}, Γ_{I,A} | memory gains of (14.3): energy (a pure number, 2.5 × 10⁻⁴), swing (0.005 kg⁻¹m⁻²s⁻¹) | see left | 14 | Γ_I with two units |
| Γ_Ė, Γ_L̇; E_R | closing rates of the lock (2, 1.5 s⁻¹); energy of the target rosette | 1/s; J | 14 | (kept) |
| Σ(t) | share of the map parted by time t | 1 | 15 | (kept) |
| pos, crowd, even | the three words of the scale v2: bar position, crowd share, even-spacing share | 1 | 15 | ς; F; G (the approved scale notes call the last two F and G) |
| θ_R, p_R | the reflected state R(θ, p) | rad; kg·m²/s | 16 | ϑ, **π** |
| t′, t″, t_h, t_r | reversed time; half-period; interval between two flashes | s | 16 | s, u, v, w; τ |
| E_k | E − V, kinetic energy at a pose of given energy | J | 16, 17 | (new) |
| M₊, M₋ | eigenvalues of M (like G₊, G₋) | kg·m² | 17 | ι± |
| t̃, T̃ | free parameter of a path; ½θ′ᵀMθ′ in it (Maupertuis derivation) | 1; J | 17 | υ |
| d_nn | mean nearest-neighbour distance of a point set | units of the set | 17 | d |
| υ | aim error of ch. 19 (main table) | grid steps | 19 | k of (86) |
| n_β; I_β | unit direction (cos β, sin β) on the sheet; inertia along it, n_βᵀM₀n_β | 1; kg·m² | 10 | e; m(β) (cold read) |
| G₁₁, G₁₂, G₂₂ | entries of the matrix G | kg·m² | 10 | a, b, c (cold read) |
| p̊, t̊, M̊, V̊, H̊ | pure-number versions (small ring), §10.3 only | 1 | 10 | tilde (cold read; t̃ is ch. 17's) |
| N_sh | the shear followed by the stretch, N_shᵀN_sh = G | as √G (ch. 8) | 8 | diag S (cold read) |
| g_n, c_n | gradient and curvature of the step-n cost of the lock (ch. 14) | see ch. 0 | 14 | (cold read, registered) |
| m_f | fold margin above the hilltop | J | 18 | q (q is ch. 11's closure numerator) |
| ε_c | constant of the log law of the trunk widths | 1 | 18, 21 | c |
| ḋ | steady drift rate of a calm twin's gap | 1/s | 21 | c |
| 𝒞₀, 𝒞₁; 𝒩; j | ch. 12 local: the two curves of the closed-orbit hunt; the number of turns counted; the off-diagonal entry of the Floquet block | see ch. 12 | 12 | C₀, C₁; h; c (cold read) |

## 3. The energy zero (a change of definition, not of letter)

`sample-machine.md` (1.7) uses V = −U₁cosθ₁ − U₂cosθ₂, so V = −19.6 J hanging and E = K − 19.6 J for a strike. `outline.md`
asks for "zero of V with both rods hanging". The page uses both (sec. 19: "E = K − 19.6"; sec. 45 on: V = U₁(1 − cosθ₁) + …;
Part V quotes energies 40 J, 600 J, 19 200 J of strikes, which are K; Parts II to IV of the page and the codes
`pendulum.js`, `hunt.py` count from V = −19.6 J hanging, so every energy they quote is 19.6 J higher in the story:
the butterfly's 390.78 J is E_B = 410.38 J, the drain's 60 J is 79.6 J, the daisy's 689.0 J is 708.6 J). Resolution (Opinion): **V = 0 hanging for the whole
story**. Then every strike has E = K, the eye's thresholds 9.8, 29.4, 39.2 J are energies of the motion, the dome's
Z = √V is real, and Part V's numbers need no conversion. It changes nothing in the equations of motion, because a constant in
V drops out of ∂𝓛/∂θ (Fact: (1.9) differentiates V). In `sample-machine.md` it changes (1.7), the sentence "Hanging still,
V = −19.6 J", (1.8) by the constant U₁ + U₂, (1.13) likewise, and the worked example's last line becomes E = 32.15 J = K.

## 4. Dropped symbols (write the expression instead)

- g = ∇H of (93): the projection step is written z_new = z − [(H(z) − E(0))/|∇H|²] ∇H. Its factor f gets no letter.
- g_J of (80): write the line element ds² = 2(E − V) d**θ**ᵀM d**θ** ("the Jacobi ruler").
- dℓ of (79): write √(d**θ**ᵀM d**θ**).
- S = (M⁻¹/2)^{1/2} of sec. 45: write M^{−½}/√2 and explain the matrix square root once (diagonalise, take roots of the
  eigenvalues).
- c of (92): write ΔE(t) ∝ t Δt⁴ and mark the linear growth in t as an assumption (audit, sec. 54).
- P = 20 "the range" (sec. 4, 11): write the window, |p₁| ≤ 35.56, |p₂| ≤ 20 kg·m²/s.
- P = 1 + 3μ + μλ² (sec. 9): it is 3(A + B) in chapter 10's units.
- The stretch D of (24): write diag(√(6/7), √(3/2)).
- ε = 10⁻⁶ finite-difference step (sec. 35): in words, in appendix A.

## 5. Symbols changed from `sample-machine.md`

| Sample | Now | Why |
|---|---|---|
| D = AB − C²cos²Δ | det M(Δ) | D is the dimension of a point set (chapters 17, 19), and the page also uses D for a stretch matrix (24). det M(Δ) is what the number is, so the reader learns nothing new. |
| ε, the duration of the blow | t_b | ε is the small parameter of gravity's shake (chapters 9, 18; Soskin et al. and the page's sec. 50 use ε for it). |
| V = −U₁cosθ₁ − U₂cosθ₂ | V = U₁(1 − cosθ₁) + U₂(1 − cosθ₂) | Not a letter but its zero; section 3. |

Every other symbol of the sample is kept: θ_i, Δ, m_i, l_i, a_i, I_i, g, x, y, h, **r**_…, **e**_i, **e**′_i, O, A, B, C,
M(Δ), M₀, U_i, T, V, 𝓛, p_i, L, ℓ, H, Q_i, **F**, Ĵ, r, K, E. Chapter 1's writer applies the three changes.

## 6. Free letters (for a new quantity, take one of these and report it)

Prefer a word. Since the seam repair (12 Dec 2026) the old free letters are taken: ι, ς, Υ by chapter 3, υ by chapter 19,
Σ by chapter 15, Θ by chapter 12 (table "Chapter-local letters" above). Only the Latin **o** is left; anything new gets a
word or a subscript on a family letter. Everything else is taken, including α (the coefficients of chapter 14) and plain b
(the torque column **b**_n). Index letters i, j, n stay dummy indices.

## 7. Shared vocabulary: one word, one thing

| Word | Means exactly | Not to be used for | Ch. |
|---|---|---|---|
| **strike** | the event "hanging pendulum receives momenta **p**", and its point (p₁, p₂) | — | 1 |
| **blow** | one physical impact of impulse Ĵ at one point; a strike can be made of two blows | "kick" (retired, except in film titles) | 1 |
| **the tie** | C, the inertia that couples the rods | — | 1 |
| **sheet** | the plane of strikes, the slice θ₁ = θ₂ = 0 of the state space | | 2 |
| **window** | the part of the sheet drawn on the figure, \|p₁\| ≤ 35.56 (= 20 × 16/9), \|p₂\| ≤ 20 kg·m²/s | "the range P" | 2 |
| **cell** | one of the N_c × N_c drawings on the sheet | | 2 |
| **twins** | a pendulum and its copy started d(0) = 10⁻⁴ rad further round in θ₁ | | 5 |
| **parted** | d(t) ≥ 0.1 at some t ≤ t_w; always say the watch t_w | "chaotic" | 5 |
| **chaotic (by the glow)** | v > 0.5 on the glow map (6.67 s); always say "by the glow" or "on this 6.67 s map" | a claim about the pendulum itself (derivation check, item 2) | 5 |
| **watch** | how long a strike is followed, t_w | | 5 |
| **glow map** | v over 1280 × 720 = 921 600 strikes of the window, t_w = 6.67 s | | 5 |
| **window map** | t* over 3840 × 2160 = 8 294 400 strikes of the frame \|p₁\| ≤ 14.4, \|p₂\| ≤ 8.1 kg·m²/s (not the whole window), t_w = 958 s; 42.13 % parted | "the eye" as a data set | 15 |
| **disc map** | t* over 823 471 strikes with X² + Y² ≤ E_max = 600 J, Δt = 1/2400 s, t_w = 3900 s; 16.93 % parted | "the eye" as a data set | 20 |
| **the eye** | the *shape* seen on any of the maps: pupil, iris and two streaks. Never a data set; never give "the eye" a percentage | the window map or the disc map | 6 |
| **pupil, iris** | K < 2U₂ (9.8 J); 2U₂ ≤ K ≤ 2(U₁ + U₂) (to 39.2 J) | | 6 |
| **streak** | the two lines of near-separatrix strikes on the sheet, at χ = ±χ_s | "lash", "line" alone | 6, 9 |
| **spin, fold** | turning of the whole pendulum (φ, X), bending of the elbow (Δ, Y) | | 8 |
| **fold through** | Δ passes π (the arms pass each other) | | 9 |
| **separatrix** | the borderline motion that reaches the folded position with zero bend speed | | 9 |
| **lobe, ring** | one fold-through drawn by the tip (through the pin); a drawing that never reaches the pin | | 11 |
| **rosette** | the tip's drawing of a motion that keeps folding through: lobes turned by δ | "flower", "rotating orbit" | 11 |
| **closed rosette** | a rosette with δ/2π = q/k: a periodic motion | | 11 |
| **turning rosette** | a closed rosette whose lobe direction goes all the way round (Part IV's "rotating orbits") | | 11, 14 |
| **butterfly** | the closed rosette of 24 lobes from the strike (3.557, 12.211) kg·m²/s whose lobe direction swings, not turns | | 13 |
| **tangle** | a drawing that never settles | | 11 |
| **lap** | one period t_lap of a closed orbit | | 12 |
| **weakly unstable** | the butterfly: Λ₊ = 1.0198 per lap, too close to 1 for the trace test (\|tr D𝒫\| within 0.01 of 2) to resolve | "neutral" (derivation check 2.6.2) | 12, 13 |
| **floor** | an energy surface H(**z**) = E, three-dimensional | | 4 |
| **strobe** | the Poincaré section θ₁ = 0, θ̇₁ > 0 (one chosen way), recording (θ₂, p₂). The stored leaf and book of ch. 16 were computed on the other branch, θ̇₁ < 0; by the mirror (1.19) that leaf is the θ̇₁ > 0 leaf turned half a turn, (θ₂, p₂) → (−θ₂, −p₂), so every leaf figure names its branch once | "section" alone (reserved for parts of the text) | 4 |
| **leaf** | the strobe's plane at one energy E | | 4, 16 |
| **book** | the leaves stacked by energy, (θ₂, p₂, E) | | 16 |
| **wall** | the strikes inside the book: the plane θ₂ = 0 | | 16 |
| **mirror** | the left-right mirror (1.19), (θ, p) → (−θ, −p); on the sheet a half turn p → −p about the centre | the time reversal | 1, 2 |
| **reversal** | the time reversal R (1.20), (θ, p, t) → (−θ, p, −t): the film run backwards *and* seen in the mirror; its fixed set is four planes, the strikes are one of them | "mirror" alone; "fixed points are exactly θ = 0" (sec. 44) | 1, 16 |
| **mirror line** | a line of a leaf left fixed by R: θ₂ = 0 (the wall's row) and θ₂ = π | | 16 |
| **islands, sea** | closed loops of strobe dots; scattered dots | | 17 |
| **dome** | X̃² + Ỹ² + Z² = E | | 17 |
| **Jacobi ruler** | the metric ds² = 2(E − V) d**θ**ᵀM d**θ** | "g_J" | 17 |
| **nearest-neighbour test** | slope of ln(median nearest-neighbour gap) against ln(number of dots); its size is 1/D (1 for a curve, ½ for an area) | **"box-counting"** (sec. 46, wrong name) | 17 |
| **box counting** | the true box-counting dimension (area → 2) | the nearest-neighbour test | 17, 19 |
| **tree** | not-parted strikes of the ring runs stacked by energy over χ | "Christmas tree" only as the picture's nickname, after it is shown | 18 |
| **trunk** | a streak seen in the tree: the chaotic layer at χ = ±χ_s, π ± χ_s over E | | 18 |
| **map** | a picture of a value over strikes (glow map, window map, disc map) | the function 𝒫, called "Poincaré map" in full | 5 |
| **station** | an interactive figure of the page (shape station, eye station) | | B |

Two numbers to keep apart (Fact, page sec. 42): the window map has 8 294 400 strikes and 42.13 % of *them* have parted by
958 s; 4 361 866 is the number of strikes still together at 95.8 s that were then followed to 958 s. (The derivation
check's table, row "42 vs 54", attaches 42.13 % to the 4 361 866; that is a misreading, the audit's 8 294 400 is right.)
