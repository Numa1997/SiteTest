# Storyboard: "The watch runs" (Fig. 13, growth film)

Written 6 December 2026 by the mother session, following the skill `film-storyboard`. Built the same day as
`tools/fig13/gift/fractal-watch.html` (data `tools/fig13/film_watch_data.py`, R2 index `notes/fig13/runs/r2/film-watch.json`); scenes 1 and 10
were lengthened to 5.5 s (reading time), so the film runs 137 s. The film counts the starts it shows (one per pixel), so its wall shares are
those of the left-swinging half: 24.6 % at 10 s, 33.5 % at 958 s. Every number below was read from
stored arrays on 6 December 2026 (the command is at the end), never from a picture.

The film's one idea: **a map of chaos can be grown, second by second.** We run one stopwatch hand across every kick at once and light
each kick at the moment its two twins part. The fast chaos appears first, then the slow fringes creep along the edges of the calm islands.

## 1. The objects, each defined once

| Object | Definition | Units |
|---|---|---|
| The pendulum | two equal uniform rods, 1 m and 1 kg each, joined end to end, hanging from a fixed pin; g = 9.8 m/s² | — |
| The angles θ₁, θ₂ | each rod's angle from straight down | rad |
| The kick | both rods start straight down and are given spin at once; the spins are named by the two angular momenta p₁ (upper) and p₂ (lower) | kg m²/s |
| The energy E | the kinetic energy the kick gives: E = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂² | J |
| The twin | a second pendulum, kicked the same, whose upper rod starts 1e-4 rad further round: 0.1 mm at the rod's end | rad |
| The gap | the distance between the pendulum and its twin in their state (θ₁, θ₂, p₁, p₂): √(Δθ₁² + Δθ₂² + Δp₁² + Δp₂²) | mixed, dimensionless as used |
| The parting time t* | the first time the gap reaches 0.1, i.e. 1000 times its start | s |
| The kick map | one point per kick, p₁ across, p₂ up; colour = t*; black = not parted within the watch (958 s) | — |
| The colour scale | `tools/fig13/watch_scale.py`: dark red 0.3 s → red 3 s → orange 20 s → amber 96 s → light amber 300 s → pale yellow 958 s, even steps in log t* | — |
| The hand T | the film's clock: a kick is lit only if t* ≤ T. T runs from 0.3 s to 958 s | s |
| The wall | the half of the kick map where the upper rod swings left at the kick, redrawn with p₂ across and E up; each oval of equal energy in the kick map becomes one row | p₂, J |
| The floor (the leaf) | every motion with energy 91.06 J, flashed each time the upper rod passes straight down swinging left; θ₂ across, p₂ up | rad, kg m²/s |

## 2. The mathematics, and why it is the right mathematics

**Why a stopwatch measures chaos.** Near any motion, a small gap grows like money at compound interest: each second multiplies it by the
same factor. So gap(t) ≈ 1e-4 · e^(σt), where σ (per second) is the local growth rate, the finite-time Lyapunov exponent. Setting the gap to 0.1
gives

    0.1 = 1e-4 · e^(σ t*)   ⇒   t* = ln(1000) / σ ≈ 6.9 / σ.

So the parting time is the inverse of the growth rate: dark red means the twins tear apart fast, pale yellow means they drift apart slowly,
black means no growth that we could see in 958 s. This is the same field the FTLE maps of fluid mechanics show (Shadden's notes, cited in the
skill `chaos-computation`), read the other way round: they fix the time and measure the stretch, we fix the stretch and measure the time.
(Inference, not yet checked kick by kick; the check is to compute σ along a few probe kicks.)

**Why the hand moves in equal ratios, not equal seconds.** One doubling of the gap costs ln 2 / σ seconds. A hand that multiplies T by the
same factor each frame (T = 0.3 · (958/0.3)^(f/F) s for frame f of F) therefore spends equal screen time on equal ratios of t*, which is
exactly how the colour scale is built. A hand running in equal seconds would show the first 10 s in a flash and then 900 s of almost nothing.

**Why the wall and the floor are the same space.** For a kick (p₁, p₂) the energy is E(p₁, p₂). Given p₂ and E, the two kicks are
p₁ = 1.5 p₂ ∓ (7/12)√((24/7)E − (36/7)p₂²); the minus root swings the upper rod left. So the left-swinging half of the kick map is the set
(θ₂ = 0, p₂, E): a wall standing in the space (θ₂, p₂, E). The leaf at 91.06 J is the horizontal floor at that height, and the two meet on one
line: the wall's 91 J row is the floor's middle line θ₂ = 0. Measured: the same verdict on 98.0 to 98.2 % of the line
(`tools/fig13/wall_data.py`, `data.json` key `leaf_vs_wall`).

