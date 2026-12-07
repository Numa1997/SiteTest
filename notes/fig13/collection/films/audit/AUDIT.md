# Audit of the mother session's films and data (7 December 2026)

Numa, 7 December: "check everything about everything that your mother session did ... the beautiful videos that it made, and all of
the data that it made." This file is the result: what was checked, how, what held, and what did not. Each item is marked
**Fact** (measured here, with the command), **Inference** or **Opinion**.

Scope: the two films the brief points at, "The watch runs" (`tools/fig13/gift/fractal-watch.html`, MP4 `film-watch-v3.json`) and
"The wall and the floor" (`tools/fig13/gift/fractal-wall.html`, MP4 `film-wall.json`), and every array they read: the eye
(`eye_t_3000.npy`, runs v4 + t1), the energy rings (`F_R1_rings200_tstar_s.npy`, run r1), the leaf (`sheet_E91_4k_t.npy`, run s1).
Not yet audited: the daughter session's films and runs z1 to z4, the sweeps lam48 and mu48, the ratio study. They come next if Numa wants.

## How
- Every file was downloaded from its public R2 address (`https://phyeinusul.com/r2/...`) and its SHA-256 compared with the index in
  `notes/fig13/runs/r2/`. 17 of 17 match.
- An integrator written from my own derivation (`mypend.py`): T = ½[(4/3)ω₁² + (1/3)ω₂² + cos(θ₁−θ₂) ω₁ω₂], V = −g(1.5 cos θ₁ + 0.5 cos θ₂),
  p = Mω, ṗ₁ = −½ sin(θ₁−θ₂) ω₁ω₂ − 1.5 g sin θ₁, ṗ₂ = +½ sin(θ₁−θ₂) ω₁ω₂ − 0.5 g sin θ₂; RK4 at the stored step 1/1200 s; twin θ₁ + 10⁻⁴;
  t* = first step with gap ≥ 0.1. It agrees with the Kaggle kernel's equations (`tools/fig13/kaggle_fractal_deep.py`, `deriv`) term by term.
- Random samples recomputed on this machine (4 cores, numba), seeds fixed in the scripts. Reproduce: `python3 -I a1_eye.py` etc., run in a
  folder holding the downloaded arrays (file names as in the scripts).

## Results

### The physics and the stored arrays: sound
| Check | Result |
|---|---|
| Kinetic energy of a kick, E = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂² | **Fact**: equals my ½pᵀM⁻¹p at θ = 0 (derived by hand; numerically to 10⁻¹³ J on 400 ring kicks) |
| Spin/fold axes, K(p) = X² + Y² | **Fact**: 400 ring kicks land on their ring energy to 1.4 × 10⁻¹³ J |
| Leaf grid: p₁ from E on the branch ω₁ < 0 | **Fact**: 400 leaf points rebuilt from my own formula sit at 91.06 J to 6 × 10⁻¹⁴ J |
| Eye, 400 random parted pixels (t* 0.37 … 95.8 s) | **Fact**: 400 of 400 part at exactly the stored step (`a1_eye.py`) |
| Leaf, 400 random points to 319 s | **Fact**: 400 of 400 exact, 12 of them black and still black (`a3_leaf_rings.py`) |
| Rings, 400 random kicks to 958 s | **Fact**: 400 of 400 exact, 244 of them black and still black at 958 s |
| Every share the films print (eye 4.68 % at 3 s, 31.04 % at 10 s, 42.09 % at 958 s; floor 44.74 % at 10 s, 95.92 % at 319 s; wall 28.21 % / 38.97 %; 8,294,400 kicks; 8,062,820 leaf states) | **Fact**: recounted from the arrays, all equal to the printed values |
| The film pages' own checks (33 in `checks-v3.json`) | read; all pass, and they test what they say (alpha before colour, page integration = stored step) |

### Where the films say more than the data
1. **"Black: never parted" (watch film, scene 9; and 958 s everywhere).** The eye was watched to 95.8 s for every kick; only kicks within
   8 pixels of a parted kick were followed on to 958 s (run t1, 523,947 kicks). **Fact**: 4,361,866 of the 4,803,279 black pixels (91 %) were
   never watched beyond 95.8 s. I followed 1,200 of them, chosen at random, to 958 s: 1 parted (at 238.9 s), 1,199 did not (`a2_black.py`).
   **Inference**: about 0.08 % of those pixels (95 % range 0.002 % to 0.46 %) would part within 958 s, so the eye's share at 958 s is
   42.09 % to about 42.3 %, not exactly 42.1 %. Small, but "watched 958 s" is not literally true for most black pixels; the film should say so.
