```
Chapter 10 · Other rods: two numbers, not five · Part 3
Draws on: page section 9 ("Other proportions: two numbers, not five"); section 53 ("Along one curve: short and heavy to
          long and light") moves here as §10.9.
Fixes: derivation-check §0 item 1 (the wrong pointer "the eigenvalues λ± of section 6" is gone: the eigenvalues are
       G± of {7:G}); the four-symbol renaming paragraph of sec. 9 is deleted (notation.md makes it unnecessary);
       μ_f → I_b, α → χ_s, θ (tilt) → β, a → 1 + u, P = 1 + 3μ + μλ² → 3(A + B); derivation-check §2, sec. 9 (the
       diagonalisation behind tan 2β = 2C/(A − B), written in G, and the derivative step behind λ_max are added); sec. 53:
       s → μ with λ = 1/μ, normal modes cited from {3:modes}; the figure "Change the pendulum, keep the question" is said to
       be in appendix B.
Provides anchors: 10:units (10.3), 10:ABC (10.4), 10:K (10.5), 10:thresholds (10.6), 10:tilt (10.10), 10:chis (10.11),
                  10:lmax (10.12), 10:curve (10.14)–(10.15).
Notation added: chapter-local, cold read: n_β = (cos β, sin β), I_β = n_βᵀM₀n_β (I family), G₁₁, G₁₂, G₂₂ (entries of G),
                the small ring p̊, t̊, M̊, V̊, H̊ for pure numbers in §10.3 only. Otherwise none (μ, λ, β, G, I_b, u, χ_s, t₀ are in notation.md). The page's "curve B" keeps its name in one
                sentence, for the reader who knows the slider.
Open: (a) that the spread of the two rhythms causes the falling share along μλ = 1 is the page's own Inference, untested
      (§10.9). (b) New observation of this draft, checked in SymPy: at λ_max the tilt is exactly 45° (A = B there).
      (c) Which momentum unit the curve maps' gap uses is read from the code (kg·m²/s with m₁ = l₁ = 1, g = 9.8), not from
      the run's stored metadata (Data note 3).
Cold read (12 Dec): reader-P3 items 5, 7, 9, 20, 23, 24. Tilde for "pure number" → small ring (p̊, t̊, M̊, V̊, H̊),
      because t̃ is chapter 17's path parameter; R(β) → Rot(β); generic matrix entries a, b, c → G₁₁, G₁₂, G₂₂; the
      direction e → n_β and m(β) → I_β; the ratio r → "the tie ratio 2C/(A + B)" (no letter); ★ removed from §10.8;
      §10.5's "no member comes close to the untied machine" corrected (the shear grows, the streaks still close); curve
      maps now state watch = 100 t₀, gap threshold 0.1 in rad and kg·m²/s, window on the (X, Y) axes with radius
      2√(2(U₁+U₂)); run names, paths and check tags moved to the Data notes.
```

# 10 · Other rods: two numbers, not five

## 10.1 The picture

A model railway is built at 1:87 and still looks like a railway. A double pendulum scales the same way, only more
strictly. Make both rods twice as long and every motion is the same motion, larger and slower. Make both twice as heavy
and every motion is the same motion, struck twice as hard. Make gravity stronger and the same motion runs faster. What
these three changes cannot alter is the pendulum's **shape**: how heavy and how long the lower rod is compared with the
upper one. This chapter shows that the two ratios

$$
\mu = \frac{m_2}{m_1},\qquad \lambda = \frac{l_2}{l_1} \tag{10.1}
$$

are the only numbers the map depends on, once momentum, energy and time are measured in the pendulum's own units. So far we
have studied one pair of rods; this lets us speak about all of them. We then see how the eye, its lean and its streaks follow
from these two ratios.

## 10.2 The machine with any uniform rods

Two uniform rods hang from a pin, the upper of mass $m_1$ and length $l_1$, the lower of mass $m_2$ and length $l_2$ hung
from the end of the upper. For a uniform rod the centre sits at the middle, $a_i = l_i/2$, and the inertia about the centre
is $I_i = m_il_i^2/12$ (§1.2). Put these into (1.5) and (1.7), one coefficient at a time:

- $A = m_1a_1^2 + I_1 + m_2l_1^2 = \tfrac14m_1l_1^2 + \tfrac1{12}m_1l_1^2 + m_2l_1^2 = \tfrac13 l_1^2\,(m_1 + 3m_2)$;
- $B = m_2a_2^2 + I_2 = \tfrac14m_2l_2^2 + \tfrac1{12}m_2l_2^2 = \tfrac13m_2l_2^2$;
- $C = m_2l_1a_2 = \tfrac12m_2l_1l_2$;
- $U_1 = g(m_1a_1 + m_2l_1) = \tfrac12 g\,l_1(m_1 + 2m_2)$;
- $U_2 = g\,m_2a_2 = \tfrac12 g\,m_2l_2$. $\qquad (10.2)$

