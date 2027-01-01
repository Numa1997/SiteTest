```
Chapter 08 · Spin and fold: the eye straightened · Part 2
Draws on: page section 7 from (15): (15)–(22), (24), (26)–(28), Example 7.1, the two strikers, the propeller machine
          ((23) and (25) moved to chapter 7, 7:shear); the station "The eye, straightened"; films 10, 11, 12;
          page problem 6 of sec. 13
Fixes: audit sec. 7 (notation a → u, e/w → n_s/n_b, μ → I_b, Λ → ℓ̂, Q → Rot, D → diag; "an orthogonal matrix with
       det +1" for Rot, with its one-line proof); derivation check §2 sec. 7 (15)–(19) (the choice of u that kills the cross
       term, written out); the ★ paragraph of sec. 7 is now the chapter's ★ section 8.4
Provides anchors: 8:spinfold (8.1)–(8.5), 8:XY (8.6), 8:straighten (8.7)–(8.8), 8:decomp (8.9), 8:strikers (8.10)–(8.11)
Notation added: P, the 2 × 2 matrix of the change of angles with columns n_s and n_b (seam repair 12 Dec: it was W,
                but W is the controllability Gramian of chapter 14; plain P is free, 𝒫 the return map is a different letter)
Open: none
Cold read (12 Dec): words fixed: "bend" is the angle Δ, "fold" the motion that changes it, "folded" the pose Δ = π (as
      notation.md §7 and chapters 9–20 use them); p_φ = I_sφ̇, p_Δ = I_bΔ̇ said to hold at the hanging pose only; §8.8
      uniqueness up to swapping or reversing the axes; §8.9 renamed: the stretch is written diag(√(6/7), √(3/2)) and the
      product N_sh = diag(·)S (chapter-local, one of the N of §8.8), the unknown turn is 𝒯N_sh⁻¹ until shown to be Rot(−62.11°);
      the proof that a proper orthogonal 2 × 2 matrix is a turn written out; lower-rod spin and hammer sentences reworded
Notation added (cold read): N_sh, chapter-local, the shear followed by the stretch
```

# 8 Spin and fold: the eye straightened

## 8.1 The picture

Two people dance. You can describe the dance by where each of them stands, or by where the couple's middle is and how far
apart the two are. Nothing about the dance changes; only the description does, and the second is often the simpler one,
because the middle moves smoothly while the distance does its own thing.

If the two pushes are not at right angles, we have simply chosen awkward coordinates. So we describe the pendulum the way we
described the dancers: by how it turns as a whole (**spin**) and how its elbow bends (**fold**).
Three words stay apart in this story: the **bend** is the angle $\Delta$ at the elbow; a **fold** is a motion that changes the
bend; the pendulum is **folded** when $\Delta = \pi$, the lower rod lying back along the upper, and it **folds through** when
$\Delta$ passes $\pi$ (chapter 9).
We choose the two new angles so that, at the hanging pose, their energies do not mix. Then the energy of every strike is a
plain sum of two squares, $K = X^2 + Y^2$, the tilted ellipses of chapter 7 become circles, and the eye stands upright.
At the end we ask whether this changes the pendulum (it does not) and whether some real machine has the upright map as its
own (it does, which we find rather pleasing).

In pictures: the station "The eye, straightened" (panels "The same pendulum, described by other angles", the twelve strikes
of 20 J named two ways, "The same change as three moves", "Straightening renames; it moves no rod"); film 10, "Why the map
is an eye", for the shear, stretch and turn; film 11, "Spin and fold in a real pendulum"; film 12, "The eye, derived step by
step".

## 8.2 Two new angles

Keep the bend $\Delta = \theta_2 - \theta_1$ as one angle. As the other take an angle $\varphi$, a weighted mean of
$\theta_1$ and $\theta_2$ whose weights are still to be fixed. Written the other way round, with a number $u$ to be chosen,

$$ \theta_1 = \varphi + u\,\Delta,\qquad \theta_2 = \varphi + (1 + u)\,\Delta . \tag{8.1} % anchor 8:spinfold
$$

(Subtract: $\theta_2 - \theta_1 = \Delta$, as it must be, whatever $u$.) Differentiate in time:

