```
Chapter 17 · Why calm motions stay calm · Part 5
Draws on: page sections 45, 46, 47, 48, 49 (film 13), section 55 problems 4 and 5
Fixes: sec. 45: height energy zero hanging stated once, not changed silently; X, Y → X̃, Ỹ; R → Rot₀ = Rot(−29.26°), with
       where the angle comes from; S = (M⁻¹/2)^{1/2} → M^{−½}/√2 with the matrix square root explained; the area line
       (area 2π(E − V)√det M derived). Sec. 46: "box-counting test" → nearest-neighbour test, slope 1/D; "a second kept
       quantity" → a KAM torus, not a global integral; φ → χ; run name to the Data note. Sec. 47: Maupertuis' principle
       now has its variation written out (17.4). Sec. 48: J → ξ, K → κ, μ → ϑ, λ → eigenvalue in words, 𝖬 → Φ_ξ; the
       sentence on the twins' gap made precise; "three successive turns" corrected to three places in the minute; the
       "measured directly" turn angles corrected (they are arccos(tr/2) of the three traces, not a separate measurement).
Provides anchors: 17:ellipse (17.2)–(17.3), 17:dome (17.4), 17:ruler (17.6)–(17.9), 17:jacobi (17.12), 17:beat (17.14)
       with ϑ = 78.4°, 17:nn-test (17.5)
Notation added: ℒ_J, the Jacobi functional in (17.11), local to 17.4 (1). Seam repair (12 Dec): the path parameter is t̃
       (was υ, now the aim error of ch. 19), E_k = E − V and T̃ = ½θ′ᵀMθ′ replace W = 2(E − V) and N = θ′ᵀMθ′ (W is the
       Gramian, N the count family), M± replace ι± (ι is chapter 3's mode inertia), Rot(β) replaces O (O is the point of
       chapter 1), d_nn and "the set's size" replace d and ℓ in the nearest-neighbour test, and the tilt cites {7:G}.
       Old list:
       β, the tilt of the momentum ellipse (1); ι±, the eigenvalues of M (free letter) (1); υ, a free parameter along a path, 17.4 only (free letter, notation.md §6).
       ℒ_J clashes with nothing; W is local and is not the Wronskian of 17.6, which is written "the Wronskian" in words.
Open: (1) Arnold §45 and §49 and the primary sources of Hill's equation and KAM were not opened; the statements taken from
      them are marked standard (Inference). (2) Whether a calm twin's slow drift ever brings it to 0.1 is not measured.
      The page's "measured directly" turn angles of sec. 48 are stated in §17.5 as what they are, arccos(tr/2) of
      three traces (Data note 17.5). Cold read (12 Dec): the strobe's branch, θ̇₁ > 0, is now stated (Data note 17.3).
Cold read (12 Dec, P5): §17.5 now says how the twins' gap splits: the twin starts on the same doughnut (angle offset at a
      mirror point), so neither the lag along the path nor the gap across it grows by shear; stored numbers: twin gap at most
      4.7× in the minute, ξ ≤ 1.03 for its start, worst start ≈ 9.7× in 58 s (Data note 17.5a); wild rate from the 1–59 s
      stretch, 1.36 /s against the twins' 1.32 /s; κ(2T)² called a spring "leaving aside a friction-like term"; Key result
      calls the trace test linear and points to KAM; the ruler's unit circle is for momenta (inverse measure); the calm
      strike's own branch (θ̇₁ = −9.35 rad/s) explained against the island on θ₂ = π; KAM's unperturbed motion named (g = 0,
      ε = 0.98); "0.1 per second" written as a rate; page remarks and file names to the Data notes.
```

# 17 Why calm motions stay calm

## 17.1 The picture

A ball rolling in a bowl: the faster it goes, the lower it is. Speed and height trade, and the sum stays.

Chapter 15 found that some strikes do not part for the whole watch, and chapter 16 found these calm strikes strung along
the mirror line. It is not obvious why anything should stay calm in a machine that can throw its rods over the top. So we ask
what holds a calm motion together, and we answer in four steps, each a different picture of the same thing:

1. the **breathing ellipse** of momenta at each pose, which becomes a **fixed dome** once the momenta are straightened;
2. the **strobe**, where a calm motion draws a closed loop, an *island*, and a wild one scatters, the *sea*;
3. the **Jacobi ruler**, a way of measuring lengths on the map of poses for which the pendulum's path is the straightest
   line;
4. the **curvature** of that ruler and a **beat** in it that turns every push aside before it can grow.

Throughout, the energy is that of one strike, $E = 40$ J, and the height energy is zero when both rods hang:

$$ V(\boldsymbol\theta) = U_1(1 - \cos\theta_1) + U_2(1 - \cos\theta_2), \qquad 0 \le V \le 2U_1 + 2U_2 = 39.2\ \mathrm J . $$

So at 40 J every pose is reachable, even both rods straight up, with 0.8 J of motion to spare.

## 17.2 The breathing ellipse and the fixed dome

**The model.** The momenta are $\mathbf p = M(\Delta)\dot{\boldsymbol\theta}$, (1.10), and the energy of motion is

$$ T = \tfrac12\,\dot{\boldsymbol\theta}^{\mathsf T}M\dot{\boldsymbol\theta} = \tfrac12\,\mathbf p^{\mathsf T}M^{-1}\mathbf p = E - V(\boldsymbol\theta). \tag{17.1} $$

(The middle step: $\dot{\boldsymbol\theta} = M^{-1}\mathbf p$, and $M$ is symmetric, so $\dot{\boldsymbol\theta}^{\mathsf T}M\dot{\boldsymbol\theta}
= \mathbf p^{\mathsf T}M^{-1}MM^{-1}\mathbf p = \mathbf p^{\mathsf T}M^{-1}\mathbf p$.)

**Freeze the pose.** Then $V$ is fixed, so $T$ is fixed, and the momenta the pendulum can have there fill the curve

$$ \mathbf p^{\mathsf T}M(\Delta)^{-1}\mathbf p = 2\,(E - V) . \tag{17.2} % anchor 17:ellipse $$

$M^{-1}$ is symmetric with positive eigenvalues, so this is an ellipse in the $(p_1, p_2)$ plane, centred at zero. As the
pendulum moves, two things change it.

