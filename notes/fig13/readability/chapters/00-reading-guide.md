```
Chapter 00 · What you are looking at · Part 1
Draws on: page abstract (rewritten), sec. 1 "The picture" (shortened), sec. 14 and 25 (who 2swap is)
Fixes: abstract 958 s against 3900 s (audit 1.2.3): the window map was watched to 958 s, the disc map to 3900 s;
       "none of them chaotic" for the pupil → "none chaotic by the glow, on the 6.67 s map" (derivation check §0 item 2);
       "2swap's idea" now says who 2swap is; ★ explained (audit sec. 1)
Provides anchors: none (parts.md assigns none to chapter 0)
Notation added: none. The reader's table below is notation.md §2 without the column "Replaces"; two notes in it were
       shortened for the reader (the rows **w** and Rot₀). Since the cold read it also holds the apparatus rows and the
       chapter-local rows U, Θ, F_pin, Γ_Ė, Γ_L̇, E_R; the other chapter-local letters (chapter 3's ϖ, Υ, 𝚼, ς, ι;
       chapter 4's velocity field ż) are not in it.
Open: the numbers of the abstract are the page's (abstract, sec. 5, 42, 54) and notation.md §7; none is recomputed here.
       "Fold" (lead, cold read): kept as notation.md §7 and chapters 8-20 use it: bend = the angle Δ, fold = a motion
       that changes it (Y, fold energy), folded = the pose Δ = π, fold through = Δ passes π. Word row says so.
Cold read (12 Dec): abstract says "chaotic by the glow" (v > 0.5, v defined) instead of "part", streak sentence follows
       ch. 9; hall picture now a floor plan of photographs with taps in both directions; window units on both bounds;
       word rows for fold, alignment strobe; symbol rows U, Θ, F_pin, g_n, c_n, Γ_Ė, Γ_L̇, E_R and the apparatus letters
       ν, t_c, r_w, ω_w; Δt row names the controller's step; "notation.md §7" moved out of the prose.
```

# 0 What you are looking at

## Abstract

Our aim is simple to say. We hang a double pendulum at rest, strike it once, and ask what we can know about its motion
afterwards. Fig. 13 does this a hundred times over: a cell's place is the strike it received, and the drawing inside is the path
of the tip. Behind the drawings glows a map of 921 600 further strikes, each watched for 6.67 s beside a twin that started
$10^{-4}$ rad apart. Where the two soon drift apart, the map is bright. We call a strike **chaotic by the glow** when its glow
value $v$, a number from 0 to 1 that says how far apart the twins were on average, is above one half.

The result is quite beautiful: the glow has the shape of an eye. Its dark pupil holds the strikes below 9.8 J, which are too
weak to throw the lower rod over the top, and on this short map none of them is chaotic by the glow. Between 29.4 J, enough to
raise the upper rod straight up ($2U_1$), and 39.2 J, enough to raise both ($2U_1 + 2U_2$), 64 % are. There a rod can go over
the top, but gravity still decides which way. Two bright streaks mark the strikes that carry just enough energy to fold the
elbow through; on either side of that border the elbow lingers almost folded, and gravity decides what happens next. The eye
leans by 22.5° because the two rods are tied to each other. Longer watches, the window map to 958 s and the disc map to
3900 s, show calm islands in a chaotic sea. All of these numbers come from computations, not from a pendulum on a bench.

## 0.1 The picture

Hang a hundred identical double pendulums in a hall, in ten rows of ten, and give each one a different tap, all in the
plane in which the pendulums swing. Along a row, from left to right, the tap on the upper rod runs from hard to the left,
through none, to hard to the right; from the front row to the back, the tap on the lower rod runs the same way. Fix a small
lamp to the tip of each lower rod and photograph it with the shutter open. Lay the hundred photographs on a plan of the
hall, each where its pendulum hangs: that plan is Fig. 13. Where a photograph lies tells you how its pendulum was tapped;
what its lamp wrote tells you what the pendulum then did. Some lamps write a clean ring, some a rosette with a fixed number of lobes, a few a
scribble that never repeats.

Behind the lamps lies a second picture, made with many more pendulums, and it asks another question. It does not ask "what
does this pendulum draw" but "would its twin, tapped almost alike, draw the same". This second picture is the one that glows in
the shape of an eye, and most of our story is spent finding out why.

