# The tree at high energy, step by step (Fig. 13)

Written 7 December 2026 for Numa, who asked for the algebra to be reviewed and laid out so it can be read slowly.
Every step is marked **Fact** (checked, with the command or file), **Inference** (reasoning from facts) or **Opinion**.
Algebra check: `python3 tools/fig13/tree_edges/check_algebra.py` (computer algebra, 16 steps, all PASS).
Measurements: `notes/fig13/tree-edges/data/`, read by `tools/fig13/tree_edges/analyze.py` and `analyze_windows.py`.

## 0. Words
- **Kick**: the pendulum hangs still and straight; at t = 0 it gets momenta (p1, p2). Its energy E is all motion at that instant.
- **Ring**: all kicks of one energy E. A kick on the ring is named by an angle phi (below).
- **Twin**: the same kick with the upper rod turned by 0.0001 rad. **Parted**: the twin's state has moved 0.1 away within the watch.
- **Black** = not parted within the watch. **Colour / red** = parted.
- **Share**: the fraction of a ring that parted.

## 1. The machine and its energy  (Fact: check steps 1, 1b, 1c)
Two equal uniform rods, m = 1 kg, l = 1 m, g = 9.8 m/s^2. Angles q1, q2 from the downward vertical, turning rates w1, w2.

    motion energy   T = (A w1^2 + 2 C cos(q1 - q2) w1 w2 + B w2^2) / 2,     A = 4/3, B = 1/3, C = 1/2  (kg m^2)
    height energy   V = 14.7 (1 - cos q1) + 4.9 (1 - cos q2)   (J)

Picture: A is how hard the whole thing is to spin about the top pivot with the lower rod carried along, B how hard the lower rod is to
spin about the elbow, and C cos(q1 - q2) is the drag of one rod on the other; it is largest when they are in line.
The most height energy the machine can ever hold is both rods straight up: **V = 39.2 J**. That number is the only thing gravity
contributes to the story.

## 2. One number decides everything: eps = 39.2 J / E  (Fact for the definition; the claim that it "decides" is step 6)
A kick of E = 600 J has 15 times more energy than gravity can ever take or give back. Gravity can change the speed of the rods by a few
per cent only. Call eps = 39.2 J / E: 0.065 at 600 J, 0.008 at 4800 J, 0.002 at 19 200 J.
Time: every turning rate grows like sqrt(E). So "958 s at 600 J" and "339 s at 4800 J" are the same number of turns. To compare
energies fairly we watch a fixed number of turns, not a fixed number of seconds.

## 3. Switch gravity off: the motion becomes regular  (Fact: check step 4; also stated by Dullin 1994, section 2)
Without gravity the energy depends only on the elbow angle psi = q1 - q2, not on where the rods point. Then the total angular momentum
L = p1 + p2 never changes. Two things conserved (E and L) for two angles: the motion is fully regular, no chaos.
Picture: two linked sticks thrown spinning across an ice rink.

## 4. What the elbow does  (Fact: check steps 5, 5b, 5c, 6)
Split the motion energy exactly into "turning as one body" plus "elbow moving":

    T = L^2 / (2 I(psi)) + (elbow term, never negative),      I(psi) = 5/3 + cos psi

I is the inertia of the pair held rigid at elbow angle psi: 8/3 when straight, 2/3 when folded back on itself.
For a fixed L, the first term is a hill the elbow has to climb: lowest when straight (3 L^2 / 16), highest when folded (3 L^2 / 4).
Picture: a skater with arms out spins slowly and cheaply; to pull the arms in at the same angular momentum costs energy.
So a straight spinning stick is stable, and the elbow can fold through only if the kick carries more than **3 L^2 / 4**.

