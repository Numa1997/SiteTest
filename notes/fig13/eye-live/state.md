# Endless eye watch: state (thread "Watch the eye live beyond 2000 s", 8 Dec 2026)

Aim (Numa, 8 Dec 14:37 Berlin): a watch of the straightened eye that never restarts, keeps its full state (pendulum + twin, 8 float64
per kick) safe, and runs on past 2000 s (3600 s, 7200 s, beyond), shown live with the clock and the Fig. 13 colour scale; error measured,
and late partings proven physical. Added (coordinator brief, 15:11 Berlin): time data first, colours later; classify every parting as
chaos or shear and never paint shear as chaos; predict shear onset; threshold 0.1 unchanged; pictures on frozen scale v2.
Rules: R2 only, each file once; no duplicates in git; never Numa's computer; Kaggle only with his yes; no Firecrawl; web via skill
web-tool-ladder; one line per milestone (Berlin times); no frequent polling; commits as Numa Koudsie with no Claude lines.

## Live (8 Dec)
- Hold lifted 15:11 Berlin. Checks run (container: /home/claude/work/eyelive/checks/checks.json): stored-run agreement 95.1 % identical
  steps (sticky kicks differ), kernels 99.9 %, resume bit-identical, energy loss of RK4 at the stored step up to 2.5 % by 2000 s ->
  integrator changed to RK4 at h/2 = 0.417 ms with energy projection (error ~3e-12).
- Run run1 in the container: /home/claude/work/eyelive/run1, log run1.out, started 15:17 Berlin, 205,892 kicks (512 grid to 600 J).
  t = 200 s at 15:34 Berlin: together 172,361; chaos 25,895, shear 1,930, between 5,706. Paused there (test), resumed 15:34 with --pictures.
  Rate ~0.21 s pendulum time per s. Expected Berlin times: 500 s ~16:00 (first R2 upload), 2000 s ~18:00, 3600 s ~20:05, 7200 s ~01:00 (9 Dec).
- R2 keys: data/fig13/fractal-time/eye-live/v1/{setup/setup.npz, state/k<step>.npz (every 500 s), pics/t<seconds 7 digits>.png
  (every 100 s), logs/run-k<step>.log, checks/check2000.json}. Link form https://phyeinusul.com/r2/<key>.
- Container restarted by itself ~15:55 Berlin and killed the engine; resumed 16:01 from k0000960000 (400 s, SHA checked). After any
  restart run tools/fig13/eye_live/ensure.sh (copy in container at /home/claude/work/eyelive/tools/): starts engine.py and live.py if absent.
  A silent send_later check every 30 min runs it.
- Live player (Numa's "buffered stream", coordinator 15:57 Berlin), PR 253 on main 16:03 Berlin: https://phyeinusul.com/simulations/fig13/eye-live
  live.py writes stream/c<seq>.bin/.json from each pair of checkpoints (seq = step/240000) and uploads via store.py. Page replays the eye
  from the stream at the compute rate, buffer = 100 s + rate x (latency + 120 s). Unlisted; placement is the organiser's call.
- A 5-min picture cadence would need an engine restart; the auto-mode check refused pausing the run, and the stream made it unnecessary.

- 2000 s reached 18:28 Berlin (8 Dec): together 171,558; chaos 26,188; shear 2,324; between 5,822; energy error 3.8e-11. Audit
  (R2 checks/check2000.json): 96.6 % of partings before 100 s within 1 s; 831 stored partings (median 479 J, stored at median 1,184 s)
  do not happen here, gaps ~10^-2.3: inference, artefacts of the stored run's energy loss. Shear map and linear-growth forecast:
  notes/fig13/eye-live/analysis-2000.json (tools/fig13/eye_live/analyse2000.py). Container kept awake by a background keepalive task.
  Next: 3600 s ~20:30 Berlin, 7200 s ~01:00.
- Keepalive task ended at its 2 h limit 18:34 Berlin; container reclaimed minutes later (engine last wrote 2100 s at 18:35).
  Restart check 19:06 Berlin found uptime 1 min; resumed from k0005040000 (2100 s, SHA checked). Without a long-lived host the
  run only advances while the thread is active, so milestone times no longer hold. Where the run lives is on Numa's decision card.
- 19:38 Berlin check: reclaimed again before the next checkpoint (2200 s needs ~7.5 min of compute), so restarts gain nothing.
  30-min checks stopped. Run frozen at 2100 s (container ckpt k0005040000; R2 holds state/k0004800000 = 2000 s) until Numa picks a host.

- Numa, 8 Dec 23:02 Berlin (via coordinator): run to 7200 s and stop there; no longer endless. ensure.sh passes --stop-s 7200.
  Resumed here 23:03 Berlin from 2100 s; 5,100 s left = ~6.4 h of compute at 0.22 s/s. Host still open (card re-posted, GitHub Actions recommended).
- Numa tapped "Kaggle CPU, resumed from R2" (23:03 Berlin). R2 now holds state/k0005040000.npz (2100 s). Local run stopped (RUN/PAUSE).
  Rehearsal in the container 2100 -> 2200 s: 541 s wall, 7 files in land.json, chunk 22 with 42 partings, picture drawn.
  Kaggle run kaggle1 launched 23:23 Berlin: https://www.kaggle.com/code/numakoudsie/fig-13-eye-watch-to-7200 (v1, CPU, private, 12 h
  timeout, code at main 1eb90fad). Expected end ~06:00-07:15 Berlin (9 Dec) at 0.19-0.22 s/s; it stops itself by 10:25 at the latest.
  Landing: python3 tools/fig13/eye_live/transit.py kaggle numakoudsie/fig-13-eye-watch-to-7200 kaggle1, then check the player.
