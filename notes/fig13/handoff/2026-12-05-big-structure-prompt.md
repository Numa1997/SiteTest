# Prompt for a new Claude Code session: the large structure of the parting-time fractal (Fig. 13)

Copy everything below the line into the new session.

---

You are taking over a research line from earlier sessions in the repository **Numa1997/SiteTest** (Phyein Usul, https://phyeinusul.com).
Work on the branch **`fig13-fractal-time`**. Pull it first; never work on `main`.

## 0. Read first, in this order (do not skip)
1. `CLAUDE.md` (Numa's working rules) and `AGENTS.md` (repository facts).
2. `notes/fig13/fractal-time/deep/state.md`: the append-only state file. It holds every run, every rule Numa set, the R2 notes and the
   latest results. Read all of it. From now on you keep your own state file as `notes/fig13/bigstructure/state.md` (CLAUDE.md: write the
   chat's state into the repository first; commit and push it at every step that changes what is live or left).
3. `notes/fig13/master/what-is-the-big-space.md` (working note, sections 1–7 and 6b) and `notes/fig13/master/README.md`.
4. `notes/fig13/fractal-time/deep/leaf.md` (the Poincaré section, "fourteen small steps", results 1–3).
5. The skill `.claude/skills/double-pendulum-momentum-map/` (the map, its axes, the spin-and-fold change of axes, sources read).
6. `tools/fig13/watch_scale.py`: **the fixed colour scale**. Read section 2 below before you draw anything.

## 1. The physics, fixed (do not change any of it)
- Two equal uniform rods, m = 1 kg, l = 1 m, g = 9.8 m/s². Mass matrix A = 4/3, B = 1/3, C = 1/2; U1 = 14.7 (in code 9.8 × 1.5 =
  14.700000000000001), U2 = 4.9 N m.
- A kick: both rods hanging straight (θ₁ = θ₂ = 0), momenta p₁, p₂. Kick energy K = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂² J.
  Spin and fold axes X = (√3/4)(p₁ + p₂), Y = (√(3/7)/4)(11p₂ − 5p₁), so K = X² + Y².
- Measure: t* = first time the twin (θ₁ + 1e-4 rad) is 0.1 away in the 4-D gap (θ₁, θ₂, p₁, p₂). RK4, step 2 × 0.05/120 s, float64.
  Unit √(l/g) = 0.31944 s: 100 units = 31.9 s, 300 units = 95.8 s, 3000 units = 958 s.
- Saddle energies: 9.8 J (Down-Up), 29.4 J (Up-Down), 39.2 J (Up-Up). Gravity is only a unit (bit-identical under g' = s g, t' = t/√s, p' = p√s).
- Two reversing symmetries: R₁ (θ → −θ, t → −t; fixed set: the kick plane) and R₀ (p → −p, t → −t; fixed set: the release plane).

## 2. The colours: Numa's standing demand (this was failed once; never again)
The scale is navy → blue → light blue at 96 s → green at 300 s → yellow at 958 s. **Every picture must be computed long enough that all
of these colours appear**: a watch of **3000 units (958 s)**, not 100 or 300. A 100-unit picture shows only dark to middle blue and hides
the light-blue, green and yellow fringe, which is exactly the fine structure of the border. If a full 3000-unit watch costs too much, do
what run t1/t2 did: compute 300 units for all kicks, then continue to 3000 units only the kicks still together whose neighbourhood
parted (the "tail"). Say on every picture which watch it shows.
The last session's live page (`tools/fig13/gift/fractal-live.html`) made exactly this mistake: its stored layer and live watch stop at
300 units. Fix it first (section 5, task A).

## 3. Where everything is
- **Kernels and post-processing** (`tools/fig13/`):
  - `kaggle_fractal_deep.py`: main GPU kernel (versions v4 eye 4K, v5 nested border windows, t1/t2 tails to 3000 units, s1 sheet).
  - `kaggle_sweep.py`: parameter sweeps over rod-length ratio λ (lam48) and mass ratio μ (mu48), kick map and angle map.
  - `fractal_deep_post.py`: merge tails, shares, unshear, viewers.
  - `watch_viewer.py`, `watch_scale.py`: the slider viewers and colour scale.
  - `live_data.py` with `gift/fractal-live.html`: the live WebGPU page.
  - `film_sheet_data.py` with `gift/fractal-sheet.html`: the film "One line of a larger picture".
- **Notes**:
  - `notes/fig13/fractal-time/` (deep runs, R2 indexes, CPU runs).
  - `notes/fig13/master/`: the big-space experiments.
    - Scripts: overlay, slices, itinerary, winding, angle_map, shell3d.
    - Sub-folders: `bigspace/` (xperiodic, xstability, gravity_scaling, bowls3d, faces_plotly) and `plots/A–F` (68 checked plots, index
      `plots-r2-index.json`).
  - `notes/fig13/live/`: float32 precision tests.
  - `notes/fig13/ratio-study/`: the mother session's 81 maps over pendulum shapes.
- **Coordination channel**: branch `fig13-channel`, folder `notes/fig13/channel/` (findings between sessions; not for constant chatter).
- **Data**: arrays and media never go into git. They are in Cloudflare R2, bucket `phyein-usul-runs`, read at
  `https://phyeinusul.com/r2/<key>` (send a User-Agent header; no CORS header). Every stored file is listed in an `*r2-index.json` next to
  its notes. Upload with `notes/fig13/fractal-time/r2_store.py PREFIX INDEX NOTE local=rel ...`. The previous session's scratchpad is gone;
  fetch what you need from R2 by its index.
- **GPU**: Kaggle, through the REST API at `api.kaggle.com/v1/` (proxy-authenticated; never print or store a token) or the Kaggle tools.
  - Limits: at most 2 GPU sessions at once; 30 GPU hours a week, refreshed Saturday 01:00 Berlin.
  - Notebooks: `fig-13-fractal-time`, `fig-13-fractal-tail`, user `numakoudsie`.
  - Before every launch, show Numa the run card (skill kaggle-gpu-run) and wait for his yes.

## 4. What is known (results to build on; numbers are in the state file and the JSONs)
- **The eye** (kick map, 3840 × 2160, 300 units): border windows nest, 1 → 1/8 → 1/64 kg m²/s wide.
  - Tails to 958 s: border3 50.1 % → 87.3 % → 90.7 % parted at 96, 319 and 958 s.
  - The −ln law of parting holds only roughly (power law, γ ≈ 0.47–0.54).
- **The kick plane is one slice of a bigger space.** It is the mirror line (R₁) of a stack of Poincaré sections, one per energy (the
  "leaf" at 91.06 J: 95.9 % parted within 319 s, an island on the line up to 0.17 rad wide). The film shows this.
- **The X** of the eye is two families of periodic motions: in-phase (exists up to 35.9 J, stable to 22.4 J) and anti-phase (up to
  38.8 J, stable to 8.23 J). Stable kicks lie 100 % in black, unstable ones about 4 % in black.
- **The border is not the tube itinerary** (chance level 4.9 %). 91 % of black is settled winding; the blue lies on borders between
  winding families. Long blue runs separate families in 56–83 % of cases. Chaos sets in at 4.24 J.
- **Angle map** (release from rest at θ₁, θ₂): share parted below 9.8 J 19 %, 9.8–29.4 J 95 %, above 29.4 J 100 %.
- **Energy bowls**, share parted on each energy level:
  - kicks: 50 % at 9.5 J, peaking at 96 % at 22.5 J, 66 % at 59.5 J;
  - releases: 100 % from 23.5 J.
  - In 3-D (energy as height, `bigspace/bowls3d.py`, interactive `faces_plotly.py`) **the stacked faces show tree-like shapes ("Christmas
    trees") that Numa predicted**. This is the structure to study now.
- **Shape plane** (81 maps over λ and μ): the walls are universal; λ carries 75–92 % of the variation.
- **Live browser computation** works: main motion in double-single, twin as a 32-bit offset with cancellation-free difference forces.
  - Against the stored map, 300 units, border window 3: 256 of 256 same verdict, 240 of 256 identical step.
  - Plain 32-bit fails (88 % parted against 40 %).

## 5. The tasks, in order
A. **Colours first.**
   - Rebuild the live page's stored layer from the 3000-unit data (`eye_t_3000` = v4 merged with tail t1; border2/3 tails t2; key names
     in the state file and the R2 indexes) and add watches 1000 and 3000 units.
   - Live computation in the browser: run 300 units for all pixels, then continue only the undecided pixels next to parted ones to
     3000 units.
   - Redo the 3-D bowls and the plots of sets A–F that matter with the 3000-unit watch, so light blue, green and yellow appear.
   - Show Numa screenshots.
B. **The Christmas trees.** Find what they are.
   - Build the 3-D stack of energy slices properly. Put energy on the vertical axis, and on each level the kicks (and, separately, the
     releases) of that energy, in spin and fold angle coordinates.
   - Use the full colour scale at 3000 units, fine enough in energy (aim for 0.1 J steps through 0–80 J) and in angle (at least 2048 per
     ring). Use a GPU run, after a run card.
   - Measure the trees:
     - where each trunk stands (which periodic family; check the in-phase and anti-phase families and their bifurcations, and compute
       new periodic orbits by symmetric shooting with R₀ and R₁);
     - where branches start (energies, compared with 4.24, 8.23, 9.8, 22.4, 29.4, 35.9, 38.8, 39.2 J);
     - whether branch tips repeat at smaller scales (self-similarity: box-counting dimension and uncertainty exponent of the border on
       each slice);
     - whether the trees bend with the shape knobs λ and μ (use the lam48 and mu48 sweeps).
   - Literature at textbook and master's level, read whole: Strogatz, Ott (Chaos in Dynamical Systems), Lichtenberg and Lieberman,
     Meiss (Rev. Mod. Phys. 1992), Lamb and Roberts 1998, Devaney 1976, Heyl 2008, and work on bifurcation trees of periodic orbits in
     reversible Hamiltonian systems.
C. **The sweep results.** lam48 (fig-13-fractal-tail v4) and mu48 (fig-13-fractal-time v6) were running on 5 December 2026 from
   02:11 Berlin.
   - Download their outputs and store them in R2 with an index.
   - Make the animations: the eye and the angle map morphing with λ and with μ, fixed colour scale, MP4, made with the skill
     `explainer-film` (storyboard first).
D. **The triple pendulum map:** proposed, not yet approved. Ask Numa.
E. **The live page.** Add adaptive refinement at borders (compute finer only where neighbours disagree) and supersampling. Keep it off
   the site.

## 6. Rules (Numa's; they override defaults)
- Commits authored as Numa Koudsie only; no Co-Authored-By, no session links, no "generated" lines.
- Nothing goes to the site or `main` until Numa has judged it. This branch merges by squash only (its history holds about 87 MB of MP4).
- Before any workflow or multi-agent fan-out: show Numa the whole plan (agents, tasks, outputs, rough cost) and wait for his yes.
- Before any Kaggle launch: a run card and his yes. Never relaunch a failed run without a yes.
- Never use Firecrawl or other paid crawlers. Metric units. Berlin time.
- Do not message the organiser (layout) session. The channel is for findings, not constant messages.
- A data picture is a pipeline: the computation stores each number, and the display only reads it. Prove every picture three ways
  (stored value, formula recomputed, pixel read back, alpha first).
- Nothing reacts to the pointer merely crossing a figure; probes are clicked.
- Measure, don't estimate. Read primary sources whole. One empty search is a fact about that search only.
- Talk plainly. Short sentences. When wrong, say so in one line and fix it.