$$ \dot{\boldsymbol\theta} = \mathbf n_s\,\dot\varphi + \mathbf n_b\,\dot\Delta,\qquad
\mathbf n_s = \begin{pmatrix}1\\1\end{pmatrix},\quad \mathbf n_b = \begin{pmatrix}u\\ 1 + u\end{pmatrix}. $$

The pattern $\mathbf n_s$ turns both rods at the same rate: the pendulum turns as one straight stick, a **spin**. The pattern
$\mathbf n_b$ changes the bend: a **fold** (the subscript b is for bend). Collect the two columns into the matrix $P = (\mathbf n_s\ \ \mathbf n_b)$, so that
$\dot{\boldsymbol\theta} = P\,(\dot\varphi, \dot\Delta)^{\mathsf T}$. Its determinant is
$\det P = 1\cdot(1 + u) - u\cdot1 = 1$ for every $u$, so the change of angles can always be undone.

## 8.3 Choosing $u$: the energies must not mix

At the hanging pose the kinetic energy is $T = \tfrac12\dot{\boldsymbol\theta}^{\mathsf T}M_0\dot{\boldsymbol\theta}$ (1.6).
Put $\dot{\boldsymbol\theta} = \mathbf n_s\dot\varphi + \mathbf n_b\dot\Delta$ in and multiply out; the two cross terms are equal,
$\mathbf n_s^{\mathsf T}M_0\mathbf n_b = \mathbf n_b^{\mathsf T}M_0\mathbf n_s$, because $M_0$ is symmetric:

$$ T = \tfrac12\,(\mathbf n_s^{\mathsf T}M_0\,\mathbf n_s)\,\dot\varphi^2 + (\mathbf n_s^{\mathsf T}M_0\,\mathbf n_b)\,\dot\varphi\,\dot\Delta
+ \tfrac12\,(\mathbf n_b^{\mathsf T}M_0\,\mathbf n_b)\,\dot\Delta^2 . \tag{8.2} $$

We fix $u$ by one demand: at the hanging pose turning and bending should not mix, so the middle term must vanish. Since
$M_0\mathbf n_s = (A + C,\ B + C)^{\mathsf T}$ (add the two columns of $M_0$),

$$ \mathbf n_s^{\mathsf T}M_0\,\mathbf n_b = (A + C)\,u + (B + C)(1 + u) = (A + B + 2C)\,u + (B + C) = 0
\quad\Longrightarrow\quad u = -\frac{B + C}{I_s},\qquad I_s \equiv A + B + 2C . $$

It is one linear equation in $u$, and it always has this one solution because $I_s > 0$. Then $1 + u = (A + C)/I_s$, and
solving (8.1) for $\varphi$, $\varphi = \theta_1 - u\Delta = \theta_1 + \tfrac{B + C}{I_s}(\theta_2 - \theta_1)$:

$$ \varphi = \frac{(A + C)\,\theta_1 + (B + C)\,\theta_2}{I_s} = \frac{11\,\theta_1 + 5\,\theta_2}{16},\qquad
\mathbf n_b = \frac{1}{I_s}\begin{pmatrix}-(B + C)\\ A + C\end{pmatrix} = \begin{pmatrix}-\tfrac{5}{16}\\[2pt] \tfrac{11}{16}\end{pmatrix}, \tag{8.3} $$

with $A + C = \tfrac{11}{6}$, $B + C = \tfrac56$, $I_s = \tfrac{16}{6} = \tfrac83\ \mathrm{kg\,m^2}$ for the equal rods.
$\varphi$ is the direction of the pendulum as a whole, the upper rod counting $11/16$ and the lower $5/16$ because the
upper rod carries more inertia about the pin. In the fold the upper rod turns back by $5/16$ while the lower rod turns
forward by $11/16$: the backward kick of chapter 7, built into the angle.

The demand holds at $\Delta = 0$ only. At another bend $M(\Delta)$ has $C\cos\Delta$ in place of $C$ and the cross term
returns; chapter 9 follows the energy at every bend ({9:Idelta}). For the strike, which happens at $\Delta = 0$, (8.3) is
exact.

