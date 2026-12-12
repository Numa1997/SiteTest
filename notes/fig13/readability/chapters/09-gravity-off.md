```
Chapter 09 · Gravity off: the streaks at 60° · Part 3
Draws on: page sections 6 ("The two streaks") and 8 ("The streaks at 60° from pure spin"), merged; the fold-through
          condition (49) of section 21 and (84) of section 50 become citations of this chapter.
Fixes: audit sec. 6 (Liouville integrability named; Example 7.1 no longer used ahead of time), audit sec. 8 (ψ → χ;
       "that decision is what makes the two lines bright" marked as an Inference), audit 1.4 (the fold-through condition
       stated once); derivation-check §2, sec. 4, note after (9)a (the blow's shape behind the 1 ms bound is stated).
Provides anchors: 9:epsilon (9.3), 9:Lkept (9.4), 9:Idelta (9.7), 9:fold (9.8), 9:lines (9.10), 9:chis (9.12),
                  9:separatrix (9.15).
Notation added: none beyond notation.md (χ, χ_s, ε, I(Δ), I_b(Δ), t_b are all there). The hilltop rate is written ω_f (seam repair, 12 Dec: it was k_f, but k is the
                lobe count of chapter 11; ω is the family of rates). The bend past the fold is δΔ (was x), the squared bend
                speed at the top Δ̇²_top (was a).
Open: (a) closed in the cold read: the measured share table is recounted from the stored glow map (Data note 3).
      (b) No source I read computes the width of the chaotic layer for the double pendulum with gravity weak; section 9.8
      gives the mechanism with sources and the order of the width as an Inference. The measured width is chapter 18's
      ({18:width}). (c) That twins disagree at the first near-streak passage is an Inference (§9.8); no parting time of a
      near-streak strike is quoted here.
Cold read (12 Dec): reader-P3 items 3-5, 7, 9-20, 33. Energy wording fixed (gravity moves energy between T and V, E stays;
      δE with gravity is T − L²/2I_f); ★ removed from §9.7 and §9.8; table now says glow map, v > 0.5, sheet angle mod π,
      the remaining 19.09 %; letters r (ratio) and c (cos Δ) and the blow profile f removed (no letter now); iris ε 1 to 4;
      separatrix not a torus; wedge 54.7° wide; pure spin defined; ratio 0.764 stated the right way round; δE < 0 case
      added (unnumbered display); Problem 3 says p₂ is not chapter 8's p_Δ; C = 0 wording; paths, check tags and the page's
      equation numbers moved to Data notes 5-6.
```

# 9 · Gravity off: the streaks at 60°

## 9.1 The picture

A figure skater spins with her arms out. She pulls them in and spins much faster. Nobody pushed her: her angular momentum
is the same before and after, but with her arms in she is a thinner body, easier to turn, and turning a thin body with
the same angular momentum takes more energy. Her arms supply it; she feels it as the effort of pulling them in against
the spin.

A double pendulum that folds its elbow does the same thing. Folded, it is a short stick; straight, it is a long one. If
the angular momentum of the whole pendulum about the pin is fixed, folding costs energy, and a strike that does not carry
that energy cannot fold the elbow at all. The elbow then rocks back and forth like a ball rolling in a valley that is too
deep to climb out of.

Far outside the eye (chapter 7) a strike carries ten or a hundred times the 39.2 J that gravity can hold as height energy. One expects
every such strike to be regular, and nearly all are. Yet two bright streaks run out to the edge of the sheet. This chapter
shows that they are the strikes that carry just enough energy to fold the elbow, and that they stand at exactly 60° from a
**pure spin** for two equal rods. A pure spin is a strike that turns the straight pendulum as one stick, with no bend of the
elbow at the start (chapter 8: $Y = 0$, $p_\Delta = 0$).

## 9.2 The model: the pendulum on an air-hockey table

To see what a hard strike does, take gravity away, in a way that can be built. Lay the pendulum flat on an air-hockey
table and turn its pin into a vertical axle. Each rod still has its weight, pulling straight down into the table, and the
cushion of air pushes straight back up. Both forces are parallel to the axle, so neither can turn a rod about it. The
rods, the pin, the elbow and the way the rods pull on each other are unchanged; only gravity's torque is gone.

In the equations this is $g = 0$, so $U_1 = U_2 = 0$. The kinetic energy (1.5) is untouched and the potential energy is
zero, so the energy of the motion is the kinetic energy alone:

$$
H = \tfrac12\,\mathbf p^{\mathsf T}M(\Delta)^{-1}\mathbf p \qquad (g = 0). \tag{9.1}
$$

**Where the table is a fair stand-in.** The hanging pendulum is not on a table, so we must say when the table tells the
truth about it. It does so in two places, and only there.

*First, during the strike.* Hanging straight down, $\sin\theta_1 = \sin\theta_2 = 0$, so gravity has no torque at that
moment. During a blow of duration $t_b$ the angles move a little, and gravity's torque grows with them. By the last
equation of (1.15) summed with the one before it (the check "Only gravity turns the whole pendulum" in §1.10), the
angular momentum about the pin changes at the rate $-U_1\sin\theta_1 - U_2\sin\theta_2$, so during the blow it changes by

$$
|\Delta L| = \Big|\int_0^{t_b}\big(U_1\sin\theta_1 + U_2\sin\theta_2\big)\,dt\Big|
\le \int_0^{t_b}\big(U_1|\theta_1| + U_2|\theta_2|\big)\,dt ,
$$

using $|\sin x| \le |x|$. To go further we need the **shape of the blow**: how the force is spread over the millisecond.
Take both blows with the same time profile: each speed grows from 0 to its final value $\dot\theta_i$, and the fraction
$\dot\theta_i(t)/\dot\theta_i$ reached at time $t$ is the same for both rods, rising from 0 at $t = 0$ to 1 at $t = t_b$.