**What the fringes measure.** At the edge of the black tree island (runs z3 and z4, the daughter session's measurement), the fraction
of kicks whose verdict flips under a nudge of size ε falls like ε^α with α ≈ 0.47 over 2.5 decades. So making the start 100 times more
precise cuts the risk of a wrong forecast only about 9 times (100^0.47 ≈ 8.7), and the border's box dimension is D = 2 − α ≈ 1.55 ± 0.05:
more than a line, less than an area. Open: the cut dimension is not flat, so α = 1 − D_cut is not met; the film states D with that caveat.

## 3. Applications (where "how long until a forecast fails" is the question)

These are context for scene 16. Each is a source to read in full before the caption is final.
- Weather: the same exponential growth of small errors limits day-to-day forecasts to about two weeks (Lorenz 1969; Zhang et al. 2019,
  J. Atmos. Sci., "What is the predictability limit of midlatitude weather?").
- Asteroids and planets: orbits have Lyapunov times; some asteroids are chaotic yet stay in place for ages ("stable chaos",
  Milani and Nobili 1992, Nature).
- Spills in the sea: ridges of FTLE maps mark where floating oil splits or gathers (Olascoaga and Haller 2012, PNAS, on the Deepwater
  Horizon spill).
- Machines with linked arms (robot arms, cranes, a gymnast on a bar): the double pendulum is their simplest model; where the map is black,
  a controller has time to act.

## 4. The scenes

17 scenes, 136 s. Captions: kicker, a title of at most six words, one sentence of at most 28 words. Readout: one mono line.

| # | Kicker | Title | On screen | Sentence | Readout | s |
|---|---|---|---|---|---|---|
| 1 | ONE PENDULUM | Two rods, hanging still | the pendulum, large, centred | Two equal rods, one metre and one kilogram each, hang from a pin. Nothing moves yet. | `θ₁ = 0  θ₂ = 0` | 4.5 |
| 2 | THE KICK | One kick, two numbers | two curved arrows on the rods, labelled p₁, p₂ | A sudden blow sets both rods spinning. How hard each spins is one number: its angular momentum. | `p₁ = −6.0  p₂ = 2.0 kg m²/s` | 6.5 |
| 3 | ITS ENERGY | The kick carries energy | a bar fills to E | The kick's energy depends on both spins and on how they pull on each other through the joint. | `E = 75.4 J` (from p₁, p₂ by the formula) | 6 |
| 4 | THE TWIN | A copy, a hair apart | a faint twin drawn over the pendulum; a zoom shows 0.1 mm at the tip | A twin gets the same kick, but its upper rod starts a tenth of a millimetre further round. | `Δθ₁ = 0.0001 rad` | 6 |
| 5 | THE GAP | Watch the hair grow | both swing; a small log plot of the gap beside them | We measure how far apart the two are, in angles and spins together. Watch it grow. | `gap = 1.0e-4 → …` live | 10 |
| 6 | THE PARTING | A stopwatch stops | the gap reaches 0.1; a stopwatch freezes; the point takes its colour | When the gap is a thousand times its start, the twins have parted. That moment is the kick's parting time. | `t* = 5.99 s` (stored) | 7 |
| 7 | WHY TIME | Fast growth, short time | the log plot becomes a straight line; its slope is drawn | On a log scale the gap climbs a straight line. The steeper it climbs, the sooner the twins part. | `t* = 6.9 / slope` | 9 |
| 8 | A CALM KICK | Same energy, no parting | a second kick of the same 75.4 J; the gap wobbles but never reaches 0.1 | Kick the rods the other way, with the same energy, and the twins stay side by side for sixteen minutes. | `p₁ = 4.0  p₂ = −3.0   t* > 958 s` | 9 |
| 9 | EVERY KICK | One point per kick | axes p₁, p₂ draw; the two examples land as points; the full map fades in | Do this for 8.3 million kicks and colour each by its parting time. Black: never parted. | `8,294,400 kicks` | 8 |
| 10 | THE HAND | Start the clock again | the map goes black; a clock hand appears | Now hide everything and light each kick only once our clock passes its parting time. | `T = 0.3 s   lit 0.00 %` | 5 |
| 11 | THE FIRST SECONDS | Chaos appears in threads | T runs 0.3 → 3 s; dark red specks, then threads | In the first three seconds, five kicks in a hundred part. They lie on thin threads, not at random. | `T = 3 s   lit 4.7 %` | 9 |
| 12 | TEN SECONDS | Most chaos is fast | T runs 3 → 10 s; the threads widen into sheets | By ten seconds a third of all kicks have parted. Almost all the chaos there is, is quick. | `T = 10 s   lit 31.0 %` | 8 |
| 13 | THE SLOW FRINGE | The edges come last | T runs 10 → 958 s; amber and yellow creep along the black islands | The last kicks to part hug the edges of the calm islands. There, a hair decides, but slowly. | `T = 958 s   lit 42.1 %` | 12 |
| 14 | THE WALL | Energy up, the same story | the left-swinging half bends into the wall (p₂ across, E up); the hand runs again | Turn each oval of equal energy into a row. On this wall the hand lights the same threads, then fringes. | `T = 10 s 24.6 % … 958 s 33.5 %` (left half, as shown) | 12 |
| 15 | THE FLOOR | One energy, seen from above | the floor at 91.06 J slides in under the wall; their shared line glows; the hand runs once more | At one energy the map lies flat. Its middle line is the wall's row: 98 % same verdict. | `T = 10 s 44.7 % … 319 s 95.9 %` | 12 |
| 16 | WHY IT MATTERS | How long a forecast lasts | four small pictures: a weather map, an asteroid orbit, an oil slick, a robot arm | Every forecast fails once its small errors have grown. This map says, kick by kick, how long that takes. | — | 9 |
| 17 | AND BACK | The whole map, at rest | the hand returns to 958 s; the eye; the pendulum | Nothing was added or removed: the same stored map, shown in the order the twins part. | `958 s  42.1 %` | 6.5 |

Total: 4.5 + 6.5 + 6 + 6 + 10 + 7 + 9 + 9 + 8 + 5 + 9 + 8 + 12 + 12 + 12 + 9 + 6.5 = 136 s.

Timing check (skill rule: at least 0.24 s per word + 1.5 s): the longest sentence (scene 6, 23 words) needs 7.0 s; scene 6 has 7 s. Every
other scene has more than its minimum.

## 5. Data each scene reads (all stored, nothing recomputed for display)

| Scenes | Array | R2 index |
|---|---|---|
| 5–8 (examples) | twin trajectories integrated in the page (RK4, step 0.05/120 s), started from two stored probe kicks; their t* must equal the stored t* | `kaggle-v4.json`, `kaggle-t1.json` |
| 9–13 | the eye, t* to 958 s, 3840 × 2160: `eye_t_3000.npy` | `derived-deep.json` |
| 14 | the wall from run r1 (`F_R1_rings200_tstar_s.npy`, rings every 0.1 J to 200 J), painted by `tools/fig13/wall_data.py` | `kaggle-r1.json`, `film-wall.json` |
| 15 | the leaf at 91.06 J, t* to 319 s: `sheet_E91_4k_t.npy` (run s1) | `kaggle-s1.json`, `derived-leaf.json` |

Shares as stated (fraction of kicks with 0 ≤ t* ≤ T):
- Eye: 0.3 s 0.00 %, 1 s 0.08 %, 3 s 4.68 %, 10 s 31.04 %, 20 s 36.66 %, 31.9 s 38.80 %, 96 s 41.10 %, 319 s 41.85 %, 958 s 42.09 %.
- Wall (rings 0–200 J, one row per ring): 1 s 0.11 %, 3 s 4.70 %, 10 s 28.21 %, 31.9 s 35.32 %, 96 s 37.78 %, 319 s 38.67 %, 958 s 38.97 %.
- Floor (8,062,820 reachable states): 0.3 s 0.04 %, 1 s 1.32 %, 3 s 16.54 %, 10 s 44.74 %, 31.9 s 76.15 %, 96 s 89.69 %, 319 s 95.92 %.
- Earliest parting: eye 0.372 s, floor 0.266 s.

Example kicks (scenes 2–8), read from the stored eye pixel nearest each: (p₁, p₂) = (−6.0, 2.0), E = 75.43 J, t* = 5.9925 s; and
(4.0, −3.0), the same E = 75.43 J, not parted within 958 s. Same energy, opposite outcomes. Before building, the page integrates both from the
exact pixel centres and must reproduce the stored step.

## 6. How the film is made (when Numa says build)

Skill `explainer-film` template; `renderFrame(f)` pure; 60 fps; the hand's frames reveal pixels by a precomputed per-pixel frame index
(the frame at which T first passes its t*), so each frame is one comparison per pixel and frames never flicker (fractal-plots 5.3, 5.7).
Checks with `check_film.cjs`, a contact sheet, then rendering on Kaggle CPU, as the daughter session does (`tools/fig13/kaggle_film_render.py`).

Reproduce the numbers: the Python one-liner in the mother session's transcript of 6 December reads `eye_t_3000.npy`, `sheet_E91_4k_t.npy`
and `F_R1_rings200_tstar_s.npy` and counts `(t >= 0) & (t <= T)`; it is repeated as `share_by_watch()` in the builder when the film is built.