## 8.4 The two inertias ★

With the middle term gone, (8.2) keeps two numbers, both inertias. The first is

$$ I_s = \mathbf n_s^{\mathsf T}M_0\,\mathbf n_s = A + B + 2C = \tfrac83\ \mathrm{kg\,m^2}, $$

the moment of inertia of the straight stick about the pin. Check: a uniform stick of mass $2\ \mathrm{kg}$ and length
$2\ \mathrm m$ about its end has $\tfrac13(2)(2)^2 = \tfrac83\ \mathrm{kg\,m^2}$.

The second, the **inertia of the bend**, is $I_b = \mathbf n_b^{\mathsf T}M_0\mathbf n_b
= A u^2 + 2Cu(1 + u) + B(1 + u)^2$. Put in $u = -(B + C)/I_s$ and $1 + u = (A + C)/I_s$:

$$ I_b = \frac{A(B + C)^2 - 2C(B + C)(A + C) + B(A + C)^2}{I_s^2} . $$

Expand the numerator term by term:
$A(B^2 + 2BC + C^2) - 2C(AB + AC + BC + C^2) + B(A^2 + 2AC + C^2)$
$= AB^2 + A^2B + 2ABC - AC^2 - BC^2 - 2C^3$
$= AB(A + B + 2C) - C^2(A + B + 2C) = (AB - C^2)\,I_s$. Therefore

$$ I_b = \frac{AB - C^2}{I_s} = \frac{\det M_0}{I_s} = \frac{7/36}{8/3} = \frac{7}{96}\ \mathrm{kg\,m^2},\qquad
T = \tfrac12\,I_s\,\dot\varphi^2 + \tfrac12\,I_b\,\dot\Delta^2 . \tag{8.4} $$

$I_b$ plays the part of the reduced mass of a two-body problem: the inertia of the relative motion once the common motion is
taken out. A check that needs no expansion: the change of angles has $\det P = 1$, so
$\det(P^{\mathsf T}M_0P) = \det M_0\,(\det P)^2 = \det M_0$, and $P^{\mathsf T}M_0P = \operatorname{diag}(I_s, I_b)$; hence
$I_sI_b = \det M_0$, which is (8.4).

## 8.5 The new momenta

Each new angle has its momentum, defined as in §1.7: $p_\varphi = \partial T/\partial\dot\varphi$ and
$p_\Delta = \partial T/\partial\dot\Delta$. By the chain rule, with $\partial\dot\theta_i/\partial\dot\varphi$ the entries of
$\mathbf n_s$ and $\partial\dot\theta_i/\partial\dot\Delta$ those of $\mathbf n_b$,

$$ p_\varphi = \sum_i \frac{\partial T}{\partial\dot\theta_i}\frac{\partial\dot\theta_i}{\partial\dot\varphi} = p_1 + p_2 = L,\qquad
p_\Delta = \sum_i \frac{\partial T}{\partial\dot\theta_i}\frac{\partial\dot\theta_i}{\partial\dot\Delta}
= \frac{-(B + C)\,p_1 + (A + C)\,p_2}{I_s} = \frac{11\,p_2 - 5\,p_1}{16} . \tag{8.5} $$

The momentum of the spin is $L$, the angular momentum of the whole pendulum about the pin (1.11). In matrix form
$(p_\varphi, p_\Delta)^{\mathsf T} = P^{\mathsf T}\mathbf p$: momenta change with the transpose of the matrix that changes the
angles. At the hanging pose, by (8.4), also $p_\varphi = I_s\dot\varphi$ and $p_\Delta = I_b\dot\Delta$; at other bends
$p_\varphi = L$ still holds, but the two speeds mix again (chapter 9).

## 8.6 The energy as a sum of two squares

Write (8.4) in momenta, $T = p_\varphi^2/2I_s + p_\Delta^2/2I_b$. For a strike, $K = T$ at the hanging pose, so

$$ K = \frac{L^2}{2I_s} + \frac{p_\Delta^2}{2I_b} = X^2 + Y^2,\qquad
X = \frac{L}{\sqrt{2I_s}} = \frac{p_1 + p_2}{\sqrt{2I_s}},\qquad
Y = \frac{p_\Delta}{\sqrt{2I_b}} = \sqrt{\frac{I_b}{2}}\,\dot\Delta . \tag{8.6} % anchor 8:XY
$$