- *A constant force* (or any force that does not weaken during the blow) gives $\dot\theta_i(t)/\dot\theta_i \le t/t_b$. Integrate once:
  $|\theta_i(t)| \le |\dot\theta_i|\,t^2/(2t_b) \le |\dot\theta_i|\,t/2$. Integrate again over the blow:
  $\int_0^{t_b}|\dot\theta_i|\,t/2\,dt = |\dot\theta_i|\,t_b^2/4$. So

$$
|\Delta L| \le \big(U_1|\dot\theta_1| + U_2|\dot\theta_2|\big)\,\frac{t_b^2}{4}. \tag{9.2}
$$

- *The whole impulse at the first instant* (the worst case for any force that keeps its sign, since
  the fraction is at most 1 throughout) gives $|\theta_i(t)| \le |\dot\theta_i|\,t$ and the bound doubles, to $t_b^2/2$.

Take a strike in the middle of the sheet, $\mathbf p = (3.03,\ 4.03)\ \mathrm{kg\,m^2/s}$, with $L = 7.06\ \mathrm{kg\,m^2/s}$
(the worked example of §1.11 and of {7:backward}; it is reached by two blows, {8:strikers}). Its speeds after the blow are
$\dot\theta_1 = -5.17$ and $\dot\theta_2 = 19.84\ \mathrm{rad/s}$ (§1.11). With $U_1 = 14.7$ and $U_2 = 4.9\ \mathrm J$ and
$t_b = 1\ \mathrm{ms}$, (9.2) gives $(76.0 + 97.2)\times10^{-6}/4 = 4.33\times10^{-5}\ \mathrm{kg\,m^2/s}$ for the constant
force, and $8.66\times10^{-5}\ \mathrm{kg\,m^2/s}$ for the impulse at once. Against the $7.06\ \mathrm{kg\,m^2/s}$ the hammer gives,
these are about six and twelve parts in a million. The bounds ignore that $\theta_1$ swings backwards while $\theta_2$ swings
forwards, so that the two torques partly cancel; keeping the signs, the change is $3.5\times10^{-6}$ for the constant
force and $1.06\times10^{-5}\ \mathrm{kg\,m^2/s}$ for the impulse at once (Fact: Data note 2).
The strike rule (1.16), which chapters 7 and 8 use, rests on this.

*Second, for hard strikes.* With the energy zero at the hanging position, the height energy $V$ lies between $0$
(hanging) and $2(U_1 + U_2)$ (both rods straight up), which is $39.2\ \mathrm J$ for the equal rods. The energy of the
motion $E = T + V$ stays fixed; gravity only moves energy between the kinetic energy $T$ and the height energy $V$, and it
can move at most $2(U_1 + U_2)$. We measure the size of gravity's shake by

$$
\varepsilon = \frac{2(U_1 + U_2)}{E} \qquad \Big(= \frac{39.2\ \mathrm J}{E}\ \text{for the equal rods}\Big).
\tag{9.3}
$$
% anchor 9:epsilon

At $E = 196\ \mathrm J$, $\varepsilon = 0.2$; at $600\ \mathrm J$, $\varepsilon = 0.065$. A strike of several hundred joules is
only bent by gravity, not steered by it.

The table is no guide in the iris, where the strike and gravity are a match ($\varepsilon$ between 1 and 4, from 39.2 J
down to 9.8 J). There it would show
no chaos at all, as the next section proves.

## 9.3 What the table keeps

Something is kept on the table that is not kept on the hook. Chapter 1 (§1.10, "Only gravity turns the whole pendulum")
added the last two equations of (1.15): the terms in $C$ cancel, and
$\dot L = \dot p_1 + \dot p_2 = -U_1\sin\theta_1 - U_2\sin\theta_2$, the torque of the two weights about the pin. With
$g = 0$ this torque is zero:

$$
\frac{dL}{dt} = 0, \qquad L = p_1 + p_2 \qquad (g = 0). \tag{9.4}
$$
% anchor 9:Lkept

The same result follows from symmetry. On the table nothing singles out a direction in the plane: turn the whole pendulum
by any angle about the pin and its energy (9.1) does not change, because $M$ depends on the bend $\Delta$ alone. A turning
symmetry keeps the angular momentum [Tong, *Classical Dynamics*, ch. 2, §2.4, eq. (2.60) and the text after it: isotropy of
space gives conservation of angular momentum]. In §9.4 we shall see this explicitly: in the angles $(\theta_1, \Delta)$
the energy does not contain $\theta_1$, so the momentum of $\theta_1$, which is $L$, cannot change.

Rafat, Wheatland and Bedding make the same point for the pendulum spun very hard: "The total angular momentum is conserved,
because in the absence of gravity, there is no torque on the pendulum" [Rafat, Wheatland and Bedding, arXiv:0812.0393,
§III.B "Motion at high energies"].

**Two kept quantities for two angles.** On the table the energy $K$ and the angular momentum $L$ are both kept, and the
pendulum has two angles. A system with as many independent kept quantities as it has angles, whose kept quantities do not
disturb each other (here: $L$ is kept along the motion that $K$ generates, which is what (9.4) says), is called
**Liouville integrable**. Its motion is regular for every starting point: no chaos (chapter 4, {4:tori}). Almost every
motion is confined to a torus; the borderline motions of §9.5, the separatrices, lie on no torus but on the seams between
two families of tori, and they are regular too. Rafat and co-authors say the same in words: the motion "is regular … because a system with two degrees of freedom
and two constraints (conservation of total energy and total angular momentum) cannot exhibit chaos" [ibid., §III.B].

So on the table every strike is regular. What remains to decide is what the elbow does. Either the bend $\Delta$ keeps
turning, the arms folding through each other once per turn and the tip passing through the pin, or $\Delta$ rocks back
and forth and the tip stays out on a ring (chapter 11 draws both).

