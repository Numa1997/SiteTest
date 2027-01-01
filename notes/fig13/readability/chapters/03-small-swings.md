```
Chapter 03 · Small swings · Part 1
Draws on: new chapter; page sec. 53 (88)–(90) for the general mode equation, which this chapter derives for any rods
       before sec. 53 (chapter 10, {10:curve}) uses it on one curve of shapes
Fixes: page sec. 5 and its key result ("below 9.8 J no strike is chaotic", "chaos only where a rod can go over the top"):
       §3.6 states why gentle strikes look regular and where that stops being true, without claiming that the pupil is
       free of chaos (derivation check §0 item 2)
Provides anchors: 3:modes (3.3), (3.4); 3:t0 (3.5)
Notation added (all from notation.md's free letters, local to this chapter): ϖ = ω²l/g (squared rate in units of g/l);
       Υ, Υ₁, Υ₂ (shape ratio, lower rod's swing over upper rod's); 𝚼₁, 𝚼₂ = (1, Υᵢ) (mode shapes, bold capital Upsilon:
       the vector of the ratio Υᵢ; seam repair 12 Dec, it was bold lower-case υ, which is now the aim error of ch. 19);
       ςᵢ(t), ς̂ᵢ (mode coordinate and its amplitude); ιᵢ (inertia of a mode); U = diag(U₁, U₂) (stiffness matrix of small
       swings; since the cold read also in the table of chapter 0). ω₁, ω₂ and t₀ are notation.md's. The page's
       (88)–(90) use s and x-like letters; none is carried over.
Open: none
Cold read (12 Dec): the fast mode's upper rod swings half as far as the lower (not "hardly"); "about" dropped from t₀;
       "chaos does not wait" marked Inference; Rafat's energies given in their unit, (1/12)m₂gL, and as fractions of
       their turn-over energies (paper reread, §IV eq. 21, §V.B, §V.C); author initials M. Z. Rafat; the check of the
       page's (90) moved to Data note 1; the key-result box moved after §3.6 and extended by where regularity stops.
       Tong §2.6.1 rechecked: it is the double pendulum.
```

# 3 Small swings

## 3.1 The picture

Tap a hanging double pendulum lightly and watch. The motion looks untidy at first, but after a few swings you can see two
rhythms in it. One is a slow, calm sway in which both rods lean to the same side together, almost as if the pendulum
were one long stick. The other is a quick flutter in which the elbow and the tip move in opposite directions, the lower rod
kinking back and forth against the upper one. Every gentle motion is these two swings laid on top of each other, each at
its own steady pace, each keeping its own share of the energy. A bridge, a guitar string and a molecule do the same
thing; the swings are called **normal modes**.

Before we look for chaos, we should understand the case where there is none. We find the two rhythms, their shapes and how a
strike shares its energy between them. At the end we see why this picture makes gentle strikes predictable, and where it
simply stops being true.

## 3.2 The model: keep only what is first order

"Small" means that the angles and the speeds are small, so that a product of two of them is much smaller than either.
Hamilton's equations (1.15) are

$$ \dot{\boldsymbol\theta} = M(\Delta)^{-1}\mathbf p,\qquad
\dot p_1 = +C\sin\Delta\,\dot\theta_1\dot\theta_2 - U_1\sin\theta_1,\qquad \dot p_2 = -C\sin\Delta\,\dot\theta_1\dot\theta_2 - U_2\sin\theta_2 . $$

Go through them term by term and keep only the terms of first order in the small quantities $\theta_i$, $p_i$.

- $\sin\theta_i = \theta_i - \theta_i^3/6 + \dots$, so $\sin\theta_i \to \theta_i$.
- $\cos\Delta = 1 - \Delta^2/2 + \dots$, so $M(\Delta) \to M(0) = M_0$, and $M(\Delta)^{-1}\mathbf p \to M_0^{-1}\mathbf p$; the change is $\Delta^2\,\mathbf p$, third order.
- $C\sin\Delta\,\dot\theta_1\dot\theta_2$ is a product of three small quantities: dropped.

What is left is

$$ \dot{\boldsymbol\theta} = M_0^{-1}\mathbf p,\qquad \dot{\mathbf p} = -U\boldsymbol\theta,\qquad U = \begin{pmatrix}U_1 & 0\\ 0 & U_2\end{pmatrix};\qquad
\text{together:}\quad M_0\,\ddot{\boldsymbol\theta} = -U\boldsymbol\theta . \tag{3.1} $$

