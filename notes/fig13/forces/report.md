# Special gravity values and driving forces: a read-only study for Fig. 13

Written 15 December 2026. Nothing was computed on Kaggle, no GPU, no render. The only calculations are two small CPU scripts
(seconds; sympy and numpy) kept beside this file: `check_scales_modes.py` and `check_ratio_scan_and_cost.py`.
**Part B (§9–§12, added 15 December): drives made of several periods, what stored data can and cannot do, a re-ranked film storyboard and the updated cost table (friction was dropped by Numa).**
Metric units throughout (kg, m, s, J).

Marks on every statement: **F** fact (derived and checked here, or read in a source I name); **I** inference (my reasoning from facts);
**O** opinion (my judgement). "Read" means I read the text; "abstract only" and "snippet only" are said where that is all I saw.

## 0. The answer in ten lines

1. **F. Gravity has no special values.** For the pendulum of Fig. 13 the numbers g, m₁, l₁ are *units*. The motion depends only on two
   shape numbers, μ = m₂/m₁ and λ = l₂/l₁, and on one dimensionless energy ε = E/U₂ (U₂ = g m₂ l₂/2, the gravity energy of the lower rod).
   Doubling g is the same experiment as hitting √2 times harder and watching 1/√2 as long (§2.1). The repository already proved this to the last bit
   (`notes/fig13/master/bigspace/gravity_scaling.py`).
2. **F. The special values live in ε and in (μ, λ), not in g.** Three flip energies 2U₂, 2U₁, 2(U₁+U₂) (9.8, 29.4, 39.2 J at m = l = 1 kg, m; g = 9.8 m/s²), and the
   line λ = 2 + 1/μ where the first two swap order (§2.2). "g → 0" is the same as "ε → ∞": the free double rotor, integrable (§2.3).
3. **F. The frequency ratio of the two small-oscillation modes covers 1.16 to 24 over μ, λ ∈ [0.01, 100]**, equals 2.68 at μ = λ = 1, and passes the strongest
   allowed resonance, 1:3, along a curve through (μ, λ) = (1, 0.54) and (1, 3.3) (§2.4). On my scan its minimum, 1.16, sits at μ = 0.01, λ = 1, the edge of the scanned range; the exact 1:1 point is the limit μ → 0 at λ = 1 (§2.4).
4. **F. Driving the pivot up and down is the same thing as making g periodic in time** (Acheson 1993, read in full). So the two halves of your question are one question:
   g(t) = g[1 + γ cos Ωt], γ = aΩ²/g (§3.1).
5. **F. Known and read: parametric drive of the double pendulum gives Floquet tongues, chaos, rotations, and stabilisation of the upside-down state** (Sarkar 2023; Acheson 1993; Liu 2023 abstract only).
   Fractal basin boundaries and riddled basins need *friction*; our pendulum has none (§3.3).
6. **F. A kicked double rotor exists in the literature, but it is the dissipative one** (Feudel et al. 1996 snippet; Wagemakers 2025 read). I found no study of a
   *conservative kicked double pendulum with gravity* mapped by twin-parting time. Absence in three free searches is not proof of absence.
7. **O. Best new picture for the money:** the *control plane*, Ω/ω against γ, coloured by the parting time of a twin pendulum. One trajectory pair per pixel, so
   1 million pixels cost about 0.13–0.3 GPU-hours (§5). It is the Arnold-tongue picture of the double pendulum, on our colour scale.
8. **O. Second:** the Kapitza island, the region of release angles near "both rods up" that a given vibration holds up (about 0.1 GPU-hour).
9. **O. Zero-cost first step:** draw the resonance curves of §2 over the 17 × 17 stored shape maps and see whether anything lines up (no run needed).
10. **Total of everything proposed: about 0.8 GPU-hours (up to 1.6)**, the cheap core about 0.2–0.4, of the 30 h weekly quota (last week used 28 h). Nothing starts without Numa's word.

---

## 1. Setting and notation (the model of Fig. 13)

Two uniform rods, masses m₁, m₂, lengths l₁, l₂, absolute angles θ₁, θ₂ from the downward vertical, momenta p₁, p₂ (kg m²/s).

    T  = ½ ( A θ̇₁² + 2 C cos(θ₁−θ₂) θ̇₁ θ̇₂ + B θ̇₂² )
    A  = (m₁/3 + m₂) l₁²,   B = m₂ l₂²/3,   C = m₂ l₁ l₂ / 2
    V  = − U₁ cos θ₁ − U₂ cos θ₂,   U₁ = g l₁ (m₁/2 + m₂),   U₂ = g m₂ l₂ / 2

At m = l = 1 kg, m and g = 9.8 m/s²: A = 4/3, B = 1/3, C = 1/2 kg m², U₁ = 14.7 J, U₂ = 4.9 J. This is the check in `check_scales_modes.py` (first line of its output) and
agrees with the header of `tools/fig13/kaggle_fractal_deep.py` quoted in `notes/fig13/kaggle/inventory.md` §3.
The page's kick: start at θ = 0, momentum (p₁, p₂), twin offset 10⁻⁴ rad in θ₁, parting time t* when the 4-D gap reaches a threshold.
(Convention note: the literature paper I read, Jiménez-López & García-Garrido 2024, uses point masses and α = l₁/l₂, σ = m₁/m₂. Ours is λ = l₂/l₁, μ = m₂/m₁ and uniform rods; the structure is the same, the numbers differ.)

---

## 2. Question 1: special values and relations among the parameters

### 2.1 Finding 1 (F, derived and checked here): only μ, λ and ε matter

Scale p = √(B U₂) q, t = √(B/U₂) τ, E = U₂ ε. Then

    H̃ = ½ qᵀ M̃⁻¹(Δ) q − u cos θ₁ − cos θ₂,     M̃ = [[a, c cos Δ], [c cos Δ, 1]],   Δ = θ₁ − θ₂
    a = A/B = (1+3μ)/(μλ²),   c = C/B = 3/(2λ),   u = U₁/U₂ = (1+2μ)/(μλ)

The three printed identities in `check_scales_modes.py` confirm a, c, u as functions of (μ, λ) only: **g, m₁, l₁ have dropped out.** Doubling g is the repo's s = 2 case (`gravity_scaling.py`:
angles unchanged, t' = t/√s, p' = p√s; checked bit for bit at s = 1/4 and 4 for 200 kicks, 2000 steps).
Point-mass version of the same reduction: Jiménez-López & García-Garrido 2024, section 2 (read in full), which also gives the compact matrix form of Hamilton's equations.

*What this means for the films.* In the stills of the family-line film at g = 0, 2.5, 5.21, 7.92 m/s² (`/mnt/project-files/films/family-lines-stills/gravity-0-to-7.9.jpg`, viewed) the straight
family lines of g = 0 grow a curled, structured core as g grows, and the core grows with g. **I:** at fixed momentum axes this is the *same* natural-unit picture, zoomed: the core
size scales like √g, because the kick energy that matters is ε = K/U₂ and U₂ ∝ g. I did not measure the core size in the stills, so the √g is a prediction, checkable by rescaling the frames by √(g/g₀).