## 5. Where that edge is on the ring: exactly 60 degrees  (Fact: check steps 2, 3, 3b, 6b; skill double-pendulum-momentum-map line 54)
Ring coordinates: X = sqrt(E) cos phi (spin part), Y = sqrt(E) sin phi (fold part), with E = X^2 + Y^2 and L = 4 X / sqrt(3).

    E - 3 L^2 / 4 = Y^2 - 3 X^2      ->  zero when tan phi = +- sqrt(3):   phi = 60, 120, 240, 300 degrees, at every energy.

- |phi| inside 60 degrees of the spin axis: the elbow only wobbles about straight. The rods turn as one body.
- Beyond 60 degrees: the elbow whips through the fold again and again.
- Exactly on 60 degrees: the elbow climbs to the fold and takes for ever to decide. This knife-edge is called a **separatrix**.

## 6. Switch gravity back on, weakly: the edge becomes a thin chaotic layer  (Inference, from published theory; tested in section 8)
Near the knife-edge the smallest push decides whether the elbow folds through or falls back. Gravity is such a push, repeated every
turn, and its size relative to the motion is eps. The standard theory of this situation (the "separatrix map": Chirikov 1979;
Shevchenko, arXiv:1312.7099, eqs. 2-3) says the layer of undecided, chaotic motion has a width set by two numbers:
1. the strength of the push relative to the motion: **eps**;
2. the ratio of the push's rhythm to the elbow's own escape rate at the fold. Here both are proportional to L (check steps 7, 7b:
   escape rate^2 = 27 L^2 / 7, turning rate 3 L / 2), so their ratio is the pure number sqrt(7/12) = 0.76. **Energy drops out of it.**

With the second number fixed, the theory's width is proportional to the first: **layer width proportional to eps, i.e. to 1/E.**
(In Shevchenko's formula 3 the kick W of the separatrix map is eps times a function of the frequency ratio only. Dullin's
Melnikov calculation for the double pendulum has the same structure: "epsilon enters only as a linear factor".)

What is NOT proved by this: (a) the theory is first order in eps; (b) it is for a pendulum-shaped hill, ours is L^2/2I(psi), similar
but not identical; (c) it says nothing about thin extra layers at resonances inside the black (Dullin's "breathing chaos").
So 1/E is a prediction to be measured, not a theorem.

## 7. What the literature says  (Fact: each paper read in full, 7 Dec 2026)
- Dullin, "Melnikov's method applied to the double pendulum", Z. Phys. B 93, 521 (1994): the double pendulum has two regular limits.
  One is no gravity: "two dynamically coupled rotators with a stable orbit in the stretched configuration and an unstable orbit in the
  folded configuration". He says the analysis "could be done in this case too" and then does the other limit. So sections 3-4 here
  are known; the layer width in the no-gravity limit is not computed there.
- Cabrera, Leonel, Marti, arXiv:2312.13436: point-mass double pendulum, chaotic fraction from Lyapunov exponents, 1 J to 2000 J.
  Nearly all chaotic above 25 J, falling from about 100 J, "monotonically"; "as we approach the integrable limit at high energies,
  we expect the monotonic decrease to be robust". No law for the fall is given.
- Jimenez-Lopez, Garcia-Garrido, arXiv:2403.07000 (Int. J. Bifurcation Chaos 2024): fit a falling exponential just above the top of
  the potential (R^2 = 0.96 against 0.80 for a straight line; no power law tried) and write: "we do not know if this assumption [chaos
  tends to 0] is true or not". The fall is "not monotone", with peaks they attribute to bifurcations.
- Shevchenko, arXiv:1312.7099 and 1312.5564; Soskin, Mannella, Yevtushenko, arXiv:0711.4827: the modern width formulas. Width is
  linear in the perturbation at fixed frequency ratio; it can change sharply when the frequency ratio changes (ours does not).
- Not found in these (three searches: Firecrawl web, Firecrawl papers, Consensus): a published 1/E law, or the 60 degree edge used to
  locate the chaos at high energy. That is a statement about these searches, not about the whole literature.
- A difference to keep in mind: the papers measure the chaotic fraction of the whole energy surface; we measure the fraction of kicks
  from rest (the ring). The two need not have the same number, but both are governed by the same layer.

