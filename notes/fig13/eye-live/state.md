# Endless eye watch: state (thread "Watch the eye live beyond 2000 s", 8 Dec 2026)

Aim (Numa, 8 Dec 14:37 Berlin): a watch of the straightened eye that never restarts, keeps its full state (pendulum + twin, 8 float64
per kick) safe, and runs on past 2000 s (3600 s, 7200 s, beyond), shown live with the clock and the Fig. 13 colour scale; error measured,
and late partings proven physical.
Rules: nothing runs until Numa says start (coordinator 14:48 Berlin; Numa tapped "Don't start yet" 14:50 Berlin). R2 only, each file once; no duplicates in git; never Numa's computer;
Kaggle only with his yes (quota nearly spent); no Firecrawl; web via skill web-tool-ladder; one-line reply per milestone; no frequent polling.

## Facts gathered
- Stored run eyetime1 (index notes/fig13/runs/r2/kaggle-eyetime1.json): parting steps to 2000 s for 571,253 eye kicks and 1,335,994 wide
  kicks; 1,809,336 never parted within 2000 s. No end states were saved, so every continuation must start again from the kick.
- Fetched to the container (transit branch film-transit-eyelive-fetch, workflow run 48073211257, SHA-256 all match); branch asked to delete
  itself (commit ae2db35e).
- Container: 4 cores Xeon 2.3 GHz with AVX-512, 15 GB. Kernel tools/fig13/eye_live/dp_kernel.c: 20 M kick-steps/s scalar, 110 M with
  vector sin/cos (libmvec) — measured on 4,096 kicks x 20,000 steps, 8 Dec 14:42 Berlin.

## Plan (waiting for Numa's start)
- Grid 512 x 512 of the straightened view to 600 J: 205,892 kicks; 137,761 + 10,681 of them are exactly eyetime1 wide kicks (pixel 3i+1),
  57,450 lie in the eye window (fresh). Skip the 10,681 known-parted except 3,000 kept as a check.
- Phase A 0 -> 2000 s (rebuild the lost state; check parting steps against storage), phase B onward without end.
- Checkpoint: every 100 s of pendulum time locally (new read-only file + SHA-256), every 500 s to R2 under
  data/fig13/fractal-time/eye-live/v1/ (new key each time). Resume from the newest valid checkpoint.
- Per kick at every 100 s: log10 gap (linear = regular shear, exponential = chaos), energy drift. Lyapunov sample: 1,024 kicks, twin renormalised every 1 s.
- Pictures: map in the Fig. 13 scale + panel "parted after 2000 s"; a site page shows the newest.

## Files
- tools/fig13/eye_live/dp_kernel.c (kernel), phys.py (constants, energy, grid, colour scale), engine.py (run/resume/checkpoint/2000 s
  check/Lyapunov sample), checks.py (6 error tests), picture.py (phone picture, two panels + scale), store.py (R2 via orphan transit branch).
  All written and syntax-checked; NONE run (hold).
- notes/fig13/eye-live/error-control.md: method, literature (Tao 2016, Hammel et al. 1987, Calvo-Hairer 1995, Stachowiak-Okada 2006).
- Stored inputs in the container: /home/claude/work/eyelive/in (re-fetch via transit if the container is new).

## On start (when Numa says so)
1. python3 checks.py RUN/checks (about 10 min), report in one line. 2. nohup python3 engine.py RUN & ; silent self-checks.
3. Viewer page on the site (public/, unlisted) reading the newest R2 picture. 4. Replies at 2000 s check, 3600 s, 7200 s.
