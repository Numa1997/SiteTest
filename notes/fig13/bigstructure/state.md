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

- 04:58 Pass B done (3,476 s): 58,807 tail starts to 3000 units, 2,355 parted there (666 after 300 s). Merged `tstar_s.npy`.
- about 05:00 Pictures at 958 s painted, read back (6 starts, alpha 255, colour within 1/255), cross-checked against the GPU eye (99.1 % same
  verdict on 79,872 starts), stored in R2 (index `rings-preview-r2-index.json`, 29 files, 58.6 MB; the red repaint adds 13 in `rings-preview-red-r2-index.json`), gallery and RUNS.md updated.
  Four small pictures also in `preview/` in the repository. Summary numbers: `rings-preview.json`.
- 05:00 Numa (chat): "Yes to the gpu run". Also asked: better colour and animation with the film skills; share data with the mother
  session and help it fill the borders and show the fractal zoomed in; the geometry question (which manifold has the physical motion as
  shortest path: the Jacobi metric); is there a lower bound on the blue share as energy rises.

- 05:02:43 Launched r1 on Kaggle: `numakoudsie/fig-13-fractal-time` version 7 (kernelId 149190048), script at commit 17db60b with VERSION = 'r1', two T4,
  private, no internet, timeout 16,200 s. Quota read just before: 10,738 s of 108,000 s used, nothing reserved.
- The house colour scale is RED since 04:48 (mother session, Numa: "red everywhere"; `animation-notes.md` in this folder). The pictures stored
  at 05:10 are still blue: repaint and store again under new names.

- 05:05 FINDING (`freelimit.py`): with gravity off, a kick's fold angle ψ = θ₁ − θ₂ either swings or turns over; the border (separatrix) is at
  cos²φ = I(π)/I(0) = (A + B − 2C)/(A + B + 2C) = 1/4, i.e. φ = 60°, 120°, 240°, 300° (numerical scan: between 60–61° and 119–120°).
  The four trunks of the preview sit there: mean φ of the parted starts at 150–200 J is 61.3°, 120.2°, 241.3°, 300.2°; their width shrinks
  from 15–25° (100–125 J) to 8–9° (175–200 J); outside them nothing parts above 150 J (0.0–0.06 %). Reading (inference): at high energy
  gravity is a small perturbation of a regular machine, and chaos survives only in the layer around its separatrix.
- 05:05 Messaged the mother session (session_01DGmqim5wwj4D1hdtFbGUn1) with the R2 indexes, the r1 launch and an offer to compute border windows.

- 05:07–05:26 Zoom 1 pass A on the CPU (E 85–135 J × φ 38–58°, 640 × 400): parted within 95.8 s 40.3 %; painted and read back (all 256,000
  starts exact); stored in R2 (`zoom1-r2-index.json`); sent to Numa.
- 05:30 Numa: "everything must run on Kaggle", "everything must be saved", report everything to the mother session at the end, which reports
  to "Fig. 13 page: organise and present everything, lose nothing". Then: "do not stop", "keep going with both in parallel", "resume, don't
  restart it here as well as on Kaggle". I had killed the zoom 1 tail at 18.7 % (05:36); its partial results were only in memory, so it was
  relaunched at 05:36:40 from the stored pass A (ends about 06:35). LESSON: long runs must checkpoint partial results so they can be resumed.
- 05:35 Window option for the GPU rings job (`phi_deg`, non-periodic tail) and VERSION 'z1' (zoom 1 at 1920 × 1200) in
  `tools/fig13/kaggle_fractal_deep.py`. NOT launched (would duplicate the CPU tail); ready for zoom 2.
- 05:25 Film "Two crowds at one energy" written: `tools/fig13/gift/crowds.html`, data `crowds.json` from `crowds_data.py` (two crowds of
  240 kicks at 40 J, calm φ 80.86° none parted, wild φ 21.09° all parted, median t* 3.42 s). Not yet checked or rendered; to be done on Kaggle.

- About 05:42 the container restarted while idle: the CPU tail of zoom 1 died at 10.9 %. Nothing runs here any more.
- 12:17 Launched z1 on Kaggle (`fig-13-fractal-tail` version 6, kernelId 149309055): zoom 1 at 1920 × 1200 with the tail. Quota before: 16,564 s of 108,000 s.
- 12:20 r1 downloaded (23 files), checked (GPU = processor on 1,024 kicks; K = E to 1.8e-15; tail consistency 0; same verdict as the CPU
  preview on 99.97 % of 205,312 shared starts), stored in R2 (`runs/r2/kaggle-r1.json`), painted at one start per pixel (every start read back),
  share against energy to 600 J (`runs/r2/kaggle-r1-pictures.json`); sent to Numa. Share at 958 s: 8.4 % at 200 J, 5.1 % at 400 J, 4.3 % at 600 J.