$X^2$ is the **spin energy**, the energy of the pendulum turning as a straight stick with the angular momentum $L$; $Y^2$
is the **fold energy**, the energy of bending the elbow. $X$ and $Y$ are in $\sqrt{\mathrm J}$. Nothing in (8.6) used equal
rods: it holds for any $A$, $B$, $C$.

**The straightening map.** With the numbers of (8.4), $1/\sqrt{2I_s} = \sqrt{3/16} = \sqrt3/4$ and
$1/\sqrt{2I_b} = \sqrt{48/7} = 4\sqrt{21}/7$, so $X$ and $Y$ are a linear map of the strike:

$$ \begin{pmatrix}X\\Y\end{pmatrix} = \mathcal T\begin{pmatrix}p_1\\p_2\end{pmatrix},\qquad
\mathcal T = \begin{pmatrix} \tfrac{\sqrt3}{4} & \tfrac{\sqrt3}{4}\\[3pt] -\tfrac{5\sqrt{21}}{28} & \tfrac{11\sqrt{21}}{28}\end{pmatrix}
= \begin{pmatrix} 0.4330 & 0.4330\\ -0.8183 & 1.8003\end{pmatrix}\ \frac{\sqrt{\mathrm J}}{\mathrm{kg\,m^2/s}} . \tag{8.7} % anchor 8:straighten
$$

(The second row is $\tfrac{4\sqrt{21}}{7}\cdot(-\tfrac{5}{16},\ \tfrac{11}{16})$.) In general
$\mathcal T = \operatorname{diag}\big(1/\sqrt{2I_s},\ 1/\sqrt{2I_b}\big)\,P^{\mathsf T}$, and (8.6) says
$\mathcal T^{\mathsf T}\mathcal T = G$: the energy's matrix of chapter 7 (7.3). On the $(X, Y)$ axes the energy is the
ordinary squared length, so the tilted ellipses of chapter 7 are circles, and lengths and angles on the paper are the
energy's lengths and angles. The $p_1$ and $p_2$ axes, drawn there, stand at the angle $\eta = 138.6^\circ$ of (7.7).

## 8.7 The map can be undone

A change of angles can always be undone; here $\theta_1 = \varphi - \tfrac{5}{16}\Delta$ and
$\theta_2 = \varphi + \tfrac{11}{16}\Delta$, and $\det P = 1$. So the change of momenta $P^{\mathsf T}$ can be undone too, and it
keeps areas on the sheet. $\mathcal T$ adds only the two scale factors:

$$ \det\mathcal T = \frac{\det P}{2\sqrt{I_s\,I_b}} = \frac{1}{2\sqrt{AB - C^2}} = \frac{1}{2\sqrt{7/36}} = \frac{3}{\sqrt7} = 1.134,\qquad
\mathcal T^{-1} = \begin{pmatrix} \tfrac{11\sqrt3}{12} & -\tfrac{\sqrt{21}}{12}\\[3pt] \tfrac{5\sqrt3}{12} & \tfrac{\sqrt{21}}{12}\end{pmatrix}
= \begin{pmatrix} 1.5877 & -0.3819\\ 0.7217 & 0.3819\end{pmatrix} . \tag{8.8} $$

($\mathcal T^{-1}$ by the 2 × 2 rule of §1.8: swap the diagonal, change the signs off it, divide by $\det\mathcal T$.)
$AB - C^2 = \det M_0 > 0$ for every real pendulum (§1.8), so for any rods every strike has exactly one spin-and-fold name,
and every name exactly one strike.

## 8.8 Why this map and no other

Any matrix $N$ with $N^{\mathsf T}N = G$ turns the energy into a sum of two squares, $|N\mathbf p|^2 = \mathbf p^{\mathsf T}G\mathbf p$,
and so turns the ellipses into circles. If $\mathcal T$ is one such matrix, $\mathrm{Rot}(\alpha)\,\mathcal T$ is another for every
turn, since $\mathrm{Rot}(\alpha)^{\mathsf T}\mathrm{Rot}(\alpha) = \mathbb 1$. The mathematics leaves one angle free; physics fixes it.