## 9.4 The elbow's valley

To follow the elbow at every bend, describe the pendulum by $\theta_1$ and the bend $\Delta$, so that

$$ \theta_2 = \theta_1 + \Delta, \qquad \dot\theta_2 = \dot\theta_1 + \dot\Delta . $$

**Substitute into the kinetic energy.** By (1.5), $T = \tfrac12\big[A\dot\theta_1^2 + 2C\cos\Delta\,\dot\theta_1\dot\theta_2 + B\dot\theta_2^2\big]$.
Put in $\dot\theta_2 = \dot\theta_1 + \dot\Delta$ and expand each term:

- $2C\cos\Delta\,\dot\theta_1(\dot\theta_1 + \dot\Delta) = 2C\cos\Delta\,\dot\theta_1^2 + 2C\cos\Delta\,\dot\theta_1\dot\Delta$;
- $B(\dot\theta_1 + \dot\Delta)^2 = B\dot\theta_1^2 + 2B\dot\theta_1\dot\Delta + B\dot\Delta^2$.

**Collect by powers of $\dot\theta_1$:**

$$
T = \tfrac12\Big[I(\Delta)\,\dot\theta_1^2 + 2\,(B + C\cos\Delta)\,\dot\theta_1\dot\Delta + B\,\dot\Delta^2\Big],
\qquad I(\Delta) = A + B + 2C\cos\Delta . \tag{9.5}
$$

$I(\Delta)$ is the moment of inertia about the pin of the pendulum frozen with its elbow bent by $\Delta$: set $\dot\Delta = 0$
and (9.5) is $\tfrac12 I\dot\theta_1^2$, the energy of one rigid body turning about the pin. It is largest straight,
$I(0) = A + B + 2C = I_s$, and smallest folded, $I(\pi) = A + B - 2C = I_f$. For the equal rods $I_s = \tfrac83$ and
$I_f = \tfrac23\ \mathrm{kg\,m^2}$.

*A check on $I_f$.* Folded, the two rods lie along one line: the upper from the pin out to $l$, the lower doubled back from
$l$ to the pin. Each is a rod of length $l$ turning about one end, so $I_f = 2\cdot\tfrac13 ml^2 = \tfrac23\ \mathrm{kg\,m^2}$,
a quarter of the straight stick's $\tfrac83$.

**The momentum of $\theta_1$.** Differentiate (9.5) by $\dot\theta_1$ at fixed $\dot\Delta$:

$$
\frac{\partial T}{\partial\dot\theta_1}\Big|_{\dot\Delta} = I(\Delta)\,\dot\theta_1 + (B + C\cos\Delta)\,\dot\Delta = L. \tag{9.6}
$$

Why this is $L = p_1 + p_2$: at fixed $\dot\Delta$, a change of $\dot\theta_1$ changes $\dot\theta_2$ by the same amount, so by
the chain rule $\partial T/\partial\dot\theta_1|_{\dot\Delta} = \partial T/\partial\dot\theta_1 + \partial T/\partial\dot\theta_2 = p_1 + p_2$.
The energy (9.5) holds $\Delta$ but not $\theta_1$, so $\theta_1$'s momentum is kept: the symmetry argument of §9.3, now in
the equations.

**Complete the square in $\dot\theta_1$.** In the bracket of (9.5),

$$
I\dot\theta_1^2 + 2(B + C\cos\Delta)\,\dot\theta_1\dot\Delta
= I\Big[\dot\theta_1 + \frac{(B + C\cos\Delta)\,\dot\Delta}{I}\Big]^2 - \frac{(B + C\cos\Delta)^2\,\dot\Delta^2}{I},
$$

as one checks by expanding the square. By (9.6) the square bracket is $L/I$. With no height energy on the table, the
energy is $E = T$:

$$
E = \frac{L^2}{2I(\Delta)} + \tfrac12\,I_b(\Delta)\,\dot\Delta^2, \qquad
I_b(\Delta) = B - \frac{(B + C\cos\Delta)^2}{I(\Delta)} = \frac{\det M(\Delta)}{I(\Delta)} = \frac{AB - C^2\cos^2\Delta}{I(\Delta)}. \tag{9.7}
$$
% anchor 9:Idelta

The last step: with $I = A + B + 2C\cos\Delta$,
$B\,I - (B + C\cos\Delta)^2 = AB + B^2 + 2BC\cos\Delta - B^2 - 2BC\cos\Delta - C^2\cos^2\Delta = AB - C^2\cos^2\Delta$,
and divide by $I$. Since $\det M(\Delta) > 0$
(chapter 1) and $I(\Delta) > 0$, the **inertia of the bend** $I_b(\Delta)$ is positive at every bend. At $\Delta = 0$ it is
$(AB - C^2)/I_s = \tfrac{7}{96}\ \mathrm{kg\,m^2}$, the $I_b$ of chapter 8, and $L^2/2I_s$ is the spin energy $X^2$ of {8:XY}.
At the fold, $I_b(\pi) = (AB - C^2)/I_f = \tfrac{7}{24}\ \mathrm{kg\,m^2}$ for the equal rods.

**What (9.7) says.** $L$ is fixed, so (9.7) is the energy of one angle, $\Delta$, with a positive inertia $I_b(\Delta)$ and
a potential energy $L^2/2I(\Delta)$. The elbow moves like a ball rolling in a valley whose floor has the height
$L^2/2I(\Delta)$: lowest when the pendulum is straight, highest when it is folded. Whatever energy is left above the floor
moves the elbow. This is the skater's effort, as a landscape. Drawn in units of the spin energy $X^2$, the floor is
$I_s/I(\Delta) = (8/3)/(5/3 + \cos\Delta)$ for the equal rods: 1 straight and 4 folded (Data note 6).

