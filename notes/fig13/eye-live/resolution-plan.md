# Finer eye: routes to 1024 and 1536 per side (plan, 9 Dec 2026; nothing run)

Ask (Numa 09:30 Berlin, via coordinator): 512 x 512 is too coarse; compute only the missing starting points, 1024 then 1536, reuse what
is done, same integrator (RK4 at 0.417 ms, energy projection, float64), full state saved, files in R2, fastest route.

## Facts
- Grid points in the disc to 600 J: 512 -> 205,892; 1024 -> 823,592; 1536 -> 1,853,028 (counted with the engine's grid formula).
- 512 centres sit inside the 1536 grid (pixel (i, j) = 1536 pixel (3i+1, 3j+1)): 1536 needs 1,647,136 new points and reuses all 205,892.
  512 centres are NOT 1024 centres (0 of 512 coincide): 1024 reuses nothing.
- Measured in the container (4 vCPU Xeon 2.1 GHz, dp_kernel.c, OpenMP): 0.220 s of pendulum time per s with 171,558 active points
  = 9.06e7 point-steps/s (one point = pendulum + twin).
- GitHub-hosted standard runners on a public repository (this one is public): ubuntu-latest = 4 vCPU, 16 GB, free and unlimited minutes;
  20 concurrent jobs on the Free plan (40 Pro); 6 h per job; matrix up to 256 jobs (docs.github.com/en/actions/reference/runners/github-hosted-runners,
  docs.github.com/en/actions/reference/limits, read 9 Dec 2026). R2 secrets already work in this repository's workflows.
- Kaggle 2 x T4 float64, measured in eyetime1: 1,907,247 points to 2000 s in 5.37 h, at most 2.0e8 point-steps/s at the old step (0.833 ms,
  no projection). Weekly GPU quota 30 h.
- The "4 browsers" of the combined film were 4 headless Chromium renderers drawing frames on the same 4 cores: no extra compute. WebGPU has no
  float64.

## Work (point-steps; 85 % of points still together on average to 2000 s, 83 % after)
| Job | to 2000 s | to 7200 s |
| --- | --- | --- |
| 1536, new points only | 6.7e12 | 2.4e13 |
| 1024, all new | 3.4e12 | 1.2e13 |
| 512, rest of the run 2100 -> 7200 s | | 2.1e12 |

## Routes (wall clock, from the container's measured speed; the runner speed is the main unknown)
| Route | 1536 to 2000 s | 1536 to 7200 s | Cost | Where it fails |
| --- | --- | --- | --- | --- |
| GitHub Actions, 40 shards, 20 at a time | ~1.0 h | ~3.7 h | free (public repo) | runner speed unknown (+-50 %); 6 h per job (40 shards keep each <= 2 h); concurrency 20 if Free plan; heavy use may be flagged |
| Kaggle 2 x T4 float64 | ~12 h | ~44 h (over the 30 h/week quota) | GPU quota | T4 float64 is 1/32 speed; 12 h sessions |
| Kaggle CPU sessions | slower than the container (kaggle1 measured) | days | none | 12 h sessions, slow CPU |
| Container | 21 h | 73 h | none | shut down when the thread is idle |
| Browsers | no gain | | | same cores; no float64 on WebGPU |

Pick: GitHub Actions matrix. First a 1-job benchmark (about 5 min) to measure a runner, and a 512-sample agreement check against the
stored 512 run (same as the 2000 s audit). Then 1536 directly (skip 1024: it reuses nothing and 1536 contains the 512 run). The 512 rest
to 7200 s fits in about 20 min on the same matrix.

Shard design: shard s of S takes points s, s+S, s+2S, ... (mixed energies, equal work); each job runs engine.py on its shard, writes its
checkpoints every 500 s and its last state to R2 (keys .../v2-1536/shard-<s>/...), and a merge job builds full-grid checkpoints, stream and
pictures. Flags pinned (-O3 -march=x86-64-v3, no -ffast-math to be decided by the agreement check) so every runner computes the same bits.