This is Newton's law for two masses on springs: $M_0$ plays the mass, $U$ the stiffness. The same result comes from the
energy (1.8) kept to second order, $\tfrac12\dot{\boldsymbol\theta}^{\mathsf T}M_0\dot{\boldsymbol\theta} + \tfrac12\boldsymbol\theta^{\mathsf T}U\boldsymbol\theta$, since $1 - \cos\theta_i \approx \theta_i^2/2$.
Note where the coupling sits: gravity pulls each rod back on its own ($U$ is diagonal); the rods talk to each other only
through the off-diagonal $C$ of $M_0$, the tie. The fast flutter of §3.1 is the tie made visible.

## 3.3 Two rhythms

Look for a motion in which both rods swing at one rate $\omega$, with fixed shape:

$$ \boldsymbol\theta(t) = \begin{pmatrix}1\\ \Upsilon\end{pmatrix}\varsigma(t),\qquad \varsigma(t) = \hat\varsigma\,\sin\omega t . \tag{3.2} $$

The upper rod swings with amplitude $\hat\varsigma$, the lower one $\Upsilon$ times as far; $\varsigma(t)$ is the **mode coordinate**. (A motion that
starts at a turning point has $\cos\omega t$ instead; nothing below changes.)

Then $\ddot{\boldsymbol\theta} = -\omega^2\boldsymbol\theta$ and (3.1) becomes $(U - \omega^2M_0)\,(1, \Upsilon)^{\mathsf T}\varsigma(t) = 0$ at every time, so
$(U - \omega^2M_0)\,(1, \Upsilon)^{\mathsf T} = 0$. A 2 × 2 matrix sends a nonzero vector to zero only if its determinant vanishes:

$$ \det(U - \omega^2M_0) = (U_1 - \omega^2A)(U_2 - \omega^2B) - \omega^4C^2 = 0 ,$$

and multiplying out,

$$ (AB - C^2)\,\omega^4 - (AU_2 + BU_1)\,\omega^2 + U_1U_2 = 0 . \tag{3.3} % anchor 3:modes
$$

This is a quadratic in $\omega^2$. Both its roots are positive: their product $U_1U_2/(AB - C^2)$ and their sum
$(AU_2 + BU_1)/(AB - C^2)$ are positive, because $AB - C^2 > 0$ (§1.8). So every double pendulum, of any rods, has exactly
two rhythms $0 < \omega_1 < \omega_2$. (Tong §2.6 eq. (2.129) is this equation for any number of coordinates, written
$V\mu = \omega^2T\mu$.)

**Equal rods.** Put in $A = \tfrac43$, $B = \tfrac13$, $C = \tfrac12$ (in $m\,l^2$) and $U_1 = \tfrac32$, $U_2 = \tfrac12$ (in $m g l$), and write
$\varpi = \omega^2 l/g$, the squared rate in units of $g/l$. Then $AB - C^2 = \tfrac49 - \tfrac14 = \tfrac{7}{36}$ and $AU_2 + BU_1 = \tfrac23 + \tfrac12 = \tfrac76$, and (3.3) is
$\tfrac{7}{36}\varpi^2 - \tfrac76\varpi + \tfrac34 = 0$, or, times 36,

$$ 7\varpi^2 - 42\varpi + 27 = 0,\qquad \varpi = \frac{42 \pm \sqrt{42^2 - 4\cdot7\cdot27}}{14} = \frac{42 \pm \sqrt{1008}}{14} = 3 \pm \frac{6}{\sqrt7} ,$$

because $\sqrt{1008} = 12\sqrt7$. So $\varpi_1 = 0.7322$, $\varpi_2 = 5.2678$, and

$$ \omega_1 = 0.856\,\sqrt{g/l},\qquad \omega_2 = 2.295\,\sqrt{g/l}\qquad\text{(equal rods)}. \tag{3.4} % anchor 3:modes
$$

**The natural clock.** The scale of all these rates is the time

$$ t_0 = \sqrt{l_1/g} = 0.31944\ \mathrm s\quad(l_1 = 1\ \mathrm m,\ g = 9.8\ \mathrm{m/s^2}), \tag{3.5} % anchor 3:t0
$$

the time a stone takes to fall half a rod length ($\tfrac12 g t_0^2 = l_1/2$). With it, $\omega_1 = 0.856/t_0 = 2.679$ rad/s and
$\omega_2 = 2.295/t_0 = 7.185$ rad/s: the slow sway takes $2\pi/\omega_1 = 2.35$ s, the flutter $2\pi/\omega_2 = 0.87$ s. The flutter
is 2.68 times faster.