## 9.5 When the elbow folds through

The ball goes over the top of the valley when its energy is more than the floor at the top. The top is the fold,
$\Delta = \pi$, where $I = I_f$. The elbow **folds through** (Δ passes π) when

$$
E > \frac{L^2}{2I_f} = \frac{I_s}{I_f}\cdot\frac{L^2}{2I_s} = \frac{I_s}{I_f}\,X^2 . \tag{9.8}
$$
% anchor 9:fold

On the table $E = K$, the strike's energy (1.17). This is the one fold-through condition of the story; every later
chapter cites it as (9.8) (Data note 6).

**Equal rods.** $K = \tfrac67p_1^2 - \tfrac{18}{7}p_1p_2 + \tfrac{24}{7}p_2^2$ by (1.18), and
$L^2/2I_f = \tfrac34(p_1 + p_2)^2$. Multiply $K - L^2/2I_f$ by 28 to clear the fractions:

$$
28\Big(K - \frac{L^2}{2I_f}\Big) = 24p_1^2 - 72p_1p_2 + 96p_2^2 - 21(p_1^2 + 2p_1p_2 + p_2^2) = 3p_1^2 - 114\,p_1p_2 + 75\,p_2^2 .
$$

So the elbow folds through when

$$
3p_1^2 - 114\,p_1p_2 + 75\,p_2^2 > 0 \qquad\text{(equal rods)}. \tag{9.9}
$$

**The border is two straight lines.** Both sides of (9.8) grow as the square of the strike, so doubling the strike
changes nothing: the border depends on the strike's direction, not its size. Divide (9.9) by $3p_2^2$; the ratio
$p_1/p_2$ then obeys $(p_1/p_2)^2 - 38\,(p_1/p_2) + 25 = 0$, so $p_1/p_2 = 19 \pm \sqrt{361 - 25} = 19 \pm 4\sqrt{21}$:

$$
p_1 = (19 \mp 4\sqrt{21})\,p_2:\qquad p_1 = 0.6697\,p_2\ \ (56.19^\circ\ \text{above the}\ p_1\ \text{axis}),\qquad
p_1 = 37.33\,p_2\ \ (1.534^\circ). \tag{9.10}
$$
% anchor 9:lines

The left side of (9.9) is positive outside the wedge between the two lines (from 1.53° to 56.19° above the $p_1$ axis,
54.7° wide, and the opposite wedge) and negative inside it. A test point
settles which is which: $\mathbf p = (0,\ 1)$ gives $75 > 0$ (a snap of the shin folds the elbow through), and
$\mathbf p = (1,\ 1)$ gives $-36 < 0$ (a strike that turns the arm as one does not).

**On the lines** the elbow has exactly enough energy to reach the fold and none to pass it. It creeps up to the folded
position and takes for ever to arrive, like a pendulum given exactly enough to stand on its head. Such a borderline motion
is a **separatrix**: it separates the strikes that fold through from those that rock back (§9.7).

## 9.6 Why the lines stand at 60° from a pure spin

Chapter 8 turned the strike into the spin and fold coordinates $X = L/\sqrt{2I_s}$ and $Y = p_\Delta/\sqrt{2I_b}$, with
$K = X^2 + Y^2$ ({8:XY}). On these axes every strike energy is a circle. A pure spin (§9.1) lies on the $X$ axis, $Y = 0$.
Write the strike's direction as the angle $\chi$ from a pure spin: $X = \sqrt E\cos\chi$, $Y = \sqrt E\sin\chi$.

**Rewrite (9.8) in $\chi$.** The right side is $(I_s/I_f)X^2 = (I_s/I_f)E\cos^2\chi$. Divide both sides by $E$:

$$
1 > \frac{I_s}{I_f}\cos^2\chi \quad\Longleftrightarrow\quad \cos^2\chi < \frac{I_f}{I_s}. \tag{9.11}
$$

The border is the **streak angle** $\chi_s$,

$$
\cos^2\chi_s = \frac{I_f}{I_s} = \frac{A + B - 2C}{A + B + 2C}, \qquad\text{streaks at}\ \chi = \pm\chi_s,\ \pi \pm \chi_s. \tag{9.12}
$$
% anchor 9:chis

Four rays, because (9.11) holds $\cos^2\chi$: the strike and its mirror image $-\mathbf p$ fold alike ({1:mirror}). On the
sheet each opposite pair of rays is one straight line through the centre, so the four rays are the two lines (9.10).

**Equal rods.** $I_f/I_s = \tfrac{2/3}{8/3} = \tfrac14$, so $\cos\chi_s = \tfrac12$ and $\chi_s = 60^\circ$ exactly. In
$X$ and $Y$: $X^2 + Y^2 > 4X^2$, that is $Y^2 > 3X^2$, that is $|\tan\chi| > \sqrt3$. The angle is exactly 60° because a
folded pair of equal uniform rods has a quarter of the straight stick's inertia: folding at fixed $L$ costs four times the
spin energy, and a strike folds through when its fold energy $Y^2$ is more than three times its spin energy $X^2$.

*Check through the straightening map.* By {8:straighten}, $X = \tfrac{\sqrt3}{4}(p_1 + p_2)$ and
$Y = \tfrac{\sqrt{21}}{28}(11p_2 - 5p_1)$. On the line $p_1 = 0.6697\,p_2$, take $p_2 = 1$: $X = 0.4330\times1.6697 = 0.7230$ and
$Y = 0.16366\times7.6515 = 1.2523$, so $\tan\chi = 1.732 = \sqrt3$ and $\chi = +60^\circ$. The other line,
$p_1 = 37.33\,p_2$, lands at $\chi = -60^\circ$. Both are exact: on either line $K = L^2/2I_f = 4X^2$, which is $Y^2 = 3X^2$
(checked symbolically, Data note 1).