For two rods of 1 kg and 1 m these are $A = \tfrac43$, $B = \tfrac13$, $C = \tfrac12\ \mathrm{kg\,m^2}$, $U_1 = 14.7$ and
$U_2 = 4.9\ \mathrm J$, as in chapter 1. The strike is as before, (1.16): it changes only the momenta, and just after it
$\mathbf p = M_0\,\dot{\boldsymbol\theta}$ with the hanging matrix $M_0$.

## 10.3 The pendulum's own units

**Choose the units.** Measure mass in $m_1$, length in $l_1$ and time in $t_0 = \sqrt{l_1/g}$ ({3:t0}; 0.31944 s for
$l_1 = 1$ m). In the time $t_0$ a stone dropped from rest falls $\tfrac12 g t_0^2 = \tfrac12 l_1$: exactly half the upper
rod. Then

- inertia is measured in $m_1l_1^2$,
- angular momentum in $m_1l_1^2/t_0 = m_1\sqrt{g\,l_1^3}$,
- energy in $m_1l_1^2/t_0^2 = m_1g\,l_1$.

**Write every quantity as unit times number.** With a small ring for the pure number (used in this section only),
$$
\mathbf p = m_1\sqrt{g\,l_1^3}\;\mathring{\mathbf p},\qquad t = t_0\,\mathring t,\qquad M = m_1l_1^2\,\mathring M,\qquad V = m_1g\,l_1\,\mathring V ,
$$
and leave the angles alone (an angle has no unit).

**The energy scales as one piece.** The kinetic part of (1.13) is
$\tfrac12\mathbf p^{\mathsf T}M^{-1}\mathbf p = \dfrac{m_1^2g\,l_1^3}{m_1l_1^2}\,\tfrac12\mathring{\mathbf p}^{\mathsf T}\mathring M^{-1}\mathring{\mathbf p} = m_1g\,l_1\cdot\tfrac12\mathring{\mathbf p}^{\mathsf T}\mathring M^{-1}\mathring{\mathbf p}$,
the same factor as the height energy. So $H = m_1g\,l_1\,\mathring H$, with $\mathring H$ built from pure numbers only.

**Hamilton's equations scale alike on both sides.** In (1.14), $d\theta/dt = t_0^{-1}\,d\theta/d\mathring t$ on the left;
on the right, $\partial H/\partial p = \dfrac{m_1g\,l_1}{m_1\sqrt{g\,l_1^3}}\,\partial\mathring H/\partial\mathring p = \sqrt{g/l_1}\;\partial\mathring H/\partial\mathring p = t_0^{-1}\,\partial\mathring H/\partial\mathring p$.
For the momenta, $dp/dt = m_1\sqrt{g\,l_1^3}\,t_0^{-1}\,d\mathring p/d\mathring t = m_1g\,l_1\,d\mathring p/d\mathring t$ and
$\partial H/\partial\theta = m_1g\,l_1\,\partial\mathring H/\partial\theta$. Cancel the common factors:

$$
\frac{d\theta_i}{d\mathring t} = \frac{\partial\mathring H}{\partial\mathring p_i},\qquad
\frac{d\mathring p_i}{d\mathring t} = -\frac{\partial\mathring H}{\partial\theta_i}. \tag{10.3}
$$
% anchor 10:units

The equations in the pendulum's units are the same equations, with every coefficient a pure number. Dullin reduces the
double pendulum's parameters in the same way, by scales of energy and time [Dullin, Z. Phys. B 93, 521 (1994), §2,
eqs. (1)–(7), read in the preprint]; Jiménez López and García-Garrido write the point-mass double pendulum in such units,
with time in $\sqrt{l_2/g}$ and energy in $m_2l_2g$ [arXiv:2403.07000, §2, eqs. (9)–(22); their ratios are $l_1/l_2$ and
$m_1/m_2$, the inverses of ours, because they measure in the lower rod].

**The coefficients become shape numbers.** Divide (10.2) by $m_1l_1^2$ (inertias) or by $m_1g\,l_1$ (energies), and use
$m_2 = \mu m_1$, $l_2 = \lambda l_1$:

$$
A = \frac{1 + 3\mu}{3},\quad B = \frac{\mu\lambda^2}{3},\quad C = \frac{\mu\lambda}{2},\qquad
U_1 = \frac{1 + 2\mu}{2},\quad U_2 = \frac{\mu\lambda}{2}. \tag{10.4}
$$
% anchor 10:ABC

**Why the map has only two numbers.** Both pendulums start hanging and are struck with momenta $\mathring{\mathbf p}$; the twin
starts $10^{-4}$ rad away in $\theta_1$, an angle, so the same number in any units. The gap between twins ({5:glow}) adds
angle gaps to momentum gaps; measured with momenta in $m_1\sqrt{g\,l_1^3}$ it is the same number for both. So two
pendulums with the same $\mu$ and $\lambda$ have the same map once their axes, their watch and the momentum part of the
gap are all read in their own units. The left-hand maps of the figure "Change the pendulum, keep the question" (appendix B)
are computed exactly so, with $m_1 = l_1 = g = 1$ (Fact: page section 9, paragraph "The pendulum's own units"). That is
the whole content of "two numbers, not five".

