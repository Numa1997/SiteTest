# Fig. 13: is the eye one slice of a master picture? (experiments, 4 December 2026)

Numa's question: the eye map looks like a subspace of something bigger; the ratio study's 81 maps (9 mass ratios μ × 9 length ratios λ)
hint at it. These experiments read the ratio study's stored arrays from R2 (all 81 SHA-256 checked) and integrate nothing.

- `overlay.py`: each map redrawn on e = kick energy / E_top (E_top = 2U₁ + 2U₂, both rods can stand up) and u = kick direction from the
  spin axis in units of the streak angle α (u = ±1 streak, ±2 fold). Mean, spread, likeness, pupil edge.
- `slices.py`: cuts through the 4-D stack (e, u, μ, λ), which knob matters, the calm bay, the streak direction.
- `results-2026-12-04.json`: the numbers. Pictures are in the session scratchpad (to R2 if kept).

Findings (facts from the stored maps):
1. Three walls are the same in all 81 shapes:
   - the streaks sit at u = ±1 (brightest direction above 4 E_top: 0.95 to 1.05, grid step 0.017);
   - chaos starts at the lowest energy at which a rod can stand up: K_pupil / min(2U₁, 2U₂) has median 1.05, range 0.92 to 1.32;
   - along pure spin, chaos ends at 1.16 to 1.45 E_top (median 1.23), and beyond that there is a calm bay between the streaks.
2. Inside the walls the maps do not collapse: the pairwise correlation of rescaled maps has median 0.50.
3. λ changes the picture much more than μ: maps at μ = 1/4 and 4 (same λ) correlate 0.56; maps at λ = 1/4 and 4 (same μ) correlate 0.30.
4. The morph along λ: for a short lower rod the chaos lies between the streaks (an H). For a long lower rod it lies outside them, towards
   the fold axis (a comb). Chaos at pure fold appears only for λ ≥ 1.
5. A kick mirrored about the spin axis (u → −u) is not equivalent: each map correlates with its own mirror only 0.65 (median).
