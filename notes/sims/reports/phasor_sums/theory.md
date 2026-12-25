# Fig. 7 Phasor sums: theory notes for the lecture note (25 December 2026)

Facts from producing the data. Numbers are computations (closed form), not measurements.

## Model and assumptions
N arms joined tip to tail; arm k has fixed length A_k, turns at constant rate ω_k from angle φ_k. No masses or forces: the
motion is prescribed, so this is kinematics. Flat plane; lengths are scale-free.

## Where each term comes from
- θ_k(t) = ω_k t + φ_k: integral of a constant angular rate, φ_k the angle at t = 0.
- Arm vector A_k (cos θ_k, sin θ_k) = Re and Im of A_k e^{iθ_k}. Tip to tail is vector addition: z = Σ A_k e^{iθ_k}.
- ż = Σ iω_k A_k e^{iθ_k}: each arm's tip velocity is perpendicular to the arm, of size |ω_k| A_k.

## Steps that need care
- T = 2π/g with g = gcd of the ω_k (taken on the integers 100 ω_k) is a common repeat time of the arms, not necessarily the
  pen's shortest period: arms of equal ω can cancel.
- Symmetry: z(t + 2π/M) = e^{i ω_1 2π/M} z(t) with M = gcd of the differences; fold q = M / gcd(ω_1, M).
- ⟨|z|²⟩ = Σ A_k² needs all ω_k different: the cross terms average to zero only if ω_j ≠ ω_k.
- A numerical average over one period must count the end point once.
- cos and sin depend only on θ modulo one turn, which is why one table serves every arm and every time.

## Limiting cases
One arm: circle of radius A. Two equal arms: z = 2A cos(Δω t/2 + Δφ/2) e^{i(ω̄t + φ̄)} (rose if opposite senses, beats if
close rates). Equal ω: one arm, a circle. Irrational rate ratio: never closes (not reachable with the 0.01 slider step).

## Verified numbers
Reproduce: `python3 tools/sims/phasor_sums.py out` (prints them; also in the header of `presets.bin`).

| preset | g (rad/s) | T (s) | q | Σ A² | mean \|z\| | largest \|z\| |
|---|---|---|---|---|---|---|
| 3-petal rose | 2 | 3.1416 | 3 | 2.0000 | 1.2732 (= 4/π) | 2.0000 |
| Beating pair | 1 | 6.2832 | 1 | 2.4200 | 1.4006 (= 4.4/π) | 2.2000 |
| Trefoil | 1 | 6.2832 | 3 | 1.2500 | 1.0635 | 1.5000 |
| Star | 1 | 6.2832 | 5 | 1.2824 | 1.0287 | 1.6800 |
| Flower | 1 | 6.2832 | 1 | 1.7949 | 1.2245 | 2.3222 |

4/π: for a two-equal-arm rose of unit arms, mean |z| = 2 ⟨|cos|⟩ = 4/π, while √⟨|z|²⟩ = √2: the mean and the
root-mean-square radius are different numbers.

## Stored format and its error
float32 table at 65 536 angles: stored entry off by at most 3.0 × 10⁻⁸; a blended read by at most 3.1 × 10⁻⁸ per unit of arm
length (the blend itself would give (2π/65536)²/8 = 1.1 × 10⁻⁹). Preset points off by at most 1.2 × 10⁻⁷.

## Present lecture note against the data
Checked: periods (π s for the 3-petal rose, 2π s for the others), star five-fold, rose three-fold, |z| = 2.197 at t = 0 for
the Beating pair, trefoil radius 0.5 to 1.5, beat burst 1 + 0.9 d_burst. No disagreement found. Not every sentence or
figure of the note was checked.
Outside the note: Auto Dance plays no sound as served (see study.md), so the note's section 8.1 describes something a
visitor cannot try.