**Why it holds, in one sentence.** On the table $L$ is kept, so folding the elbow costs the difference between spinning a
short stick and a long one with the same $L$; a strike folds through when it carries more than that, and because both
the cost and the strike's energy grow as the square of the strike, the border is a fixed direction, $60^\circ$ from a pure
spin for two equal rods.

### Worked example 9.1 · two strikes of 40 J on the table

*At $\chi = 55^\circ$.* $X = \sqrt{40}\cos55^\circ = 3.628$ and $Y = \sqrt{40}\sin55^\circ = 5.181\ \sqrt{\mathrm J}$; by
$\mathcal T^{-1}$ ({8:straighten}) this is the strike $\mathbf p = (3.781,\ 4.596)\ \mathrm{kg\,m^2/s}$. Its energy in units
of its spin energy is $E/X^2 = 1/\cos^2 55^\circ = 3.04$, less than the 4 at the fold, so it cannot fold through.

*Second route, from the strike itself.* $L = 3.781 + 4.596 = 8.377\ \mathrm{kg\,m^2/s}$, so $X^2 = L^2/2I_s = \tfrac{3}{16}L^2 = 13.16\ \mathrm J$;
(1.18) gives $K = 39.99\ \mathrm J$ (40 J to the rounding of $\mathbf p$); and $40/13.16 = 3.04$. Same number.

*Where it turns back.* The elbow stops where the floor of the valley reaches its energy: $L^2/2I(\Delta) = E$, that is
$I(\Delta) = L^2/2E = I_s X^2/E = I_s\cos^2\chi = \tfrac83\times0.3290 = 0.877\ \mathrm{kg\,m^2}$. With
$I(\Delta) = \tfrac53 + \cos\Delta$ this gives $\cos\Delta = -0.789$ and $\Delta = \pm142.1^\circ$. The elbow swings between
these two bends, and the tip draws a ring (chapter 11).

*At $\chi = 65^\circ$.* The strike $(2.055,\ 4.118)$ of the same 40 J has $E/X^2 = 1/\cos^2 65^\circ = 5.60$, more than 4:
its elbow passes over the fold every turn, and the tip draws lobes through the pin.

The two strikes lie on either side of the 60° streak, 5° from it each way.

## 9.7 The separatrix

What happens to a strike that lies very close to a streak? Its elbow climbs almost to the fold and lingers there. We now
measure how long it lingers, because that lingering is where gravity will act.

**The top of the valley is a hilltop.** Let $\delta\Delta = \Delta - \pi$ be the bend measured from the fold. By the addition formula
$\cos(\pi + \delta\Delta) = -\cos \delta\Delta$, so $I(\pi + \delta\Delta) = A + B - 2C\cos \delta\Delta$. Expand $\cos \delta\Delta = 1 - \delta\Delta^2/2 + O(\delta\Delta^4)$:

$$ I(\pi + \delta\Delta) = I_f + C\,\delta\Delta^2 + O(\delta\Delta^4). $$

**Expand the floor.** $1/(I_f + C\,\delta\Delta^2) = (1/I_f)(1 - C\,\delta\Delta^2/I_f + \dots)$, so

$$
\frac{L^2}{2I(\pi + \delta\Delta)} = \frac{L^2}{2I_f} - \frac{L^2C}{2I_f^2}\,\delta\Delta^2 + O(\delta\Delta^4). \tag{9.13}
$$

The floor near the fold is an upside-down parabola: a hilltop.

**The motion near the top.** Put (9.13) into (9.7), with $I_b(\Delta) \approx I_b(\pi)$ near the top, and write
$\delta E = E - L^2/2I_f$ for the strike's energy above the hilltop:

$$
\tfrac12\,I_b(\pi)\,\delta\dot\Delta^2 - \tfrac12\,I_b(\pi)\,\omega_f^2\,\delta\Delta^2 = \delta E, \qquad
\omega_f = \frac{|L|}{I_f}\sqrt{\frac{C}{I_b(\pi)}} . \tag{9.14}
$$

$\omega_f$ is the rate at which the hilltop pushes the elbow away from the fold. For the equal rods,
$\omega_f = \tfrac32|L|\sqrt{(1/2)/(7/24)} = \tfrac32|L|\sqrt{12/7} = 1.964\,|L|$ per second, with $L$ in $\mathrm{kg\,m^2/s}$.

**The time to cross the top.** Solve (9.14) for the speed, $\delta\dot\Delta = \sqrt{\dot\Delta_{\text{top}}^2 + \omega_f^2\delta\Delta^2}$ with $\dot\Delta_{\text{top}}^2 = 2\,\delta E/I_b(\pi)$ (the squared bend speed at the very top),
separate the variables and integrate from $-\delta\Delta_0$ to $\delta\Delta_0$, a fixed small stretch around the fold:

$$
t_{\text{cross}} = \int_{-\delta\Delta_0}^{\delta\Delta_0}\frac{d\,\delta\Delta}{\sqrt{\dot\Delta_{\text{top}}^2 + \omega_f^2\delta\Delta^2}} = \frac{2}{\omega_f}\,\operatorname{asinh}\frac{\omega_f\delta\Delta_0}{\dot\Delta_{\text{top}}}
\;\approx\; \frac{1}{\omega_f}\,\ln\frac{4\omega_f^2\delta\Delta_0^2}{\dot\Delta_{\text{top}}^2} \qquad (\dot\Delta_{\text{top}}^2 \to 0). \tag{9.15}
$$
% anchor 9:separatrix

(Differentiate $\operatorname{asinh}(\omega_f\,\delta\Delta/\dot\Delta_{\text{top}})/\omega_f$ to check the integral; for a large argument,
$\operatorname{asinh}$ of a number is $\ln$ of twice that number, up to terms of order its inverse square.) As the strike approaches the streak, $\delta E \to 0$, and the crossing time
grows like $\ln(1/\delta E)$, without bound. On the streak itself the elbow never gets over.