## 3.4 The two shapes

The first row of $(U - \omega^2M_0)(1, \Upsilon)^{\mathsf T} = 0$ reads $(U_1 - \omega^2A) - \omega^2C\,\Upsilon = 0$, so the shape of each mode is
the ratio

$$ \Upsilon = \frac{U_1 - \omega^2A}{\omega^2C}\quad\Big(= \frac{3}{\varpi} - \frac83\ \text{for equal rods}\Big). \tag{3.6} $$

For the equal rods, $\varpi_1 = 3 - 6/\sqrt7$ gives $\Upsilon_1 = -\tfrac13 + \tfrac{2\sqrt7}{3} = +1.431$ and $\varpi_2$ gives $\Upsilon_2 = -\tfrac13 - \tfrac{2\sqrt7}{3} = -2.097$.

- **Slow mode**, $\Upsilon_1 = +1.43$: both rods lean the same way, the lower one 1.43 times as far. The pendulum sways as one
  bent stick.
- **Fast mode**, $\Upsilon_2 = -2.10$: the rods lean opposite ways, the lower one twice as far. The elbow goes one way, the tip the
  other; the upper rod swings half as far as the lower.

The two shapes are **orthogonal** in a sense set by the masses. Call the two shapes $\boldsymbol\Upsilon_1 = (1, \Upsilon_1)$ and $\boldsymbol\Upsilon_2 = (1, \Upsilon_2)$. Write the mode equation for both modes,
$U\boldsymbol\Upsilon_1 = \omega_1^2M_0\boldsymbol\Upsilon_1$ and $U\boldsymbol\Upsilon_2 = \omega_2^2M_0\boldsymbol\Upsilon_2$. Multiply the first on the left by $\boldsymbol\Upsilon_2^{\mathsf T}$, the second by
$\boldsymbol\Upsilon_1^{\mathsf T}$, and subtract. Because $U$ and $M_0$ are symmetric, $\boldsymbol\Upsilon_2^{\mathsf T}U\boldsymbol\Upsilon_1 = \boldsymbol\Upsilon_1^{\mathsf T}U\boldsymbol\Upsilon_2$ and the same for $M_0$, so

$$ 0 = (\omega_1^2 - \omega_2^2)\,\boldsymbol\Upsilon_1^{\mathsf T}M_0\,\boldsymbol\Upsilon_2\quad\Longrightarrow\quad \boldsymbol\Upsilon_1^{\mathsf T}M_0\,\boldsymbol\Upsilon_2 = 0,\quad\text{and then}\quad \boldsymbol\Upsilon_1^{\mathsf T}U\boldsymbol\Upsilon_2 = 0 . \tag{3.7} $$

Check with numbers, $\boldsymbol\Upsilon_i = (1, \Upsilon_i)$: $\tfrac43 + \tfrac12(\Upsilon_1 + \Upsilon_2) + \tfrac13\Upsilon_1\Upsilon_2 = 1.3333 - 0.3333 - 1.0000 = 0$, since $\Upsilon_1 + \Upsilon_2 = -\tfrac23$
and $\Upsilon_1\Upsilon_2 = \tfrac19 - \tfrac{28}{9} = -3$.

**Why it matters.** Any small motion is a sum of the two modes,
$\boldsymbol\theta(t) = \varsigma_1(t)\,\boldsymbol\Upsilon_1 + \varsigma_2(t)\,\boldsymbol\Upsilon_2$. Put this into the energy; by (3.7) every cross term $\varsigma_1\varsigma_2$ drops out:

$$ E = \sum_{i = 1, 2}\Big(\tfrac12\,\iota_i\,\dot\varsigma_i^2 + \tfrac12\,\iota_i\,\omega_i^2\,\varsigma_i^2\Big),\qquad \iota_i = \boldsymbol\Upsilon_i^{\mathsf T}M_0\,\boldsymbol\Upsilon_i,\quad \iota_i\omega_i^2 = \boldsymbol\Upsilon_i^{\mathsf T}U\boldsymbol\Upsilon_i . \tag{3.8} $$

Two separate springs. Each mode keeps its own energy $E_i$ for ever, because nothing in (3.8) passes energy from one to the
other. That is the whole content of "two independent swings".

## 3.5 A strike in modes