*Its size.* Raising the rods raises $V$, takes energy from motion and shrinks the ellipse.

*Its tilt.* Folding the elbow changes $\cos\Delta$, which changes the shape of $M$. The axes of the ellipse are the
eigenvectors of $M^{-1}$, which are those of $M$. $M(\Delta)$ is $M_0$ with the tie $C$
replaced by $C\cos\Delta$, so the diagonalisation of chapter 7 {7:G}, with that one replacement, gives the tilt of the long
axis at any bend (at $\Delta = 0$ it is the $\beta$ of chapter 7; here $\beta$ follows the bend):

$$ \tan 2\beta = \frac{2C\cos\Delta}{A - B} . $$

For the equal rods $2C = 1$ and $A - B = 1$ kg m², so $\tan 2\beta = \cos\Delta$, which lies between −1 and 1. Hence
$|2\beta| \le 45°$ and the ellipse rocks by at most **22.5° either way**: 22.5° with the rods in line, 0° at a right angle,
−22.5° folded back. Both stored strikes reach exactly ±22.5° (Fact: Data note 17.1).

*Its area.* An ellipse $\mathbf p^{\mathsf T}Q\,\mathbf p = c$ with $Q$ symmetric and positive has, in the axes of $Q$,
the form $q_1u^2 + q_2v^2 = c$, with half-axes $\sqrt{c/q_1}$ and $\sqrt{c/q_2}$, so its area is
$\pi\sqrt{c/q_1}\sqrt{c/q_2} = \pi c/\sqrt{\det Q}$. Here $Q = M^{-1}$, $\det Q = 1/\det M$, $c = 2(E - V)$:

$$ \text{area} = 2\pi\,(E - V)\sqrt{\det M},\qquad \det M = \tfrac49 - \tfrac14\cos^2\Delta \in [0.194,\ 0.444]\ \mathrm{kg^2\,m^4}. \tag{17.3} $$

The area is a product of two factors that move independently: the energy of motion $E - V$ and the square root of
$\det M$, which is smallest with the rods in line and largest at a right angle. So the area can *grow* while the rods rise,
if the elbow bends at the same time. Along the calm strike the area swings between 0.75 and 1.38 times its value at the
strike; along the wild strike between 0.026 and 1.37 (Fact: Data note 17.1). The wild strike nearly stops: once its energy
of motion falls to 1.03 J (both rods high), the ellipse is a sliver.

**Straighten the ellipse.** Make the ellipse a circle by a change of variables that depends on the pose. Any symmetric
positive matrix $M$ can be written $M = \mathrm{Rot}(\beta)\,\mathrm{diag}(M_+, M_-)\,\mathrm{Rot}(\beta)^{\mathsf T}$, with $\mathrm{Rot}(\beta)$ the rotation by the tilt
$\beta$ and $M_\pm$ the two eigenvalues of $M$, named like the principal values $G_\pm$ of chapter 7. (For $M(\Delta)$: $M_\pm = \tfrac{A+B}{2} \pm
\sqrt{\big(\tfrac{A-B}{2}\big)^2 + C^2\cos^2\Delta}$, both positive since their product is $\det M > 0$ and their sum $A + B > 0$.) Its **square
root** is the matrix with the same axes and the square roots of the eigenvalues, $M^{1/2} = \mathrm{Rot}(\beta)\,\mathrm{diag}(\sqrt{M_+},
\sqrt{M_-})\,\mathrm{Rot}(\beta)^{\mathsf T}$, and its inverse square root is

$$ M^{-1/2} = \mathrm{Rot}(\beta)\,\mathrm{diag}\big(M_+^{-1/2}, M_-^{-1/2}\big)\,\mathrm{Rot}(\beta)^{\mathsf T},\qquad \text{so that}\quad
   M^{-1/2}M^{-1/2} = \mathrm{Rot}(\beta)\,\mathrm{diag}\big(M_+^{-1}, M_-^{-1}\big)\,\mathrm{Rot}(\beta)^{\mathsf T} = M^{-1}, $$

because $\mathrm{Rot}(\beta)^{\mathsf T}\mathrm{Rot}(\beta) = 1$ in the middle. It is the only symmetric positive matrix whose square is $M^{-1}$. Now set

$$ \begin{pmatrix}\tilde X\\ \tilde Y\end{pmatrix} = \mathrm{Rot}_0\,\frac{M(\Delta)^{-1/2}}{\sqrt2}\,\mathbf p . $$

Then $\tilde X^2 + \tilde Y^2 = \tfrac12\,\mathbf p^{\mathsf T}M^{-1/2}\mathrm{Rot}_0^{\mathsf T}\mathrm{Rot}_0M^{-1/2}\mathbf p
= \tfrac12\,\mathbf p^{\mathsf T}M^{-1}\mathbf p = T$, for *any* rotation $\mathrm{Rot}_0$. The ellipse (17.2) has become the
circle $\tilde X^2 + \tilde Y^2 = E - V$.

**Which turn.** The fixed rotation $\mathrm{Rot}_0$ is chosen so that at the hanging pose, $\Delta = 0$, the new
coordinates are exactly the spin and fold coordinates $(X, Y) = \mathcal T\mathbf p$ of chapter 8 {8:XY}, {8:straighten}.
That asks $\mathrm{Rot}_0\,M_0^{-1/2}/\sqrt2 = \mathcal T$, so

$$ \mathrm{Rot}_0 = \sqrt2\;\mathcal T\,M_0^{1/2}. $$

It is a rotation because $\mathcal T^{\mathsf T}\mathcal T = \tfrac12 M_0^{-1}$ (both give $K = |\mathcal T\mathbf p|^2 =
\tfrac12\mathbf p^{\mathsf T}M_0^{-1}\mathbf p$), so $\mathrm{Rot}_0^{\mathsf T}\mathrm{Rot}_0 = 2\,M_0^{1/2}\cdot\tfrac12M_0^{-1}\cdot
M_0^{1/2} = 1$. With the equal rods' numbers,

$$ \mathrm{Rot}_0 = \begin{pmatrix} 0.8724 & 0.4888\\ -0.4888 & 0.8724\end{pmatrix} = \mathrm{Rot}(-29.26°), $$