- The axis $Y = 0$ holds the strikes with $p_\Delta = 0$, which by (8.4) means $\dot\Delta = 0$: they turn the pendulum without
  bending it at all, a **pure spin**. A pure spin has $\dot{\boldsymbol\theta} \propto \mathbf n_s$, so
  $\mathbf p = M_0\dot{\boldsymbol\theta} \propto M_0\mathbf n_s = (A + C,\ B + C) \propto (11,\ 5)$: on the sheet, 24.4° above
  the $p_1$ axis ($\tan^{-1}(5/11)$).
- The axis $X = 0$ holds the strikes with $L = 0$, which give the pendulum no angular momentum about the pin, a **pure
  fold**: on the sheet along $(-1,\ 1)$, at 135°.

On the paper these two directions are $135^\circ - 24.4^\circ = 110.6^\circ$ apart; by energy they are at right angles:
$G(-1, 1)^{\mathsf T} = (-\tfrac{15}{7},\ \tfrac{33}{7})^{\mathsf T}$ and $(11, 5)\cdot(-\tfrac{15}{7}, \tfrac{33}{7}) = \tfrac{-165 + 165}{7} = 0$.
Any turned $\mathrm{Rot}(\alpha)\mathcal T$ would mix the two, and its axes would no longer be motions one can see. Among all the
straightening maps, $\mathcal T$ is, up to swapping its two axes or reversing their sense, the one whose axes are motions of
the real pendulum. (A mirror $O$ also keeps $O^{\mathsf T}O = \mathbb 1$, so $O\mathcal T$ straightens too; the mirrors and the turns by
90° and 180° are exactly the changes that keep the two axes and only swap or reverse them. We keep spin across and fold
up, each positive in the sense of $L$ and $p_\Delta$.)

## 8.9 Shear, stretch and turn

The same $\mathcal T$ can be built from three simple moves, which is one way to animate it and no more. Chapter 7, (7.8), wrote
$K = \tfrac67(p_1 - \tfrac32p_2)^2 + \tfrac32p_2^2$: the shear
$S = \bigl(\begin{smallmatrix}1 & -3/2\\ 0 & 1\end{smallmatrix}\bigr)$ followed by the stretch
$\operatorname{diag}(\sqrt{6/7},\ \sqrt{3/2})$ (the matrix with these two numbers on its diagonal and zeros off it) already
makes $K$ a sum of squares. Call the product of the two moves
$N_{\rm sh} = \operatorname{diag}(\sqrt{6/7},\ \sqrt{3/2})\,S$; then $N_{\rm sh}^{\mathsf T}N_{\rm sh} = G$, so $N_{\rm sh}$ is one of the
matrices $N$ of §8.8. Write $\mathcal T = (\mathcal T N_{\rm sh}^{-1})\,N_{\rm sh}$. What is left to show is that the factor
$\mathcal T N_{\rm sh}^{-1}$ is a turn.

**$\mathcal T N_{\rm sh}^{-1}$ is a turn.** It is orthogonal:
$(\mathcal T N_{\rm sh}^{-1})^{\mathsf T}(\mathcal T N_{\rm sh}^{-1}) = N_{\rm sh}^{-\mathsf T}\,\mathcal T^{\mathsf T}\mathcal T\,N_{\rm sh}^{-1}
= N_{\rm sh}^{-\mathsf T}\,G\,N_{\rm sh}^{-1} = \mathbb 1$, because $G = N_{\rm sh}^{\mathsf T}N_{\rm sh}$. And its determinant is $+1$:
$\det\mathcal T/(\det\operatorname{diag}(\sqrt{6/7}, \sqrt{3/2})\cdot\det S) = (3/\sqrt7)/(\sqrt{9/7}\cdot1) = 1$.
A 2 × 2 matrix with these two properties is a turn: its columns have length 1 and are at right angles, so the first is
$(\cos\alpha,\ \sin\alpha)$ for some angle $\alpha$ and the second is $\pm(-\sin\alpha,\ \cos\alpha)$; the determinant is then
$\pm1$, and $+1$ picks the upper sign, which is $\mathrm{Rot}(\alpha)$ of §7.4. [ChaosBook, §6.1, calls such a matrix proper
orthogonal.] Multiplying out,

