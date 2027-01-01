```
Chapter 06 · The eye: pupil and iris · Part 2
Draws on: page section 5 (stays); the eye station "One strike, one point" (steps 3 "energy" and 4 "iris", graph "How much
          of each energy is chaotic"); page sec. 54 for the late partings below 9.8 J; page problem 2 of sec. 13
Fixes: derivation check §0 item 2 and §2 sec. 5 (W: "chaos only where a rod can go over the top", "below 9.8 J no strike
       is chaotic"); derivation check §2 sec. 4–5 (thresholds: the cost 2U_i written out; necessary, not sufficient);
       audit sec. 5 (pupil's calm argued from the normal modes; table given its data handle; "Press Energy limits" moved
       to appendix B); notation.md §3 (V = 0 hanging, so E = K) and §7 ("the eye" is a shape, never a data set)
Provides anchors: 6:thresholds (6.1), 6:shares (Table 6.1)
Notation added: none
Open: none. (Cold read, 12 Dec: Table 6.1 recounted from the stored glow map, Data note 2.)
Cold read (12 Dec), P2 editor: iris is an energy band, the bright region is named apart from it; "symbol sheet" removed;
      third order; pupil count 0 of 8 810 strikes; Heyl's argument is for release from rest; chaotic layers below 9.8 J
      and the iris mechanism marked Inference; "going over the top" claim restricted to below 39.2 J; streak share
      measured (94 % within 0.05 rad, Data note 4); file path moved to Data note 4; "pin one on the page" reworded
```

# 6 The eye: pupil and iris

## 6.1 The picture

Throw a ball up a hill whose top is a narrow ridge. Thrown gently, it rolls up, stops, and rolls back: you can say where it
will be in a minute. Thrown much too hard, it flies over the ridge and on down the other side: again you can say. Thrown
with just about the energy the ridge costs, it creeps up to the top almost stopped, and there a grain of sand decides
whether it goes over or comes back. Throw it a hundred times in this middle range and you will not predict a single
outcome.

The double pendulum has two such ridges, since each of its rods can be sent over the top. Look at the glow map of chapter 5
and you see the result. In the middle of the window there is a dark patch, the **pupil**; around it a bright ring; far out the
map is dark again except for two thin streaks. Section 6.4 names the inner part of the bright ring, the strikes from 9.8 to
39.2 J, the **iris**; the brightness itself reaches a little further out. We call the whole shape, pupil, iris and streaks,
**the eye**. It is a shape seen on every map of the window, never the name of a set of data. Our aim here is to explain the
pupil and the iris by what the two ridges cost. The lean of the eye comes in chapter 7 and the streaks in chapter 9.

In pictures: the eye station "One strike, one point", steps 3 ("energy") and 4 ("iris"), and its graph "How much of each
energy is chaotic", which draws the ellipse of any pinned energy on the eye.

## 6.2 The model: what a strike can afford

Every point of the sheet is a strike of the hanging pendulum ({2:sheet}). With the height energy counted from the hanging
pose, (1.7), as in the symbol table of chapter 0,

$$ V = U_1(1 - \cos\theta_1) + U_2(1 - \cos\theta_2), $$

the pendulum hangs at $V = 0$, and the energy of the motion after a strike is the strike's energy, $E = K$ (1.17). From
then on $E$ is kept (§1.10). At every later moment $T \ge 0$, so

$$ V\big(\theta_1(t), \theta_2(t)\big) = E - T \le K . $$

The motion can only visit poses whose height energy the strike has paid for.

**The cost of a ridge.** Sending rod $i$ from straight down to straight up changes $\cos\theta_i$ from $+1$ to $-1$, so its
term in $V$ goes from $0$ to $2U_i$. A pose with the lower rod straight up ($\theta_2 = \pi$) has
$V = U_1(1 - \cos\theta_1) + 2U_2 \ge 2U_2$, the least when the upper rod hangs ($\theta_1 = 0$). A pose with the upper rod
straight up ($\theta_1 = \pi$) has $V = 2U_1 + U_2(1 - \cos\theta_2) \ge 2U_1$, the least when the lower rod hangs from the
raised elbow ($\theta_2 = 0$). Both up costs $2(U_1 + U_2)$. With $U_1 = 14.7\ \mathrm J$ and $U_2 = 4.9\ \mathrm J$ for the
equal rods (1.7):

$$ \text{lower rod over the top: } K \ge 2U_2 = 9.8\ \mathrm J;\qquad
\text{upper rod over the top: } K \ge 2U_1 = 29.4\ \mathrm J;\qquad
\text{both straight up: } K \ge 2(U_1 + U_2) = 39.2\ \mathrm J. \tag{6.1} % anchor 6:thresholds
$$

