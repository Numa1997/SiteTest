# Storyboard: "The watch runs, the wall and the floor" (Fig. 13, combined film)

Written 7 December 2026, following the skill `film-storyboard`. Sources: the storyboard of "The watch runs"
(`notes/fig13/collection/mother/growth-film-storyboard.md`, built as `tools/fig13/gift/fractal-watch.html`, 141 s) and the scene list `SC`
of "The wall and the floor" (`tools/fig13/gift/fractal-wall.html`, 99.5 s). To be built as `tools/fig13/gift/fractal-watch-wall.html`.
1080 × 1920, 60 frames a second, captioned, no sound. Every number below is read from stored arrays; the new ones were counted on
7 December 2026 (command at the end).

## 1. What changes against the two films

- Film 1 keeps scenes 1 to 13 whole (101.5 s): pendulum, kick, energy, twin, gap, parting, why time, calm kick, every kick, the hand,
  first seconds, ten seconds, slow fringe.
- Film 1's scenes 14 (the wall, flat) and 15 (the floor slides in) are cut: film 2 does both in 3-D and slower. The one thing film 1's
  scene 14 had that film 2 lacks, the hand running again on the wall, moves into film 2's wall scene.
- Film 2's scene 1 ("Our map, every kick coloured") is cut: film 1 has just ended on that very picture. Film 2 starts at its scene 2.
- Film 2's last scene ("Our map is that wall", fold back) and film 1's last scene ("The whole map, at rest") merge into one ending.
- Film 1's scene 16 ("How long a forecast lasts") moves to just before the ending.
- New: two scenes after "the same line" answer Numa's question: why the floor, seen from above, shows so much less black than our map.

## 2. The new scenes: the physics they rest on

**The question.** On the floor (the leaf at 91.06 J) 95.9 % of states part within 319 s. On our map's 91 J row only about 40 % do.
Same pendulum, same energy, same watch. Why?

**Fact (counted on the stored leaf, run s1, 7 December 2026).** Share of states that part within 319 s, on lines of the leaf parallel to
its middle line θ₂ = 0:

| distance from the middle line (rad) | 0 | 0.01 | 0.02 | 0.05 | 0.1 | 0.2 | 0.5 | whole leaf |
|---|---|---|---|---|---|---|---|---|
| parted | 40.4 % | 51 % | 73 % | 76 % | 80 % | 84 % | 96 % | 95.9 % |

Both sides agree to 0.7 points. The brief from the mother session gave 40.1 % for the middle line; I count 40.4 % on the column nearest
θ₂ = 0 of the same array. The leaf is 3840 columns wide over 2π, so 0.02 rad is 12 columns: the narrow black band on the middle line is resolved.

**Fact (counted).** Fold the leaf over its middle line, θ₂ → −θ₂: 99.81 % of states have the same verdict as their mirror partner.

**The mechanism, formally.** The equations of motion keep their form under R: (θ₁, θ₂, p₁, p₂, t) → (−θ₁, −θ₂, p₁, p₂, −t). Reason: the
energy H contains the angles only through cos θ₁, cos θ₂ and cos(θ₁ − θ₂), so H is even in the angles; then θ̇ = ∂H/∂p is even in θ and
ṗ = −∂H/∂θ is odd, and reversing both the angles and time maps solutions onto solutions. Physical picture: film the pendulum, play the film
backwards and look at it in a mirror; what you see is again a motion the pendulum can make. R keeps θ₁ = 0 and keeps the direction of the
upper rod's swing, so it maps the leaf onto itself as the reflection (θ₂, p₂) → (−θ₂, p₂), and turns the leaf's step-forward map into its
step-backward map. Its fixed line, the states R leaves alone, is θ₂ = 0: exactly the kicks, both rods straight down.

**Inference (standard in the theory of reversible maps; to be checked against a source read whole before the build, see §6).** A motion
that crosses the fixed line twice is periodic and mirror-symmetric. Many calm islands surround such symmetric periodic motions, and an
island around a symmetric motion is itself mirror-symmetric, so the fixed line runs through its middle. Our map lies exactly on that line,
so it cuts every such island through its widest part: it oversamples calm. A line half a radian to the side grazes the islands or misses them.
Caveat: there is a second symmetry line on the leaf (the fixed set of "R then one step"), and islands centred on it need not sit on θ₂ = 0;
the film says "many islands", not "all".

