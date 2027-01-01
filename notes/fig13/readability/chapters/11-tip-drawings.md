```
Chapter 11 · What the tip draws · Part 3
Draws on: page sections 20 ("Where a lobe comes from"), 21 ("Without gravity, one number decides", without its (49)) and
          10 ("Reading the cells"), merged; the cell counts of section 6; the checks of section 24.
Fixes: audit 1.5 (δ and q/k are defined here before any use; section 10 used them before section 20); rosette, closed
       rosette, turning rosette replace "flower" and "rotating orbit" (notation.md §7); Δ = θ₁ − θ₂ of (47) becomes
       Δ = θ₂ − θ₁ and ψ becomes θ̄ (cos is even, so (47) keeps its form); λ (time scale) → c; α (kick direction) → χ, with
       the caveat in Open (b); "the bench's chart" is explained (it is on the subpage "The hunt for periodic orbits");
       (49) becomes a citation of (9.9); derivation-check §2, sec. 21 (the one-line homogeneity argument for time scaling is
       added, with a source).
Provides anchors: 11:lobe (11.1), 11:closure (11.4), 11:scaling (11.5).
Notation added: none (ζ, θ̄, δ, q, k, c are in notation.md).
Open: (a) Section 21's δ-curve is drawn against the sheet angle atan2(p₂, p₁), not against χ; notation.md maps the page's
      α (kick direction) to χ, the angle from pure spin. The two are tied one-to-one by 𝒯, so "δ depends on the direction
      only" holds for either; but the bench's horizontal axis is the sheet angle, and this draft says so. Reported as a
      possible fault in notation.md.
      (b) The 80 closed-rosette directions of section 21 are quoted from the page; their data file is not named there beyond
      tools/fig13/hunt.py.
      (c) Which six of the 38 ring cells fold through with gravity (page sec. 6) is not recorded anywhere I found; the text
      says so. The with-gravity counts 60 / 32 / 6 are the page's, not recounted (no simulation allowed in the cold read).
Cold read (12 Dec): reader-P3 items 3, 20, 25-32. Δ ≡ 0 (mod 2π) at alignments; turning rosette defined by contrast with
      the butterfly; rings described with the inner radius 2l cos(Δ_max/2) (0.65 m at 55°), not "near the 2 m circle";
      §11.5 counts rewritten with a kind × count table ((9.9) on the 100 cell centres: 60 fold, 40 not, of which (±3.56, ±2)
      are the pupil cells; tangles: 4 among the 60, 2 among the 38); (17.78, 2) placed 0.085 rad from the flat line on the
      sheet, 8.0° in χ, 193 J; Example 11.1 headed "on the table" with a caution at 40 J; butterfly cites (13.1); Bocci read
      (§3, eqs. 3.1-3.7, point masses), L&L cited via Fowler; file names and check tags moved to the Data notes.
```

# 11 · What the tip draws

## 11.1 The picture

Put your forearm in line with your upper arm: your hand is as far from your shoulder as it can be. Fold the elbow all the
way and your hand comes back to the shoulder. Now keep turning the forearm the same way, as if the elbow had no stop: the
hand passes the shoulder and goes out again on the other side. A double pendulum does this with its tip. Each time the
elbow folds through, the tip passes through (or near) the pin and draws one loop, a **lobe**. If the elbow never folds
through, the tip never comes in, and it draws a **ring**.

So far we have asked whether two twins stay together. We now return to the drawings themselves, the lamps in the hall, and
ask what decides their shape.

## 11.2 Where the tip is

Use the complex position of chapter 2 ({2:tip}): $\zeta = y + i\,x$, real axis pointing down, imaginary axis to the right. A
rod of length $l$ at the angle $\theta$ from straight down is the arrow $l\,e^{i\theta}$, and the tip is the sum of the two
arrows:

$$ \zeta = l_1e^{i\theta_1} + l_2e^{i\theta_2}. $$