**The strike's energy.** Invert $M_0$ with (10.4) as in (1.12). First the determinant:
$AB - C^2 = \tfrac{(1+3\mu)\mu\lambda^2}{9} - \tfrac{\mu^2\lambda^2}{4} = \tfrac{\mu\lambda^2(4 + 12\mu - 9\mu)}{36} = \tfrac{\mu\lambda^2(4 + 3\mu)}{36}$.
Then (1.17), $K = (Bp_1^2 - 2Cp_1p_2 + Ap_2^2)/2(AB - C^2)$, becomes

$$
K = \frac{6\,\big(\lambda^2\mu\,p_1^2 - 3\lambda\mu\,p_1p_2 + (1 + 3\mu)\,p_2^2\big)}{\lambda^2\mu\,(4 + 3\mu)}, \tag{10.5}
$$
% anchor 10:K

which for $\mu = \lambda = 1$ is $\tfrac67p_1^2 - \tfrac{18}{7}p_1p_2 + \tfrac{24}{7}p_2^2$, (1.18).

## 10.4 The three energies of the eye

The lower rod can go over the top once the strike carries its own rise, $2U_2$; the upper rod once it carries $2U_1$; both
together once it carries $2(U_1 + U_2)$ (the thresholds of chapter 6, {6:thresholds}). In the pendulum's units, by (10.4):

$$
2U_2 = \mu\lambda,\qquad 2U_1 = 1 + 2\mu,\qquad 2(U_1 + U_2) = 1 + 2\mu + \mu\lambda\qquad (\times\, m_1g\,l_1). \tag{10.6}
$$
% anchor 10:thresholds

For equal rods these are 1, 3 and 4, that is 9.8, 29.4 and 39.2 J. A short, light lower rod ($\mu\lambda$ small) shrinks the
pupil almost to nothing: such a rod goes over the top with a small strike. The first two trade places when the lower rod is
long: $\mu\lambda > 1 + 2\mu$ once $\lambda > 2 + 1/\mu$ (divide by $\mu$), as at $\mu = \lambda = 4$, where they are 16
and 9.

## 10.5 Spin and fold for any rods

Chapter 8 turned the two angles into the angle of the whole pendulum and the bend of the elbow ({8:spinfold}). For any rods
the formulas are those of chapter 8 with the coefficients (10.4):

- the inertias $I_s = A + B + 2C$ (straight) and $I_b = (AB - C^2)/I_s$ (the bend);
- the weight $u = -(B + C)/I_s$, so $1 + u = (A + C)/I_s$, and the bend momentum $p_\Delta = (1 + u)\,p_2 + u\,p_1$;
- the spin and fold coordinates $X = L/\sqrt{2I_s}$, $Y = p_\Delta/\sqrt{2I_b}$, with $K = X^2 + Y^2$ ({8:XY}).

With (10.4):

$$
1 + u = \frac{A + C}{I_s} = \frac{2 + 3(2 + \lambda)\mu}{2 + 2(3 + 3\lambda + \lambda^2)\mu}\quad\Big(=\tfrac{11}{16}\ \text{equal rods}\Big). \tag{10.7}
$$

(Multiply $A + C = \tfrac{1 + 3\mu}{3} + \tfrac{\mu\lambda}{2}$ and $I_s = \tfrac{1 + 3\mu + \mu\lambda^2}{3} + \mu\lambda$ by 6.)
On the $(X, Y)$ axes every pendulum's eye is drawn with circles.

**The shear.** The lean of the eye on the sheet's own $(p_1, p_2)$ axes comes from the shear of chapter 7 ({7:shear}), whose amount is

$$
\frac CB = \frac{\mu\lambda/2}{\mu\lambda^2/3} = \frac{3}{2\lambda}. \tag{10.8}
$$

The mass ratio drops out of the shear. As $\lambda \to 0$ the tie $C = \mu\lambda/2$ shrinks, but $C/B = 3/(2\lambda)$ grows
without bound: beside the lower rod's own inertia $B$ the tie never becomes small, and the shear of chapter 7 does not die
away. The streaks, though, depend on the tie beside $A + B$, not beside $B$ (§10.7), and that ratio does vanish for a very
short, very long or very light lower rod (§10.8). There the streaks close onto the spin axis, as for the machine with no tie
at all, $C = 0$ (a lower rod hung at its middle; §1.10), whose ellipses do not lean and whose map shows no streak (§9.9).

## 10.6 The tilt of the eye

The mass ratio is gone from the shear but not from the tilt the reader sees. On the sheet's axes the eye lies along the
**long axis** of the equal-energy ellipse $K = \mathbf p^{\mathsf T}G\,\mathbf p$, with $G = \tfrac12M_0^{-1}$ ({7:G}):

$$
G = \frac{1}{2(AB - C^2)}\begin{pmatrix} B & -C\\ -C & A\end{pmatrix}. \tag{10.9}
$$