2. **"The other half is its mirror image" (wall film, scene 2).** **Fact**: the map and its point-mirror (p → −p) give the same verdict on
   99.95 % of pixels, but identical t* on only 62.0 %. **Inference**: the motion is exactly mirror-symmetric; the twin is not (it starts
   at θ₁ + 10⁻⁴, while the mirror of that twin starts at θ₁ − 10⁻⁴), so t* changes a little. The sentence should say "the same picture,
   up to the twin".
3. **"Same states, same colours" (wall film, scene 8).** **Fact** (`film-wall` data.json): wall row and leaf middle line give the same
   verdict on 98.0 to 98.2 % of points, but their parting times differ by a median factor of 1.23. **Inference**: the two are not quite the
   same states: the rings sit 0.04 J from 91.06 J and the leaf's middle columns sit 0.0008 rad from θ₂ = 0. Both offsets are larger than
   the twin's 10⁻⁴, and in the chaotic parts that is enough to move t* by a quarter. The caption should say "nearly the same states,
   nearly the same colours", and why.
4. **"t* = 6.9 / slope" (watch film, scene 7).** The film draws the line from the start to the parting point, so its slope is defined by t*
   itself: ln(1000)/5.99 s = 1.153 per second. That is a definition, not a measurement. **Fact** (`a4_gaps.py`): a least-squares line
   through ln(gap) of the same kick has slope 0.829 per second, which would predict 8.3 s, not 6.0 s; the gap scatters about the line by a
   factor e^0.6 ≈ 1.8 (standard deviation of ln gap 0.60). **Inference**: the twins part when one of the gap's bursts first reaches 0.1;
   the average slope sets the time only to within a burst or two. Scene 7's picture is right ("climbs, on average, along a straight line");
   the formula needs the word "about" and the honest fitted line.
5. **"Same energy" (watch film, scene 8).** **Fact**: the two example pixels have 75.33 J and 75.56 J (the film's own check says so); the
   exact kicks (−6, 2) and (4, −3) both have 75.43 J. Fine to say "the same energy, to 0.3 %".
6. **The example t*.** The storyboard's 5.9925 s belongs to the pixel at p₁ = −5.996 (the film's); the pixel at −6.004 has 6.08 s. p₁ = −6.0
   lies exactly on the border between them. Not an error; noted so nobody "corrects" it.

### A new fact the films did not use
7. **How the calm twins drift.** **Fact** (`a4_gaps.py`, the film's calm pixel (4.001, −3.004), 75.56 J): the largest gap so far is
   9 × 10⁻⁵ at 1 s, 2.6 × 10⁻⁴ at 10 s, 6.9 × 10⁻⁴ at 100 s, 1.6 × 10⁻³ at 958 s: it grows like a power of time (log-log slope 0.35 over
   20 to 958 s), not exponentially. **Inference**: on a calm island the two twins ride neighbouring, nearly identical motions with slightly
   different rhythms, so they drift apart steadily rather than tearing apart; "black" means "parting slowly, like two runners at almost the
   same pace", not "never". Extrapolating the drift to a gap of 0.1 gives hours to a day, but that extrapolation is not measured.

### The films as stories (Opinion, from contact sheets of both MP4s, one frame every 2 s)
Where a viewer is asked to jump:
- **Wall film, scene 2:** the blue line separating "swinging left" from "swinging right" is never explained. It is the line ω₁ = 0, i.e.
  p₂ = (2/3) p₁: the kicks that leave the upper rod momentarily still. One sentence and the line becomes obvious.
- **Wall film, scene 4:** the rings straighten into a bowl, but why a bowl? At a given p₂ the cheapest kick costs E = 1.5 p₂²
  (minimise E over p₁). To spin the lower rod with momentum p₂ you must pay at least that. The bowl's edge is that price.
- **Wall film, scenes 6 and 7 (the biggest jump):** "add the lower rod's angle θ₂ as a third direction" and "the strobe sheet" are never
  defined. Missing steps: (a) a motion keeps its energy for ever, so it lives on one floor; (b) flash a light each time the upper rod
  passes straight down swinging left, and write down where the lower rod is (θ₂) and how it spins (p₂): one dot per flash; (c) a kick is
  exactly such a flash with the lower rod also straight down, θ₂ = 0. This is why Numa needed film 1 to understand film 2, and still had
  to ask about the floor.
- **Watch film, scene 14:** the eye bends into the wall in a few seconds, with none of the wall film's steps. The combined film must not
  keep this shortcut.
- **Watch film, scenes 1 to 8:** the pendulum fills about a tenth of the frame's height and sits high, with most of the frame empty. It
  can be shown three times larger without new objects.

## What I take from this for the new film (Opinion)
The data deserve full trust: three independent recomputations, 1,200 exact matches, every printed share right. The films' faults are
four sentences that claim a little too much, one circular formula, and three missing steps in the geometry. The new film keeps every
picture and object, corrects those sentences, inserts the missing steps (one per scene, slowly), and adds the insights above: the calm
drift is slow (item 7), the map is sharp only to the twin's size (items 2 and 3), and why the floor has so little black (the mirror line,
storyboard §2).