a turn by 29.26° clockwise (Fact: the stored matrix, Data note 17.2, where the symbolic check is also recorded).

**The dome.** Add a third axis for the height, $Z = \sqrt V$. Then (17.1) reads

$$ \tilde X^2 + \tilde Y^2 + Z^2 = E , \tag{17.4} % anchor 17:dome $$

and every state at energy $E$ lies on one fixed half-sphere of radius $\sqrt{E} = \sqrt{40\ \mathrm J} = 6.32\ \sqrt{\mathrm J}$,
the **dome**, the same for every motion of that energy. The breathing ellipse was the
dome seen from above at one pose. ($Z \le \sqrt{39.2} = 6.26\ \sqrt{\mathrm J}$, so a small cap at the top is never
reached.)

*Measured.* Divide the dome into 288 patches: 12 bands of equal height times 24 sectors. On a sphere, bands of equal height
have equal area (Archimedes), so the patches are equal. In its first minute the calm strike visits 2.8 % of them (8 of 288);
the wild strike 82.6 % (238) (Fact: Data note 17.1). The calm motion keeps to a thin band. Something holds it there.

## 17.3 Islands and the sea

**The strobe at 40 J.** Flash the strobe of chapter 4 {4:strobe} ($\theta_1 = 0$ passed with $\dot\theta_1 > 0$, the upper rod
swinging through the bottom to the right; recording $(\theta_2, p_2)$) for 600 s
on the two strikes and on 288 further motions started on the leaf (Fact: Data note 17.3). The calm strike, at $\chi =
80.86°$ on the energy ring {9:chis} ($\chi$ is the angle from pure spin, $X = \sqrt E\cos\chi$,
$Y = \sqrt E\sin\chi$), leaves its dots on one closed loop, with the lower rod always within 4.5° of straight up: the loop
sits on the leaf's second mirror line $\theta_2 = \pi$ of chapter 16. The wild strike, at $\chi = 21.09°$, scatters its
dots over an area.

That the calm strike's loop sits on $\theta_2 = \pi$ and not on $\theta_2 = 0$ looks odd at first, because the strike itself
has both rods hanging. The strike is a flash of the *other* branch: by (16.6) it leaves the upper rod swinging with
$\dot\theta_1 = \tfrac{12}{7}(-0.789) - \tfrac{18}{7}(3.110) = -9.35$ rad/s, to the left, so it lies on the wall of
chapter 16 (branch $\dot\theta_1 < 0$, $\theta_2 = 0$). The flashes of this section come when the upper rod passes the
bottom going right, and at those moments the lower rod is up. This fits a motion in which the upper rod rocks once for
every turn of the lower rod, passing the bottom leftwards with the lower rod down and rightwards with it up; the strike's
motion then meets two fixed planes of §16.5, as a symmetric periodic motion must (Inference; the flashes of the other
branch were not stored for this motion).

**How to tell a curve from an area: the nearest-neighbour test.** Lay $N$ dots evenly over a set of dimension $D$, and
measure lengths in units of the set's size. Each dot owns a share $1/N$ of the set, a little patch of width about
$d_{\text{nn}}$ with $d_{\text{nn}}^{\,D} \approx 1/N$. So the typical distance from a dot to its nearest neighbour is

$$ d_{\text{nn}} \approx N^{-1/D},\qquad \log d_{\text{nn}} = -\tfrac1D\log N . \tag{17.5} % anchor 17:nn-test $$

Plot $\log d_{\text{nn}}$ against $\log N$ for the first 25, 50, 100, 200 and all dots: the slope has size $1/D$. A curve ($D = 1$) gives
1; an area ($D = 2$) gives 0.5. The calm strike's dots give **0.94** ($D \approx 1.06$, a curve) and the wild strike's
**0.50** ($D \approx 2$, an area) (Fact: Data note 17.3). This is not box counting (chapter 19 uses box counting
on borders): box counting covers a set with boxes and counts how many are needed, and on an area it gives 2, not 0.5.
The slopes are $1/D$.

**Islands and sea.** Of the 290 motions, 37 are calm and 253 are wild (Fact: Data note 17.3). Calm here means that the
twins' gap grows at a rate below 0.1 per second, less than a factor $e$ every 10 s; the calm ones are also the ones
that draw loops. The calm
ones draw closed loops on the leaf: the **islands**. The wild ones scatter: the **sea**. The calm ones sit on two islands:

- **Island A**, which holds the calm strike: the lower rod turns forward over the top 163 times a minute, 2.716 turns a
  second, while the upper rod rocks within 24° of hanging.
- **Island B**: the lower rod turns backwards, −2.66 turns a second (−159.8 turns in 60 s), and $\dot\theta_2$ is never
  positive in the minute recorded; its upper rod rocks within 46° (Fact: Data note 17.3).

**Why a loop.** Each flash records two numbers, but a motion at fixed energy has three free numbers. If, besides the energy,
some other quantity were exactly kept, the motion would be confined to a two-dimensional surface in the floor, and a bounded
surface on which a flow runs for ever without stopping points is a torus, a doughnut (chapter 4 {4:tori}). The strobe's
plane cuts the doughnut in a closed curve, and the dots fall on that curve.

The double pendulum has no such second quantity on the whole floor: if it had, there would be no sea. What the loop shows
is weaker and local. The motion stays on a surface **as if** a second quantity were kept, a **KAM torus**: the
Kolmogorov–Arnold–Moser theorem says that most doughnuts of an orderly motion survive a small push, while those whose two
rhythms are in a simple ratio break up and leave the sea between them {4:kam} (a standard result, Inference here; Data
note 17.3). The orderly motion is the pendulum without gravity, $g = 0$, which keeps its angular momentum as well as its
energy {9:Lkept}; the push is gravity, of relative size $\varepsilon = 2(U_1 + U_2)/E = 39.2/40 = 0.98$ at 40 J {9:epsilon}.
So the loop of island A is a surviving doughnut, not a sign of a global law. The push here is not small; why island A
survives it anyway is the question of §17.5.

## 17.4 A ruler for the pendulum ★

Light crossing from air into water bends, because it takes the path of least time. A pendulum of fixed energy takes the
path of least length, if the ruler is chosen right.

