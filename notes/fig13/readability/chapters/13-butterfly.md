```
Chapter 13 · The butterfly · Part 4
Draws on: page sections 18, 19, 23 (merged); 15–17 shrunk to the box "How the dashboard draws it"
Fixes: audit sec. 15–17 (third tip convention; φ, τ reused), sec. 18 (forward references, Newton's method undefined),
       sec. 19 ("(section 27)" → the multipliers {12:floquet}; no formula for the pin force), sec. 23 ("a cell of the video's
       grid" dropped; Poincaré–Birkhoff sourced via {12:pb}); derivation-check 2.6.2 (neutral vs weakly unstable)
Provides anchors: 13:strike, 13:pinforce
Notation added: F_pin, the force of the fixed pin on the pendulum (N). It is a force on the pendulum like the blow's F of
                chapter 1, labelled by where it acts (kept in the cold read: the subscript keeps the two apart).
Open: whether the 1500-lap run of page sec. 28 was free or held, and from which start (Data note 13.2); the traces 2.17 and
      2.04 of the 14- and 16-lobe butterflies rest on the page alone (Data note 13.2). (E_B: resolved in the seam repair.)
Cold read (12 Dec): reader-P4 items 1, 3, 4, 6, 9, 10, 15, 16, 26, 29, 30 worked in. §13.3 rewritten from the stored lap
      (orbit24.json, differenced): the upper rod's slow swing reaches ±135° (seen at the flashes), a fast jerk each whirl
      carries it to ±156.7° and stops it 48 times a lap; gravity turns the slow swing round, it does not stop the jerks, and
      that the lower rod never reverses is measured, not forced by energy. Flash spacing measured (0.103 to 0.120 s); L read
      as slow momentum plus the spinner's nearly constant share; 89 of 161 explained from butterfly.py's scan (p₂ 4.0 to
      20.0); "Why it is not chaos" → "Why the shape survives", marked Inference; page quarrels and code names to Data notes.
```

# 13 · The butterfly

## 13.1 The picture

Tie a conker to a string, hold the end loosely and whirl it round fast. Your hand is not still: it swings in a small, slow
circle of its own while the conker whips round many times. The whirl is fast, the swing of the hand is slow, and each
whirl comes round to a slightly different side.

The butterfly is that, with the rods of chapter 1. The lower rod is the conker: it whirls round 24 times a lap and never
stops. The upper rod is the hand: it swings to and fro like a slow pendulum, far out to each side but never over the top.
Each time the two rods line up, the tip is at full reach and the drawing gets a lobe; the lobes point where the upper rod
points at that moment. A pendulum is slow at the ends of its swing, so the lobes crowd there: two crowded fans, left and
right. Those are the wings.

Of all the closed drawings this is our favourite, and we want to understand it completely. So we put numbers on the picture:
the strike that makes it, what the rods do in one lap, why the drawing closes, why it is only weakly unstable, and how hard
the pendulum pulls on its pin.

## 13.2 The strike

The butterfly is the pendulum struck from hanging still with (Fact, page sec. 19; Data note 13.2)

$$ \mathbf p_B = (3.557313,\ 12.211005)\ \mathrm{kg\,m^2/s} . $$

It was found by Newton's method on the closure gap {12:shooting} with $k = 24$ lobes, starting from the strike on the line
$p_1 = 3.556$ whose swing came nearest to 24 lobes (§13.5), and moving it by a few thousandths until the drawing closed.

**Two blows.** By (1.16) a sideways blow of impulse $\hat J$ on the lower rod at the distance $r$ below the elbow adds
$(\hat Jl_1, \hat Jr)$ to $\mathbf p$, and one on the upper rod at the distance $r$ below the pin adds $(\hat Jr, 0)$. For
equal rods ($l_1 = l_2 = 1$ m):

- 12.211005 N·s forwards on the free end of the lower rod ($r = l_2 = 1$ m) gives $(12.211005,\ 12.211005)$;
- 8.653692 N·s backwards on the elbow (the end of the upper rod, $r = l_1 = 1$ m) gives $(-8.653692,\ 0)$.