**Equal rods.** Write the two angles through their mean $\bar\theta = (\theta_1 + \theta_2)/2$ and the bend
$\Delta = \theta_2 - \theta_1$: $\theta_1 = \bar\theta - \Delta/2$ and $\theta_2 = \bar\theta + \Delta/2$. Take
$e^{i\bar\theta}$ out of both terms; what is left is $l\,(e^{-i\Delta/2} + e^{i\Delta/2}) = 2l\cos(\Delta/2)$ (Euler's formula):

$$
\zeta = l\,e^{i\theta_1} + l\,e^{i\theta_2} = 2l\cos\frac{\Delta}{2}\;e^{i\bar\theta}. \tag{11.1}
$$
% anchor 11:lobe

The tip lies along the mean angle $\bar\theta$, at the signed distance $2l\cos(\Delta/2)$ from the pin. When the arms line up
($\Delta = 0$, or a whole number of turns) it is on the rim, $2l$ away; when they fold ($\Delta = \pi$) it is at the pin.
(Since $\cos$ is even, the formula is the same if the bend is counted the other way, $\theta_1 - \theta_2$; Data note 2.)

**Any rods.** Multiply $\zeta$ by its complex conjugate:
$|\zeta|^2 = l_1^2 + l_2^2 + l_1l_2\,(e^{i(\theta_1 - \theta_2)} + e^{-i(\theta_1 - \theta_2)}) = l_1^2 + l_2^2 + 2l_1l_2\cos\Delta$.
The tip is furthest out, $l_1 + l_2$, when the arms line up, and nearest in, $|l_1 - l_2|$, when they fold. Only equal
lengths bring the tip through the pin; for unequal rods each lobe passes the pin at the distance $|l_1 - l_2|$.

**Where a lobe points.** At an alignment, $\Delta = 2\pi n$, so $\theta_1$ and $\theta_2$ differ by whole turns and
$\zeta = (l_1 + l_2)\,e^{i\theta_2}$: the tip of the lobe lies in the direction of the lower rod at that moment.

**Lobes and rings.** If the elbow folds through, (9.8), $\Delta$ keeps turning: the tip runs out to the rim, back through
the pin, out to the rim on the other side, and one full turn of $\Delta$ draws one lobe. If it does not, $\Delta$ rocks
between $\pm\Delta_{\max} < \pi$, and the tip stays at least $2l\cos(\Delta_{\max}/2)$ from the pin. For the 55° strike of
Example 9.1, $\Delta_{\max} = 142.1^\circ$ and the tip never comes closer than $2\cos71.05^\circ = 0.65\ \mathrm m$: a ring.

Every pendulum in this story starts hanging, $\theta_1 = \theta_2 = 0$: the arms are lined up, so the start is itself a lobe
tip, and every rosette here has a lobe pointing straight down.

## 11.3 The lobe turn and closure

Call $\delta$, the **lobe turn**, the angle the lower rod turns between two successive alignments. By §11.2 the next lobe
tip lies $\delta$ further round than the last. A motion that keeps folding through therefore draws lobes turned, one after
another, by $\delta$: a **rosette**.

**On the table the rosette is exact.** Take gravity away (chapter 9). At each alignment $\Delta \equiv 0 \pmod{2\pi}$; the energy (9.7) and
the kept $L$ then fix $\dot\Delta$ (its size by (9.7), its sign because $\Delta$ keeps turning one way) and so $\dot\theta_1$
by (9.6). So the state at every alignment is the same, except for the direction the pendulum points. Turning the whole
pendulum about the pin is a symmetry of the table (§9.3), so the motion after each alignment is the motion after the first,
turned by the angle the pendulum has turned. Every lobe is the first lobe, turned by a whole number of $\delta$'s.

**When it closes.** After $k$ lobes the drawing has turned by $k\delta$. It joins up with its start when $k\delta$ is a
whole number of turns:

$$
\frac{\delta}{2\pi} = \frac qk \pmod 1, \qquad q, k\ \text{whole numbers with no common factor}. \tag{11.4}
$$
% anchor 11:closure

Then the motion is periodic, and the tip draws a **closed rosette** of $k$ lobes. Its lobes visit $k$ directions in turn,
so the lobe direction goes all the way round: a **turning rosette**. On the table every closed rosette with $q \ne 0$ is of
this kind. The word earns its keep with gravity on, where a closed rosette can also have a lobe direction that swings back
and forth instead of going round: the butterfly of §11.5 and chapter 13. If $\delta/2\pi$ is irrational the rosette never closes and its
lobes fill a disc.

**With gravity**, turning the pendulum is no longer a symmetry: down is special. Successive lobes are not exact copies,
$\delta$ changes from lobe to lobe, and (11.4) with the mean $\delta$ is necessary for a closed rosette but not enough. A
closed rosette must then be found as a whole periodic motion, by shooting (chapter 12, {12:shooting}).

## 11.4 Without gravity, the direction decides

**The equations have no clock of their own.** With $g = 0$ the Lagrangian is the kinetic energy alone,
$\mathcal L = T = \tfrac12\dot{\boldsymbol\theta}^{\mathsf T}M(\Delta)\dot{\boldsymbol\theta}$, which is homogeneous of degree 2 in
the time derivatives. Let $\boldsymbol\theta(t)$ be a motion and $c > 0$ a number, and try $\boldsymbol\theta_c(t) = \boldsymbol\theta(ct)$.
Its velocities are $c\,\dot{\boldsymbol\theta}(ct)$ and its accelerations $c^2\ddot{\boldsymbol\theta}(ct)$. In each
Euler–Lagrange equation, $\frac{d}{dt}\partial T/\partial\dot\theta_i - \partial T/\partial\theta_i = 0$, every term is either
$M$ times an acceleration or a product of two velocities; each therefore picks up exactly $c^2$, and the equation still
holds. So:

$$
g = 0:\qquad \boldsymbol\theta(t)\ \text{a motion with the strike}\ \mathbf p\ \Longrightarrow\ \boldsymbol\theta(ct)\ \text{a motion with the strike}\ c\,\mathbf p,\ \text{energy}\ c^2K. \tag{11.5}
$$
% anchor 11:scaling

(The momenta $\mathbf p = M\dot{\boldsymbol\theta}$ pick up one factor $c$, the energy two.) Kick twice as hard and the same
curve is drawn twice as fast. With gravity the terms $U_i\sin\theta_i$ have no time derivative and pick up no $c^2$, so
(11.5) fails (Data note 1). This is mechanical similarity in its simplest case: multiplying the Lagrangian by a constant
leaves the equations of motion unchanged, and a change of the time scale does exactly that when the Lagrangian is the
kinetic energy alone [Fowler, UVa Physics 7010, lecture 5 "Mechanical Similarity", section "Lagrangian Treatment"; Fowler
follows Landau and Lifshitz, *Mechanics*, §10, which is cited here only through him].

**So $\delta$ depends on the strike's direction only.** The drawing of $\boldsymbol\theta(ct)$ is the drawing of
$\boldsymbol\theta(t)$, so the lobe turn is the same for $\mathbf p$ and $c\,\mathbf p$. A direction can be named by the angle
$\chi$ from a pure spin on the $(X, Y)$ axes ({8:XY}), or by the angle $\operatorname{atan2}(p_2, p_1)$ on the sheet; the
straightening map $\mathcal T$ is linear ({8:straighten}), so each fixes the other. Whether the rosette exists at all is also
a matter of direction: the elbow folds through for $\cos^2\chi < I_f/I_s$, (9.11).

### δ as one integral ★

Along one fold-through, $\Delta$ runs once from one alignment to the next, from 0 to $2\pi$ (take it increasing; a decreasing one is the mirror image).
**Change the variable from time to bend:** $dt = d\Delta/\dot\Delta$, and $\dot\Delta$ never vanishes on a fold-through.
**Use (9.6)** for the upper rod's speed, $\dot\theta_1 = [L - (B + C\cos\Delta)\dot\Delta]/I(\Delta)$, and add $\dot\Delta$ for the
lower rod's:

$$
\delta = \int\dot\theta_2\,dt = \int_0^{2\pi}\frac{\dot\theta_1 + \dot\Delta}{\dot\Delta}\,d\Delta
= 2\pi + \int_0^{2\pi}\Big[\frac{L}{I(\Delta)\,\dot\Delta} - \frac{B + C\cos\Delta}{I(\Delta)}\Big]d\Delta , \tag{11.6}
$$

with $\dot\Delta(\Delta) = \sqrt{2\,[E - L^2/2I(\Delta)]/I_b(\Delta)}$ from (9.7). The $2\pi$ does not matter mod $2\pi$. Under
(11.5), $L \to cL$, $E \to c^2E$, $\dot\Delta \to c\dot\Delta$, and the integrand is unchanged: (11.6) shows directly that
$\delta$ depends on the direction only (Data note 1). It also shows what happens at a streak: there $E \to L^2/2I_f$,
$\dot\Delta \to 0$ at $\Delta = \pi$, and the first term grows without bound like the logarithm of (9.15). Near the streaks the
lobe turn changes fastest with the direction (Inference from (11.6) and (9.15)).

Bocci and Mingari Scarpello solve the gravity-free double pendulum of two point masses this way [arXiv:2104.13211, §3,
eqs. (3.1)–(3.7)]: the momentum of the upper angle is kept, and both the time and the upper angle are integrals over the
cosine of the angle between the arms. (11.6) is the same kind of integral for two rods, with $A$, $B$, $C$ in place of the
point masses' coefficients.

### Measured: the lobe turn against the direction

One turn of $\Delta$ was integrated for 1800 strike directions, 0.1° apart, and $\delta$ read off; solving (11.4) on that
curve gives 80 directions for closed rosettes of 2 to 12 lobes (Fact: page sec. 21; Data note 2). The curve is drawn
against the sheet angle $\operatorname{atan2}(p_2, p_1)$ from 0° to 180°, in the chart "Without gravity: δ/2π for each
kick direction" of the hunt for periodic orbits (appendix B); dots mark the closed rosettes at $g = 0$ with $k \le 8$,
and a ring the strike being tried, measured with gravity (Fact: Data note 2).

Two checks (Fact: page sec. 24): the fold-through edges found by integration, 0.0262 and 0.9791 rad above
the $p_1$ axis, agree with the lines (9.10), 0.0268 rad (1.534°) and 0.9807 rad (56.19°), to one scan step; and on the bench,
with gravity, the 7-lobe closed rosette from the strike $(-30.04,\ 2.52)\ \mathrm{kg\,m^2/s}$ keeps $\delta/2\pi$ within
$4\times10^{-5}$ of $\tfrac47$ over 64 lobes.

**Why it holds, in one sentence.** The tip is the sum of two arrows, so it reaches the pin exactly when the arms fold; on the
table every fold-through is a turned copy of the first, so the drawing is a rosette turned by $\delta$ per lobe, and because
the gravity-free equations have no clock of their own, $\delta$ is fixed by the strike's direction alone.

### Worked example 11.1 · the two strikes of Example 9.1, drawn on the table ($g = 0$)

- *55° from pure spin, 40 J.* No fold-through (Example 9.1): $\Delta$ rocks between $\pm142.1^\circ$. By (11.1) the tip stays
  between $2\cos(142.1^\circ/2) = 0.65\ \mathrm m$ and $2\ \mathrm m$ from the pin: a ring.
  *Second route*, by $|\zeta|^2 = 2 + 2\cos\Delta$ with $\cos\Delta = -0.789$: $|\zeta| = \sqrt{0.422} = 0.65\ \mathrm m$. Same.
- *65° from pure spin, 40 J.* Fold-through: a rosette whose lobes pass through the pin, turned by a $\delta$ fixed by 65°
  alone. Struck at 160 J in the same direction ($c = 2$), it draws the same rosette in half the time.
- *With gravity.* At 40 J gravity can hold 39.2 J as height energy ($\varepsilon = 0.98$, (9.3)), so the hanging pendulum
  struck with these momenta draws something else; the table predicts nothing there (§9.8). At 160 J ($\varepsilon = 0.25$)
  and above the table's drawing is a fair first guide, bent by gravity.

## 11.5 Reading the cells

The sheet of a hundred strikes of Fig. 13 (chapter 2, {2:sheet}) shows four kinds of drawing (Fact: page sec. 10).

- **Rings.** Between the two streaks, in the wedge that holds the direction $(1, 1)$, towards the corners where $p_1$ and
  $p_2$ have the same sign: (9.9) fails there. The elbow does not fold through; it rocks, and the whole pendulum whirls
  round the pin. The tip stays outside a circle of radius $2l\cos(\Delta_{\max}/2)$ (§11.2): near 2 m for a strike close to
  pure spin, where the arm stays nearly straight, and smaller as the strike approaches a streak (0.65 m at 55°, Example
  11.1).
- **Rosettes.** Where (9.9) holds. Each turn of the elbow draws one lobe through the pin, the next turned by $\delta$; when
  $\delta/2\pi = q/k$ the rosette closes with $k$ lobes, (11.4). The hunt for periodic orbits finds these strikes
  (chapter 12).
- **Butterflies.** The column $p_1 = 3.56$, upper half: pin the cell $(3.56,\ 10)$. Here each lobe lands almost on the last,
  so the lobe direction drifts slowly, and gravity makes it swing about straight down like a pendulum; the lobes pile up at
  the two turning points, the wings. Tuned to $(3.557,\ 12.211)$ it closes after 24 lobes: the butterfly (Fact:
  {13:strike}; chapter 13).
- **Tangles.** The cells on the glow, chaotic by the glow ({5:glow}). Six of the hundred strikes, three mirror pairs:
  $(3.56,\ 6)$ and $(-3.56,\ -6)$, $(-3.56,\ 2)$ and $(3.56,\ -2)$, $(17.78,\ 2)$ and $(-17.78,\ -2)$. The last pair lies
  near the flat streak: on the sheet its direction is 6.42° above the $p_1$ axis, 0.085 rad (4.9°) from the line at 1.53°;
  in $\chi$ it is at −52.0°, 8.0° from the streak at −60°. It carries 193 J, so gravity's shake is still $\varepsilon = 0.20$.
  Their drawings never settle into a figure; restart and they draw the same tangle again, because the computer repeats the same arithmetic, but strike a hair differently and the tangle is another one.

**How many of each.** On the table, (9.9) sorts the hundred cell centres exactly (counted here from the centres):

| On the table, by (9.9) | Cells | Among them |
|---|---|---|
| fold through: lobes | 60 | the butterfly column $(3.56,\ 10)$ to $(3.56,\ 18)$; four tangles, $(\pm3.56,\ \pm6)$ and $(\mp3.56,\ \pm2)$ |
| rock: rings | 38 | two tangles, $(\pm17.78,\ \pm2)$ |
| rock: rings, but in the pupil | 2 | $(3.56,\ 2)$ and $(-3.56,\ -2)$, 6.3 J each, below the pupil's 9.8 J |

With gravity on, the two lowest cells lie in the pupil, where the lower rod cannot go over the top and the table says
nothing. The figure shows, by the page's count (Fact: page sec. 6, the paragraph after its table), 60 cells with lobes,
32 with rings, and six of the 38 table rings that fold through all the same, because gravity changes $L$ on the way. Which
six these are is not recorded, and they need not be tangles: four of the six tangles are fold-through cells by (9.9). The
tangles are a different cut through the same hundred cells, by the glow rather than by the drawing.

Every drawing has a twin on the opposite side of the centre, mirrored left to right: the symmetry
$(\boldsymbol\theta, \mathbf p) \to (-\boldsymbol\theta, -\mathbf p)$ of chapter 1 ({1:mirror}). By (11.1) it sends $\zeta$ to its
complex conjugate, $y + ix \to y - ix$: a left–right mirror.

## 11.6 Checks

*Units.* In (11.6), $L/(I\dot\Delta)$ is $(\mathrm{kg\,m^2/s})/(\mathrm{kg\,m^2}\cdot\mathrm{s^{-1}})$, a pure number, and so is
$(B + C\cos\Delta)/I$: $\delta$ is an angle, as it must be.

*A limit: no tie.* With $C = 0$, (9.6) gives $\dot\theta_1 = [L - B\dot\Delta]/(A + B)$, and $I$ and $I_b$ are constant, so
$\dot\Delta$ is constant and $\delta = 2\pi + 2\pi(L/\dot\Delta - B)/(A + B)$: a smooth function of the direction, with no
streak where it runs away.

*A symmetry.* The mirror $\mathbf p \to -\mathbf p$ reverses $L$ and $\dot\Delta$ together, so the integrand of (11.6) keeps its
value while the direction of integration reverses: $\delta \to -\delta$, the mirrored rosette.

> **Key result.** The tip is $\zeta = 2l\cos(\Delta/2)\,e^{i\bar\theta}$ for equal rods (11.1): one lobe through the pin per
> fold-through, a ring when the elbow rocks. On the table each lobe is the last one turned by the lobe turn $\delta$, and the
> rosette closes with $k$ lobes when $\delta/2\pi = q/k$ (11.4). With $g = 0$ the equations are homogeneous of degree 2 in time
> derivatives, so $\boldsymbol\theta(ct)$ is the motion for the strike $c\,\mathbf p$ (11.5), and $\delta$ (11.6) depends on the
> strike's direction alone. With gravity, closure must be found by shooting (chapter 12).

### Problems

1. Two rods of 1 m and 0.5 m. How far from the pin does each lobe pass, and how far out does it reach? *(Answer: 0.5 m and
   1.5 m, from $|\zeta|^2 = l_1^2 + l_2^2 + 2l_1l_2\cos\Delta$.)*
2. A rosette has $\delta/2\pi = 0.4$. After how many lobes does it close, and how many times has the lobe direction gone round?
   *(Answer: $0.4 = \tfrac25$: 5 lobes, 2 turns.)*
3. Show that (11.5) also holds for a motion that does not fold through, and that the period of a ring's rocking is
   proportional to $1/|\mathbf p|$. *(Hint: (11.5) does not use folding; the rocking period of $\boldsymbol\theta(ct)$ is the old
   one divided by $c$.)*
4. With gravity, write the Euler–Lagrange equation for $\theta_1$ along $\boldsymbol\theta(ct)$ and show that it holds only if
   $U_1\sin\theta_1$ is multiplied by $c^2$, that is, if $g$ is replaced by $c^2g$. What does this say about a pendulum
   struck twice as hard under four times the gravity? *(Answer: it draws the same curve, twice as fast: the scaling of
   chapter 10 in another form.)*

### Data and checks

1. `notes/fig13/readability/chapters/check_09-11.py`, tags for this chapter (tags named in the text: 11.4g, 11.5): 11.1 (11.1), 11.2 ($|\zeta|^2$), 11.3 (the lobe tip
   along $\theta_2$), 11.4 and 11.4g (the scaling with and without gravity), 11.5 and 11.5b (the integrand of (11.6) is free of
   the strike's size; $\dot\theta_1$ from (9.6)), 11.6 (0.65 m), 11.7 (the integrand of (11.6)). All pass on 12 December 2026.
2. The δ-curve and the 80 directions: `tools/fig13/hunt.py`; the chart: subpage "The hunt for periodic orbits",
   `public/simulations/flower-hunt.html`, lines 134–136 (caption) and 379–400 (drawing): wine dots for the closed rosettes,
   a rose ring for the kick on the bench. The page's phrase "the bench's chart" means this chart; the page's (47) counts the bend as
   θ₁ − θ₂. The page's existing figures for this chapter are that chart and the sheet's cells
   (page sections 10 and 6); no new figure is made.
   Cell counts of §11.5 recomputed in the cold read (12 December 2026) from the cell centres p₁ = ±3.556, ±10.67, ±17.78,
   ±24.89, ±32.00 and p₂ = ±2, ±6, ±10, ±14, ±18 with (9.9) and (1.18): 60 fold, 40 not, K(±3.56, ±2) = 6.26 J; the angles
   of (17.78, 2) (sheet 6.42°, χ = −51.96°, K = 193.19 J). Arithmetic only, no integration.
3. Section 24's checks: the page's "How the hunt was checked" paragraph (`public/simulations/momentum-spirographs.html`,
   line 1381); scripts `tools/fig13/hunt.py`, `hunt_inspect.py`, `butterfly.py`.

### Sources used

- Fowler, M., *Graduate Classical Mechanics* (UVa Physics 7010), lecture 5 "Mechanical Similarity", section "Lagrangian
  Treatment", <https://galileoandeinstein.phys.virginia.edu/7010/CM_05_MechSim.html>. Read. It follows Landau and Lifshitz,
  *Mechanics*, §10 (not opened here).
- Bocci, A. and Mingari Scarpello, G., "The Differential Equations of Gravity-free Double Pendulum: Lauricella Hypergeometric
  Solutions and Their Inversion", arXiv:2104.13211v2 (2022), DOI 10.9734/ARJOM/2022/v18i330362; §3, eqs. (3.1)–(3.7): point
  masses, the momentum of the upper angle kept, time and upper angle as quadratures in the cosine of the relative angle.
  <https://arxiv.org/abs/2104.13211>. Read (§3), 12 December 2026.
- Dullin, H. R., Z. Phys. B 93, 521 (1994), preprint `dopePRELIM.pdf`, §2, p. 4: without gravity the motion reduces to
  hyperelliptic functions. Read.