The first uses the same energy argument that Heyl uses for two equal rods released from rest [Heyl, *The Double Pendulum
Fractal* (2008), eq. 12: a flip of either rod needs θ₁ = π or θ₂ = π, the lower rod's flip the less energy]; here the
energy comes from a strike instead of from the starting angles. The other two follow the same way.

**Necessary, not sufficient.** (6.1) says what a strike must have to send a rod over; it does not say that a strike which
has it will. A strike of 12 J may put most of its energy into the upper rod's swing and never bring the lower rod near the
top. So below 9.8 J no rod can go over; above 9.8 J the lower rod *may* go over, if the motion brings the energy to it.

**Each threshold is an ellipse.** $K$ is a quadratic form in $\mathbf p$ (1.18), so the strikes of one energy lie on an
ellipse centred on the hanging pendulum ({2:ellipse}). The three thresholds are three nested ellipses of the same shape,
scaled by $\sqrt{9.8} : \sqrt{29.4} : \sqrt{39.2} = 1 : 1.73 : 2$.

## 6.3 The pupil: no ridge can be crossed

The **pupil** is the inside of the smallest ellipse, $K < 2U_2 = 9.8\ \mathrm J$. Its semi-axes are 5.49 and
$1.57\ \mathrm{kg\,m^2/s}$, and it is tilted by 22.5° above the $p_1$ axis (both derived in chapter 7, {7:G}). No strike in
it can lift even the lower rod over the top: both rods only rock about the bottom.

Measured on the glow map, the pupil holds 0.96 % of the window, 8 810 of the 921 600 strikes, and not one of them is
chaotic by the glow; the brightest has $v = 0.31$ (Fact: Data note 2, Table 6.1 below). **On this 6.67 s map no strike below 9.8 J counts as chaotic.** Why the pupil is calm, and how far that
statement reaches, takes three steps.

*Small strikes: two coupled swings.* For a gentle strike the angles stay small, and (1.15) may be linearised about the
hanging pose: $\sin\theta_i \approx \theta_i$, $\cos\Delta \approx 1$, and the term $C\sin\Delta\,\dot\theta_1\dot\theta_2$
is of third order ($\sin\Delta$ times a product of two speeds) and drops. What is left is a linear system whose every motion is a sum of two **normal modes**, two
steady swings with the angular frequencies $\omega_1 = 0.856\sqrt{g/l}$ and $\omega_2 = 2.295\sqrt{g/l}$ for the equal rods
({3:modes}). In a linear system the twin's gap obeys the same linear equations as the motion itself, so it is a sum of the
same two swings with amplitudes of the size of $d_0$: it oscillates and does not grow at all. A pair of wind chimes struck
almost alike keep chiming almost alike.

*Larger strikes inside the pupil: runners, not interest.* At a few joules the swings are no longer small, and the
frequencies depend on the amplitude (a pendulum swung wider swings slower). The twin, struck a hair differently, swings at
a slightly different rate and slides away in phase at a steady speed: the runners of chapter 5, (5.2), ({4:twist}).
A gap growing in proportion to time needs far more than 6.67 s to reach the size the glow calls chaotic (§5.7). Most
motions of this energy lie on tori ({4:kam}), and on a torus that is all a gap can do.

*The limit of the argument.* Tori are not all there is. Near the borders between families of tori a nonlinear system of two angles generally has
thin chaotic layers. Inference: the double pendulum very likely has them below 9.8 J too. Three things point that way;
none of them proves it for these rods:

- For a compound double pendulum of two plates, Rafat, Wheatland and Bedding find the first chaotic orbits at an energy
  well below the energy at which the outer plate can turn over, and "global chaos" before the inner plate can rotate
  [Rafat, Wheatland, Bedding, *Dynamics of a double pendulum with distributed mass*, Am. J. Phys. 77 (2009),
  arXiv:0812.0393, §V].
- Cabrera, Leonel and Marti measure the fraction of chaotic motions against energy and find that regular motions
  predominate at low energy, with a chaotic fraction that grows exponentially with energy there [arXiv:2312.13436,
  abstract].
- The long watch of chapter 20 finds partings between 10 and 100 s, "some of them below 9.8 J" (Fact: page sec. 54;
  Data note 4; chapter 20). A parting alone does not prove chaos: a calm twin with a strong twist can also reach a gap of
  0.1 in that time, by the slow drift of (5.2).

Inference: if such layers exist below 9.8 J, they are thin and their exponents are small, so a 6.67 s watch with a
$10^{-4}$ rad twin does not see them (by §5.7 the glow needs $\sigma \gtrsim 1.2\ \mathrm{s^{-1}}$). Either way the pupil is
calm **on this map**, which is not the same as calm by a law of the pendulum. Opinion: below 39.2 J, going over the top is
not the cause of chaos; it is what makes chaos fast enough for a 6.67 s watch to see.

## 6.4 The iris: gravity decides every near miss

The **iris** is the ring $2U_2 \le K \le 2(U_1 + U_2)$, from 9.8 to 39.2 J. Here a rod can go over, but the strike's
energy is of the same size as what gravity gives and takes during the motion. So a rod often arrives near the top with
almost nothing left: the ball on the ridge. Inference (chapter 9 makes the same argument exact for the borderline motion
at high energy): near the top a rod is near an unstable balance, where any difference between
the twins is magnified, and whether it goes over or falls back is decided by a hair. Each such decision sends the twins
onto different paths, and they part within seconds. This is where the glow is bright.

The bright region does not stop at the iris's outer edge, 39.2 J. Chaos fades over the next factor of five in energy, as the strike's energy grows from a
match for gravity to many times what gravity can trade:

| Energy of the strike $K$ | What it allows | Share of the window | Chaotic by the glow ($v > 0.5$) |
|---|---|---|---|
| below 9.8 J | no rod over the top (pupil) | 0.96 % | 0.0 % |
| 9.8 to 29.4 J | the lower rod can go over | 1.91 % | 42.4 % |
| 29.4 to 39.2 J | either rod can go over | 0.95 % | 63.8 % |
| 39.2 to 78.4 J | both can stand straight up | 3.82 % | 32.2 % |
| 78.4 to 196 J | 2 to 5 times the 39.2 J | 11.45 % | 8.6 % |
| above 196 J | gravity is a small correction | 80.91 % | 2.3 % |

**Table 6.1** <!-- anchor 6:shares --> The glow map (921 600 strikes, 6.67 s each) counted by the energy of the strike.
Fact: page sec. 5; data handle in Data note 2.

The rise and fall in the last column is what Cabrera, Leonel and Marti describe for the double pendulum in general:
regular motions at low energy, abundant chaos in between, regular again at high energy [arXiv:2312.13436, abstract, re-read 12 December 2026]
(Inference: the shape agrees; their measure, the largest Lyapunov exponent over all states of one energy, is not the glow
over the strikes, so the numbers are not comparable). The last row's 2.3 % lies almost entirely on the two streaks
of chapter 9: of the chaotic strikes above 196 J, 72 % lie within 0.02 rad (1.1°) of the two lines (9.10) and 94 % within
0.05 rad, and none is farther than 0.10 rad (Fact: Data note 2).

**Why the eye is long and tilted.** The ellipses of (6.1) are long and lean by 22.5°. Along the long axis a strike carries
the least energy for its size, so a pendulum can be struck hardest there and still stay in the pupil. Why the ellipses lean
at all is a property of the machine, the tie $C$ between the rods; chapter 7 traces it.

## 6.5 Worked example: two cells in the pupil

Of the hundred cells of the sheet ($N_c = 10$), two lie in the pupil: the strikes $(3.556,\ 2)$ and $(-3.556,\ -2)$
$\mathrm{kg\,m^2/s}$. By (1.18),

$$ K = \tfrac67(3.556)^2 - \tfrac{18}{7}(3.556)(2) + \tfrac{24}{7}(2)^2 = 10.84 - 18.29 + 13.71 = 6.26\ \mathrm J, $$

below 9.8 J: its tip only rocks below the pin (pin it in the station "One strike, one point" to watch). Their mirror partners across the $p_1$ axis,
$(3.556,\ -2)$ and $(-3.556,\ 2)$, have the same size of strike, but the middle term changes sign:

$$ K = 10.84 + 18.29 + 13.71 = 42.84\ \mathrm J, $$

just outside the 39.2 J ellipse, where a third of the strikes are chaotic by the glow (Table 6.1); the map calls both
chaotic (Fact: page sec. 5). The same push, aimed the other way across the tilt, costs seven times the energy. Check by
symmetry: $(3.556, -2)$ and $(-3.556, 2)$ are mirror images, $\mathbf p \to -\mathbf p$ (1.19), and $K$ is even in
$\mathbf p$, so they must share an energy, as they do.

> **Key result.** The eye's parts are set by the strike's energy $K$ (1.17) against the costs (6.1) of sending a rod over the
> top: $2U_2 = 9.8$ J, $2U_1 = 29.4$ J, $2(U_1 + U_2) = 39.2$ J; these are necessary, not sufficient. On this 6.67 s map no
> strike below 9.8 J (the pupil) counts as chaotic: small swings are two coupled normal modes ({3:modes}) and larger ones
> drift like runners; thin, slow chaotic layers below 9.8 J very likely exist, but the glow does not see them. Between 9.8 and 39.2 J
> (the iris) gravity decides every near miss at the top and up to 64 % of the strikes are chaotic by the glow; above five
> times 39.2 J only 2.3 % are, Table 6.1.

### Problems

1. Where does the pupil's edge, $K = 9.8\ \mathrm J$, cross the two axes of the sheet? Set $p_2 = 0$ in (1.18), then
   $p_1 = 0$. Why is the pupil wider than it is tall? (Answer: $p_1 = \pm\sqrt{9.8\cdot7/6} = \pm3.38$,
   $p_2 = \pm\sqrt{9.8\cdot7/24} = \pm1.69\ \mathrm{kg\,m^2/s}$; a unit of $p_2$ costs four times the energy of a unit of
   $p_1$, $\tfrac{24}{7}$ against $\tfrac67$: in (1.17) the coefficients of $p_1^2$ and $p_2^2$ are $B$ and $A$ over
   the same $2\det M_0$, and $A = 4B$ for equal rods. The tilt (chapter 7) then turns the long axis 22.5° away from $p_1$.)
2. A strike of 12 J. Can the lower rod go over the top? Must it? (Answer: it can, $12 > 9.8$; it need not, (6.1) is only
   necessary.)
3. For two equal point masses on massless rods, $U_1 = 2mgl$ and $U_2 = mgl$ (chapter 1, problem 1). Find the three
   thresholds for $m = 1\ \mathrm{kg}$, $l = 1\ \mathrm m$. (Answer: 19.6, 39.2 and 58.8 J.)
4. Check that the strikes $(3.556, 2)$ and $(3.556, -2)$ differ in energy exactly by twice the middle term of (1.18).
   (Answer: $42.84 - 6.26 = 36.58 = 2\times\tfrac{18}{7}\times3.556\times2$.)

### Data and checks

1. *Figure.* The station "One strike, one point" draws the eye and, under the button "Energy limits" in the bar under the
   main figure, the three ellipses of (6.1); how to use these controls belongs to appendix B.
2. *Table 6.1.* The glow map is made by `tools/fig13/chaos_map.py` and stored as `public/images/fig13/chaos-map-rods-P20.png`
   by `tools/fig13/map_png.py` (alpha = 255 v^0.8). Recounted in the cold read (12 December 2026) by `notes/fig13/readability/coldread/recount_shares.py`: v from
   the alpha channel, K = ½ pᵀM₀⁻¹p per pixel, binned at 9.8, 29.4, 39.2, 78.4 and 196 J. Every share and every
   chaotic fraction of the table is reproduced to the digits shown (output `coldread/recount_shares.out.txt`). The same
   script (its last block, same output file) gives: 8 810 pixels with K < 9.8 J, none with v > 0.5, largest v 0.306;
   of the chaotic pixels above 196 J, 71.7 % lie within 0.02 rad of the nearer line of (9.10), 94.0 % within 0.05 rad,
   100 % within 0.10 rad.
3. *Algebra.* (6.1), the semi-axes, the worked example and problems 1, 3, 4 are checked in `check_part2.py`.
4. *Late partings below 9.8 J.* The words "some of them below 9.8 J" are in `tools/fig13/organiser/part5.html`, line 216
   (page sec. 54, "What the picture shows"); chapter 20 cites the same sentence.

### Sources used

- J. S. Heyl, *The Double Pendulum Fractal* (2008), eq. 12 (flip energies; two identical thin rods, I = Ml²/12, released
  from rest), <https://www.famaf.unc.edu.ar/~vmarconi/fiscomp/Double.pdf>. Read by the derivation-check thread; eq. 12
  and its setting re-read in the cold read, 12 December 2026.
- M. Z. Rafat, M. S. Wheatland, T. R. Bedding, *Dynamics of a double pendulum with distributed mass*, Am. J. Phys. 77
  (2009), arXiv:0812.0393, §V (first chaotic orbits below the turn-over energy). Read by the derivation-check thread.
- S. Cabrera, E. D. Leonel, A. C. Marti, *Regular and chaotic phase space fraction in the double pendulum*,
  arXiv:2312.13436 (2023), abstract. <https://arxiv.org/abs/2312.13436>. Abstract read in this thread.