**Which axis is long.** Along the unit direction $\mathbf n_\beta = (\cos\beta, \sin\beta)$, at the angle $\beta$ above the
$p_1$ axis, the ellipse reaches out to $|\mathbf p| = \sqrt{E/\mathbf n_\beta^{\mathsf T}G\,\mathbf n_\beta}$.
It reaches furthest where $\mathbf n_\beta^{\mathsf T}G\,\mathbf n_\beta$ is smallest: along the eigenvector of $G$'s smaller eigenvalue
$G_-$. Since $G$ is a multiple of $M_0^{-1}$, that is the eigenvector of $M_0$'s larger eigenvalue: the direction of strike
that costs least energy is the one in which the pendulum carries most inertia.

**Turn the axes to find it.** Turn the axes by the angle $\beta$: $\mathbf p = \mathrm{Rot}(\beta)\,\mathbf q$ with
$\mathrm{Rot}(\beta) = \bigl(\begin{smallmatrix}\cos\beta & -\sin\beta\\ \sin\beta & \cos\beta\end{smallmatrix}\bigr)$. Write
$G = \bigl(\begin{smallmatrix}G_{11} & G_{12}\\ G_{12} & G_{22}\end{smallmatrix}\bigr)$; it becomes $\mathrm{Rot}(\beta)^{\mathsf T}G\,\mathrm{Rot}(\beta)$,
whose off-diagonal element is, multiplying out and using $2\sin\beta\cos\beta = \sin2\beta$ and
$\cos^2\beta - \sin^2\beta = \cos2\beta$,

$$ \tfrac12(G_{22} - G_{11})\sin2\beta + G_{12}\cos2\beta . $$

The new axes are the ellipse's own axes when this vanishes. By (10.9), $G_{11}$, $G_{12}$, $G_{22}$ are proportional to $B$,
$-C$, $A$ (the common factor $1/2(AB - C^2)$ does not matter), so the condition is $\tfrac12(A - B)\sin2\beta - C\cos2\beta = 0$:

$$
\tan 2\beta = \frac{2C}{A - B} = \frac{3\mu\lambda}{1 + 3\mu - \mu\lambda^2}. \tag{10.10}
$$
% anchor 10:tilt

**Which of the two solutions.** (10.10) has two solutions 90° apart, the two axes. The inertia in the direction
$\mathbf n_\beta$ is
$I_\beta = \mathbf n_\beta^{\mathsf T}M_0\,\mathbf n_\beta = \tfrac{A + B}{2} + \tfrac{A - B}{2}\cos2\beta + C\sin2\beta$,
largest where $(\cos2\beta, \sin2\beta)$ points along $(\tfrac{A - B}{2}, C)$. Since $C > 0$, $\sin2\beta > 0$ there:
the long axis is the solution with $2\beta$ between 0° and 180°.

*Equal rods*: $\tan2\beta = 1$, $\beta = 22.5^\circ$, the lean of chapter 7. *A short lower rod* ($\lambda = \tfrac14$) holds
little of the inertia and the eye lies almost flat, at 3° to 7° over the range $\tfrac14 \le \mu \le 4$. *A long one*
($\lambda = 4$) holds most of it; a push on the lower rod is the cheap direction, and the eye stands at 63° to 68°
(denominator negative, $2\beta$ past 90°). The shear $C/B$ is one factor of the split of chapter 7 and only that; the tilt
also holds the stretch, which depends on $\mu$.

## 10.7 The streaks for any rods

The argument of chapter 9 holds word for word: for strikes many times the $1 + 2\mu + \mu\lambda$ that gravity can hold
as height energy, the table is a fair stand-in, the elbow folds through when $K > L^2/2I_f$ (9.8), and the streaks stand at $\pm\chi_s$
from the spin axis (9.12). With (10.4), $I_s = \tfrac13(1 + 3\mu + \mu\lambda^2) + \mu\lambda$ and
$I_f = \tfrac13(1 + 3\mu + \mu\lambda^2) - \mu\lambda$. Multiply both by 3; with $3(A + B) = 1 + 3\mu + \mu\lambda^2$,

$$
\cos^2\chi_s = \frac{I_f}{I_s} = \frac{3(A + B) - 3\mu\lambda}{3(A + B) + 3\mu\lambda}
= \frac{1 + 3\mu + \mu\lambda^2 - 3\mu\lambda}{1 + 3\mu + \mu\lambda^2 + 3\mu\lambda}. \tag{10.11}
$$
% anchor 10:chis

**The streaks never reach 90°.** The numerator is $1 + \mu(\lambda^2 - 3\lambda + 3)$. The bracket has the discriminant
$9 - 12 = -3 < 0$, so it has no real root and is positive for every $\lambda$; the numerator is positive. A folded pendulum
never loses all its inertia, and $\chi_s < 90^\circ$.

The table below (Fact: page sec. 9; each entry agrees with (10.11) to 0.05°, Data note 1)
gives $\chi_s$ for five of the nine values of each ratio in the figure "Change the pendulum, keep the question" (appendix B);
the figure also has the four values between them, each a factor $\sqrt2$ from its neighbours.

