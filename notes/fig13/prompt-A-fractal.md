> **Status, 3 December 2026:** prompt A was carried out on the branch `fig13-fractal-time` (runs A1 and A2). It is superseded by
> `notes/fig13/fractal-time/HANDOFF-FABLE.md` on that branch.

# Prompt A: Fig. 13, the divergence-time fractal (one picture set and one MP4)

**Stop what you are doing first.** The earlier handoff `notes/fig13/handoff-ratio-study.md` is withdrawn. It asked for too much
at once. Do not continue it, and do not delete anything it produced. Write one short message listing what you built under it
(files, branches, Kaggle notebooks and datasets), then do only what this prompt asks. The slider study comes later, in a separate
prompt B, and only after this work is delivered.

## What the user wants, in one sentence

Colour every kick of the Fig. 13 momentum map by **the time its twin takes to part from it**, compute this on Kaggle, and
deliver two things: the fractal picture (PNG) and an MP4 film of it. Nothing else.

## What already exists (read these, nothing more)

- `CLAUDE.md` and `AGENTS.md`: how the user wants work done.
- `docs/simulations/fig13-momentum-spirographs.md`: the figure and its files.
- `tools/fig13/kaggle_fractal.py` and `tools/fig13/render_fractal.py`. This is your starting point. It is the same pendulum,
  kick, twin and RK4 step in numba-CUDA, float64, checked against the CPU code, and it ran on two Tesla T4 on 26 November 2026
  at a measured 2.58 × 10⁸ pendulum steps per second (private notebook `numakoudsie/fig-13-chaos-fractal-fine-and-deep`).
- Skills: `.claude/skills/double-pendulum-momentum-map` (checked numbers of this map) and `.claude/skills/explainer-film`
  (how films are built, checked and rendered); account skills `kaggle-gpu-run` and `phyein-usul-kaggle-pregenerate`.

## The measurement

- **The pendulum.** Two equal uniform rods, m = 1 kg and l = 1 m each, g = 9.8 m/s². A kick (p₁, p₂) is given while the pendulum
  hangs still, so it starts at (θ₁, θ₂, p₁, p₂) = (0, 0, p₁, p₂). This is exactly as in `kaggle_fractal.py`.
- **The twin.** The same kick, with θ₁ larger by 1e-4 rad.
- **The gap.** d(t) = √(Δθ₁² + Δθ₂² + Δp₁² + Δp₂²). This is the map's own distance, without the cap.
- **The parting time.** t* is the first time d(t) ≥ 0.1. Compute it until T_max = 100 natural time units, where one unit is
  √(l/g) = 0.3194 s, so T_max = 31.94 s. Kicks that never part within T_max are marked "never". Write t* in seconds and in
  natural units.
- **The flip time, recorded alongside at no extra cost.** In the same run, record the first time either rod passes upright
  (|θ| reaches π). This is Heyl's measure, so the picture can be compared with his.

## The runs (Kaggle only, never in your workspace)

1. **The whole map:** p₁ from −35.56 to 35.56 and p₂ from −20 to 20, at 1920 × 1080.
2. **The eye:** |p₁| ≤ 14.4 and |p₂| ≤ 8.1, at 3840 × 2160.
3. **The six nested zooms** of `kaggle_fractal.py` (same centre, widths 8 to 1/4096), at 1920 × 1080 each.

Before starting, work out the run time from the measured speed: pixels × 2 pendulums × steps ÷ 2.58 × 10⁸ per second. Say
whether stopping a pair once it has parted saves time on the GPU. Report the plan in one message, then start without waiting for
a yes. Set up a monitor the moment each run starts, using a plain wait loop in the session. Give every time in Berlin time. Use
one notebook for this purpose, adding new versions instead of new notebooks.

Keep the arrays (t*, flip time) in a private Kaggle dataset. They never go into the repository.

## Is it a fractal? Measure it before saying so

At the border between "parts within T_max" and "never parts", compute three things:

- the box-counting dimension of the border, at the eye and at each zoom;
- the uncertainty exponent, as Fig. 13 already measures it for the brightness map (0.45 there);
- Heyl's fat-fractal fit, μ(ε) = Aε^β + μ(0): report μ(0) and β.

Also show how the picture changes with T_max, at 10, 30 and 100 units. Call it a fractal only if these numbers say so, and state
them in the film.

## The deliverables

1. **PNG pictures.** The whole map, the eye, and the six zooms, coloured by log t*, with a colour bar labelled in seconds.
   "Never" is drawn in the darkest colour. Use the house night palette (`render_fractal.py`) and the house fonts. Write them to
   your workspace and send them to the user in chat.
2. **One MP4 film**, made with the skill `explainer-film`, 1920 × 1080, about 2 minutes:
   - Write its storyboard first, with the full text the viewer reads, and send it to the user. Build only after his yes.
   - The film shows: one kick and its twin parting, with t* marked on the gap graph; the eye coloured by t*; the dive through the
     six zooms; the measured dimension and exponents; how the picture grows with T_max.
   - Use full sentences in a teaching voice, for a viewer who knows some physics and nothing of this work. Never write "without
     gravity". For very hard kicks, say that gravity's energy (at most 39.2 J) is a small fraction of the kick's, and give the
     fraction.
   - Every number on screen is computed, and every check of the film passes.
   - Credit the earlier work by name, on screen and in the notes. Read each source in full before citing it:
     - J. S. Heyl, "The Double Pendulum Fractal" (2008): the same two uniform rods, started at rest over the angles, coloured by
       the time to the first flip; quasi-self-similar structure; a fat-fractal border with μ(0) ≈ 0.057.
     - C. M. Bender, J. Feinberg, D. W. Hook, D. J. Weir, "Chaotic systems in complex phase space", arXiv:0809.1975.
     - J. P. Parker, D. Goluskin, G. M. Vasil, "A study of the double pendulum using polynomial optimization",
       arXiv:2106.13518.
     - 2swap, "Double Pendulums are Chaoticn't", and its swaptube code: the momentum-space map and the twin measure.
     Say plainly what is new here: the plane of kicks instead of starting angles, and the parting of twins instead of a flip.
3. **A short report:** run times, the fractal numbers, and what was deleted afterwards and why.

## Rules

- **Nothing on the site, nothing on `main`.** The user must see the pictures and the film first. Work on the branch
  `fig13-fractal-time`, and push only the code and notes to it.
- Files that may change:
  - `tools/fig13/kaggle_fractal_time.py` (new, generalised from `kaggle_fractal.py`; leave the original untouched);
  - `tools/fig13/render_fractal_time.py` (new);
  - `tools/fig13/gift/fractal-time.html` (the film);
  - `notes/fig13/fractal-time/*` (state file, measurements, storyboard).
- Keep all parameters (threshold, T_max, offset, step) as named, tunable values. Write the code vectorised.
- Clean up test notebooks and scratch files once their results are stored, and report what was deleted and what was kept and
  why. Never delete old work before what replaces it has been verified.
- No description of the user as a person in any file.