A strike just below the streak ($\delta E < 0$) has $\dot\Delta_{\text{top}}^2 = 2\,\delta E/I_b(\pi) < 0$: it never reaches the
top. By (9.14) its elbow turns back where $\delta\dot\Delta = 0$, at $|\delta\Delta| = |\dot\Delta_{\text{top}}|/\omega_f$,
with $|\dot\Delta_{\text{top}}| = \sqrt{2|\delta E|/I_b(\pi)}$. The same integral, from $\delta\Delta_0$ in to the turning
point and back out, gives

$$
t_{\text{back}} = \frac{2}{\omega_f}\,\operatorname{acosh}\frac{\omega_f\delta\Delta_0}{|\dot\Delta_{\text{top}}|}
\;\approx\; \frac{1}{\omega_f}\,\ln\frac{4\omega_f^2\delta\Delta_0^2}{|\dot\Delta_{\text{top}}|^2}
\qquad (\dot\Delta_{\text{top}}^2 \to 0^-),
$$

the same logarithm as (9.15): a strike just below the streak lingers just as long before it rolls back. (Differentiate
$\operatorname{acosh}(\omega_f\,\delta\Delta/|\dot\Delta_{\text{top}}|)/\omega_f$ to check; for a large argument $\operatorname{acosh}$,
like $\operatorname{asinh}$, is $\ln$ of twice the argument.)

This logarithm is the general rule near a separatrix. Soskin, Mannella and Yevtushenko write the frequency of motion near
a separatrix as $\omega(E) \propto 1/\ln\big(\Delta H/|E - E_s|\big)$, with $E_s$ the separatrix energy [Soskin, Mannella and
Yevtushenko, arXiv:0711.4827, §2, eq. (3)]: the period, and so the time spent near the top, grows like the logarithm of
$1/|E - E_s|$, which is (9.15).

Dullin, studying the double pendulum, notes the same structure in the limit without gravity: the pendulum becomes "two
dynamically coupled rotators with a stable orbit in the stretched configuration $\Delta = 0$, and an unstable orbit in the
folded configuration $\Delta = \pi$" [Dullin, Z. Phys. B 93, 521 (1994), §2, p. 4 of the preprint (Sources used)]. The stable orbit is the bottom of our valley, the unstable one its hilltop.

## 9.8 Gravity back on: why the streaks are bright

Hang the pendulum back on its hook, with gravity weak compared with the strike ($\varepsilon \ll 1$). By (1.15) gravity's
torque changes $L$ a little during every turn, and with $L$ it moves the top of the valley, $L^2/2I_f$, up or down a little.
It also moves up to $\varepsilon E$ back and forth between the kinetic energy $T$ and the height energy $V$; the total $E$
stays fixed. What the elbow has to climb with is the kinetic energy, so with gravity on the margin above the hilltop is
$\delta E = T - L^2/2I_f$ (on the table $T = E$, and this is the $\delta E$ of §9.7). Both $T$ and $L$ now change a little
from turn to turn.

**Far from a streak** these small changes only bend the rhythms. The elbow either clears the top with room to spare or
turns back far below it, every turn, and the motion stays on a slightly deformed torus (chapter 4, {4:kam}).

**Near a streak** the elbow arrives at the fold almost at rest and lingers there for a time that grows like
$\ln(1/|\delta E|)$, by (9.15). While it lingers, the whole pendulum keeps spinning at the rate $\dot\theta_1 = L/I_f$
(set $\dot\Delta = 0$ in (9.6)), so gravity's torque, $-(U_1 - U_2)\sin\theta_1$ for the folded pendulum, swings back and
forth at that rate. How much $L$ and $\delta E$ change during the passage depends on which way the pendulum points while
the elbow lingers. That direction depends on how long the elbow lingered, and so, through the logarithm, very strongly on
$\delta E$. A strike a hair higher arrives at the next passage pointing somewhere else and gets a different push.
Whether the elbow goes over or turns back is then decided afresh at each passage, in a way that a tiny difference in the
strike changes completely. *Inference:* two twins (chapter 5, {5:glow}) that arrive close enough to the streak can disagree
at the first such decision; no parting time of such a strike is measured here.

This is the standard picture of how chaos starts in a nearly regular system [Soskin, Mannella and Yevtushenko,
arXiv:0711.4827, §1, first paragraph: "Even a weak perturbation of an integrable system possessing a separatrix results
in the onset of chaotic motion inside a layer"; §2, eq. (2), the separatrix map, and the first idea after it: a state at
the separatrix energy is chaotic "due to the divergence of $\omega^{-1}(E \to E_s)$"]. Shevchenko builds the same picture
from Chirikov's work on the perturbed pendulum [Shevchenko, arXiv:1312.7099, Phys. Lett. A 372, 808 (2008), §1 and §2,
eq. (1)].

*Inference.* For the hard strikes the decision is what makes the two lines bright on the map. The evidence is the measured
table below (Fact), together with (9.15) and the sources above; no source I read derives it for this pendulum.