| $\mu$ \ $\lambda$ | 1/4 | 1/2 | 1 | 2 | 4 |
|---|---|---|---|---|---|
| 1/4 | 26.0° | 35.8° | 47.6° | 57.2° | 55.9° |
| 1/2 | 30.5° | 41.8° | 54.7° | 63.4° | 58.5° |
| 1 | 33.9° | 46.2° | 60.0° | 67.8° | 60.0° |
| 2 | 36.1° | 49.1° | 63.4° | 70.5° | 60.8° |
| 4 | 37.4° | 50.8° | 65.5° | 72.1° | 61.2° |

Two pendulums of different shape, $(\mu, \lambda) = (1, 1)$ and $(1, 4)$, both have their streaks at exactly 60°: by
(10.11), $(5 - 3)/(5 + 3) = \tfrac14$ and $(20 - 12)/(20 + 12) = \tfrac14$, so $I_s = 4I_f$ for both.

## 10.8 Where the streaks open widest

**Reduce to one ratio.** With $I_{s,f} = A + B \pm 2C$, (10.11) is $\cos^2\chi_s = (1 - \text{tie ratio})/(1 + \text{tie ratio})$,
where the **tie ratio** is
$$ \frac{2C}{A + B} = \frac{3\mu\lambda}{1 + 3\mu + \mu\lambda^2}, $$
the tie measured against the two rods' own inertias. $\cos^2\chi_s$ falls as the tie ratio grows, so $\chi_s$ is largest
where the tie ratio is.

**Differentiate in $\lambda$ at fixed $\mu$** (quotient rule):

$$
\frac{d}{d\lambda}\,\frac{2C}{A + B} = \frac{3\mu(1 + 3\mu + \mu\lambda^2) - 3\mu\lambda\cdot2\mu\lambda}{(1 + 3\mu + \mu\lambda^2)^2}
= \frac{3\mu\,(1 + 3\mu - \mu\lambda^2)}{(1 + 3\mu + \mu\lambda^2)^2}.
$$

The sign is the sign of $1 + 3\mu - \mu\lambda^2$: positive for small $\lambda$, negative for large. So the tie ratio, and with it
$\chi_s$, has one maximum, where $\mu\lambda^2 = 1 + 3\mu$:

$$
\lambda_{\max} = \sqrt{3 + 1/\mu}, \qquad \cos^2\chi_{s} = \frac{2\lambda_{\max} - 3}{2\lambda_{\max} + 3}\ \text{there}. \tag{10.12}
$$
% anchor 10:lmax

(The second form: at the maximum $1 + 3\mu + \mu\lambda^2 = 2\mu\lambda^2$, so the tie ratio is $3/(2\lambda)$; put it into
$(1 - \text{tie ratio})/(1 + \text{tie ratio})$.)
$\lambda_{\max}$ is 2 for equal masses, which gives $\cos^2\chi_s = \tfrac17$ and 67.79°, the 67.8° in the middle row of the
table; 2.65 for a light lower rod ($\mu = \tfrac14$); 1.80 for a heavy one ($\mu = 4$).

*Observation (algebra, Data note 1).* The condition $1 + 3\mu = \mu\lambda^2$ is $A = B$ by (10.4). Then (10.10) has a
zero denominator and $2\beta = 90^\circ$: where the streaks open widest, the eye stands at exactly 45° on the sheet's axes.

**On either side the streaks close.** A very short or very long lower rod, or a very light one, gives
$3\mu\lambda \ll 1 + 3\mu + \mu\lambda^2$, so the tie ratio $\to 0$, $I_f \to I_s$ and $\chi_s \to 0$: folding then costs almost nothing
beyond spinning, and the two streaks fall onto the spin axis.

**Why it holds, in one sentence.** In the pendulum's own units the equations hold only $\mu$ and $\lambda$ (10.3)–(10.4), so
every feature of the map, its energies (10.6), its tilt (10.10) and its streak angle (10.11), is a function of those two
numbers alone.

### Worked example 10.1 · a short, heavy lower rod

Take $\mu = 2$, $\lambda = \tfrac12$: the lower rod twice as heavy and half as long as the upper.

- By (10.4): $A = \tfrac{1 + 6}{3} = \tfrac73$, $B = \tfrac{2\cdot\frac14}{3} = \tfrac16$, $C = \tfrac{2\cdot\frac12}{2} = \tfrac12$.
- Energies (10.6): $\mu\lambda = 1$, $1 + 2\mu = 5$, and 6.
- Inertias: $I_s = \tfrac73 + \tfrac16 + 1 = \tfrac72$, $I_f = \tfrac73 + \tfrac16 - 1 = \tfrac32$, so
  $\cos^2\chi_s = \tfrac37$ and $\chi_s = 49.1^\circ$.
- *Second route*, by (10.11) directly: $(1 + 6 + 0.5 - 3)/(1 + 6 + 0.5 + 3) = 4.5/10.5 = \tfrac37$. Same number, and the
  table's entry for $(\mu, \lambda) = (2, \tfrac12)$.
