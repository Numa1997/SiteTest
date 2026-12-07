# Daughter session: everything it did (Fig. 13, the big space of kicks)

The big-structure plots session ("the Christmas trees"), branch `fig13-fractal-time`, 5 and 6 December 2026. Written 6 December 2026 for
the organiser session. Nothing here is on `main` or the site. Full running log: `notes/fig13/bigstructure/state.md`. Brief: `notes/fig13/bigstructure/BRIEF.md`.

## 1. Aim
The kick map of Fig. 13 shows one energy at a time. This session stacked the kick maps of every energy into one 3-D object, the "Christmas
tree", and asked: **what happens as the kick energy rises?** It computed kicks on whole energy rings from 0 to 600 J, coloured by the
parting time t* watched to 958 s and shown flipped. It then zoomed into the tree's borders to look for the fractal, and tested that
claim against controls. On Numa's questions it also made four explanatory films: two crowds at one energy, the breathing ellipse, the
fixed dome, and what a trajectory is.

## 2. The physics shared by every run
- **Machine and parting test:** the same as the mother's (section 2 of `../mother/INDEX.md`): equal uniform rods, m = 1 kg, l = 1 m,
  g = 9.8 m/s²; twin θ₁ + 1e-4 rad; gap 0.1; RK4 in float64.
- **Step:** 2h = 0.8333 ms in every run here.
- **Watches:** 300 units = 95.8 s for every start. The tail then follows the starts not yet parted to 3000 units = 958 s:
  - r1, z1, z2 followed only the unparted starts that have a parted start within 8 grid points;
  - z3 and z4 (`tail_all`) followed every unparted start.
- **Kick on a ring:** the spin/fold axes X = (√3/4)(p₁ + p₂) and Y = (√(3/7)/4)(11p₂ − 5p₁) make the kick energy K = X² + Y². A ring of
  energy E and angle φ is X = √E cos φ, Y = √E sin φ. The inverse is p₁ = (11X − √7Y)/(4√3), p₂ = (5X + √7Y)/(4√3). Every run checks
  K(p) = E, to 1e-15 on the GPU runs.
- **Colour:** `tools/fig13/watch_scale.py` (warm scale; black = not parted within the watch). Contrast views rank-colour t* within one
  window and say so on the picture.

## 3. Computations (every number: `notes/fig13/RUNS.md`; R2 indexes in `notes/fig13/runs/r2/` unless stated)
| Run | Where | What | Result in one line | R2 index |
|---|---|---|---|---|
| CPU preview | container CPU (numba) | rings 0–200 J every 0.5 J × 512 angles, tail to 958 s | the tree: head at 5–10 J, crown widest at 40–50 J, four thin trunks to 200 J; same verdict as the GPU eye on 99.1 % of 79,872 shared starts | `notes/fig13/bigstructure/rings-preview-r2-index.json` (+ red repaint `rings-preview-red-r2-index.json`) |
| CPU zoom 1 | container CPU | E 85–135 J × φ 38–58°, 400 × 640 | pass A stored; tail lost to a container restart, replaced by z1 | `notes/fig13/bigstructure/zoom1-r2-index.json` |
| r1 | Kaggle GPU `fig-13-fractal-time` v7 | rings 0–200 J every 0.1 J and 200.5–600 J every 0.5 J × 2048 angles (5.7 million starts) | share of a ring parting within 958 s: 96 % at 22.5 J, 50 % at 80 J, 8.4 % at 200 J, 4.3 % at 600 J, still falling | `kaggle-r1.json`, pictures `kaggle-r1-pictures.json`, 3-D `kaggle-r1-3d.json` |
| z1 | Kaggle `fig-13-fractal-tail` v6 | fingers left of the 60° trunk, E 85–135 J × φ 38–58°, 1200 × 1920 | fingers split into thinner fingers with pale late-parting fringes | `kaggle-z1.json` |
| z2 | Kaggle v7 | most mixed block of z1, 1920 × 3072 | colour compressed (t* 21–585 s); the 8-point tail was too narrow, so some black may be unfollowed | `kaggle-z2.json` |
| z3 | Kaggle v8 | right edge of the calm tree island, E 25–36 J × φ 88.5–97.5°, 1100 × 1800, every unparted start to 958 s | 54.5 % parted within 95.8 s, 47,491 more by 958 s; fractal test below | `kaggle-z3.json`, tests `z3-fractal-tests.json` |
| z4 | Kaggle `fig-13-fractal-tail` v10 | 10× finer than z3 in its most mixed block: E 32.155–33.254 J × φ 94.3525–95.252°, 1100 × 1800, every unparted start to 958 s | z3's noise-like pixels resolve into straight stripes of many widths; same verdict as z3 on all 19,800 shared starts; f(k) of z3 and z4 join into one power law | `kaggle-z4.json` |
| analysis | container, stored arrays only | `fractal_tests.py` on z3; `falloff_fit.py` on r1 shares | below | `z3-fractal-tests.json`; `notes/fig13/bigstructure/falloff_fit.json` |