## Scan of every stored run and every film for the same false label (7 December 2026, after Numa: "scan the data again")
Read from each run's own record in `notes/fig13/runs/r2/` and the film pages in `tools/fig13/gift/`. Nothing recomputed.

### Runs whose black starts were not all watched as long as their label says
| Run | Label | Truth | Fix |
|---|---|---|---|
| t1 + v4, the eye | "watched 958 s" | 4,361,866 of 4,803,279 black starts watched only to 95.8 s | running on Kaggle (f-eye1, f-eye2) |
| r1 rings200 (the wall; also `kaggle-r1-pictures`, `kaggle-r1-3d`: "watched to 958 s") | 958 s | 1,994,237 black starts only to 95.8 s | f-r200, waits for a GPU slot |
| r1 rings600 | 958 s | about 1,425,000 only to 95.8 s | after 12 Dec |
| z1, z2 | "tail to 3000 units" | only starts within 8 grid points followed (z2: about 3.34 M not) | after 12 Dec |
| t2, border windows 2 and 3 | 3000 units | every second unparted start only | after 12 Dec |
| `borders.json` (box counts at 958 s, eye and border window 3) | 958 s | built on the incomplete eye and t2 | redo after the runs |
Honest as labelled: s1 (leaf, every point to 319 s), z3, z4, w1 (every unparted start followed), v4/v5 as 300-unit runs, A1, A2, ft1, the
sweeps lam48, mu48, one (100 units, said so).

### Film texts that say more than was computed
- `fractal-watch.html`: "Black: never parted"; the hand to 958 s with "lit 42.1 %" over pixels mostly watched 95.8 s.
- `fractal-wall.html`: "kick map: 3840 × 2160 kicks, watched 958 s"; "map and wall agree (same verdict at 958 s)".
- `fractal-time.html`: "Some twins never part", "They never part", "never parts" (watched 100 units or less): "never" claims beyond the watch.
- `fractal-shapes.html`: "black never parted" (watched 32 s).
- `crowds.html` (daughter): "Black never parts" (its 512 kicks were watched to 958 s: "never" still claims beyond the watch).
- `fractal-live.html`: "Two further runs followed the kicks still together at 95.8 s to 3000 units": only those near a parted kick.
Rule from now on, in every film and page: black = "not parted within the watch of N s", with N the watch of that very pixel; never "never".
The live site (public/) carries none of these claims (grep, 7 December 2026).

### Correction to item 7 (7 December 2026, from the combined film's draft on Kaggle)
`a4_gaps.py` sampled the calm gap once per second and found a largest gap of 1.56 × 10⁻³; the watch film's page takes the largest gap at
every step and finds 1.74 × 10⁻³ (its own check, "calm kick: no parting within 958 s"). The growth in 958 s is ×17, not ×16; the
power-law shape (log-log slope about 0.35) was read from the same once-per-second samples and stays an estimate.