**Physical picture for the caption.** Beads threaded on a string. The calm islands are the beads; the mirror line is the string. A cut along
the string goes through every bead at its fattest. A cut a finger's width beside the string meets only the big ones. Our map is the cut along
the string.

**In the pendulum's own terms.** The calm motions are close to the pendulum's own swinging patterns (both rods together, or against each other),
and those pass through the straight-down position with both rods at once. A kick from straight down lands you near them.

## 3. The scenes

25 scenes, 243.5 s (about 4 minutes). Captions: kicker, title of at most six words, one sentence of at most 28 words. Readout: one mono line.
Scenes marked "film 1" or "film 2" are taken over unchanged (same drawing code, same caption) unless the row says otherwise.

| # | From | Kicker | Title | On screen | Sentence | Readout | s |
|---|---|---|---|---|---|---|---|
| 1 | film 1 · 1 | ONE PENDULUM | Two rods, hanging still | the pendulum, large | Two equal rods, one metre and one kilogram each, hang from a pin. Nothing moves yet. | `θ₁ = 0  θ₂ = 0` | 5.5 |
| 2 | film 1 · 2 | THE KICK | One kick, two numbers | arrows p₁, p₂ | (as film 1) | `p₁ = −6.0  p₂ = 2.0 kg m²/s` | 6.5 |
| 3 | film 1 · 3 | ITS ENERGY | The kick carries energy | energy bar | (as film 1) | `E = 75.4 J` | 6 |
| 4 | film 1 · 4 | THE TWIN | A copy, a hair apart | twin, zoom 0.1 mm | (as film 1) | `Δθ₁ = 0.0001 rad` | 6 |
| 5 | film 1 · 5 | THE GAP | Watch the hair grow | both swing; log plot | (as film 1) | `gap` live | 10 |
| 6 | film 1 · 6 | THE PARTING | A stopwatch stops | gap reaches 0.1 | (as film 1) | `t* = 5.99 s` | 7 |
| 7 | film 1 · 7 | WHY TIME | Fast growth, short time | slope on the log plot | (as film 1) | `t* = 6.9 / slope` | 9 |
| 8 | film 1 · 8 | A CALM KICK | Same energy, no parting | the calm twin pair | (as film 1) | `t* > 958 s` | 9 |
| 9 | film 1 · 9 | EVERY KICK | One point per kick | the full map | (as film 1) | `8,294,400 kicks` | 8 |
| 10 | film 1 · 10 | THE HAND | Start the clock again | map black, hand | (as film 1) | `T = 0.3 s  lit 0.00 %` | 5.5 |
| 11 | film 1 · 11 | THE FIRST SECONDS | Chaos appears in threads | T 0.3 → 3 s | (as film 1) | `T = 3 s  lit 4.7 %` | 9 |
| 12 | film 1 · 12 | TEN SECONDS | Most chaos is fast | T 3 → 10 s | (as film 1) | `T = 10 s  lit 31.0 %` | 8 |
| 13 | film 1 · 13 | THE SLOW FRINGE | The edges come last | T 10 → 958 s | (as film 1) | `T = 958 s  lit 42.1 %` | 12 |
| 14 | film 2 · 2 | TWO HALVES | Swinging left, swinging right | blue line splits the map; one half fades | (as film 2) | `mirror: same verdict 100 %` (stored check) | 10 |
| 15 | film 2 · 3 | ONE ENERGY, ONE RING | Kicks of equal energy | ellipses at 30, 60, 91 J | (as film 2) | `E = 30, 60, 91 J` | 8 |
| 16 | film 2 · 4 | ENERGY UP | Straighten the rings | every point moves (p₁, p₂) → (p₂, E) | (as film 2) | `E = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂²` | 12 |
| 17 | film 2 · 5 + film 1 · 14 | THE WALL | Every energy, one row | the r1 wall fills; then the hand runs once on it, 0.3 → 958 s (lengthened from 9 s) | The rings computed for every energy to 200 J fill the picture. Run the clock again: the same threads first, then fringes. | `T = 10 s 28.2 % … 958 s 39.0 %` | 14 |
| 18 | film 2 · 6 | STAND IT UP | The wall stands in a space | the view tilts; θ₂ axis appears | (as film 2) | `θ₂ = 0` | 10 |
| 19 | film 2 · 7 | THE LEAF | The 91 J row opens | the floor at 91.06 J | (as film 2) | `E = 91.06 J` | 12 |
| 20 | film 2 · 8 | THE SAME LINE | Same states, same colours | the shared line glows | (as film 2) | `same verdict 98 %` | 10 |
| 21 | **new** | FROM ABOVE | Why so little black? | the camera rises until the floor is seen face-on (θ₂ across, p₂ up); the middle line glows; a second line slides sideways from it and stops at 0.01, 0.02, 0.05, 0.1, 0.5 rad; beside it a bar fills with the parted share | On the middle line, four states in ten part. Half a radian aside, almost all do. Our kicks all lie on that middle line. | `θ₂ = 0: 40 %  0.02: 73 %  0.5: 96 %  whole: 96 %` | 12 |
| 22 | **new** | THE MIRROR | Calm sits on the mirror | the floor folds over its middle line, left half onto right, and back; then a few calm islands are outlined, the middle line running through each | Play a motion backwards in a mirror: it is a motion again. Calm islands sit on that mirror line like beads on a string; our map cuts through them. | `fold θ₂ → −θ₂: same verdict 99.8 %` | 12 |
| 23 | film 2 · 9 | EVERY HEIGHT | A floor at every energy | ghost floors at other heights | (as film 2) | — | 10 |
| 24 | film 1 · 16 | WHY IT MATTERS | How long a forecast lasts | four small pictures | (as film 1) | — | 9 |
| 25 | film 2 · 10 + film 1 · 17 | AND BACK | Our map, at rest | the floor sinks away, the wall lies down, rows fold back into ellipses, the mirror half returns; the hand stands at 958 s | Fold the rows back into ellipses and add the mirror half: the same stored map, shown in the order the twins part. | `958 s  42.1 %` | 12 |

