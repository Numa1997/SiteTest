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

## 8. The measurements
(filled in below as the runs finish)
