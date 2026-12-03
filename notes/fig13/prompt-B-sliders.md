> **Status, 3 December 2026:** not yet started. It is kept for later and is independent of the fractal work.

# Prompt B: Fig. 13, how the chaos map changes with the pendulum's proportions (sliders, precomputed on Kaggle)

**Start this only after prompt A (the divergence-time fractal) is delivered to the user.** This prompt replaces the withdrawn
`notes/fig13/handoff-ratio-study.md`. Reuse anything you built under that handoff only after checking it against this prompt.

Repository `Numa1997/SiteTest`. Make a new branch `fig13-ratio-study` from `main`. The live site is built from `main`
(Cloudflare, about a minute after each push). Another session is rebuilding the Fig. 13 films on the branch `fig13-handoff`.
Do not touch its files (`tools/fig13/gift/`, `notes/fig13/handoff-film-rework.md`, `notes/fig13/cowork-state.md`). Never merge
`fig13-study-bundle`.

## Step 0: read, then report

Read these first, in full: `CLAUDE.md`, `AGENTS.md`, `docs/simulations/fig13-momentum-spirographs.md`, `docs/kaggle-sims.md`,
`docs/kaggelize.md`, `notes/sims/ENGINE-PROMPT.md`, `tools/fig13/chaos_map.py`, `tools/fig13/kaggle_fractal.py`,
`tools/fig13/render_fractal.py`, `public/scripts/fig13-sheet-worker.js`, and the page section `#zoom-title` of
`public/simulations/momentum-spirographs.html`. Then read the skills listed under "Skills" below. Write a state file
`notes/fig13/ratio-study/state.md` (aim, what is live, what is left, files, the user's rules) and commit it to your branch.

Then report to the user, in plain connected prose, three things:

1. The derivation below, checked by you in Wolfram Language, with any error you find.
2. The run plan: the grid of parameter values, the number of maps, and the run time worked out from the measured speed
   (2.58 × 10⁸ pendulum steps per second on two Tesla T4, `kaggle_fractal.py`, 26 November 2026). Never use a round figure.
3. A sketch of the page section, with the two slider sets.

This handoff is the go-ahead for everything else. After the report, carry on without waiting, and stop only where this file
says to stop.

## The question

Fig. 13 maps the double pendulum of two equal uniform rods (m = 1 kg, l = 1 m, g = 9.8 m/s²) over the strike (p₁, p₂)
given to it while it hangs still. Each pixel compares the pendulum with a twin whose upper rod starts turned by 1e-4 rad. Both
are integrated with RK4 at h = 0.05/120 s for 6.67 s. The value is v = clip(log(1000·d̄)/log 1000, 0, 1), where d̄ is the mean
of the 4-D gap in (θ₁, θ₂, p₁, p₂), each gap capped at 1.

The user wants to see how this map changes when the pendulum changes. Give the reader two sets of sliders and let them compare:

- **The meaningful set.** These are the dimensionless numbers the motion actually depends on: the mass ratio μ = m₂/m₁ and the
  length ratio λ = l₂/l₁, plus the two numbers of the measurement, the watch time in natural units τ = T·√(g/l₁) and the twin
  offset.
- **The redundant set.** These are m, l and g in SI units, at fixed ratios. Physically they only rescale the same motion. The
  map still changes, but for three reasons that have nothing to do with the pendulum's dynamics: the axes are in SI units, the
  watch is a fixed 6.67 s, and the map's gap adds radians to kg·m²/s. The section must show this and explain each of the three
  reasons. This is the lesson of the redundant set.

## The derivation to present (checked in Wolfram Language on 2 December 2026; check it again)

Use two uniform rods (mᵢ, lᵢ), with absolute angles θ₁ and θ₂ measured from the downward vertical.

1. The centres sit at r₁ = (l₁/2)(sin θ₁, −cos θ₁) and r₂ = l₁(sin θ₁, −cos θ₁) + (l₂/2)(sin θ₂, −cos θ₂).
   The kinetic energy is T = Σ ½mᵢ|ṙᵢ|² + Σ ½(mᵢlᵢ²/12)θ̇ᵢ².
2. The mass matrix is
   M(θ) = [[l₁²(m₁ + 3m₂)/3, ½ l₁l₂m₂ cos(θ₁ − θ₂)], [½ l₁l₂m₂ cos(θ₁ − θ₂), l₂²m₂/3]],
   and the potential energy is V = −(g/2)[l₁(m₁ + 2m₂) cos θ₁ + l₂m₂ cos θ₂].
3. A strike is a delta-function impulse. Integrated over its vanishing duration, it changes p by a finite jump and leaves θ
   unchanged. The start state is therefore (0, 0, p₁, p₂), and the strike's energy is K = ½ pᵀM(0)⁻¹p.
   For equal rods this is K = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂². Also, p₁ + p₂ equals the angular momentum about the pin.
4. **Natural units.** Measure energy in m₁gl₁, time in √(l₁/g) and momentum in m₁l₁²√(g/l₁). The Hamiltonian H/(m₁gl₁)
   then depends only on μ and λ (Wolfram: the only parameters left are {λ, μ}). So the physics is a two-parameter family.
5. The thresholds, in units of m₁gl₁, are:
   - lower rod over the top: μλ;
   - upper rod over the top with the lower one hanging: 1 + 2μ;
   - both rods upright: 1 + 2μ + μλ.
   For equal rods these are 9.8 J, 29.4 J and 39.2 J.
6. **Spin and fold, in general.** With M(0) = [[A, C], [C, B]], the angle φ = aθ₁ + (1 − a)θ₂ together with Δ = θ₂ − θ₁
   makes M diagonal exactly when a = (A + C)/(A + B + 2C). For equal rods this gives a = 11/16, M = diag(8/3, 7/96),
   p_φ = p₁ + p₂ and p_Δ = (11p₂ − 5p₁)/16. Derive the general case with symbols.
7. **The streaks.** For equal rods they lie at ±arccos √(I_f/I_s) from the spin axis, with I_s = A + B + 2C and
   I_f = A + B − 2C, which gives exactly 60°. Derive whether the same formula holds for any μ and λ, using the
   limit of very hard kicks, where gravity's energy is a small fraction of the kick's and the motion approaches that of a freely
   spinning pair of rods, which conserves both energy and angular momentum (see the skill `double-pendulum-momentum-map`). In
   all text, say "very hard kicks" and give the fraction; never write "without gravity". Then predict the streak angle
   as a function of μ and λ, and test the prediction against the computed maps. The machine with C = 0 (the lower rod hung at its
   middle) has no tie between the rods and is never chaotic, so treat it as a limiting case worth showing.

Keep every physical parameter as a symbol in the derivation and tunable in the code. Put the derivation in the lecture note
(`tools/fig13/fig13_note.html`, as a new numbered section after the existing ones), with a Wolfram Language check file next to
`tools/fig13/spin_fold_check.wl`. Let the derivation-checker and referee agents check it, and fix what they find.

## The computation: kaggelized, computed once on Kaggle, only played by the page

The page computes nothing about the pendulum. Every map is computed once on Kaggle, stored, and only shown by the page. Read how
the site already does this: `docs/kaggle-sims.md` (the line "Simulations on Kaggle", which carries results from Kaggle into the
repository) and `docs/kaggelize.md`. Follow the route the Fig. 13 fractal took (`kaggle_fractal.py`: a private notebook, arrays
kept in a private Kaggle dataset, and only the rendered pictures in the repository). If you choose the "Simulations on Kaggle"
engine instead, say which and why before starting.

- Generalise the kernel of `tools/fig13/kaggle_fractal.py` to (m₁, m₂, l₁, l₂, g) and write it as `tools/fig13/kaggle_ratio_study.py`.
  Keep its float64, RK4, twin, cap and the check of the GPU kernel against the CPU code. At μ = λ = 1 it must reproduce the
  published map `public/images/fig13/chaos-map-rods-P20.png`; check this pixel by pixel and report the largest difference.
- Draw the meaningful set on natural-unit axes, so that only the shape changes. Draw the redundant set on the published map's
  SI axes.
- Choose the grids from the run time. A first proposal: μ and λ each in {1/4, 1/2, 1, 2, 4} (25 maps), τ in three values, the
  offset in two values, and g, l and m each in about five values. Work out the time before running.
- Size limits: each map is one 1280 × 720 image of about 0.3 MB. Keep the whole set well under 24 MB in `public/`. Keep the
  arrays in a private Kaggle dataset; they never go into the repository.
- Per the user's rules: start Kaggle runs without asking again, and set up a monitor the moment each run starts (a plain wait
  loop in the session, not a scheduled task). Use one notebook per purpose, adding new versions instead of new notebooks.
  Delete test notebooks and temporary files once their results are safely stored, and report what was deleted and what kept.
  Never delete old work before the work that replaces it has been verified. Give all times in Berlin time.