$$ \mathcal T = \mathrm{Rot}(-62.11^\circ)\;\operatorname{diag}\big(\sqrt{6/7},\ \sqrt{3/2}\big)\;S,\qquad
\mathrm{Rot}(-62.11^\circ) = \begin{pmatrix} \tfrac{\sqrt{14}}{8} & \tfrac{5\sqrt2}{8}\\[3pt] -\tfrac{5\sqrt2}{8} & \tfrac{\sqrt{14}}{8}\end{pmatrix}, \tag{8.9} % anchor 8:decomp
$$

with $\cos62.11^\circ = \sqrt{14}/8 = 0.4677$. Read in order: the shear takes out the drag of the lower rod, so the
horizontal axis measures the upper rod's own speed (§7.6); the stretch gives the two squares equal weight, so the ellipses
become circles; the turn puts the spin direction on the horizontal axis.

## 8.10 Worked example: the iris strike named both ways

Take the strike $(p_1, p_2) = (3.03,\ 4.03)\ \mathrm{kg\,m^2/s}$ of §1.11: $K = 32.15\ \mathrm J$, in the iris (chapter 6),
with $\dot{\boldsymbol\theta} = (-5.17,\ 19.84)\ \mathrm{rad/s}$, the elbow moving back at 5.17 m/s while the tip moves forward
at $-5.17 + 19.84 = 14.67\ \mathrm{m/s}$.

- New momenta, (8.5): $L = 3.03 + 4.03 = 7.06\ \mathrm{kg\,m^2/s}$ and
  $p_\Delta = (11\times4.03 - 5\times3.03)/16 = (44.33 - 15.15)/16 = 1.824\ \mathrm{kg\,m^2/s}$.
- Energies, (8.6): spin $X^2 = L^2/2I_s = 7.06^2/(16/3) = 9.35\ \mathrm J$, fold
  $Y^2 = p_\Delta^2/2I_b = 1.824^2/(7/48) = 22.81\ \mathrm J$; together 32.15 J, as they must be.
- With (8.7) directly: $X = 0.4330\times7.06 = 3.057$ and $Y = -0.8183\times3.03 + 1.8003\times4.03 = 4.776\ \sqrt{\mathrm J}$;
  $X^2 + Y^2 = 9.35 + 22.81$. Same numbers.

The same pendulum, struck the same way, is "3.03 and 4.03 of twist" in one description and "9.35 J of spin and 22.81 J of
fold" in the other. Its direction on the straightened map, $\tan^{-1}(4.776/3.057) = 57.4^\circ$ from pure spin, is the angle
chapter 9 needs.

## 8.11 Straightening renames; it moves no rod

Every point of the straightened map is the same strike as before, on the same pendulum, followed by the same equations
(1.15) with the same gravity, and it keeps its glow; only its name changes. There is even a machine whose own controls give
these names: a striking machine with two strikers.

**The first striker: a hammer that gives a pure spin.** A sideways blow of impulse $\hat J$ on the lower rod, at the distance
$r$ below the elbow, gives $\mathbf p = (\hat J\,l_1,\ \hat J\,r)$ (1.16). It is a pure spin when this points along
$M_0\mathbf n_s = (A + C,\ B + C)$:

$$ \frac{r}{l_1} = \frac{B + C}{A + C} = \frac{5}{11}\ \Rightarrow\ r = 0.455\ \mathrm m\ \ \Big(l_1 + r = \tfrac{16}{11}\ \mathrm m = 1.45\ \mathrm m\ \text{below the pin}\Big),\qquad
X = \frac{\hat J(l_1 + r)}{\sqrt{2I_s}} = \frac{4\sqrt3}{11}\,\hat J\,l_1 = 0.630\,\hat J\,l_1,\quad Y = 0 . \tag{8.10} % anchor 8:strikers
$$

