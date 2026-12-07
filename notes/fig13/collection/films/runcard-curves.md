# Run card, task C step 1: the kick map as the pendulum's shape changes along a curve (7 December 2026, waiting for Numa's yes)

## What it computes
The kick map (960 × 540 kicks, the spin/fold axes of `tools/fig13/kaggle_sweep.py`), one map per frame, 48 frames per curve, for a lower rod
of mass ratio μ = m₂/m₁ and length ratio λ = l₂/l₁ that change together along one parameter s from 1/4 to 4 (log-spaced):
- **Curve A, `cdiag48`:** μ = λ = s. The lower rod grows longer and heavier together (at s = 4: four times as long and as heavy).
- **Curve B, `canti48`:** μ = s, λ = 1/s. A short heavy lower rod turns into a long light one; its moment of inertia m₂l₂² changes as s⁻¹.
Both pass through μ = λ = 1, the pendulum of every film so far. Same physics, step, twin and threshold as the sweeps lam48 and mu48.
Code: the two entries `cdiag48`, `canti48` in `tools/fig13/kaggle_sweep.py` (nothing else changed).

## Watch, said honestly
100 units = 31.9 s, as lam48 and mu48. So the colours stop at orange: a kick black in these maps did not part within 31.9 s, and
nothing is claimed beyond that. Every frame says "watched 31.9 s". A watch of 300 units (95.8 s) would cost about 3 times as much.

## Cost (from measured numbers, not guessed)
- Measured: lam48 took 5,457 s on two T4 for 96 maps of the same pixel count (48 kick + 48 angle), so about 57 s per map at 100 units.
- Kick maps only: 48 × 57 s ≈ 2,700 s = 45 min per curve. Both curves: about 1.5 h of the GPU quota. (The time per map changes with
  the shape, because a map where most kicks part early finishes sooner; lam48's maps parted 10-23 %.)
- Quota (read 7 Dec, 22:1x Berlin): 60,320 s of 108,000 s used; 47,680 s = 13.2 h left until 12 Dec 01:00 Berlin, minus whatever the
  uncancelled wall run still uses.
- Afterwards, on Kaggle CPU (no GPU quota): store in R2, paint with read-back, the smooth film with `sweep_film.py` (extended to show μ and λ
  on its number line).

## Step 2 (later, its own card): the interactive (μ, λ) database
17 × 17 = 289 maps at 480 × 270 (a quarter of the pixels): about 15 s each at 100 units, about 1.2 h of GPU. A page with two sliders
shows the stored map nearest to the chosen (μ, λ); a blend of the four nearest would not be a computed map, and the page would say so.

## Options
1. Curve A only (45 min). 2. Curves A and B (1.5 h). 3. Nothing now.