- Spin and fold: $1 + u = (A + C)/I_s = \tfrac{17/6}{7/2} = \tfrac{17}{21}$; $I_b = (AB - C^2)/I_s = \tfrac{7/18 - 1/4}{7/2} = \tfrac{5}{126}$.
- Tilt (10.10): $\tan2\beta = 3/6.5$, $\beta = 12.4^\circ$: a short lower rod, so a nearly flat eye.
- For a real pendulum of 1 kg and 1 m above, 2 kg and 0.5 m below, multiply energies by $m_1gl_1 = 9.8\ \mathrm J$: 9.8, 49
  and 58.8 J.

## 10.9 Along one curve: short and heavy to long and light

A seesaw stays balanced when a heavy child sits near the middle and a light one sits far out. Swap a short, heavy lower rod
for a long, light one in the same way, and half of the pendulum does not notice.

The shape station of "Change the pendulum" (appendix B) holds maps along three lines of the $(\mu, \lambda)$ plane:
$\lambda$ alone, $\mu$ alone, and $\mu = \lambda$. A fourth curve, the page's "curve B", has the lower rod grow longer
while it grows lighter by the same factor:

$$
\mu\lambda = 1,\qquad\text{that is}\qquad m_2\,l_2 = m_1\,l_1;\qquad \lambda = \frac1\mu,\quad \tfrac14 \le \mu \le 4 . \tag{10.13}
$$

At $\mu = 4$ the lower rod is a quarter of a metre long and weighs 4 kg, a compact weight on a string. At $\mu = \tfrac14$ it
is 4 m long and weighs a quarter of a kilogram, a long whip. The equal rods sit in the middle, at $\mu = 1$.

**What stays fixed.** Put $\mu\lambda = 1$ into (10.4):

$$
C = \frac{\mu\lambda}{2} = \frac12,\qquad U_2 = \frac{\mu\lambda}{2} = \frac12,\qquad B = \frac{\mu\lambda^2}{3} = \frac{1}{3\mu},\qquad
A = \frac{1 + 3\mu}{3},\qquad U_1 = \frac{1 + 2\mu}{2}. \tag{10.14}
$$
% anchor 10:curve

The product $m_2l_2$ sets two things: how hard gravity twists the lower rod ($U_2$) and how hard the rods pull on each other
through the elbow ($C$). Both stay at their equal-rod values along the whole curve. The lower rod's own sluggishness
$B = m_2l_2^2/3$ falls as the rod gets shorter, because a short rod is quick to turn even when it is heavy; and the upper rod
carries the lower rod's mass at its tip, so $A$ and $U_1$ grow with $\mu$. The top energy $2(U_1 + U_2) = 2 + 2\mu$ by
(10.6) runs from 24.5 J at $\mu = \tfrac14$ through 39.2 J to 98 J at $\mu = 4$ (for $m_1 = 1$ kg, $l_1 = 1$ m). The shear
$C/B = 3/(2\lambda) = \tfrac32\mu$ by (10.8) grows sixteenfold along the curve, from 0.375 to 6.

**The two rhythms.** A pendulum struck gently swings in a mix of two normal modes, whose frequencies solve
$(AB - C^2)\,\omega^4 - (AU_2 + BU_1)\,\omega^2 + U_1U_2 = 0$ ({3:modes}; Tong, *Classical Dynamics*, §2.6, eqs.
(2.113)–(2.122), and §2.6.1 for the point-mass double pendulum). On the curve, by (10.14):
$AB - C^2 = \tfrac{1 + 3\mu}{9\mu} - \tfrac14 = \tfrac{3\mu + 4}{36\mu}$,
$AU_2 + BU_1 = \tfrac{1 + 3\mu}{6} + \tfrac{1 + 2\mu}{6\mu} = \tfrac{3\mu^2 + 3\mu + 1}{6\mu}$, and $U_1U_2 = \tfrac{1 + 2\mu}{4}$:

$$
\frac{3\mu + 4}{36\,\mu}\,\omega^4 - \frac{3\mu^2 + 3\mu + 1}{6\,\mu}\,\omega^2 + \frac{1 + 2\mu}{4} = 0\qquad (\omega\ \text{in}\ 1/t_0). \tag{10.15}
$$

At $\mu = 1$ its roots are $\omega = 0.856$ and $2.295$, the two rhythms of the equal rods. At $\mu = \tfrac14$ they are 0.580
and 1.453, a ratio of 2.50; at $\mu = 4$ they are 0.960 and 4.685, a ratio of 4.88 (Data note 1). The short, heavy lower
rod rattles almost five times as fast as the whole pendulum sways; the long, light one at only two and a half times.

