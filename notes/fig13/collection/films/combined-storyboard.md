# Storyboard v2: "One kick, one map, one book" (Fig. 13, combined film)

Version 2, 7 December 2026, rewritten from the audit (`audit/AUDIT.md`) after Numa asked for deeper insights, simpler steps, more time,
no jumped steps, no invented objects, and no claim the data do not carry. Version 1 is in git history (commit b0b867d).
To be built as `tools/fig13/gift/fractal-watch-wall.html` from three existing films, every object taken from them:
- W = "The watch runs" (`fractal-watch.html`), S = "The strobe" (`fractal-strobe.html`), F = "The wall and the floor" (`fractal-wall.html`).
1080 × 1920, 60 frames a second, captioned, no sound. Rendered on Kaggle CPU only.

## Rules this film keeps (from the audit)
1. Black is always "not parted within N s", N the watch that pixel really had. Never "never".
2. Numbers marked ⟨f⟩ wait for the full-tail runs (f-eye1, f-eye2, f-r200, launched 7 December). The film is built with the values
   the merged arrays give then; until then the page reads them from data.json and the check fails if a value is still a placeholder.
3. Every printed number is read from stored arrays and recounted by the page's own checks; the film is not rendered while a check fails.
4. Mirror and shared-line statements say "nearly", with the measured share, and why (the twin is not mirrored; 0.04 J and 0.0008 rad).

## The scenes

