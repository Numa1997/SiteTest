# Fig. 4: facts for the lecture note (25 December 2026)

Every number below is a computation, not a measurement.

## Model and assumptions
A row of particles labelled by rest position X, 640 px long, driven as ξ = A sin(kX − ωt), k = 2π/λ, ω = 2πf. Small linear
waves, no damping, no dispersion, no ends, the same speed for both rows. The page prescribes the motion; it does not
integrate a wave equation. Every λ and f pair is allowed, which in a real medium means a different medium (v = fλ).

## Origin of each term
- kX: the particle at X repeats the source after the delay X/v; ω·X/v = kX.
- v = ω/k = fλ: follow a fixed phase, d(kX − ωt) = 0.
- A_L = min(A, 0.8/k): not physics of the medium but a choice of the page. Spacing is 1 + ∂s/∂X = 1 + A_L k cos φ;
  at A_L k = 1 neighbours touch. 0.8 leaves 20 % of the rest spacing.
- ρ/ρ₀ = 1/(1 + ∂s/∂X): the same particles sit in a length changed from dX to dX + ds (mass conservation, no linearisation).
- atan(Ak): the slope ∂ξ/∂X = Ak cos φ is largest where the string crosses its rest line.
- sin(kX − ωt) = sin kX cos ωt − cos kX sin ωt: why the data is a pair of tables in (λ, X) and a phase.

## Steps that need care
- Write s, with amplitude A_L, for the lower row. ξ (amplitude A) and s differ whenever the cap acts.
- The compression is at φ = π, where s = 0 and the particle moves forward fastest; X_compression − X_crest = λ/4.
- The linear density 1 − A_L k cos φ is poor at the default sliders (1.74 against 3.88).

## Limiting cases
- A_L k → 0: ρ/ρ₀ → 1 − ∂s/∂X (difference of order (A_L k)², 1.0·10⁻⁸ at A_L k = 10⁻⁴).
- A_L k = 0.8 (cap): densest 5, thinnest 0.556.
- λ → ∞: k → 0, all particles move together. X = 0: the source itself, ξ = −A sin ωt.

## Verified numbers (A = 26 px, f = 0.5 Hz, λ = 220 px, N = 26)
k = 0.028560 rad/px; v = 110 px/s; Aω = 81.68 px/s; A_L k = 0.7426 (cap 28.01 px, not acting); ρ_max/ρ₀ = 3.884;
ρ_min/ρ₀ = 0.5739; steepest angle 36.60°; gaps between neighbours at ωt = 0 from 7.01 to 44.15 px (rest 25.6);
the denser half of the particles fills 26.4 % of the length. A chain of masses 25.6 px apart would be 2.21 % slower.
At λ = 100, A = 29, N = 40 the closest pair comes to 3.86 px (rest 16.4).
Reproduce: `python3 -c` with `tables()` of `tools/sims/transverse_longitudinal.py`; A_L = min(A, cap), ρ = 1/(1 ∓ A_L k).

## Where the present note disagrees with the page's data
- Section 8, equation (17): x_lower = 22 + s(X + ξ). The page draws 22 + s(X + s_L), with the capped A_L.
- Section 2 writes x = X + ξ for the longitudinal row, and the box of Section 3 says every particle swings with
  amplitude A; in the lower row the amplitude is A_L when the cap acts.
- The letter s is used both for the screen scale (Section 8) and, in the Data panel, for the longitudinal displacement.
- Section 7 describes live evaluation of the formula; it needs rewriting when the page plays the stored data.
The other numbers of the note that were recomputed (Section 5, Exercise 5.1, Section 9) agree.