**How thin the layer is (Inference).** By the time scaling of chapter 11 ({11:scaling}), every rate of the table's motion
grows as $\sqrt E$. The hilltop rate $\omega_f$ and gravity's swing rate $|L|/I_f$ both grow in proportion to $|L|$. The
ratio of gravity's swing rate to the hilltop rate, $(|L|/I_f)/\omega_f = \sqrt{I_b(\pi)/C} = \sqrt{7/12} = 0.764$ for the
equal rods, is the same at every energy. Measured in the motion's
own time, the only thing that changes with the strike's energy is the size of gravity's shake, $\varepsilon$ of (9.3). So
the chaotic layer around each streak can only depend on $\varepsilon$, and it closes onto the streak as $\varepsilon \to 0$:
the harder the strike, the thinner the streak. Soskin and co-authors report that the usual heuristic criteria give a largest
width of the order of the perturbation's size $h$, and that the true largest width is typically larger, "either by a
numerical factor or by the logarithmic factor" $\ln(1/h)$ [arXiv:0711.4827, §1, the paragraph on heuristic criteria; §4,
eqs. (8)–(10)]. Shevchenko notes that by Chirikov's formulas the layer is "exponentially thin
with the ratio of perturbation frequency to the frequency of small-amplitude phase oscillations" [arXiv:1312.7099, §1]. Here the small swings of the elbow about $\Delta = 0$ also have a
rate proportional to $|L|$ (expand the floor of (9.7) about $\Delta = 0$ as (9.13) does about $\pi$), so every ratio of
rates is a fixed number of order one, the same at every energy, and no exponential thinning with energy is expected. Both points are Inference: no source I read computes the layer for the double pendulum with
weak gravity. Dullin says such a calculation "could be done" for this limit and studies another case instead
[Dullin, §2, p. 4 of the preprint]. The layer's width is measured, not derived, in chapter 18 ({18:width}).

**Measured on the map** (Fact: page sec. 6, recounted from the stored glow map, Data note 3). The map is the glow map of
chapter 5: 921 600 strikes of the window, each watched 6.67 s. "Chaotic" means chaotic by the glow, $v > 0.5$ in (5.3). The
angle is measured on the sheet: the direction of $\mathbf p$, $\operatorname{atan2}(p_2, p_1)$, minus the direction of the
nearer of the two lines (9.10), taken modulo 180°, so that a strike and its mirror $-\mathbf p$ count alike. (On the
$(X, Y)$ axes the same strikes lie at other angles, because $\mathcal T$ does not keep angles.) Only strikes above 196 J
($\varepsilon < 0.2$) are counted; they fill 80.91 % of the window, and the remaining 19.09 % are the strikes below 196 J.

| Direction of the strike, sheet angle from the nearer line of (9.10) | Share of the window | Chaotic by the glow |
|---|---|---|
| within 0.02 rad (1.1°) | 2.06 % | 65.9 % |
| 0.02 to 0.05 rad | 3.08 % | 13.6 % |
| 0.05 to 0.10 rad | 5.14 % | 2.2 % |
| more than 0.10 rad (5.7°) | 70.63 % | 0.0 % |

Within 0.02 rad of the lines, two hard strikes in three are chaotic by the glow; beyond 0.1 rad none is, on this 6.67 s
map. The bright streaks lie on the lines (9.10). The map does not say that the strikes away from them are regular for ever:
it says only that their twins stayed together for 6.67 s.

**Where the table is no guide.** The strike of §9.2, $\mathbf p = (3.03,\ 4.03)$, lies at $\chi = 57.4^\circ$, just inside
the 60° streak, so on the table it would rock back. But it carries only 32 J, less than the 39.2 J gravity can hold as
height energy ($\varepsilon > 1$): it sits in the iris, where gravity is a match for the strike and the table predicts nothing.

## 9.9 Checks

*Units.* $L^2/I$ is $(\mathrm{kg\,m^2/s})^2/(\mathrm{kg\,m^2}) = \mathrm{kg\,m^2/s^2} = \mathrm J$, so the floor of (9.7) is an
energy; $I_b\dot\Delta^2$ is $\mathrm{kg\,m^2}\cdot\mathrm{s^{-2}} = \mathrm J$. In (9.14), $L/I_f$ is in $\mathrm{s^{-1}}$ and
$\sqrt{C/I_b}$ has no unit, so $\omega_f$ is a rate. In (9.2), $\mathrm J\cdot\mathrm{s^{-1}}\cdot\mathrm{s^2} = \mathrm{J\,s} = \mathrm{kg\,m^2/s}$, an
angular momentum.

*A conservation law.* (9.7) is the energy at every bend; at $\Delta = 0$ it reduces to $K = X^2 + Y^2$ of {8:XY}, since
$L^2/2I_s = X^2$ and $\tfrac12 I_b\dot\Delta^2 = Y^2$ there.

*The tie switched off.* With $C = 0$, $I(\Delta) = A + B$ at every bend: the valley is flat, $I_s = I_f$, and (9.12) gives
$\chi_s = 0$: the fold border collapses onto the spin axis, and every strike except a pure spin folds through. With a
flat valley there is no hilltop to linger on, so no streak stands out on the sheet. This is the machine with no tie of
chapter 10.

*Point masses.* Two equal point masses on massless rods have $I_s = 5$, $I_f = 1$ (in $ml^2$), so their streaks stand at
$\arccos\sqrt{1/5} = 63.43^\circ$ (Problem 1), not 60°: the 60° belongs to uniform rods.

> **Key result.** On the table ($g = 0$) the angular momentum $L = p_1 + p_2$ is kept (9.4), and with the energy that makes
> the motion Liouville integrable: no chaos. The elbow moves in the valley $L^2/2I(\Delta)$, $I(\Delta) = A + B + 2C\cos\Delta$,
> with the bend inertia $I_b(\Delta) = \det M(\Delta)/I(\Delta)$ (9.7), and folds through when $E > L^2/2I_f$ (9.8). The border
> is two straight lines on the sheet (9.10), at $\cos^2\chi_s = I_f/I_s$ from a pure spin (9.12): exactly 60° for equal rods.
> Near the border the elbow lingers at the fold for a time $\propto \ln(1/\delta E)$ (9.15); with gravity back, its weak push
> decides each passage there, and the hard strikes near the lines are the chaotic ones.

### Problems

1. Two equal point masses $m$ on massless rods of length $l$ have $A = 2ml^2$, $B = C = ml^2$ (chapter 1, Problem 1). Find
   $I_s$, $I_f$ and $\chi_s$. *(Answer: $5ml^2$, $ml^2$, $63.43^\circ$.)*