They add to $\mathbf p_B$. One blow cannot do it: a single blow on the lower rod gives $p_2/p_1 = r/l_1$, and the butterfly
needs $p_2/p_1 = 12.211/3.557 = 3.43$, a point 3.43 m down a rod 1 m long. Two blows reach any strike {8:strikers}.

**The speeds.** Hanging, $M = M_0$ and (1.12) with the equal-rod inverse
$M_0^{-1} = \tfrac{36}{7}\bigl(\begin{smallmatrix}1/3 & -1/2\\ -1/2 & 4/3\end{smallmatrix}\bigr)$ kg⁻¹m⁻² gives

$$ \dot\theta_1 = \tfrac{36}{7}\big(\tfrac13p_1 - \tfrac12p_2\big) = \tfrac{36}{7}(1.18577 - 6.10550) = -25.30\ \mathrm{rad/s},\qquad
\dot\theta_2 = \tfrac{36}{7}\big(-\tfrac12p_1 + \tfrac43p_2\big) = \tfrac{36}{7}(-1.77866 + 16.28134) = +74.59\ \mathrm{rad/s}. $$

The upper rod starts **backwards** at 4.0 turns a second, the lower rod forwards at 11.9 turns a second, although both
momenta are positive: the backward pull of chapter 1 (snap the shin forwards and the thigh swings back), at full strength.

**The energy.** By (1.18), $K = \tfrac67(12.6545) - \tfrac{18}{7}(43.4389) + \tfrac{24}{7}(149.1086) = 10.85 - 111.70 + 511.23 = 410.38$ J.
Check by the other route, $K = \tfrac12\mathbf p\cdot\dot{\boldsymbol\theta} = \tfrac12(3.5573\times(-25.301) + 12.2110\times74.585) = \tfrac12(-90.00 + 910.76) = 410.38$ J.
With the height energy zero when hanging, the energy of the motion is the strike's energy:

$$ \mathbf p_B = (3.557313,\ 12.211005)\ \mathrm{kg\,m^2/s},\quad \dot{\boldsymbol\theta}(0) = (-25.30,\ 74.59)\ \mathrm{rad/s},\quad E_B = K = 410.38\ \mathrm J . \tag{13.1} % anchor 13:strike $$

## 13.3 One lap

After $t_\text{lap} = 2.659405$ s the pendulum is back in its starting state with the lower rod exactly 24 turns further
on (Fact, page (55), closure to about $10^{-11}$). In between, the two rods behave like two different machines (Fact, page
sec. 19, and the stored lap, Data note 13.2):

- **The lower rod is a spinner.** It never stops and never reverses, turning at 44.7 to 74.6 rad/s; on average
  $24/2.659405\ \text{s} = 9.0$ turns a second.
- **The upper rod is a slow pendulum that the spinner shakes.** Averaged over one whirl of the lower rod, it swings out to
  about $\pm135°$ and back, once a lap, never over the top: that is the slow swing. On top of it, every whirl tugs it
  forwards and back once. This fast jerk carries it as far as $\pm156.7°$ and makes it stop and turn round twice in each whirl,
  48 times a lap. Its speed runs between $-32.7$ and $+33.1$ rad/s, almost all of that from the jerk; the slow swing alone never
  goes faster than about 7 rad/s.
- **The tip** moves at 38 to 52 m/s, the speed of a car on a motorway.

**What gravity can and cannot do.** The height energy lies between 0 (hanging) and $2(U_1 + U_2) = 39.2$ J (both rods up),
chapter 1; on this lap it reaches 33.6 J at most (Data note 13.2). So at most 39.2 J of the 410.38 J can move between motion
and height, less than one tenth (9.6 %), and the energy of motion stays between 371 and 410 J all lap. Gravity cannot change
the energy of the motion much. It can, and does, turn the slow swing of the upper rod round at about $\pm135°$: without
gravity the angular momentum $L$ would be kept {9:Lkept} and there would be no slow swing at all (§13.5).

