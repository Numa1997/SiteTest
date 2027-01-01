```
Chapter 20 · The disc map watched for an hour · Part 6
Draws on: page section 54 (grid, step, projection, shares, pictures), the block "Play the hour back", problem 8 of section 55
Fixes: "the eye" → "the disc map", never set against the window map's 42.13 % (audit 1.2; parts.md part 6); run history
       (processor, cloud computer, Kaggle guard, GitHub's computers, merge test) moved to the Data note (audit 1.6);
       (91) R → √E_max and the half-cell sentence added; (92) written ΔE ∝ t Δt⁴ with the linear growth marked as an
       assumption, h → Δt; (93) x → z, g = ∇H written out, the factor gets no letter; (94) k* → n*; the step size cites
       A:steps; "Play the hour back" gets a number (Figure 20.2) and its colour sentence cites 15:scale
Provides anchors: 20:grid (20.1), 20:error (20.2), 20:projection (20.3), 20:tstar (20.4), 20:disc (20.5)
Notation added: none
Open: none beyond Part 6's list in chapter 21 (the energy error at 3900 s is not recorded in these notes; only that the runs
      did not stop on their 10⁻⁸ guard)
Cold read (12 Dec): the projection written with SI numbers from the start (units of ∇H); "choose f" made explicit; energy error
      given as a relative error at 2000 s; grid differences 79 and 42; the further-hour estimate recomputed (3 900 to 4 400
      points, 0.47 to 0.53 %); "four in five" above 300 J; §20.4 says the window map and the rings were not re-examined;
      Hairer–Lubich–Wanner §X.3 no longer cited for RK4 (it concerns symplectic methods); check names moved to the Data notes.
```

# 20 The disc map watched for an hour

## 20.1 The picture

A kitchen timer that runs one second fast in a minute is fine for an egg. On a marathon it is two minutes out. The longer
the watch, the more the clock's own small errors count. A computed pendulum has such a clock: each step of the computation is
a little wrong, and over an hour the little errors could add up to a different pendulum. So before we believe a long watch, we
must earn it. We watch every strike up to 600 J for 3900 s, 65 minutes, and count how many part and when. We also show why the
computed pendulum can be trusted that long: its energy, which the real pendulum keeps exactly, is kept to eleven digits.

## 20.2 What was watched: the disc map

Each strike of the hanging pendulum is a point on the spin and fold axes {8:XY}, where the strikes of one energy form a circle
of radius $\sqrt E$. A square grid of 1024 × 1024 points was laid over the disc out to $E_{\max} = 600$ J:

$$ X_j = -\sqrt{E_{\max}} + (j + 1)\,\frac{2\sqrt{E_{\max}}}{1024},\qquad
   Y_i = -\sqrt{E_{\max}} + (i + 1)\,\frac{2\sqrt{E_{\max}}}{1024},\qquad
   X_j^2 + Y_i^2 \le E_{\max} , \tag{20.1} % anchor 20:grid $$

with $i, j = 0, 1, \dots, 1023$, and the points inside the disc were kept. This is **the disc map**.

**How many points.** A disc fills $\pi/4$ of its square, so about $\tfrac{\pi}{4}\,1024^2 = 823\,550$ are expected. The count
is 823 471 (Fact, note 20.1). The grid of (20.1) runs from $-\sqrt{E_{\max}}$ plus one cell to exactly $+\sqrt{E_{\max}}$: it
is shifted half a cell from a grid centred on the disc, whose points would sit at $(j + \tfrac12)$ cells and number 823 592.
The two counts differ from $\pi/4 \cdot 1024^2$ by 79 and 42 points, the usual ragged edge of a disc drawn on squares.

Every point, with its twin {5:gap}, was followed for 9 360 000 steps of $\Delta t = 1/2400$ s, that is 3900 s
and the step at which the twins first stood 0.1 apart was stored.

**Not the window map.** Chapter 15's window map {15:window} is a different grid of 8 294 400 strikes over a different region,
watched 958 s. Its share of 42.13 % and this chapter's 16.93 % count different things and are not to be compared.

## 20.3 Why the clock was made finer