*Strongest case against.* The parting time t* uses a gap that adds radians to kg m²/s (the repo already flags this, `big-space-session` note and `gravity_scaling.py` header); at g′ = sg the momentum part of the gap weighs √s more, so t* is not invariant *by definition*, only the motion is.
And a finite twin offset (10⁻⁴ rad) is a fixed number in angle but not in natural momentum. So pictures built from t* with the raw gap would differ by more than a zoom. How much is unmeasured.
*Assumptions:* point kick at θ = 0 in both frames; same twin definition; rigid uniform rods. *What would break it:* any g-dependent element in the definition of the picture (a fixed momentum window, a fixed gap, a fixed watch time in seconds).

### 2.2 Finding 2 (F): the special energies, and when they swap or coincide

Saddle energies above the minimum: Down-Up 2U₂, Up-Down 2U₁, Up-Up 2(U₁+U₂). For the equal-rod case 9.8, 29.4, 39.2 J, ratios 1 : 3 : 4 in units of 2U₂ (check output).
They swap order when U₁ = U₂, i.e. **λ = 2 + 1/μ** (solved symbolically in the script; the repo's page note has the same statement: `notes/fig13/ratio-study/state-prompt-b.md`).
For point masses the same swap is α(1+σ) = 1 (Jiménez-López, eq. 38–40, read).
**F (checked):** the two rods can never be exchange-symmetric: A = B and U₁ = U₂ together have no positive (μ, λ) solution (the script finds none; algebraically 1 + 3μ + μ² = 0). So there is no shape with a θ₁ ↔ θ₂ symmetry.

### 2.3 Finding 3 (F): g = 0 is the free double rotor, integrable; gravity is the perturbation, measured by 1/ε

At U₁ = U₂ = 0 the Poisson bracket {H, p₁ + p₂} = 0 (sympy: exactly 0; with gravity the bracket equals −(U₁ sin θ₁ + U₂ sin θ₂), also printed). Two degrees of freedom, two commuting integrals (H and p₁+p₂): Liouville-integrable, motion on tori.
The repo says the same in words (`master/what-is-the-big-space.md` §4: "gravity off is the limit of very hard kicks").
Its consequence for the data: at high kick energy chaos is confined to four thin trunks, width ∝ E^(−0.866 ± 0.021) (`notes/fig13/tree-edges/REPORT.md`, CPU measurement, chi² 2.4 for 4 dof), which is what a weak perturbation (strength ∝ 1/ε) of an integrable system with a separatrix looks like (**I**).
Literature on the double pendulum's integrability: with gravity it is **non-integrable** (Salnikov 2013, abstract only: monodromy generators do not commute; Stachowiak & Szumiński 2015 prove it for two restricted double pendula, abstract only).
I have not verified a statement "for every (μ, λ)"; I found no special integrable gravity case (Lagrange, Kovalevskaya tops came up in the search, but those are rigid bodies, not double pendula).

*Case against 'gravity is a small perturbation': ε → ∞ is a statement about the kick, not about gravity; a pendulum at rest on the sheet's centre has ε → 0 whatever g is.*

### 2.4 Finding 4 (F, computed): the two small-oscillation frequencies and their ratio

From det(K − ω² M₀) = 0 at the hanging position: with w = ω² B/U₂,

    (a − c²) w² − (u + a) w + u = 0.

Equal uniform rods: ω² = (3 ± 6/√7) g/l, i.e. 5.268 and 0.732 g/l (script), **which matches Acheson 1993 (read): "ω_max,min = (3 ± 6/√7)^½ (g/l)^½"**. At μ = λ = 1 the ratio ω₊/ω₋ = 2.682. (Point masses would give 1 + √2 = 2.414; the page's rods do not.)
On μ, λ ∈ [1/4, 4] (the 17 × 17 grid of the shape station) the ratio runs 1.90 to 4.88. On the wider range [0.01, 100]² it runs 1.16 to 24.5.
Rows μ = 1/4…4, columns λ = 1/4…4 (every fourth point; script output):

        λ=0.25  0.5   1     2     4
    μ=0.25  2.83  2.19  1.91  2.02  2.50
    μ=0.5   3.32  2.60  2.27  2.35  2.81
    μ=1     3.89  3.07  2.68  2.72  3.18
    μ=2     4.44  3.52  3.07  3.08  3.54
    μ=4     4.88  3.87  3.37  3.36  3.82

*Resonance curve.* The ratio equals 3 at λ ≈ 0.54 and λ ≈ 3.3 for μ = 1; at λ ≈ 0.32 for μ = 0.5; at λ ≈ 0.75 and 2.5 for μ = 1.41. The curve closes around μ ∈ [0.35, 1.5] (script output; roughly 3-digit accuracy on a 400-point scan per μ).
**I (normal-form reasoning, standard but not sourced here):** V and T are even under (θ, p) → (−θ, −p), so no cubic terms; the lowest-order resonance among two modes is 1:3 (fourth order), and 1:2 is weaker (sixth order). That is why 1:3 is the interesting curve.
*Degenerate 1:1 point:* as μ → 0 the upper rod swings as a free uniform rod, ω² = 3g/(2 l₁), and the light lower rod as a free rod too, ω² = 3g/(2 l₂). They are equal exactly at λ = 1, so **(μ → 0, λ = 1) is a 1:1 degeneracy, approached as the ratio → 1.16 at μ = 0.01** (script; I did not search for the exact asymptotic splitting, expected ∝ √μ, **I**).
In that limit the upper rod is an undisturbed simple pendulum and the lower rod a pendulum on a moving pivot, the restricted problem (**I**); this puts the driven-pendulum literature directly under our feet.

*Case against the resonance curves mattering for Fig. 13:* the linear modes describe amplitudes of a few degrees; the page's maps run kick energies up to 600 J ≈ 120 U₂. The pupil of the eye (below 2U₂) is a tiny central patch. The resonance may be invisible in the maps.
*Falsifiable test, zero cost:* compare the stored 17 × 17 shape maps with the ratio contour (proposal P0).

### 2.5 Finding 5 (F, read): chaos versus shape and energy is already measured, with caveats

- Jiménez-López & García-Garrido 2024 (read in full): chaos indicator from Lagrangian descriptors on a Poincaré section, 9 × 9 grid in (α, σ), 170 energies each, 10⁴ starts. For a given mass ratio the **chaotic fraction is largest at equal lengths** (α = 1) and falls as the lengths differ; sudden peaks and valleys of the fraction against energy (up to ±15 %, e.g. σ = 8, E 16–19 in units m₂ l₂ g) signal bifurcations and the birth and death of KAM islands; low-energy growth fits an exponential, high-energy decay an exponential (R² 0.9586 against 0.8048 for a line over a window up to 130 units above the top saddle). They themselves warn that the asymptote is unknown.
- Cabrera, Leonel & Martí 2023 (abstract only): chaotic fraction grows exponentially at low energy, then falls at high energy (equal masses and lengths).
- Rafat, Wheatland & Bedding 2008 (abstract only): double *square* pendulum, chaos sets in at lower energy than for point masses.
- **Conflict worth stating:** their exponential decay up to ≈ 130 energy units contrasts with our measured power law E^(−0.866) over 600–19 200 J (≈ 120–3900 U₂). **I:** a power law on a long range can look like an exponential on a short one; their window is two orders shorter. They do not cover our window and we do not cover their low energies.
- Parker, Goluskin & Vasil 2021 (abstract only): the set of rest positions that do not flip within a time window is a fractal; useful as the "flip-time" cousin of our t*.

---

## 3. Question 2: driving forces

### 3.1 Finding 6 (F, read): pivot vibration is gravity made periodic

Acheson, *A pendulum theorem*, Proc. R. Soc. A 443 (1993) 239–245 (read in full): moving the pivot as h(t) = −e cos ω₀t replaces g by the apparent gravity g + ḧ = g + eω₀² cos ω₀t.
Each small-oscillation mode then obeys a Mathieu equation X″ + (α_i + β_i cos T) X = 0, T = ω₀t, with α_i = −ω_i²/ω₀² and β_i = −ω_i² e/g for the *inverted* state. For N pendulums stacked up the *linear* stability window in the (e, ω₀) plane is, at high frequency,

    √2 g /(ω₀ ω_min) < e < 0.450 g / ω_max²           (Acheson, eq. 2.1; my reading of the garbled scan, checked: it reproduces his printed equal-rod numbers 1.653 and 0.085)

so the inverted double pendulum is held up if ω₀ ≳ 3.14 ω_max²/ω_min. For two equal uniform rods: 1.653 √(g/l)/ω₀ < e/l < 0.085 (Stephenson 1908–09 originally). Acheson reports numerics and experiments showing the stabilised states for N = 1, 2, 3 recover from large disturbances (Acheson & Mullin 1993, Nature, cited there, not read).
**I** (sign change of Acheson's g → −g argument, not in his paper): in the *hanging* state the signs flip (α_i = +ω_i²/ω₀²) and the tongues are the usual Mathieu parametric-resonance tongues at ω₀ = 2ω_i/n. **I:** the two modes give two families of tongues, which coincide where ω_max/ω_min = n/m, so the rational-ratio curves of §2.4 become the places where tongues of the two modes overlap. This is the direct bridge from "special parameter values" to "forcing".

### 3.2 Finding 7 (F, read as stated): what the driven double pendulum is known to do

- Sarkar, Kumar & Khastgir, Phys. Rev. E 108, 024210 (2023) (abstract only): damped coplanar double pendulum, pivot driven vertically with amplitude a and frequency ω. Floquet multipliers for each equilibrium; harmonic and subharmonic periodic swings; chaotic swings or rotation at larger a; equal-mass normal modes pinched onto lines; stabilisation of partly or fully inverted states.
- Liu et al., Chaos, Solitons & Fractals (2023) (abstract via Consensus only): isospike diagrams in the frequency-amplitude plane; shrimp-shaped periodic islands, a "quint point" where five stable phases meet, an "eye of chaos" with nested rings, chiral structures; experimental confirmation.
- Dudkowski et al., Nonlinear Dynamics (2020) (abstract only): parametrically excited double pendula are hyperchaotic; the length of the chaotic *transient* is extremely sensitive to parameters and starts, and the final attractor is hard to determine.
- Avanço et al., ZAMM (2021) (abstract only): subharmonic and main-resonance drive, similarity with the parametric pendulum.
- Amer et al., Nonlinear Dynamics (2024) (abstract only): pivot on a Lissajous path, multiple-scales analysis, bifurcation and Lyapunov spectra.
All of these are **damped** and map the *control plane* (drive amplitude against frequency). That is the picture style I propose to reuse (§5, P1).

### 3.3 Finding 8 (F): kicked systems and the fractal structures

- **Kicked rotor and standard map:** p′ = p + K sin θ, θ′ = θ + p′ (Wikipedia "Standard map", read; it quotes the usual references Chirikov 1969 and Chirikov 1979 Phys. Rep. 52, 263, not read). The critical K ≈ 0.9716 is the value I remember being quoted (Greene); Wikipedia shows an orbit picture at K = 0.971635 but I read no source stating it is the critical value in the pages I fetched. Chirikov's 2000 paper (arXiv:nlin/0006021, abstract only) improves the estimate to 2.5 × 10⁻⁴ accuracy by directly timing the transition between neighbouring resonances.
- **Kicked double rotor (dissipative):** Feudel, Grebogi, Hunt & Yorke, Phys. Rev. E 54, 71 (1996): "Map with more than 100 coexisting low-period periodic attractors" (title and search snippet only; the publisher page refused the fetch). The map as written in Wagemakers 2025 (read, Eq. 4): angles advance by M(T)·(θ̇) and the angular velocities relax with friction ν between kicks of strength f₀ sin θ. As ν → 0 the number of coexisting orbits grows and the basins are fractal and intertwined. **That model is not ours: it has friction and a constant mass matrix.**
- **Basins:** Gwinn & Westervelt, Phys. Rev. A 33, 4143 (1986): fractal basin boundaries in the *driven damped* pendulum (snippet only). Ott et al. riddled basins and the Aguirre–Viana–Sanjuán review, Rev. Mod. Phys. 81, 333 (2009) (snippet only; the riddled basin example is described in Wagemakers, read). Wagemakers 2025 ("Basins of attraction: a dynamical zoo") is a catalogue with code (`github.com/awage/BasinsCollection`).
- **KAM and Arnold tongues:** Arnold tongues are regions of constant rotation number in the plane of drive strength and frequency, tongue width ∝ |K|^q for the ratio p/q (Wikipedia "Arnold tongue", read). KAM tori divide a 3-D energy shell and Arnold diffusion appears from three degrees of freedom (the repo's note cites Wikipedia for these, not re-read here).
**Fractal-or-special structure requires an attractor or a separatrix to be tracked.** With friction: basins of attraction (flip counts, final state). Without friction (our case): twin parting time, flip time, island boundaries.

**O/I on *our* kicked system.** Our kick is a single, position-independent impulse (p₁, p₂) at θ = 0 followed by free motion. The standard-map analogue is *not* repeating that kick; it is
**pulsing gravity**: g(t) = g T Σₙ δ(t − nT). Then each period: free flight for T under the g = 0 Hamiltonian (integrable, §2.3), then p_i ← p_i − T U_i sin θ_i (a position-dependent kick). That is a genuine **conservative kicked double rotor with a θ-dependent mass matrix**; its single-rotor limit is the standard map with K = U T²/B-type strength (**I**, I did not derive the exact K; the factor depends on which rod). I did not find this exact model in the literature (§0 point 6).

---

## 4. Findings ranked by promise (and the strongest case against each)

| # | Finding | Mark | Why it is promising | Strongest case against |
|---|---|---|---|---|
| 1 | The drive ≡ periodic g(t); one control plane (Ω/ω, γ) replaces both "special g" and "driving force" | F (Acheson) | Establishes a single, cheap family of pictures | The drive adds energy: t* is defined for a fixed shell; with damping t* is meaningless (twins converge). |
| 2 | Mathieu/Arnold tongues of the *hanging* pendulum, with mode-coincidence at rational ω₊/ω₋ | F+I | Predicts where tongues overlap from §2.4; literature (Sarkar, Liu) shows rich structure to compare | The linear tongues describe small amplitude; large-amplitude structure (shrimps, eye of chaos) is nonlinear and may not follow the ratios. |
| 3 | Kapitza island: release angles near "both up" that stay up under vibration | F (linear) + I (nonlinear) | A striking, controlled special structure; Acheson shows robustness | Linear window only; nonlinear basin untested here; damping helps real systems and we have none. |
| 4 | Pulsed-gravity kicked double rotor (standard-map analogue) | I | Directly links to Chirikov overlap and KAM breakup; exact map in the g = 0 limit | Not our kick; K-values and the mass matrix make the analogy loose; the link to Fig. 13 pictures is indirect. |
| 5 | g has no special values; only ε, μ, λ | F | Clears a wrong picture; gives the right axes | The t* gap mixes units; the picture does depend on g through that definition. |
| 6 | 1:3 resonance curve and λ = 2 + 1/μ line over the 17 × 17 shape maps | F (curves) / I (relevance) | Costs nothing | The sheet integrates over 0–600 J; the linear resonances live below 2U₂ and may be invisible. |
| 7 | μ → 0, λ = 1: degenerate 1:1 point, restricted problem | F (limit) / I (physics) | A sharp, symmetric special point; links to the driven pendulum | Outside the stored grid (μ_min = 1/4); needs new runs; Numa closed denser grids on 10 Dec (this is a *line extension*, his call). |
| 8 | Fractal/riddled basins, intermingled basins | F | Rich literature | Need friction or an extra model; not defined for our conservative system. |
| 9 | Integrable special shapes | none found | — | I found none; absence is not proof (free search only). |

---

## 5. Reuse and the proposed new runs (nothing starts without Numa)

### 5.1 What is already computed and what it can carry (from `notes/fig13/kaggle/inventory.md`, `gpu-audit/REPORT.md`, `shape-slider` memory)

| Set | Content | Can serve |
|---|---|---|
| `grid17` | 285 of 289 shape maps (μ, λ ∈ 1/4…4, log grid), 480 × 270, 100 units = 31.9 s watch; raw maps and end states of unparted kicks in R2 `data/fig13/fractal-time/runs/kaggle/grid17/`, 2.2 GB | P0, P5; basis for any shape statistic |
| `mu48`, `lam48`, `cdiag48` (μ = λ), `canti48` (μ = 1/λ) | 48 maps each along lines through the shape plane | P0 along lines |
| `ratio study` | 97 maps incl. 16 SI ones: g, m, l sliders (mean-capped-gap measure, superseded) | the only stored **g-varied** maps: collapse test of §2.1 (P4) |
| `r1` and `z1`–`z4`, `eye`, `eye-in-time` (1536², to 600 J, 2000 s) | energy stack and eye, one shape (μ = λ = 1) | reference for any drive-on picture of the same eye |
| `tree-edges` (CPU, in git) | trunk widths at 600–19 200 J | high-ε (small g) scaling check |
| `gravity_scaling.py` | g-scaling bit-exact | already settles P4's exact part |

### 5.2 Relations that let us compute less (all F unless marked)

1. **Scaling:** g, m₁, l₁ do not need runs: one natural-unit map per (μ, λ, ε-window) covers every value (§2.1). Only the *gap definition* must be fixed in natural units first.
2. **Interpolation in (μ, λ)** is what the shape slider already does (worst gap factor ~1.13, cross-fade): new shape data can be skipped where the contours show nothing.
3. **Perturbation:** at high ε gravity enters at order 1/ε (§2.3), so the far outer sheet needs no new run; only ε ≲ a few hundred does.
4. **One trajectory per pixel in the control plane** instead of a 4-D grid: 10⁶ runs buy a full (Ω, γ) picture.

### 5.3 Cost model

Calibration (F, from `notes/fig13/gpu-audit/REPORT.md` and `shape-slider.md`): `grid17` took ≈ 5,437 s for 285 maps of 480 × 270 kicks at 100 units on 2 × Tesla T4, i.e. **1.47 × 10⁻⁴ s per kick per 100 units**. A pure no-early-exit model at the measured 5.24 × 10⁸ RK4 steps/s gives 19 s per 480 × 270 map at 100 units, matching the measured 19.1 s (`check_ratio_scan_and_cost.py`). I treat the estimates below as ±2×; the forcing term adds one cosine per step (**I**, ≲ 20 %).
Weekly quota 108,000 s = 30 h (read from the audit); last week used 28.0 h.

### 5.4 Proposed runs

| # | What | Picture | GPU cost (est.) | Needs Numa's yes? |
|---|---|---|---|---|
| **P0** | Statistic per stored shape map (chaotic share, mean log t*) over the 17 × 17 plane; overlay the ω₊/ω₋ = 3 curve and λ = 2 + 1/μ | one heat map of the shape plane with two curves | **0 GPU**; CPU minutes; needs raw t* arrays from R2 (route via a transit workflow, see `film-c` memory; or I can work from the painted 320 × 180 previews, which lose the t* values) | reading R2 data and a CI workflow: yes |
| **P1** | **Control plane**: μ = λ = 1; fixed start (small angle, then one chosen kick energy); axes Ω/ω₋ ∈ [0.2, 3.5] against γ ∈ [0, 0.8] (1024 × 1024); colour = twin parting time (scale v2); 300 units (≈ 96 s) | Mathieu/Arnold tongues of the double pendulum, second family coinciding where ω₊/ω₋ is rational | 1.05 M pairs × 1.47e-4 s × 3 ≈ **460 s = 0.13 GPU-h** (≤ 0.3 h at ×2) | yes |
| **P1b** | the same plane at the two shape points of the 1:3 curve (λ = 0.54, 3.3) and at a point off the curve | compare tongue coincidence with and without resonance | 3 × 0.13 = **0.4 GPU-h** (optional) | yes |
| **P2** | **Kapitza island**: μ = λ = 1; pick (e/l, ω₀) inside the window of §3.1; grid of release angles (θ₁, θ₂) near (π, π), 512 × 512; colour = time to fall (parting-free) | basin of the stabilised inverted state; its edge | 262 k runs × 3 (300 units) × 1.47e-4 ≈ **115 s ≈ 0.03 GPU-h**; first the linear Floquet map (CPU seconds) to reproduce Acheson's window and choose (e, ω₀) | yes |
| **P3** | **Pulsed-gravity kicked double rotor**: strength K (T U/B) against stroboscopic phase portraits in (θ₁, p₁), 2,000 starts × 2,000 kicks; chaotic share against K for three shapes | standard-map-style portraits and chaotic-fraction curve with a Chirikov-type transition | CPU only (≈ minutes); GPU **≈ 0.1 h** if the chaotic fraction is mapped on a 4-D slice | yes |
| **P4** | Scaling demonstration using the stored g-varied maps (the 16 SI maps of the ratio study) and the film's g-frames, rescaled by √(g/g₀) | two rows: raw axes, rescaled axes | **0 GPU** | reading R2: yes |
| **P5** | Extend one line: μ = 1/8, 1/16, 1/32, 1/64 at λ = 1, 480 × 270, 100 units | approach to the degenerate 1:1 point | 4 × 19 s ≈ **76 s = 0.02 GPU-h** | yes (and it extends a range, it is not a denser grid) |
| **P6** | Drive on *the eye*: 1280 × 720 kick sheet of the base shape with the pivot driven at a tongue centre, an edge and outside the tongue | the sheet's colour map with drive: chaos map in three regimes | 3 × 135 s ≈ **0.11 GPU-h** | yes |
| | **Sum if all are done** | | **≈ 0.8 GPU-h at the model, up to 1.6 h at ×2** (P1b included); the cheap core P0 + P1 + P2 + P5 is **≈ 0.2–0.4 GPU-h** | |

*Stopping points* (so no run is bigger than its question): after P1 the tongue picture decides whether P1b and P6 are worth running; after P0 the resonance curve decides whether P5 is.
*Where failures can happen* (for the day Numa starts one): Kaggle queues silently (audit lesson: never requeue a queued job); T4 only (no strong 64-bit card); mixed-unit gap definition must be fixed *before* any run, otherwise the collapse test of §2.1 fails for a reason that is not physics.

### 5.5 Three-D scenes and Numa's film rule

None of P0–P6 needs a 3-D scene. If P2 is later shown as a height field: height = time to fall (s, up = longer), colour = the same quantity through the scale v2; if P1 is stacked over γ, the third axis is the drive amplitude γ (dimensionless), up = stronger drive. To be stated on screen if ever built.

---

## 6. Assumptions, and what would break them

1. Uniform rods, rigid, frictionless pivots, point kick at θ = 0 (the page's model). Friction would change §3.3 completely.
2. The twin gap definition (4-D Euclid, 10⁻⁴ rad offset) is the same in all comparisons.
3. Cost model from `grid17` at moderate energy; high-energy kicks (3000-unit watches) cost up to 30× per kick.
4. §2.4's resonance relevance to the sheet is an open question, not a result.
5. The 1:2 versus 1:3 resonance order uses a standard normal-form argument I did not look up in a source.
6. Acheson's inequality (2.1) was read from a garbled scan; I verified it against the two numbers printed in his own equal-rod example.

## 7. What I did and did not read

Read in full: Jiménez-López & García-Garrido arXiv:2403.07000; Acheson 1993 (Proc. R. Soc. A 443); Wagemakers arXiv:2504.01580 (the kicked double rotor and riddled-basin sections only, programmatically sliced from the full text); Wikipedia "Standard map" and "Arnold tongue"; the repo files named above.
Abstract only: Salnikov arXiv:1303.4904; Stachowiak & Szumiński arXiv:1511.01850; Cabrera et al. arXiv:2312.13436; Rafat et al. arXiv:0812.0393; Sarkar et al. arXiv:2208.03292; Parker et al. arXiv:2106.13518; Chirikov arXiv:nlin/0006021; Liu et al., Dudkowski et al., Avanço et al., Amer et al. (via the Consensus search).
Snippet only / blocked: Feudel et al. 1996, Qin & Zhang 2024, Gwinn & Westervelt 1986, Aguirre et al. 2009 (publisher pages refused the free reader; not tried on a paid route, which needs Numa's yes under the web-tool ladder).
Tools used: WebSearch, TinyFish fetch and search, Consensus (free rungs); shell fetches to arxiv.org were refused by the proxy and were not retried. No Firecrawl.

## 8. Sources

- Jiménez López J., García-Garrido V.J., *Chaos and Regularity in the Double Pendulum with Lagrangian Descriptors*, arXiv:2403.07000 (2024).
- Acheson D.J., *A pendulum theorem*, Proc. R. Soc. Lond. A 443, 239–245 (1993). Copy read: s3-us-west-1.amazonaws.com/fermatslibrary/… (A_Pendulum_Theorem.pdf).
- Sarkar R., Kumar K., Khastgir S.P., *Motion of a parametrically driven damped coplanar double pendulum*, Phys. Rev. E 108, 024210 (2023), arXiv:2208.03292.
- Liu Z. et al., *Non-quantum chirality and periodic islands in the driven double pendulum system*, Chaos, Solitons & Fractals (2023).
- Dudkowski D. et al., *Is it really chaos? The complexity of transient dynamics of double pendula*, Nonlinear Dyn. (2020).
- Salnikov V., *Integrability of the double pendulum – the Ramis' question*, arXiv:1303.4904.
- Stachowiak T., Szumiński W., *Non-integrability of restricted double pendula*, Phys. Lett. A 379, 3017 (2015), arXiv:1511.01850.
- Cabrera S., Leonel E.D., Martí A.C., *Regular and chaotic phase space fraction in the double pendulum*, arXiv:2312.13436.
- Rafat M.Z., Wheatland M.S., Bedding T.R., *Dynamics of a double pendulum with distributed mass*, Am. J. Phys. (2009), arXiv:0812.0393.
- Parker J.P., Goluskin D., Vasil G.M., *A study of the double pendulum using polynomial optimization*, Chaos 31, 103102 (2021), arXiv:2106.13518.
- Feudel U., Grebogi C., Hunt B.R., Yorke J.A., *Map with more than 100 coexisting low-period periodic attractors*, Phys. Rev. E 54, 71 (1996).
- Wagemakers A., *Basins of Attraction: A Dynamical Zoo*, Int. J. Bifurcation Chaos (2025), arXiv:2504.01580.
- Gwinn E.G., Westervelt R.M., *Fractal basin boundaries and intermittency in the driven damped pendulum*, Phys. Rev. A 33, 4143 (1986).
- Aguirre J., Viana R.L., Sanjuán M.A.F., *Fractal structures in nonlinear dynamics*, Rev. Mod. Phys. 81, 333 (2009).
- Chirikov B.V., *Critical perturbation in standard map: a better approximation*, arXiv:nlin/0006021 (2000); Chirikov B.V., Phys. Rep. 52, 263 (1979) (cited, not read).
- Wikipedia, "Standard map"; "Arnold tongue".
- Repo: `notes/fig13/master/what-is-the-big-space.md`, `master/bigspace/gravity_scaling.py`, `tree-edges/REPORT.md`, `kaggle/inventory.md`, `gpu-audit/REPORT.md`, `ratio-study/state-prompt-b.md`; stills `films/family-lines-stills/gravity-0-to-7.9.jpg`.

---

# Part B (extension, 15 December 2026): several drive frequencies, a film storyboard, and what stored data can and cannot do (friction dropped)

Still read-only. Nothing was run on Kaggle, no GPU, no render. Same marks: **F** fact, **I** inference, **O** opinion.

## 9. Friction: dropped (Numa, 15 December)

Numa is not interested in friction, so the friction stage and its films (the former F9 "friction melts the basins" and F10 "ringdown") are **removed from the plan**. The base stays frictionless and the drive is exterior. What I wrote about friction is not repeated here; it is in git history (commit 922ee13) if it is ever wanted. One fact is kept because it bears on the drive: for a pure g(t) drive the energy is *not* conserved either (the drive pumps energy in and out), so **the energy axis of the stored maps means "kick energy" only**, and t\* keeps its definition (first time the twin gap passes the threshold).

## 10. Drive made of several periods

### 10.1 What the linear theory says (F where derived, otherwise as marked)

Around the hanging rest the equation is M q̈ + g(t)K₀ q = 0 with M constant (small angles) and K₀ the gravity stiffness. Because **g(t) multiplies the same matrix K₀ at every instant, the same transformation diagonalises the system at all times** (F, direct): the two normal modes **decouple** into two separate Mathieu equations (this is exactly the structure Acheson used in §3.1). Consequences:

- For one cosine drive: tongues of mode i at Ω = 2ω_i/n (the hanging-state signs of §3.1), no mixed (ω₊ + ω₋) tongue at the linear level. A mixed tongue needs nonlinearity, i.e. large amplitude (I).
- For a drive g(t) = g[1 + γ₁cos Ω₁t + γ₂cos(Ω₂t + φ)] with Ω₂/Ω₁ irrational, each mode obeys a **quasi-periodic Mathieu equation**. Tongues sit on lines **p Ω₁ + q Ω₂ = 2ω_i/n** in the (Ω₁, Ω₂) plane (I, from the standard structure; Waters 2010 abstract says harmonic balance predicts these "resonance curves", with islands of stability inside instability zones and unusual arcs of instability). The width of the line (p, q) scales like γ₁^|p| γ₂^|q| (I), so the web of lines is mostly thin and bright only near low (p, q).
- Two modes means two webs, which coincide where ω₊/ω₋ is a ratio of small integers: the same coincidence idea as §2.4 (I).

Literature (honest reading list): Waters, *Nonlinear Dyn.* 60, 341 (2010), arXiv:1203.2466 (abstract read: stability charts, arcs, islands, harmonic balance, 1:1 islands by multiple scales); Sharma & Sinha, *J. Comput. Nonlinear Dyn.* 13 (2018) (snippet only: Floquet approximations for quasi-periodic systems); Wooden & Sinha, *Nonlinear Dyn.* (2007) (snippet only); Guennoun, Houssni & Belhaq, *Nonlinear Dyn.* (2002) (snippet only: weakly damped quasi-periodic Mathieu equation); Yagoubi & Aniss (2017) (snippet only: fluid layer under two incommensurate vibrations); Belardinelli, arXiv (2026) (snippet only: breakdown of quasi-periodicity and homoclinic bifurcations in a parametric oscillator with two stiffness modulations). None of these treats a *double pendulum* under two incommensurate drives that I could find (three searches, free rungs; absence is not proof).

### 10.2 Chaos under two frequencies: counting dimensions (I) and one source

A one-dimensional pendulum under two incommensurate drives is, as an autonomous system, a three-frequency Hamiltonian system (Chandre, Laskar, Benfatto & Jauslin, *Physica D* 154, 159 (2001), arXiv:nlin/0105027, abstract read: they map such systems into "quasi-periodically driven pendulums" and find the break-up threshold of invariant tori with frequency analysis and renormalisation). Our case is a two-degree-of-freedom pendulum plus two drive phases: **four frequencies in the autonomous picture** (I). Invariant tori then no longer fence the phase space (a torus of dimension below the energy surface does not separate it), so trajectories can wander between chaotic layers (Arnold diffusion, I). So the prediction (I, not tested) is: *adding a second drive frequency should enlarge the chaotic region and smooth the sharp tongue edges into diffuse boundaries*, not create new sharp fractals. The user's suspicion that combinations give richer structure fits the *web of tongues* (F in the linear theory, §10.1) more safely than a new fractal. Chirikov's overlap criterion (Escande 2018, snippet only; Chirikov 1979, cited, not read) says chaos starts when neighbouring resonances overlap: with two drives the resonance count roughly doubles, so overlap sets in at smaller γ (I).

### 10.3 Other wave shapes

- **Fourier content decides the first-order tongues.** A square wave contains odd harmonics with weights 1/k, a sawtooth all harmonics with weights 1/k, a pulse train all harmonics with equal weight (F, Fourier). Each harmonic k·Ω of the drive creates its own tongue set at kΩ = 2ω_i/n, so the *non-cosine drives open all subharmonic tongues in the first order* (I; compare Acheson-style Mathieu, where only the fundamental does).
- **Pulse train = the kicked double rotor** (§3.3, proposal P3). This is the cleanest case: free flight between pulses is exactly the integrable free double rotor of §2.3, and each pulse is a gravity impulse (F). It is the standard-map analogue.
- **Kapitza stabilisation with several fast frequencies** (I, from Landau & Lifshitz, *Mechanics* §30, recalled from memory, not re-read this session): the effective extra potential comes from the mean kinetic energy of the fast jiggle, ⟨½mξ̇²⟩. For incommensurate fast frequencies the cross terms average to zero, so the effects **add incoherently**: the single-pendulum criterion a²Ω² > 2gl becomes **Σ_k a_k²Ω_k² > 2gl** (the sum of squared peak pivot speeds). Caveats: every Ω_k must be much faster than the natural frequencies, and a *difference* frequency Ω₁ − Ω₂ that is slow acts like a separate slow drive (I). For the double pendulum the criterion generalises through Acheson's window (§3.1), whose own numbers (e/l between 1.653√(g/l)/ω₀ and 0.085) I would reproduce first with a CPU Floquet scan.
- Searches for "Kapitza pendulum two-frequency or non-sinusoidal" on the free rungs returned **one irrelevant thesis hit**; I have no direct source for the multi-frequency Kapitza claim, only the derivation above.

## 11. Storyboard of candidate films (nothing runs until Numa says start)

**Conventions.** Cost per frame = pixels × 1.47 × 10⁻⁴ s per kick per 100 units × (watch/100) × 1.2 for the drive term (§5.3; ±2×). 480 × 270 at 100 units = 19 s (22.9 s with drive). Beauty is my opinion, 1 to 5. "Reuse" says what stored data helps. Colour for any time-like quantity is **scale v2**, black = "never"; categorical colours (final well) need test stills shown to Numa first (standing rule). **Every 3-D scene states on screen: the vertical axis measure, unit, which way is up, and what colour means.**

**Validation frame for all drive films (F, design):** the frame with γ = 0 is *the same experiment as the stored grid17 map at μ = λ = 1* (grid17 index (8, 8), 480 × 270, 100 units, because log-spacing from ¼ to 4 over 17 points puts 1 at the centre; I). It must reproduce the stored map pixel for pixel; if not, the new code, not the physics, is wrong. This costs nothing extra: it is the first frame, and it is stored.

| # | Film | Swept parameter | The picture | Colour / 3-D (stated on screen) | GPU-h | Reuse from stored data | Beauty (O) | Beauty per GPU-h |
|---|---|---|---|---|---|---|---|---|
| F11 | **Pulsed gravity, K up** | pulse strength K (Chirikov-type) | stroboscopic phase portraits (θ₁, p₁) of the kicked double rotor: islands, chains, sea | colour = initial angle of start (identifies orbits); 2-D only | **0 (CPU, minutes)** | none needed | 5 | ∞ (best) |
| F2 | **Gravity as a zoom** | g from 0 to 4× | one stored natural-unit map, resampled by the scale law (axes × √g): the film "g slider" becomes "magnifier" | colour = scale v2 time (s); 2-D | **0 (CPU render)** | stored eye / r1 stack and the 16 g maps; can only magnify within stored resolution | 4 | ∞ |
| F1 | **Walk along the 1:3 resonance curve** | position on ω₊/ω₋ = 3 | cross-fade of stored shape maps along the curve of §2.4 | colour = scale v2; 2-D; on-screen ratio readout | **0 (CPU render)** | 285 stored maps of grid17, cross-fade as the slider does | 3 | ∞ (decided by P0) |
| F6 | **Control plane as a landscape** | camera tilt, then γ | the P1 plane (Ω/ω₋ against γ) as a height field; tongues as ridges | **height = ln t\* (t\* in s), up = longer to part**, colour = v2 of the same value; plain 2-D plot alongside | **0.15** (1024² once, 300 units) | none | 5 | **33** |
| F13 | **Mass ratio to the degenerate point** | μ from 1/4 to 1/64 at λ = 1 | the eye at ever lighter lower rod (approach to the 1:1 point of §2.4) | scale v2; 2-D | **0.21** (40 frames; extends the stored range, flagged as Numa's call) | μ ≥ 1/4 end is stored | 3 | ≈ 14 |
| F12 | **Kapitza island opens and shuts** | drive amplitude e/l from 0 to 0.12 | release-angle sheet near "both rods up": region held up by the vibration, inside Acheson's window | colour = time to fall (s), scale v2, black = never fell; 2-D | **0.39** (40 frames, 256², 300 units, drive) | none | 5 | ≈ 13 |
| F8 | **Two drives: the web** | second amplitude γ₂ from 0 to γ₁ | the (Ω₁, Ω₂) plane coloured by twin parting time; a web of tongue lines grows, combination lines appear | scale v2; 2-D (or height as in F6) | **0.58** (60 frames, 256², 300 units, drive) | none | 5 | ≈ 9 |
| F7 | **Drive phase** | relative phase φ of a second drive (rational frequency ratio, e.g. 2:1) | the eye sheet at fixed γ; phase moves the picture | scale v2; 2-D | **0.38** (60 frames, 480 × 270, 100 units) | γ = 0 frame stored | 3 | ≈ 8 |
| F4 | **Drive amplitude up** | γ from 0 to 0.8 at a tongue centre | the eye sheet under growing drive | scale v2; 2-D | **0.57** (90 frames, 480 × 270, 100 units) | γ = 0 frame stored | 4 | ≈ 7 |
| F5 | **Drive frequency sweep** | Ω/ω₋ from 0.2 to 3.5 at fixed γ | the eye sheet while the tongue passes by | scale v2; 2-D | **0.57** (same) | γ = 0 frame stored | 4 | ≈ 7 |

*The ranking, recommended set and totals of this section are superseded by §11.1 and §12 below (friction removed, reuse accounted).*

## 11.1 What the stored data can and cannot do (the answer to "infer, or compute from scratch?")

**Plain answer (F for the exact items, I for the rest): the undriven maps cannot be turned into driven maps.** A stored map is the twin-parting time t\* of kicks from rest at θ = (0, 0) under constant g. A drive changes the equation of motion from t = 0 on, by a term of size γ at once, and t\* is exponentially sensitive to such changes (that sensitivity is what the maps show). There is no perturbation shortcut from "undriven t\*" to "driven t\*". So **every driven pixel is computed fresh.** What the stored data *does* give, exactly or nearly:

| Reuse | Status | Used by | What it saves |
|---|---|---|---|
| **Scaling in g, m₁, l₁** (§2.1): the drive g(t) = g[1 + γ cos Ωt] is also scale-free: in natural units only μ, λ, ε, γ and Ω̃ = Ω√(B/U₂) remain. | F (exact; same proof, drive multiplies g) | all drive films | one driven map covers *every* g, m₁, l₁; no "per-gravity" frames ever needed |
| **Reflection symmetry** (θ, p) → (−θ, −p): V is even in each angle, and a pure g(t) drive keeps it. The kick sheet (p₁, p₂) → (−p₁, −p₂) gives mirror trajectories with the same t\*. | F for the symmetry; **I** that the stored sheets are centred on (0, 0) (the v4 eye is: "centre (0,0)", `store_all.py`; grid17 framing not re-checked) | sheet films F4, F5, F7 | half the pixels (×0.5) |
| Same symmetry for the Kapitza sheet near (π, π): V = +U cos δ is even in the deviation δ, release at rest | F | F12 | ×0.5 |
| **The γ = 0 frame** is the stored grid17 centre map | F (design) | all sheet films | one frame, and a free correctness test of the new code |
| **Shape interpolation** between 285 stored (μ, λ) maps | F, undriven only | F1 only | whole film (it is the slider) |
| **Energy / angle windows** (which kicks are regular, where the eye lies) | I (read off stored maps) | choosing the sheet | no GPU; avoids wasted frames |
| **Linear Floquet scan** of the tongues (CPU, seconds): where the drive can matter at all | I (§3.1, §10.1) | choosing Ω, γ ranges | avoids scanning dead ranges; I do **not** claim a saving factor, because restricting to tongues hides structure outside them |
| **Stored end states** of unparted kicks (pendulum + twin, 8 float64, grid17 in R2) | F (exists, 2.2 GB) | optional variant F4b | skips the first 100 units of a *different* experiment: "drive switched on after 100 undriven units"; only the regular kicks have stored states, so only they can be shown |

**Honest limits.** (1) Nothing above predicts a driven t\*; the saving is in *how many* driven pixels are needed, never in *how they are obtained*. (2) F6, F8 (control planes) use new axes (Ω, γ), so none of the stored sheets enters except the γ = 0 reference. (3) The ×0.5 symmetry saving holds only if the sheet is centred at the origin; if a sheet is cut off-centre, the mirror half may lie outside it. (4) F4b changes the question, so it is offered as a variant, not as a cheaper F4.

### 11.2 Per remaining film: what is reused, what is fresh, and the GPU hours

"Without reuse" = compute every frame from scratch at the same resolution (§5.3 model, ×1.2 with a drive, ±2×). "With reuse" = after the items of the table above. **Drive** = exterior driving force (the main interest).

| # | Film | Drive? | Reuses from stored data | Must be computed fresh, and why | GPU-h without reuse | GPU-h with reuse |
|---|---|---|---|---|---|---|
| F11 | Pulsed gravity, K up (kicked double rotor, stroboscopic portraits) | **yes**, pulse train, conservative | nothing needed | everything, on CPU: new map, new physics | 0 (CPU) | 0 (CPU) |
| F6 | Control plane Ω × γ as a landscape (height = ln t\*) | **yes**, one cosine | γ = 0 line = single undriven kick (check); Floquet scan to set ranges; scaling (all g at once) | all 1.05 M pairs: the plane is new, no stored sheet has these axes | 0.15 | **0.15** |
| F12 | Kapitza island opens and shuts (e/l 0 → 0.12) | **yes**, one cosine, fast | reflection symmetry of the sheet (×0.5); Floquet window of Acheson | all drive frames: a new region near (π, π), not in grid17 | 0.39 | **0.20** |
| F8 | Two drives: the web in (Ω₁, Ω₂) | **yes**, two incommensurate periods | scaling; Floquet scan of the line positions pΩ₁ + qΩ₂ = 2ω/n | everything: quasi-periodic drive, new axes | 0.58 | **0.58** |
| F7 | Drive phase φ of a second drive (rational ratio, e.g. 2:1) | **yes**, two periods | γ = 0 frame; sheet symmetry (×0.5); scaling | all driven frames: phase changes the trajectory from t = 0 | 0.38 | **0.19** |
| F4 | Drive amplitude up (γ 0 → 0.8) on the eye sheet | **yes**, one cosine | γ = 0 frame (= grid17 centre map); sheet symmetry (×0.5); scaling | all γ > 0 frames | 0.57 | **0.29** |
| F5 | Drive frequency sweep (Ω/ω₋ 0.2 → 3.5) on the eye sheet | **yes**, one cosine | same as F4 | all frames: every Ω is a new dynamics | 0.57 | **0.29** |
| F4b | Like F4, drive switched on at t = 100 | **yes** | stored end states (first 100 units skipped), regular kicks only | the driven continuation, ≥ 100 units | 0.57 + 0.57 for the extra undriven 100 units if started fresh | **≈ 0.29** (if symmetry also applies; only the regular fraction is shown) |
| F2 | Gravity as a zoom (g 0 → 4×) | no (static g) | scaling (exact), stored eye / r1 stack and the 16 g maps | nothing, except finer pixels than stored | 0.32 (60 frames × 19 s if each g were recomputed) | **0** (CPU render) |
| F1 | Walk along the ω₊/ω₋ = 3 curve | no | 285 stored maps, cross-fade as the slider does | nothing (the curve is off the grid; blend factor ≈ 1.13) | 0.32 (60 frames from scratch) | **0** (CPU render) |
| F13 | Mass ratio μ: ¼ → 1/64 at λ = 1 | no (a line extension, Numa's call, standing rule of 10 Dec) | the μ = ¼ end is stored | μ < ¼ is outside grid17 | 0.21 | **≈ 0.20** |

### 11.3 Re-ranked, friction removed (beauty is O; beauty per GPU-hour uses the "with reuse" column)

| Rank | Film | Drive? | GPU-h (with reuse) | Beauty | Beauty per GPU-h |
|---|---|---|---|---|---|
| 1 | F11 Pulsed gravity K up | yes | 0 (CPU) | 5 | ∞ |
| 2 | F2 Gravity as a zoom | no | 0 (CPU) | 4 | ∞ |
| 3 | F1 Walk along the 1:3 curve | no | 0 (CPU), only if P0 shows a line-up | 3 | ∞ |
| 4 | **F6 Control plane landscape** | yes | 0.15 | 5 | **33** |
| 5 | **F12 Kapitza island** | yes | 0.20 | 5 | **25** |
| 6 | F7 Drive phase | yes | 0.19 | 3 | 16 |
| 7 | F4 / F5 Amplitude / frequency sweep on the eye | yes | 0.29 each | 4 | 14 |
| 8 | F13 Mass ratio to 1/64 | no (flagged) | 0.20 | 3 | 15 |
| 9 | F8 Two drives: the web | yes | 0.58 | 5 | 9 |

**Beauty-per-hour is not the same as interest (O):** the user's main interest is the exterior drive with one and several periods. Among the drive films, the ones that speak most directly to *several periods* are **F8** (the web of tongue lines, the only film where two incommensurate frequencies are the subject) and **F11** (the extreme multi-period drive, a pulse train). F8 ranks last on beauty per hour only because it needs 0.58 h for 60 frames at 256²; its cost falls roughly as the square of the pixel count (128² frames ≈ 0.15 h, I), which I would test first.

**Recommended drive set (O):** F11 (free) + F6 + F12 + F8 (at 128² first) = 0.15 + 0.20 + 0.15 to 0.58 ≈ **0.5–0.9 GPU-h with reuse** (≈ 0.7–1.1 without). Add F2 (free) as the "g is a zoom" companion.
**Strongest case against (O):** the symmetry saving (×0.5 on F12, F7, F4, F5) rests on the stored framing being centred; if it is not, the sum rises to the "without reuse" column. And F6, F8, F12 each need a drive code path that the repository does not yet have; the γ = 0 frame must reproduce grid17 before any full run, and a 1,000-kick CPU smoke test first (a computation: needs Numa's yes).

## 12. Updated cost table (friction removed; replaces the totals of §5.4)

| Group | Contents | GPU-h without reuse | GPU-h with reuse |
|---|---|---|---|
| Free (CPU) | P0, P4, F11, F2, F1 | 0 (F2 and F1 would be 0.64 if recomputed) | 0 |
| Drive films, recommended | F6, F12, F8 (at 256²) | 1.12 | **0.93** |
| Drive films, optional | F7, F4, F5 (F4b is a variant of F4) | 1.52 | 0.77 |
| Non-drive extension | F13 | 0.21 | 0.20 |
| P1b (resonance-curve control planes, optional) | three more planes | 0.4 | 0.4 |
| **Sum, everything left in the plan** | | **≈ 3.3 GPU-h (×2: 6.5)** | **≈ 2.3 GPU-h (×2: 4.6)** |
| **Sum, recommended (F11, F2, F6, F12, F8)** | | ≈ 1.1 | **≈ 0.9** (0.5 with F8 at 128²) |

Weekly quota 30 h; last week used 28.0 h. Part A's total of §5.4 (≈ 0.8 h) is contained in these numbers; friction (≈ 0.3 h) is gone.

**Sources added in Part B** (free rungs, no Firecrawl): arXiv:1403.4996 (abstract read, used for the Part B literature list only), arXiv:nlin/0105027, arXiv:1203.2466 (abstract pages read); snippets listed in §10.1; Landau & Lifshitz, *Mechanics* §30 (recalled, not re-read). Publisher pages stayed unread (paywalls, bot blocks); a paid route would need Numa's yes.