**The question.** Put the momenta aside and look only at the pose $(\theta_1, \theta_2)$, a point on a map. As the pendulum
moves, the point draws a path. Between two poses A and B of the path countless lines can be drawn; at 40 J the pendulum
takes one. What singles it out?

**The action of a step.** The reduced action of a small step $d\boldsymbol\theta$ is $\mathbf p\cdot d\boldsymbol\theta$.
With $\mathbf p = M\dot{\boldsymbol\theta}$ and $d\boldsymbol\theta = \dot{\boldsymbol\theta}\,dt$:

$$ \mathbf p\cdot d\boldsymbol\theta = \dot{\boldsymbol\theta}^{\mathsf T}M\dot{\boldsymbol\theta}\,dt = 2T\,dt . \tag{17.6} $$

Measure the plain length of the step with the masses, $\sqrt{d\boldsymbol\theta^{\mathsf T}M\,d\boldsymbol\theta} =
\sqrt{\dot{\boldsymbol\theta}^{\mathsf T}M\dot{\boldsymbol\theta}}\,dt = \sqrt{2T}\,dt$. So $dt = \sqrt{d\boldsymbol\theta^{\mathsf T}M\,d\boldsymbol\theta}/\sqrt{2T}$,
and (17.6) becomes

$$ \mathbf p\cdot d\boldsymbol\theta = 2T\,\frac{\sqrt{d\boldsymbol\theta^{\mathsf T}M\,d\boldsymbol\theta}}{\sqrt{2T}}
   = \sqrt{2T}\,\sqrt{d\boldsymbol\theta^{\mathsf T}M\,d\boldsymbol\theta}
   = \sqrt{2\,(E - V(\boldsymbol\theta))}\;\sqrt{d\boldsymbol\theta^{\mathsf T}M\,d\boldsymbol\theta}. \tag{17.7} $$

The time has gone. What is left depends only on where the step is and which way it points: it is a length, measured with
the **Jacobi ruler**

$$ ds^2 = 2\,(E - V(\boldsymbol\theta))\;d\boldsymbol\theta^{\mathsf T}M(\Delta)\,d\boldsymbol\theta . \tag{17.8} % anchor 17:ruler $$

Where the pendulum is low, $V$ is small and $E - V$ large, so each radian counts for more; where it is high, less; and at
the edge $V = E$ the ruler shrinks to nothing. *Units:* J × kg m² = J² s², so $s$ is measured in J s, the unit of action.

**The clock comes back.** On a real path $ds = \sqrt{2T}\cdot\sqrt{2T}\,dt = 2T\,dt$ by (17.7), so

$$ dt = \frac{ds}{2\,(E - V)} . \tag{17.9} $$

**Least action becomes shortest path: the variation.** Maupertuis' principle says that among all paths from A to B at the
energy $E$, the real one makes the reduced action $\int\mathbf p\cdot d\boldsymbol\theta$ stationary (Casetti, Pettini and
Cohen eqs. (5)–(10)). By (17.7) that action is the ruler length $\int ds$. Here is the variation
written out, so that nothing rests on the name.

Describe a path by any parameter $\tilde t$, $\boldsymbol\theta(\tilde t)$, with $\boldsymbol\theta' = d\boldsymbol\theta/d\tilde t$
(the tilde says: a time-like label, not yet the time). Write $E_k = E - V(\boldsymbol\theta)$ for the energy of motion
left at the pose, and $\tilde T = \tfrac12\boldsymbol\theta'^{\mathsf T}M\,\boldsymbol\theta'$ for the kinetic energy the path
would have if $\tilde t$ were the time. By the line element, $ds^2 = 2E_k\cdot2\tilde T\,d\tilde t^{\,2}$, so the ruler length is

$$ \int ds = \int \mathcal L_J\,d\tilde t,\qquad \mathcal L_J = 2\sqrt{E_k\,\tilde T},\quad E_k = E - V(\boldsymbol\theta),\quad
   \tilde T = \tfrac12\boldsymbol\theta'^{\mathsf T}M\,\boldsymbol\theta'. \tag{17.10} $$