## 8. The measurements  (Fact: `data/windows_summary.json`, made by `python3 tools/fig13/tree_edges/analyze_windows.py notes/fig13/tree-edges/data`)

### 8.1 How it was measured
- Whole rings are 96 to 99 % black, so most of a ring's starts tell nothing. Instead: 768 starts packed into a window around 60 degrees and
  768 around 120 degrees, at 600, 1200, 2400, 4800, 9600 and 19 200 J. The window is 16 degrees wide at 600 J and halves with each
  doubling of the energy (0.5 degrees at 19 200 J).
- Same machine, same twin (0.0001 rad), same parting gap (0.1) as run r1. Scaled with energy so that rings can be compared: step
  0.4167 ms x sqrt(600/E), watch = the number of turns that 958 s is at 600 J, momentum part of the gap divided by sqrt(E/600).
  Every start is followed to the end of its watch. Energy drift over the watch: at most 0.024 % in any window.
- **Width** = (number of parted starts) x (angle between neighbouring starts), in degrees, for the 60 and the 120 degree trunk added.
  The other two trunks (240, 300) are exact mirror images (kick p -> -p).

### 8.2 Two ways of parting
The run stores two times for each start: when the twins were 0.01 apart and when they were 0.1 apart.
- If the gap grows by a fixed factor per second (exponential: chaos), 0.01 -> 0.1 takes only a little longer: the ratio of the two
  times is about 1.5.
- If the gap grows by a fixed amount per second (two regular motions with slightly different periods drifting apart, like two clocks
  that tick at slightly different rates), the ratio is 10.
Classes: **fast** (ratio below 2.5), **mixed** (2.5 to 5), **drift** (above 5). Drift is not chaos: both twins move regularly.

### 8.3 The numbers
| E (J) | all parted (deg) | fast | mixed | drift |
|---|---|---|---|---|
| 600 | 5.79 +- 0.35 | 3.40 +- 0.27 | 1.27 +- 0.16 | 1.13 +- 0.15 |
| 1200 | 2.95 +- 0.18 | 1.54 +- 0.13 | 0.82 +- 0.09 | 0.58 +- 0.08 |
| 2400 | 1.57 +- 0.09 | 1.01 +- 0.07 | 0.27 +- 0.04 | 0.30 +- 0.04 |
| 4800 | 0.96 +- 0.05 | 0.48 +- 0.04 | 0.19 +- 0.02 | 0.29 +- 0.03 |
| 9600 | 0.67 +- 0.03 | 0.25 +- 0.02 | 0.12 +- 0.01 | 0.30 +- 0.02 |
| 19 200 | 0.49 +- 0.02 | 0.16 +- 0.01 | 0.06 +- 0.01 | 0.28 +- 0.01 |

(+- is the counting error only.) Fits of width = const x E^b over the six energies:
- all parted: b = -0.68 +- 0.02, a bad fit (chi2 41 for 4 degrees of freedom): it is not one power law.
- fast: b = -0.885 +- 0.025, a fair fit (chi2 5.9 for 4).
- drift: falls from 600 to 2400 J, then stays at 0.28 to 0.30 degrees from 2400 to 19 200 J.

### 8.4 What this says about the 1/E law
- **Fact:** the chaotic (fast) part of the trunk shrinks by a factor 0.54 per doubling of the energy on average (E^-0.885). A pure 1/E
  would be 0.50. The difference is 4.6 counting errors, so pure 1/E is not confirmed. It is not far off either.
- **Fact:** there is a second, thinner band where the twins part by slow drift. Its width stops shrinking at about 0.29 degrees for the
  two trunks together, i.e. 2 x 0.29 / 360 = 0.16 % of a ring. Above about 5000 J this band is the larger part of what "parts".
