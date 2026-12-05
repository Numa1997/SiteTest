# Brief: the big-space plots session ("the Christmas trees")

Written 5 December 2026, about 03:30 Berlin, by the fractal-time session for the session that continues its plots. Branch `fig13-fractal-time`.

## 1. Numa's words on this direction (verbatim, in order; from the chat of 4–5 December 2026)
1. "Nope. That's not the bigger picture i meant… The image you drew at the start… should be given to a new session, with the aim of finding its major space… look at the mother session's photo…"
2. (Asked whether the 4-D reading, kick × pendulum shape, was meant): "Yes that is the picture I meant, but it is not exactly the bigger picture. It is meant to be more of a hint in one or another direction.. what do you think?"
3. "Let's experiment indeed! Produce this, And think more about other possibilities. Produce Produce Produce…"
4. "Nope. You're missing the fucking point. Look at the borders. The borders of the unsheared picture… complimentary element… Look up current literature love!"
5. "Forget p1 and p2. We can make a new kind of map… defined by the initial positions!… Pretty sure it's almost the same trajectory minus one half a lap… compute and colour map, CPU only…"
6. "You're telling me that the same energy produces different trajectories? Let's see that in 3d please… both eyes, one from momentum starts and another from thetas!"
7. "Incredible. The more the merrier. Produce more. More plots. More clarity On what you're plotting…"
8. "I salute you sir… Save the plots. Produce more, specifically more on that diabolical Kai X looking figure… why and when do they get close?… WHAT IS OUR SPACE A SUBSPACE OF??? WHAT MAKES THE BORDERS? GRAVITY? WHAT IF GRAVITY VARIED?… MORE PENDULA… STACKED DIFFERENT ENERGIES… A PYRAMID?… look up external sources, not papers… textbook level masters level non linear dynamics!"
9. "What plan for the 3d energy? I'd say it's pretty straightforward, so any plans that don't make any sense are not to be done, while those that do are all to be done!"
10. "Wow, more resolution, more tensorized and vectorized operations. Make use of GPU parallel computations… we need more computations! Make an animation that shows them moving, somehow due to a changing parameter or a set of parameters!… And better view. Use modern tools for 3d plotting. Look these up"
11. "Look up modern ways of computing fractals as well, I am very not convinced of the fractal plots you produced earlier… unfortunately not fine enough. Perhaps an in-live browser computation is what is needed…"
12. "What the fuck did i say about including as many computations as there are colours between blue and yellow! Where are the light blue, green, and yellow shades of the fractal…" **(the colour rule: section 4)**
13. "…there are Christmas trees in the 3d structure!!!!! I knew it'd look like this!!!!"
14. "FUCKING FINISH PROPERLY WHAT YOU HAVE AT HAND… ALL COMPUTATIONS HAPPENING AND HAD HAPPENED MUST BE WELL ORGANISED"
15. (5 December, the order for this session) "…do all the plots that you were just doing… Give it all the photos… Everything you have computed, all the data must be stored… The plots, you produced the 3D plot. I'm so interested and curious about it. I want to see it properly computed as soon as possible… And I'm gonna need it flipped… I want to see the tree's head in that manner and see whether there's a base somewhere. So if we keep on going, what's gonna happen? If we keep on increasing the energy, basically."

## 2. The aim
Find the big space of which the eye (the kick map) is one slice, and what makes its borders. Show it in plots that are fine, honest and
complete: every number stored, every picture painted from stored numbers, at the full colour scale. **The present focus is the
"Christmas trees" of the 3-D energy stack.**

## 3. Your first job: the 3-D tree, properly computed, flipped, extended in energy
**What the 3-D plot was.** `notes/fig13/master/bigspace/bowls3d.py` and `faces_plotly.py`. Its pictures are in
`master/bigspace/bowls-r2-index.json` and `interactive-r2-index.json`; see PLOTS.md.
- The kick plane is drawn as a "bowl": each kick (θ = 0, momenta p) stands at height = its energy K = X² + Y² on spin/fold axes, painted
  by its parting time t*.
- The release plane (spins 0) is drawn as an egg-crate landscape at height = potential energy V(θ).
- The X families are drawn on both as seams.

**Why it was not proper.**
1. It was painted from the eye at a 95.8 s watch, so no green or yellow.
2. The kick bowl stops at 60 J, because the stored eye window (28.8 × 16.2 kg m²/s) holds whole energy rings only up to about that energy.
   The release face stops at 39.2 J (both rods up, at rest).
3. It used every 16th kick.

**What to compute.**
- Kicks on energy rings: E from 0 to at least 200 J, every 0.1 J (coarser above 80 J if needed); on each ring the spin-and-fold angle φ
  at ≥ 2048 points: X = √E cos φ, Y = √E sin φ.
  - p from the inverse: p₁ = (11X − √7 Y)/(4√3), p₂ = (5X + √7 Y)/(4√3).
  - Check: K(p) = E to 1e-12.
- t* with the full colour: every start to 300 units, then the starts still together within 8 grid points of a parted one on to 3000
  units (958 s). This is the tail method of runs t1 and t2.
- **As soon as possible, on the CPU first** (numba, all cores), as a preview: E 0–200 J in 0.5 J steps × 512 angles, to 100 then 300 units.
  Measure the time on a slice first; the CPU here does about 3e7 RK4 steps a second on 4 cores. Show Numa the preview.
- Then the full run on Kaggle's GPU: a new job kind in `tools/fig13/kaggle_fractal_deep.py`, smoke-tested with the CUDA simulator, a run
  card shown to Numa, and his yes.
  - Two T4 GPUs give about 5.2e8 pendulum steps a second.
  - The GPU slots are taken by the λ and μ sweeps until about 06:15 Berlin on 5 December (see RUNS.md).