- 9 Dec: kaggle1 still RUNNING at 08:00 Berlin (Kaggle CPU slower than the container). Its guard stops it at a checkpoint after 11 h
  (~10:16 Berlin), then live.py once + land.json; output is saved only on a clean exit. Numa 08:50 Berlin: "Can we stop and save the
  current data?" -> card: cancelling a batch run likely discards its output; recommended letting it stop itself. Landing reminder 10:35 Berlin.
- 9 Dec 09:30-09:35 Berlin, Numa: run ONLY the missing points on a Kaggle GPU and store the data; the GPU output must slot exactly into
  the 512 data; compute nothing until the CPU run has landed, and end the fill at the pendulum time the CPU run reached.
  Built (no data computed): fill.py (lattice x_k = -R + (k+1)/1024*2R; 512 points = even (row, col), bit for bit; 617,579 new points;
  integrator = dp_kernel.c in numba for GPU and CPU, identical parting steps to the C kernel on 64 points), kaggle_fill.py,
  fill_launch.py, fill_merge.py (dry merge on 2100 s: all checks pass; old values copied exactly). Rehearsal on 3,000 points to 200 s:
  test 60/60 identical, 1.7 s/s on the processor. Card: only P100/V100/A100/H100 (P100 may be retired on Kaggle; a T4 stops the job).
  Next: land kaggle1 (10:35 Berlin), read its last step, launch the fill to that step, land it under fill1024/, merge, report.
- 9 Dec 10:01 UTC: kaggle1 COMPLETE, stopped by its 11 h guard at 3900 s (k0009360000; 2100 -> 3900 s in 40,805 s wall = 0.044 s/s,
  5x slower than the container). Landed 10:03 UTC: state k0006000000, k0007200000, k0008400000, k0009360000 (SHA eb0e8d46...),
  pics t0002200..t0003900, stream c000022..c000039, logs/run-kaggle1.log, runs/kaggle1-{land,timing}.json. The fill ends at k0009360000.
  kaggle_fill.py now runs the merge dry on the landed CPU files first and the real merge at the end (eye1024/ under fill1024/).
- 10:07 UTC fill1 launched (numakoudsie/fig-13-eye-fill-1024, machineShape NvidiaTeslaP100): Kaggle gave 2x Tesla T4 (cc 7.5); the job
  stopped in 5 s, nothing computed. Card to Numa: try A100/H100 shapes, else 2x T4 float64 (~7-8 h est.), or stop. Prepared meanwhile:
  CARDS policy (strong64 / any), multi-card split (2 groups == 1 group bit for bit), CUDA path in numba's simulator == processor path.
- 13:42 UTC Numa chose A100/H100 else 2x T4; fill2 (A100 shape) never started. Kaggle GPU quota: 100,809 s of 108,000 s used,
  refresh Sat 12 Dec 01:00 Berlin. Card to Numa: GitHub runners (recommended) / Kaggle 2 h now + Saturday / wait.
- Built the GitHub route as code only (nothing launched): fill_shard.py, fill_gather.py, fill_store.py, fill_inputs.sh,
  fill_workflow.yml, fill_gh_launch.py. Rehearsed in the container: 3 shards x 617,579 points to 2 s, gather, merge (all checks pass),
  store into a stand-in bucket; test mode on 60 known points: identical steps, marks, classes.
- Found: the lattice centre (511, 511) is X = Y = 0, a pendulum at rest; the projection gives 0/0 = NaN there (own lane only). Fix:
  fill.rest_fix sets it to exact rest; its error is scaled by the twin's energy and left out of the stop test; merge refuses NaN.
  A guard inside dp_kernel.c was tried and reverted: fast-math code changed the last bits of every point (exact variant identical).
- Launch (only with Numa's yes): python3 tools/fig13/eye_live/fill_gh_launch.py gh1 9360000 state/k0009360000.npz <SHA from
  runs/kaggle1-land.json>; 40 shards, 20 at once; expected work 4.9e12 point-steps, ~1 h at the container's 9e7/s per runner.

## Left
- Verify the first upload (container: run1/stored/*.json, eyelive/store.log) after 500 s; check the picture key answers.
- 2000 s: one line on the eyetime1 audit (run1/check2000.json); where shear partings lie; shear onset estimate t ~ 2000 s x 0.1/gap.
- Milestone lines at 3600 s and 7200 s with R2 links. Write the R2 index notes/fig13/runs/r2/eye-live-v1.json.
- If the container is replaced: refetch inputs (eyetime1 via transit), fetch the newest state/k*.npz from R2, and resume with engine.py.

## Files
- tools/fig13/eye_live/: dp_kernel.c, phys.py, engine.py, checks.py, picture.py, store.py (see docs/simulations/fig13-fractal-time.md).
- notes/fig13/eye-live/error-control.md: method, literature, classifier, shear estimate.
- public/simulations/fig13/eye-live.html: the viewer.
