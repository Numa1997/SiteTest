# The momentum map of the double pendulum, and the change of axes that straightens it

@sub Fig. 13 of Phyein Usul: a derivation from the Lagrangian, with gravity throughout

@abstract Each point of the map is one experiment: the double pendulum hangs at rest and is struck once. This note derives, step by step, what the two axes of the map are, where gravity enters, why the map leans, and which linear change of axes removes the lean. The change of axes moves no pendulum. It describes each strike by two physical quantities instead of two pushes: how much the strike turns the pendulum as a whole, and how much it bends the elbow. Every formula below was checked symbolically (SymPy, and the Wolfram Language script `tools/fig13/spin_fold_check.wl`).

## 1. The machine and its coordinates

Two uniform rods hang one from the other. Each has mass $m$ and length $l$; in the figures $m = 1\ \text{kg}$, $l = 1\ \text{m}$, $g = 9.8\ \text{m/s}^2$. The upper rod turns about a fixed pin at the origin; the lower rod turns about the end of the upper rod, the elbow. The angles $\theta_1$ and $\theta_2$ are measured from the downward vertical, counterclockwise. With $x$ to the right and $y$ upwards, the elbow and the centres of the two rods are at

$$\mathbf r_{\text{elbow}} = l\,(\sin\theta_1,\,-\cos\theta_1), \qquad \mathbf r_1 = \tfrac{l}{2}(\sin\theta_1,\,-\cos\theta_1), \qquad \mathbf r_2 = \mathbf r_{\text{elbow}} + \tfrac{l}{2}(\sin\theta_2,\,-\cos\theta_2). \tag{1}$$

@figure diagram Figure 1. The two rods, the angles, and the centres of mass $\mathbf r_1$, $\mathbf r_2$. The configuration space is the pair $(\theta_1, \theta_2)$; the state is $(\theta_1, \theta_2, p_1, p_2)$, four numbers.

## 2. Kinetic energy, step by step

**The upper rod** turns about the fixed pin. Its moment of inertia about an end is $ml^2/3$, so

$$T_1 = \tfrac12\,\frac{ml^2}{3}\,\dot\theta_1^{\,2}. \tag{2}$$