Part I · One kick (from W, the pendulum drawn three times larger than in W: it used a tenth of the frame's height)

| # | From | Kicker | Title | Sentence | Readout | s |
|---|---|---|---|---|---|---|
| 1 | W1 | ONE PENDULUM | Two rods, hanging still | Two equal rods, one metre and one kilogram each, hang from a pin. Nothing moves yet. | `θ₁ = 0  θ₂ = 0` | 5.5 |
| 2 | W2 | THE KICK | One kick, two numbers | A sudden blow sets both rods spinning. How hard each spins is one number: its angular momentum. | `p₁ = −6.00  p₂ = +2.00 kg m²/s` | 6.5 |
| 3 | W3 | ITS ENERGY | The kick carries energy | The kick's energy depends on both spins and on how they pull on each other through the joint. | `E = 75.4 J` | 6 |
| 4 | W4 | THE TWIN | A copy, a hair apart | A twin gets the same kick, but its upper rod starts a tenth of a millimetre further round. | `Δθ₁ = 0.0001 rad` | 6 |
| 5 | W5 | THE GAP | Watch the hair grow | We measure how far apart the two are, in angles and spins together. Watch it grow. | `t, gap` live | 10 |
| 6 | W6 | THE PARTING | A stopwatch stops | When the gap is a thousand times its start, the twins have parted. That moment is the kick's parting time. | `t* = 5.99 s` (stored) | 7 |
| 7 | W7, corrected | WHY TIME | It climbs in bursts | On a log scale the gap climbs in bursts, about a straight line. The twins part when one burst first reaches the mark. | `fitted slope 0.83 per s  ·  first burst over 0.1 at 5.99 s` | 10 |
| 8 | W8, corrected | A CALM KICK | Same energy, other fate | Kick the rods the other way, with the same energy to 0.3 %. In 958 s the gap grows only seventeen times. | `gap 0.0001 → 0.0017 in 958 s` | 9 |
| 9 | **new insight**, W's gap plot | TWO KINDS OF GROWTH | Doubling or drifting | Chaos multiplies the gap by the same factor every second. Calm only adds to it, like two runners at nearly the same pace. | `wild: ×2.3 per second  ·  calm: ×17 in 958 s` | 10 |

Part II · Every kick (from W)

| # | From | Kicker | Title | Sentence | Readout | s |
|---|---|---|---|---|---|---|
| 10 | W9, corrected | EVERY KICK | One point per kick | Do this for 8.3 million kicks and colour each by its parting time. Black: not parted within 958 s. | `8,294,400 kicks, each watched 958 s ⟨f⟩` | 9 |
| 11 | W10 | THE HAND | Start the clock again | Now hide everything and light each kick only once our clock passes its parting time. | `T = 0.3 s  lit 0.00 %` | 5.5 |
| 12 | W11 | THE FIRST SECONDS | Chaos appears in threads | In the first three seconds, five kicks in a hundred part. They lie on thin threads, not at random. | `T = 3 s  lit 4.7 %` | 9 |
| 13 | W12 | TEN SECONDS | Most chaos is fast | By ten seconds a third of all kicks have parted. Almost all the chaos there is, is quick. | `T = 10 s  lit 31.0 %` | 8 |
| 14 | W13 | THE SLOW FRINGE | The edges come last | The last kicks to part hug the edges of the calm islands. There, a hair decides, but slowly. | `T = 958 s  lit ⟨f⟩ %` | 12 |
| 15 | **new**, the same map | WHAT BLACK MEANS | Not yet, not never | Black kicks did not part in sixteen minutes. Their twins still drift, slowly, like the calm kick of scene 8. | `black: ⟨f⟩ % of kicks, each watched 958 s` | 8 |

Part III · The flash (from S, scenes S1 to S9: the steps the wall film skipped)

| # | From | Kicker | Title | Sentence | s |
|---|---|---|---|---|---|
| 16 | S1 | FOUR DIALS | Four numbers tell its future | Two angles say where the rods are, two momenta how fast they turn. Read all four and the rest of the motion is fixed. | 9.5 |
| 17 | S2 | ENERGY LOCKS ONE | Only three dials are free | No friction, so the energy never changes. Read three dials and the fourth is forced. | 8.5 |
| 18 | S3 | TOO MUCH TO WATCH | Watched all the time: a tangle | Plot the lower rod's angle and momentum at every instant and you get a scribble. | 8 |
| 19 | S4 | THE STROBE | Flash only at one moment | Each time the upper rod swings through straight down, to the left, note the lower rod's angle and momentum. One flash, one dot. | 14 |
| 20 | S5 | A CALM MOTION | Its dots fall on a loop | A calm motion returns near the same states again and again, so its dots trace closed rings. | 10 |
| 21 | S6 | A RESTLESS MOTION | Its dots spray everywhere | A chaotic motion of the same energy never repeats, so its dots scatter over a whole region. | 10 |
| 22 | S7 | MANY MOTIONS | Islands in a sea | Twenty-four motions, all at 91 J. Calm ones draw nested rings, the islands; restless ones fill the sea around them. | 11 |
| 23 | S8, corrected | EVERY POINT A START | The leaf | Every point of this sheet is a full state of 91 J. Start a pendulum and its twin there; colour the point by when they part. Readout: `8,062,820 starts · watched 319 s · not parted in 319 s: 4.1 %` (S said "never parted") | 11 |
| 24 | S9 | WHERE KICKS LIVE | Kicks lie on the middle line | A kick starts with both rods straight down: a flash moment, lower angle zero. That is the vertical middle line. | 10 |

Part IV · The wall (from F, with its missing steps put in)

| # | From | Kicker | Title | Sentence | Readout | s |
|---|---|---|---|---|---|---|
| 25 | F2a, **new step** | THE STILL LINE | Where the upper rod waits | On the blue line the kick spins the lower rod, yet leaves the upper one at rest. Right of it the upper rod swings left. | `ω₁ = 0  ⇔  p₂ = (2/3) p₁` | 9 |
| 26 | F2b, corrected | TWO HALVES | A mirror, nearly | The left half is the right half spun backwards. Only the twin is not mirrored, so we keep one half. | `same verdict on 99.95 % ⟨f⟩` | 9 |
| 27 | F3 | ONE ENERGY, ONE RING | Kicks of equal energy | Energy grows with the square of each spin, so the kicks of 30, 60 or 91 J lie on one ellipse each. | `E = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂²` | 9 |
| 28 | F4 | ENERGY UP | Straighten the rings | Keep p₂ across and put energy up. Every point moves; every ellipse becomes one straight row. | `(p₁, p₂) → (p₂, E)` | 12 |
| 29 | **new step**, F's wall | THE BOWL'S EDGE | Spinning costs energy | To give the lower rod the spin p₂ costs at least 1.5 p₂² joules. Below that edge no kick exists. | `E ≥ 1.5 p₂²` | 8 |
| 30 | F5 + W14's hand | THE WALL | Every energy, one row | The rings computed for every energy to 200 J fill the picture. Run the clock again: the same threads first, then fringes. | `T = 10 s 28.2 % … 958 s ⟨f⟩ %` | 14 |
| 31 | F6, corrected | STAND IT UP | A third direction | Add the lower rod's angle at the flash, θ₂, across the floor. Our map stands where θ₂ is zero: a wall. | `space: θ₂ at the flash, p₂, E` | 10 |
| 32 | F7 | THE LEAF | The 91 J row opens | The leaf of 91 J lies flat at that height. It meets the wall in one line: the wall's 91 J row. | `E = 91.06 J` | 12 |
| 33 | F8, corrected | NEARLY THE SAME LINE | Same verdict, 98 % | Along that line wall and leaf hold nearly the same starts, 0.04 J and 0.0008 rad apart, enough to change a few. | `same verdict 98.0–98.2 %  ·  times within ×1.23 (median)` | 10 |

Part V · Why the floor has so little black (new: Numa's question)

| # | From | Kicker | Title | Sentence | Readout | s |
|---|---|---|---|---|---|---|
| 34 | **new**, S's leaf face-on | FROM ABOVE | Why so little black? | On the middle line four states in ten part within 319 s. Half a radian aside, almost all do. Our kicks all lie on that line. | `θ₂ = 0: 40 %  0.02: 73 %  0.5: 96 %  whole leaf: 96 %` | 12 |
| 35 | **new**, same leaf, folded | THE MIRROR | Play it backwards | Run a motion backwards in a mirror and it is a motion again. On the leaf that mirror is the middle line. | `fold θ₂ → −θ₂: same verdict 99.8 %` | 11 |
| 36 | **new**, same leaf, island outlines | BEADS ON A STRING | Calm sits on the mirror | The big calm islands sit on the mirror line like beads on a string, so our map cuts each bead through its middle. | `black regions crossing the middle line: 22 of 2,414; they hold 57 % of all black` (Fact, Kaggle CPU 7 Dec, `film-combined-data.json`) | 11 |
| 37 | S12 | WHAT WE SAW | Our map is one cut | Where a band of our map stops dead, an island leaves the middle line. On its page the island goes on. | — | 9 |

Part VI · Ending

| # | From | Kicker | Title | Sentence | s |
|---|---|---|---|---|---|
| 38 | F9 | EVERY HEIGHT | A floor at every energy | Each energy has its own leaf, and each meets the wall in its own row. Only the 91 J leaf is computed so far. | 10 |
| 39 | W16 | WHY IT MATTERS | How long a forecast lasts | Every forecast fails once its small errors have grown. This map says, kick by kick, how long that takes. | 9 |
| 40 | F10 + W17 | AND BACK | Our map, at rest | Fold the rows back into ellipses, add the mirror half: the same stored map, shown in the order the twins part. | 12 |

Total: Part I 70 s, II 51.5 s, III 92.5 s, IV 93 s, V 43 s, VI 31 s = **381 s, about 6 min 20 s**.

## What is new against the three films, and where each claim comes from
- Scene 7: fitted slope 0.83 per second, scatter ×1.8 (audit item 4). Scene 8: ×16 in 958 s; scene 9: ×2.3 per second from the same fit
  (audit item 7). The page computes both from its own integration of the two stored example kicks and checks them against these values.
- Scene 15: black redefined; the share waits for the full tails.
- Scene 25: ω₁ = (B p₁ − C p₂)/det with B = 1/3, C = 1/2 at θ = 0, so ω₁ = 0 on p₂ = (2/3) p₁ (kernel `deriv`, audit).
- Scene 29: the lowest energy at given p₂ is min over p₁ of K(p₁, p₂) = 1.5 p₂² (set ∂K/∂p₁ = 0: p₁ = 1.5 p₂).
- Scenes 34 and 35: counted on the stored leaf (`state.md`, 7 December). Scene 36: Inference until (a) a source on reversible maps is read
  whole (Roberts and Quispel 1992, or Lamb and Roberts 1998) and (b) a symmetric periodic orbit at 91.06 J is found on Kaggle and shown to
  cross θ₂ = 0 twice per period; the island outlines are the black connected regions of the stored leaf crossing θ₂ = 0, wider than 0.05 rad.
- Scene 37 answers the same question from the strobe film's side: the map's black bands are the islands' cuts.

## Data
W: `film_watch_data.py` (eye, wall, floor, examples); S: `film_strobe_data.py` (leaf, eye, probes, 24 orbits); F: `wall_data.py` (wall, morph
points). After the full tails land: rerun the three data scripts on the merged arrays (on Kaggle CPU), then build.
