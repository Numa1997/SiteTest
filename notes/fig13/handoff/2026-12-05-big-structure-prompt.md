# Prompt for a new Claude Code session: the large structure of the parting-time fractal (Fig. 13)

Copy everything below the line into the new session.

---

You continue a research line in the repository **Numa1997/SiteTest** (Phyein Usul, https://phyeinusul.com) for Numa, who holds a
BSc in physics (computational and theoretical). Work on the branch **`fig13-fractal-time`**: fetch it and check it out. Never work on `main`.

## Your aim
Find out what the large structure of the parting-time fractal is. Numa saw **"Christmas trees"** when the energy slices of the map were
stacked in 3-D, and he had predicted them. Find out what the trunks and branches are, where they start, whether they repeat at smaller
scales, and how they change with the pendulum's shape. Compute; do not guess.

## 1. Read first, in this order
1. `CLAUDE.md` (Numa's rules) and `AGENTS.md` (repository facts).
2. **`notes/fig13/RUNS.md`**: every computation so far. For each: what, when, kernel and version, key result, and the R2 index of its
   data. Start here for any number or array.
3. `notes/fig13/fractal-time/deep/state.md`: the append-only log of the deep runs, the rules and the decisions, in time order.
4. `notes/fig13/master/what-is-the-big-space.md` (working note) and `notes/fig13/master/README.md`: the experiments on "what is this
   picture a slice of".
5. `notes/fig13/fractal-time/deep/leaf.md` (the Poincaré section, the "leaf"), `deep/indicator.md`, `deep/longwatch.md`.
6. The skill `.claude/skills/double-pendulum-momentum-map/` (axes, the spin-and-fold change of axes, sources) and the film skills
   `.claude/skills/explainer-film/` and the others in `.claude/skills/` for any animation.
7. `tools/fig13/watch_scale.py`: the colour scale (section 3 below).

Keep your own state file, `notes/fig13/bigstructure/state.md`. Write it first and keep it current. Commit and push it at every step that
changes what is running or what is left. Add every new computation as a row in `notes/fig13/RUNS.md`.

## 2. The physics, fixed
- **The pendulum.** Two equal uniform rods, m = 1 kg, l = 1 m, g = 9.8 m/s².
  - Mass matrix A = 4/3, B = 1/3, C = 1/2; U1 = 9.8 × 1.5 = 14.700000000000001 and U2 = 4.9 N m.
  - The general shape is m₂ = μ, l₂ = λ (see `tools/fig13/kaggle_sweep.py`, `machine()`).
- **A kick.** Both rods hang straight (θ₁ = θ₂ = 0) and get momenta p₁, p₂.
  - Kick energy K = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂² J.
  - Spin X = (√3/4)(p₁ + p₂) and fold Y = (√(3/7)/4)(11p₂ − 5p₁), so K = X² + Y².
- **A release.** The rods start at rest at angles θ₁, θ₂ (the angle map).
- **The measure.** t* is the first time the twin (θ₁ + 1e-4 rad) is 0.1 away in the 4-D gap (θ₁, θ₂, p₁, p₂).
  - RK4 in float64, step 2 × 0.05/120 s.
  - Unit √(l/g) = 0.31944 s: 300 units = 95.8 s, 3000 units = 958 s.
- **Reference energies.**
  - Saddles: 9.8 J (lower rod up), 29.4 J (upper rod up), 39.2 J (both up).
  - Chaos sets in at 4.24 J.
  - The in-phase periodic family is stable to 22.4 J and exists to 35.9 J; the anti-phase family is stable to 8.23 J and exists to 38.8 J.
- **Symmetries.** Two reversing symmetries: R₁ (θ → −θ, t → −t; its fixed set is the kick plane) and R₀ (p → −p, t → −t; its fixed set is
  the release plane). An orbit that meets both is periodic. Gravity is only a unit.

## 3. Colours: Numa's standing demand (the last session failed it once)
The scale is navy (0.3 s) → blue (3 s) → mid blue (20 s) → light blue (96 s) → green (300 s) → yellow (958 s). The light-blue, green
and yellow fringe is the fine structure along every border. **Every picture you make must be watched to 3000 units (958 s), so that all
these colours appear.**
- Where the full watch is too costly, use the tail method of runs t1 and t2: watch every start for 300 units, then continue to 3000 units
  the starts still together that lie within 8 pixels of a parted one.
- Say on every picture which watch it shows.
- Two sweeps were launched on 5 December with a watch of only 100 units (section 5). Their frames reach only mid blue, and their labels
  say so. They need a tail run before they can be called finished pictures.

## 4. What exists (all in `notes/fig13/RUNS.md`, with R2 indexes)
- **The eye** (kick map, 3840 × 2160) and three nested border windows (widths 1, 1/8, 1/64), all watched to 958 s by tail runs (border 1
  only to 95.8 s). Merged arrays: `eye_t_3000.npy`, `border2_t3000.npy`, `border3_t3000.npy` (index `notes/fig13/runs/r2/derived-deep.json`).
- **The leaf** (Poincaré section at 91.06 J, run s1), the angle map, the winding families and the itinerary, the 81-map shape stack of the
  ratio study, and the X (two periodic families).
- **The energy bowls**, i.e. the share parted at each energy level: kicks 50 % at 9.5 J, 96 % at 22.5 J, 66 % at 59.5 J; releases 100 %
  from 23.5 J.
- **The 3-D stack of the two faces of one energy**: `master/bigspace/bowls3d.py` and `faces_plotly.py`. This is where the Christmas
  trees appeared. It was computed with a short watch, so redo it with the full one.
- **68 checked plots** (sets A–F) and three films (see RUNS.md section 5).
- **A live browser page**, `tools/fig13/gift/fractal-live.html` (prototype, never on the site).
  - It holds a stored 64-bit layer to 958 s and computes finer windows on the reader's GPU: the main motion in double-single, the twin as
    a 32-bit offset with cancellation-free difference forces.
  - Proven against the stored runs at 958 s: same verdict on every kick tested, steps at most 2 apart.
  - To run it: `python3 -m http.server` from the repository root. Fill `tools/fig13/gift/fractal-live/` from R2 (index
    `live-tiles-3000.json`) or with `tools/fig13/live_data.py`.
- **Tools.**
  - `tools/fig13/kaggle_fractal_deep.py`: GPU kernel for windows, tails, sheets and checks.
  - `tools/fig13/kaggle_sweep.py`: shape sweeps.
  - `tools/fig13/fractal_deep_post.py`: merges, viewers, film data.
  - `tools/fig13/sweep_post.py`: sweep download, check, R2, frames with read-back, MP4s, 3-D stack.
  - `notes/fig13/runs/store_all.py` and `notes/fig13/fractal-time/r2_store.py`: R2 storage that never overwrites a key and reads every
    file back.

## 5. Running when this prompt was written (5 December 2026, early morning, Berlin)
- **lam48** (notebook `numakoudsie/fig-13-fractal-tail` v4) and **mu48** (`numakoudsie/fig-13-fractal-time` v6), launched 02:11 Berlin.
  - Each sweeps 48 shapes (λ, then μ, from 0.25 to 4) and computes the kick map and the angle map, 100-unit watch, 4 h budget.
  - The previous session handles their end: download, check, R2, frames, MP4s, 3-D stack. Its result is recorded in RUNS.md and the
    state file. Read those to see whether it finished. If it did not, run
    `tools/fig13/sweep_post.py download | check | store | paint | film | stack` yourself.

## 6. The next computations (in this order; show Numa each GPU run card and wait for his yes)
1. **The trees at full colour.** Rebuild the 3-D energy stack:
   - energy upward, 0 to 80 J in 0.1 J steps;
   - on each level the kicks of that energy on the spin-and-fold angle (at least 2048 per ring), and separately the releases;
   - coloured by t* at 3000 units (tail method).
   This is a GPU run: write a new job kind in `kaggle_fractal_deep.py` and smoke-test it with the CUDA simulator first. View it in 3-D
   (PyVista off-screen, which needs `apt-get install libosmesa6 libegl1`, and an interactive Plotly page). Send Numa still frames and a
   turntable MP4.
2. **Measure the trees.**
   - Trunks: which periodic family stands under each one? Continue the in-phase and anti-phase families and find new symmetric periodic
     orbits by shooting between the fixed sets of R₀ and R₁. Track their stability (Floquet multipliers) against energy.
   - Branch points: at which energies do branches start? Compare with 4.24, 8.23, 9.8, 22.4, 29.4, 35.9, 38.8 and 39.2 J and with the
     period-doubling and pitchfork bifurcations you find.
   - Self-similarity: box-counting dimension and uncertainty exponent of the border on each slice, at 958 s (the 100-unit values of A1
     measured the watch, not the border; see deep finding 1).
3. **The trees against shape.** Repeat item 1 at a few λ and μ values chosen from the sweeps, to see how trunks and branches bend.
4. **Tails for the sweeps** (to 3000 units), so their frames carry the full colours.
5. **A film**, with the skill `explainer-film`: storyboard first, Numa's yes, then the build.
6. **Ask Numa** whether to begin the triple pendulum map, which was proposed and not yet approved.

**Literature,** at textbook and master's level, read whole, never summarised from a search:
- Strogatz, *Nonlinear Dynamics and Chaos*.
- Ott, *Chaos in Dynamical Systems*.
- Lichtenberg and Lieberman, *Regular and Chaotic Dynamics*.
- Meiss, Rev. Mod. Phys. 64 (1992).
- Lamb and Roberts, Physica D 112 (1998).
- Devaney (1976), on reversible systems.
- Heyl (2008), on the double pendulum's flip-time fractal.
- Work on bifurcation trees of symmetric periodic orbits in reversible Hamiltonian systems.

## 7. Numa's rules (they override defaults)
- Commits are authored as Numa Koudsie only: no Co-Authored-By line, no session link, no "generated" line.
- Arrays and media never go into git. They go to R2 with an index in the repository.
- Nothing goes on the site or `main` until Numa has judged it. This branch merges by squash only.
- Before any workflow or multi-agent fan-out, show Numa the whole plan (agents, tasks, outputs, rough cost) and wait for his yes.
- Before any Kaggle launch, show a run card (skill kaggle-gpu-run) and wait for his yes. Never relaunch a failed run without a yes.
  - At most 2 GPU sessions at once.
  - 30 GPU hours a week, refreshed Saturday 01:00 Berlin.
  - Kaggle REST: `https://api.kaggle.com/v1/` (the proxy authenticates; never print or store a token); user `numakoudsie`.
- Finish what you start. Store every result in R2 and RUNS.md before you say you are done. Never leave data only in a scratchpad.
- Never use Firecrawl or other paid crawlers. Use metric units and Berlin time.
- Do not message the organiser (layout) session. The coordination branch `fig13-channel` (`notes/fig13/channel/`) is for findings only.
- A picture is a pipeline: the computation stores each number, and the display only reads it.
  - Prove every picture three ways: the stored value, the formula recomputed from stored inputs, and the pixel read back (alpha first).
  - Nothing reacts to the pointer merely crossing a figure; probes are clicked.
- Measure, don't estimate. Talk plainly, in short sentences. When wrong, say so in one line and fix it.
