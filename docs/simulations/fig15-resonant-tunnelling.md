# Fig. 15 · Resonant Tunnelling (3D)

| | |
|---|---|
| Page | [public/simulations/resonant-tunnelling.html](../../public/simulations/resonant-tunnelling.html) (English only, listed in `ENGLISH_ONLY` of [tools/i18n/build.py](../../tools/i18n/build.py)) |
| 3D view | [public/scripts/rt3d-view.js](../../public/scripts/rt3d-view.js) (three.js, vendored in `public/vendor/three/`) |
| Run reader | [public/scripts/rt3d-worker.js](../../public/scripts/rt3d-worker.js) (a Web Worker: fetch, SHA-256, inflate, levels → ψ) |
| Lecture note | [public/scripts/resonant-note.js](../../public/scripts/resonant-note.js) (injected into the page's `<article>`, typeset by `sim.js`) |
| Data | [public/data/resonant-tunnelling/](../../public/data/resonant-tunnelling/): `generations.json`; generation 2026-11-13: `kaggle/index.json` and `kaggle/runs/*.bin` (115 runs, 185 MB), `derived/exact-1d.json` |
| Solver, runner, filing | [tools/kaggle/resonant-tunnelling/](../../tools/kaggle/resonant-tunnelling/): `rt3d.py`, `rt3d_run.py`, `build_rt3d.py`, the loader notebooks `rt3d_*.ipynb`, `read_rt3d.py`, `file_rt3d.py`, `exact1d.py`, `tm.py`, `iv.py` |
| Equation checks | [notes/fig15/derive.py](../../notes/fig15/derive.py), [notes/fig15/derive.md](../../notes/fig15/derive.md) (1D theory, SymPy + NumPy, 24/24); grid tests `notes/fig15/grid_test*.py` |
| Brief & lessons | [notes/fig15/BRIEF.md](../../notes/fig15/BRIEF.md), [notes/fig15/LESSONS.md](../../notes/fig15/LESSONS.md) |
| Catalog entry | [public/scripts/catalog.js](../../public/scripts/catalog.js) (`id: 'resonant-tunnelling'`, `fig: 15`, `field: 'quantum'`) |

An electron wave packet meets thin barriers in three dimensions: walls, discs or spherical shells, one to ten in a row, with
several heights, thicknesses, spacings and radii, a short or a long packet, and a voltage across two walls or two discs.
3,697 stored runs (generation 2026-11-18, see "The corrected generation"). The running example is two walls of height `V₀ = 2`,
thickness `d = 1`, centres `s = 2.5` apart, which resonate at `E = 0.735` (`Γ = 0.0704`, `τ = 14.2`).
**The page plays stored runs computed on Kaggle; it computes nothing else.** The sections "What was computed", "What the reader
sees" and "Measured" below describe the first batch of 2026-11-13 where they give run counts and grids.

Note on the drawn runs: kept first-batch runs absorb waves beyond |x| = 38.4, recomputed (x, ρ) runs beyond 76.8, rebuilt wall
runs not at all, while Fig. 15b shades |x| > 38.4 for all of them. For a rebuilt wall run the dashed "1D twin" is the same exact
solution, and the caption of Fig. 15b says so. Fig. 15d draws `T_ref`.

Lecture note: rewritten in the owner's voice on 27 December 2026 (section openings, abstract, reading notes); equations and
numbers unchanged ([notes/fig15/voice_rewrite.py](../../notes/fig15/voice_rewrite.py)).

## What was computed

[rt3d.py](../../tools/kaggle/resonant-tunnelling/rt3d.py): Strang split-step Fourier (JAX, complex64) on a 192 × 128 × 128
grid, 0.5 a apart (96 a along the flight, 64 a across), `dt = 0.01`, an absorbing border `sin^(1/8)` in the outer tenth of
each axis. Barrier faces lie on cell boundaries (odd multiples of 0.25 a), so each barrier is exactly two grid points thick.
Packet: Gaussian, `σ₀ = 3`, `x₀ = −20`, wholly outside every barrier (share inside < 1e-9, stored per run). Run length
`40/√(2E) + 3τ`, 200 frames.

Runs: two walls, two discs ×3 radii, two shells at 18 energies (0.4 … 2.0 and 0.735); each barrier alone at 5 energies.
Five Kaggle notebooks (2 × T4): `numakoudsie/fig15-rt3d-shard-{1..4}-of-4` (version 1, solver at commit `eb3cff0`) and
`numakoudsie/fig15-rt3d-singles-v2` (version 1, commit `db0a60c`). The 20 single-wall and single-disc runs of the shards are
**not shipped**: version 1 centred them at `x = 0`, where `|x| < d/2` holds one grid point (half the thickness; `T = 0.388`
against the exact 0.075). `kaggle/index.json` records this and what replaced them.

Cost: the sweeps took 1559 s of GPU time; the Kaggle quota counter rose by 4598 s (1.28 h) over the smoke test, the four shards
and the singles fix, because Kaggle also counts notebook start-up and installs.

Stored per run (`RT3C`, read by [read_rt3d.py](../../tools/kaggle/resonant-tunnelling/read_rt3d.py)): a JSON header (peaks, region
probabilities per frame, timing, start checks); then zlib of `|ψ|` and `arg ψ` on the plane `z = 0`, half `y ≥ 0`, `x ∈ [−32, 32)`,
as 8-bit levels of each frame's own peak; the profile `p(x, t) = ∬|ψ|² dy dz` (float32, whole box); and for walls the exact 1D twin
on the same x grid and step.

[file_rt3d.py](../../tools/kaggle/resonant-tunnelling/file_rt3d.py) checks every file's SHA-256 against its notebook's index,
copies it byte for byte, and writes `kaggle/index.json` with, per run, its notebook, version, commit and SHA-256, and numbers read
once from the stored curves:

- `T_far` = (P_beyond + P_between / 2) / P_box at the last frame before the wave reaches the end borders (|x| > 38.4 holding
  < 1e-3); dividing by P_box removes the side border's share.
- `tau` = straight-line fit of ln P_in(t) where P_in falls from 60 % to 5 % of its peak (between the barriers; inside the outer
  shell for two shells).

[exact1d.py](../../tools/kaggle/resonant-tunnelling/exact1d.py) writes `derived/exact-1d.json`: the exact 1D T(E) of the pair and
of one barrier, the packet average for `σ₀ = 3`, the resonance, the Tsu–Esaki I–V curve (`E_F = 1.0`, `k_BT = 0.05`) and the
GaAs/AlGaAs real units (`V₀ = 2` ↔ 0.30 eV, `a = 2.75 nm`). It is labelled as the check of the 3D runs: exact for walls by
separation of variables, the large-radius limit for discs.

## What the reader sees and sets

- **Fig. 15**: the plane z = 0 as a meshed height sheet (Fig. 14's look: paper at zero, wine crests, slate troughs, a thin ink
  mesh), lifted by Re ψ or |ψ|², with **one scale per run** (the run's largest |ψ|) times a chosen height (× 1, × 3, × 10;
  clipped at 1.25); its colour mixes towards wine or slate as the square root of the value (since 25 November 2026), so the
  small values of most of a run are not drawn white. **Up is energy** (since 25 November 2026, `rt3d-view.js`, `setBarriers`): as in
  the textbook energy diagram, every barrier is drawn as its cut through the plane z = 0 (a wall: a strip across the plane; a disc
  of radius R: a strip of length 2R; a spherical shell: an annulus) raised to its potential energy V0 on the energy scale
  `KE = 3` a per energy unit, standing on a floor that tilts with the voltage (rt3d2.py's `vbias`); the sheet's zero sits on the
  level E of the run (a dashed wine outline). Where E lies under a block's top the packet can only tunnel. Before, the barriers
  were glass solids in physical space, 1 a thick in a 64 a box: they read as pairs of lines, and their height (physical z) shared
  the up direction with the sheet's lift. `project`, `pick` and `vertex` work relative to the level, so the read-back checks are
  unchanged. Press and drag to turn.
- **Fig. 15b**: `p(x, t)` along the flight, each curve divided by its total in the box; for walls the exact 1D twin dashed on top.
- **Fig. 15c**: the stored region probabilities against time, the total left in the box, and the lifetime fit.
- **Fig. 15d**: walls and discs: `T_far` of every 3D run against the exact 1D curves; shells: the lifetime against energy.
- **Fig. 15e** and the real-units panel: the diode. Generation 2 draws the current integrated from the stored bias runs (walls and
  discs of radius 6, 20 biases × 25 energies each, 1000 filed runs; `file_rt3d2.py`) beside the exact 1D Tsu-Esaki curve. The bias
  axis is V_b in units of E_u = 150 meV; the current axis is in units of e m* kT E_u / (2π²ħ³) = 1.22 MA/cm² (m* = 0.067 mₑ,
  kT = 0.05 E_u). The scale of the sheet is the run's largest |ψ| (height 1). Expand all also opens the note's plain boxes.

The page draws the stored half-plane and its mirror (exact: every shape and the packet are symmetric about the axis), and
interpolates every screen frame: `ψ(t_f + τ) = e^{−iEτ}[(1 − s)ψ_f + s e^{iEΔt}ψ_{f+1}]`; profiles and region probabilities
linearly. The worker does the heavy part (fetch, SHA-256, inflate, levels → ψ) off the main thread; at most six runs are cached.

## Measured

Grid against exact (walls, resonance `E = 0.735` unless said):

- 3D profile vs 1D twin: ≤ 1.8e-4 of the peak over all frames (separation holds on the grid).
- Twin T 0.186 vs exact packet average 0.196 (−5 %); off resonance +22 % at E = 0.4, −20 % at E = 1.2.
- Profile, twin vs exact: 3–4 % of the peak during the collision, up to ~10 % late.
- Lifetime: 15.1 (3D), 15.3 (twin) vs 14.2 exact: 6–8 % long.
- Side leak (3D only): τ = 15.1 walls, 9.0 discs R = 6, 3.2 R = 4, 2.1 R = 2; two shells τ = 28.

Browser (headless Chromium, software WebGL, 2026-11-13): no console errors at 1440 × 1000 and 390 × 844, no horizontal
overflow; all shapes, pair/single, radii, views and heights switch; SHA-256 matches. The page's own work per screen frame
(median / 95th percentile, device pixel ratio 2): sheet 0.5 / 1.0 ms, WebGL submit 0.9 / 4.3 ms, store and charts 0.5 / 1.9 ms
at 1440 px; 0.5 / 2.8, 0.9 / 4.9, 0.6 / 2.5 ms at 390 px. The measured screen-frame interval there (83–133 ms) is the software
rasteriser of the test container, which has no GPU. Read values: the sheet's vertex equals the stored value to 1e-9; the pixel
colour read back agrees; `T_far` recomputed from the stored curves equals the index. Lecture note (generation 1, 2026-11-13): 323 formulas, 0 KaTeX errors, equations (1)–(14); generation 2: see "The lecture note (generation 2)".

## The corrected generation (2026-11-18)

Generation 2026-11-14 drew each barrier on the 0.5 a grid of the 3D run: a barrier 1 a thick is two grid points. The spectral
free flight then sees a staircase, not the sharp step, and the narrow resonances move. Checked against references, 918 of the
1,088 wall runs and 1,582 of the 2,327 disc runs fail the gate `|T_old - T_ref| <= max(0.005, 1 % of T_ref)`.

The corrected generation computes no new physics. `tools/kaggle/resonant-tunnelling/correction/file_corrected.py` (branch
`claude/fig15-correction`, commit 12b8fd09), run on Kaggle's CPU (`numakoudsie/fig15-filer-2026-11-18`, version 4), files the
runs the correction notebooks of 14-15 November had already stored:

- **Walls:** the reference is exact. A wall cannot push the wave sideways, so psi = chi(x, t) h(y, t) h(z, t); chi is a sum of
  stationary scattering states, with no time grid and no barrier sampling. 170 stored walls pass and are kept; 918 are rebuilt.
- **Discs:** the reference is the exact axisymmetric reduction in (x, rho), with barriers averaged over each cell at 0.0625 a
  along x (complex64; norm drift at most 4.8e-3, written per run as `drift`). 745 stored discs pass and are kept; 1,582 are
  replaced by the (x, rho) file.
- **Shells:** the stored shell index has no transmission, so there is nothing to gate. All 282 take the (x, rho) file.
- **Provisional:** `T_unc` is the probability still inside the structure when the reference run stopped. Where it exceeds 0.005
  the transmission is undecided by that much, and the run carries `provisional: true`: 72 discs and 241 shells.

Per run the index holds `T_ref`, `T_old`, `error`, `gate`, `status` (kept, rebuilt, recomputed), `closure_max` (walls) or `drift`
and `T_unc` (discs, shells). A kept run names the folder of the generation that computed it in its own `runs_base`; the 2,782
replaced files (4.44 GB) are in R2 under `resonant-tunnelling/2026-11-18/runs/`. Every new file's SHA-256 was checked against
its record at filing and again on upload, together with R2's MD5. Generation 2026-11-14 stays filed, with its audit.

The page plays the last generation of kind `rt3d2` that is not marked `"preview": true` in `generations.json`: since 18 November
2026 this one. `?gen=<date>` reads another generation's index; for 2026-11-14 only its 915 kept runs still load, since its 2,782 replaced
files were deleted from R2 on 18 November 2026 at the owner's order. Checked on the live
site in headless Chromium at 1440 x 1000 before the switch (walls, discs, shells, three energies each): no page error, no
failed request, SHA-256 matched for every run loaded. For a run with a
reference it shows `T_ref` (walls: exact), names the method and the earlier value in the source line, and says so when the
value is provisional. The lecture note (below) describes this generation since 18 November 2026: its sections 10 and 11 explain the exact wall reference, the (x, rho) reduction, the gate, `T_unc` and what was kept, and the cause of the first grid's error as the audit measured it (`notes/fig15/audit/`).

## The lecture note (generation 2)

[resonant-note.js](../../public/scripts/resonant-note.js) fills `<article id="paper">`; `sim.js` typesets it with KaTeX. It teaches
the whole parameter space the page walks, each part from an everyday picture to the model to the mathematics:

| § | Topic | Equations |
|---|---|---|
| 01–06 | Two panes of glass; the 3D model and why walls reduce to a line; one barrier (transfer matrix, thick-barrier limit); two barriers (sum over bounces, unequal barriers); the Breit–Wigner peak, `τ = ħ/Γ` and the leak model `Γ ≈ ħvT/L_eff`; packets, the broad-packet estimate `T̄ ≈ √(π/8) Γ/σ_E`, long packets (the exact wall runs against the exact average (18), largest difference per structure) | (1)–(19) |
| 07 | Spacing: resonances are the finite well's levels made leaky; `E_n ∝ 1/L_eff²` | (20)–(21) |
| 08 | Height and thickness: `Γ ∝ T₁ ∝ e^{−2κd}`, lifetime grows exponentially | — |
| 09 | 3, 5, 10 barriers: Chebyshev formula `T_N = [1 + (R/T) U²_{N−1}(ξ)]⁻¹`, `N − 1` peaks, Kronig–Penney bands and gaps; Figure 2 | (22)–(24) |
| 10–11 | What was computed: the first batch (3D grid, staircase barriers) and the correction (exact walls by stationary scattering states (25a)–(25b); discs and shells by the exact (x, ρ) reduction (25c), read by (25d) with `T_unc`; the gate (25e), kept and replaced); playback. The first grid's error over all walls and discs, and its cause measured by the audit (time step and box ruled out, cell-averaged barriers converge; the V0 = 3 resonance 0.878 exact, 0.828 on the first grid; by (26a) a well 0.07 a wider) | (25)–(26), (25a)–(25e), (26a) |
| 12 | Discs R 2–12 (side leak, `1/τ = 1/τ_walls + 1/τ_side`, `τ_side ~ mRW/ħ`; shares are `T_ref`, lifetimes of kept runs marked), shells R 3, 5 (one shell already traps; longest τ at the lowest energy, provisional) | (27)–(28) |
| 13 | The diode under bias `V(x) = −eV(x − x_l)/L`: the level slides by ~V/2, the peak drops below 1, supply function derived, Tsu–Esaki, the current from all 500 runs (each run's `T_ref`, trapezoid over 25 stored energies; top at the exact 0.875, ratio 3.8 against 4.3 because the packets' spread smooths the curve) against the exact curve and against the same sum with single-energy `T` at those energies (recomputed at V0 = 2 by `gen2_numbers.py`, checked against the 2026-11-14 filing); Figure 3 | (29)–(32) |
| 14 | Limits, Problems, reading | — |

**Numbers.** Every data-dependent number sits in one place, the `NUM` block at the top of the script, written by
[notes/fig15/gen2_numbers.py](../../notes/fig15/gen2_numbers.py) `--write`. The script prints each number with the run file or
stored curve it comes from: per-run `T_ref`, `T_old`, `error`, `status`, `T_unc`, `provisional` and `tau` from `2026-11-18/kaggle/index.json` (a pure read; no run is computed); the first batch's bookkeeping from `2026-11-14/kaggle/index.json`; the audit numbers from `notes/fig15/audit/`; the correction's method figures quoted from its records; the diode's `J_runs` from the
2026-11-18 index; the exact 1D values (resonances, widths, finite-well levels, band edges, the level under bias) from `tm.py` and `iv.py`,
the code that wrote the stored exact curves; the exact I–V from `2026-11-13/derived/exact-1d.json`. It also plots Figure 2 (`FIG2`
block) from `tm.py`. A case not in the index is `null`, and the sentence that uses it says so; with the full index (3697 runs) every case is present.
Rerun `python3 notes/fig15/gen2_numbers.py --write` whenever the index changes.

**Checked** (headless Chromium, 14 Nov 2026, 1440 × 1000 and 390 × 844): 1010 formulas, 0 KaTeX errors, equations (1)–(32), no page
errors, no horizontal overflow. The page has no walkthrough key.

## Lessons followed (notes/fig15/LESSONS.md)

Stored frames only, interpolated smoothly; one brightness scale per run; heavy work in a worker; barriers static and solid at
their true place (Fig. 14's open fault of an outline riding on the sheet is not copied); start state outside the barriers;
derived data in its own place; replaced runs not shipped and named; every GPU launch approved with a bill.

## The exact lines of Fig. 15d (27 December 2026)

[tools/sims/fig15_exact.py](../../tools/sims/fig15_exact.py) computes on Kaggle, for every wall structure, the transmission T(E)
at one energy and its average over the packet's wave numbers, and stores them in R2 as `exact.json`. The lines filed earlier in
`index.json` (`exact`) cut the wave numbers at √(2·3.2), inside the packet at high energy, and were wrong by up to 0.034. The new
values are compared with all 613 stored wall runs without voltage (largest difference 0.0014, gate 0.005).

## What the page does with a bad or missing file (27 December 2026)

- A run file whose SHA-256 differs from the index is refused by `rt3d-worker.js` and never drawn.
- While a run that is not yet in memory loads, and after a load that failed, the picture, Figs. 15b to 15d, the readouts and the
  run's rows of the data panel are empty, so nothing on screen belongs to other settings.
- If the lists of runs cannot be read, the page says so.
- Fig. 15d takes its exact lines from `fig15_exact` (R2); if that file cannot be loaded, no line is drawn.
- Re ψ, Im ψ, |ψ|² under Read values and the run's largest |ψ| are the wave function itself: the stored levels times `peak0` of
  the run's header (0.0484 for the short packet).