The picture of spirographs across a sheet of strikes, and the twin-distance map behind it, are the idea of **2swap**, the
author of the video "Double Pendulums are Chaoticn't" (2025), 7:08 to 7:20 (the time stamp as the page cites it; not checked), made with the open-source
renderer swaptube (Fact: page sec. 14). The derivations and the measurements in this story are our own.

## 0.2 The one question

**Strike a hanging double pendulum once. When can you predict what it does, and why?**

We answer it one step at a time. Chapters 1 to 4 build the tools: the machine and its equations (1), the strike and
the sheet of strikes (2), the gentle swings, which are regular as long as a linear picture holds, and where that picture fails
(3), and the space of all states, in which order and chaos can be told apart (4). Chapters 5 to 10 then read the eye. Chapters
11 to 14 follow the drawings to a closed orbit, the butterfly, and catch it with a motor. Chapters 15 to 20 watch the strikes
for up to an hour, and chapter 21 says honestly what we have not settled. Appendix A says how the pictures are computed,
appendix B what every mark on every figure means, and appendix C where every outside fact comes from.

## 0.3 How to read this story

- **One page, read from the top.** The story has six parts. Parts II and III open with the plain story in words and live pictures,
  no equations. In every chapter the opening, the picture, the films and the stations, and the boxed key result read open; the
  algebra, the worked examples, the problems and the data notes sit below them as closed parts marked "the working". Open any
  one with a tap; a link into one opens it. Each film plays in its place, with what it shows and what to watch for; each station
  opens in its place, with its bars and settings to try.
- **Each chapter has the same order.** An everyday picture; the model; the algebra, one step at a time; what it means; the
  general case, then the equal rods of the figure; one sentence on why the result holds; checks (units, a limit, a
  conserved quantity); a worked example checked two ways; a boxed key result; two to four problems with answers.
- **★ marks a passage you may skip.** It holds a proof or a side result that later chapters do not need. The story reads
  on without it.
- **Fact, Inference, Opinion.** A statement marked *Fact* names where it can be checked: an equation, a source with its
  section, or a stored measurement. *Inference* is our reasoning from facts. *Opinion* is a judgement. Unmarked text is
  derived in the text itself.
- **"The page"** means the present web page of Fig. 13 on phyeinusul.com, which this story replaces. Its sections and
  equations are cited only as handles, "page sec. 42" or "the page's (73)", so that a reader of the old page can find the
  place; the story never needs them.
- **Equations are numbered by chapter**, (2.4) is the fourth of chapter 2. A later chapter cites an earlier equation
  instead of deriving it again.
- **Films and figures illustrate; they prove nothing on their own.** Each claim a film shows is derived or measured in
  the text, and the film is named where it helps the picture.
- **Data and checks.** Run names, files and the symbolic checks are kept in a numbered note at the end of each chapter, so
  that the text can stay with the physics.
- **Units are metric**: kg, m, s, rad, J. The figure's pendulum has two equal uniform rods, 1 kg and 1 m each, and
  $g = 9.8\ \mathrm{m/s^2}$. Angles are measured from straight down, positive to the right, the same way for both rods.

## 0.4 Words used in one sense only