## 4. Films (rendered on Kaggle CPU with Playwright, each with numeric checks, stills and an MP4; none judged by Numa, none on the site)
| Film | Page | Length | Teaches | Stored (index) |
|---|---|---|---|---|
| Two crowds at one energy | `tools/fig13/gift/crowds.html` (data `crowds.json` from `crowds_data.py`) | 80 s | a calm crowd (φ 80.86°, never parts) and a wild crowd (φ 21.09°, t* 3.364 s) at 40 J; the calm crowd's spread grows linearly, the wild one's exponentially | `films-crowds-ellipse.json` |
| The breathing ellipse | `tools/fig13/gift/ellipse.html` | 49 s | why the momentum ellipse K = const wiggles: energy moves between motion and height, so it is not conserved alone | `films-crowds-ellipse.json` |
| The fixed dome | `tools/fig13/gift/dome.html` | 78 s | momenta drawn on axes rebuilt at each instant so motion energy = X² + Y²; with Z = √V the state lies on the fixed dome X² + Y² + Z² = E | `films-fixed-dome.json` |
| What a trajectory is (v2) | `tools/fig13/gift/trajectory.html` | 160 s, 12 scenes | the four numbers in time, motion plus height, the dome, calm vs wild: a calm kick covers 2.8 % of the dome in 60 s, a wild one 69.1 %; 23/23 checks pass | `films-what-a-trajectory-is-v2.json` (v1: `…-v1.json`, superseded) |
| Islands in a sea (SUPERSEDED) | `tools/fig13/gift/islands.html` | 199 s | strobe, islands and sea, doughnut, Jacobi metric, curvature, swing; its errors V1–V7 are listed in `notes/fig13/collection/islands-film/VERIFICATION.md` | `films-islands.json` |
| **One pendulum, one ruler** (7 Dec) | `tools/fig13/gift/islands-combined.html` (data from `kaggle_islands_film_data.py`) | 365 s, 23 scenes | ellipse + dome + islands combined and corrected: momenta defined, the ellipse breathes (height shrinks, folding rocks ±22.5°), the dome, two islands (forward and backward spins), the Jacobi metric derived (light, Maupertuis, geodesic, the ellipse as its unit circle), curvature, why islands hold (a steady 2.716 Hz beat, Floquet trace 0.40) | `films-combined.json` |
| 3-D tree | `notes/fig13/bigstructure/tree_pyvista.py`, `plotly_rings.py` | 24 s turntable + interactive HTML | the flipped energy stack 0–200 J and 0–600 J, eased camera | `kaggle-r1-3d.json` |

## 5. Tools (one line each)
- `tools/fig13/kaggle_fractal_deep.py`: the shared Kaggle kernel. This session added the job kind `rings` (`ring_kicks`, `tail_select`,
  `phi_deg` windows, `tail_all`, the uncertainty fraction stored in `_B.json`) and the versions r1, z1–z4.
- `tools/fig13/kaggle_film_launch.py` + `kaggle_film_render.py`: pack a film page with its data and fonts and render it on a Kaggle CPU
  notebook (checks, stills, MP4).
- `notes/fig13/bigstructure/rings_cpu.py`: the numba CPU version, with modes `time`, `A` (rings), `W` (window) and `B` (tail).
- `notes/fig13/bigstructure/paint_rings.py`, `paint_window.py`: paint stored arrays. Each start is pasted as a whole block with a read-back
  JSON. `EQ=1` gives the contrast view; `TAIL_ALL=1` gives the watch label.
- `notes/fig13/bigstructure/tree_pyvista.py`, `plotly_rings.py`: 3-D views and the turntable.
- `notes/fig13/bigstructure/crosscheck_eye.py`: preview against the GPU eye. `freelimit.py`: the gravity-free separatrix.
- `notes/fig13/bigstructure/fractal_tests.py`: the uncertainty fraction along and across the strands, the cut dimension and watch
  dependence, each first validated on synthetic controls. `falloff_fit.py`: the high-energy fall-off.
- Shared: `notes/fig13/fractal-time/r2_store.py` and `notes/fig13/runs/gallery.py`.