**The picture.** A computer cannot follow a smooth motion. It moves the pendulum forward in small steps, each a little wrong.
The method used for every map of this note is the fourth-order Runge–Kutta step: within one step it looks ahead four times
and averages the four slopes (appendix A).

**The error, step by step.**

*Step 1: one step.* The error the method makes in one step of length $\Delta t$ is of order $\Delta t^5$ [Runge–Kutta methods,
Wikipedia: "the local truncation error is on the order of $O(h^5)$, while the total accumulated error is on the order of
$O(h^4)$", $h$ being the step].

*Step 2: many steps.* A watch of length $t$ takes $t/\Delta t$ steps.

*Step 3: adding them up.* **Assumption:** the energy errors of the steps add with one sign, as a steady drift, rather than
partly cancelling. Then

$$ \Delta E(t) \propto \frac{t}{\Delta t}\,\Delta t^5 = t\,\Delta t^4 . \tag{20.2} % anchor 20:error $$

The growth in $t$ is the assumption of Step 3, not a theorem: errors that partly cancel would grow more slowly, and for some
problems errors grow faster. The power $\Delta t^4$ does not depend on it.

**Why energy.** The pendulum has no friction (chapter 1): its energy $E_0$ must stay exactly what the strike gave it. So any
change in the computed energy is the computer's own error, and it is the easiest error to measure.

**What was found** (Fact, note 20.2). With the step used for the earlier long watches, 1/1200 s {A:steps}, the energy of
the hardest strikes had drifted by up to 2.5 % by 2000 s. At 600 J, 2.5 % is 15 J, as if the pendulum had been struck a
second time.

**Two remedies, taken together.**

*Remedy 1: halve the step.* By (20.2), halving $\Delta t$ divides the error by $2^4 = 16$, at the price of twice as many steps.

*Remedy 2: put the energy back.* After every step the state $\mathbf z = (\theta_1, \theta_2, p_1, p_2)$ is moved back onto
its own energy. Its four components carry different units, rad and kg·m²/s, so a "length" of a step in $\mathbf z$ needs a
choice of how to weigh them. The computer simply uses the SI numbers, with the units dropped; we do the same here, so every
component below is a plain number. The steepest way back is then against the slope of the energy,

$$ \nabla H = \Bigl(\frac{\partial H}{\partial\theta_1},\ \frac{\partial H}{\partial\theta_2},\ \frac{\partial H}{\partial p_1},\ \frac{\partial H}{\partial p_2}\Bigr) . $$

Move the state a multiple $f$ of it, $\mathbf z \to \mathbf z - f\,\nabla H$. Expand $H$ to second order in $f$ (Taylor):

$$ H(\mathbf z - f\nabla H) = H(\mathbf z) - f\,|\nabla H|^2 + \tfrac12 f^2\,\nabla H^{\mathsf T}\,\mathsf{Hess}\,H\,\nabla H + O(f^3), $$

where $\mathsf{Hess}\,H$ is the matrix of second derivatives of $H$. Choose $f$ so that the first-order change
$-f|\nabla H|^2$ cancels the error $H(\mathbf z) - E_0$, that is $f = (H(\mathbf z) - E_0)/|\nabla H|^2$:

$$ \mathbf z \;\to\; \mathbf z - \frac{H(\mathbf z) - E_0}{|\nabla H|^2}\,\nabla H . \tag{20.3} % anchor 20:projection $$

Put this $f$ back into the expansion: the first two terms give $H(\mathbf z) - (H(\mathbf z) - E_0) = E_0$, and what is left is

$$ H_{\text{new}} - E_0 = \frac{(H(\mathbf z) - E_0)^2}{2|\nabla H|^4}\,\nabla H^{\mathsf T}\,\mathsf{Hess}\,H\,\nabla H + \dots , $$

of second order in the error. This is one step of Newton's method for the equation $H(\mathbf z) = E_0$ along the
direction $\nabla H$. Numerical analysts call such a step a **projection method** [Hairer, Lubich, Wanner, *Geometric
Numerical Integration*, 2nd ed., §IV.4 "Projection Methods", p. 109; cited for the name only, text not read].

**Why it is allowed.** The pendulum really does keep its energy, so the projection removes only the computer's error. It does
not hold the twins together, because each twin is moved back onto *its own* energy, and the twin's energy differs from the
pendulum's by the hair it was given. (Inference.) The choice of SI numbers made above is a convention: with any other
weighing of the four components the same construction, with the gradient weighed alike, still lands on $H = E_0$ to second
order, because only the first-order condition was used (Inference from the expansion above).

**Result** (Fact, note 20.2). With both remedies the largest relative energy error at 2000 s, $|H - E_0|/E_0$ over the
strikes still being watched, was $3.8\times10^{-11}$, where it had been 2.5 %. The runs were set to stop if it ever passed
$10^{-8}$; they ran to 3900 s.

## 20.4 What it changes in the older pictures

The window map of chapter 15 (watched 958 s) and the earlier film of the eye to 2000 s were computed with the old step and no
projection (Fact, note 20.3).

- **Early partings stand.** Compared with the new watch, 96.6 % of the partings before 100 s happen within one second of the
  old time.
- **Late partings at high energy do not.** 831 points that the old 2000 s watch counted as parted, at a median energy of
  479 J and a median parting time of 1184 s, do not part in the new watch by 2000 s. Their twins stay about 0.005 apart,
  twenty times short of 0.1.

That the old watch's lost energy made those 831 partings is an **Inference**, not a test: they lie where the drift was largest
(hard strikes, long times), and they vanish when the drift is removed. For times past a few hundred seconds this chapter's
numbers replace the older ones of the disc. The window map of chapter 15 and the rings of chapter 18 were computed with the
same old step and were not re-examined this way; their late partings at high energy carry the same doubt. For the ring at
600 J, chapter 18 §18.4 compares it with a finer step and finds part of its parted share unexplained.

## 20.5 How many part, and when

A parting stored at step $n^*$ happened at {5:tstar}

$$ t^* = n^*\,\Delta t = \frac{n^*}{2400}\ \mathrm s . \tag{20.4} % anchor 20:tstar $$

Count the points whose $t^*$ is below a time $t$ and divide by 823 471: that is the share parted by $t$, Figure 20.1. (Fact,
note 20.4, for every number in this section.)

- The first pair parts at 0.19 s.
- By 1 s only 0.26 % have parted; by 10 s, 12.2 %; by 100 s, 16.0 %.
- By 3900 s,

$$ \frac{139\,451}{823\,471} = 16.93\ \% \tag{20.5} % anchor 20:disc $$

- **Most chaos is quick:** 72 % of all partings happen in the first 10 s, 95 % in the first 100 s.
- **The rest is a trickle that does not stop.** 3386 points part after 958 s, 2266 after 2000 s: 1120 between 958 and 2000 s,
  1223 between 2000 and 3000 s, 1043 in the last 900 s. That is 1.07, 1.22 and 1.16 points per second:
  a steady pace of about one point every second of watch.
- **The late ones are hard strikes.** Of the 2266 after 2000 s, 1818, four in five, lie above 300 J; their median energy is
  458 J.

**A lower bound.** The curve of Figure 20.1 is still rising at 3900 s, so 16.93 % is a lower bound on the share that ever
parts, not its value. At the paces above, 1.07 to 1.22 points per second, each further hour would add about 3 900 to 4 400
points, 0.47 to 0.53 % of the disc (Inference; it assumes the pace stays steady, which has not been tested).

**Figure 20.1** (page Figure 54.1). The share of the 823 471 points of the disc map whose twins have parted, against the time
on the watch. Across: time in seconds, logarithmic, 0.1 to 3900 s. Up: the share parted, 0 to 17 %. The curve is the
cumulative count from the stored parting steps, in 60 bins even in $\ln t$. Dashed vertical lines mark 958 s and 2000 s, the
ends of the two older watches; a label marks 16.9 % at 3900 s. The curve has not flattened at the right edge.

## 20.6 What the picture shows

Played back in time, the disc map fills in a fixed order (Fact: Figures 20.2 and 20.4).

- In the first second a few points light up along the lines at 60°, the separatrix directions where the elbow just folds over
  {9:chis}.
- By ten seconds the ring between 9.8 and 39.2 J is mostly lit. These are the energies at which one rod or both can just go
  over the top: $2U_2 = 9.8$ J lifts the lower rod over, $2(U_1 + U_2) = 39.2$ J both (chapter 1). Points that part between
  10 and 100 s fill in later, some of them below 9.8 J.
- The middle stays black: a gentle strike swings calmly and its twin never leaves it.
- Further out the lit region narrows into four arms, the trunks of chapter 18 {18:tree} seen on the disc, thinner the harder
  the strike; between them the black returns, because a very hard strike whirls the rods round in an orderly way.
- The late partings sit at the outer ends of the arms and along their edges.

Colour on every picture of this chapter is the parting time alone, on the Fig. 13 scale {15:scale}; black is "not parted by
3900 s".

**Figure 20.2: Play the hour back** (page block "Play the hour back"). The whole disc map, 823 471 points out to 600 J,
replayed from the stored parting times: each point turns from black to its colour at the moment its twins parted. Speeds: real
time, 10 or 100 times faster; at 100 times the hour takes 39 s. Axes: $X$ across and $Y$ up, in $\sqrt{\mathrm J}$, as in
(20.1). Colour by {15:scale}. Nothing is computed while it plays.

**Figure 20.3** (page Figure 54.2). Not the disc map: the window map of chapter 15, as struck. Each pixel is one strike,
$p_1$ across from $-14.4$ to $14.4$ kg·m²/s and $p_2$ up from $-8.1$ to $8.1$ kg·m²/s (every second strike of the stored
3840 × 2160 map; the picture carries no axes), so the eye leans as it was struck and is not straightened. Colour: the
parting time on {15:scale}, black not parted. The times are the window map's own, watched 958 s, except for the strikes of
the eye, whose times come from a later rerun watched 2000 s (the script `sheared13.py` at commit 410f8dfc, not on `main`; Kaggle run eyetime1): the picture
mixes two watches. Fact, checked by painting the stored map on {15:scale} and comparing pixels: 97.6 % of the pixels agree on
parted or not, 84.9 % within 16 colour levels; the rows are not flipped (`notes/fig13/visuals-check/fig20-3-readback.json`).
Inference: the rest are the eye's rerun times.

**Figure 20.4** (page Figure 54.3), the film "The eye, in time", 3 min 15 s, 17 scenes, from the 823 471 stored partings.
Scenes 1 to 12 are flat maps: one strike and its twin, every strike as a point, the paper straightened {8:XY}, then a
clock that lights each point at its parting time. Scenes 13 to 17 are three-dimensional. Height there is the parting speed,
$1/t^*$, in partings per second, up = faster; the film writes this at the top of every 3-D scene ("height: parting speed =
1 / parting time, per second"). A ruler on screen marks 5.3 per second (parted at 0.19 s, the top), 2 per second (0.5 s),
1 per second (1 s) and 0.5 per second (2 s); a point that parts late or never stays near the floor ("floor: slow or never").
The floor is the straightened disc map seen at a slant, with rings at 9.8 J, 39.2 J, 200 J and 600 J. Colour is the same
parting time as in the flat scenes {15:scale}, with its bar below the picture, so tall points are early and low ones late.
Only this version of the film (v4, approved 12 December 2026) is on the page.

> **Key result.** Watched for 3900 s with a step of 1/2400 s and the energy put back after every step (20.3), the relative
> energy error is $3.8\times10^{-11}$ at 2000 s, and 16.93 % of the disc map's 823 471 points part by 3900 s (20.5), a lower
> bound. 95 % of those part in the first 100 s; after that a trickle of about one point per second goes on to the end, four in
> five of the late ones from strikes above 300 J.

### Problems

**Problem 20.1.** (Page problem 8 of section 55.) By (20.2), by what factor does halving the step cut the energy error of a
watch? How many more steps does the watch then take, and why is the trade worth it? *Answer:* $2^4 = 16$; twice as many steps
(9 360 000 instead of 4 680 000 for 3900 s); the cost doubles while the error falls sixteenfold, so the error per unit of
computing falls eightfold.

**Problem 20.2.** Show that a single projection (20.3) applied to a state whose energy is off by $10^{-3}$ of $E_0$ leaves it
off by a number of order $10^{-6}$ of $E_0$, and that a second projection would leave $10^{-12}$. Which assumption about
$\mathsf{Hess}\,H$ do you need?

**Problem 20.3.** With $E_{\max} = 600$ J and 1024 cells across, how wide is one cell in $\sqrt{\mathrm J}$? What energy
difference does one cell make on the ring of 300 J? *Answer:* $2\sqrt{600}/1024 = 0.0478\ \sqrt{\mathrm J}$; $dE = 2\sqrt E\,dX
= 2 \times 17.32 \times 0.0478 = 1.66$ J.

### Data and checks

20.1 The disc map: run eye-live v1, index `notes/fig13/runs/r2/eye-live-v1.json`; state notes `notes/fig13/eye-live/state.md`.
How it ran: every second row and column, 205 892 points, ran first on a processor, to 2100 s in a cloud computer and on to
3900 s on Kaggle, where its 11-hour guard stopped it; the other 617 579 points then filled in the grid on GitHub's computers,
with the same arithmetic, to the same last step. In the merged map the first points are identical bit for bit, and 500 points
recomputed for a test gave the same verdict in 500 cases and the same step in 99 %. Merge report: R2
`data/fig13/fractal-time/eye-live/v1/checks/organiser-survey-2026-12-09/survey.json`. The state of every point not parted
by 3900 s, pendulum and twin, is stored in R2 `data/fig13/fractal-time/eye-live/v1/state/k0009360000.npz`.

20.2 The step and the projection: `tools/fig13/eye_live/dp_kernel.c` (projection after each step, $\nabla H$ at line 17, in SI
numbers); the energy errors (2.5 % by 2000 s with 1/1200 s; $3.8\times10^{-11}$ with both remedies, "energy error 3.8e-11" at
2000 s): `notes/fig13/eye-live/state.md`, 8 December. The quantity logged is the largest relative error
$|H - E_0|/E_0$ of pendulum and twin over the points still together (`tools/fig13/eye_live/engine.py` lines 122–130); every
part of the run stops above `E_TOL = 1e-8` (engine.py lines 29, 138; `kaggle_fill.py` lines 28, 194; `fill_shard.py` lines 16, 74). The value at 3900 s is not in these
notes. The page cites Hairer, Lubich and Wanner §IV.4 as well. Step sizes of the other maps: appendix A {A:steps}.

20.3 The 96.6 % and the 831 points: R2 `data/fig13/fractal-time/eye-live/v1/checks/check2000.json`.

20.4 The shares, the trickle and Figure 20.1: survey.json above, recounted by `tools/fig13/organiser/eye_long.py`.
Figures 20.3 and 20.4: index `notes/fig13/runs/r2/eye-in-time-film.json` (PNG 1 MB; MP4 41 MB, SHA-256 2dc2caae…).

20.5 Algebra and arithmetic: `part6_checks.py` (output `part6_checks.out.txt`, 0 failures): `20.grid` (823 471, 823 592),
`20.diff` (differences 79 and 42), `20.half`, `20.steps` (9 360 000), `20.err`, `20.proj`, `20.proj2` ((20.3) and its second-order
residual, run on the equal-rod energy with $V = 0$ hanging), `20.share` ((20.5)), `20.trickle`, `20.rate`, `20.top` (1818 of
2266), `20.extra` (3 900 to 4 400 points per hour), `20.film`, `20.pr`.

### Sources used

- "Runge–Kutta methods", Wikipedia, <https://en.wikipedia.org/wiki/Runge%E2%80%93Kutta_methods>, section on the classic
  fourth-order method: local error $O(h^5)$, total $O(h^4)$ (read).
- E. Hairer, C. Lubich, G. Wanner, *Geometric Numerical Integration*, 2nd ed., Springer (2006): §IV.4 "Projection Methods",
  p. 109, cited for the name of the method only (located in the table of contents of the open extract at unige.ch; the text
  itself not read). Its §X.3 on linear error growth was cited in an earlier draft for (20.2); it sits in the chapter on
  symplectic methods (by its place in the table of contents), not on RK4, and is no longer cited.