What the energy count does **not** decide is whether a rod stops. It allows the lower rod to stand still: the upper rod
alone, turning at 23.6 rad/s with the lower rod held still in line with it, carries $\tfrac12A\,(23.6)^2 = 371$ J. The upper rod's 48
stops a lap are made by the spinner's pull at the elbow, not by gravity. To see it, switch gravity off and keep the strike's
energy and angular momentum, $E = 410.38$ J and $L = 15.768$ kg·m²/s. Both are then fixed {9:Lkept}, and at each bend $\Delta$
they fix both speeds (two equations, a quadratic in $p_2$; the root whose lower rod turns forwards). The upper rod's speed
comes out at $-25.3$ rad/s with the arms lined up and $+33.4$ rad/s with them opposite: it stops and turns round twice in every
whirl with no gravity at all (Data note 13.2). That the lower rod never reverses is a measured fact about this lap, not a
consequence of the energy count.

## 13.4 Why 24 lobes, and why wings

**Where the lobes point.** The tip is $\zeta = l_1e^{i\theta_1} + l_2e^{i\theta_2}$ {2:tip}, with the real axis pointing down.
When the arms line up, $\theta_2 = \theta_1$ (modulo $2\pi$), so $\zeta = (l_1 + l_2)\,e^{i\theta_1}$: the tip is at full reach,
in the direction of the upper rod. That is the end of a lobe {11:lobe}. **Each lobe points where the upper rod points at
that moment.**

**How many lobes.** In one lap $\theta_2$ gains $2\pi\cdot24$ and $\theta_1$ comes back. So the bend $\Delta = \theta_2 - \theta_1$
gains $2\pi\cdot24$. It gains it steadily, never falling back: the lower rod turns at 44.7 rad/s or more and the upper rod
at 33.1 rad/s at most (§13.3), so $\dot\Delta = \dot\theta_2 - \dot\theta_1 \ge 11.6$ rad/s all lap (on the stored lap it never
falls below 38 rad/s). So the lower rod overtakes the upper one 24 times, and the arms line up 24 times. 24 lobes a lap.

**Why wings.** The slow swing of the upper rod is slow at its turning points and fast through the bottom. Flashes come at
a nearly even rate: one per overtaking, 0.103 to 0.120 s apart on the stored lap (Data note 13.2). So more of them fall
while the slow swing lingers near its turning points, and the lobes crowd there. The outermost lobes lie at $\pm135.6°$ from
straight down (Fact, page sec. 19): that is where the slow swing turns. The rod's own extremes, $\pm156.7°$, are reached
between flashes, when the jerk of §13.3 throws it further out (at a bend of about 230° to 270°). At the flashes, with the
arms lined up, the jerk is passing through the middle of its stroke, the upper rod moving backwards at 25 to 33 rad/s, so
the lobes show the slow swing itself (stored lap, Data note 13.2). Those two crowds are the wings. If the slow swing went
over the top, the lobe direction would go all the way round and the drawing would be a turning rosette (chapter 14).

## 13.5 A rosette that cannot decide where to point

The butterfly belongs to a family. Strike the pendulum with $\mathbf p = (3.556,\ 10)$ kg·m²/s. Its lobe tips point, in
order, 57°, 97°, 119°, 126°, 121°, 104°, 74°, 33°, −14°, … from straight down (Fact, page sec. 23). Each lobe lands close
to the previous one. Between two flashes the bend gains exactly one turn, by the definition of a flash; what is small is how
far the upper rod has moved in the meantime. It comes back almost to where it was, so successive lobes point almost the same
way: the lobe turn δ of chapter 11 is near zero, $\delta/2\pi \approx 0$, the one-lobe resonance.

Without gravity the lobes would creep round the circle at a steady rate {11:scaling}. With gravity the lobe direction, which
is the upper rod's angle at the flashes, is pulled back towards straight down, so it swings to and fro like a pendulum:
out to $\pm126°$ and back for this strike.

