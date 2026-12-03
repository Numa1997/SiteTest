# Fig. 2, Double Pendulum: state of the move to Kaggle data

## SESSION OF 25 NOVEMBER 2026 (branch `kaggelize/fig2-r2`), read this block first
Task (the user, 25 November 2026): kaggelize the next figure through the NEW engine (data in Cloudflare R2, PR 210).
- Figure chosen: Fig. 2, because notes/sims/PLAN.md, table A ("Computed live ... in this order"), row 1 (Fig. 1) is done and row 2 is
  Fig. 2; docs/kaggle-sims.md "Figures on the line" lists only coupled and wave_interference2.
- User's rules for this task: commits as Numa Koudsie only, no AI attribution; own branch; merge main and run tools/inventory.py
  before every PR; finished tested work merged without asking, then verified live; Kaggle runs pre-approved (GPU too) but read the
  GPU hours first and ask if a run takes more than half; watch runs with a monitor; Berlin times from a clock; never delete the old
  live page before the stored one is verified live; if the R2 secrets are missing, stop and give the user the click-by-click steps.
  Code is written by this session (the Neon rule was withdrawn 25 November 2026).
- Blocking decision (below, "What the stored grid can and cannot do"): asked the user at 03:2x Berlin, 25 November. Numbers given:
  per start with its twin 19 594 bytes and 2.605 ms of model time on Kaggle's T4 machine (from run v6: 7 053 765 604 B, 937.7 s,
  360 000 starts). All slider states: 7.99e12 starts, 157 PB. Stored grid A (15 deg, 5 x 5 cells, 5 x 5 omega): 7.05 GB, 0.26 h.
  B (1 deg, 5 x 5 cells, 5 x 5 omega): 81 M starts, 1587 GB, 58.6 h. C (1 deg, 5 x 5 cells, released from rest): 3.24 M starts,
  63.5 GB, 2.34 h. GPU left this week: 108 000 - 4 595 = 103 405 s = 28.7 h (Kaggle connector, 03:22 Berlin), refresh 28 November 01:00 Berlin.
- ANSWER (the user, 26 November 2026): both hybrids rejected. The rule (notes/sims/chaos-and-storage.md): Kaggle computes the
  parameter map and records it as a FILM; the page shows the film beside the live simulation, which stays as it is (browser RK4,
  every control). Chosen map: the flip-time map (theta_1 x theta_2 from rest, time until a rod passes the top, 10 s window),
  swept through ln(m_2/m_1) = -2.3 ... 2.3. Old stored grid (release, 7.05 GB) stays until the film is live, then the user decides.
- Built (branch kaggelize/fig2-r2): tools/sims/dp_film.py (engine), double_pendulum_film_smoke.py (72 x 72, 9 frames, CPU/GPU
  bench), double_pendulum_film.py (720 x 720, 369 frames); registry entries, both "manual", store r2, gpu, dataset fig2.
  Encoding tested here on made-up maps only (no integration). Expected full run from the old measured GPU rate 8.97e7 start-steps/s
  (v6: 720 000 x 12 000 / 96.3 s): 720^2 x 6000 x 369 / 8.97e7 = 12 800 s = 3.6 h; to be replaced by the smoke run's measurement.
- Merged PR 214 (model, registry, notes) at 04:00 Berlin, 26 November. Run workflow double_pendulum_film_smoke (run 45746139071)
  stopped at 04:01 Berlin: "the repository secrets R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_ACCOUNT_ID are missing". Nothing
  reached Kaggle. WAITING FOR THE USER to create the R2 token and the three secrets; then rerun the smoke.
- CORRECTION by the user (26 November, later): the film is not one sweep but a SET OF CURVES through the parameter space
  (notes/sims/chaos-and-storage.md, "The rule" and "Fig. 2: the display and the curves"). Rebuilt: dp_film.py takes a curve;
  five curves (mass, length, ring, push, octave), one registry entry and model file each, double_pendulum_film_<curve>
  (manual, store r2, gpu, 720 x 720, 240 frames); smoke = 72 x 72, 8 points of push, CPU/GPU bench. On main.