- **Inference:** the drift band is the regular motion right next to the 60 degree edge. There the elbow's period changes very steeply
  with the distance from the edge (it takes "for ever" exactly on it), so two twins a hair apart tick at different rates and drift
  apart in proportion to time. Its width is set by the test itself (twin offset, gap, number of turns), which the scaling keeps the
  same at every energy; that is why it does not shrink. It is a property of the ruler, not a region of chaos.
- **Inference:** this is why whole-ring counts fall more slowly than 1/E (my four rings: E^-0.88; r1's fit on 150-600 J: E^-0.79) and
  why r1's fit wanted a floor: the count mixes a shrinking chaotic layer with a band of drift that does not shrink.
  Not checked: r1 used a fixed watch in seconds and an absolute gap, so its drift band need not be the same size.
- **Open:** why the fast part goes like E^-0.885 and not E^-1. Candidates, none tested: (a) the ratio cut at 2.5 moves some chaotic
  starts with a long calm prelude into "mixed"; fast + mixed together give E^-0.88 as well, so this is not it; (b) the windows at 4800
  and 19 200 J are cut by the window edge (a parted start within 0.001 degrees of the edge), which undercounts at high energy and
  would make the true fall even slower; (c) the first-order theory has logarithmic corrections near an edge (the phase term
  ln(32/|w|) in the separatrix map), which would bend a 1/E law slightly; (d) resonance fingers near the trunk.
- **Opinion:** the honest statement today is "the chaotic share falls roughly like E^-0.9 between 600 and 19 200 J, close to but
  measurably slower than 1/E; the cause of the difference is not known".

### 8.5 What survives, and what I got wrong
- Survives: the chaos sits on the 60 / 120 / 240 / 300 degree edges at every energy measured; it keeps thinning up to 19 200 J with no
  sign of stopping; black (regular motion) takes over.
- Wrong: "share = 27.5 J / E" and "chaotic share = 0.70 eps". Those came from four rings with 14 to 90 parted starts each, counted
  drift as chaos, and the exponent was assumed, not measured. Replace by the table above.
- In ring terms (4 trunks = 2 x the widths above, out of 360 degrees): chaotic (fast + mixed) share 2.6 % at 600 J, 0.37 % at 4800 J,
  0.12 % at 19 200 J; drift band 0.16 % at high energy; everything else regular.

### 8.6 The "finger" at 84.9 degrees, 1200 J  (Fact: `data/finger1200_84.npz`)
In the coarse ring run one start at 84.9 degrees (and its mirror at 264.9) parted. Zoom: 1024 starts from 80 to 90 degrees at the finer
step, same watch (678 s). **None parted** (gap 0.1). 22 starts in a strip 84.83 to 85.03 degrees reached the gap 0.01, the rest did not.
So at this resolution there is no chaotic finger there: there is a 0.2 degree strip where the twins drift apart faster than around it
without parting. The single parted start of the ring run was at twice the step (energy drift up to 1.4 % there, 0.05 % here), so it
does not count as evidence. Inference: a resonance between the turning of the stick and the wobble of the elbow sits there; whether it
carries a chaotic layer too thin for 0.01 degree spacing is not known.

## 9. Settled with the Lyapunov exponent  (Fact: `data/lyap_summary.json`, `data/lyap_report.txt`;
`python3 tools/fig13/tree_edges/analyze_lyap.py notes/fig13/tree-edges/data`)

### 9.1 What was measured
The parting test (sections 8.2-8.3) needed a cut on a ratio of two times to tell chaos from drift. The standard measure needs no such
cut: the **largest Lyapunov exponent** lambda, the rate at which a tiny difference grows, e^(lambda t). Method (Benettin): a twin starts
1e-8 away; every 200 steps the distance is measured, its logarithm added up, and the twin pulled back to 1e-8 along the same direction.
lambda = (sum of logarithms) / time. For regular motion it goes to 0 as the watch gets longer (like ln t / t); for chaos it stays at a
positive value. Same 12 windows, same 9216 starts, same step and watch as section 8. lambda is quoted in units of the turning rate
(divided by sqrt(E/600)), so that energies can be compared. Script `tools/fig13/tree_edges/lyap_cpu.py`.