**Inference** (an averaging argument, not a proof). Write the angular momentum about the pin, (1.11) with (1.10), as
$L = (A + C\cos\Delta)\,\dot\theta_1 + (B + C\cos\Delta)\,\dot\theta_2$. Averaged over one whirl of the lower rod, $L$ is the slow
swing's own momentum, $A$ times the whirl-averaged speed of the upper rod, plus a share carried by the spinner. On the stored
butterfly lap that share stays between 6.6 and 10.1 kg·m²/s, while the slow swing's part runs from $-8.7$ to $+9.1$
(Data note 13.2): the spinner adds a large, nearly constant offset. By (1.15), $\dot L = -U_1\sin\theta_1 - U_2\sin\theta_2$.
The lower rod whirls fast, so over one whirl $U_2\sin\theta_2$ averages nearly to zero, and what is left,
$\dot L \approx -U_1\sin\theta_1$, is the equation of a pendulum for the slow swing, as long as the spinner's share stays nearly
constant. A **pendulum inside the pendulum.** Over the butterfly's lap the whirl-averaged $L$ swings between 1.4 and 15.6
kg·m²/s about a mean of 8.5: the offset plus the slow swing, never changing sign. Chapter 14 builds the motor's swing control
on this picture (the page uses the same averaging, sec. 29).

Along the line $p_1 = 3.556$ the pendulum was struck 161 times, $p_2$ from 4.0 to 20.0 kg·m²/s in steps of 0.1. Of these
161 strikes, 89 swing like this, all of them between $p_2 = 7.0$ and $17.9$ (Fact, page sec. 23; the range of the scan, Data
note 13.2). The wings open between about $\pm123°$ and $\pm165°$, widest for the hardest strikes, and one swing takes 10 to 45
lobes (Fact, page sec. 23). When one swing takes a whole number of lobes, the drawing closes: the motion is a closed orbit, and
the closure gap {12:shooting} finds it. The butterfly of (13.1) is the one with 24 lobes.

**Its stability.** Its Floquet multipliers are $1.01977$ and $0.98062$ {12:floquet}: **weakly unstable**, an error grows by
1.98 % a lap. The trace test reports 2.000 for it, because $1.01977 + 1/1.01977 = 2.00038$ lies inside the test's blind band
{12:trace}. The butterflies of 12, 14 and 16 lobes have traces 2.39, 2.17 and 2.04: unstable, and more strongly (Fact, page
sec. 23). By the Poincaré–Birkhoff theorem, applied to the twist of the slow swing, each should have a stable partner
{12:pb}; Newton's method found the unstable member of each pair, and the stable partners have not been computed (Fact, page
sec. 23, 24).

**Why the shape survives.** An error grows by 2 % a lap. From the closure quoted for the strike, about $10^{-11}$, it reaches
0.1 after some 1200 laps, 52 minutes, by the formula of §12.6 (from the $6\times10^{-10}$ of the stored strike, Data note
12.6: some 970 laps, 43 minutes); after that the pendulum no longer retraces the exact closed
drawing. Yet one run followed for 1500 laps (66 minutes) kept its outermost lobes between $135.55°$ and $135.83°$, never
over the top (Fact, page sec. 28). Whether that run was free or held by the motor, and how far from the butterfly it started,
is not recorded; the tool written for it follows a slightly mis-struck butterfly freely (Data note 13.2; **Open**).
**Inference**: the error grows along the unstable direction, but that direction leads into a thin layer round the one-lobe
resonance, not out of it; the drift changes where along the lap the pendulum is, and how the lobes fall, much more than the
size of the slow swing, so the drawing keeps its wings. A hyperbolic closed orbit of a system like this has a thin chaotic
layer along its stable and unstable manifolds; the measurement says only that this layer is too thin to change the wings
in 66 minutes.

## 13.6 How hard the pendulum pulls on its pin

The pendulum pulls on its top pin with about 0.9 kN on average and with up to 4.3 kN, 220 times the weight of the two rods
(Fact, page sec. 19; recomputed in Check 3 below). Here is the formula, and the checks one can make with it without a
computer.

**Newton's second law for the whole pendulum.** Take both rods together as one system. The forces from outside are the two
weights, $m_1g$ and $m_2g$ downwards, and the force of the pin, $\mathbf F_\text{pin}$. The forces at the elbow are inside the
system: the upper rod pushes the lower one exactly as hard as the lower one pushes back, and the pair cancels. So the total
external force equals the total mass times acceleration, summed rod by rod:

$$ \mathbf F_\text{pin} + (m_1 + m_2)\,g\,\hat{\mathbf y} = m_1\ddot{\mathbf r}_{c1} + m_2\ddot{\mathbf r}_{c2} , $$

with $\hat{\mathbf y} = (0, 1)$ pointing down. **The accelerations.** From (1.1), $\mathbf r_{c1} = a_1\mathbf e_1$ with
$\mathbf e_i = (\sin\theta_i, \cos\theta_i)$. Differentiate once: $\dot{\mathbf r}_{c1} = a_1\dot\theta_1\mathbf e_1'$ with
$\mathbf e_i' = (\cos\theta_i, -\sin\theta_i)$. Differentiate again, using $\dot{\mathbf e}_i' = -\dot\theta_i\mathbf e_i$:
$\ddot{\mathbf r}_{c1} = a_1(\ddot\theta_1\mathbf e_1' - \dot\theta_1^2\mathbf e_1)$. In the same way
$\ddot{\mathbf r}_{c2} = l_1(\ddot\theta_1\mathbf e_1' - \dot\theta_1^2\mathbf e_1) + a_2(\ddot\theta_2\mathbf e_2' - \dot\theta_2^2\mathbf e_2)$.
**Sort by rod.** The terms with $\theta_1$ carry $m_1a_1 + m_2l_1 = U_1/g$, those with $\theta_2$ carry $m_2a_2 = U_2/g$,
the same combinations as in the height energy (1.7). The pendulum pulls on the pin with the opposite force,
$-\mathbf F_\text{pin}$:

$$ -\mathbf F_\text{pin} = (m_1 + m_2)\,g\,\hat{\mathbf y} + \frac{U_1}{g}\big(\dot\theta_1^2\,\mathbf e_1 - \ddot\theta_1\,\mathbf e_1'\big) + \frac{U_2}{g}\big(\dot\theta_2^2\,\mathbf e_2 - \ddot\theta_2\,\mathbf e_2'\big). \tag{13.2} % anchor 13:pinforce $$

**What each term is.** The first is the weight. The terms with $\dot\theta_i^2$ point outwards along each rod ($\mathbf e_i$
points from the pin's side down the rod): the **sling pull**, the same pull you feel through the string of the whirled
conker, growing with the square of the turning rate. The terms with $\ddot\theta_i$ point across the rods: the push needed to
speed a rod up or slow it down. For equal rods $U_1/g = 1.5$ kg·m and $U_2/g = 0.5$ kg·m.

**Check 1: the instant of the strike.** Hanging, every $\sin$ vanishes, so by (1.15) $\dot p_1 = \dot p_2 = 0$, and $M^{-1}$
does not change to first order in $\Delta$ (it depends on $\cos\Delta$, whose rate $-\sin\Delta\,\dot\Delta$ is zero). So
$\ddot{\boldsymbol\theta} = 0$ at the strike, for every strike (Data note 13.1). Both $\mathbf e_i$ point straight down, and (13.2)
gives a pull straight down of

$$ 19.6 + 1.5\times25.30^2 + 0.5\times74.59^2 = 19.6 + 960.2 + 2781.8 = 3761\ \mathrm N \approx 3.8\ \mathrm{kN}. $$

That is 192 times the weight, at the very first instant, before anything has moved. It fits the maximum of 4.3 kN: a value
at least this large must occur, since this instant is part of the lap.

**Check 2: the average over a lap.** Average the momentum law over one lap. The left side gives the time mean of the forces;
the right side gives the change of the total momentum $m_1\dot{\mathbf r}_{c1} + m_2\dot{\mathbf r}_{c2}$ over the lap, divided
by $t_\text{lap}$. The lap is closed, so every speed is back and that change is zero. So **the time mean of the pull, as an
arrow, is exactly the weight, 19.6 N straight down.** The pull is huge but it swings round with the rods and cancels itself
over a lap, as the conker's pull goes round your hand. The "about 0.9 kN on average" quoted above is therefore the mean of
the pull's *size*, $|\mathbf F_\text{pin}|$, not of the arrow, and that is how it was computed (Fact, Data note 13.4).

**Check 3: the whole lap, from the stored drawing.** The lap is stored as the two angles at 3000 samples a second. Taking
the centre of mass of the two rods, differentiating it twice by finite differences and putting the result into the
momentum law above gives the pull at every sample, with no new integration: its size averages **907 N** over the lap and
peaks at **4303 N**, 220 times the weight (Fact, Data note 13.4). Within the first thousandth of a second it reads 3.70 kN,
on its way down from the 3.76 kN of Check 1.

## 13.7 Checks

*Units.* In (13.2), $U_i/g$ is in kg·m and $\dot\theta^2$ in s⁻², so each term is in kg·m/s² = N.

*A limit.* With the rods not moving, (13.2) is the weight alone: a hanging pendulum loads its pin with $(m_1 + m_2)g$.

*The strike two ways.* $K = 410.38$ J by (1.18) and by $\tfrac12\mathbf p\cdot\dot{\boldsymbol\theta}$ (§13.2).

*Lobes two ways.* 24 turns of $\theta_2$ with $\theta_1$ back gives 24 alignments (§13.4); the stored lap closes with the
lower rod exactly 24 turns further on and has 24 flashes (Fact, page sec. 19; Data note 13.2).

All algebra of this chapter is checked symbolically (Data note 13.1).

---

> **How the moving pictures of the butterfly are drawn** (apparatus, for readers who watch the animated panels of the page;
> the story does not need it; which panels these are: Data note 13.5).
>
> *The wall.* The left panel is the real vertical plane the pendulum swings in, drawn with $x$ to the right and the height
> $h = -y$ upwards. With the tip written as $\zeta = y + ix$ {2:tip}, the screen's complex form $x + ih$ is $-i\zeta$:
> the same point, the plane turned a quarter turn so that height points up. A wheel of radius $r_w$ turning at $\omega_w$ is
> shown first: its rim point is at $x = r_w\cos\omega_wt$, $h = r_w\sin\omega_wt$.
>
> *The waves.* The height $h$ is drawn against time to the right of the wall, newest instant at the left edge; the sideways
> position $x$ is drawn below the wall, time running downwards. A straight line joins the moving point to the head of each
> wave: horizontal for the height wave (both ends at the same $h$), vertical for the sideways wave (both ends at the same
> $x$). For the wheel the two waves are a sine and a cosine.
>
> *Turning the paper.* Give every past instant a place along a time axis, its age times a fixed number of pixels per second.
> The motion becomes a curve in space, (sideways, height, time position): a helix for the wheel. Each panel is a view of that
> curve, turned by the view angle $\nu$ about the vertical axis through the panel's centre $t_c$:
> screen $x = t_c + (\text{time position} - t_c)\cos\nu + x\sin\nu$, screen $y = h$. The formula mixes the three lengths,
> so all of them are in pixels: $x$ and $h$ are scaled from metres to pixels before the turn, as the time position is. At $\nu = 0$ the panel shows the wave;
> at $\nu = 90°$ the time axis points at the reader and the panel shows the wall: the circle, or the butterfly. The turn
> keeps $h$, so the horizontal joining line stays horizontal throughout; the lower panel turns about a horizontal axis and
> keeps $x$. A circle seen edge-on along time is a wave, and a wave seen end-on along time is a circle.
>
> The butterfly in these panels runs at a quarter of real speed (Fact, page sec. 18). In the frictionless model it repeats
> for ever. A real one would lose energy to friction; and even without friction, being weakly unstable, it would leave the
> exact drawing within some minutes, depending on how closely it was started (§12.6).

---

> **Key result.** The butterfly is the strike $\mathbf p_B = (3.557, 12.211)$ kg·m²/s, two blows of 12.21 N·s on the lower
> rod's end and −8.65 N·s on the elbow; speeds $(-25.30, 74.59)$ rad/s and energy $E_B = 410.38$ J (13.1). In a lap of
> 2.659405 s the lower rod whirls 24 times and the upper rod swings like a slow pendulum to about ±135°, shaken by a fast jerk
> each whirl that takes it to ±156.7°; the lobes point along the upper rod at the 24 alignments and crowd where the slow swing
> turns: the wings. Gravity moves at most a tenth of the energy and turns the slow swing round. It is weakly unstable (2 % a lap). The pull on
> the pin is the weight plus the rods' sling pulls (13.2): 3.8 kN straight down at the strike, and the weight alone on
> average over a lap.

### Problems

1. *Speeds of the tip.* At the strike, find the sideways speed of the elbow and of the tip from (13.1).
   (Answer: elbow $l_1\dot\theta_1 = -25.30$ m/s; tip $l_1\dot\theta_1 + l_2\dot\theta_2 = 49.29$ m/s, within the 38 to 52 m/s of §13.3.)
2. *The pin at the top of the swing.* Suppose at some instant the upper rod is at its turning point, $\dot\theta_1 = 0$,
   at $\theta_1 = 156.7°$, and the lower rod points straight down at 44.7 rad/s with $\ddot\theta_2 = 0$. Ignoring
   $\ddot\theta_1$, find the pull from (13.2). (Answer: $19.6 + 0.5\times44.7^2 = 1018.6$ N down; the $\ddot\theta_1$ term, not
   ignorable in truth, adds a sideways part.)
3. *A different butterfly.* Show from §13.4 that a closed butterfly with $N$ lobes has the lower rod making exactly $N$ more
   turns than the upper rod per lap, and explain why the upper rod's own number of turns per lap is zero.

---

### Data and checks

13.1. `notes/fig13/readability/chapters/check_part4.py` checks 13a (speeds), 13b (K two ways), 13c (390.78 + 19.6 = 410.38), 13d (two blows, ratio 3.433),
13e (turns a second), 13f (39.2 J is 9.6 % of K), 13g (the acceleration sum (13.2) for any rods, symbolically), 13h
(θ̈ = 0 at the strike), 13i (3761 N). Output in `check_part4.out.txt`, 0 failures.

13.2. The strike to six decimals, the period 2.659405 s and the closure come from `tools/fig13/butterfly.py` and the
stored lap `public/simulations/fig13/orbit24.json` (Fact, page sec. 19, 28). The lap facts of §13.3 (±156.7°, speeds,
tip speeds) and the family of §13.5 (89 of 161, wing angles, 10 to 45 lobes, traces 2.39/2.17/2.04) are page values
(sec. 19, 23), not rerun here. Lobes and turns (cold read, 12 December 2026): one lobe is one turn of Δ (§13.4), and the code
counts both alike (`tools/fig13/butterfly.py` l.8–9: "a periodic orbit with N turns of D"). That script tries to close
butterflies with N = 12, 14, 16, 18, 20, 24, 28 and 32 on the line p₁ ≈ 3.556 (l.76) and writes those that close, with their
traces, to `butterflies.json`; that output is not in the repository. The motor's list
(`public/simulations/fig13/pendulum.js` l.58–61) offers four of them, 12, 18, 24 and 32 turns, with the 12 marked unstable,
as sec. 23 says. So the two lists do not contradict each other; the traces 2.17 and 2.04 of the 14- and 16-lobe
butterflies rest on the page alone. The scan of §13.5: `butterfly.py` l.53 strikes p₂ = 4.0, 4.1, …, 20.0 (161 values) on
the line p₁ = 3.556 (l.25, `P1_LINE`), follows 120 lobes each, and counts a strike as "swinging" when no lobe direction reaches
0.98π (l.59–62); it prints the count and the range of p₂ that swing, the page's "89 of 161" and 7.0 to 17.9 (sec. 23).

**The stored lap, differenced** (cold read, 12 December 2026; arithmetic on `tools/fig13/gift/orbit24.json`, angles at 3000
samples a second, central differences, five samples dropped at each end; no integration). θ̇₂ from 44.70 to 74.6 rad/s, never
negative; θ̇₁ from −32.67 to +33.13 rad/s, changing sign 48 times; Δ̇ from 38.4 to 106.0 rad/s; θ₁ within ±156.75°; the 25
stored flash times (`tp`) are 0.1032 to 0.1202 s apart (mean 0.11081 s = t_lap/24); the stored lobe directions (`phi`, θ₂ at
the flashes) reach ±135.56°, and θ̇₁ at the flashes is −25.3 to −32.7 rad/s; the local maxima of θ₁ fall at Δ mod 2π between
232° and 269°. Height energy V from 0 to 33.6 J; kinetic energy 376.6 to 410.2 J; their sum constant to ±0.2 J (the error of
the differences). Averaged between successive flashes: θ₁ reaches ±135.2°, Aθ̇₁ runs from −8.72 to +9.05 kg·m²/s, the
spinner's share L − Aθ̇₁ from 6.56 to 10.09, L from 1.37 to 15.61; the lap mean of L is 8.53 kg·m²/s.

**The gravity-free speeds of §13.3** (algebra, cold read): with g = 0, E = 410.38 J and L = 15.768 kg·m²/s fixed, p₁ = L − p₂
and (1.17) at bend Δ give a quadratic in p₂; on the root with θ̇₂ > 0, θ̇₁ = (Bp₁ − Cp₂cos Δ)/det M(Δ) is −25.3 rad/s at Δ = 0
and +33.4 rad/s at Δ = π (−0.6 at 90°). Not in `check_part4.py`.

**The 1500-lap run** (§13.5): page sec. 28 ("one run followed for 1500 laps (66 minutes) kept its wings between 135.55° and
135.83°"). `tools/fig13/butterfly_physics.py` describes it (docstring item 4: "a long run of slightly mis-struck butterflies")
and has the function `petals()` (l.97–105, free DOP853 at rtol 10⁻¹⁰), but no call to it is in the repository, so the
mis-strike and the start are not recorded. Open.

13.3. Energy zero: the page counts from V = −19.6 J hanging (Data note 12.3). E* = 390.78 J on the page is E_B = 410.38 J
here (check 13c). The page's "19.6 J, one part in twenty" (sec. 19 and the catch note) is half the range of the height
energy, measured from its middle; the full range is 39.2 J, used in §13.3.

13.4. Pin force. The page's numbers come from `tools/fig13/butterfly_physics.py`, function `physical` (l.67–84): the
centre of mass of the two rods, differentiated twice by `np.gradient`, gives the bearing force
`Fpivot = Mtot*acc - Mtot*(0, -G)` (l.79), and `F_pivot_mean_N` and `F_pivot_max_N` (l.120) are the mean and the maximum of its
size over a lap, dropping 50 samples at each end. Recomputed in the cold read (12 December 2026) the same way from the stored
lap `tools/fig13/gift/orbit24.json` (angles at 3000 samples a second, no new integration): mean |F| = 907 N, maximum 4303 N,
4303/19.6 = 220. The stored lap and `public/simulations/fig13/orbit24.json` are the same orbit.

13.5. Dropped from the student's text: "a cell of the video's grid" (sec. 23; which video is not said), "see The Hunt for
Periodic Orbits" (sec. 18; now {12:shooting}), the third tip convention z = x + ih (sec. 15; now −iζ, in the box). The
page's "(section 27)" after the butterfly's stability should cite the multipliers {12:floquet} (audit 1.2.4); its one use of
"neutral" for the butterfly comes from the trace test's band (Data note 12.4). The pin force had no formula on the page
(audit sec. 19); (13.2) supplies it. The box describes the page's station "The butterfly: one motion, three pictures" (page
header) and its films 4 to 9 (the dive, six pictures, wide, a wheel, turning, the bell); "the dashboard" in the notation
table (ν, t_c, r_w, ω_w) means these panels.

### Sources used

- Newton's second law for a system with internal forces cancelling, and the rotating unit vectors: the same tools as
  chapter 1 (1.1), (1.7), (1.16); no further source needed. **Own derivation**, checked symbolically (13g).
- Everything else is cited through chapters 1, 2, 8, 11 and 12 by anchor; their sources are listed there.