Check: $M_0^{-1}(1, \tfrac5{11})^{\mathsf T} = \tfrac{36}{7}(\tfrac13 - \tfrac{5}{22},\ \tfrac{20}{33} - \tfrac12) = \tfrac{36}{7}(\tfrac{7}{66},\ \tfrac{7}{66})$:
both rods start at the same rate, a straight stick. Struck there, the pendulum swings off as one stick, and the strength of
the blow reads $X$ directly.

**The second striker: a motor at the elbow.** It twists the lower rod one way and the upper rod the other with equal and
opposite couples. A couple of angular impulse $\hat\ell$ (in N·m·s) on the lower rod adds $\hat\ell$ to $p_2$; its reaction on the
upper rod adds $-\hat\ell$ to $p_1$ (1.16, as in chapter 1, problem 2): $\mathbf p = (-\hat\ell,\ \hat\ell)$. Then $L = 0$, and by
(8.5) $p_\Delta = [(B + C) + (A + C)]\,\hat\ell/I_s = \hat\ell$:

$$ X = 0,\qquad Y = \frac{\hat\ell}{\sqrt{2I_b}} = \frac{4\sqrt{21}}{7}\,\hat\ell = 2.62\,\hat\ell . \tag{8.11} $$

This holds for every double pendulum, whatever its rods: the motor's two couples cancel about the pin, so it cannot change
$L$. The machine's two dials read $X$ and $Y$ up to fixed factors, and its map, drawn on its own dials, is upright with
circles of equal energy. It is the same pendulum with different strikers. Two blows reach any strike (§1.11), and these two
reach any $(X, Y)$.

**The other way to an upright map: remove the tie.** Hang the lower rod from the elbow by its middle, like a propeller. Its
centre is then at the elbow, $a_2 = 0$, so by (1.5) and (1.7) $C = m_2l_1a_2 = 0$ and $U_2 = gm_2a_2 = 0$, and about its middle
$B = m_2l_2^2/12$. Its strike energy is

$$ K = \frac{p_1^2}{2A} + \frac{p_2^2}{2B}\qquad(C = 0), \tag{8.12} $$

