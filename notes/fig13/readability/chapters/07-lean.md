```
Chapter 07 · Why the eye leans · Part 2
Draws on: page section 7 up to (14), and (23), (25) of the same section (the shear, which measures the tie); the station
          "The eye, straightened", panel "The tie"; page problem 5 of sec. 13
Fixes: audit sec. 7 (split at (15); notation λ± → G±, α → η); derivation check §2 sec. 7 (12)–(14) (eigenvalues worked
       out, which axis is long); derivation check §0 item 1 (the eigenvalues are G± of this chapter, so no "section 6"
       pointer can survive); notation.md §3 (no gravity argument needed: the speeds after a strike are M₀⁻¹p exactly)
Provides anchors: 7:backward (7.1)–(7.2), 7:G (7.3)–(7.6), 7:eta (7.7), 7:shear (7.8)
Notation added: none (uses G, G±, β, η, S of notation.md; the shifted inertia A − C²/B is written out, it gets no letter)
Open: [seam repair, 12 Dec: (7.2) now quotes {2:sides} instead of deriving it again] (7.2) is the line of {2:sides}; this chapter cites it and adds the backward kick that explains it (overlap noted in
      the part's report)
Cold read (12 Dec): §7.5 "paper" and "more than half opposed" replaced; the two energies of (7.8) pictured exactly
      (A − C²/B is the upper rod's inertia with the lower rod free); new §7.7 worked example (the strike (3.03, 4.03):
      speeds and energy two ways), Checks now §7.8; the ChaosBook §6.1 citation kept (verified) beside the proof in ch. 8
```

# 7 Why the eye leans

## 7.1 The picture

Carry a child on your shoulders and let someone give the child a shove in the back. The child goes forward, but its legs,
pressed against your chest, push you backwards. Two bodies joined at one point cannot be pushed one at a time.

The two rods of the pendulum are joined at the elbow in the same way, and this joint is why the eye of chapter 6 leans. The
energy costs of chapter 6 did not tell us that. We now find the lean in the machine (the tie $C$), measure it (22.5°, an axis
ratio of 3.49), and state it in its sharpest form: measured by energy, the two pushes $p_1$ and $p_2$ are not at right angles
but at 138.6°.