## 6. Findings
- **Fact: the tree.** Stacked by energy, the not-parted (black) kicks form a tree.
  - Below about 5 J almost nothing parts.
  - The parted share peaks at 96 % near 22.5 J.
  - Above that, the parted kicks thin to four trunks that run on to 600 J.
  - Handle: `RUNS.md` rows CPU preview and r1; `kaggle-r1-pictures.json`.
- **Fact: the trunks sit on the gravity-free separatrix.** With gravity off, a kick's fold angle either swings or turns over. The border
  between the two is at cos²φ = (A + B − 2C)/(A + B + 2C) = 1/4, i.e. φ = 60°, 120°, 240°, 300°. The parted kicks at 150–200 J sit at
  mean φ = 61.3°, 120.2°, 241.3°, 300.2°. Handle: `notes/fig13/bigstructure/freelimit.py`; `state.md`, entry 05:05.
- **Inference: why.** At high energy, gravity is a small push on a regular machine, so chaos survives only in a thin layer around that
  separatrix (the KAM picture). The chaotic share should then go to zero. There is no singularity.
- **Fact: the fall-off.** The share parting within 958 s falls from 8.4 % at 200 J to 4.3 % at 600 J. On 150–600 J the best of three fits
  is s = 0.036 + 487·E^(−1.73) (rms 0.0032; a pure power law gives 0.0045, an exponential 0.0075).
  - Tested 6 Dec (`shear_test.json`): the ratio t(0.1)/t(0.01) is 1.5 for exponential growth and 10 for linear drift; at 500–600 J the median is 2.1 and 18 % are shear-like, so ≈ 82 % of the floor is chaos (≈ 3.5 % of a ring at 600 J). Earlier guess, kept for the record: the 3.6 % "floor" may be twins parting by shear rather than by chaos. On a regular motion the 1e-4 offset changes
    the frequency slightly, and at about 25 rad/s that drifts about 2 rad in 958 s, which is more than the 0.1 gap.
  - Handle: `notes/fig13/bigstructure/falloff_fit.json`.
- **Fact: is the island border fractal? (z3, revised 6 Dec with controls)**
  - The local slope of the uncertainty fraction f(k) across the strands is flat at 0.39–0.47 only for k = 1…16 pixels (1.2 decades). It is
    the same within ±0.05 at watches of 31.9, 95.8, 319 and 958 s.
  - Controls show that a fit over the whole range can be faked by 60 smooth random stripes (α = 0.34) or by smooth stripes plus 0.5 % noise
    (α = 0.71). The flat local slope rules both out.
  - The structure is not cleanly "Cantor × line": flips along the strands are only 2–3 times rarer than across, with the same exponent.
  - α ≈ 0.43 and the cut dimension D_cut ≈ 0.4 do not satisfy α = 1 − D_cut. That gap is unresolved.
  - Verdict after z3 alone: D ≈ 1.55 ± 0.1, suggested, not proven. Handle: `z3-fractal-tests.json`.
  - **z4 (6 Dec), the decisive test:** ten times finer in z3's most mixed block. The flip share f(k) of z3 and z4 lies on one power law: along φ α ≈ 0.47 from 0.1 to 30 z3 pixels (2.5 decades), along E α ≈ 0.40 until f saturates. So the border is fractal over at least 2.5 decades: **D = 2 − α ≈ 1.55 ± 0.05** (Fact: `kaggle-z4.json`, pictures `z3z4_join.png`, `z4_fractal_tests.json`). Cut dimension (6 Dec, `cut_resolution.py`, validated on Cantor 0.615 vs 0.631 and smooth stripes): switches on a fixed cut against grid step give D_cut 0.57 along E and 0.52 along φ, matching 1 − α (0.60, 0.53); the earlier gap was a biased estimator. The border is a stack of straight stripes of many widths, a fractal that looks straight.
- **Fact: fractals can look straight.** The Cantor-strips control is made of straight parallel stripes, yet any cut across them has
  dimension 0.631: the roughness is in how the stripes are spaced, not in their shape. Handle: `fractal_tests.py`, the function `cantor_strips`.
- **Fact: a calm trajectory keeps to a groove; a wild one roams.** At 40 J a calm kick covers 2.8 % of the energy dome in 60 s and a wild one
  69.1 %. The energy is kept to 9.1e-6 J. Handle: `films-what-a-trajectory-is-v2.json`, the file `checks.json`.
- **Fact: the momentum ellipse is not fixed.** Motion energy alone changes as energy moves into height; only the dome X² + Y² + Z² = E is
  fixed. Two moments with nearly the same p (0.052 kg m²/s apart) have motion energies 9.8 J apart. Handle: the same `checks.json`, caption 5.