A strike starts the pendulum at $\boldsymbol\theta = 0$, so each mode starts at $\varsigma_i = 0$ and swings as $\varsigma_i = \hat\varsigma_i\sin\omega_it$. The
starting speeds come from the strike, $\dot{\boldsymbol\theta}(0) = M_0^{-1}\mathbf p$ by (1.12). Split them along the shapes,
$\dot{\boldsymbol\theta}(0) = \dot\varsigma_{10}\boldsymbol\Upsilon_1 + \dot\varsigma_{20}\boldsymbol\Upsilon_2$; then $\hat\varsigma_i = \dot\varsigma_{i0}/\omega_i$ and $E_i = \tfrac12\iota_i\dot\varsigma_{i0}^2$.

**Pure modes.** A strike starts the slow mode alone if $\dot{\boldsymbol\theta}(0) \propto \boldsymbol\Upsilon_1$, that is $\mathbf p \propto M_0\boldsymbol\Upsilon_1$. For the equal
rods $M_0\boldsymbol\Upsilon_1 = (\tfrac43 + \tfrac12\Upsilon_1,\ \tfrac12 + \tfrac13\Upsilon_1)$, the direction $p_2/p_1 = 0.477$ on the sheet; the fast mode alone
needs $p_2/p_1 = -0.699$. Two lines through the centre of the sheet. Near its centre, strikes on them make the two pure
rhythms; every other gentle strike makes a mix.

**Worked example.** Strike the upper rod alone, $\mathbf p = (1, 0)\ \mathrm{kg\,m^2/s}$ (equal rods, $m = 1$ kg, $l = 1$ m).

- Starting speeds (problem 3 of chapter 2): $\dot{\boldsymbol\theta}(0) = (\tfrac{12}{7},\ -\tfrac{18}{7}) = (1.714,\ -2.571)$ rad/s.
- Split: $\dot\varsigma_{10} + \dot\varsigma_{20} = 1.714$ and $1.431\,\dot\varsigma_{10} - 2.097\,\dot\varsigma_{20} = -2.571$. From the first, $\dot\varsigma_{10} = 1.714 - \dot\varsigma_{20}$; into the second,
  $2.453 - 3.528\,\dot\varsigma_{20} = -2.571$, so $\dot\varsigma_{20} = 1.424$ and $\dot\varsigma_{10} = 0.290$ rad/s.
- Inertias of the modes: $\iota_1 = \tfrac43 + \Upsilon_1 + \tfrac13\Upsilon_1^2 = 3.446$, $\iota_2 = \tfrac43 + \Upsilon_2 + \tfrac13\Upsilon_2^2 = 0.702$ (kg·m²).
- Energies: $E_1 = \tfrac12(3.446)(0.290)^2 = 0.145$ J, $E_2 = \tfrac12(0.702)(1.424)^2 = 0.712$ J.
- Check by the other route: the strike energy (1.18) is $K = \tfrac67 = 0.857$ J, and $0.145 + 0.712 = 0.857$ J. Same number.
  83 % of the energy goes into the flutter: twisting the upper rod alone mostly sets the lower rod kinking against it.
- Amplitudes: $\hat\varsigma_1 = 0.290/2.679 = 0.108$ rad, $\hat\varsigma_2 = 1.424/7.185 = 0.198$ rad. So $|\theta_1| \le \hat\varsigma_1 + \hat\varsigma_2 = 0.31$ rad and
  $|\theta_2| \le 1.431\hat\varsigma_1 + 2.097\hat\varsigma_2 = 0.57$ rad (33°).

At 0.57 rad, $\sin\theta$ differs from $\theta$ by 5.3 %. This strike, with under a tenth of the 9.8 J that the lower rod needs to
turn over, is already at the edge of what "small" means.

## 3.6 Why gentle strikes are regular, and where that stops

**The reason.** In the linear model (3.1) the motion is fixed for ever by four numbers: the two mode energies $E_1, E_2$ and
the two phases. Each mode is a clock with its own hand. Two strikes that differ a little start the clocks with a little
different amplitude and the hands a little apart, and they stay a little apart: the error does not grow, because each
clock keeps its own steady rate. In the language of chapter 4, every motion lies on a torus fixed by its two actions
$J_i = E_i/\omega_i$ {4:tori}. That is why the centre of Fig. 13, where strikes are gentle, is the calm part of the sheet.

**The limits.** Three effects grow as the strike gets harder.