- Page (branch kaggelize/fig2-r2 ONLY, not on main: without data it would show the loader's failure sentence): Fig. 2b under the
  live figure: curve selector, the curve drawn in its parameter plane with a dot, film, frame slider, "Read a start" switch
  (click pins; stored value, the page's RK4 rerun, film pixel), "Swing this start" hands exact values to the live simulation.
  Tested 26 November in headless Chromium at 1600 and 390 px against MADE-UP maps (a pattern, no physics): loads through
  simdata.js from /r2/, SHA-256 ok, plays, pointer sweep changes nothing, pin reads stored value and pixel (gap 8 of 255),
  swing starts the live run at the pinned values, a curve without data shows the one sentence, no page errors, no sideways
  scroll. The live-against-stored comparison can only be judged on real data.
- 30 November 2026: the R2 secrets exist (engine test run 46525621645 passed, live_ok 23:23 Berlin). GPU hours left: 30.0 of 30
  (Kaggle connector, 23:23 Berlin; resets 5 December 01:00 Berlin). Run workflow double_pendulum_film_smoke started 23:24:09
  Berlin, GitHub run 46526709382, under a monitor.
- Smoke run PASSED (23:33 Berlin, notebook v20, Tesla T4, model 50 s): energy-forbidden flips 0, mirror symmetry 1.0, GPU vs the
  page's RK4 48/48 identical, step halving 1.0, film gap mean 4.2 and p99 40 of 255 (72 px, worst frame). Bench: GPU 1.21e-8 s per
  start-step, CPU 6.70e-7 (55 x slower): GPU chosen. Full film: 720^2 x 6000 x 240 = 7.46e11 start-steps x 1.21e-8 = 9 030 s = 2.5 h
  (upper bound: the 72 x 72 batch is 100 x smaller); five films 12.5 h < 15 h = half of 30 h free.
- Page against the REAL smoke data (served locally as curve push, SHA-256 checked): 12 pins on 3 frames, stored step = the page's own
  RK4 rerun 12/12, pixel within the measured gap 12/12 (largest 17). Pixel tolerance now read from film.json (p99, at least 8).
- Mass film: Run workflow double_pendulum_film_mass dispatched 23:34:06 Berlin, GitHub run 46528373539 (waited behind the smoke run's
  live check), under a monitor.
- MASS FILM DONE: notebook v21, Tesla T4, landed on main 02:06:47 Berlin 1 December (data commit 06e31053), live check passed
  02:11. Checks: energy-forbidden flips 0, mirror 1.0, GPU vs page RK4 48/48, step halving 1.0 (8 100 px, all within 0.05 s), film gap
  mean 2.1 / p99 30. GPU 8 012 s (1.07e-8 s per start-step; bound was 9 030), Kaggle wall 8 108 s, carrying about 800 s
  (8 908 s from start to landing). 243 files, 256 172 401 bytes in R2 (film.mp4 7 116 432). Flipped share 0.779 / 0.575 / 0.443
  at m2/m1 = 0.1 / 1 / 10.
- Page against the full mass film (all 240 maps downloaded, SHA-256 equal; served locally): 40 pins on 5 frames at 1600 and 390 px:
  stored step = the page's RK4 rerun 40/40, pixel within the measured gap 40/40 (largest 22 of allowed 30), no page errors.
- Length film: dispatched 02:07:21 Berlin, GitHub run 46550773953, started 02:11, under a monitor. Expected Kaggle wall about 8 108 s
  (same grid and steps as mass) plus carrying about 800 s.
- LENGTH FILM DONE: notebook v22, landed 04:44 Berlin 1 December. Checks: energy-forbidden 0, mirror 1.0, GPU vs page RK4 48/48,
  step halving 1.0, film gap mean 2.0 / p99 26. GPU 8 201 s, Kaggle wall 8 275 s. Flipped share 0.693 / 0.573 / 0.491 at
  l2/l1 = 0.2 / 1 / 5. The user decided (1 December, about 03:00): publish only when all five films are done.
- RING FILM DONE: notebook v23, live_ok, ended 07:19 Berlin 1 December. Checks: energy-forbidden 0, mirror 1.0, GPU vs page RK4
  48/48, step halving 1.0, film gap mean 2.0 / p99 31. GPU 8 344 s.
- MISTAKE: after starting the ring film no monitor was armed, so nothing woke this session when it landed; push and octave were not
  started until 2 December 20:26 Berlin (about 37 h lost). Rule for the rest: every dispatched run gets a monitor at once, and the
  next run is queued behind the current one so the line never waits for this session.
- 2 December: GPU used 25 892 s of 108 000 (22.8 h left, resets 5 December 01:00 Berlin). Push dispatched 20:26:52 Berlin (run
  46951954418, running); octave queued behind it 20:27:57 (run 46952167089). Expected: push lands about 22:55, octave about 01:25
  Berlin (each about 8 300 s on Kaggle plus about 800 s storing, measured on the first three films). Monitor armed.
- PUSH DONE: v24, landed 22:58 Berlin 2 December, live check passed 23:04. Checks all passed, mirror pairs f / f+120 identical,
  GPU 7 998 s, film gap 1.9 / 27. Flipped share 0.985 / 0.872 / 0.985 at u = 0, 1/4, 1/2.
- OCTAVE DONE: v25, landed before 01:41 Berlin 3 December, live check passed. Checks all passed, octave_ratio 8.9e-16, GPU 8 096 s,
  film gap 1.8 / 24. Flipped share 0.691 / 0.621 / 0.478 (l2/l1 = 0.295 / 1 / 3.387).
- ALL FIVE FILMS EXIST. Page test 3 December (local copy of the site, every file SHA-256 checked): 76 pins on the five curves at
  1600 and 390 px and on the German and Arabic pages: stored step = the page's RK4 rerun 76/76, pixel within the measured gap 76/76
  (largest 23), no page errors, no sideways scroll on the phone, pointer sweep with Read off changes nothing, words rewritten 19 times in
  5 s while playing (3.8 per second), 47 KaTeX nodes in section 9 and no raw \( left. Fix found by the test: dp-film.js took the data
  root as '../', wrong on /de/ and /ar/ pages; now derived from its own script address.
- Registry: pages and probes switched on for the five curves. docs/kaggle-sims.md row, PLAN.md row 2 updated.
- LIVE (3 December 2026): PR 223 merged 01:47:10 Berlin (merge 7b06d63f), on phyeinusul.com at 01:48. Live page test in headless
  Chromium: 32 pins on the five curves at 1600 and 390 px, English, German, Arabic: stored = page RK4 rerun 32/32, pixel within the
  measured gap 32/32 (largest 23), no page errors, pointer sweep changes nothing, 19 text rewrites in 5 s (3.8 per second), 47 KaTeX
  nodes in section 9, no sideways scroll on the phone.
- Engine live checks (tools/sims/verify_live.py, run from this session 02:01-02:11 Berlin): all five passed (96 maps hashed through
  /r2/, the rest by range, the page probe sha_ok true with each film's code commit); status files live_ok.
  MISTAKE first: the same checks were run at 01:49 without Python Playwright in this container; each failed at the page step and
  pushed a "failed" status file to main (commits a2e46456 ... 32168cb4). generations.json was not touched, so the page was never
  affected; the rerun replaced the five status files. Lesson for engine/state.md: verify_live.py writes the status file on main even
  when run by hand, so run it only where `python3 -c "import playwright"` works.
- DECIDED (the user, 3 December 2026): KEEP the old Fig. 2 data (release sims-double_pendulum_gpu-2026-11-23, 7.05 GB, 360 000
  starts x 20 s with twins, columns theta, omega, alpha, twin angles, log10 d; the smoke release; the registry entries). Reason: training
  and testing data for a physics-informed or learned model of the pendulum (the alpha columns label the force law at about 1e9 states;
  the twin runs give the error-growth yardstick). Do not delete. Limit to remember: chaos (lambda about 1.4 per second) makes any
  learned model part from a single run after a few seconds; long horizons can only be judged statistically.
- Then, in this order: (1) GPU hours left; Run workflow double_pendulum_film_smoke with a monitor; read bench and checks.
  (2) Full runs one by one, mass first; if the five together exceed half the GPU hours left, ask with the numbers.
  (3) Page against real data: three-way proof, screenshots; docs (docs/simulations/fig02-double-pendulum.md, kaggle-sims.md row,
  PLAN.md row), lecture-note section on the films, registry pages + probe, i18n (tools/i18n/build.py), merge, verify live.
  (4) Then ask the user what to do with the old stored grid (release, 7.05 GB) and the entries double_pendulum, *_gpu, *_smoke.


Written 23 November 2026 at 21:58 Berlin time by the session that started the work; the full run's outcome added at 22:10. Read this before anything else on Fig. 2.
All times below are Berlin time.

## The goal
The page `public/simulations/Double Pendulum.html` computes the pendulum's motion in the visitor's browser (RK4, step 1/600 s).
It is to play motion computed once on Kaggle instead, with every control it has today.

## What is live
The old page, unchanged: it still computes in the browser. Nothing of the old work was deleted.

## What is on main
| What | State |
|---|---|
| `tools/sims/dp_engine.py` | The model: JAX on Kaggle's GPU, the page's own RK4 (h = 1/600 s, 64-bit), all starts of one mass-length cell at once, packed per cell. Checks: energy drift per run, the GPU result against a plain copy of the page's RK4, RK4 against DOP853, small-swing periods, twin growth rate. |
| `double_pendulum_smoke` (registry, model, data) | The engine test: 240 starts with twins, one pack of 2 633 430 bytes in the release `sims-double_pendulum_smoke-2026-11-23`. Passed (workflow run 45259655945): GPU result within 1.1e-12 m of the page's RK4 in the first 5 s and within 1 mm for all 20 s. Test data; remove it when the full data is verified. |
| `double_pendulum_gpu` (registry, model, data) | The full run, done: 5 mass ratios x 5 length ratios x both angles every 15 degrees x both starting angular velocities at -5, -2.5, 0, 2.5, 5 rad/s = 360 000 starts, each with its chaos twin, 20 s each. See "The full run" below. |
| `double_pendulum` (registry, `tools/sims/double_pendulum.py`) | The first, rejected plan (CPU, DOP853, 1296 starts from rest). Kaggle computed it (notebook version 3, 451 s on 4 CPUs, 109 files, 17 665 452 bytes) but the save failed, so main has the entry and no data. Remove the entry and the model once the full data is verified; nothing reads it. |

## The full run (done)
Workflow run 45261988429: merged 21:41:34, Kaggle step started 21:43:21, data on main 22:06:57 (commit 5252e1b4), all Berlin time.
- Kaggle: notebook `numakoudsie/phyein-usul-simulations` version 6, two T4 cards, 961.5 s in all; the model 937.7 s, of which 96.3 s
  on the GPU (25 passes of 28 800 pendulums each). Code commit 6ee30d8.
- Data: 3000 runs files in 25 packs, 7 053 765 604 bytes, in the GitHub release `sims-double_pendulum_gpu-2026-11-23`; the packs are
  106 896 241 to 624 769 190 bytes. On main: `public/data/sims/double_pendulum_gpu/2026-11-23/double_pendulum.json` (802 002 bytes:
  every runs file's pack, offset, size, SHA-256, frame rate, energy drift) and `index-double_pendulum_gpu.json`.
- Served: the default start's file (dp_22_19_2.bin, 1 318 432 bytes at offset 121 756 496 of dp_22.pack) was fetched as a byte range
  from `https://phyeinusul.com/rel/sims-double_pendulum_gpu-2026-11-23/dp_22.pack` at 22:07 and its SHA-256 equals the summary's.
- Checks: the GPU result and a plain copy of the page's RK4 differ by 1.1e-12 m in the first 5 s and stay within 1 mm for 20 s
  (default start). No run broke down (`runs_not_finite` 0). Frame rates chosen: 20 to 120 a second; drawn-path error at most 0.16 %
  of l1 + l2 (twin 0.40 %).
- What the checks show about the page's own method: RK4 at h = 1/600 s is the live page's method, and the data reproduces it, errors
  included. Its energy error is small for light and equal lower masses (at most 9.1e-6 of the energy scale for mass ratios 0.1, 0.32
  and 1), reaches 1.0e-3 at mass ratio 3.2, and reaches 0.15 at mass ratio 10 (cells dp_4x). 577 of the 3000 files have a run above
  1e-3, 389 above 1e-2, 50 above 0.1. The live page has the same error today at those settings; it shows it in its drift readout.
  Whether the stored data should keep the page's method or use an accurate one for the heavy lower bob is the user's decision.
- The estimate given before the run was wrong: 22:50 was predicted, 22:07 was measured. The file-writing step was assumed to run
  3.6 times slower on Kaggle than in a workspace (measured on Kaggle's CPU notebook); on the GPU machine the whole model took 938 s.

## Branches (none merged; none may be deleted before the new page is verified live)
- `kaggelize/double_pendulum-page`: a page that plays the first plan's small files (label DPN1, one file per starting angle), with a
  rewritten walkthrough, lecture-note sections 7 to 9 and a doc section. It was tested only against data made in a workspace. It does
  not fit the packs of the full run (label DPN2, byte ranges, starting angular velocities), and its texts describe DOP853, not RK4.
  Useful as a base for the player, the data panel hooks and the waiting sentence; its texts must be written again.
- `kaggelize/double_pendulum`: the first study, the first page draft, and `tools/kaggle/double-pendulum/` (an earlier copy of the GPU
  model and a notebook runner, superseded by `tools/sims/dp_engine.py`).
- Merged and no longer needed, but GitHub refused their deletion from a session: `kaggelize/double_pendulum-model`,
  `kaggelize/engine-gpu-release`, `kaggelize/double_pendulum-gpu`, `kaggelize/prompts-lessons`.

## What the stored grid can and cannot do (the open decision)
The live page's sliders reach about 8e12 different starts (mass 93 steps, length 65, each angle 361, each angular velocity 101).
The double pendulum is chaotic, so the motion from a start between two stored starts cannot be made from its neighbours. The full
run stores 360 000 starts. A page that plays it must move its sliders in the stored steps (angles 15 degrees, five ratios, five
angular velocities), and it cannot change the mass while the pendulum moves (the "sand" parameter curve). That is a cut against
the live page. The user has not agreed to it; the user's rule is that every control stays. Bring the user the numbers and the roads
(a finer grid and its size; which controls matter) before building the page, as step 3 of notes/sims/KAGGELIZE-PROMPT.md says.

## What is left
1. (done) The full run.
2. The decision above.
3. The page on the stored packs: one runs file is a byte range of a pack (`pack`, `offset`, `bytes`, `sha256` in
   `double_pendulum.json`), fetched from `/rel/<release>/<pack>` today and from R2 after the engine rebuild
   (notes/sims/ENGINE-PROMPT.md).
4. Walkthrough, lecture note, doc, German and Arabic, registry page and probe, PLAN.md row, docs/kaggle-sims.md row.
5. Compare old and new, publish, verify live; only then remove the old computing code, the test data and the first plan.

## Copies on Kaggle (23 November 2026)
- Every run is also filed in the figure's private Kaggle dataset `numakoudsie/fig2-double-pendulum` (PR 194, tools/sims/dataset.py),
  laid out `phyein-usul-simulations/v<version>/output/` with log and manifest: smoke v5 (run 45269535877, started 22:25 Berlin),
  then the full run v6 (7 053 765 604 bytes), filed after smoke so the newest dataset version holds both. Done: dataset version 2,
  present at 22:44 Berlin time, 34 files, checked by the connector (26 packs, 7 056 399 034 bytes = v6 + v5).
- The first filing scheme (PR 193) named datasets `phyein-usul-<sim>` against the per-figure rule and landed flat; only Barton's
  went through (`numakoudsie/phyein-usul-barton` version 1, flat files). It is kept; the next version has the proper layout.

## What went wrong in the first session (each is now a rule in notes/sims/KAGGELIZE-PROMPT.md)
- It followed an old prompt's "test locally" and "launch nothing on Kaggle" against the user's rule that every run happens on Kaggle.
- It cut controls to fit a 20 MB budget and built a page, a note and a walkthrough on that before the data existed.
- It dropped the user's chosen plan twice and asked for a yes the user had given.
- It merged a model while another session was merging; the engine's save clashed and a computed run was not saved (the engine is
  fixed since pull request 183).
- It gave times in UTC, guessed durations, gave a merge time from memory that was 7 minutes off, and watched runs by hand until the
  user demanded a monitor.
- It removed the model's progress file, so nothing but Kaggle's own log page shows how far a run is.
- It kept this state on a branch, where a session starting from main could not find it.
- It named the Kaggle datasets without reading docs/kaggle-pipeline.md, and gave a start time (22:31) that the clock had not reached.