- **Inference: can the map predict a system whose energy changes?**
  - Yes for slow changes of regular (black) motions: they keep their action and slide along their family.
  - No for chaotic motions, or for pushes longer than a few parting times (about 25 s at the median): there the map gives odds, not a path.

## 7. Open items, and what waits for Numa's yes
1. **z4: done 6 Dec** (see section 6). Was: When it finishes:
   - download the output of `fig-13-fractal-tail` v9 first (the notebook keeps only its latest version's output);
   - check GPU = processor and K = E, and the agreement with z3 on the shared starts;
   - store it in R2 as `runs/r2/kaggle-z4.json`, paint it with read-back, and run `fractal_tests.py` on it;
   - update the RUNS row, `state.md`, this index and `PLOTS.md`;
   - tell Numa and the mother whether the flat slope continues. The z3 verdict may change.
2. **Done 7 Dec:** the ellipse and dome films are superseded by "One pendulum, one ruler" (sent 7 Dec, waiting for Numa's verdict). Old defects, now moot:
   - dome, scene 1: the p₂² label overlaps the panel title;
   - ellipse, scene 3: the blue trail is hard to see.
3. **Needs Numa's yes:**
   - the mother's trunk-edge window (960 × 540 at 100–150 J, tail to 958 s), on a notebook other than z4's;
   - rings above 600 J: handed to the session "Fig. 13: the edges of the Christmas tree" (7 Dec, brief `notes/fig13/handoff/2026-12-07-tree-edges-prompt.md`);
   - the Jacobi-metric picture: done (topology run and the combined film).
4. **Shear test of the high-energy floor** (stored r1 gap checkpoints; analysis only).
5. **Third proof leg of the CPU preview:** re-integrate about 10 stored starts. A small run, on Kaggle by Numa's rule.
6. **Docs: done 7 Dec for this session's newer files** (rules in `inventory.py` for the combined film, islands film, topology, control and film-data kernels; section in `docs/simulations/fig13-fractal-time.md`). Earlier note: `python3 tools/inventory.py --check` lists 35 undescribed files under `tools/fig13/`. Nine are this
   session's: `kaggle_fractal_deep.py`, `kaggle_film_launch.py`, `kaggle_film_render.py`, `gift/crowds.html`, `crowds.json`,
   `crowds_data.py`, `dome.html`, `ellipse.html`, `trajectory.html`. `inventory.py` is shared, so I left it untouched.

## 8. Suggested content for the subpage (for the organiser; Numa decides)
1. **What a trajectory is** (film v2): the four numbers, energy split into motion and height, the fixed dome. This is the ground the rest stands on.
2. **The Christmas tree:** the flipped energy stack (3-D turntable and interactive view), with the share-against-energy curve beside it.
3. **Why the tree ends in four trunks:** the gravity-free separatrix at 60°, 120°, 240° and 300°, and the fall-off to 600 J with its caveat.
4. **Calm against wild** (the crowds film, and scenes 9–12 of the trajectory film): a groove against a roaming path.
5. **Zooming into a border:** z1 → z3 (→ z4). Show the fractal test with its controls and say plainly what is shown and what is not.
   Include "fractals can look straight" with the Cantor-strips picture.
6. **How we know:** K = E, GPU = processor, read-backs, the controls, and the data links.

## 9. Islands, control and the combined film (6–7 December 2026)
- Topology at 40 J (`fig-13-topology` v3): 37 island and 253 sea motions on the strobe; top island A (lower rod spins forward, holds the calm
  kick), bottom island B (lower rod spins backwards, −2.66 turns/s, phase-locked).
- Why islands hold (measured, replaces the withdrawn "nothing pumps the swing"): the calm path is on saddles 57 % of the time and its swing is
  pushed from −164 to +265 s⁻², but 97 % of that push comes at one beat (2.716 Hz, the lower rod's turn rate); Floquet trace over one turn
  0.40, so neighbours stay bounded. The sea has no beat (27 % in its strongest lines).
- Control (`fig-13-control` v3): 35 of 336 tries caught and held on island B; none without the entry kick. Withdrawn: "cheaper than a
  direct kick" (no one-kick route exists from the calm state; counting failures a success costs 10.7). v4 (wrapped twin, energy restored per
  landing, 2400 s hold, fair costs) run on 7 Dec.
- Every correction and its command: `notes/fig13/collection/islands-film/VERIFICATION.md`; storyboard and as-built notes: `STORYBOARD.md`.