1. *The rhythms start to depend on the size of the swing.* A single pendulum swung wide takes longer per swing:
   $T = T_0\,(1 + \theta_0^2/16 + \dots)$ for amplitude $\theta_0$ (Fact: Wikipedia, "Pendulum (mechanics)", section "Arbitrary-amplitude
   period", power series). The same happens to both modes of the double pendulum. In the linear model the rates do not
   depend on the energies at all, so this "twist" {4:twist} is entirely a nonlinear effect.
2. *The modes start to trade energy.* The dropped terms, $\theta^3$ from $\sin\theta$, $\Delta^2$ from $\cos\Delta$, and the product
   $C\sin\Delta\,\dot\theta_1\dot\theta_2$, contain both $\varsigma_1$ and $\varsigma_2$, so (3.8) no longer splits into two separate springs.
3. *Most motions still stay regular, but not all.* With twist and a weak exchange, the KAM theorem {4:kam} says most of the
   tori described above survive, slightly bent; between them thin layers of chaotic motion appear, first near rhythms in simple
   whole-number ratio. Inference: chaos therefore need not wait until a rod can go over the top (KAM says which tori survive;
   it does not by itself say how wide the layers between them are). Fact: for a double pendulum of two square plates,
   Rafat, Wheatland and Bedding find the first chaotic orbits at an energy about a quarter (0.24) of the energy at which
   the outer plate can turn over, and chaos over the whole section at about two thirds of the energy at which the inner
   plate can; for a simple double pendulum of two point masses they find the first chaos at 0.42 of the outer mass's
   turn-over energy (arXiv:0812.0393, §V.B and §V.C; in their unit, one twelfth of a plate's weight times its side, these
   are $E \approx 4$ against 16.97, $E \approx 25$ against 37.95, and $E \approx 10$ against 24). Fact: the page's own section 54 counts strikes that part between 10 and 100 s, "some of
   them below 9.8 J".

**What Fig. 13 sees.** The glow map watches each strike for 6.67 s, fewer than three slow swings (6.67 s / 2.35 s = 2.8).
On it no strike below 9.8 J counts as chaotic (Fact: page sec. 5, share table, 0.0 % below 9.8 J). Inference: the chaotic
layers there are thin and slow, so a short watch with a tiny starting difference between twins does not resolve them; it
is a statement about the map, not about the pendulum. Chapters 5 and 6 measure where the twins part {5:glow},
{6:thresholds}; chapter 10 uses (3.3) along a curve of rod shapes {10:curve}.

**Why it holds, in one sentence.** Near the bottom the pendulum is two independent springs, and independent springs cannot
amplify a small difference; only the nonlinear terms, which grow with the strike, let the two rhythms push each other.

### Checks

*Units.* In (3.3), $AB\,\omega^4$ is $\mathrm{kg^2m^4\,s^{-4}}$ and $U_1U_2$ is $\mathrm J^2 = \mathrm{kg^2m^4\,s^{-4}}$; the equation is homogeneous.

*Limit, no tie.* With $C = 0$, (3.3) factors into $(U_1 - \omega^2A)(U_2 - \omega^2B) = 0$: two separate pendulums with
$\omega^2 = U_1/A$ and $U_2/B$. For one uniform rod on a pin, $U/I = (mg\,l/2)/(ml^2/3) = 3g/(2l)$, the "rod swings like a simple
pendulum two thirds its length" of Wikipedia, "Pendulum (mechanics)", section "Compound pendulum".

*Limit, point masses.* For two equal point masses on massless rods, $A = 2$, $B = C = 1$ (in $ml^2$), $U_1 = 2$, $U_2 = 1$ (in $mgl$),
and (3.3) gives $\varpi^2 - 4\varpi + 2 = 0$, $\omega^2 = (2 \mp \sqrt2)\,g/l$: Tong's result, §2.6.1.

> **Key result.** Near the hanging rest the pendulum is two masses on springs, $M_0\ddot{\boldsymbol\theta} = -U\boldsymbol\theta$ (3.1). It has
> two rhythms, the roots of $(AB - C^2)\omega^4 - (AU_2 + BU_1)\omega^2 + U_1U_2 = 0$ (3.3); for equal rods $\omega = 0.856$ and
> $2.295\,\sqrt{g/l}$ (3.4), periods 2.35 s and 0.87 s with $t_0 = \sqrt{l_1/g} = 0.319$ s (3.5). The slow mode sways both rods the
> same way, the fast one kinks them against each other. The modes are orthogonal (3.7), so each keeps its own energy (3.8).
> Gentle strikes stay regular on the short map; nonlinear terms let the modes trade energy, and thin chaotic layers can
> appear below 9.8 J, too thin and slow for the 6.67 s glow map to show (Inference, §3.6).

### Problems

1. Show that the slow mode is slower than a single uniform rod of length $l_1 + l_2 = 2l$ hanging from the pin, whose rate is
   $\sqrt{3g/(2\cdot2l)} = 0.866\sqrt{g/l}$. (Answer: put the straight shape $\boldsymbol\Upsilon = (1, 1)$ into the ratio
   $\boldsymbol\Upsilon^{\mathsf T}U\boldsymbol\Upsilon/\boldsymbol\Upsilon^{\mathsf T}M_0\boldsymbol\Upsilon = (\tfrac32 + \tfrac12)/(\tfrac43 + 1 + \tfrac13) = \tfrac34$, so $\omega = 0.866\sqrt{g/l}$, the straight rod. The slow mode's $\omega_1^2$ is
   the smallest value this ratio takes over all shapes, so bending the stick to $\Upsilon_1 = 1.43$ can only lower it: $0.856 < 0.866$.)
2. Find the strike on the sheet, of energy 0.1 J, that starts the slow mode alone with $p_1 > 0$. (Answer: direction
   $p_2 = 0.477\,p_1$; by (1.18) $K = p_1^2(\tfrac67 - \tfrac{18}{7}0.477 + \tfrac{24}{7}0.477^2) = 0.410\,p_1^2$, so $p_1 = 0.494$,
   $p_2 = 0.236\ \mathrm{kg\,m^2/s}$.)
3. Why does the strike $\mathbf p = (1, 0)$ of §3.5 put most of its energy into the fast mode, although it pushes only the upper
   rod? (Answer: it gives $\dot\theta_2 < 0$ against $\dot\theta_1 > 0$, by the tie; opposite turning is the fast shape.)

---

### Data and checks

1. Algebra: `part1_checks.py` in this folder, tags `3.lin` (3.1), `3.modes` (3.3), `3.eq`, `3.roots`, `3.w` (3.4), `3.t0`,
   `3.wrad` (3.5), `3.shape` (3.6), `3.orth` (3.7), `3.tong`, `3.p90`, `3.ex` (worked example), `3.pb1`, `3.pb2` (problems), and the printed lines for
   amplitudes, pure-mode directions and the 5.3 % sine error. All pass.
   The page's (90), page sec. 53: on the curve $m_2l_2 = m_1l_1$, (3.3) with the page's coefficients (89) is exactly the
   page's (90), and at the page's $s = 1$ it gives back 0.856 and 2.295 (tag `3.p90`); chapter 10 {10:curve} uses (3.3)
   on that curve in its own letters.
2. The 0.0 % chaotic share below 9.8 J and the 6.67 s watch are the page's (sec. 5 share table; notation.md §7, glow map).

### Sources used

- D. Tong, *Classical Dynamics*, §2.6 eq. (2.129) (normal modes, $V\mu = \omega^2T\mu$), §2.6.1 (point-mass double pendulum,
  $\omega^2 = (2 \mp \sqrt2)g/l$), <https://www.damtp.cam.ac.uk/user/tong/dynamics.html>. Read in this thread (davidtong.org copy).
- Wikipedia, "Pendulum (mechanics)", sections "Arbitrary-amplitude period" ($T = T_0(1 + \theta_0^2/16 + \dots)$) and
  "Compound pendulum" (uniform rod, equivalent length $\tfrac23\ell$), <https://en.wikipedia.org/wiki/Pendulum_(mechanics)>,
  revision 1381752772. Read in this thread.
- M. Z. Rafat, M. S. Wheatland, T. R. Bedding, *Dynamics of a double pendulum with distributed mass*, Am. J. Phys. 77 (2009),
  §IV eq. (21) (the energy unit, $\tfrac1{12}m_2gL$), §V.B (first chaos at $E \approx 4$–4.5, below $E_1 = 16.97$; global chaos
  at $E \approx 25$, below $E_2 = 37.95$), §V.C (simple double pendulum: first chaos at $E_{c,s} \approx 10$, $E_{c,s}/E_{1,s} \approx 0.42$),
  <https://arxiv.org/abs/0812.0393>. Read by the derivation-check thread; §IV–§V reread in the cold read, 12 December 2026.
- J. D. Meiss, "Hamiltonian systems", Scholarpedia 2(8):1943 (2007), KAM section (twist condition; island chains and
  chaotic layers), <http://www.scholarpedia.org/article/Hamiltonian_systems>. Read in this thread.