- The same for the release face, extended above 39.2 J: starts with angles θ and a shared extra kinetic energy are needed. Propose
  a definition to Numa first.

**How to show it.**
- Energy up and energy down (the flip Numa asked for: the tree's head on top, then look for a base).
- Views:
  - PyVista off-screen (needs `apt-get install libosmesa6 libegl1` and `pip install imageio imageio-ffmpeg`): stills and a turntable MP4;
  - an interactive Plotly page;
  - slices from above.
- Mark the reference energies: 4.24 (chaos onset), 8.23, 9.8, 22.4, 29.4, 35.9, 38.8 and 39.2 J.
- **The question to answer:** as the energy rises, what happens? Plot the share parted against energy, to 200 J and beyond.
  - **Inference to test, not yet a fact:** at high energy both rods spin over the top and the motion approaches free rotation, which is
    nearly integrable. The parted share may then fall, giving the tree a base.
  - The stored share already falls from 96 % at 22.5 J to 66 % at 59.5 J (`master/bigspace/share_vs_energy.json`).

## 4. The colour rule (standing; failed once, never again)
- The scale runs navy 0.3 s → blue 3 s → mid blue 20 s → light blue 96 s → green 300 s → yellow 958 s (`tools/fig13/watch_scale.py`).
- Watch every picture to 3000 units (958 s), with the tail method where needed, and say the watch on the picture.
- The λ/μ sweeps watched only 100 units, so their frames stop at mid blue.

## 5. What was plotted so far, and where it is
**Everything is listed in `notes/fig13/PLOTS.md`** (325 pictures, films and pages, with links) and **`notes/fig13/RUNS.md`** (every
computation and the R2 index of its arrays).

| Set | Script(s) | What | Pictures (index) |
|---|---|---|---|
| Overlay of the 81 shapes | `master/overlay.py`, `slices.py` | walls universal; λ the main knob | `master/plots-r2-index.json` |
| Itinerary, winding | `master/itinerary.py`, `winding.py` | the border is not the tube itinerary; blue separates winding families | same |
| Angle map | `master/angle_map.py` | releases from rest; parted share by energy band | same |
| Energy shell 3-D | `master/shell3d.py` | the 8 J shell | `runs/r2/derived-shell3d.json` |
| A energy anatomy | `master/plots/A-energy-anatomy/` | chaos onset 4.24 J | `master/plots/plots-r2-index.json` |
| B families | `master/plots/B-families/` | long blue runs separate families 56–83 % | same |
| C shells 3-D | `master/plots/C-shells-3d/` | energy shells in 3-D | same |
| D itinerary | `master/plots/D-itinerary/` | | same |
| E border law | `master/plots/E-border-law/` | −ln law rough, power law γ ≈ 0.47–0.54 | same |
| F shape plane | `master/plots/F-shape-plane/` | λ carries 75–92 % of the variation | same |
| The X | `master/bigspace/xperiodic.py`, `xstability.py` | two periodic families; stable kicks all black | `master/bigspace/plots-r2-index.json`, `runs/r2/derived-bigspaceX.json` |
| Gravity | `master/bigspace/gravity_scaling.py` | gravity is a unit | in the note |
| **The two faces / bowls (the trees)** | `master/bigspace/bowls3d.py`, `faces_plotly.py` | kick bowl and release landscape in 3-D; share against energy | `master/bigspace/bowls-r2-index.json`, `interactive-r2-index.json` |
| Leaf | `fractal-time/deep/leaf.py` | Poincaré section at 91 J | `runs/r2/derived-leaf.json` |
| Deep pictures | painters | eye, border windows, 300 vs 3000 units | `runs/r2/pictures-deep.json` |
| Everything else | — | contact sheets, look checks, film stills, proofs | `runs/r2/pictures-misc.json` |

Working notes: `master/what-is-the-big-space.md`, `master/README.md`. The A–F scripts read arrays from R2 (indexes in RUNS.md).

## 6. Running now (5 December 2026, 03:30 Berlin)
- **λ and μ sweeps** on Kaggle (`fig-13-fractal-tail` v4 = lam48, `fig-13-fractal-time` v6 = mu48), launched 02:11 Berlin, 4 h budget:
  48 shapes each, kick and angle maps, 100 units.
  - The fractal-time session processes them with `tools/fig13/sweep_post.py` and records the result in RUNS.md.
  - If RUNS.md shows them unprocessed after 07:00 Berlin, do it yourself: `download`, `check`, `store`, `paint`, `film`, `stack`.
  - Their 3-D stack over the shape parameter is the second kind of tree to look at.

## 7. Rules (Numa's; full text in CLAUDE.md and the state files)
- Read `CLAUDE.md` first.
- Keep `notes/fig13/bigstructure/state.md` current: commit and push it at every step.
- Add each computation to RUNS.md. Store every array and picture in R2 with `notes/fig13/fractal-time/r2_store.py` (or
  `notes/fig13/runs/store_all.py`), then run `notes/fig13/runs/gallery.py`. Never leave anything only in a scratchpad.
- Commits are authored as Numa Koudsie only: no Co-Authored-By line, no session line.
- Nothing goes on the site or `main`.
- Before any workflow or multi-agent fan-out, and before any Kaggle launch: show Numa the full plan or run card and wait for his yes.
- Never use Firecrawl or other paid crawlers. Use metric units and Berlin time.
- Do not message the organiser (layout) session.
- Prove every picture: the stored value, the formula recomputed from stored inputs, and the pixel read back (alpha first).
- Talk plainly.