**What the maps show** (Fact: page sec. 53 and the run of Data note 3). There are 48 maps along the curve, with $\mu$
spaced evenly on a logarithmic scale. Each map holds 518 400 strikes (960 × 540) of a pendulum with $m_1 = 1$ kg,
$l_1 = 1$ m and $g = 9.8\ \mathrm{m/s^2}$, so the upper rod, and with it $t_0$ and the units, are the same on every map.
Each strike is watched 31.9 s, which is $100\,t_0$. Its twins have *parted* when their gap of chapter 5 reaches 0.1, the gap
measured in rad and kg·m²/s as for the figure. The strikes are laid out on the spin and fold axes $(X, Y)$ of §10.5, not on
the sheet, in a window $|Y| \le 2\sqrt{2(U_1 + U_2)}$, $|X| \le \tfrac{16}{9}\cdot 2\sqrt{2(U_1 + U_2)}$: its edge on the
$Y$ axis is at four times the top energy, so the window grows with the top energy. The share of strikes whose twins part
falls at every one of the 47 steps: 29.0 % at $\mu = \tfrac14$, 20.4 % next to the equal rods ($\mu = 0.97$), 9.9 % at
$\mu = 4$, about five points less for every doubling of $\mu$ (Figure 10.1). It falls although the top energy rises
fourfold, from 2.5 to 10 in units of $m_1gl_1$.

*Inference (from page sec. 53, untested).* Where the two rhythms are far apart, the fast rattle averages out over one slow sway
and calm motions are easier to keep, so the short, heavy end parts least. A curve that holds the rhythm ratio fixed while
the energy changes would test this; none has been run.

## 10.10 What the units do to a map in fixed units

The right-hand figure of "Change the pendulum, keep the question" (appendix B) keeps the figure's own axes, kg·m²/s, and
its own watch, 6.67 s, and changes the mass, the length or gravity of two equal rods. The shape is then always
$\mu = \lambda = 1$, yet the map changes, for three reasons that belong to how we measure, not to the pendulum
(Fact: page sec. 9; the reasons follow from §10.3):

- A strike of fixed size in kg·m²/s is $p/(m\sqrt{g\,l^3})$ in the pendulum's units, so heavier or longer rods, or stronger
  gravity, make the same point a gentler strike, and the eye grows on the paper.
- A watch of 6.67 s is $6.67\sqrt{g/l}$ in the pendulum's own time, so stronger gravity or shorter rods let the twins part for
  longer. Gravity therefore does two things at once: it enlarges the eye and lengthens the watch.
- The gap between twins adds an angle to a momentum: change the unit of momentum and the same pair of motions gives another
  gap, so the brightness changes too.

## 10.11 Checks

*Units.* (10.3) has $\mathrm{rad}/\mathrm{(unit\ time)}$ on both sides; $m_1\sqrt{g\,l_1^3}$ is
$\mathrm{kg}\cdot\mathrm{m^{1/2}s^{-1}}\cdot\mathrm{m^{3/2}} = \mathrm{kg\,m^2/s}$, an angular momentum; $m_1gl_1$ is in J.

*Equal rods.* $\mu = \lambda = 1$ in (10.4), (10.5), (10.6), (10.7), (10.8), (10.10), (10.11) gives $A, B, C = \tfrac43, \tfrac13, \tfrac12$;
(1.18); 1, 3, 4; $\tfrac{11}{16}$; $\tfrac32$; 22.5°; 60°.

*Limits.* $\lambda \to 0$ or $\mu \to 0$: $\chi_s \to 0$ and the tilt $\to 0$ (the eye lies along $p_1$, the streaks on the spin
axis). $\lambda \to \infty$: $\chi_s \to 0$ again and $2\beta \to 180^\circ$, $\beta \to 90^\circ$ (the eye stands along $p_2$).

*Positivity.* $AB - C^2 = \mu\lambda^2(4 + 3\mu)/36 > 0$ for every shape, as chapter 1 proved in general.

> **Key result.** In units of $m_1$, $l_1$ and $t_0 = \sqrt{l_1/g}$ a pair of uniform rods depends only on $\mu = m_2/m_1$
> and $\lambda = l_2/l_1$ (10.3)–(10.4). The eye's energies are $\mu\lambda$, $1 + 2\mu$, $1 + 2\mu + \mu\lambda$ (10.6); its
> tilt $\tan2\beta = 3\mu\lambda/(1 + 3\mu - \mu\lambda^2)$ comes from diagonalising $G$ (10.10); the shear $3/(2\lambda)$ is
> free of $\mu$ (10.8); the streaks stand at $\cos^2\chi_s = I_f/I_s$ (10.11), widest at $\lambda_{\max} = \sqrt{3 + 1/\mu}$
> (10.12), where the eye stands at 45°. On $\mu\lambda = 1$ the tie and $U_2$ stay fixed (10.14), and the share of parting
> strikes falls from 29.0 % to 9.9 % as the lower rod becomes short and heavy.

### Problems

1. Show that two pendulums with $(\mu, \lambda) = (1, 1)$ and $(1, 4)$ both have $I_s = 4I_f$, and find a third shape on the
   line $\mu = 1$ with $\chi_s = 60^\circ$. *(Answer: $\cos^2\chi_s = \tfrac14$ needs $1 + 3 + \lambda^2 = 5\lambda$, so
   $\lambda^2 - 5\lambda + 4 = 0$: $\lambda = 1$ or 4 and no third.)*
