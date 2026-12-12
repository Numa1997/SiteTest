```
Chapter 21 · Limits and open questions · Part 6
Draws on: page sections 13 ("Limits and what comes next"), 24 ("What is not shown yet"), 38 ("Limits and the next model"),
          55 (the limits paragraph)
Fixes: four scattered limit lists merged into one, each limit with the chapter it belongs to (parts.md part 6); "Shiriaev and
       co-workers" (sec. 38) given a full reference; the motor equation written without V, which is the height energy here
Provides anchors: none
Notation added: none
Open: the list "What this part could not justify" (§21.6) is the honest residue of Part 6; it is not resolved here
Cold read (12 Dec): friction row corrected (a slowly losing pendulum can drift into the chaotic iris); ring watch and step
      stated, and the 600 J gap of chapter 18 added (§21.3 row, §21.6 item 9); ratio-sweep row names its line; leaves row
      rewritten; the motor equation in words (Λ and I were taken); drift rate c -> ḋ; log constant c -> ε_c; further-hour
      numbers recomputed; page talk reduced to handles; Dullin and the two preprints cited as read by the chapter 18 work.
```

# 21 Limits and open questions

## 21.1 The picture

A map of a coastline is honest when its legend says what scale it was drawn at, which survey it comes from and which bays
were never visited. This chapter is that legend for the whole story. Each limit is stated once, with what it changes and the
chapter where the result it limits lives. Nothing here is a plan of new work; it says what the results do and do not cover.

## 21.2 The model

| Limit | What it changes | Where |
|---|---|---|
| **No friction** at the pins and no air drag. | Energy is kept exactly ($E$ fixed after the strike), which every map relies on. A real pendulum loses energy, so over a long watch it drifts down through the energies of the maps, and a calm hard strike may drift into the chaotic iris (9.8 to 39.2 J); the long-watch results (chapters 15 to 20) describe the ideal pendulum only. | 1 |
| **The strike is instantaneous.** | A strike changes the momenta and not the angles {2:sheet}. A real blow of duration $t_b$ also moves the rods a little during the blow. | 2 |
| **Equal uniform rods** in most maps. | The streak angle 60° and the trunks at 60°, 120°, 240°, 300° come from $I_f/I_s = 1/4$ {9:chis}, true for equal rods only. Other rods move them (chapter 10). | 9, 10, 18 |

## 21.3 The measurements

| Limit | What it changes | Where |
|---|---|---|
| **The sheet is one slice** of the four-dimensional state space: the pendulums that start hanging still. | A pendulum released from a raised position is not on it. Every map of strikes describes this slice only. | 2 |
| **The verdict depends on the twin and the threshold.** The twin starts $d_0 = 10^{-4}$ away; parting means $d \ge 0.1$; the early glow of chapter 6 used a watch of 6.67 s and $v > 0.5$. | It is a finite-time measure, not a Lyapunov exponent. For a chaotic strike a different twin or threshold shifts $t^*$ by a little (worked example below), not the verdict; for an orderly strike near a chaotic layer it can change the verdict (the 0.29° drift band of chapter 18). | 5, 6, 18 |
| **Finite watches.** 958 s for the window map and the rings (on the rings above 200 J only near parted strikes; the others 95.8 s); 3900 s for the disc map; 31.9 s for the ratio sweeps. | Every "not parted" means "not parted by $t_w$". The disc map's share, 16.93 %, is still rising at 3900 s, so it is a lower bound {20:disc}. | 15, 18, 20 |
| **The ratio sweeps watched 31.9 s only** (four lines of 48 shapes each, appendix B.4). | Their colours stop early on the scale {15:scale}. On the line that changes the length ratio $\lambda$ alone (equal masses), 9.7 % parted at $\lambda = 0.25$ and 23.2 % at $\lambda = 1.56$. They are not comparable with the 958 s maps. | 10 |
| **The section is one cut**, at $\theta_1 = 0$ {4:strobe}. | A motion whose upper rod seldom passes straight down fills it slowly. | 4 |
| **Only two leaves were computed in full**: 91.06 J (the stored leaf of the book, chapter 16) and 40 J (the islands, chapter 17). | Statements about tori and islands are about those two energies. | 4, 16, 17 |
| **The fractal dimension is one window.** $D \approx 1.55 \pm 0.05$ over 2.5 decades, at the right edge of the calm island. | Other windows and other borders are not measured. The window map's border gave no dimension at all (its local slope bends). | 19 |
| **The width law ends at 19 200 J.** | {18:width} is measured from 600 to 19 200 J; beyond that it is an extrapolation. | 18 |
| **The old long watches lost energy.** With the step of 1/1200 s and no projection the energy drifted up to 2.5 % by 2000 s. The window map, the leaf and the rings used that step. | Late partings at high energy in the older pictures are not reliable; 831 of them vanish in the corrected watch of the disc. Early partings stand (96.6 % within 1 s). The window map and the rings were not re-examined; at 600 J the ring's 4.3 % exceeds a finer-step count, 3.22 %, by a margin whose cause is open. | 15, 18, 20 |

