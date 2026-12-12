```
Appendix A · How the page computes · Part 5
Draws on: page sections 11 (live integration and the plate), 24 (bench and offline search, method part), 35 (the controller
          program, computation part), 36 (checks), 41 (the step sentence), 52 (how we know), 54 ("why the clock was made
          finer", cross-cited; its own derivation is chapter 20)
Fixes: the step contradiction between sec. 41 ("h = 0.05/120 = 0.417 ms (or 2h)") and sec. 54 ("the step of every earlier
       map, 1/1200 s"), settled from the code (A.3); (92)'s growth in proportion to t marked as an assumption (A.2);
       run names and file paths moved out of the chapters into this appendix and the Data notes
Provides anchors: A:steps (Table A.1), A:checks (A.6)
Notation added: none. Seam repair (12 Dec): the RK4 stages are now ż⁽¹⁾ … ż⁽⁴⁾, the state z, the step Δt (notation.md), not
                k₁ … k₄, x, h; the code's `h` is named only as code. (Old note: the RK4 stages were written k₁ … k₄ as the source writes them; they clash with no
                symbol used near them, but the assembly may prefer "the four slopes" in words.)
Open: the window map, on which chapter 15's shares are counted, ran at 2h = 1/1200 s although the kernel's own comment says
      "measurements use h" (A.4). The effect on the shares is bounded only by one test line (A.4), not measured on the
      window; the units of the disc map's energy errors are not recorded.
Cold read (12 Dec, P5): file paths and code names moved from the table and the prose to Data notes A.1–A.4 (table column
      "Record"); "below the precision printed" corrected (±0.07 points is coarser than the two decimals); the second-machine
      and second-integrator claims limited to what was sampled; Δt, τ, D of the plate renamed Δt_frame, t_trail, Ξ
      (notation.md); "an eighth of the step" → 1/9600 s, a quarter of the run's step; corner strike 3470 J (by (1.18), not
      the page's 3450 J); Hamilton's equations are (1.14); "the window map and after" instead of "chapters 15 to 18"; page
      remarks to the Data notes; Hairer–Lubich–Wanner no longer cited for content.
```

# A How the page computes

## A.1 The picture

A computer cannot follow a smooth motion. It walks the pendulum forward in small steps, like a hiker who looks at the slope
under her feet, walks a little way in that direction, looks again, and so on. Each step is a little wrong, because the
slope changes during the step. The art is to look at the slope cleverly and to take steps small enough that the errors stay
below what matters, for as long as the watch lasts.

This appendix says which walking rule the page uses, how long each step is for every picture and number in the story (one
table), why the arithmetic must carry 16 digits and not 7, and how each result was checked.

## A.2 The walking rule: fourth-order Runge–Kutta

The state is $\mathbf z = (\theta_1, \theta_2, p_1, p_2)$ and Hamilton's equations (1.14) give its velocity as a function of
the state, $\dot{\mathbf z} = \dot{\mathbf z}(\mathbf z)$, the velocity field of chapter 4. Over one step of
length $\Delta t$ the classical fourth-order Runge–Kutta method (RK4) looks at the slope four times and averages:

$$ \begin{aligned}
\dot{\mathbf z}^{(1)} &= \dot{\mathbf z}(\mathbf z_n), & \dot{\mathbf z}^{(2)} &= \dot{\mathbf z}\big(\mathbf z_n + \tfrac{\Delta t}2 \dot{\mathbf z}^{(1)}\big),\\
\dot{\mathbf z}^{(3)} &= \dot{\mathbf z}\big(\mathbf z_n + \tfrac{\Delta t}2 \dot{\mathbf z}^{(2)}\big), & \dot{\mathbf z}^{(4)} &= \dot{\mathbf z}\big(\mathbf z_n + \Delta t\,\dot{\mathbf z}^{(3)}\big),
\end{aligned}\qquad
\mathbf z_{n+1} = \mathbf z_n + \frac{\Delta t}6\big(\dot{\mathbf z}^{(1)} + 2\dot{\mathbf z}^{(2)} + 2\dot{\mathbf z}^{(3)} + \dot{\mathbf z}^{(4)}\big). \tag{A.1} $$