Total: 101.5 (scenes 1–13) + 10 + 8 + 12 + 14 + 10 + 12 + 10 + 12 + 12 + 10 + 9 + 12 = 243.5 s, about 4 minutes.

Timing check (at least 0.24 s per word + 1.5 s): scene 22 has 27 words, needs 8.0 s, has 12; scene 25 has 24 words, needs 7.3 s, has 12;
scene 17 has 22 words, needs 6.8 s, has 14 (the hand needs the rest). Every taken-over scene keeps the timing it already passed.

## 4. Data each new or changed scene reads

| Scene | Array | R2 index |
|---|---|---|
| 17 (hand on the wall) | per-pixel parting time of the wall, from run r1 via `wall_data.py` (needs a t* layer, not only the colour PNG: add `wall_t.bin`, float32) | `kaggle-r1.json`, `film-wall.json` |
| 21 | the leaf `sheet_E91_4k_t.npy`, downsampled for the page, and the seven shares above, written by the builder into `data.json` | `derived-leaf.json` |
| 22 | the same leaf; island outlines: the black connected regions crossing θ₂ = 0 that are wider than 0.05 rad, found in the stored array | `derived-leaf.json` |

Each share on screen is stored in `data.json` by the builder and checked by the page against a recount of the pixels it draws (check
alpha before colour).

## 5. Open choices for Numa (one decision at a time; my default in brackets)

1. Length: about 4 minutes, against 1 to 2 for a usual explainer. (Keep it: it is two films joined, and Numa liked both as they are.)

## 6. Before building

- Read whole one source on reversible maps and symmetric periodic orbits (Roberts and Quispel, "Chaos and time-reversal symmetry",
  Physics Reports 216 (1992); or Lamb and Roberts, "Time-reversal symmetry in dynamical systems: a survey", Physica D 112 (1998)) and
  turn the Inference of §2 into Fact or correct it.
- Find one symmetric periodic orbit at 91.06 J (a calm island's centre on θ₂ = 0) and check that it crosses θ₂ = 0 twice per period.

## Reproduce the new numbers

    python3 -I -c "import numpy as np, math; t=np.load('sheet_E91_4k_t.npy'); H,W=t.shape; th=-math.pi+(np.arange(W)+.5)/W*2*math.pi;
    r=~np.isnan(t); p=r&(t>=0)&(t<=319.43833); [print(d, p[r[:,j],j].mean()) for d in (0,.01,.02,.05,.1,.2,.5) for j in [int(np.argmin(abs(th-d)))]];
    m=t[:,::-1]; b=r&~np.isnan(m); print(((t>=0)==(m>=0))[b].mean())"
