# Run card r1: the energy stack of kicks on Kaggle's GPUs (Numa said yes about 05:00 Berlin; launched 05:02:43 as fig-13-fractal-time v7)

Written 5 December 2026, about 04:10 Berlin. Nothing is launched without Numa's yes.

## What runs
- Script: `tools/fig13/kaggle_fractal_deep.py`, VERSION = 'r1' (new job kind `rings`; smoke-tested with the CUDA simulator: the merged
  tail gives t* identical to one long run on every start, and no tail start parts inside the first watch).
- Notebook: a new version of `numakoudsie/fig-13-fractal-time` or `fig-13-fractal-tail`, whichever slot the λ/μ sweeps free first
  (both busy until about 06:15 Berlin). Two T4 GPUs.
- Jobs, in order:
  1. `check`: GPU against processor on 1,024 kicks (as in every earlier run).
  2. `rings200`: rings E = 0 … 200 J every 0.1 J (2,001 rings) × 2,048 spin/fold angles = 4,098,048 starts.
  3. `rings600`: rings E = 200.5 … 600 J every 0.5 J (800 rings) × 2,048 angles = 1,638,400 starts. Answers "what if the energy keeps rising".
- Each rings job: pass A, every start to 300 units (95.8 s); pass B, the starts not parted with a parted start within 8 grid points,
  from the start again, to 3000 units (958 s). Thresholds 0.01 and 0.1, step 2h = 0.8333 ms, float64, twin θ₁ + 1e-4 rad.
- Kicks: X = √E cos φ, Y = √E sin φ; p₁ = (11X − √7Y)/(4√3), p₂ = (5X + √7Y)/(4√3); the job stops if K(p) differs from E by more than 1e-12 (relative).

## Time (fact: measured speeds; inference: the shares, taken from the CPU preview)
- Speed: 5.2e8 pendulum steps a second on two T4 (runs v3–t2, RUNS.md).
- rings200 pass A: worst case 4.10e6 × 2 × 115,000 steps / 5.2e8 = 30 min; the preview did 68 % of its worst case, so about 21 min.
- rings200 pass B: the preview's tail was 28.6 % of all starts; at that share 1.17e6 × 2 × 1.15e6 steps / 5.2e8 = 86 min worst.
- rings600: pass A worst 12 min; tail unknown (the preview at 200 J: 120 tail starts of 512 per ring, 23 %), worst about 25 min.
- Total: about 1.5 to 2.6 hours of GPU time. The script's budget is 3 h: a job that could not finish within it is skipped, not cut.
- GPU quota: 108,000 s a week (reset 5 December 01:00 Berlin, from `fractal-time/deep/state.md`). The sweeps use at most 2 × 4 h;
  this run at most about 2.6 h. To be read from Kaggle before the launch, not assumed.

## Output (about 0.2 GB)
- `F_R1_rings200_A_tsteps.npy` (2001, 2048, 2) int32, `_A_gapmax.npy`, `_B_index.npy`, `_B_tsteps.npy`, `_tstar_s.npy` (2001, 2048) float32 merged,
  `_E.npy`, `_phi.npy`, `_A.json`, `_B.json`; the same for `rings600`. All go to R2 under `data/fig13/fractal-time/runs/kaggle/r1/` with an index.

## Checks after the run
- The GPU against the processor (check job); the merged t* against the CPU preview on the shared rings (every 5th ring of rings200 is a
  preview ring; the preview used every 4th angle of 2048).
- `tail_parted_within_pass_A_watch` must be 0.
- The pictures: stored value, colour recomputed, pixel read back (alpha first).

## Risks
- The tail is larger than the preview suggests: then pass B of rings600 is skipped by the budget rule; rings200 still finishes.
- Kaggle queues the run without a GPU (seen on 3 December): it then uses no quota; cancel on kaggle.com.