In words: the slope at the start; the slope half a step ahead, reached with the first slope; again half a step ahead,
reached with the second; and the slope a full step ahead, reached with the third. The weights 1, 2, 2, 1 (over 6) are
Simpson's rule for the integral of the slope over the step (Sources: Wikipedia, "Runge–Kutta methods", section "The
Runge–Kutta method").

**How wrong is one step.** Expand the exact solution and (A.1) in powers of $\Delta t$. The weights are chosen so that the two
agree in the terms $\Delta t, \Delta t^2, \Delta t^3, \Delta t^4$; the first disagreement is in $\Delta t^5$. So the error of one step, the *local error*, is
proportional to $\Delta t^5$, with a factor set by the higher derivatives of the motion (same source: "the local truncation error is on the
order of $O(h^5)$, while the total accumulated error is on the order of $O(h^4)$").

**How wrong is a whole watch.** A watch of length $t$ takes $t/\Delta t$ steps. If the local errors simply added up, the
total would be $(t/\Delta t)\cdot\Delta t^5 = t\,\Delta t^4$ times that factor:

$$ \Delta E(t) \propto t\,\Delta t^4 . \tag{A.2} $$

Two things in this line are assumptions, not results.

1. *That errors add.* They can also partly cancel (then the total grows more slowly than $t$) or be amplified by the motion
   itself (then faster). For a chaotic motion, an error made at one moment grows like the twins' gap (chapter 5), so the
   *state* error is not described by (A.2) at all after a few seconds; only a quantity the motion keeps, the energy, can be
   tracked this way.
2. *That the energy error grows in proportion to $t$.* This is the simplest guess (Data note A.2a). It was not derived. What was measured (A.4) is the energy error at one step and two
   watch lengths, and those numbers stand on their own. Chapter 20 {20:error} uses (A.2) only for the factor
   $2^4 = 16$ gained by halving the step, which needs only the power $\Delta t^4$, not the growth in $t$.

The robust content of (A.2) is the power: halving the step divides the error by 16 and doubles the work.

## A.3 One table of steps ★

Every picture and number of the story was computed with RK4 (A.1) in 64-bit arithmetic, except where the table says
otherwise. The step of each was read from the code that made it (Fact; the file and line of each row are in Data note
A.1, numbered as in the last column).

| What | Where in the story | Step | Watch | Record |
|---|---|---|---|---|
| Live pendulums of the garden (the cells) | ch. 2 and Part I pictures | 1/4500 s = 0.222 ms | live | A.1 (1) |
| The bench (closed orbits, live check) | ch. 12–13 | 1/9000 s = 0.111 ms | live | A.1 (2) |
| Glow map, 921 600 twin pairs | ch. 6 | 1/2400 s = 0.417 ms | 6.67 s (16 000 steps) | A.1 (3) |
| First parting-time map A1 | 15.4 | 1/2400 s | 31.9 s | A.1 (4) |
| Ratio sweeps (mass and length ratio) | ch. 10 | 1/2400 s | 31.9 s | A.1 (5) |
| **Window map** (8 294 400 strikes) | ch. 15 | **1/1200 s = 0.833 ms** (twice the base step) | 95.8 s, then 958 s | A.1 (6) |
| Leaf at 91.06 J | ch. 16 | 1/1200 s | 319 s | A.1 (7) |
| Energy rings (the wall, the tree) | ch. 16, 18 | 1/1200 s | 958 s | A.1 (8) |
| Islands, ruler, swing at 40 J | ch. 17 | 1/1200 s | 600 s strobe, 60 s paths | A.1 (9) |
| Trunk windows (edges of the four trunks) | ch. 18 | 1/2400 s × √(600 J/E), no energy projection | 3000 t₀ × √(600 J/E) | ch. 18, Data note on the windows |
| GPU against processor checks | A.6 | the job's own step (each map compared at its own step); the separate check job at 1/2400 s | per job | A.1 (10) |
| **Disc map** (823 471 strikes) | ch. 20 | **1/2400 s, with energy projection** | 3900 s | A.1 (11) |
| Controller, one control step | ch. 14 | T/2400 = 1.108 ms | live | A.1 (12) |
| Controller, integration inside a control step | ch. 14 | 4 sub-steps of 0.277 ms | live | A.1 (13) |
| Butterfly lap drawn in the browser | ch. 13–14 | at most 0.2 ms | one lap | A.1 (14) |
| Offline search, butterflies, release checks | ch. 12–14 | adaptive (DOP853) | per orbit | A.1 (15) |

Table A.1 (anchor A:steps). DOP853 is an adaptive Runge–Kutta method of order 8 that chooses its own step to keep the
estimated error below the given tolerances (rtol relative, atol absolute).

**Which step the maps used.** The offline kernel's base step is $0.05/120$ s $= 1/2400$ s, and the glow map, A1 and the
GPU checks used it. Every parting-time map after A1, the window map, the leaf and the rings, ran at twice the base step,
$1/1200$ s. So: *every parting-time map after A1 (window map, leaf, rings; chapters 15 to 18) was computed with steps of
1/1200 s; the disc map of chapter 20 with 1/2400 s and an energy projection* (Inference from the code lines of Data note
A.1, which are the only evidence; no run log contradicts it). The page's two statements about the step are reconciled in
Data note A.2a.

## A.4 Is the step small enough?

Three measurements answer this for the three kinds of work.

**The glow map.** At a step of 0.05/30 s, the step our first map took over from 2swap's description of his renderer
(Data note A.2), the highest-energy corner of the map showed twin divergence that was the integrator's, not the
pendulum's. For the corner strike $\mathbf p = (-34, 19)$ the twins' mean gap was $2.35\times10^{-2}$ at that step,
$9.13\times10^{-4}$ at a quarter of it, and $9.10\times10^{-4}$ at a sixteenth (Fact: Data note A.2, 8 November 2026). A
quarter of the step was taken: the answer had stopped changing.

**The parting-time maps at 1/1200 s.** On a line of 3 072 strikes through a stripe of A1's zoom, doubling the step from
1/2400 s to 1/1200 s changed the parting time by more than 0.01 s for 0.07 % of the strikes, and doubling again to 1/600 s
for 0.62 % (Fact: Data note A.2). The kernel's own rule, written beside that test, is "Pictures may use 2h; measurements
use h". The window map is both a picture and the source of chapter 15's shares. A share $\Sigma(t)$ changes only where a
parting time crosses $t$. If 0.07 % of the window's strikes moved as on the test line, the shares would be safe to about
±0.07 points, which is coarser than the two decimals printed: 42.13 % should be read as 42.1 % (Inference). The test line
was 3 072 strikes in one stripe, all parting between 22 s and 84 s; late partings near 958 s were not tested, and they may
be more sensitive to the step (Open; a rerun of the window at 1/2400 s would settle it).

**Long watches and the energy.** The pendulum has no friction, so its energy must stay what the strike gave it; any change
is the computer's own error. At 1/1200 s without projection, plain RK4 lost up to 0.4 % of the energy in 300 s at 600 J and
2.5 % in 2000 s (Fact: Data note A.2). Two remedies were taken for the disc map: half the step, 1/2400 s, which by (A.2)
divides the error by 16, and after every step a projection of the state back onto its own energy, one Newton step along
the gradient of $H$ (derived in chapter 20 {20:projection}). Together they held the energy error to about $2\times10^{-12}$
in the checks and to $3.8\times10^{-11}$ after 2000 s of the disc map, and the twin gap agreed with a check run at
1/9600 s, a quarter of the run's step, to 0.03 in its base-10 logarithm (Fact: Data note A.2; page sec. 54). The records
do not say whether the two energy errors are in joules or relative to the strike's energy (Open); either way they are
millions of times smaller than the 0.4 % they replace. The projection does not hold the twins together: each twin is moved
onto *its own* energy, which differs from its partner's by the twin's head start (chapter 20).

**Live pendulums.** Running the page for 10 s of motion at 1/4500 s: the energy of the median pendulum changed by
$2\times10^{-5}$ J; the worst, the corner strike $(-32, 18)$, by 0.14 J of 3470 J, a relative error of $4\times10^{-5}$
(Fact: page sec. 11; the energy 3470 J is (1.18) at $(-32, 18)$, Data note A.2a). For a calm pendulum this shifts the timing slightly. For a chaotic one any error grows like the
twins' gap, so after a few seconds the drawn tangle is *one possible* tangle, not the one an exact computation would draw;
what stays true is its kind (Inference).

## A.5 Why 16 digits and not 7

The offline maps use 64-bit numbers, about 16 significant digits. The browser's graphics cards offer only 32-bit numbers,
about 7. A test on 2 000 random strikes of the window map's frame, watched $100\,t_0 = 31.9$ s: plain 32-bit RK4 gave the
same verdict as 64-bit on only 51 % of them, and called 88 % parted where the true share is 40 %; 64-bit states with 32-bit
forces gave 71 % (Fact: Data note A.3).

*Why* (Inference, from the same notes' diagnosis): the twins start $10^{-4}$ rad apart, and their gap is found by
subtracting two states. With 7 digits, a momentum of order 10 kg m²/s is stored to about $10^{-6}$, and every step adds a
rounding error of that size to each twin independently. That is noise only a hundred times below the starting gap, and
chaos amplifies it like any other difference, so the twins "part" from rounding alone. The notes found a cure (carry the
twin as its difference from the main motion, with the forces' differences written without subtracting nearly equal
numbers: 100 % same verdict), but no published picture uses the browser for parting times. That is why every parting-time
picture of the story is computed offline and only shown in the browser.

## A.6 How each result was checked ★

Anchor A:checks. Every check below is a Fact with its record in the Data note.

**The same arithmetic on two machines.** Every map ran on two graphics cards (Kaggle, two T4) by one kernel, and every run
was compared with the processor on its own random sample (for example 1 024 strikes, or 512 inside the leaf job):
identical unless stated. On the whole grid of the ratio sweeps, 1 036 800 strikes, the graphics-card kernel and the
processor agreed on 1 036 799, the last one a single step apart.

**An independent integrator.** An integrator written from a separate derivation of the equations recomputed 400 random
parted strikes of the window map, 400 states of the leaf to 319 s and 400 ring strikes to 958 s: 1 200 of 1 200 part at
exactly the stored step, and the not-parted ones stay not parted. Every share printed in the films was recounted from the
arrays, and 17 of 17 stored files match their SHA-256 fingerprint.

**The geometry.** $K(\mathbf p) = X^2 + Y^2$ (chapter 8) holds to $1.4\times10^{-13}$ J on 400 ring strikes; the leaf's
$p_1$ from (16.2) to $6\times10^{-14}$ J; the ruler's curvature recomputed against the stored one to $5\times10^{-7}$; the
data of chapter 17 carry 37 named checks, all passed.

**Labels corrected.** A check of the films found claims that went beyond the data: "never parted" for strikes watched
95.8 s; "watched 958 s" where only strikes near a parted one had been followed; "same states, same colours" for states
0.04 J apart. Each was corrected; chapter 15 states the window map's watch, chapter 16 the 0.04 J (Data note A.4).

**The bench and the controller.** The bench measures $\delta/2\pi$ for the 7-lobe rotating orbit at $(-30.04, 2.52)$
within $4\times10^{-5}$ of $4/7$ over 64 lobes (page sec. 24). The butterfly integrated in the browser (RK4, step at most
0.2 ms) agrees with the offline orbit (DOP853) to $3.9\times10^{-7}$ rad over a lap and closes to $4\times10^{-7}$; the
strike's energy agrees in both codes, 390.7777 J counted from $V = -19.6$ J hanging as the codes count it, which is
$E_B = 410.38$ J on this story's zero {13:strike}. One RK4 step per 1.108 ms control step let the free orbit drift
$2\times10^{-3}$ a lap, and a count of "30 of 30" made that way was withdrawn; with four sub-steps the drift is
$4\times10^{-6}$ a lap, and the catch count, repeated with 8 and 16 sub-steps, was 100 of 100 each time (page sec. 36).
The controller's gains computed in the browser by finite differences agree with those from the variational equations in
Python to three decimals (page sec. 36; the gains themselves are chapter 14).

**What cannot be checked by comparing two runs.** The time to the catch from one given start is not a fixed number: chaos
amplifies the last digit of the arithmetic, so two browsers disagree, and so does a strike changed by $10^{-6}$. Only
counts over many starts can be compared, and those are what the story reports (page sec. 36).

## A.7 The live picture: what is drawn and what is stored

Each live pendulum's tip is recorded every fifth step, 900 points a second. Each short piece of path deposits light on the
pixels it crosses, the same amount per unit length, so a place the tip passes ten times is ten times as exposed: the
brightness counts passes, as on a long-exposure photograph. Every frame the whole plate fades by
$e^{-\Delta t_{\text{frame}}/t_{\text{trail}}}$, where $\Delta t_{\text{frame}}$ is the time between two frames; the trail
memory $t_{\text{trail}}$ (1.5 s by default) is how long the plate remembers. The exposure $\Xi$ is turned into colour
through $\ln(1 + \Xi/\Xi_0)$, which keeps both faint single passes and bright crossings visible (Fact: page sec. 11).

*Where the drawing and the computation differ* (a rule of the project: say so). The plate shows passes, smoothed by the
fade and compressed by the logarithm; it is not a record of the states. The states themselves are not stored by the live
page. A pinned reading of a pendulum (chapter 2) reads the integrated state, not the plate.

**The controller as it runs.** While the catch runs, the controller computes a torque every control step of 1.108 ms from
the law of its phase, holds it, and integrates over the step with four RK4 sub-steps of 0.277 ms; the state is recorded
every four steps for the drawing. The run integrates 0.15 s ahead of the film's clock, so a press is answered at once; the
motion is computed as you watch, never replayed (Fact: page sec. 35; the phases and laws are chapter 14). Before it starts,
the browser integrates the butterfly from its strike and stores its 2 401 states, finds the linear response of one control
step by central differences ($10^{-6}$ in the state, $10^{-3}$ N m in the torque), and iterates the gain recursion of
chapter 14 round the lap until it changes by less than $10^{-9}$ of itself per lap, about 0.1 s in all.

## A.8 Where everything is

Every array, picture and film is kept in cloud storage, not with the text; an index of sizes and fingerprints, a list of
everything, one row per computation and one per picture are kept beside the notes (Data note A.5a). No run output is kept
in the repository (project rule).

## Key result

> All of the story's motions are computed by fourth-order Runge–Kutta in 64-bit arithmetic: live at 1/4500 s, on the
> bench at 1/9000 s; the glow map and the first parting-time map A1 at 1/2400 s; **every parting-time map after A1 (window
> map, leaf, rings; chapters 15 to 18) at 1/1200 s**; the disc map of chapter 20 at 1/2400 s with an energy projection; the controller at 1.108 ms in four
> sub-steps; offline searches adaptively (DOP853). One step's error is of size $\Delta t^5$, a watch's of size $\Delta t^4$; the growth
> of the energy error in proportion to the watch is an assumption, the power $\Delta t^4$ is not. 32-bit arithmetic gets the
> verdict wrong on half the strikes. Every stored map was spot-checked on a second machine (a random sample per run) and
> by a second integrator (400 strikes per data set: 1 200 of 1 200 agree).

## Problems

1. (Page problem 8.) By (A.2), by what factor does halving the step cut the energy error of a watch? How many more steps
   does the watch then take, and why is the trade worth it? *Answer:* 16; twice as many steps; sixteen times less error
   for twice the work, because the error falls as the fourth power of the step and the work only as the first.
2. A window map at 1/1200 s takes how many steps to watch 958 s? And the disc map to 3900 s? *Answer:* 1 149 600; at
   1/2400 s, 9 360 000 (page sec. 54 states 9 360 000).
3. Show that the RK4 weights 1, 2, 2, 1 over 6 integrate a slope $t^2$ exactly over $[0, \Delta t]$ if the second and third slopes are both
   taken at $t = \Delta t/2$. *Answer:* $\tfrac{\Delta t}6(0 + 2\cdot\tfrac{\Delta t^2}{4} + 2\cdot\tfrac{\Delta t^2}{4} + \Delta t^2) = \tfrac{\Delta t^3}{3}$. ✓
4. A momentum of 20 kg m²/s is stored with 7 significant digits. What is the smallest change it can show, compared with a
   twin offset of $10^{-4}$? *Answer:* about $2\times10^{-6}$, one fiftieth of the offset.

## Data and checks

**A.1 Steps.** Table A.1, read 12 December 2026, row by row (file and line of the step):
(1) Live pendulums of the garden (the cells): `public/simulations/momentum-spirographs.html` line 2005 (`H = 1 / 4500`).
(2) The bench (closed orbits, live check): `public/simulations/flower-hunt.html` line 238.
(3) Glow map, 921 600 twin pairs: `tools/fig13/chaos_map.py` line 24 (`h=0.05 / 30 / 4`).
(4) First parting-time map A1: `tools/fig13/kaggle_fractal_time.py` line 20 (`h=0.05 / 120`).
(5) Ratio sweeps (mass and length ratio): `tools/fig13/kaggle_ratio_study.py` line 32.
(6) Window map (8 294 400 strikes): `tools/fig13/kaggle_fractal_deep.py` line 25 (`h=0.05 / 120`), line 39 (`step_mult=2` in the picture settings), lines 92, 96, 104 (the follow-on jobs, `step_mult=2`), line 278 (`h = H0 * sm`).
(7) Leaf at 91.06 J: same file, line 43 (`step_mult=2`).
(8) Energy rings (the wall, the tree): same file, lines 57–85 and 100 (`step_mult=2`).
(9) Islands, ruler, swing at 40 J: `tools/fig13/kaggle_islands_film_data.py` line 21 (`h = 0.05 / 60`).
(10) GPU against processor checks: `kaggle_fractal_deep.py` lines 505–506 (a 512-point sample compared inside the leaf job; the other jobs alike), line 289 (check job, `step_mult=1`).
(11) Disc map (823 471 strikes): `tools/fig13/eye_live/phys.py` lines 13 and 17 (`HRUN = H / 2` with `H = 2 * 0.05 / 120`); projection `dp_kernel.c` lines 15–18, 62.
(12) Controller, one control step: `public/simulations/fig13/pendulum.js` line 72 (`M = 2400, H = T / M`, T = 2.659 s, line 16).
(13) Controller, integration inside a control step: same file, line 83 (`SUB = 4`).
(14) Butterfly lap drawn in the browser: same file, lines 37–41.
(15) Offline search, butterflies, release checks: `tools/fig13/hunt.py` line 28 (rtol 10⁻¹¹, atol 10⁻¹²); `butterfly_physics.py` line 31 (10⁻¹², 10⁻¹³); `release_check.py` (10⁻¹¹, 10⁻¹²).
The window map's step: base step `h = 0.05/120` s, and `step_mult = 2` in the picture settings and the follow-on jobs, so
`h = H0 * sm` = 1/1200 s. The disc map: `HRUN = H / 2` with `H = 2 * 0.05 / 120`.

**A.2 Step tests.** `tools/fig13/chaos_map.py` lines 25–26 (corner strike at h, h/4, h/16); `tools/fig13/kaggle_fractal_deep.py`
lines 15–16 (2h, 4h on 3 072 strikes, and the rule "Pictures may use 2h; measurements use h"); the line's strikes part
between 22.36 s and 84.20 s (`notes/fig13/fractal-time/deep/indicator.md` §6.3); `tools/fig13/eye_live/phys.py` lines 13–17
(energy loss at 1/1200 s; projection at 1/2400 s; "agrees with a run at H/8 to 3e-2 in log10", H/8 = 1/9600 s; "the energy
holds to 2e-12", no unit given); projection code `tools/fig13/eye_live/dp_kernel.c` lines 15–18 and 62, citing Hairer,
Lubich, Wanner IV.4; energy error at 2000 s 3.8 × 10⁻¹¹, no unit given: `notes/fig13/eye-live/state.md` line 27
(8 December 2026). The step 0.05/30 s: `tools/fig13/chaos_map.py` lines 6–7 and 24–26, which take it from swaptube's
`PendulumFractal.cu` and a project file of 2swap's video ("4000 steps of 0.05/30 s"); that attribution is the code
comment's and was not checked against swaptube's source here.

**A.2a Corrections to the page.** The page's (92) wrote ΔE(t) ≈ c t h⁴ (its h is the step Δt, its c a constant; neither
letter is kept), as if derived. Section 41 wrote "the step h = 0.05/120 = 0.417 ms (or 2h)", section 54 "the step of every
earlier map, 1/1200 s": both are true of different maps, and section 41's "(or 2h)" hid that the doubled step was the rule
after A1. Section 11 gives the corner strike (−32, 18) as 3450 J; (1.18) gives
6/7·1024 + 18/7·576 + 24/7·324 = 877.7 + 1481.1 + 1110.9 = 3469.7 J.

**A.3 32-bit tests.** `notes/fig13/fractal-time/deep/state.md` lines 276–285 (from line 278: random strikes of "the eye",
the window map's frame, at 100 units = 100 t₀), tests in `notes/fig13/live/` (2 000 random pixels each, results in the
.json files there).

**A.4 Checks.** GPU against processor on the sweeps' grid: `notes/fig13/collection/mother/INDEX.md` line 36
(`kaggle-one.json`, `notes/fig13/runs/one/kaggle-vs-cpu.json`), run `fig-13-one` v1, 6 December 2026. Independent
integrator, recounts and SHA-256: `notes/fig13/collection/films/audit/AUDIT.md` lines 14, 27–31, 38 (scripts `a1_eye.py`,
`a3_leaf_rings.py`, `a2_black.py`). Chapter 17's 37 checks: `public/simulations/fig13/ruler/islands_combined.json`, key
`checks`. Bench and controller: page sections 24 and 36; repeat with `node tools/fig13/catch_stats.cjs` and
`python3 tools/fig13/release_check.py` (as the page states).

**A.5 Symbolic checks** of (A.2)'s factor, the problems and the corner strike's energy: `P5-check.py`.

**A.5a Where everything is.** Cloudflare R2, served under `/r2/`; index of sizes and SHA-256 fingerprints in
`notes/fig13/runs/r2/`; a list of everything in `notes/fig13/organiser/INVENTORY.md`; one row per computation in
`notes/fig13/RUNS.md`; every picture in `notes/fig13/PLOTS.md`.

## Sources used

- Wikipedia, "Runge–Kutta methods", section "The Runge–Kutta method" (the classical RK4 formula, its Butcher tableau with
  weights 1/6, 1/3, 1/3, 1/6, and "the local truncation error is on the order of O(h⁵), while the total accumulated error
  is on the order of O(h⁴)"), opened 12 December 2026.
- E. Hairer, C. Lubich, G. Wanner, *Geometric Numerical Integration*, 2nd ed., Springer (2006), §IV.4 (projection
  methods): cited by the project's code; located, not opened, and not used for content here. The derivation of the
  projection is chapter 20's, which carries its source.
- Project code and notes, as in the Data notes above.
