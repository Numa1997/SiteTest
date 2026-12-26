# How much data do Figs. 9, 10 and 11 need if the pages only replay it?

26 December 2026. A local study: nothing was run on Kaggle, no page or model was changed. The yardstick is the double pendulum's
stored grid, 360 000 starts, 7.05 GB of raw int16. "Fact" means read in the code or measured by a script in
[sizes-figs-9-11/](sizes-figs-9-11/); "Inference" means worked out from those, or assumed.

## The answer

| Figure | Stored axes | Runs or nodes | Raw int16 | Compressed | Compute | Largest error measured | Against 7.05 GB |
|---|---|---|---|---|---|---|---|
| 9, driven oscillator | 2: α = (c + K_d)/√(k + K_p), ρ = K_i/((c + K_d)(k + K_p)); time is rescaled | 3564 nodes | 44 MB (88 MB at half the time step) | 18 MB (31 MB) | under 1 min | 2 % of the swing at one point, 99 % of points under 0.03 %; time reading 0.5 % (0.07 %) | far smaller |
| 10, wind turbine | 4: controller and target rpm, wind kind, mean wind, size of change; every slider step stored | 342 188 runs | 2.1 GB (5 columns at 5 Hz) | about 0.6 to 0.9 GB | about 10 min | no blending; 0.004 rpm between stored times | smaller |
| 11, released **from rest** at a free target and pose | 4: r, θ₁, θ₂, X | 0.61 million runs | 4.4 GB (20 Hz, 30 s) | 1.3 GB | about 5 core-hours | ball 2: 16 mm or less for 93 % (rods within 20°) and 75 % (60°); worst 71 mm; plus up to 39 mm between stored times | smaller, but coarse |
| 11, every state the reader can reach | 7: r, θ₁, θ₂, X and three speeds | 16 million (coarse) to 900 million (medium) | 118 GB to 6.5 TB | 36 GB to 2 TB | 140 core-hours and more | coarse grid: within 16 mm for 3 to 7 % of starts only | far larger |

Sizes are SI (1 GB = 10⁹ bytes). "Compressed" is delta coding plus zlib. 16 mm on the rig is 2 screen pixels at 1600 px window width
(127 px per metre, measured in headless Chromium).

By Numa's rule (Inference): Fig. 9 and Fig. 10 go ahead. Fig. 11 goes ahead only if a release means "from rest" and the machine,
the controller weights and the controller being on are fixed. The general Fig. 11 is far larger than the double pendulum.

## Fig. 9

**Axes (Fact).** With m = 1 kg the page solves ẍ + (c + K_d)ẋ + (k + K_p)x − K_i z = F₀ cos Ωt + K_p r, ż = r − x, with no limit
on the force. It is linear with constant coefficients. The push amplitude F₀, its frequency f, the target r and the start x(0),
ẋ(0), z(0) only weight a closed-form steady part and three free responses, which the page's own `exactClosed()` already uses. The free
responses all come from one function G with G‴ + αG″ + G′ + κG = 0, G(0) = G′(0) = 0, G″(0) = 1, in the time τ = √(k + K_p) t,
with κ = K_i/(k + K_p)^1.5. So rescaling time does remove an axis: three combinations (c + K_d, k + K_p, K_i) become two.
The second stored axis is ρ = κ/α, because ρ = 1 is exactly the edge between decaying and growing motion.

**Grid and error.** Nodes are even in asinh(α/0.02) (81 nodes, α up to 11.7) and asinh(ρ/0.001) (44 nodes, ρ from 0 to 1),
read with a 4 × 4 cubic blend. Errors are for a unit free response over the whole 60 s, on 600 random slider states. A 58 × 32 grid
has 99 % at 0.1 % but a worst point of 22 %, next to the stability edge, so the finer grid is used. Time reading is a 4-point cubic.

**What a visitor downloads.** 16 nodes × 3 columns: 0.3 MB raw at most (0.6 MB at the finer time step).

**Left out.**
- ρ > 1, where the swing grows (0.2 % of slider states). It needs its own small block, not measured. The page freezes such a run at 1000 m.
- **A knob that moves during the run** (the Play curve button). The five built-in examples can be stored as five runs (about 0.2 MB).
  A curve the reader draws cannot be stored. For F₀ and r the browser could fold the stored G with the curve, and for f, ζ and the
  gains it could not: the coefficients or the phase then depend on the curve itself.
- Note (Inference): the exact solution is already a formula the page evaluates. The table is no faster than the formula. It only
  satisfies "replay what Kaggle computed".

## Fig. 10

**Axes (Fact).** Target speed 8 to 21 rpm in 0.5 steps (27) plus "follow the wind" (which ignores the target); mean wind 4 to
14 m/s in 0.1 steps (101); wind kind steady, gust, step or turbulent; size of change 0 to 4 m/s in 0.1 steps (41; at 0 all four
winds are the steady one). That is 28 × 101 × (1 + 3 × 40) = 342 188 different runs. An earlier rough figure was 111 807 runs and
27 GB; I could not find what it assumed.

**Blending does not work when holding speed (Fact).** Half-way between stored neighbours (mean wind and size every 0.2 m/s, target
every 0.5 rpm) the blended speed is off by up to 16 rpm, when the target tip-speed ratio lies between 4 and 8. There the rotor is
near stall and two close settings end differently: one holds, one runs away. Following the wind blends to 0.2 rpm at the same
spacing. So the plan stores every slider step and blends nothing. It fits easily.

