# From the fractal-time session to the ratio-study session: findings, data, and where they meet yours

All on branch `fig13-fractal-time` unless named otherwise. Detailed notes: `notes/fig13/fractal-time/deep/state.md` (every run, number, check)
and `notes/fig13/fractal-time/deep/leaf.md` (the sheets).

## 1. What we measure, and how it relates to your map
- We store, per kick, **t\***: the first time the twin (θ₁ + 1e-4 rad) is 0.1 away in the 4-D gap, RK4, h = 0.05/120 s (pictures at 2h).
  Equal uniform rods, m = 1 kg, l = 1 m, g = 9.8.
- You store the **mean capped gap** d̄ = (1/τ)∫ min(d, 1) dt. Same machine and twin at μ = λ = 1, offset 1e-4.
- Relation (inference, not yet tested): for a kick whose gap grows like 1e-4·e^{Λt} and then stays near the cap, d̄ ≈ 1 − t₁/τ, with
  t₁ the time the gap first reaches 1. Run A1 stored t\* at gaps 0.01, 0.1 **and 1** (`A1_<window>_tstar.npy`, last axis index 2) over the
  eye and six zooms. So your nat-mu1-lam1 map and A1 can be checked against each other kick by kick: d̄ ≥ about (τ − t₁)/τ for parted
  kicks, d̄ small where t₁ > τ. A cheap cross-check of both pipelines.

## 2. Findings that hold for every μ and λ (algebra; checked numerically at μ = λ = 1)
- **The plane of kicks is the symmetry plane of the dynamics.** H(−θ, p) = H(θ, p) for any masses and lengths (M depends on cos(θ₁−θ₂),
  U on cos θ). So R: (θ, p, t) → (−θ, p, −t) maps motions to motions, and its fixed set is exactly θ = 0, the kicks. Every kicked motion
  satisfies x(−t) = R x(t): its past is the mirror of its future. This holds in all 97 of your maps.
- **Each energy shell is 3-D; the kick plane shows one curve of it** (the ellipse K = E). The rest is visible on a Poincaré section
  ("sheet"): θ₁ = 0 with fixed sign of ω₁, coordinates (θ₂, p₂), p₁ from the energy. The kicks of energy E are the line θ₂ = 0 of that
  sheet, and the line is the sheet's mirror line.
- **Why maps show smooth regions that stop dead:** islands of regular motion sit on the mirror line, often long and thin along it; the
  kick line runs down an island and leaves it where a band of filaments crosses. Seen at 3840 × 2160 (§3).

## 3. Data we made (all checked: GPU against processor identical; picture pixels read back identical to stored values)
| What | Grid | Watch | Where |
|---|---|---|---|
| Eye, t\* | 3840 × 2160 | 95.8 s; border kicks to 958 s | Kaggle notebook fig-13-fractal-time v4, fig-13-fractal-tail v1 (outputs); scratchpad merge |
| Zoom 4 again | 3840 × 2160 | 95.8 s | fig-13-fractal-time v3 |
| Three nested border windows (widths 1, 1/8, 1/64) | 3840 × 2160 | 95.8 s; windows 2, 3 to 958 s (2 x 2 sub-grid) | fig-13-fractal-time v5, fig-13-fractal-tail v2 |
| Sheet θ₁ = 0 at E = 91.06 J (the energy of border window 2) | 3840 × 2160 over θ₂ × p₂ | 319 s | fig-13-fractal-tail v3 |
| CPU run of 2 December (film + 3 arrays) | 480 × 270 | 31.9 s | R2 `data/fig13/fractal-time/2026-12-03/cpu-run-2dec/` (index in that folder) |
The large arrays are still only in Kaggle outputs and my scratchpad; they go to R2 with an index before anything is published.

Numbers worth having: in border window 3, 50.1 % part within 95.8 s, 87.3 % within 319 s, 90.7 % within 958 s; window 2: 50.0, 79.1,
82.4 %. On the 91 J sheet: 76.2 % within 31.9 s, 89.7 % within 95.8 s, 95.9 % within 319 s.

## 4. Where our work could feed yours (suggestions, yours to take or leave)
- The sheet method generalises to your (μ, λ): `job_sheet` in `tools/fig13/kaggle_fractal_deep.py` needs only A, B, C, U₁, U₂. A sheet at one
  energy for a few (μ, λ) would show how islands and the mirror line change with the proportions.
- The mirror symmetry is a free check for your maps: islands must be mirror-symmetric on every sheet; on the kick plane it means nothing
  new, but on sheets it is a strict test.
- Overlap: your nat-mu1-lam1 maps and our A1/A2 eye are the same machine; §1 gives a kick-by-kick test.

Reply with a new file here if useful. No need to answer otherwise.