with upright ellipses and nothing to straighten. But with $C = 0$ and $U_2 = 0$ the equations (1.15) fall apart (§1.10, "No
tie, no coupling"): $\dot p_2 = 0$, the lower rod keeps for ever the spin the strike gave it, and $\dot\theta_1 = p_1/A$,
$\dot p_1 = -U_1\sin\theta_1$, a plain pendulum. Each is a motion of one angle with its own kept energy; with two kept quantities
for two angles the motion lies on tori ({4:tori}) and cannot be chaotic. Its map is upright and dark everywhere. Our pendulum's
map leans because its rods are tied, and the same tie is what allows it to be chaotic. That is a different machine; the
straightening of this chapter is not.

## 8.12 Checks

*Units.* $L/\sqrt{2I_s}$: $(\mathrm{kg\,m^2/s})/\sqrt{\mathrm{kg\,m^2}} = \sqrt{\mathrm{kg\,m^2}}/\mathrm s = \sqrt{\mathrm J}$. $Y = \sqrt{I_b/2}\,\dot\Delta$:
$\sqrt{\mathrm{kg\,m^2}}/\mathrm s$, the same.

*Energy two ways.* §8.10.

*The determinant two ways.* $\det\mathcal T$ from (8.7): $\tfrac{\sqrt3}{4}\cdot\tfrac{11\sqrt{21}}{28} + \tfrac{\sqrt3}{4}\cdot\tfrac{5\sqrt{21}}{28}
= \tfrac{16\sqrt{63}}{112} = \tfrac{3\sqrt7}{7} = \tfrac{3}{\sqrt7}$, as (8.8).

*No tie.* $C = 0$: $u = -B/(A + B)$, $I_b = AB/(A + B)$, the reduced inertia of two independent turners; $\cos\eta = 0$.

> **Key result.** Describe the pendulum by the spin $\varphi = [(A + C)\theta_1 + (B + C)\theta_2]/I_s$ and the bend $\Delta$,
> (8.1)–(8.3), with $u$ chosen so that turning and bending do not mix at the hanging pose. The inertias are
> $I_s = A + B + 2C = 8/3$ and $I_b = \det M_0/I_s = 7/96\ \mathrm{kg\,m^2}$, (8.4); the momenta $L = p_1 + p_2$ and
> $p_\Delta = (11p_2 - 5p_1)/16$, (8.5). Then $K = X^2 + Y^2$, (8.6), and the straightening $\mathcal T$, (8.7), turns the eye's
> ellipses into circles. It can be undone ($\det\mathcal T = 3/\sqrt7$, (8.8)) and is chosen because its axes are a pure spin and
> a pure fold; it is a shear, a stretch and a turn by $-62.11^\circ$, (8.9). A hammer on the lower rod, $16/11\ \mathrm m = 1.45\ \mathrm m$ below the
> pin ($5/11$ of the lower rod below the elbow), and a motor at the elbow strike along the two axes, (8.10)–(8.11).

### Problems

1. A blow on the upper rod at any distance $r < l_1$ below the pin gives $(\hat Jr,\ 0)$ (1.16). Use (8.7) to show that,
   whatever $r$, this strike lies $62.1^\circ$ from a pure spin. With (8.9), explain why this angle is the angle of the turn.
   (Answer: $\mathcal T(1, 0) = (0.4330, -0.8183)$, at $\tan^{-1}(0.8183/0.4330) = 62.11^\circ$ below the $X$ axis; the shear
   and the stretch leave the $p_1$ axis horizontal, so only the turn moves it.)
2. Show that a pure fold, $L = 0$, starts the two rods turning in opposite senses at speeds in the ratio $5 : 11$. (Answer:
   $\dot{\boldsymbol\theta} = \mathbf n_b\dot\Delta = (-\tfrac{5}{16}, \tfrac{11}{16})\dot\Delta$.)
3. For two equal point masses on massless rods ($A = 2ml^2$, $B = C = ml^2$), find $u$, $I_s$, $I_b$ and where the hammer of
   (8.10) must strike. (Answer: $u = -\tfrac25$, $I_s = 5ml^2$, $I_b = \tfrac15ml^2$, $r/l = \tfrac23$: on the lower rod, two thirds
   of the way from the elbow to the mass.)
4. Check $\mathcal T^{\mathsf T}\mathcal T = G$ entry by entry with (8.7) and (7.3). (Answer: $\tfrac3{16} + \tfrac{75}{112} = \tfrac67$;
   $\tfrac3{16} - \tfrac{165}{112} = -\tfrac97$; $\tfrac3{16} + \tfrac{363}{112} = \tfrac{24}{7}$.)

### Data and checks

1. *Figures.* The station "The eye, straightened" draws the change of angles, the twelve strikes of 20 J (a tilted squashed
   ring as struck, a round ring named by spin and fold), the three moves of (8.9) applied to the whole plane, and the two
   strikers and the propeller; its maps are the glow and long-watch maps redrawn by `tools/fig13/spin_fold.py` with no
   pendulum run again (page, station note). The station's own captions write $\mu$ or $\mu_f$ for $I_b$ and $I$ for $I_s$;
   appendix B brings them to this notation.
2. *Algebra.* Every equation and problem here is checked in `check_part2.py`; the page's (15)–(28) were also checked by the
   derivation-check thread (`../check_derivations.py`, tags (16-17) to (28)).

### Sources used

- D. Tong, *Classical Dynamics*, §2.6 (a change of coordinates that diagonalises the kinetic energy; normal coordinates),
  <https://www.damtp.cam.ac.uk/user/tong/dynamics/clas.pdf>. Read by the derivation-check thread.
- P. Cvitanović et al., *ChaosBook.org*, chapter 6, §6.1 (before eq. (6.2), the definition of a proper orthogonal matrix:
  $R^{\mathsf T}R = 1$, $\det R = +1$; the 2 × 2 proof in §8.9 is our own),
  <https://chaosbook.org/chapters/Lyapunov.pdf>. Read in this thread; re-read in the cold read, 12 December 2026.
- The idea of the spin and fold angles is the centre-of-mass and relative coordinates of a two-body problem; the derivation
  check points to Tong §2.5 for that idea (located by that thread, not read in this one).