A trap found and fixed on the way (Fact, `lyapdiag.py` run in the session): the angles of a fast-turning pendulum reach 20 000 rad over
the watch. A difference of 1e-8 between two such numbers keeps only 4 of its digits, and the lost digits act like noise that grows:
a start at 52 degrees, plainly regular, showed lambda = 0.07 /s. With the whole turns taken off both twins at every pull-back, the same
start gives 0.002 /s. All results below are with the fix.

### 9.2 Two kinds of motion, cleanly apart
Histogram of lambda over all 9216 starts: one hump at 0.001 to 0.01 /s (regular, finite-watch remainder), one hump at 1.6 to 4 /s
(chaos), and between them an empty bin (0.25 to 0.40 /s) with almost nothing near it. Threshold 0.316 /s. Moving it to 0.1 or to
1.0 /s changes the result below by less than its error (exponent -0.881 and -0.875).

Comparison with the parting test (all windows): fast -> 1078 chaotic, 47 regular; mixed -> 382 chaotic, 66 regular;
drift -> 134 chaotic, 798 regular; not parted -> 0 chaotic, 6711 regular. So "drift" was mostly regular, as inferred in 8.4, and the
ratio cut was right about 9 times in 10. No start that failed to part is chaotic.

### 9.3 The answer
| E (J) | chaotic width, 60 + 120 deg trunks (deg) | chaotic share of a ring (4 trunks) | lambda of chaos (turning-rate units, 1/s) |
|---|---|---|---|
| 600 | 4.38 +- 0.30 | 2.43 % | 2.68 |
| 1200 | 2.39 +- 0.16 | 1.33 % | 2.52 |
| 2400 | 1.36 +- 0.08 | 0.76 % | 2.23 |
| 4800 | 0.66 +- 0.04 | 0.37 % | 2.05 |
| 9600 | 0.39 +- 0.02 | 0.22 % | 1.82 |
| 19 200 | 0.22 +- 0.01 | 0.12 % | 1.72 |

- **Chaotic width = const x E^(-0.866 +- 0.021).** chi2 = 2.4 for 4 degrees of freedom: one power law fits all six energies.
  Local slopes between neighbours: -0.88, -0.81, -1.04, -0.74, -0.83 (each +- 0.11 to 0.14), no trend.
- **Pure 1/E is excluded**: 6.4 standard errors (counting error only).
- No chaotic start touches a window edge: the layer is measured whole.
- The chaos itself also weakens slowly: its lambda per turn falls like E^(-0.135).
- Per doubling of the energy the chaotic layer keeps 0.55 of its width (1/E would keep 0.50). Stable motion gains for ever; the chaotic
  share heads to zero and does not level off up to 19 200 J.

### 9.4 Why not exactly 1/E  (Inference, not tested)
First-order theory (section 6) gives width proportional to eps at a fixed frequency ratio. Two things in the measured numbers point to
a logarithmic correction rather than a different law: (a) the exponent is steady from 600 to 19 200 J, (b) lambda per turn falls slowly,
which is what the separatrix map predicts when the layer gets thinner (motion near a separatrix slows like ln(1/width)). A width
proportional to eps x ln(1/eps)^k, or a layer whose growth rate per crossing falls like 1/ln, would look like E^-0.87 over 1.5 decades.
Telling these apart needs either the next order of the theory or energies far above 19 200 J (CPU: about 3 min per window per
energy at any energy, since the step scales with the turns).

### 9.5 Limits
- Finite watch: lambda is measured over the same number of turns at every energy; a chaotic layer that a start enters only after the
  watch is not seen. This affects all energies alike.
- Starts are kicks from rest (q1 = q2 = 0), a 2-D slice of the 3-D energy surface. The papers of section 7 sample other slices.
- Errors quoted are counting errors; the step was halved and energy drift is below 0.03 % everywhere, so step error is not the limit.