| Word | Means |
|---|---|
| strike | a hanging pendulum receives the momenta $(p_1, p_2)$; also the point $(p_1, p_2)$ itself |
| blow | one impact at one point; a strike can be made of two blows |
| the tie | $C$, the inertia that couples the two rods |
| sheet, window, cell | the plane of all strikes; the part of it drawn, $|p_1| \le 35.56\ \mathrm{kg\,m^2/s}$ ($\tfrac{16}{9}$ of 20, the screen's shape) and $|p_2| \le 20\ \mathrm{kg\,m^2/s}$; one of its $10 \times 10$ drawings |
| twins | a pendulum and its copy started with the upper rod $10^{-4}$ rad further round ($\theta_1$ larger by $10^{-4}$) |
| parted | the twins' gap reached 0.1 within the watch; always said with the watch |
| chaotic (by the glow) | glow value $v > 0.5$ on the 6.67 s glow map ($v$ in §0.5), that is, the twins' mean gap $\bar d$ above 0.032 (chapter 5); a statement about the map, not about the pendulum. Not the same test as "parted" |
| glow map, window map, disc map | 921 600 strikes watched 6.67 s; 8 294 400 strikes watched 958 s (42.13 % parted); 823 471 strikes up to 600 J watched 3900 s (16.93 % parted) |
| the eye; pupil, iris; streak | the shape seen on any map; strikes below 9.8 J and from 9.8 to 39.2 J; the two lines of near-borderline strikes |
| spin, fold; bend; folded, fold through | turning of the whole pendulum; a motion that changes the bend (chapter 8); the angle $\Delta = \theta_2 - \theta_1$ at the elbow; the pose $\Delta = \pi$, lower rod laid back along the upper one; the bend passing $\pi$ (chapter 9) |
| floor, strobe, leaf, book, wall | an energy surface; the flash $\theta_1 = 0$, $\dot\theta_1 > 0$; one energy's picture on it; the leaves stacked; the strikes in the book |
| alignment strobe | a second flash, at the moments the two rods line up: the bend $\Delta$ passes a multiple of $2\pi$ while increasing ($\dot\Delta > 0$) (chapter 12) |
| islands, sea | closed loops of strobe dots; scattered dots |

Every later word is defined where it first appears (the full word list: Data note 2).

## 0.5 Symbols

One symbol has one meaning in the whole story. Each is defined again where it first appears; this table is for looking
up. Bold letters are vectors ($\boldsymbol\theta = (\theta_1, \theta_2)$, $\mathbf p = (p_1, p_2)$), and a dot is a rate of change in time.

**Machine, strike, energies (chapters 1 to 3)**

| Symbol | Meaning | Unit | Ch. |
|---|---|---|---|
| θ₁, θ₂ | angle of the upper, lower rod from straight down | rad | 1 |
| **θ** | (θ₁, θ₂) | rad | 1 |
| Δ | bend of the elbow, Δ = θ₂ − θ₁ | rad | 1 |
| θ̄ | mean angle, (θ₁ + θ₂)/2 | rad | 11 |
| m₁, m₂; l₁, l₂ | masses; lengths of the rods | kg; m | 1 |
| a₁, a₂ | distance of a rod's centre of mass below its upper pin | m | 1 |
| I₁, I₂ | moment of inertia of a rod about its centre | kg·m² | 1 |
| g | gravitational acceleration, 9.8 m/s² | m/s² | 1 |
| x, y, h | horizontal (right), vertical (down) coordinate; height h = −y | m | 1 |
| ζ | complex position of a point, ζ = y + i x; tip ζ = l₁e^{iθ₁} + l₂e^{iθ₂} | m | 2 |
| **r**_c1, **r**_c2, **r**_e, **r**_P | position of the centres, the elbow, a struck point | m | 1 |
| **e**_i, **e**′_i | (sin θ_i, cos θ_i), (cos θ_i, −sin θ_i) | 1 | 1 |
| O | the point about which an angular momentum is taken |  | 1 |
| A, B, C | inertias of T; C is **the tie** | kg·m² | 1 |
| M(Δ), M₀ | mass matrix; M₀ = M(0), the hanging pose | kg·m² | 1 |
| det M(Δ) | AB − C²cos²Δ | kg²·m⁴ | 1 |
| U₁, U₂ | height energies, U₁ = g(m₁a₁ + m₂l₁), U₂ = g m₂a₂ | J | 1 |
| U | diag(U₁, U₂), the stiffness matrix of small swings | J | 3 |
| T | kinetic energy (T₁, T₂ of each rod) | J | 1 |
| V | height energy, **V = U₁(1 − cos θ₁) + U₂(1 − cos θ₂)**, zero hanging | J | 1 |
| 𝓛 | Lagrangian, T − V | J | 1 |
| p₁, p₂; **p** | momenta conjugate to θ₁, θ₂ | kg·m²/s | 1 |
| P | matrix (**n**_s **n**_b) of the change from (θ₁, θ₂) to spin and bend angles, det P = 1 | 1 | 8 |
| L | p₁ + p₂, angular momentum of the whole pendulum about the pin | kg·m²/s | 1 |
| ℓ | angular momentum of one rod about a point (★ proof only) | kg·m²/s | 1 |
| H | Hamiltonian, T + V in (θ, p) | J | 1 |
| E | energy of the motion, E = T + V (so with V = 0 hanging, **E = K for every strike**) | J | 1 |
| **z** | state, (θ₁, θ₂, p₁, p₂) | rad, kg·m²/s | 1 |
| R | the reversal: the usual time reversal (θ, p, t) → (θ, −p, −t) followed by the mirror (θ, p) → (−θ, −p) (the two commute), so (θ, p, t) → (−θ, p, −t); fixed set: the four planes (θ₁, θ₂) ∈ {0, π}² |  | 1 |
| **F**(t) | force of a blow | N | 1 |
| Q_i | generalised force, **F**·∂**r**_P/∂θ_i | N·m | 1 |
| Ĵ | impulse of a blow, ∫**F** dt (always with the hat) | N·s | 1 |
| t_b | duration of a blow (t_b → 0) | s | 1 |
| r | distance of a struck point below the pin or below the elbow | m | 1 |
| K(p₁, p₂) | energy given by a strike to the hanging pendulum, ½ **p**ᵀM₀⁻¹**p** | J | 1 |
| K_min(p₂) | cheapest strike with a given p₂, (3/2)p₂² for equal rods | J | 2 |
| N_c | cells per side of the sheet (10 by default) | 1 | 2 |
| ω₁, ω₂ | normal-mode angular frequencies of small swings, ω₁ < ω₂ | rad/s | 3 |
| t₀ | natural time unit √(l₁/g), 0.31944 s for l₁ = 1 m | s | 3 |

**Phase space and twins (chapters 4 and 5)**

| Symbol | Meaning | Unit | Ch. |
|---|---|---|---|
| Φ(t) | Jacobian of the flow, ∂**z**(t)/∂**z**(0) | mixed | 4 |
| 𝒫 | Poincaré (return) map of a strobe |  | 4 |
| D𝒫 | Jacobian of 𝒫 |  | 4 |
| ψ₁, ψ₂ | angles on a torus (the two rhythms) | rad | 4 |
| Ω₁, Ω₂ | their rates | rad/s | 4 |
| J₁, J₂ | actions (the kept quantities that label a torus) | J·s | 4 |
| d(t) | gap between twins, √(δθ₁² + δθ₂² + δp₁² + δp₂²), angles in rad and momenta in kg·m²/s added as pure numbers | mixed (see §5.2) | 5 |
| d(0) = d₀ | starting gap of the twins, 10⁻⁴ (a shift of θ₁ by 10⁻⁴ rad) on every map | units of d (here a pure angle shift) | 5 |
| d̄ | time mean of min(1, d(t)) over the watch | mixed | 5 |
| v | glow value, clip(ln(1000 d̄)/ln 1000, 0, 1) | 1 | 5 |
| σ | largest Lyapunov exponent (limit definition in ch. 5) | 1/s | 5 |
| t* | parting time, first t with d(t) ≥ 0.1 | s | 5 |
| t_w | length of a watch: 6.67 s (glow map); 31.9, 95.8, 319, 958 s (100, 300, 1000, 3000 t₀); 3900 s (disc map); others named where used | s | 5 |
| Δt | time step: of the integration (chapter 5); in chapter 14 the controller's step, 1.108 ms | s | 5, 14 |
| n* | step count at parting, t* = n* Δt | 1 | 20 |

**The eye, its lean, spin and fold (chapters 6 to 10)**

| Symbol | Meaning | Unit | Ch. |
|---|---|---|---|
| G | ½M₀⁻¹, so K = **p**ᵀG**p** | 1/(kg·m²) | 2 |
| G₊, G₋ | principal values of G (3.961, 0.3246 for equal rods) | 1/(kg·m²) | 2 |
| β | tilt of the long axis of an equal-energy ellipse above the p₁ axis (22.5° equal rods) | rad (° in text) | 2 |
| η | angle between the p₁ and p₂ axes when the sheet is drawn on the spin and fold axes, cos η = −C/√(AB) (138.6°) | rad | 7 |
| S | the shear [[1, −C/B], [0, 1]] | 1 | 7 |
| Rot(·) | rotation matrix by the angle in brackets | 1 | 7 |
| φ | spin angle, the angle of the pendulum as a whole, φ = [(A+C)θ₁ + (B+C)θ₂]/I_s | rad | 8 |
| u | free weight in the derivation of φ, θ₁ = φ + uΔ; the choice is u = −(B+C)/I_s | 1 | 8 |
| **n**_s, **n**_b | spin direction (1, 1) and bend direction (u, 1 + u) in the θ plane | 1 | 8 |
| I_s | A + B + 2C, inertia of the pendulum held straight (8/3 kg·m²) | kg·m² | 8 |
| I_f | A + B − 2C, inertia folded back on itself (2/3 kg·m²) | kg·m² | 8 |
| I(Δ) | A + B + 2C cos Δ, inertia about the pin at bend Δ | kg·m² | 9 |
| I_b, I_b(Δ) | inertia of the bend: (AB − C²)/I_s = 7/96 kg·m²; at any bend det M(Δ)/I(Δ) | kg·m² | 8 |
| p_φ, p_Δ | spin and bend momenta; p_φ = L | kg·m²/s | 8 |
| X, Y | spin and fold coordinates of a strike, X = L/√(2I_s), Y = p_Δ/√(2I_b); K = X² + Y² | √J | 8 |
| 𝒯 | straightening map, (X, Y) = 𝒯**p** | √J/(kg·m²/s) | 8 |
| ℓ̂ | angular impulse of the elbow motor | N·m·s | 8 |
| χ | angle of a strike from pure spin on the (X, Y) axes: X = √E cos χ, Y = √E sin χ | rad (° in text) | 9 |
| χ_s | streak angle, cos²χ_s = I_f/I_s (60° for equal rods); streaks at ±χ_s, π ± χ_s | rad | 9 |
| ε | size of gravity's shake at high energy, ε = 2(U₁ + U₂)/E | 1 | 9 |
| μ | mass ratio m₂/m₁ | 1 | 10 |
| λ | length ratio l₂/l₁ | 1 | 10 |
| λ_max | length ratio at which the streaks open widest, √(3 + 1/μ) | 1 | 10 |

**Drawings, closed orbits, butterfly, catch (chapters 11 to 14)**

| Symbol | Meaning | Unit | Ch. |
|---|---|---|---|
| δ | lobe turn, the angle between successive lobes | rad | 11 |
| q, k | closure δ/2π = q/k (no common factor); k = number of lobes of a closed rosette | 1 | 11 |
| c | time-scale factor: θ(ct) is a motion for the strike c**p** when g = 0 | 1 | 11 |
| N₂ | whole turns of the lower rod after k lobes, θ₂(t_k) = 2πN₂ | 1 | 12 |
| t_k | time of the k-th alignment of the arms | s | 12 |
| Θ | closure gap of a near-closed orbit after k lobes, (θ₂ − 2πN₂, change of p₁) | rad; kg·m²/s | 12 |
| **F**_pin | force of the fixed pin on the pendulum | N | 13 |
| ρ | area weight in (θ₂, p₁) on the alignment strobe, ρ = Δ̇/θ̇₂ | 1 | 12 |
| Λ₊, Λ₋ | multipliers of a fixed point (4.9); Floquet multipliers of a closed orbit (1.01977 and 0.98062 for the butterfly) | 1 | 4, 12 |
| t_lap | period of a closed orbit (butterfly: 2.659405 s) | s | 12 |
| τ | motor torque at the upper pin | N·m | 14 |
| E_B, **z**_B(t) | energy and state of the target butterfly (410.38 J) | J; mixed | 14 |
| L_reach, L_reach,B | the angular-momentum lever of (14.3) and its butterfly value | kg·m²/s | 14 |
| Γ_E, Γ_A, Γ_{I,E}, Γ_{I,A} | gains of the pump-and-steer law (14.3) | see ch. 14 | 14 |
| **w** | state weights (1, 1, 0.05, 0.05) in the distance to the butterfly | mixed | 14 |
| d_B(**z**) | weighted distance of a state to the butterfly or its mirror | mixed | 14 |
| Φ_n, **b**_n | one-step state map and torque column along the orbit | mixed | 14 |
| **g**_n | what a unit torque at step n does to the state at the end of the lap, Φ_{N_lap−1}⋯Φ_{n+1}**b**_n | mixed | 14 |
| c_n | curvature of the step-n cost in τ_n, w_τ + **b**_nᵀΠ_{n+1}**b**_n | s·(N·m)⁻² | 14 |
| N_lap | steps per lap of the controller (2400) | 1 | 14 |
| W | controllability Gramian | mixed | 14 |
| 𝒥 | cost of the catch | mixed | 14 |
| w_τ | weight of the torque in 𝒥, 10⁻³ s·(N·m)⁻² | s·(N·m)⁻² | 14 |
| Π_n | Riccati matrix | mixed | 14 |
| Γ_n | LQR gain row, τ_n = −Γ_n δ**z**_n | N·m per unit state | 14 |
| α₀, α₁, α_Ψ | coefficients of the lock: α₀, α₁ of the torque law (computed each step), α_Ψ of the lobe drift (fitted) | see ch. 14 | 14 |
| Ψ | direction of the lobes of a turning rosette (the angle it has turned) | rad | 14 |
| Γ_Ψ | gain of the direction lock, 0.8 s⁻¹ | 1/s | 14 |
| Γ_Ė, Γ_L̇ | closing rates of the lock for E and L (2 and 1.5 s⁻¹) | 1/s | 14 |
| E_R | energy of the target turning rosette | J | 14 |
| L̄, L_ref | lap mean of L; its reference value in the lock | kg·m²/s | 14 |

**Long watches and geometry (chapters 15 to 20)**

| Symbol | Meaning | Unit | Ch. |
|---|---|---|---|
| X̃, Ỹ, Z | dome coordinates at any pose: (X̃, Ỹ) = Rot₀ M^{−½}**p**/√2, Z = √V; X̃² + Ỹ² + Z² = E | √J | 17 |
| Rot₀ | the fixed turn that sets the dome's axes | 1 | 17 |
| s | arc length of the Jacobi ruler, ds² = 2(E − V) d**θ**ᵀM d**θ** | J·s | 17 |
| κ | Gaussian curvature of the Jacobi ruler | 1/(J·s)² | 17 |
| ξ | gap between neighbouring geodesics of the ruler | J·s | 17 |
| Φ_ξ | monodromy of the Jacobi equation along a calm orbit | 1 | 17 |
| ϑ | turn per beat, cos ϑ = ½ tr Φ_ξ (78.4°) | rad (° in text) | 17 |
| D | dimension of a set of points (box-counting, or 1/slope of the nearest-neighbour test) | 1 | 17 |
| χ_w(E) | full width in χ of the chaotic layer at energy E (60° and 120° layers summed) | rad (° in text) | 18 |
| υ | aim error (Greek upsilon, not the glow value v): shift of a strike on the map grid (not the twins' gap d₀) | grid steps | 19 |
| f(υ) | share of strikes whose verdict changes under a shift υ | 1 | 19 |
| γ | uncertainty exponent, f ∝ υ^γ, D = 2 − γ | 1 | 19 |
| E_max | 600 J, energy bound of the disc map, X² + Y² ≤ E_max | J | 20 |

**Apparatus (the box of chapter 13 and appendix B only)**

| Symbol | Meaning | Unit | Ch. |
|---|---|---|---|
| ν | turning angle of the view | rad | 13, B |
| t_c | centre of the time axis | s | 13, B |
| r_w, ω_w | radius and rate of the drawing wheel | m; rad/s | 13, B |

---

### Data and checks

1. The numbers of the abstract (Fact): 921 600 strikes, 6.67 s, $10^{-4}$ rad, 9.8, 29.4, 39.2 J, 64 % (the page's share
   table gives 63.8 %), 22.5°: page abstract and sec. 5; window map and disc map: notation.md §7 and page sec. 42, 54.
   "On this short map none of them is chaotic by the glow" is the page's 0.0 % row below 9.8 J (sec. 5; Table 6.1), not a
   claim about the pendulum (chapter 3, §3.6). The 64 % is the share chaotic by the glow ($v > 0.5$), not the share
   parted; chapter 5 compares the two tests.
2. Nothing in this chapter is derived; the symbol table is copied from `../notation.md` §2 (with the chapter-local rows U,
   Θ, **F**_pin, Γ_Ė, Γ_L̇, E_R and the apparatus rows of that file), the word table from `../notation.md` §7, which holds
   the full word list. $|p_1| \le 35.56 = 20 \times 16/9$: chapter 2, Data note 2.

### Sources used

- 2swap, "Double Pendulums are Chaoticn't" (2025), 7:08 to 7:20; the renderer swaptube. Cited from the page, sec. 14 and
  25. Cold read, 12 December 2026: the video exists as named, on 2swap's YouTube channel, <https://www.youtube.com/watch?v=dtjb2OhEQcU>,
  published 11 July 2025, 8:58 long (search listing of the channel; the YouTube page title matches). No transcript could be
  read, so the scene at 7:08 to 7:20 rests on the page; the video was not watched.