**Fewer frames (Fact).** Read back with a 4-point cubic, the speed error is at most 0.004 rpm at 5 Hz, 0.036 rpm at 2 Hz and
0.23 rpm at 1 Hz (the page stores 50 Hz). Per run, ω, I and E_gen compress to 1.9 kB at 5 Hz, 1.0 kB at 2 Hz, 5.7 kB at 50 Hz.
The table above takes 5 Hz with ω, I, θ, E_gen and E_aero (6.0 kB raw). Wind, torque and power follow from these by formula.

**What a visitor downloads.** One run, 6 kB, by range request from a pack file (342 188 separate objects would be a third of R2's free
monthly writes).

**Left out.** Play curve: four built-in examples can be stored as four runs; drawn curves cannot. The rotor angle's blending was not
needed and not tested.

## Fig. 11

Fixed as asked: m₁ = m₂ = 0.5 kg, l₁ = l₂ = 0.5 m, M = 1 kg, H = 1.65 m, N₀ = 3 N, k_s = 100 N/m, I_max = 3 A, κ = 10 N/A,
the Firm preset. The harness runs the page's own functions, cut out of the HTML.

**What can be reached (Fact).** Solve starts from the hanging rest, so it needs only the target r: 121 runs per preset, a few MB.
A release can start from any pose the strut's stops allow (θ₁, θ₂ within ±1.16 rad, X within ±1 m). Speeds come from the hand in
the parts grabbed, and everything else comes from the stored state at the moment of grabbing. Changing r or the preset during a run
also restarts from the state on screen. So the general case is 7 numbers: r, three positions, three speeds. Mirror symmetry halves
r to r ≥ 0.

**Grids measured** (run counts use the admissible pose volume, 3.85 rad² m; hand speeds are assumed up to 6 rad/s and 2 m/s):

| Grid | r, θ, X, ω, v_X spacing | From rest: runs, raw, compressed | From rest: within 16 mm (20°, 60°) | All 7 axes: runs, raw |
|---|---|---|---|---|
| coarse | 0.1 m, 10°, 0.1 m, 1 rad/s, 0.4 m/s | small | 7 %, 5 % | 16 million, 118 GB |
| medium | 0.05, 5°, 0.05, 0.5, 0.4 | 131 000, 0.95 GB, 0.29 GB | 90 %, 55 % | 900 million, 6.5 TB |
| between | 0.05, 3°, 0.03 | 608 000, 4.4 GB, 1.3 GB | 93 %, 75 % | not sized |
| fine | 0.025, 2°, 0.02, 0.25, 0.2 | 3.9 million, 28 GB, 8.7 GB | 100 %, 93 % | far larger |

The error is the distance of ball 2 or the cart from the true run over the first 12 s, for 40 random starts, blending the 2⁴ or 2⁷
surrounding runs. "Rods within 60°" mixes starts the controller rescues with starts it does not, and those do not blend.

- A run is 30 s, six columns at 20 Hz: 7.2 kB raw, 2.2 kB compressed (Firm), 3.0 kB (Gentle). Firm settles in 5.9 s (median) and
  7.8 s (90 %), so storing 10 s would cut the raw size to a third. Then "Gentle" and longer settles lose their tail.
- Reading between stored times: median 0.8 mm, worst 39 mm at 20 Hz (stop impacts); worst 5 mm at 50 Hz, at 2.5 times the size.
- A visitor would download 16 runs from rest (35 kB compressed) or 128 runs for seven axes (0.3 MB).

**Controller off (Fact).** Two starts 10⁻⁸ apart separate with an exponent of about 0.19 per second (double pendulum: 1.38), so it is
only weakly chaotic. Over 30 s a small gap still grows a few hundred times (median) and up to 15 000 times. Blending neighbours is
not usable there, and the runs do not compress (7.2 kB). Off is therefore left out, apart from Solve's rest.

**Left out.** All machine sliders, the four weight sliders, Gentle and Off for releases, grabbing while the chain moves (the
"from rest" plan), drawn target curves (the five built-in examples are five runs).

## Room in R2

R2's free tier is 10 GB-month, then $0.015 per GB-month ([docs/usul.md](../../../docs/usul.md), checked 14 November 2026).
**The repository's indexes already list more than that** (Inference: summed from the index files, the bucket was not queried):
Fig. 13 9.3 GB (`notes/fig13/runs/r2/`), the replaced Fig. 15 runs 4.4 GB, the Fig. 2b films 1.3 GB, Figs. 3 to 8 0.13 GB; at least
15 GB. The double pendulum's 7.05 GB grid is in a GitHub release, not in R2. So each new GB is paid: Fig. 9 under $0.01 a month,
Fig. 10 about $0.03, Fig. 11 from rest about $0.07.

## Not verified

- Compute times were measured on this 4-core cloud machine, not on Kaggle. Fig. 11 assumes 0.031 s per 30 s run in JavaScript; a
  Kaggle model in Python would need compiled or vectorised code to match.
- Fig. 9 growing states, and the page's drawing fed from a table.
- Fig. 11 error over the full 7-axis range at more than 40 starts per grid; the hand's real speed range; packing and range requests.
- Fig. 10 compressed size with θ and E_aero included.

## Run the scripts

```bash
cd notes/sims/reports/sizes-figs-9-11
python3 fig9.py     # numpy; seconds
python3 fig10.py    # numpy; about 5 min
F=../../../../public/simulations/pendulum-control.html
for m in size interp lyap region corner; do node fig11.cjs $F $m; done; node fig11.cjs $F corner between
```