**Worked example: how much the threshold matters.** For a chaotic strike the twins' gap grows exponentially at the
Lyapunov rate $\sigma$ {5:lyapunov}, $d(t) \approx d_0 e^{\sigma t}$. Parting at $d = 0.1$ then gives

$$ t^* \approx \frac{1}{\sigma}\ln\frac{0.1}{d_0} . $$

Replace the threshold 0.1 by $a \times 0.1$, or the twin $d_0$ by $d_0/a$: in both cases $t^*$ grows by $\ln a/\sigma$. For
$\sigma = 1.2$ per second (page problem 1), $t^* = \ln(1000)/1.2 = 5.76$ s; doubling the threshold adds $\ln 2/1.2 = 0.58$ s,
a twin ten times closer adds $\ln 10/1.2 = 1.92$ s. The verdict at 958 s is untouched. For an orderly strike the gap grows
only linearly, $d \approx d_0 + \dot d\,t$ with a steady rate $\dot d$ {4:twist}, so $t^* \approx (0.1 - d_0)/\dot d$ and
doubling the threshold nearly doubles $t^*$: there the threshold and the watch length decide the verdict. This is why the orderly
band beside a trunk "parts" in a long watch (chapter 18). (Inference, from the two growth laws.)

## 21.4 The theory

| Limit | What it changes | Where |
|---|---|---|
| **The streak argument is not proved for this system.** | The streaks at 60° rest on the standard picture of chaos near a separatrix, supported by measurement. | 9 |
| **Why the width falls as $E^{-0.866}$ and not as $1/E$ is open.** | A logarithmic factor is a candidate (18.5), untested; which class of shaken systems the double pendulum belongs to is not settled. Dullin (1994) and two recent preprints treat chaos at the double pendulum's separatrix but give no law for the high-energy fall (read in full by the work behind chapter 18; not reread for this text). | 18 |
| **The mechanism of the fractal border is not shown.** | That a Cantor-set-times-line border comes from a set of motions that never part is an Inference from the general theory. | 19 |

## 21.5 The catch

The catching controller (chapter 14) works on an ideal machine. The pins have no friction; the motor makes exactly the torque
asked, at once, held over each 1.1 ms; the controller knows the state exactly. A real machine would add (page sec. 38):

- **Friction.** At 9 whirls a second it would drain the butterfly's energy and make the motor work all the time, not only to
  catch. How fast it would drain it has not been calculated (§21.6, item 8).
- **The motor's electrical dynamics.** Between the command and the torque stand the winding's resistance, its inductance and
  the back-emf. In words: the supply voltage equals the resistance times the current, plus the inductance times the rate of
  change of the current, plus $k_t\dot\theta_1$, where $k_t$ is the motor constant. ($k_t = 2.5$ N·m/A is assumed on the catch
  station, not part of the model; appendix B.)
- **Measurement.** An encoder reads angles; the momenta $p_1, p_2$ must be estimated by an observer.
- **Speed limits** of the motor.

**No proof of global success.** The measured catch rate is a statistic over 100 starts, not a theorem.