## The page

Add a new section to `public/simulations/momentum-spirographs.html` (English only; the page is in `ENGLISH_ONLY` of
`tools/i18n/build.py`), with its script `public/scripts/fig13-ratios.js`:

- The precomputed maps, the two slider sets side by side, and the energy circles and predicted streak lines drawn over the
  maps from formulas, not from images.
- The page reads stored values only and computes nothing about the pendulum. Nothing reacts to the pointer merely crossing it.
- Use the house design: titles in Instrument Serif, text in IBM Plex Sans, labels in IBM Plex Mono.
- Test in Chromium at 390 px and 1440 px.
- Write the text in full sentences, in a teaching voice, for a reader who has not seen the work.

## Skills (read before the step they cover)

- Repository skills (`.claude/skills/`): `double-pendulum-momentum-map` (every checked number of this map; use it and do not
  re-derive it from memory), `physics-in-films` (twins and checks), `linear-map-animation` (straightening).
- Account skills: `kaggle-gpu-run`, `phyein-usul-kaggle-pregenerate`, `physics-simulation-toolchain`,
  `jax-differentiable-physics` (only if JAX is chosen over numba-CUDA; say which and why), `wolfram-physics`,
  `wolfram-language`, `sympy`, `phyein-usul-physics-content`, `theoretical-physicist`, `unslop`, `phyein-usul-smooth-site`,
  `phyein-usul-data-panel`, `verification-before-completion`.