A path that makes it stationary obeys the Euler–Lagrange equations $\frac{d}{d\tilde t}\frac{\partial\mathcal L_J}{\partial\boldsymbol\theta'}
= \frac{\partial\mathcal L_J}{\partial\boldsymbol\theta}$. Compute the two sides.

*Left.* $\partial\tilde T/\partial\boldsymbol\theta' = M\boldsymbol\theta'$, so
$\dfrac{\partial\mathcal L_J}{\partial\boldsymbol\theta'} = \dfrac{2E_k}{2\sqrt{E_k\tilde T}}\,M\boldsymbol\theta' = \sqrt{\dfrac{E_k}{\tilde T}}\,M\boldsymbol\theta'$.

*Right.* $\dfrac{\partial\mathcal L_J}{\partial\boldsymbol\theta} = \dfrac{1}{\sqrt{E_k\tilde T}}\Big(\tilde T\dfrac{\partial E_k}{\partial\boldsymbol\theta}
+ E_k\dfrac{\partial\tilde T}{\partial\boldsymbol\theta}\Big)$, where $\partial\tilde T/\partial\boldsymbol\theta = \tfrac12\boldsymbol\theta'^{\mathsf T}
(\partial M/\partial\boldsymbol\theta)\boldsymbol\theta'$.

*Choose the parameter.* $\mathcal L_J$ is of first degree in $\boldsymbol\theta'$: running along the same path twice as
fast doubles $\boldsymbol\theta'$, doubles $\sqrt{\tilde T}$ and so doubles $\mathcal L_J$, while it halves $d\tilde t$.
So $\mathcal L_J\,d\tilde t$, the ruler length of a step, does not depend on the parameter, and the Euler–Lagrange
equations hold in any parameter. We may therefore fix the parameter after varying, and choose, along the path, the one
for which $\tilde T = E_k$. That is exactly $\tfrac12\boldsymbol\theta'^{\mathsf T}M\boldsymbol\theta' = E - V$, the energy law (17.1):
the chosen parameter is the time $t$. With $\tilde T = E_k$:

$$ \frac{\partial\mathcal L_J}{\partial\boldsymbol\theta'} = M\dot{\boldsymbol\theta} = \mathbf p,\qquad
   \frac{\partial\mathcal L_J}{\partial\boldsymbol\theta} = \frac{\partial E_k}{\partial\boldsymbol\theta} + \frac{\partial\tilde T}{\partial\boldsymbol\theta}
   = -\frac{\partial V}{\partial\boldsymbol\theta} + \tfrac12\,\dot{\boldsymbol\theta}^{\mathsf T}\frac{\partial M}{\partial\boldsymbol\theta}\dot{\boldsymbol\theta}
   = \frac{\partial\mathcal L}{\partial\boldsymbol\theta}, \tag{17.11} $$

where $\mathcal L = \tfrac12\dot{\boldsymbol\theta}^{\mathsf T}M\dot{\boldsymbol\theta} - V$ is the Lagrangian of chapter 1
(1.8), with the height energy zero hanging. So the Euler–Lagrange equations of the ruler length, in the parameter $t$, are
$\dot{\mathbf p} = \partial\mathcal L/\partial\boldsymbol\theta$: Lagrange's equations (1.9). Read both ways: every motion
of energy $E$ makes the ruler length stationary, and every path of stationary ruler length, run at the speed (17.9), is a
motion of energy $E$. The real paths are the **geodesics** of the ruler, the straight lines of a curved map.

*"Stationary", not "shortest".* A geodesic is the shortest path between its end points only over stretches short enough
that no neighbouring geodesic from A meets it again (the first such meeting point is called a conjugate point; Casetti et
al. Appendix A treat it). The measurements below use a stretch of 0.2 s.

**Measured.** On the stretch $t = 1.0$ to 1.2 s of the calm path, its length on the ruler is 14.8617 J s and its action
$\int 2T\,dt$ is 14.8594 J s, equal to 0.015 %. Bent by 41 amounts in each of two ways, and by 300 random three-wave bends,
the path never got shorter; the smallest excess was 0.0131 J s. A geodesic computed from the ruler alone, started at A in
the direction of the path, retraces the stored motion within $3\times10^{-5}$ rad (Fact: Data note 17.4).

**One object seen three ways.** The ruler (17.8) measures steps with $2(E - V)\,M$. Momenta are measured with the
inverse of that, $M^{-1}/\big(2(E - V)\big)$. In that measure every momentum the pendulum can have at the pose has length
exactly 1: $\mathbf p^{\mathsf T}M^{-1}\mathbf p/\big(2(E - V)\big) = 2T/2T = 1$, the breathing ellipse (17.2) again. The moving
ellipse, the circle of the dome and the small ellipses of the ruler are one thing, the masses and the energy of motion,
seen three ways.

## 17.5 Curvature, the swing and the beat ★

Two people walk north from the equator side by side, each perfectly straight, and meet at the pole. On a sphere, straight
lines lean together; on a saddle they lean apart.

**The Jacobi equation.** Follow two neighbouring geodesics of the ruler and let $\xi(s)$ be their gap measured across the
path, in the ruler's own length. On a two-dimensional surface with Gaussian curvature $\kappa$, the gap obeys

$$ \frac{d^2\xi}{ds^2} + \kappa(s)\,\xi = 0 . \tag{17.12} % anchor 17:jacobi $$

(Source: this is the Jacobi equation, Casetti, Pettini and Cohen eq. (27), with the Jacobi field taken across the path,
their eq. (28). In two dimensions the curvature tensor has one component, the Gaussian curvature, and (27) becomes the
scalar equation (17.12); they state this after their eq. (58).) It is a swing whose spring is the curvature underfoot.
Where $\kappa > 0$, on dome-like ground, the spring pulls the gap back. Where $\kappa < 0$, on a saddle, it pushes the gap
away. The ruler (17.8) makes the map of poses curved. On a grid of 1024² poses at 40 J its curvature runs from −21.4 to
+1.12 per (J s)², and 42.7 % of the map is saddle (Fact: Data note 17.5).

**What the gap has to do with the twins.** Two twins start at almost the same pose with almost the same energy: the twin's
extra $10^{-4}$ rad of the upper rod adds $U_1(1 - \cos10^{-4}) \approx 7\times10^{-8}$ J of height energy, negligible.
Their separation in the pose map has two parts. One lies *along* the path: one twin is a little ahead of the other, a lag.
The other lies *across* the path, and at fixed energy, in two dimensions, that part is $\xi$.

In the sea the part across grows exponentially and swamps the lag, so the growth rate of (17.12) should be the rate at which
twins part. For all 253 sea motions it is: median ratio of the two rates 0.997, correlation 0.998 (Fact: Data note 17.5;
the method is Casetti, Pettini and Cohen's).

On an island neither part grows exponentially, and the question is whether either grows at all. Two neighbouring
doughnuts turn at slightly different rhythms {4:twist}, so a twin started on a *neighbouring* doughnut would fall
behind steadily, its lag growing in proportion to time. The twins of this story are not of that kind. The strike's pose,
both rods hanging, is a fixed plane of the reversal, and the strike's motion is its own mirror image there (§16.5). Count
the directions that $R$ turns round at such a point in two ways. In the pendulum's own terms $R$ flips the angles and keeps
the momenta, so the reversed directions are the changes of angle. In the doughnut's terms (chapter 4) $R$ carries the
doughnut through the point onto itself, flipping its two angles $\psi_i$ and keeping its two actions $J_i$, so the
reversed directions are the steps *along* the doughnut. Both counts give a plane of two directions, so they are the same
plane: a change of angle at the strike is a step along its own doughnut. The twin changes only an angle, so it starts on the very same doughnut, to first order in its $10^{-4}$ rad
offset, with the same rhythms (Inference, from §16.5 and chapter 4; Data note 17.5a). Its lag then wobbles and does not
accumulate, and its gap across the path stays bounded too. The stored numbers agree: on the calm strike the twins' whole
gap is at most 4.7 times its start during the minute and 1.5 times at its end, and on a regular strike watched 319 s the
gap stays within 4.3 times its start, for offsets from $10^{-6}$ to $3\times10^{-2}$ rad alike (Fact: Data note 17.5a).
A twin offset in *momentum* would sit on a neighbouring doughnut and drift apart in proportion to time; the same test
shows exactly that (Data note 17.5a).

**Why saddles do not doom the calm motion.** The calm path spends 57 % of its time on saddles, more than the wild one
(41 %). Written per second squared, the spring of (17.12) along it is $\kappa\cdot(2T)^2$ (because $ds = 2T\,dt$, (17.9);
leaving aside a small friction-like term that comes from the changing speed $2T$), and it swings between −164 and
+265 s⁻² (Fact: Data note 17.5). Yet the calm gap stays small. The reason is the rhythm of
the spring: 97.1 % of its variation lies at one beat, 2.716 per second, and its overtones (three, four and five times that).
That is exactly the rate at which the lower rod turns over the top (2.716 turns a second, 163 a minute). The ground under
the calm path repeats in step with the motion's own turning.

**Hill's equation.** Equation (17.12) with a spring that repeats exactly, $\kappa(s + P) = \kappa(s)$, is Hill's equation
(a standard name; Sources). Here is what one period of it does, derived step by step.

*One beat is a linear map.* Let $\xi_a$ start with $(\xi, \xi') = (1, 0)$ and $\xi_b$ with $(0, 1)$. Any solution is
$\xi = \xi(0)\,\xi_a + \xi'(0)\,\xi_b$, because (17.12) is linear. So one beat carries the pair $(\xi, \xi')$ by the matrix

$$ \Phi_\xi = \begin{pmatrix} \xi_a(P) & \xi_b(P)\\ \xi_a'(P) & \xi_b'(P)\end{pmatrix}, \tag{17.13} $$

the **monodromy** of the swing.

*Its determinant is 1.* The Wronskian $\xi_a\xi_b' - \xi_a'\xi_b$ has derivative
$\xi_a\xi_b'' - \xi_a''\xi_b = \xi_a(-\kappa\xi_b) - (-\kappa\xi_a)\xi_b = 0$. It is constant, 1 at $s = 0$, so
$\det\Phi_\xi = 1$. (No friction in (17.12): no term in $\xi'$.)

*Its two eigenvalues.* They solve $\Lambda^2 - (\operatorname{tr}\Phi_\xi)\Lambda + \det\Phi_\xi = 0$, so their product
is 1 and their sum is the trace:

$$ \Lambda_1\Lambda_2 = 1,\qquad \Lambda_1 + \Lambda_2 = \operatorname{tr}\Phi_\xi . $$

*Two cases.* If $|\operatorname{tr}\Phi_\xi| > 2$, the eigenvalues are real, one larger than 1 in size: the gap grows by
that factor every beat. If $|\operatorname{tr}\Phi_\xi| < 2$, they are complex, of size 1, $\Lambda = e^{\pm i\vartheta}$,
and $\Lambda_1 + \Lambda_2 = 2\cos\vartheta$ gives

$$ \cos\vartheta = \tfrac12\operatorname{tr}\Phi_\xi . \tag{17.14} % anchor 17:beat $$

Each beat then only turns the pair $(\xi, \xi')$ by the angle $\vartheta$ round an ellipse; it never stretches it for good.
Pushes can add up only when the beat turns by 0° or 180° ($\operatorname{tr}\Phi_\xi = \pm2$), a resonance: then each push
lands at the same phase as the last.

**Measured.** Over one turn of the lower rod, taken at three places along the minute (starting at 1 s, 20 s and 40 s), the
trace of the swing's monodromy is 0.402, 0.427 and 0.399 (Fact: Data note 17.5). By (17.14) the turn per beat is

$$ \vartheta = \arccos(0.201) = 78.4°,\quad \arccos(0.2135) = 77.7°,\quad \arccos(0.1995) = 78.5°. $$

(These three angles are the three traces put through (17.14), not a separate measurement; Data note 17.5.)

Whatever the exact angle, it is far from 0° and 180°, so no push builds up. Started with $(\xi, \xi') = (1, 0)$, the calm
swing never exceeds 1.03 times its start in the whole minute. A start in the worst direction does a little worse: over
the stretch from 1 s to 59 s the largest stretch of the swing is $e^{2.27} \approx 9.7$ (Fact: Data note 17.5), a slow
drift, because one turn is not an exact period (below), and nothing like exponential growth. The wild path's spring has no
beat: only 26.7 % of its variation lies in its four strongest lines. Its swing grows 1 100-fold in the first 8 s, a rate of
$\ln 1100/8 = 0.88$ per second, still settling; over the stretch from 1 s to 59 s its largest stretch is $e^{78.7}$, a rate
of $78.7/58 = 1.36$ per second, against the 1.32 per second at which real twins on it part (Fact: Data note 17.5), a ratio
of 1.03, as for the sea above.

*A caution (Inference).* The calm spring repeats only to 97.1 %; treating one turn as an exact period is an approximation.
The traces were computed from the actual spring over one turn at three different places, and they agree to 0.03, which is
what makes the approximation trustworthy here.

## 17.6 Checks

- *Units.* (17.2): (kg m²/s)²/(kg m²) = J. ✓ (17.3): J × kg m² = J·kg m²; the area of a region in the $(p_1, p_2)$ plane has
  units (kg m²/s)² = J·kg m². ✓ (17.8): J² s², so $s$ in J s. ✓ $\kappa$ in 1/(J s)², $\kappa(2T)^2$ in 1/s². ✓
- *Limit.* At the hanging pose, $\Delta = 0$, $V = 0$: (17.4) is $X^2 + Y^2 = E = K$, chapter 8's ring. ✓
- *Tilt.* $\tan 2\beta = \cos\Delta$ gives ±22.5°, the stored extremes. ✓
- *Ruler.* Length 14.8617 against action 14.8594 J s on the same stretch. ✓
- *Hill.* $\det\Phi_\xi = 1$ (Wronskian); $|\operatorname{tr}| < 2$ for all three traces. ✓
- Symbolic checks: the area formula, the tilt, $\mathrm{Rot}_0$ orthogonal with angle −29.26°, (17.11), the Wronskian,
  the friction-like term of the spring in time, the calm strike's $\dot\theta_1$ (Data note 17.6).

## 17.7 Worked example: the calm strike

The calm strike has $\mathbf p = (-0.789, 3.110)$ kg m²/s (Data note 17.1). Its energy by (1.18):
$\tfrac67(0.623) - \tfrac{18}{7}(-0.789)(3.110) + \tfrac{24}{7}(9.672) = 0.534 + 6.310 + 33.16 = 40.00$ J. ✓

Its angle on the ring: $X = \tfrac{\sqrt3}{4}(p_1 + p_2) = 0.4330 \cdot 2.321 = 1.005$, $Y = \tfrac{\sqrt{3/7}}{4}(11p_2 - 5p_1)
= 0.1637\cdot(34.21 + 3.945) = 6.245$ (in √J); $X^2 + Y^2 = 1.01 + 39.00 = 40.0$ J ✓ and $\chi = \arctan(6.245/1.005) =
80.86°$ ✓, nearly a pure fold.

Along its path $V$ never exceeds 9.81 J, so the energy of motion never falls below 30.19 J (Data note 17.1): the calm
motion stays low and fast, the lower rod whirling over the top 2.716 times a second while the upper rod rocks. One whirl is
one beat of the curvature, and the swing turns by about 78° per whirl.

## Key result

> At fixed energy the momenta at a pose fill an ellipse of area $2\pi(E - V)\sqrt{\det M}$ that rocks by at most ±22.5°;
> straightened by $\mathrm{Rot}_0M^{-1/2}/\sqrt2$, with $\mathrm{Rot}_0 = \mathrm{Rot}(-29.26°)$, every state lies on
> the dome $\tilde X^2 + \tilde Y^2 + Z^2 = E$. The pendulum's paths are the geodesics of the Jacobi ruler
> $ds^2 = 2(E - V)\,d\boldsymbol\theta^{\mathsf T}M\,d\boldsymbol\theta$, proved by the variation (17.11), with
> $dt = ds/(2(E - V))$. Neighbouring paths swing apart by $\xi'' + \kappa\xi = 0$. A calm motion is not calm because its
> ground is gentle: it crosses as many saddles as a wild one. It is calm, to linear order, because the swing's monodromy
> over one beat has trace 0.40, inside $(-2, 2)$, so every beat turns the gap by $\vartheta \approx 78°$ and the pushes never
> add up (Inference: a linear test on one path; that the whole island survives is KAM's statement, §17.3). The twins of a
> strike start on the same doughnut, so on an island their gap wobbles and does not grow by shear. The band on the dome,
> the loop on the strobe, the doughnut and the bounded swing are one fact.

## Problems

1. Show that the ellipse $\mathbf p^{\mathsf T}M^{-1}\mathbf p = c$ has area $\pi c\sqrt{\det M}$. At which elbow angle is
   it largest for a given $E - V$? *Answer:* §17.2; at $\Delta = 90°$, where $\det M = \tfrac49$.
2. (Page problem 4.) From (17.6) and (17.7), show that the time along a path is $dt = ds/\big(2(E - V)\big)$. Where on the
   map of poses does the pendulum spend the least time per unit of ruler length? *Answer:* (17.9); where $E - V$ is
   largest, at the hanging pose, $V = 0$: $dt/ds = 1/(2E) = 1/80$ per J at 40 J.
3. (Page problem 5.) A monodromy matrix has trace 0.40. Find the turn per beat from (17.14). What trace would make the gap
   grow, and what would that mean for the island? *Answer:* $\vartheta = \arccos 0.20 = 78.5°$. Any $|\operatorname{tr}| > 2$:
   then one eigenvalue exceeds 1 in size, the gap grows by that factor each beat, and the motion would be in the sea, not
   on an island.
4. 400 dots of a strobe have a median nearest-neighbour distance of 0.02; 100 of them have 0.04. What is $D$? *Answer:*
   slope $\log(0.04/0.02)/\log(400/100) = 0.5$, so $D = 2$: an area.
5. Show that $\mathrm{Rot}_0^{\mathsf T}\mathrm{Rot}_0 = 1$ follows from $K = |\mathcal T\mathbf p|^2 = \tfrac12\mathbf p^{\mathsf T}M_0^{-1}\mathbf p$
   for every $\mathbf p$. *Answer:* the identity for all $\mathbf p$ gives $\mathcal T^{\mathsf T}\mathcal T = \tfrac12M_0^{-1}$; then as in §17.2.

## Data and checks

**17.1 The two strikes.** `public/simulations/fig13/ruler/islands_combined.json`, keys `kicks.calm` and `kicks.wild`:
momenta `p`, `phi_deg` (the angle χ), `area_min`/`area_max` (area ratio (E − V)√det M / (E√(AB − C²)), as (17.3) divided
by its value at the strike), `tilt_min`/`tilt_max` (±22.5°), `V_max`, `T_min` (calm 9.81 J, 30.19 J; wild 38.97 J,
1.03 J), `dome_cover_60s` (0.0278, 0.8264). Written by `tools/fig13/kaggle_islands_film_data.py` lines 92–117 from the
Kaggle run fig-13-islands-film-data v4, RK4 at 1/1200 s (appendix A {A:steps}).

**17.2 Rot₀.** The same file, key `physics.R` = [[0.872393, 0.488804], [−0.488804, 0.872393]]; built in
`kaggle_islands_film_data.py` lines 81–88 as `SF @ inv(Sroot(1.0))` (SF is 𝒯, Sroot(1) is M₀^{−½}/√2), with the check
`dome_R_orthogonal`. Angle atan2(−0.4888, 0.8724) = −29.26°.

**17.3 Strobe at 40 J.** Branch θ̇₁ > 0: `tools/fig13/kaggle_topology.py` l.4 ("crossed with w1 > 0"), l.75 (a hit is
recorded when θ₁ passes 0 from below) and l.136 (starts on the branch w1 > 0). Chapter 16's stored leaf is the other branch,
θ̇₁ < 0, its mirror image. Key `strobe`: 290 motions (2 strikes, 288 started on the leaf), 600 s each; `slope_calm` 0.944,
`slope_wild` 0.495 (the nearest-neighbour test, `nn_slope`, lines 153–159: median nearest-neighbour distance for the first
25, 50, 100, 200 and all dots, slope of log d against log N); `island` = Lyapunov rate below 0.1 /s (line 149), 37 of 290;
`calm_upright_dev_deg` 4.50; KAM's statement is standard and taken from a secondary source (Sources); key `bottom_island`: −159.8 turns in 60 s, `w2_positive_share` 0, `upper_rod_max_deg` 45.9;
checks `top_island_spins_forward` (163.0 turns, upper rod within 24.2°).

**17.4 Ruler.** Keys `bend` (`L_real` 14.86167, `L_action` 14.85944, 41 bends each way, 300 random, smallest excess
0.01313 J s) and `jacobi.geodesic_gap_rad` 2.97e-5; checks `ruler_length_equals_action`,
`real_path_is_shortest_on_stretch`.

**17.5 Curvature and swing.** `jacobi.K_min` −21.36, `K_max` 1.125, `K_saddle_share` 0.4272 (curvature by the Brioschi
formula, lines 60–73); `kicks.calm.K_saddle_share` 0.569, wild 0.409; `stiffness_min/max` −163.7, +264.5 s⁻² (the column
`stiffness_t` = κ·(2T)², line 106); `rhythm_lines_hz` 2.716, 8.149, 13.58, 10.86 and `rhythm_share` 0.971 (wild 0.267);
`floquet_traces` 0.4017, 0.4272, 0.3989, computed over one lower-rod turn starting at t = 1, 20 and 40 s (lines 134–138; the start times on line 136);
`swing.calm.turn_angle_deg` = degrees(arccos(tr/2)) of those traces (line 255), **not a separate measurement**;
`swing.calm.J_abs_max` 1.03, `swing.wild.J_abs_max` 1 098 (within 8 s); `kicks.wild.twin_rate` 1.324 /s;
`strobe.jlc_ratio_median_sea` 0.9969, `jlc_corr_sea` 0.9980.

**17.5a Calm twins.** Calm strike, `islands_combined.json` key `kicks.calm`: `twin_ln_max` 1.540 (largest gap e^1.54 = 4.66
times its start over the 60 s series), `twin_ln_end` 0.382 (1.47 at 60 s), `twin_rate` 0.0064 /s; `swing.calm.J_abs_max`
1.031 for the start (ξ, ξ′) = (1, 0) (`tools/fig13/kaggle_islands_film_data.py` line 243, `J, Jp = 1.0, 0.0`); `kicks.calm.swing_ln_stretch_1_59s` 2.273, the log
of the largest singular value of the swing's transfer matrix from 1 s to 59 s (lines 139–140). Wild:
`swing.wild.J_abs_max` 1 098 within 8 s, `swing_ln_stretch_1_59s` 78.70, `twin_rate` 1.324 /s. The same-doughnut argument is
written out, with sources (Cincotta, Giordano and Simó 2003, eq. (7) and the text below eq. (11)), in
`notes/fig13/fractal-time/deep/indicator.md` §5; its tests (§6.1, regular strike 2 J at χ = 0°, RK4 at 1/2400 s): tangent
vector along θ₁ grows at most 4.29-fold in 319 s, along θ₂ 1.91-fold; along p₁ or p₂ it grows in proportion to time
(⟨Y⟩ → 2); real twins with offsets 10⁻⁶, 10⁻⁴, 10⁻³, 10⁻², 3×10⁻² rad: largest gap over offset 4.288, 4.288, 4.287, 4.279,
4.272, with no growth in time. §6.4, 2 048 strikes of the eye: in the regular class the θ₁ vector's largest growth over
319 s has quantiles (min, 5 %, median, 95 %, max) 2.6, 3.6, 5.1, 17.9, 307. The argument assumes that nearby doughnuts are
labelled one-to-one by the strikes near the given one (the generic case), and holds to first order in the offset.
Correction to the page: sec. 47–48 left the twins' along-path part unstated; an earlier text of chapter 15 said calm twins
drift apart in proportion to time.

**17.6 Symbolic checks.** `P5-check.py` and `P5-check.out.txt`, this folder.

**17.7 Corrections to the page.** Sec. 45: "a fixed turn R" without its angle (now Rot₀ = Rot(−29.26°)); the dome is the
page's (77). Sec. 46: the test was called "box-counting"; it is the nearest-neighbour test, with slopes 1/D. Sec. 48: the
turn angles were called "three successive turns" and a separate direct measurement; they are arccos(tr/2) of three
traces at three places in the minute.

**Film 13**, *A ruler for the pendulum* (9:03, 40 scenes), tells 17.2 to 17.5 as one story with the algebra computed on
screen; index `notes/fig13/runs/r2/films-ruler.json`. It belongs after this chapter. Its on-screen letters are the page's
old ones (J, K, μ, R); a caption should map them to ξ, κ, ϑ, Rot₀ (Opinion).

## Sources used

- L. Casetti, M. Pettini, E. G. D. Cohen, "Geometric approach to Hamiltonian dynamics and statistical mechanics",
  *Physics Reports* 337, 237–341 (2000), arXiv:cond-mat/9912092, read in full text: §III.A.1 eqs. (5)–(8) (Maupertuis'
  principle, δ∫2T dt = 0), (9)–(11) (Jacobi metric, ds² = 4(E − V)²dt²), (12)–(14) (geodesics give Newton's equations),
  and the Theorem after (14) (a general kinetic matrix, as here); eqs. (26)–(28) (the Jacobi equation and the field
  across the path); the text after eq. (58) (in two dimensions the Jacobi equation is scalar with the Gaussian
  curvature). Opened 12 December 2026.
- V. I. Arnold, *Mathematical Methods of Classical Mechanics*, 2nd ed., Springer (1989), §45 (Maupertuis' principle,
  Jacobi metric) and §49 (Liouville–Arnold): cited by the page; **not opened** in this session, and no longer cited for
  content here (Maupertuis' principle and conjugate points are taken from Casetti, Pettini and Cohen, which was read).
- Wikipedia, "Hill differential equation" (periodic coefficient, Floquet solutions, monodromy), opened 12 December 2026.
  A secondary source for a standard result; the monodromy algebra of §17.5 is derived in the text and does not rest on it.
  No primary source on Hill's equation was opened.
- Wikipedia, "Kolmogorov–Arnold–Moser theorem" (survival of most invariant tori under small perturbation; resonant tori
  break), opened 12 December 2026. A secondary source for a standard theorem, used only for its statement; the original
  papers were not opened.
- Wikipedia, "Minkowski–Bouligand dimension" (box counting, to say what the nearest-neighbour test is not), opened
  12 December 2026.
- Project data and code, as in the Data notes above.