2. Point masses: with $I_1 = I_2 = 0$ and $a_i = l_i$, (1.5) and (1.7) give $A = (m_1 + m_2)l_1^2$, $B = m_2l_2^2$,
   $C = m_2l_1l_2$. Write them in the pendulum's units and find $\cos^2\chi_s$ for $\mu = \lambda = 1$.
   *(Answer: $A = 1 + \mu$, $B = \mu\lambda^2$, $C = \mu\lambda$; $\cos^2\chi_s = (2 + 1 - 2)/(2 + 1 + 2) = \tfrac15$, the 63.43° of
   Problem 9.1.)*
3. For $\mu = 4$, find the length ratio at which the first two energies of (10.6) are equal. *(Answer: $\lambda = 2 + \tfrac14 = 2.25$.)*
4. Check (10.15) at $\mu = 1$ against chapter 3's equal-rod mode equation. *(Answer: $\tfrac{7}{36}\omega^4 - \tfrac76\omega^2 + \tfrac34 = 0$;
   multiply by 36: $7\omega^4 - 42\omega^2 + 27 = 0$, $\omega^2 = 3 \mp \sqrt{9 - 27/7}$, $\omega = 0.856$ and $2.295$.)*

### Data and checks

1. `notes/fig13/readability/chapters/check_09-11.py` (SymPy), tags for this chapter: 10.1 (uniform-rod coefficients), 10.4
   (10.4 itself), 10.2, 10.3 (the scaling of $H$ and of Hamilton's equations), 10.det, 10.5 (10.5), 10.6, 10.7, 10.7b, 10.8,
   10.9 (the off-diagonal element after a turn), 10.9b, 10.10, 10.10b ($m(\beta)$), 10.11, 10.11b (tilt ranges), 10.12,
   10.12b (the discriminant), 10.13 (all 25 table entries), 10.14–10.14d ($dr/d\lambda$, $\lambda_{\max}$, $A = B$ and 45°,
   the values 2, 2.65, 1.80, the 67.79°), 10.15 (energies trade places), Ex10.1, 10.16, 10.16b, 10.17, 10.17r (the curve
   and its roots). All pass on 12 December 2026.
   Check tags named in the text: 10.13 (the 25 table entries), 10.14b ($A = B$ at $\lambda_{\max}$), 10.17r (the roots).
   The script's variable for the tie ratio is still called r; the text now writes it out.
2. The page states that every formula of its section 9 is checked symbolically in `tools/fig13/ratio_study_check.wl`
   (the file exists; not rerun here).
3. Curve maps: Kaggle run `numakoudsie/fig-13-curve-b` (8 December 2026), sweep `canti48` of `tools/fig13/kaggle_sweep.py`:
   `machine()` sets m₁ = l₁ = 1, m₂ = μ, l₂ = λ, g = 9.8; `RUN` sets watch_units = 100 (31.9 s), thr = 0.1, twin = 1e-4,
   px_kick = 960 × 540, kfac = 4; `grid('kick')` lays the strikes on X, Y with R = √(kfac·E_top), |X| ≤ 16R/9, |Y| ≤ R; the
   gap test in `advance()` is the plain sum of squares of the angle and momentum differences. Run card:
   `notes/fig13/collection/films/runcard-curves.md`. Maps: `data/fig13/fractal-time/runs/kaggle/canti48/`;
   `notes/fig13/runs/r2/sweeps-curves-canti48.json`; Figure 53.1 drawn by `tools/fig13/organiser/curve_b.py`; the film
   Figure 10.2, repainted on scale v2 on 12 December 2026 by `tools/fig13/curveb_v2/film.py` (index
   `notes/fig13/runs/r2/sweeps-films-canti48-v2.json`; the first version, on the reversed 5 December scale, is kept under
   `sweeps-films-canti48.json`).

### Sources used

- Dullin, H. R., "Melnikov's method applied to the double pendulum", Z. Phys. B 93, 521 (1994),
  <https://link.springer.com/doi/10.1007/BF01314257>; read in the preprint
  <https://secure.maths.usyd.edu.au/u/dullin/preprints/dopePRELIM.pdf>, §2, eqs. (1)–(7).
- Jiménez López, J. and García-Garrido, V. J., "Chaos and Regularity in the Double Pendulum with Lagrangian Descriptors",
  arXiv:2403.07000, §2, eqs. (9)–(22) (non-dimensional equations); §4 (for a given mass ratio the chaotic fraction is
  largest at equal lengths, point masses). <https://arxiv.org/abs/2403.07000>. Read (§2, §4).
- Tong, D., *Classical Dynamics*, ch. 2, §2.6, eqs. (2.113)–(2.122), and §2.6.1, eqs. (2.130)–(2.132).
  <http://www.damtp.cam.ac.uk/user/tong/dynamics/two.pdf>. Read.