- Repository agents (`.claude/agents/`, run as general agents with their file word for word): `derivation-checker`, `referee`,
  `physics-teacher`.

## Files that may change

New:
- `tools/fig13/kaggle_ratio_study.py`
- `tools/fig13/ratio_study_check.wl`
- `public/scripts/fig13-ratios.js`
- `public/images/fig13/ratios/*`
- `notes/fig13/ratio-study/*`

Changed:
- `public/simulations/momentum-spirographs.html` (the new section only)
- `tools/fig13/fig13_note.html` and the page rebuilt by `tools/fig13/build_page.py`
- `docs/simulations/fig13-momentum-spirographs.md`
- `tools/inventory.py` output (`docs/files.md`)

Nothing else.

## Finishing

1. Do all edits, trials and test runs in your workspace.
2. When the whole thing works, check it against the other sessions' work on `main` and run `npm run build`,
   `python3 tools/inventory.py` and the browser tests.
3. **Stop here. Nothing is merged or deployed until the user has seen it.** Send him screenshots at 390 px and 1440 px and a
   short screen recording of the sliders working, with the measured numbers. Wait for his yes.
   This stop overrides the standing "merge and publish without asking" rule, for this work only.
4. After his yes, merge into `main`, publish, and verify the live page.
5. Document everything on GitHub in plain words that a reader who does not program can follow.
6. Report what is live, what each slider shows, the verified numbers, and what was deleted and why.

Never write any description of the user as a person into a file.