2. For the 65° strike of Example 9.1, find the energy left over at the fold and the bend's speed there. *(Answer:
   $40 - 4\times40\cos^2 65^\circ = 11.42\ \mathrm J$; $\dot\Delta = \sqrt{2\times11.42/(7/24)} = 8.85\ \mathrm{rad/s}$.)*
3. Show from (9.5) that the momentum of $\Delta$ in the description $(\theta_1, \Delta)$ is
   $\partial T/\partial\dot\Delta = (B + C\cos\Delta)\dot\theta_1 + B\dot\Delta$, and that this is $p_2$. *(Hint: at fixed
   $\dot\theta_1$, a change of $\dot\Delta$ changes only $\dot\theta_2$.) This $p_2$ is not the bend momentum $p_\Delta$ of
   chapter 8: the momentum of $\Delta$ depends on which angle is held fixed beside it, $\theta_1$ here and the spin angle
   $\varphi$ there. At the hanging pose $p_\Delta = (11p_2 - 5p_1)/16 \ne p_2$.*
4. At what strike energy is gravity's shake $\varepsilon = 0.2$, and at what energy is it 0.065, for the equal rods? Why
   does the table of §9.8 use "above 196 J"? *(Answer: 196 J and 600 J by (9.3); above 196 J gravity can move at most a
   fifth of the energy between motion and height.)*

### Data and checks

1. Every new algebra step of this chapter is checked symbolically by
   `notes/fig13/readability/chapters/check_09-11.py` (SymPy; run `python3 check_09-11.py`, it prints PASS or FAIL per tag and
   exits 1 on any failure). Tags for this chapter: 9.2–9.4b (substitution, momentum, completed square), 9.If, 9.Is, 9.6,
   9.7, 9.7n, 9.7a, 9.7s (the lines and the test points), 9.T, 9.8, 9.9 (the lines at exactly ±60°), 9.blow–9.blow4 and
   9.w (the blow bounds), Ex9.1–Ex9.1d (Example 9.1, both routes), 9.Ibpi, Pr9.2, 9.ex71 (57.38°), 9.hill, 9.hill2, 9.rate,
   9.ratio, 9.log (the hilltop and the crossing time), Pr9.1, 9.eps. Result on 12 December 2026: all pass.
2. The blow bounds and their signed values are also in `notes/fig13/check-note.md`, line 103, and
   `tools/fig13/derivation_numbers.py`, line 107.
3. The measured table is page section 6 (`tools/fig13/fig13_note.html`, lines 112–117). Recounted in the cold read
   (12 December 2026) from the stored glow map `public/images/fig13/chaos-map-rods-P20.png` (1280 × 720, the 6.67 s glow
   map) by `notes/fig13/readability/coldread/recount_shares.py`: v = (alpha/255)^(1/0.8) as `tools/fig13/map_png.py` stores
   it, chaotic = v > 0.5, K > 196 J, angle = |atan2(p₂, p₁) − line| taken modulo π, to the nearer of the two lines (9.10).
   All eight numbers are reproduced to the digits shown; the same run gives 80.91 % of the window above 196 J.
4. The equal-rod numbers of (9.10), 0.6697 and 37.33, are also computed in `tools/fig13/derivation_numbers.py`, lines
   126–127.
5. Algebra added in the cold read (12 December 2026) and checked by SymPy in the editor's scratch, not yet tagged in
   `check_09-11.py`: the $\delta E < 0$ return time ($\tfrac{d}{dx}\operatorname{acosh}(\omega x/a)/\omega = 1/\sqrt{\omega^2x^2 - a^2}$, and
   the logarithmic form to $6\times10^{-8}$ at $a = 10^{-3}$); the ratio $\sqrt{7/12} = 0.7638$; the sheet angle of the cell
   $(17.78, 2)$ used in chapter 11.
6. Handles for readers of the page: the table on the air-hockey table is the page's Gravity slider at 0; the valley's floor
   in units of $X^2$ is page Figure 8.1, "The elbow's valley on the air-hockey table"; (9.8) is the page's (8), (32), (49)
   and (84); (9.12) for equal rods is the page's (84), $\cos^2 = \tfrac14$ at 60°, 120°, 240°, 300° (page sec. 50), with
   $\chi$ for the page's $\varphi$.

### Sources used

- Rafat, M. Z., Wheatland, M. S. and Bedding, T. R., "Dynamics of a double pendulum with distributed mass",
  arXiv:0812.0393, §III.B "Motion at high energies". <https://arxiv.org/abs/0812.0393>. Read (§III.B, whole).
- Tong, D., *Classical Dynamics*, Cambridge lecture notes, ch. 2, §2.4 (symmetry and conservation, eq. (2.60)).
  <http://www.damtp.cam.ac.uk/user/tong/dynamics/two.pdf>. Read (§2.4–2.6).
- Soskin, S. M., Mannella, R. and Yevtushenko, O. M., "Separatrix chaos: new approach to the theoretical treatment",
  arXiv:0711.4827, §1 and §2, eqs. (1)–(3); §4, eqs. (8)–(10). <https://arxiv.org/abs/0711.4827>. Read (§1, §2, §4).
- Shevchenko, I. I., "The width of a chaotic layer", arXiv:1312.7099, Phys. Lett. A 372,
  808 (2008), §1 and §2, eq. (1). <https://arxiv.org/abs/1312.7099>. Read (§1, §2).
- Dullin, H. R., "Melnikov's method applied to the double pendulum", Z. Phys. B 93, 521 (1994). Read in the preprint
  version, <https://secure.maths.usyd.edu.au/u/dullin/preprints/dopePRELIM.pdf> (dated 10 August 2002), §2, p. 4; the
  journal version was not opened.