- 05:45 Told the mother session Numa's reporting chain (me -> mother -> organiser session "Fig. 13 page: organise and present everything, lose nothing").

- 12:40 3-D views of r1 (0–200 J full, 0–600 J), interactive page, eased 24 s turntable; sent to Numa; stored in R2 (`runs/r2/kaggle-r1-3d.json`).

- 13:00 Numa: the trajectory MP4 (crowds inside and outside the black) and the momentum-ellipse picture were never delivered. Browser
  rendering in this container is refused (rule: everything on Kaggle), so films are checked and rendered on Kaggle CPU sessions:
  `tools/fig13/kaggle_film_render.py` (Playwright 1.49.1 + Chromium, internet on) packed by `tools/fig13/kaggle_film_launch.py`.
  v1 of `fig-13-films` failed (Playwright 1.47 cannot build greenlet on Python 3.13).
- 13:02 Launched `fig-13-films` v2 (film "Two crowds at one energy", `tools/fig13/gift/crowds.html`) and `fig-13-films-ellipse` v1
  (new film "The breathing ellipse", `tools/fig13/gift/ellipse.html`: each kick's momentum point against the ellipse p·M(θ)⁻¹·p/2 = E − V(θ)).

- 13:20 Both films rendered on Kaggle CPU and sent to Numa: "Two crowds at one energy" (fig-13-films v4, 80 s, all checks pass: page twin
  parts at step 4027 = stored 4027; blue spread grows in step with time, 0.0179/0.0191/0.0197 rad/s; pink at 97 % of even spread by 20 s) and
  "The breathing ellipse" (fig-13-films-ellipse v2, 49 s, all checks pass). Stored in R2 (`runs/r2/films-crowds-ellipse.json`). Earlier
  versions failed their own checks (captions contradicted by measured spreads; an arbitrary 1e-6 J energy limit): captions corrected.
  Known defect to fix: in the ellipse film the blue trail is hard to see in scene 3. Not judged by Numa; not on the site.

- 13:30 z1 downloaded, checked, painted (full window and most mixed block, every start read back), stored in R2 (`runs/r2/kaggle-z1.json`), sent to Numa.

- 14:38 Film "The fixed dome" (`tools/fig13/gift/dome.html`) rendered on Kaggle CPU (`fig-13-films-dome` v1), all checks pass, sent to Numa,
  stored in R2 (`runs/r2/films-fixed-dome.json`). Numa's question: a plane where the momenta move without the ellipse moving. Answer: axes
  X, Y = R S(θ) p (S = symmetric root of M(θ)⁻¹/2, R fixed so they are spin/fold at θ = 0) make motion energy X² + Y²; with Z = √V the point
  rides on the fixed dome X² + Y² + Z² = E; the rim is the kick ring. Dome covered in 60 s: calm 2.8 %, wild 69.1 %.
  Known defects: in scene 1 the axis label p₂² overlaps the panel title.

- 15:45 z2 done (4,562 s), checked, painted, stored (`runs/r2/kaggle-z2.json`), sent. Caution: 85 % of its tail parted, so the 8-point tail is too narrow here;
  black beside fingers may be unfollowed. Proposed fix: follow every black start of the most mixed block to 958 s (about 109,000 starts, under 10 min of GPU).

- 16:00 Numa: zoom 2 "looks like shit", "where is the fractal", read the new skills (fractal-plots, chaos-computation, fractal-measurement,
  fractal-geometry-theory). Read all four. Findings: (1) zoom 2's t* sits in 21–585 s, compressed on the fixed scale: a labelled contrast view
  (rank colouring, `EQ=1 paint_window.py`) shows layered filaments inside the fingers; sent. (2) zoom 2's window was chosen in slow chaos at
  100 J, where the 8-point tail is too narrow; the place where Hamiltonian theory expects fractal structure is the edge of a calm (KAM) island.
  (3) The skills' test for a fractal border is the uncertainty exponent (fraction of verdicts that flip under a shift, f ~ ε^α, D = 2 − α).
- 16:09 Launched z3 (`fig-13-fractal-tail` v8): edge of the tree island, E 25–36 J × φ 88.5–97.5° (window picked from r1 as the most
  convoluted island border), every unparted start to 958 s, f(k) stored.

- 21:40 z3 done (4,555 s): checked, painted (fixed, contrast, close-up), fractal test plotted: α ≈ 0.44–0.64 < 1 over two decades of
  shift, so the island border is fractal, D ≈ 1.5 (box dimension of the verdict border at a 958 s watch). Locator of zooms 1–3. All stored
  (`runs/r2/kaggle-z3.json`) and sent to Numa.

- 6 Dec 01:10 Berlin. Numa: "try out everything… loop twice… fractals might look straight… I doubt your work". `fractal_tests.py` on the stored z3 verdicts
  (no new integration), with controls of known answer. Loop 1 caught my own faults: the Cantor control was aliased (7 levels, gaps < 1 px), the
  smooth control gave no cut points, and no control for noise or for many smooth stripes. Loop 2 (controls fixed, local slopes, 4 quarters):
  - controls: 6 smooth stripes → local α ≈ 0.9–1, D_cut ≈ 0 (correct); Cantor strips → D_cut local 0.63 at ε 4–16 px (correct); BUT 60 smooth random
    stripes give a whole-range fit α = 0.34, D_cut = 0.27 and smooth + 0.5 % noise gives α = 0.71: a whole-range fit can fake a fractal.
    Their tell: local slopes not flat (≈ 1 at small k, then dropping; or rising from ≈ 0.5).
  - z3, every watch: local α across the strands flat at 0.39–0.47 for k = 1–16 px (1.2 decades), rising to 0.6–0.88 at k = 24–128 (crossover to
    the smooth large island edge). Noise + smooth fails (predicts f(16) = 0.12, measured 0.065). D_cut local 0.24–0.29 at ε = 1–2 px, 0.37–0.43 at 4–16 px.
    Watch 31.9 → 958 s: exponents unchanged within ± 0.05 (parted 49.5 → 56.9 %). Quarters: α 0.36–0.74, D_cut 0.20–0.49.
  - Corrections to the 21:40 entry: (a) "two decades" was the whole-range fit; the flat power law spans 1.2 decades; (b) the border is NOT cleanly
    "Cantor × line": f along the strands is only 2–3 × smaller than across, with the same exponent (0.44–0.50 along); (c) α ≈ 0.43 and D_cut ≈ 0.4 do
    not satisfy α = 1 − D_cut (would need 0.6): an unresolved 0.15–0.2 gap. Verdict: fractal-like scaling over 1.2 decades, D = 2 − α ≈ 1.55 ± 0.1,
    not proven; the decisive test is a finer grid (does the flat slope continue below one z3 pixel?).
  Stored `runs/r2/z3-fractal-tests.json`.

- 01:19 Numa: "Sure". Launched z4 (`fig-13-fractal-tail` v9, commit d89b509): 10× finer than z3 inside its most mixed block (z3 rows 715–824,
  cols 1170–1349; there f(1) = 0.22, slope 0.23: noise-like at z3 scale). Every 10th row/col coincides with a z3 start (check: verdict agreement).

- (5 Dec) Film "What a trajectory is" v1 (Kaggle CPU, `fig-13-films-trajectory` v1): stored `runs/r2/films-what-a-trajectory-is-v1.json`;
  defects: readouts overflowed, θ₂ shown unwrapped. v2 launched with fixes.
- 6 Dec 01:25 Trajectory film v2 fetched: new render (md5 differs from v1), 23/23 checks pass, contact sheet checked (readouts fit, θ₂ wrapped);
  stored `runs/r2/films-what-a-trajectory-is-v2.json`, sent to Numa.
- 6 Dec 01:30 Numa: "Prepare to wrap up". Mother: write `notes/fig13/collection/daughter/INDEX.md` (8 sections), commit, send the hash.
  Ran a wrap-up audit (workflow, 3 agents: user asks vs delivered, records vs files, completeness critic). Fixed: stale RUNS rows (CPU zoom 1,
  'one'), five film rows, r1 3-D and red-repaint indexes, this file's Running/Next.
- 6 Dec 01:35 High-energy fall-off fitted from stored r1 shares (`falloff_fit.py`, `falloff_fit.json`): on 150…600 J the best of three models is
  s = 0.036 + 487 E^-1.73 (rms 0.0032; pure power 0.0045; exponential 0.0075). Inference, untested: the 3.6 % floor may be twins parting by
  shear (regular motions whose frequencies differ by the 1e-4 offset: about 25 rad/s × 1e-4 × 958 s ≈ 2 rad > 0.1), not chaos. Test: are the
  high-energy t* linear-growth partings (gap ∝ t) or exponential? Read gap checkpoints of r1 at 400–600 J.
- What ran locally, not on Kaggle (Numa: everything on Kaggle): the CPU preview and CPU zoom 1 (before that rule), the paintings, 3-D renders,
  read-backs, fractal tests and fits on stored arrays (analysis only, no new pendulum integration since the rule). Long runs must checkpoint.

- 6 Dec 02:05 Berlin, z4 check: no run had started. `fig-13-fractal-tail` returns status {} (other notebooks return COMPLETE), 0 s GPU
  reserved, empty log; version 9 holds the z4 source. Resubmitted as v10 (same request): still {}. A fresh notebook `fig-13-z4` was refused:
  "Maximum batch GPU session count of 2 reached." So two GPU batch sessions are queued on the account and none is running: most likely
  z4 v9 and v10 (if both run, about 2 × 76 min GPU; the notebook keeps only the latest version's output). The cancel API needs a session ID
  that no reachable endpoint lists, so nothing was cancelled. Numa can see and cancel queued versions on kaggle.com (notebook page, Versions).
- 6 Dec 03:08 Berlin, z4 check: still status {}, empty log, 0 s GPU reserved, GPU used unchanged (28,198 s of 108,000 s this week): queued, not started.
- 6 Dec 05:09 Berlin: `fig-13-fractal-tail` status RUNNING (started between 03:08 and 05:09). Which version (9 or 10) is unknown; if both run, the second overwrites the output.

- 6 Dec 06:40 Berlin: z4 COMPLETE (v10; v9 never ran). Downloaded first, all checks pass, stored `runs/r2/kaggle-z4.json`, painted (read-back identical on all 1,980,000 starts). z4 (10× finer, most mixed z3 block): the noise-like z3 pixels resolve into straight stripes of many widths; f(k) of z3 and z4 join into one power law: along φ α ≈ 0.47 from 0.1 to 30 z3 pixels (2.5 decades), along E α ≈ 0.40 until f saturates; local α across 0.42–0.45 for k = 1…16 z4 pixels at 958 s and 319 s. D = 2 − α ≈ 1.55 ± 0.05. Open: the cut dimension is not flat (local 0.23–0.93), so α = 1 − D_cut is still not met; at watches ≤ 95.8 s the z4 block looks different (few partings yet).

- 6 Dec 14:30 Berlin. Numa: "solve and resolve all of them". All six open problems:
  1. Cut dimension SOLVED (`cut_resolution.py`): the old estimator (boxes around the switches of one grid) was biased low near the grid
     (sub-grid stripes are sampled at random and look like scattered points, D = 0). Right measure: switches on a fixed cut against grid step,
     using z4 thinned by m (= the same run on an m-times coarser grid). Controls: 1-D Cantor 0.615 (true 0.631); smooth stripes: local slope
     falls to 0.06–0.10 on fine grids. Data: D_cut 0.55–0.59 along E (1 − α_E = 0.60), 0.50–0.55 along φ (1 − α_φ = 0.53), flat to the finest
     grid; z3's own switch count 23.5 = z4 thinned to z3's grid 23.3. The α/D_cut gap is closed: D = 1 + D_cut = 2 − α ≈ 1.55.
  2. z4 short watches EXPLAINED (`z4_watch_flips.json`): at 95.8 s, 99 % of flipping neighbour pairs are a start that parted in the last half of
     the watch beside one that parts later anyway: the short-watch border is a moving front of parting times inside the chaotic stripes, not
     the calm/chaos border. The exponent is the same at 319 s and 958 s (local α 0.42–0.45).
  3. High-energy floor TESTED (`shear_test.py`, `shear_test.json`): t(0.1)/t(0.01) is 1.5 for exponential growth, 10 for linear drift. 15–30 J: 1.49.
     500–600 J: median 2.1, 18 % above 5 (shear-like, mostly late partings). So about 82 % of the share at 500–600 J is chaos: chaotic share ≈ 3.5 %
     at 600 J, not yet falling to zero; whether it does needs rings above 600 J.
  4. Third proof leg: ALREADY IN HAND, now recorded: the CPU preview (numba, independent code) and r1 (GPU) agree on 99.97 % of 205,312 shared starts;
     every Kaggle run re-integrates 1,024 kicks on the processor (identical); z3 and z4 agree on 100 % of 19,800 shared starts.
  5. Films: dome label moved below the panel title (y0 + 68), ellipse scene-3 trail thicker and brighter; re-render on Kaggle CPU:
     `fig-13-films-dome` v2, `fig-13-films-ellipse` v3 (launched about 14:20).
  6. Mother's trunk-edge window: job w1 (E 100–150 J × φ 64.5–67.5°, 540 × 960, the sharp right edge of the 60° trunk, every unparted start to 958 s),
     notebook `fig-13-trunk-edge` v1, queued about 14:10 Berlin.

## New aim (Numa, 6 Dec about 14:45 Berlin): the topology of stable and chaotic motions
"Generalize this and find a topology that visualizes the trajectories that are stable, local, while others are not … the space whose shortest
path is the physical path … validate it immediately … look up current methods, use the skills … how to build a machine that brings the double
pendulum from one stable state into another across the chaotic sea." Numa is happy with the trajectory film v2: keep that simplicity.
Plan:
 A. Kaggle CPU notebook `fig-13-topology` (`tools/fig13/kaggle_topology.py`): at 40 J (the films' energy) (1) Poincaré section θ₁ = 0, ω₁ > 0 in
    (θ₂, p₂) for a grid of orbits started on the section plus the calm and wild kicks, 600 s each, with the largest Lyapunov exponent of each;
    (2) the Jacobi metric g_J = 2(E − V) M on the angle torus: Gaussian curvature K by sympy (Brioschi), mean K and share of time K < 0 along
    each orbit against its Lyapunov exponent; (3) validation: a geodesic of g_J integrated from the calm kick reproduces the physical path.
 B. Film from that data (explainer-film skill), checks in the page, render on Kaggle CPU.
 C. Control across the sea (targeting with tiny kicks), after the research workflow reports.
Research workflow `fig13-topology-research` (run wf_474b6fd8-816) is running: methods, Jacobi metric, control.

- 6 Dec 15:40 Berlin, topology work so far:
  * `fig-13-topology` v1–v3 (Kaggle CPU, `tools/fig13/kaggle_topology.py`), 290 orbits × 600 s at 40 J. Checks: curvature symbolic vs finite
    differences 1.2e-5; geodesic of 2(E − V)M vs physical path 3.0e-5 rad over 10 s; energy drift 8.7e-5 J. Results: 37 island orbits, 253 sea;
    exponent from J″ + K J = 0 / twin rate: median 0.997, corr 0.998 (a theorem confirmed, proves the geometry code); K spread along the path
    islands 0.021 vs sea 0.95; lower rod's action per turn spread islands 3.2 % vs sea 50 %. WITHDRAWN: "share of time on K < 0 vs chaos,
    r = −0.98" (two clusters, not a trend). Stored `runs/r2/topology-40J.json`.
  * CORRECTION: the calm kick lies on the TOP island (section dots p₂ ≈ 3.1–3.3, the lower rod spins round), not the bottom one; the bottom island
    (p₂ ≈ −2.4…−4.8, |θ₂| < 2.3) is a different stable motion ([CORRECTED 6 Dec 16:55: not a swing; the lower rod spins backwards, phase-locked]). I said "bottom" to Numa earlier: wrong.
  * Research workflow (wf_474b6fd8-816): sources confirmed (Albu-Schäffer & Sachtler eq. 10; Casetti-Pettini-Cohen eqs. 39–40; their eq. 41 is off
    by 2 for this metric; Kaheman-Kutz-Brunton 2022 tubes); plan: doughnuts, Jacobi geometry, transfer across the sea.
  * Film "Islands in a sea" (`tools/fig13/gift/islands.html`, 13 scenes, 199 s), data `topology_film.json` in R2; all claim checks pass
    headless (geodesic check uses Hermite interpolation with exact ω = M⁻¹p); render `fig-13-films-islands` v1 on Kaggle CPU (data fetched from R2).
  * Control (`tools/fig13/kaggle_control.py`, `fig-13-control` v1 running): top island (spinning) → bottom island (swinging) with two energy-keeping
    kicks at strobe moments; direct jump needs |Δp| = 10.19; verified captures, the no-entry-kick control, success rate.

- 6 Dec 16:15 Berlin:
  * Control v2 (`fig-13-control` v2): 336 tries, 56 left island A, 0 reached B. CAUSE FOUND (a bug, not physics): `run_to_crossing`
    returns ok = False when 5 s pass without an upward crossing of θ₁ = 0 (upper rod over the top or hanging near it), and the capture loop
    did `break`, ending every try at its first such gap. Replayed 12 escaped tries with the gap skipped: 2 reach B within 900 s (265 s, 224 s).
    Fix: `continue` instead of `break`; T_wait 900 → 3000 s. Smoke run passes. `fig-13-control` v3 submitted 15:11 UTC.
  * Film "Islands in a sea" v2 render (`fig-13-films-islands` v2): 26/26 checks, but the contact sheet showed scenes 2–3 empty: the calm loop
    is tiny (θ₂ 3.063–3.220, p₂ 3.104–3.302) and centred on θ₂ = π, the seam of the strip, so it was split into two specks on the edges.
    Fix in `islands.html`: the strip is centred on θ₂ = π in scenes 2–4 (lower rod upright at the centre) and eased back to 0 in scene 5;
    a camera zoom ×16 onto the loop in scenes 2–3 with a 0.05 grid; caption 3 states the measured "within 4.5° of straight up" (computed in the
    page); readouts shortened (two were cut at the right edge). Render v3 submitted 15:14 UTC with stills inside the zoom.
  * Local headless rendering was refused by the auto-mode classifier; renders go to Kaggle (Numa's rule anyway).

- 6 Dec 16:45 Berlin:
  * `fig-13-control` v3 (820 s, Kaggle CPU): 336 tries, 81 left A, 35 reached B, 35 held (λ < 0.067/s and > 99 % of dots in B's region for
    600 s); 0 of the 35 stayed without the entry kick (no-kick λ ≈ 1.1/s). Median total |Δp| 7.00 (min 5.85) vs direct jump 9.51; median wait
    1336 s, fastest 74 s. Stored: `runs/r2/control-40J.json` (R2 data/fig13/fractal-time/2026-12-06/control-v3/). NOT yet told to Numa:
    adversarial check running (workflow wf_66c1b647-439: code, stickiness, cost fairness).
  * Film render v3: zoom-in good, but the loop left the screen during the zoom-out (pan not tied to zoom). Fixed (window centre moves by
    (1 − 1/z)/(1 − 1/Z)); render v4 submitted.

- 6 Dec 16:55 Berlin, adversarial check of control v3 (workflow wf_66c1b647-439, 3 skeptics; journal in the session's workflows dir):
  * SURVIVES: capture and hold. All 35 held entry states re-run for 4000 s stay 100 % in B's region; 3 edge ones for 20 000 s too; their
    16–20 k dots lie on closed curves (nearest-neighbour slope 0.97–1.00, the outer B torus 0.97, an area 0.50), 0.001–0.0045 from B torus dots.
    25 of 35 land on the outermost stored torus (thin margin). Without the entry kick none stays (λ 1.03–1.27 /s).
  * CORRECTION (I told Numa wrong): on island B the lower rod does NOT swing. It spins BACKWARDS (~2.6 turns/s, ω₂ < 0 always), phase-locked so
    its strobe angle stays in |θ₂| < 2.34. The transfer reverses the lower rod's spin. A: forward spin; B: backward spin.
  * WITHDRAWN: "median 7.00 vs direct 9.51, ratio 0.74, the sea carries it for free". (a) From the calm state there is NO one-kick route to B
    at all (exit |θ₂| ≥ 3.06, B dots |θ₂| ≤ 2.335); the 9.51 is from another A orbit at the island's edge. (b) Counting failed tries, impulse per
    success is 44.3 over all 336 tries (4.66× the 9.51), and 10.71 (1.13×) using only the two exit kicks that work (−2.7: 25/40 held, +1.3: 10/16).
    (c) exit kick is ~89 % of the cost; energy keeping makes the p₁ part dominate (d_max limits only the p₂ step; entry |Δp| 0.41–2.52).
    (d) time per success 2500–3350 s with the working kicks.
  * Code defects (to fix in v4): `follow()` never wraps angles, so the twin λ is rounding-dominated (calm orbit 0.0022/0.0346/0.557 /s at
    d0 1e-6/1e-8/1e-10 over 2400 s) — "λ < 0.05" is not a valid regularity test beyond ~600 s; `run_to_crossing` sets θ₁ = 0 without
    restoring E (drift up to −0.097 J over long waits). Script comment "B: the lower rod swings" is wrong.

- 6 Dec 17:00 Berlin: film "Islands in a sea" render v4 (26/26 checks, zoom ×16 onto the calm loop now smooth both ways) stored
  `runs/r2/films-islands.json` and SENT to Numa (not on the site; awaiting his verdict). The film says nothing about island B, so the
  "B swings" error does not touch it.

- 7 Dec, NUMA'S NEW REQUEST (verbatim intent): very happy with "Islands in a sea"; it made the two shorter films before it ("The fixed dome",
  "The breathing ellipse") make sense. Combine all three into one film. Order of work, strictly: (1) write the storyboard of the whole
  educational + discovery + research content; (2) organise the data properly; (3) only then build and animate the film. Expect new insights:
  fill the holes, not just new frames. The algebra was not lined up; the Jacobi metric was not introduced (he does not know what it is): add a
  section. ALL mistakes corrected; none may appear (e.g. "island B: the lower rod swings" — truth: it spins backwards). Another session is
  combining a different set of films. Groundwork workflow wf_4ecddbbd-aa7 running (3 film audits, Jacobi derivation, mistakes ledger, 2 verifiers).

- 7 Dec 16:40 Berlin: verification of all 11 groundwork points done by hand (`notes/fig13/collection/islands-film/VERIFICATION.md`, scripts in
  `checks/`); wrong wording removed from my files; storyboard written (`STORYBOARD.md`, 23 scenes, 5 acts, Jacobi act new). Numa then:
  "Flip the Christmas tree ... more energies and more computation ... see the edges of it ... using a new session". Deployed session
  session_01DGmqipgionS8NUrZTs59KA "Fig. 13: the edges of the Christmas tree (more energies, longer watch)", brief
  `notes/fig13/handoff/2026-12-07-tree-edges-prompt.md` (step-size, watch-length and tail traps; run card and Numa's yes before GPU; no subagents).
  Step 2 (data) started: `tools/fig13/kaggle_islands_film_data.py` (one source topology_film.json from R2, 31 checks incl. symbolic algebra,
  meaning of p₁+p₂ and p₂, curvature re-derived by Brioschi, Floquet, bottom island spins backwards −2.66 turns/s); smoke 31/31;
  Kaggle `fig-13-islands-film-data` v1 submitted 15:40 UTC.

- 7 Dec 17:30 Berlin: film data stored (`runs/r2/islands-film-data.json`, Kaggle `fig-13-islands-film-data` v2, 31/31, identical to the smoke run;
  v1 failed: the site answers Python's default user agent with 403). Film page `tools/fig13/gift/islands-combined.html` ("One pendulum, one ruler",
  23 scenes, 365 s) built from it; headless: all checks pass, no script errors; contact sheets looked at, fixed: readout overflows (scenes 13, 21),
  label overlap (17), faint glass (14), scene-12 insets moved off the islands, the geodesic check unwraps wrapped angles. Render
  `fig-13-films-combined` v1 submitted on Kaggle CPU. Correction recorded: calm twins' largest gap over the minute is 4.7×, not 3.0×.

- 7 Dec 17:30 Berlin: render `fig-13-films-combined` v1 done (40/40 checks, no script errors, 23 middle stills looked at); stored
  `runs/r2/films-combined.json`; SENT to Numa. Known defect: scene 14 readout line 3 cut at its last word. Not on the site.

- 7 Dec 19:45 Berlin: film v2 (`runs/r2/films-combined-v2.json`, 40/40) sent to Numa. Control v4 (`runs/r2/control-40J-v4.json`): 30/336
  caught and held 600 s, all 30 held 2400 s with the wrapped twin (≤ 0.0049 /s); 0 without the entry kick; 0 of 40 calm exit points have a
  one-kick route; impulse per success 12.34 (working kicks) / 51.5 (all tries). Tree-edges session reported (commit d7595da, REPORT.md);
  it committed data arrays into git (rule: R2 + index). Kaggle status API rate-limited (429) by my 75-90 s watchers: poll less often.

- 7 Dec 21:50 Berlin, NUMA'S VERDICT on "One pendulum, one ruler": a failure ("not insightful at a single bit", "the original versions were so much
  better", no stream, not smooth or captivating, no computed algebra, no working-through of the Jacobi metric, "not an educational video by any
  standard"). Orders: revise everything I did; talk to my mother session (session_01DGmqim5wwj4D1hdtFbGUn1) and to NO other session; revise all
  the films the mother made that she points me at; look at them properly and fill their gaps. Asked the mother for the exact list, what is wrong,
  what Numa liked, and the model film. Waiting for her answer before touching any film.

- 7 Dec 21:55 Berlin: the mother answered (list of her films, their gaps, the model). Plan written: `notes/fig13/collection/islands-film/REVISION-PLAN.md`
  (fix my original films in place, a new Jacobi-metric film, then the mother's strobe, sheet, shapes, sweeps; watch and wall belong to another
  session and are left alone).

- 7 Dec 22:30 Berlin: Numa: "Publish and deploy every single film you made. Save them in GitHub and show me them here." GitHub releases are
  refused for this session type (HTTP 403), so the 8 films (latest versions, each checked against its R2 SHA-256) are committed in
  `media/fig13-films/` on branch fig13-fractal-time (147 MB, README, SHA256SUMS; commit 5ca8f45; removed from git 8 Dec, R2 only) and sent in chat. Not on phyeinusul.com
  (that needs main). R2 gap found: the r1 turntable key answers 404 at phyeinusul.com/r2/ although R2 reports it stored; to look into.

- 8 Dec 00:40 Berlin: Numa: "fucking do it then", then "i dont wanna see anything before the video. god forbids your video has any errors or
  lacking in any way". MAIN TASK = one combined film of ellipse + dome + islands, understandable, algebra computed, Jacobi worked through.
  Built `tools/fig13/gift/ruler.html` "A ruler for the pendulum" (40 scenes, 543 s; as-built storyboard `islands-film/STORYBOARD-2-as-built.md`).
  Data script v3/v4 additions: bent paths on the ruler (real path shortest of 380 bends, t = 1.0–1.2 s), fans of nine neighbours (step 0.02 rad,
  ribbon 0.23 rad), the swing's portrait (blue |J| ≤ 1.03 in 60 s, 78° per beat; pink ×1098 in 8 s). Kaggle `fig-13-islands-film-data` v4 37/37,
  identical to local; stored `runs/r2/islands-film-data-v4.json`. Page: 57 checks pass, readouts and canvas algebra measured (no overflow),
  stills of all 40 scenes looked at. Render `fig-13-films-ruler` v1 submitted (16 290 frames, about 55 min). NEXT: download, checks, contact
  sheets of all 40 stills, fix anything, store in R2, send the MP4 to Numa. Old ellipse/dome page fixes stay; islands-combined.html marked rejected.
- After the 00:40 entry (this container's clock reads 7 Dec 22:46 Berlin; the "8 Dec" labels above came from another clock): Numa: "Do not render a single video again on Kaggle. Kaggle is for data. Deliver the film, publish it on GitHub and on the website, save them all and be very specific." DONE: the Kaggle render `fig-13-films-ruler` is not used (cancel refused by permissions; it runs out by itself). Rendered LOCALLY: 16 290 frames in 4 parallel headless-Chromium parts, no script errors; contact sheets of all 40 scenes from the rendered frames looked at; MP4 libx264 crf 18. Website: branch `publish/fig13-ruler-film`, commit 51e6a9e, fast-forwarded to `main`: `public/simulations/fig13/ruler.html` (+ data `fig13/ruler/islands_combined.json`), film 13 in the gallery and on the Fig. 13 page ("Thirteen films", poster `films/13.webp`), docs and inventory. Browser test of the build: 57/57 checks, no errors, gallery part 13 plays, the card opens it. MP4 (53 132 567 bytes, SHA-256 a2378959…0674, 16 290 frames, 543.0 s); R2 `data/fig13/fractal-time/2026-12-08/films-ruler/`, index `runs/r2/films-ruler.json`, served 200. MP4 sent to Numa in chat. NOT in git: committed by mistake (over GitHub's 50 MB), Numa objected; removed from the branch history by rewriting my own two tip commits (force-with-lease). RULE: files over 50 MB never go into git; they go to R2 with an index in git. Live site checked in headless Chromium: ruler.html 57/57 checks, gallery part 13 plays, card 13 opens it. Only console error: Cloudflare's analytics beacon blocked by the films' CSP, the same on eye.html (old, not from this change). Main task DONE; waiting for Numa's verdict.
- Then Numa: "remove all redundancies". Done: the eight older MP4s removed from git (each first verified in R2: films 1–6 served at their exact size; film 7 downloaded from the bucket through the API, identical, but its 9-segment key is too deep for the site worker, so no public link; film 8 had NO R2 copy, uploaded first: `runs/r2/films-tree-cpu-preview.json`). `media/fig13-films/` now holds only a README with the R2 link and index of every film, and a .gitignore for *.mp4. Old blobs stay in history (other sessions' commits on top of 5ca8f45; not rewritten). Scratchpad: 131 files identical to R2 objects (1.26 GB) and the 16 290 render frames deleted; files with no other copy kept. Left on purpose: `public/simulations/fig13/straightening-derivation.pdf` = copy of `notes/fig13/derivation/straightening.pdf` (1.2 MB, live on main); `public/simulations/fig13/ruler/islands_combined.json` (5.6 MB, the live film's data; the R2 copy is the record).

## Running
- w1 trunk edge (`fig-13-trunk-edge` v1): NOT RUNNING. 15:38 UTC check: session status {}, log empty, GPU time_reserved 0 s (quota 39 740 of
  108 000 s used, refresh 12 Dec), so it never started. Not resubmitted: asked Numa (GPU hours). No further timed check scheduled.
  Also, `fig-13-control` v3, `fig-13-films-islands` v3 (Kaggle CPU).
  Collect, check, store in R2, report to Numa, the mother and the organiser.

## Next (handoff)
1. z4: done (see 06:40). Remaining question: why the cut dimension is not flat.
2. Waiting for Numa's verdict: films crowds, ellipse, dome, trajectory v2 (none on the site). Known defects to fix after his verdict, then
   re-render on Kaggle: dome scene 1 (p₂² label over the title), ellipse scene 3 (blue trail hard to see).
3. Needs Numa's yes: the mother's trunk-edge window (960 × 540 at 100–150 J, tail to 958 s) on a notebook other than z4's; rings above 600 J;
   the Jacobi-metric picture (curvature over θ₁, θ₂).
4. Shear test of the high-energy floor (stored r1 gap checkpoints; local analysis, minutes).
5. Third proof leg of the CPU preview (re-integrate about 10 stored starts, compare t*): a small run, on Kaggle per Numa's rule.
6. Docs: `tools/inventory.py --check` lists 35 undescribed files in tools/fig13 (9 from this session: kaggle_fractal_deep.py,
   kaggle_film_launch.py, kaggle_film_render.py, gift/crowds.html, crowds.json, crowds_data.py, dome.html, ellipse.html, trajectory.html);
   `inventory.py` is shared, so left to the organiser session to add rules and a docs page.