**The lower rod** both moves and turns. Its kinetic energy is that of its centre plus its rotation about the centre (König's theorem). Differentiating $\mathbf r_2$ in (1),

$$\dot{\mathbf r}_2 = l\dot\theta_1(\cos\theta_1, \sin\theta_1) + \tfrac{l}{2}\dot\theta_2(\cos\theta_2, \sin\theta_2). \tag{3}$$

The two unit vectors make the angle $\theta_1 - \theta_2$, so their scalar product is $\cos(\theta_1-\theta_2)$ and

$$|\dot{\mathbf r}_2|^2 = l^2\dot\theta_1^{\,2} + \tfrac{l^2}{4}\dot\theta_2^{\,2} + l^2\cos(\theta_1-\theta_2)\,\dot\theta_1\dot\theta_2. \tag{4}$$

Its moment of inertia about its own centre is $ml^2/12$. Hence

$$T_2 = \tfrac12 m|\dot{\mathbf r}_2|^2 + \tfrac12\,\frac{ml^2}{12}\,\dot\theta_2^{\,2}. \tag{5}$$

**Together.** Adding (2) and (5) and sorting by $\dot\theta_1^2$, $\dot\theta_2^2$ and $\dot\theta_1\dot\theta_2$:

$$T = \tfrac12\left[A\,\dot\theta_1^{\,2} + 2C\cos(\theta_1-\theta_2)\,\dot\theta_1\dot\theta_2 + B\,\dot\theta_2^{\,2}\right] = \tfrac12\,\dot{\boldsymbol\theta}^{\mathsf T} M(\theta)\,\dot{\boldsymbol\theta}, \tag{6}$$

$$A = \frac{ml^2}{3} + ml^2 = \frac43\,ml^2, \qquad B = \frac{ml^2}{4} + \frac{ml^2}{12} = \frac13\,ml^2, \qquad C = \frac12\,ml^2, \tag{7}$$

$$M(\theta) = \begin{pmatrix} A & C\cos(\theta_1-\theta_2) \\ C\cos(\theta_1-\theta_2) & B \end{pmatrix}. \tag{8}$$

$M$ is the mass matrix. $A$ is the inertia of the upper rod with the lower rod's mass carried at its end; $B$ is the inertia of the lower rod about the elbow. $C$ is the coupling: it exists because the lower rod rides on the moving end of the upper one. It is the only reason the two angles' energies mix, and it is the source of the lean of the map.

## 3. Potential energy: where gravity enters

Gravity acts on each rod at its centre. With the heights from (1),

$$V = mg\,y_1 + mg\,y_2 = -\tfrac32\,mgl\cos\theta_1 - \tfrac12\,mgl\cos\theta_2 = -U_1\cos\theta_1 - U_2\cos\theta_2, \tag{9}$$

with $U_1 = \tfrac32 mgl = 14.7\ \text{J}$ and $U_2 = \tfrac12 mgl = 4.9\ \text{J}$. Hanging still, $V = -19.6\ \text{J}$. Lifting the pendulum costs:

$$\begin{aligned} \text{lower rod up, upper rod down } (\theta_1, \theta_2) = (0, \pi)&: \quad \Delta V = 2U_2 = 9.8\ \text{J}, \\ \text{upper rod up, lower rod hanging from it } (\pi, 0)&: \quad \Delta V = 2U_1 = 29.4\ \text{J}, \\ \text{both up } (\pi, \pi)&: \quad \Delta V = 2(U_1+U_2) = 39.2\ \text{J}. \end{aligned} \tag{10}$$

These three numbers are the thresholds of the map: a strike that gives less than 9.8 J can never send any rod over the top.

## 4. The Lagrangian and the two momenta

$$\mathcal L = T - V. \tag{11}$$

The canonical momenta are

$$p_1 = \frac{\partial\mathcal L}{\partial\dot\theta_1} = A\dot\theta_1 + C\cos(\theta_1-\theta_2)\,\dot\theta_2, \qquad p_2 = \frac{\partial\mathcal L}{\partial\dot\theta_2} = C\cos(\theta_1-\theta_2)\,\dot\theta_1 + B\dot\theta_2, \tag{12}$$

that is, $\mathbf p = M(\theta)\,\dot{\boldsymbol\theta}$. What they are physically follows from integrating $\mathbf r\times\dot{\mathbf r}\,dm$ along the rods:

$$\begin{aligned} p_2 &= \text{angular momentum of the lower rod about the elbow}, \\ p_1 + p_2 &= \text{angular momentum of the whole pendulum about the pin}. \end{aligned} \tag{13}$$

(Checked symbolically: both differences vanish identically.) The unit is $\text{kg}\,\text{m}^2/\text{s}$.

## 5. The Hamiltonian and the equations of motion

Inverting (12), $\dot{\boldsymbol\theta} = M^{-1}\mathbf p$ with

$$M^{-1} = \frac{1}{AB - C^2\cos^2(\theta_1-\theta_2)}\begin{pmatrix} B & -C\cos(\theta_1-\theta_2) \\ -C\cos(\theta_1-\theta_2) & A \end{pmatrix}, \tag{14}$$

and the Hamiltonian, the total energy, is

$$H(\theta, \mathbf p) = \tfrac12\,\mathbf p^{\mathsf T} M(\theta)^{-1}\,\mathbf p + V(\theta). \tag{15}$$

Hamilton's equations, $\dot\theta_i = \partial H/\partial p_i$ and $\dot p_i = -\partial H/\partial\theta_i$, give four first-order equations. Gravity enters only through $V$, in the $\dot p_i$:

$$\dot p_1 = -\frac{\partial T}{\partial\theta_1} - U_1\sin\theta_1, \qquad \dot p_2 = -\frac{\partial T}{\partial\theta_2} - U_2\sin\theta_2. \tag{16}$$

Since $T$ depends on the angles only through $\theta_1-\theta_2$, the two $\partial T$ terms cancel in the sum, and

$$\frac{d}{dt}(p_1 + p_2) = -U_1\sin\theta_1 - U_2\sin\theta_2 = -\frac{mgl}{2}\left(3\sin\theta_1 + \sin\theta_2\right). \tag{17}$$

This is the torque of gravity about the pin. Without gravity ($g = 0$) the total angular momentum $p_1 + p_2$ is conserved. Together with the energy that makes two conserved quantities for two degrees of freedom, and the motion is regular for every strike. With gravity, energy is the only one, and chaos becomes possible.

## 6. The strike, and what one point of the map is

A strike is a blow that is very short and very hard: during it the angles do not have time to change, but the velocities do. Integrating the equations of motion over the blow, the generalised impulse it delivers equals the change of momentum. So a strike on the pendulum hanging at rest is exactly

$$(\theta_1, \theta_2, p_1, p_2) = (0, 0, 0, 0) \;\longrightarrow\; (0, 0, p_1, p_2). \tag{18}$$

**One point of the map is one such initial state.** The map is the plane $\theta_1 = \theta_2 = 0$ inside the four-dimensional phase space, with coordinates $(p_1, p_2)$. On this plane two things become constant, the same for every point:

$$V = -U_1 - U_2 = -19.6\ \text{J}, \qquad M_0 \equiv M(0) = \begin{pmatrix} \tfrac43 & \tfrac12 \\ \tfrac12 & \tfrac13 \end{pmatrix}, \quad \det M_0 = \tfrac{7}{36}, \quad M_0^{-1} = \begin{pmatrix} \tfrac{12}{7} & -\tfrac{18}{7} \\ -\tfrac{18}{7} & \tfrac{48}{7} \end{pmatrix}. \tag{19}$$

The energy of a point is therefore $H = K - 19.6\ \text{J}$, where $K$ is the energy the strike adds:

$$K(p_1, p_2) = \tfrac12\,\mathbf p^{\mathsf T}M_0^{-1}\mathbf p = \frac67\,p_1^2 - \frac{18}{7}\,p_1p_2 + \frac{24}{7}\,p_2^2. \tag{20}$$

**The colour of a point** is not decided on this plane. The point is integrated forward with the full Hamiltonian (15), gravity included, together with a twin started with $\theta_1$ larger by $10^{-4}$ rad. The average distance between the two over the watch time, measured on a logarithmic scale, is the brightness: bright means the twin went its own way (chaos), dark means it stayed beside it.

So gravity does two things on the map. It sets the common offset $-19.6\ \text{J}$ and the thresholds (10), which become curves $K = 9.8,\ 29.4,\ 39.2\ \text{J}$; and through (16) it decides the motion, and so the colour, of every point. It does not decide where a point sits, nor the shape of the curves of equal $K$.

## 7. The geometry of $K$: why the map leans

The curves $K = \text{const}$ in (20) are ellipses. Write $K = \mathbf p^{\mathsf T}G\,\mathbf p$ with $G = \tfrac12 M_0^{-1}$:

$$G = \begin{pmatrix} \tfrac67 & -\tfrac97 \\ -\tfrac97 & \tfrac{24}{7} \end{pmatrix}, \qquad \text{eigenvalues } \lambda_\pm = \frac{15 \pm 9\sqrt2}{7} = 3.961,\ 0.3246. \tag{21}$$

The long axis of every ellipse lies along the eigenvector of the smaller eigenvalue, at

$$\varphi_{\text{tilt}} = \tfrac12\arctan\frac{2G_{12}}{G_{11}-G_{22}} = 22.5^\circ \text{ from the } p_1 \text{ axis}, \qquad \frac{\text{long axis}}{\text{short axis}} = \sqrt{\lambda_+/\lambda_-} = 3.49. \tag{22}$$

The tilt comes from the off-diagonal $G_{12}$, which is proportional to $C$. Physically: a push on one rod moves the other. A strike on the lower rod alone, $\mathbf p = (0, 1)$, gives by (19)

$$\dot{\boldsymbol\theta} = M_0^{-1}(0, 1)^{\mathsf T} = \left(-\tfrac{18}{7},\ \tfrac{48}{7}\right) = (-2.57,\ 6.86)\ \text{rad/s}: \tag{23}$$

the upper rod moves backwards. Measured by the energy itself, the $p_1$ axis and the $p_2$ axis are not at right angles:

$$\cos\alpha = \frac{G_{12}}{\sqrt{G_{11}G_{22}}} \quad\Rightarrow\quad \alpha = 138.6^\circ. \tag{24}$$

The map is drawn on square paper, but its two axes "really" stand at $138.6^\circ$. That mismatch is the lean.

## 8. What "straight axes" means, and how much freedom there is

We look for new coordinates $(X, Y)$, linear in $(p_1, p_2)$,

$$\begin{pmatrix} X \\ Y\end{pmatrix} = T\begin{pmatrix} p_1 \\ p_2 \end{pmatrix}, \tag{25}$$

in which the energy has no cross term and equal weights:

$$K = X^2 + Y^2 \quad\Longleftrightarrow\quad \mathbf p^{\mathsf T}T^{\mathsf T}T\,\mathbf p = \mathbf p^{\mathsf T}G\,\mathbf p \text{ for all } \mathbf p \quad\Longleftrightarrow\quad T^{\mathsf T}T = G. \tag{26}$$

In these coordinates the curves of equal energy are circles. Equation (26) does not fix $T$: if $T$ solves it, so does $QT$ for any rotation $Q$, because $Q^{\mathsf T}Q = 1$. The mathematics leaves one angle free. We choose it by physics.

## 9. The physical choice: spin and fold

Split every angular-velocity pair $\dot{\boldsymbol\theta}$ into two patterns of motion:

$$\dot{\boldsymbol\theta} = \bar\omega\,\mathbf e + \delta\,\mathbf v, \qquad \mathbf e = \begin{pmatrix}1\\1\end{pmatrix}, \qquad \mathbf v = \frac{1}{I_s}\begin{pmatrix} -(B+C) \\ A+C \end{pmatrix} = \begin{pmatrix} -\tfrac{5}{16} \\ \tfrac{11}{16}\end{pmatrix}, \qquad I_s = A + B + 2C = \tfrac83. \tag{27}$$

**Spin**, $\mathbf e$: both rods turn at the same rate, so the pendulum turns as one straight stick, with moment of inertia $I_s = \mathbf e^{\mathsf T}M_0\mathbf e = 8/3\ \text{kg m}^2$ about the pin. **Fold**, $\mathbf v$: the rods turn in opposite directions, the lower one $11/5$ times as fast, and the elbow bends. The second component of $\mathbf v$ minus the first is 1, so $\delta = \dot\theta_2 - \dot\theta_1$ is the rate at which the elbow opens.

The two patterns do not exchange energy, because they are orthogonal in the metric $M_0$:

$$\mathbf e^{\mathsf T}M_0\,\mathbf v = \frac{(A+C)\cdot(-(B+C)) + (C+B)(A+C)}{I_s} = 0. \tag{28}$$

Therefore the cross term drops out of $T = \tfrac12\dot{\boldsymbol\theta}^{\mathsf T}M_0\dot{\boldsymbol\theta}$:

$$K = \tfrac12 I_s\,\bar\omega^2 + \tfrac12\,\mu\,\delta^2, \qquad \mu = \mathbf v^{\mathsf T}M_0\mathbf v = \frac{\det M_0}{I_s} = \frac{7}{96}\ \text{kg m}^2. \tag{29}$$

Since $\mathbf e^{\mathsf T}M_0\dot{\boldsymbol\theta} = p_1 + p_2$ and $\mathbf e^{\mathsf T}M_0\mathbf v = 0$, the spin rate is fixed by the total angular momentum, $I_s\bar\omega = p_1 + p_2 \equiv L$, and (29) becomes

$$\boxed{\;K = \frac{L^2}{2I_s} + \frac{\mu}{2}\left(\dot\theta_2 - \dot\theta_1\right)^2\;} \tag{30}$$

the energy of the whole pendulum turning with angular momentum $L$ as if it were rigid and straight, plus the energy of the elbow bending. It is the rotational counterpart of König's split of a two-body system into the motion of its centre of mass and the relative motion, with $\mu$ in the role of the reduced mass.

## 10. The transformation, written out

Reading off (30), $X^2$ is the spin energy and $Y^2$ the fold energy:

$$X = \frac{p_1 + p_2}{\sqrt{2I_s}}, \qquad Y = \sqrt{\frac{\mu}{2}}\,\left(\dot\theta_2 - \dot\theta_1\right), \qquad \dot{\boldsymbol\theta} = M_0^{-1}\mathbf p. \tag{31}$$

With the numbers of (19), $\dot\theta_2 - \dot\theta_1 = (66p_2 - 30p_1)/7$ and

$$\begin{pmatrix} X \\ Y \end{pmatrix} = \underbrace{\begin{pmatrix} \tfrac{\sqrt3}{4} & \tfrac{\sqrt3}{4} \\[2pt] -\tfrac54\sqrt{\tfrac37} & \tfrac{11}{4}\sqrt{\tfrac37} \end{pmatrix}}_{T}\begin{pmatrix} p_1 \\ p_2\end{pmatrix} = \begin{pmatrix} 0.4330 & 0.4330 \\ -0.8183 & 1.8003 \end{pmatrix}\begin{pmatrix} p_1 \\ p_2\end{pmatrix}. \tag{32}$$

One checks $T^{\mathsf T}T = G$, that is $K = X^2 + Y^2$ identically. The determinant is not zero, so every strike has exactly one $(X, Y)$ and back:

$$\det T = \frac{3}{\sqrt7} = 1.134, \qquad T^{-1} = \begin{pmatrix} \tfrac{11}{4\sqrt3} & -\tfrac14\sqrt{\tfrac73} \\[2pt] \tfrac{5}{4\sqrt3} & \tfrac14\sqrt{\tfrac73} \end{pmatrix} = \begin{pmatrix} 1.5877 & -0.3819 \\ 0.7217 & 0.3819\end{pmatrix}. \tag{33}$$

**Yes, the axes change.** The new $X$ axis is the set of strikes with $Y = 0$: no fold, pure spin. The new $Y$ axis is the set with $X = 0$: no total angular momentum, pure fold. In the old $(p_1, p_2)$ plane these are the lines

$$\text{spin axis: } \mathbf p \propto M_0\mathbf e = \left(\tfrac{11}{6}, \tfrac56\right), \text{ at } 24.4^\circ; \qquad \text{fold axis: } \mathbf p \propto M_0\mathbf v \propto (-1, 1), \text{ at } 135^\circ. \tag{34}$$

On the old drawing they are $110.6^\circ$ apart; the transformation puts them at $90^\circ$ and scales them so that equal energy is a circle. Nothing about the pendulum, the Hamiltonian (15) or any motion has changed: every point keeps its strike and its colour, and only its position on the paper moves. The figure below is the same map before and after.

@figure eyes Figure 2. Left: the map on the axes $p_1, p_2$, with the curves $K = 9.8,\ 29.4,\ 39.2\ \text{J}$ (white, tilted ellipses), the spin and fold directions (grey) and the two streaks (blue). Right: the same map on the axes $X$ (spin) and $Y$ (fold), equation (32); the same curves are circles and the streaks cross at $60^\circ$. Both drawn from the GPU chaos map of Fig. 13, watched 26.67 s per strike.

## 11. The same transformation as three moves

For the film, $T$ was built from three moves the eye can follow. Completing the square in (20),

$$K = \frac67\left(p_1 - \tfrac32 p_2\right)^2 + \frac32\,p_2^2, \tag{35}$$

so $T = Q\,D\,S$ with

$$S = \begin{pmatrix} 1 & -\tfrac32 \\ 0 & 1\end{pmatrix}\ (\text{shear}), \qquad D = \begin{pmatrix}\sqrt{6/7} & 0 \\ 0 & \sqrt{3/2}\end{pmatrix}\ (\text{stretch}), \qquad Q = \text{rotation by } -62.11^\circ\ (\text{turn}). \tag{36}$$

The shear has its own meaning. Its amount is $3/2 = C/B$, the coupling over the inertia of the lower rod, and

$$p_1 - \frac CB\,p_2 = \left(A - \frac{C^2}{B}\right)\dot\theta_1 = \frac{7}{12}\,\dot\theta_1, \tag{37}$$

so after the shear the horizontal axis measures the upper rod's own angular velocity, with the drag of the lower rod removed. The split into shear, stretch and turn is one way of writing $T$; the physical content is $T$ itself, equation (31).

## 12. Gravity on the straightened map, and the 60 degrees

On the new axes the thresholds (10) are circles, $X^2 + Y^2 = 9.8,\ 29.4,\ 39.2\ \text{J}$, and the colours are those of the same runs as before. Two bright streaks remain far out. Their position follows from the gravity-free motion.

With $g = 0$ the total angular momentum $L$ and the energy $E$ are both conserved (Section 5). The split (30) holds at every elbow angle $\Delta = \theta_2 - \theta_1$, not only at $\Delta = 0$ (checked symbolically):

$$E = \frac{L^2}{2I(\Delta)} + \frac{\mu(\Delta)}{2}\,\dot\Delta^2, \qquad I(\Delta) = A + B + 2C\cos\Delta, \qquad \mu(\Delta) = \frac{AB - C^2\cos^2\Delta}{I(\Delta)}. \tag{38}$$

$I(\Delta)$ is the moment of inertia of the pendulum frozen with its elbow at the angle $\Delta$. Read as an energy equation for the elbow alone, (38) says the elbow moves in an effective potential $L^2/2I(\Delta)$, highest where the pendulum is folded, $\Delta = \pi$, where $I_f = A + B - 2C = 2/3\ \text{kg m}^2$, a quarter of $I_s = 8/3$. The elbow folds right through when the energy exceeds that barrier:

$$E > \frac{L^2}{2I_f} = \frac{I_s}{I_f}\cdot\frac{L^2}{2I_s} = 4X^2. \tag{39}$$

With $E = X^2 + Y^2$, this is $Y^2 > 3X^2$, that is $|Y/X| > \sqrt3$: strikes more than $60^\circ$ from the spin axis fold through; the others swing back. In general the angle is $\arccos\sqrt{I_f/I_s}$; it is $60^\circ$ for two equal uniform rods. In the old coordinates the border $K = (p_1 + p_2)^2/(2I_f)$ is the pair of lines

$$p_1 = \left(19 \mp 4\sqrt{21}\right)p_2, \qquad \text{i.e. } p_1 = 0.6697\,p_2 \text{ and } p_1 = 37.33\,p_2. \tag{40}$$

On the border the elbow creeps up to the folded position and stops there: a separatrix. With gravity switched back on, (17) lets the angular momentum change a little at every turn, and near the separatrix that little is enough to decide between folding through and swinging back, differently for two strikes a hair apart. Chaos lives in a thin layer around the two lines (40). (Numerical check without gravity, at 40 J: strikes at $50^\circ$, $55^\circ$, $58^\circ$ swing back; $62^\circ$, $65^\circ$, $70^\circ$ fold through.)

## 13. A machine whose map is straight from the start

The lean is the coupling $C$. A pendulum with $C = 0$ exists: hang the lower rod from its own middle. Then $B = ml^2/12$, $U_2 = 0$ (gravity cannot turn a rod hung at its centre), and

$$K = \frac{p_1^2}{2A} + \frac{p_2^2}{2B}, \tag{41}$$

with upright ellipses and no transformation needed. But nothing ties its two rods together: the upper rod is a plain pendulum, the lower one spins at a constant rate, and no strike is chaotic. Our pendulum is not that machine. Its map leans because its rods are tied, and the tie is also what makes it chaotic.

## 14. Summary

| Quantity | Value | Equation |
|---|---|---|
| Mass matrix at rest $M_0$ | $\begin{pmatrix} 4/3 & 1/2 \\ 1/2 & 1/3\end{pmatrix}\ \text{kg m}^2$ | (19) |
| Energy of a strike | $K = \frac67p_1^2 - \frac{18}{7}p_1p_2 + \frac{24}{7}p_2^2$ | (20) |
| Potential at rest; thresholds | $-19.6\ \text{J}$; $9.8,\ 29.4,\ 39.2\ \text{J}$ | (9), (10) |
| Tilt of the ellipses; axis ratio | $22.5^\circ$; $3.49$ | (22) |
| Angle between $p_1$, $p_2$ axes by energy | $138.6^\circ$ | (24) |
| Spin, fold | $X = (p_1+p_2)/\sqrt{2I_s}$, $Y = \sqrt{\mu/2}\,(\dot\theta_2-\dot\theta_1)$ | (31) |
| $I_s$, $I_f$, $\mu$ | $8/3$, $2/3$, $7/96\ \text{kg m}^2$ | (27), (29), (38) |
| Transformation, determinant | $T$ of (32), $\det T = 3/\sqrt7$ | (32), (33) |
| Shear, stretch, turn | $3/2$; $\sqrt{6/7}$, $\sqrt{3/2}$; $-62.11^\circ$ | (36) |
| Streaks | $\pm 60^\circ$ from spin; $p_1 = (19\mp4\sqrt{21})p_2$ | (39), (40) |

## Sources

J. S. Heyl, *The Double Pendulum Fractal* (2008): the momenta (12) for two equal rods and the energy argument for flips. M. Z. Rafat, M. S. Wheatland, T. R. Bedding, *Dynamics of a double pendulum with distributed mass*, arXiv:0812.0393: without gravity the total angular momentum is conserved and the motion cannot be chaotic. H. R. Dullin, *Melnikov's method applied to the double pendulum*, Z. Phys. B (1994): the gravity-free pendulum has a stable stretched orbit and an unstable folded one, and the case $C = 0$ is integrable. J. A. Shapiro, Rutgers lecture notes: the mass matrix as a metric on configuration space. 2swap, *Double Pendulums are Chaoticn't* (2025) and the repository swaptube: the map and its brightness measure.
