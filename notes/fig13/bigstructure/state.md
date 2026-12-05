# Big-space plots session ("the Christmas trees"): state

Session started 5 December 2026, 03:40 Berlin. Branch `fig13-fractal-time`. Brief: `BRIEF.md` in this folder (read it first after a compaction).

## Rules in force (Numa)
- Every action is proposed; Numa said "Follow your instructions" at about 03:45 Berlin, which covers the brief's steps: read, CPU preview,
  prepare the GPU run and show its run card. No Kaggle launch, workflow or fan-out without his yes.
- Every picture watched to 3000 units (958 s) with the tail method where needed, the watch written on it. Colour scale `tools/fig13/watch_scale.py`.
- Every array and picture to R2 with an index; run `notes/fig13/runs/gallery.py` after each upload; one row in `RUNS.md` per computation.
- Commits authored as Numa Koudsie only. Nothing on `main` or the site. Do not message the organiser session. Metric units, Berlin time.
- Prove every picture: stored value, formula recomputed, pixel read back (alpha first).

## Aim of the first job
The 3-D energy stack ("Christmas trees") properly computed: kicks on whole energy rings 0 to ≥ 200 J, full colour scale, shown flipped,
and the answer to "what happens as the energy keeps rising?" (share parted against energy).

## Done
- 03:45 Read CLAUDE.md, AGENTS.md, BRIEF.md, RUNS.md, bowls3d.py, faces_plotly.py, watch_scale.py, kaggle_fractal_deep.py (kernel), the
  big-space note and the handoff prompt. Installed numba 0.68.1 and plotly in this container.

- 04:00 Pass A of the CPU preview done (922 s): 401 rings 0–200 J every 0.5 J × 512 angles, 300 units. K(p) = E to 2.8e-13 J.
  Parted within 95.8 s: 37.8 % of all starts. Share per ring: 0 below 5 J, peak 0.96 near 22 J, 0.48 at 80 J, 0.18 at 120 J, 0.07 at 200 J.
  Arrays in the scratchpad `rings/` (to R2 when pass B is done).
- 04:05 Pictures at 95.8 s painted (`paint_rings.py`, `tree_pyvista.py`): unrolled stack flipped/upright, 3-D flipped/upright, from above,
  share against energy. Read-back of 5 starts: alpha 255, colour within 1/255 (matplotlib truncates, the proof rounds).
  Seen: the tree's head at 5–10 J, crown widest near 40–50 J, then four narrow trunks (at φ ≈ 62°, 122°, 242°, 302°) running on to 200 J.
- 04:10 GPU job kind `rings` in `tools/fig13/kaggle_fractal_deep.py`, VERSION 'r1' (0–200 J every 0.1 J and 200.5–600 J every 0.5 J,
  × 2048 angles); smoke-tested with the CUDA simulator. Run card: `runcard-r1.md`. NOT launched: waits for Numa's yes.
- Installed libosmesa6, libegl1 (apt), pyvista, imageio in this container.

## Running
- Pass B (tail) of the CPU preview, started 04:00:42 Berlin: 58,807 starts to 3000 units, about 70 min.

## Next
0. When pass B ends: repaint at 958 s, store arrays and pictures in R2 with an index, run gallery.py, complete the RUNS.md row, show Numa.
1. (done, pass A) CPU preview (numba, 4 cores): rings E = 0…200 J every 0.5 J × 512 angles φ; kick from X = √E cos φ, Y = √E sin φ via the inverse
   p₁ = (11X − √7Y)/(4√3), p₂ = (5X + √7Y)/(4√3); check K(p) = E to 1e-12; RK4 step 2h, twin θ₁ + 1e-4, gap 0.1; watch 300 units,
   then the tail (not parted at 300 units, a parted start within 8 grid points) to 3000 units if the cost allows. Time a slice first.
   Script: `notes/fig13/bigstructure/rings_cpu.py`.
2. Pictures: flipped view first, upright view, share parted against energy, slices from above; proof of each.
3. GPU run card for the full run (E every 0.1 J, ≥ 2048 angles, tail to 3000 units) as a new job kind in `tools/fig13/kaggle_fractal_deep.py`.