In pictures: the station "The eye, straightened", panel "The tie" (three strikes, their rods' speeds and the elbow's and
tip's sideways speeds); film 11, "Spin and fold in a real pendulum".

## 7.2 The model: the instant after the strike

Everything in this chapter happens in the instant just after the strike, while the pendulum still hangs straight down,
$\theta_1 = \theta_2 = 0$. There $\Delta = 0$, $\cos\Delta = 1$, and the mass matrix is the fixed matrix
$M_0 = \bigl(\begin{smallmatrix}A & C\\ C & B\end{smallmatrix}\bigr)$ of (1.6). The angular speeds just after a strike
$\mathbf p$ are, by (1.12),

$$ \dot{\boldsymbol\theta} = M_0^{-1}\mathbf p = \frac{1}{AB - C^2}\begin{pmatrix} B & -C\\ -C & A\end{pmatrix}\mathbf p . $$

Gravity does not enter: (1.16) showed that during a blow of vanishing duration the bounded torques, gravity's among them,
change the momenta by nothing, and (1.12) involves only the inertias. So what follows holds for the hanging pendulum
exactly, and for a pendulum with gravity switched off alike. For the equal rods $A = \tfrac43$, $B = \tfrac13$,
$C = \tfrac12\ \mathrm{kg\,m^2}$ and $AB - C^2 = \det M_0 = \tfrac{7}{36}\ \mathrm{kg^2m^4}$, so
$M_0^{-1} = \tfrac{36}{7}\bigl(\begin{smallmatrix}1/3 & -1/2\\ -1/2 & 4/3\end{smallmatrix}\bigr)$.

Recall the three inertias (1.5): $A$ is the upper rod turning about the pin with the lower rod's mass carried at its end,
$B$ the lower rod turning about the elbow, and $C = m_2l_1a_2$, **the tie**, which exists only because the lower rod hangs
from the moving end of the upper one. It is the only entry of $M_0$ that mixes the two angles.

## 7.3 The tie: the backward kick

Give the lower rod alone a twist: two equal and opposite sideways blows on it, close together, which turn it without
pushing it as a whole. Such a pair (a couple) does work only when $\theta_2$ changes, so by (1.16) it adds to $p_2$ and
nothing to $p_1$ (chapter 1, problem 2). Take the twist that gives $\mathbf p = (0,\ 1)\ \mathrm{kg\,m^2/s}$. Multiply by
$M_0^{-1}$, which picks out its second column:

$$ \dot{\boldsymbol\theta} = M_0^{-1}\begin{pmatrix}0\\1\end{pmatrix} = \frac{1}{AB - C^2}\begin{pmatrix} -C\\ A\end{pmatrix}
= \frac{36}{7}\begin{pmatrix} -1/2\\ 4/3\end{pmatrix} = \begin{pmatrix} -18/7\\ 48/7\end{pmatrix}
= \begin{pmatrix} -2.57\\ 6.86\end{pmatrix}\ \mathrm{rad/s}. \tag{7.1} % anchor 7:backward
$$

The upper rod, which nothing touched, starts to turn **backwards**. Both rods hang, so a point at distance $r$ below the
pin on the upper rod moves sideways at $r\dot\theta_1$, and a point at distance $r$ below the elbow on the lower rod at
$l_1\dot\theta_1 + r\dot\theta_2$. The elbow moves at $l_1\dot\theta_1 = -2.57\ \mathrm{m/s}$, the tip at
$l_1\dot\theta_1 + l_2\dot\theta_2 = -2.57 + 6.86 = +4.29\ \mathrm{m/s}$: the elbow goes back while the tip goes forward.

Why: the lower rod, turned about a point inside itself, swings its upper end backwards; that end is the elbow, and it drags
the upper rod with it. In (7.1) the minus sign is the $-C$: without the tie there would be no backward kick.

The same happens the other way round. A twist of the upper rod alone, $\mathbf p = (1,\ 0)$, picks out the first column:
$\dot{\boldsymbol\theta} = (B,\ -C)/(AB - C^2) = \tfrac{36}{7}(\tfrac13,\ -\tfrac12) = (\tfrac{12}{7},\ -\tfrac{18}{7})
= (1.71,\ -2.57)\ \mathrm{rad/s}$, and now the lower rod turns backwards.

**Keeping the upper rod still.** To leave the upper rod still at the first instant, both rods must be pushed, in the
proportion that makes the first entry of $M_0^{-1}\mathbf p$ zero. Chapter 2 found that proportion {2:sides}; it is quoted
here, not derived again:

$$ B\,p_1 = C\,p_2,\qquad p_1 = \tfrac32\,p_2\quad(\text{equal rods; the line of {2:sides}, quoted}). \tag{7.2} $$

On this line $\dot\theta_1 = 0$, and it splits the sheet into strikes that start the upper rod forwards and backwards
(chapter 2). What this chapter adds is the reason: (7.1) is why the line is not the $p_2$ axis. The strike $(1.5,\ 1)$ leaves the upper rod still and
sets the lower rod turning alone at

$$ \dot\theta_2 = \frac{A\,p_2 - C\,p_1}{AB - C^2} = \frac{36}{7}\Big(\frac43 - \frac34\Big) = \frac{36}{7}\cdot\frac{7}{12} = 3\ \mathrm{rad/s}. $$

The ratio $C/B = 3/2$ comes back in section 7.6 as the amount of a shear.

## 7.4 The lean, measured

The energy of a strike (1.17) is a quadratic form. Write it with one symmetric matrix:

$$ K = \mathbf p^{\mathsf T}G\,\mathbf p,\qquad G = \tfrac12M_0^{-1} = \frac{1}{2(AB - C^2)}\begin{pmatrix} B & -C\\ -C & A\end{pmatrix}
= \begin{pmatrix} \tfrac67 & -\tfrac97\\[2pt] -\tfrac97 & \tfrac{24}{7}\end{pmatrix}\ \frac{1}{\mathrm{kg\,m^2}} . \tag{7.3} % anchor 7:G
$$

Without the tie, $C = 0$, $G$ would be diagonal, $K = p_1^2/2A + p_2^2/2B$, and the curves of equal energy would be
ellipses with their axes along $p_1$ and $p_2$. The off-diagonal $-C$ tilts them. To find by how much, turn the axes.

**Turning the axes.** Let $\mathbf p = \mathrm{Rot}(\beta)\,\mathbf q$ with the rotation
$\mathrm{Rot}(\beta) = \bigl(\begin{smallmatrix}\cos\beta & -\sin\beta\\ \sin\beta & \cos\beta\end{smallmatrix}\bigr)$.
Then $K = \mathbf q^{\mathsf T}\big(\mathrm{Rot}(\beta)^{\mathsf T}G\,\mathrm{Rot}(\beta)\big)\mathbf q$. Multiply out the
matrix in brackets; its off-diagonal entry is

$$ G_{12}\cos2\beta - \tfrac12\,(G_{11} - G_{22})\sin2\beta , $$

using $2\sin\beta\cos\beta = \sin2\beta$ and $\cos^2\beta - \sin^2\beta = \cos2\beta$. It vanishes, and the turned axes
are the axes of the ellipse, when

$$ \tan2\beta = \frac{2G_{12}}{G_{11} - G_{22}} = \frac{-2C}{B - A} = \frac{2C}{A - B} . \tag{7.4} $$

For the equal rods $2G_{12} = -\tfrac{18}{7}$ and $G_{11} - G_{22} = \tfrac67 - \tfrac{24}{7} = -\tfrac{18}{7}$, so
$\tan2\beta = 1$ and $\beta = 22.5^\circ$ (also $2C/(A - B) = 1/1 = 1$). The equation also allows $\beta + 90^\circ = 112.5^\circ$:
the two answers are the two axes.

**How long each axis is.** Along a turned axis the energy is $K = G_\pm\,r^2$, where $G_\pm$ are the diagonal entries of the
turned matrix, the **principal values** of $G$. They are the roots of $\det(G - x\,\mathbb 1) = 0$, that is
$x^2 - (G_{11} + G_{22})\,x + \det G = 0$. With $G_{11} + G_{22} = \tfrac{30}{7}$ and
$\det G = \tfrac67\cdot\tfrac{24}{7} - \tfrac{81}{49} = \tfrac{63}{49} = \tfrac97$ (equal to $1/(4\det M_0)$, as it must be
for $G = \tfrac12M_0^{-1}$):

$$ G_\pm = \frac12\Big(\frac{30}{7} \pm \sqrt{\frac{900}{49} - \frac{36}{7}}\Big) = \frac{30 \pm \sqrt{648}}{14}
= \frac{15 \pm 9\sqrt2}{7} = 3.961,\ 0.3246\ \ \frac{1}{\mathrm{kg\,m^2}} . \tag{7.5} $$

An ellipse $K = G_\pm r^2$ reaches out to $r = \sqrt{K/G_\pm}$ along each axis, so **the long axis belongs to the smaller
principal value**. Which axis is it? Put the direction $(\cos22.5^\circ, \sin22.5^\circ)$ into $\mathbf p^{\mathsf T}G\mathbf p$:
it gives $0.3246 = G_-$. So the long axis is the one at 22.5° above the $p_1$ axis, and

$$ \beta = 22.5^\circ,\qquad \frac{\text{long axis}}{\text{short axis}} = \sqrt{\frac{G_+}{G_-}} = 3.49 . \tag{7.6} $$

For the pupil's edge, $K = 9.8\ \mathrm J$, the semi-axes are $\sqrt{9.8/0.3246} = 5.49$ and
$\sqrt{9.8/3.961} = 1.57\ \mathrm{kg\,m^2/s}$, the numbers quoted in chapter 6. This is the lean of the eye: along 22.5°
a strike carries the least energy for its size.

## 7.5 The sharper statement: the two pushes are not at right angles

Energy gives every strike a length, $\|\mathbf p\|^2 = K(\mathbf p) = \mathbf p^{\mathsf T}G\,\mathbf p$, and so it also gives
an angle between two strikes, through the product $\langle\mathbf p, \mathbf q\rangle = \mathbf p^{\mathsf T}G\,\mathbf q$
(the cosine of the angle is the product divided by the two lengths, as for ordinary arrows). Measured this way, the unit
twist of the upper rod, $(1,\ 0)$, and the unit twist of the lower rod, $(0,\ 1)$, stand at the angle $\eta$ with

$$ \cos\eta = \frac{G_{12}}{\sqrt{G_{11}\,G_{22}}} = \frac{-C/(2\det M_0)}{\sqrt{AB}/(2\det M_0)} = \frac{-C}{\sqrt{AB}}
= \frac{-1/2}{2/3} = -\frac34\qquad\Rightarrow\qquad \eta = 138.6^\circ . \tag{7.7} % anchor 7:eta
$$

On the drawing of the sheet the two momentum axes are at 90°; by energy they stand at 138.6° ($\cos\eta = -3/4$), closer
to opposite than to square, because each twist drives the other rod backwards, (7.1). That mismatch between the drawing and
the pendulum is the lean. Chapter 8 draws the
sheet on axes where lengths and angles *are* the energy's; there the $p_1$ and $p_2$ axes appear at exactly this
138.6°. Since $AB - C^2 > 0$ (§1.8), $|\cos\eta| < 1$ for every pendulum, and $\eta = 90^\circ$ only when $C = 0$.

## 7.6 The same lean as a shear

There is a second way to remove the cross term, without turning: complete the square in the numerator of (1.17),

$$ B\,p_1^2 - 2C\,p_1p_2 + A\,p_2^2 = B\Big(p_1 - \frac CB\,p_2\Big)^2 + \Big(A - \frac{C^2}{B}\Big)p_2^2 , $$

(expand the square: $Bp_1^2 - 2Cp_1p_2 + (C^2/B)p_2^2$, and the rest is $(A - C^2/B)p_2^2$). Divide by $2(AB - C^2)$ and
use $(A - C^2/B)/(AB - C^2) = 1/B$:

$$ K = \frac{B}{2(AB - C^2)}\Big(p_1 - \frac CB\,p_2\Big)^2 + \frac{p_2^2}{2B} = \frac67\Big(p_1 - \frac32\,p_2\Big)^2 + \frac32\,p_2^2 . \tag{7.8} % anchor 7:shear
$$

The map $(p_1, p_2) \to (p_1 - \tfrac CB p_2,\ p_2)$ is a **shear**, $S = \bigl(\begin{smallmatrix}1 & -C/B\\ 0 & 1\end{smallmatrix}\bigr)$:
it slides each row of the sheet sideways in proportion to its height, and its amount is the ratio $C/B = 3/2$ of (7.2).

**What the sheared coordinate measures.** With $p_1 = A\dot\theta_1 + C\dot\theta_2$ and $p_2 = C\dot\theta_1 + B\dot\theta_2$ at
the hanging pose (1.10),

$$ p_1 - \frac CB\,p_2 = \big(A\dot\theta_1 + C\dot\theta_2\big) - \frac CB\big(C\dot\theta_1 + B\dot\theta_2\big)
= \Big(A - \frac{C^2}{B}\Big)\,\dot\theta_1 = \frac{7}{12}\,\dot\theta_1 . $$

After the shear, the horizontal axis measures the upper rod's own angular speed, with the drag of the lower rod taken out.
So (7.8) splits the strike's energy into two parts that do not mix, and each has a plain picture.

- $\tfrac12(A - C^2/B)\,\dot\theta_1^2$ is the upper rod turning at its speed $\dot\theta_1$ with the inertia $A - C^2/B$. That
  is the inertia the upper rod has when the lower rod is left free, $p_2 = 0$: the lower rod then swings back,
  $\dot\theta_2 = -(C/B)\,\dot\theta_1$, and $p_1 = A\dot\theta_1 + C\dot\theta_2 = (A - C^2/B)\,\dot\theta_1$. For the equal rods
  it is $\tfrac{7}{12}$ instead of $\tfrac43\ \mathrm{kg\,m^2}$: a free lower rod makes the upper rod much easier to turn.
- $p_2^2/2B$ is the energy of the lower rod spinning about a held elbow ($\dot\theta_1 = 0$, so $p_2 = B\dot\theta_2$) with the
  same $p_2$.

Two readings follow at once:

- the cheapest strike with a given $p_2$ makes the first square zero, $p_1 = \tfrac32p_2$, the line (7.2), and costs
  $\tfrac32p_2^2$: this is {2:Kmin} again, now read from the energy;
- with $C = 0$ the shear is the identity and (7.8) is the upright $p_1^2/2A + p_2^2/2B$.

Chapter 8 shows that this shear, followed by a stretch and a turn, straightens the eye completely.

## 7.7 Worked example: the iris strike, by columns and by the shear

Take the strike $\mathbf p = (3.03,\ 4.03)\ \mathrm{kg\,m^2/s}$ of §1.11. It pushes both rods forward, the lower one harder.

*Speeds, first way: the two columns of $M_0^{-1}$.* By (7.1) and its twin for the upper rod, the strike is 3.03 twists of
the upper rod and 4.03 twists of the lower one:
$\dot{\boldsymbol\theta} = 3.03\,(\tfrac{12}{7},\ -\tfrac{18}{7}) + 4.03\,(-\tfrac{18}{7},\ \tfrac{48}{7})
= (5.194 - 10.363,\ -7.791 + 27.634) = (-5.169,\ 19.843)\ \mathrm{rad/s}$.
The upper rod, though pushed forward, starts **backwards**: the lower rod's backward kick, $4.03 \times 2.57$, beats its own
push, $3.03 \times 1.71$. Its elbow moves back at 5.17 m/s while the tip moves forward at $-5.17 + 19.84 = 14.67\ \mathrm{m/s}$.

*Speeds, second way: the shear.* By §7.6, $p_1 - \tfrac32p_2 = \tfrac{7}{12}\dot\theta_1$:
$3.03 - 6.045 = -3.015$, so $\dot\theta_1 = -3.015 \times \tfrac{12}{7} = -5.169\ \mathrm{rad/s}$, the same. The strike lies
on the side of the line (7.2) that starts the upper rod backwards.

*Energy, two ways.* By (1.18), $K = \tfrac67(9.181) - \tfrac{18}{7}(12.211) + \tfrac{24}{7}(16.241) = 7.869 - 31.399 + 55.683 =
32.15\ \mathrm J$. By (7.8), $\tfrac67(3.03 - 6.045)^2 + \tfrac32(4.03)^2 = \tfrac67(9.090) + 24.36$ $= 7.79 + 24.36 = 32.15\ \mathrm J$.
In the second form the two parts have pictures: 7.79 J is the upper rod's own turning, 24.36 J the lower rod's spin about
the elbow.

**Why it holds, in one sentence.** The tie makes each rod's push drive the other backwards, and the shear is the bookkeeping
that takes this drag out, so both routes must give the same speeds and the same energy.

## 7.8 Checks

*Units.* $G$ is in $1/(\mathrm{kg\,m^2})$, so $\mathbf p^{\mathsf T}G\mathbf p$ is in $(\mathrm{kg\,m^2/s})^2/(\mathrm{kg\,m^2}) = \mathrm J$.
$\cos\eta = -C/\sqrt{AB}$ is a ratio of inertias, a pure number.

*Invariants.* $G_+ + G_- = \tfrac{30}{7} = G_{11} + G_{22}$ and $G_+G_- = \tfrac{225 - 162}{49} = \tfrac97 = \det G$; a turn
keeps trace and determinant.

*Two routes to one energy.* §7.7.

*No tie.* $C = 0$: (7.1) gives $\dot\theta_1 = 0$ (no backward kick), (7.4) gives $\beta = 0$, (7.7) gives $\eta = 90^\circ$.

> **Key result.** The eye leans because of the tie $C$: a twist of one rod drives the other backwards, (7.1), so the strike
> energy $K = \mathbf p^{\mathsf T}G\mathbf p$, (7.3), has the cross term $-2C\,p_1p_2$. Its ellipses lean by $\beta$ with
> $\tan2\beta = 2C/(A - B)$, 22.5° for equal rods, with axes in the ratio $\sqrt{G_+/G_-} = 3.49$, (7.4)–(7.6). Measured by
> energy the $p_1$ and $p_2$ axes stand at $\eta = 138.6^\circ$, (7.7). The same lean is a shear by $C/B$, (7.8), whose
> sheared axis is the upper rod's own speed. With $C = 0$ the ellipses would be upright.

### Problems

1. Twist the upper rod alone, $\mathbf p = (1,\ 0)\ \mathrm{kg\,m^2/s}$. Find the angular speeds just after the strike and
   show that the tip starts backwards at 0.86 m/s. (Answer: $(12/7, -18/7)\ \mathrm{rad/s}$; tip
   $l_1\dot\theta_1 + l_2\dot\theta_2 = 1.714 - 2.571 = -0.857\ \mathrm{m/s}$.)
2. For which strikes does the *lower* rod start still? Find the line and its angle on the sheet. (Answer: second entry of
   $M_0^{-1}\mathbf p$ zero, $Ap_2 = Cp_1$, $p_2 = \tfrac38p_1$, 20.6° above the $p_1$ axis.)
3. Show from (7.4) that the lean vanishes only without the tie, and that a heavier lower rod ($m_2 = 3$ kg, other values as
   before) leans more: compute $A$, $B$, $C$ from (1.5) and $\beta$. (Answer: $A = \tfrac13 + 3 = \tfrac{10}{3}$,
   $B = 1$, $C = \tfrac32$; $\tan2\beta = 3/(7/3) = 9/7$, $\beta = 26.1^\circ$.)
4. Verify that the long axis is at 22.5° and not at 112.5° by putting $(\cos112.5^\circ, \sin112.5^\circ)$ into
   $\mathbf p^{\mathsf T}G\mathbf p$. (Answer: 3.961, the larger principal value, so that is the short axis.)

### Data and checks

1. *Figure.* The station "The eye, straightened", panel "The tie", draws the three strikes of (7.1) and (7.2) with the
   sideways speeds; its numbers ($-2.57$, $+4.29$; $+1.71$, $-0.86$; $0.00$, $+3.00$ m/s) agree with (7.1), problem 1 and
   (7.2).
2. *Algebra.* Every equation and problem of this chapter is checked in `check_part2.py` (the speeds and the energy
   terms of the worked example §7.7, added in the cold read, were checked with SymPy and are listed in
   `coldread/fixes-P2.md`); the page's (10)–(14) were also
   checked by the derivation-check thread (`../check_derivations.py`, tags (10)–(14)).

### Sources used

- D. Tong, *Classical Dynamics*, §2.6 (small oscillations: diagonalising a quadratic form by its principal axes, the same
  step as (7.4)–(7.5)), <https://www.damtp.cam.ac.uk/user/tong/dynamics/clas.pdf>. Read by the derivation-check thread.
- P. Cvitanović et al., *ChaosBook.org*, chapter 6, §6.1 (before eq. (6.2): "A matrix R is orthogonal if RᵀR = 1, and
  proper orthogonal if det R = +1"; used for Rot; the two-line proof that such a 2 × 2 matrix is a turn is in §8.9),
  <https://chaosbook.org/chapters/Lyapunov.pdf>. Read in this thread; the sentence re-read in the cold read, 12 Dec 2026.