**Two next models.**

- A **transverse (orbital) linearisation**, which linearises the motion only across the target orbit, so that the timing
  along the orbit drops out of the design. Reference: A. S. Shiriaev, L. B. Freidovich, S. V. Gusev, "Transverse
  linearization for mechanical systems with several passive degrees of freedom with applications to orbital stabilization",
  Proc. 2009 American Control Conference, St. Louis, 10 to 12 June 2009, p. 3039, open at
  <https://folk.ntnu.no/skoge/prost/proceedings/acc09/data/papers/0312.pdf> (abstract read: the method builds a moving
  Poincaré section around the orbit and designs on the linearised transverse dynamics).
- **Model-predictive control**, which plans the approach over a lap instead of waiting for it. No source is cited for it
  here.

## 21.6 What is not shown, and what this part could not justify

**Not shown yet** (Fact: page sec. 24 and 13).

- The stable partners of the three unstable butterflies (chapters 12 and 13).
- Rotating orbits of 6 and of 9 to 12 lobes with gravity: Newton's method did not converge from the starting kicks tried
  (chapter 12, appendix A).
- The same orbit hunt, and the same maps, for point masses and for unequal rods (chapters 10 and 12).

**Claims of Part 6 that rest on Inference or on nothing.** Listed so that a reader can see them, not papered over.

1. The cause of the exponent $-0.866$ (chapter 18): the logarithmic correction (18.5) is consistent with the data only if
   $\varepsilon_c \approx 20$, and $\varepsilon_c$ is not known from theory.
2. Which of Soskin and co-workers' two classes of shaken systems the double pendulum belongs to (chapter 18).
3. That the ratio of the shake's frequency to the elbow's does not change with $E$ (chapter 18, from {11:scaling}): an
   Inference from the scaling of the motion with gravity off.
4. The extent of the calm island beyond the coarse window (chapter 19): not mapped.
5. That the 831 vanished partings were made by the old watch's lost energy (chapter 20): an Inference.
6. That energy errors grow linearly in $t$, (20.2): an assumption.
7. That the late trickle of about one parting per second continues past 3900 s, giving 0.47 to 0.53 % per further hour
   (chapter 20): an Inference from a steady pace over 2900 s.
8. How fast friction would drain the butterfly (§21.5): page sec. 38 says "within seconds", without a calculation.
9. What makes the ring at 600 J part 4.3 % when the chaotic share is 2.43 % and a finer-step count of the same windows gives
   3.22 % (chapter 18): the last 1.1 points may come from the ring's longer step or from its coarse spacing; not settled.
10. Whether the soft edge of the 60° trunk at 100 to 150 J, and its outward move with a longer watch, is chaos or slow drift
   (chapter 18): measured with the parting test only.

### Data and checks

21.1 The limits are collected from the page, sections 13, 24, 38 and 55 (main at 8d81caa). The ratio sweeps:
`notes/fig13/runs/r2/kaggle-lam48.json`.

21.2 Arithmetic of the worked example: `part6_checks.py`, checks `21.shift` (5.76, 0.58, 1.92 s) and `21.lin` (linear
growth) (output `part6_checks.out.txt`, 0 failures).

21.3 The ratio-sweep line: `kaggle-lam48.json` describes a sweep of the length ratio from 1/4 to 4 with equal masses, 48
frames, watch 100 units = 31.9 s; the 9.7 % and 23.2 % are the page's (sec. 55, limits paragraph) for that sweep. Dullin
(Z. Phys. B 93, 521, 1994), Cabrera, Leonel, Marti (arXiv:2312.13436) and Jiménez-López, García-Garrido (arXiv:2403.07000):
"read in full" per `notes/fig13/tree-edges/REPORT.md` and the page's source list (sec. 55). The "within seconds" of
friction: page sec. 38.

### Sources used

- A. S. Shiriaev, L. B. Freidovich, S. V. Gusev, ACC 2009, p. 3039, as above (abstract read). Also for appendix C.
- The sources of chapters 18 to 20 for the items that cite those chapters.
