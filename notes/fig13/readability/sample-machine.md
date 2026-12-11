# Style sample: chapter 1, "The machine and the strike"

This rewrites section 2 of the live page ("The machine and the strike"), which today states the energies and Hamilton's
equations without deriving them (audit, section 2). It is the foundation every later chapter stands on, so it is the
section where a skipped step costs the reader most. It is a sample for Numa to judge: it is not on the live page.

How it was checked (Fact, by hand, no computing): every formula below was derived line by line; the equal-rod numbers
were compared with the live page's (1), (3), (4) and Example 7.1, and agree. Where a textbook should be cited, the sample
says "[source]": the sibling thread that checks derivations against outside sources fills these in; I have not read one
for this sample and do not cite from memory.

---

## 1.1 The picture

Stand on one leg and swing the other. Your thigh turns about the hip, your shin about the knee. Let the leg hang loose and
give it a small push: thigh and shin sway together, and after a while the sway passes back and forth between them. Now snap
the shin forward hard, as in a kick. You feel the thigh pulled backwards at the hip in the same instant. Nothing pushed the
thigh. It moved because the shin hangs from the knee, and the knee is the end of the thigh.

A double pendulum is that leg made of two stiff rods and two frictionless hinges. Everything this page shows, the eye, the
butterflies, the parting twins, follows from one function of the two angles and their rates, built in this chapter from the
positions of the two rods. Nothing else is put in.

## 1.2 The model

Two rigid uniform rods move in a vertical plane. The upper rod hangs from a fixed pin; the lower rod hangs from a second pin
at the lower end of the upper rod, the **elbow**. The pins have no friction, the air has no drag, and gravity is uniform,
$g = 9.8\ \mathrm{m/s^2}$, pointing down.

Rod $i$ ($i = 1$ upper, $2$ lower) has mass $m_i$ and length $l_i$. Its **centre of mass** lies at the distance $a_i$ below
its own upper pin, and $I_i$ is its moment of inertia about that centre. For a uniform rod $a_i = l_i/2$ and
$I_i = m_i l_i^2/12$. The page's default is two equal rods, $m_i = 1\ \mathrm{kg}$ and $l_i = 1\ \mathrm{m}$; every formula is
written first for any rods.

The **pose** is fixed by two angles, $\theta_1$ and $\theta_2$, each the angle of a rod from straight down, positive when the rod
swings to the right (the same sense for both). The **bend of the elbow** is
$\Delta = \theta_2 - \theta_1$: zero when the arm is straight, $\pi$ when the lower rod is folded back along the upper one.

We put the origin at the fixed pin, $x$ to the right and $y$ **downwards**, so that a hanging rod points along $+y$. The
height of a point is $h = -y$.

## 1.3 Where the parts are

The centre of the upper rod sits $a_1$ along that rod; the elbow sits $l_1$ along it; the centre of the lower rod sits a
further $a_2$ along the lower rod:

$$
\mathbf r_{c1} = a_1\begin{pmatrix}\sin\theta_1\\ \cos\theta_1\end{pmatrix},\qquad
\mathbf r_{e} = l_1\begin{pmatrix}\sin\theta_1\\ \cos\theta_1\end{pmatrix},\qquad
\mathbf r_{c2} = l_1\begin{pmatrix}\sin\theta_1\\ \cos\theta_1\end{pmatrix} + a_2\begin{pmatrix}\sin\theta_2\\ \cos\theta_2\end{pmatrix}. \tag{1.1}
$$

## 1.4 The energy of motion

A rigid body's kinetic energy is the energy of its centre moving plus the energy of its turning about the centre
(König's theorem [source]):

$$ T_i = \tfrac12 m_i\,|\dot{\mathbf r}_{ci}|^2 + \tfrac12 I_i\,\dot\theta_i^2 . \tag{1.2} $$

**Upper rod.** Differentiate $\mathbf r_{c1}$ in time: $\dot{\mathbf r}_{c1} = a_1\dot\theta_1(\cos\theta_1,\ -\sin\theta_1)$, so
$|\dot{\mathbf r}_{c1}|^2 = a_1^2\dot\theta_1^2(\cos^2\theta_1 + \sin^2\theta_1) = a_1^2\dot\theta_1^2$ and

$$ T_1 = \tfrac12\,(m_1a_1^2 + I_1)\,\dot\theta_1^2 . \tag{1.3} $$

For a uniform rod $m_1a_1^2 + I_1 = m_1l_1^2/4 + m_1l_1^2/12 = m_1l_1^2/3$, the moment of inertia of a rod about its end, as
it must be: the upper rod simply turns about the pin.

**Lower rod.** Its centre moves for two reasons, and this is where the leg's backward pull is born. The elbow carries it
along, and the lower rod turns about the elbow:

$$ \dot{\mathbf r}_{c2} = l_1\dot\theta_1\begin{pmatrix}\cos\theta_1\\ -\sin\theta_1\end{pmatrix} + a_2\dot\theta_2\begin{pmatrix}\cos\theta_2\\ -\sin\theta_2\end{pmatrix}. $$

Square it. The two squares give $l_1^2\dot\theta_1^2$ and $a_2^2\dot\theta_2^2$ as before. The cross term is twice the scalar
product of the two arrows:

$$ 2\,l_1a_2\,\dot\theta_1\dot\theta_2\,(\cos\theta_1\cos\theta_2 + \sin\theta_1\sin\theta_2) = 2\,l_1a_2\,\dot\theta_1\dot\theta_2\cos(\theta_1 - \theta_2), $$

by the addition formula $\cos(\theta_1 - \theta_2) = \cos\theta_1\cos\theta_2 + \sin\theta_1\sin\theta_2$. So

$$ T_2 = \tfrac12 m_2\big(l_1^2\dot\theta_1^2 + a_2^2\dot\theta_2^2 + 2l_1a_2\cos\Delta\,\dot\theta_1\dot\theta_2\big) + \tfrac12 I_2\dot\theta_2^2 , \tag{1.4} $$

where $\cos(\theta_1 - \theta_2) = \cos\Delta$ because the cosine is even.

**Together.** Add (1.3) and (1.4) and sort by $\dot\theta_1^2$, $\dot\theta_2^2$ and $\dot\theta_1\dot\theta_2$:

$$ T = \tfrac12 A\,\dot\theta_1^2 + \tfrac12 B\,\dot\theta_2^2 + C\cos\Delta\;\dot\theta_1\dot\theta_2 ,\qquad
A = m_1a_1^2 + I_1 + m_2l_1^2,\quad B = m_2a_2^2 + I_2,\quad C = m_2\,l_1a_2 . \tag{1.5} $$

Each of the three numbers is an inertia, in $\mathrm{kg\,m^2}$. $A$ is the upper rod turning about the pin, carrying the
lower rod's whole mass at its end. $B$ is the lower rod turning about the elbow. $C$, the **tie**, exists only because the
lower rod hangs from a moving point; it is the only term that mixes the two rods. For the equal rods

$$ A = \tfrac14 + \tfrac1{12} + 1 = \tfrac43,\qquad B = \tfrac14 + \tfrac1{12} = \tfrac13,\qquad C = 1\cdot1\cdot\tfrac12 = \tfrac12\ \ \mathrm{kg\,m^2}. $$

In matrix form $T = \tfrac12\dot{\boldsymbol\theta}^{\mathsf T}M(\Delta)\,\dot{\boldsymbol\theta}$ with the **mass matrix**

$$ M(\Delta) = \begin{pmatrix} A & C\cos\Delta\\ C\cos\Delta & B\end{pmatrix}. \tag{1.6} $$

## 1.5 The energy of height

The potential energy of each rod is its weight times the height of its centre, $m_i g\,h_{ci} = -m_i g\,y_{ci}$. From (1.1),

$$ V = -m_1 g\,a_1\cos\theta_1 - m_2 g\,(l_1\cos\theta_1 + a_2\cos\theta_2) = -U_1\cos\theta_1 - U_2\cos\theta_2 ,\qquad
U_1 = g\,(m_1a_1 + m_2l_1),\quad U_2 = g\,m_2a_2 . \tag{1.7} $$

For the equal rods $U_1 = 9.8\times1.5 = 14.7\ \mathrm J$ and $U_2 = 9.8\times0.5 = 4.9\ \mathrm J$. The upper angle counts three
times as much because turning the upper rod lifts the lower rod too. Hanging still, $V = -(U_1 + U_2) = -19.6\ \mathrm J$.
Raising a rod from straight down to straight up changes $\cos\theta_i$ from $+1$ to $-1$ and costs $2U_i$: the 9.8 J and
29.4 J of the eye's thresholds in chapter 6.

## 1.6 One function for the whole motion

The **Lagrangian** is the energy of motion minus the energy of height,

$$ \mathcal L(\theta_1, \theta_2, \dot\theta_1, \dot\theta_2) = T - V
= \tfrac12 A\,\dot\theta_1^2 + \tfrac12 B\,\dot\theta_2^2 + C\cos\Delta\,\dot\theta_1\dot\theta_2 + U_1\cos\theta_1 + U_2\cos\theta_2 . \tag{1.8} $$

Hamilton's principle [source] says the real motion between two given poses at two given times makes the integral
$\int\mathcal L\,dt$ stationary, and this is equivalent to one equation per angle, the Euler–Lagrange equation

$$ \frac{d}{dt}\frac{\partial\mathcal L}{\partial\dot\theta_i} = \frac{\partial\mathcal L}{\partial\theta_i}\qquad(i = 1, 2). \tag{1.9} $$

The rods' constraint forces at the pins do no work in any motion the pins allow, so they never appear: this is why two
angles, not four coordinates and two unknown forces, are enough.

## 1.7 The momenta, and what they mean

The **momentum conjugate** to an angle is $p_i = \partial\mathcal L/\partial\dot\theta_i$. From (1.8),

$$ p_1 = A\,\dot\theta_1 + C\cos\Delta\,\dot\theta_2 ,\qquad p_2 = C\cos\Delta\,\dot\theta_1 + B\,\dot\theta_2 ,\qquad
\text{that is}\quad \mathbf p = M(\Delta)\,\dot{\boldsymbol\theta}. \tag{1.10} $$

They are angular momenta, measured in $\mathrm{kg\,m^2/s}$. To see which, take the angular momentum of each rod about a
point $O$: $\ell = I\dot\theta + m\,(\mathbf r_c - \mathbf r_O)\times\dot{\mathbf r}_c$, the turning about the centre plus the
centre's motion seen from $O$. In the plane, $\mathbf u\times\mathbf v$ is the single number $u_xv_y - u_yv_x$; with
$\mathbf e_i = (\sin\theta_i, \cos\theta_i)$ and $\mathbf e_i' = (\cos\theta_i, -\sin\theta_i)$ one finds
$\mathbf e_i\times\mathbf e_j' = -\cos(\theta_i - \theta_j)$, the same sign for every pair, which we absorb by counting angular
momentum positive in the sense of increasing $\theta$.

*The lower rod about the elbow.* $\mathbf r_{c2} - \mathbf r_e = a_2\mathbf e_2$ and $\dot{\mathbf r}_{c2} = l_1\dot\theta_1\mathbf e_1' + a_2\dot\theta_2\mathbf e_2'$, so
$\ell_2 = I_2\dot\theta_2 + m_2a_2(a_2\dot\theta_2 + l_1\dot\theta_1\cos\Delta) = B\dot\theta_2 + C\cos\Delta\,\dot\theta_1 = p_2$.

*Both rods about the fixed pin.* The upper rod gives $(m_1a_1^2 + I_1)\dot\theta_1$. The lower rod gives
$I_2\dot\theta_2 + m_2(l_1\mathbf e_1 + a_2\mathbf e_2)\times(l_1\dot\theta_1\mathbf e_1' + a_2\dot\theta_2\mathbf e_2')
= I_2\dot\theta_2 + m_2\big(l_1^2\dot\theta_1 + a_2^2\dot\theta_2 + l_1a_2\cos\Delta\,(\dot\theta_1 + \dot\theta_2)\big)$.
Adding and comparing with (1.5),

$$ L \equiv p_1 + p_2 = \text{the angular momentum of the whole pendulum about the fixed pin}, \qquad p_2 = \text{that of the lower rod about the elbow}. \tag{1.11} $$

This is the leg again. Snap the shin, $\mathbf p = (0, p_2)$: the shin gains angular momentum about the knee, and the thigh must
start moving to make the bookkeeping of (1.10) come out. Section 1.10 puts a number on it.

## 1.8 From momenta back to speeds

To write the motion in momenta we must solve (1.10) for the speeds. A 2 × 2 matrix is inverted by swapping the diagonal,
changing the sign off it, and dividing by the determinant:

$$ \dot{\boldsymbol\theta} = M^{-1}\mathbf p ,\qquad
M^{-1} = \frac{1}{D}\begin{pmatrix} B & -C\cos\Delta\\ -C\cos\Delta & A\end{pmatrix},\qquad D = AB - C^2\cos^2\Delta . \tag{1.12} $$

**$D$ is never zero.** Multiply out $AB - C^2$ with (1.5): $AB = (m_1a_1^2 + I_1)B + m_2l_1^2(m_2a_2^2 + I_2)$, and subtracting
$C^2 = m_2^2l_1^2a_2^2$ leaves

$$ AB - C^2 = (m_1a_1^2 + I_1)\,B + m_2\,l_1^2\,I_2 > 0 , $$

a sum of positive terms for any real rods. Since $\cos^2\Delta \le 1$, $D \ge AB - C^2 > 0$ in every pose. For the equal rods
$AB - C^2 = \tfrac49 - \tfrac14 = \tfrac{7}{36}\ \mathrm{kg^2m^4}$. Physically: no motion of the rods has zero kinetic energy, so
the speeds are always fixed by the momenta.

## 1.9 The Hamiltonian and Hamilton's equations

The **Hamiltonian** is $H = \mathbf p\cdot\dot{\boldsymbol\theta} - \mathcal L$ written in $(\boldsymbol\theta, \mathbf p)$. With
$\mathbf p = M\dot{\boldsymbol\theta}$, $\mathbf p\cdot\dot{\boldsymbol\theta} = \dot{\boldsymbol\theta}^{\mathsf T}M\dot{\boldsymbol\theta} = 2T$, so
$H = 2T - (T - V) = T + V$, the total energy. In momenta, $T = \tfrac12\dot{\boldsymbol\theta}^{\mathsf T}M\dot{\boldsymbol\theta} = \tfrac12\mathbf p^{\mathsf T}M^{-1}\mathbf p$, and with (1.12)

$$ H(\boldsymbol\theta, \mathbf p) = \frac{B\,p_1^2 - 2C\cos\Delta\,p_1p_2 + A\,p_2^2}{2\,(AB - C^2\cos^2\Delta)} - U_1\cos\theta_1 - U_2\cos\theta_2 . \tag{1.13} $$

Hamilton's equations [source] replace the two second-order equations (1.9) by four first-order ones,

$$ \dot\theta_i = \frac{\partial H}{\partial p_i},\qquad \dot p_i = -\frac{\partial H}{\partial\theta_i}. \tag{1.14} $$

Four first-order equations need four starting numbers, $(\theta_1, \theta_2, p_1, p_2)$: that is the **state**.

**The first pair.** $\partial(\tfrac12\mathbf p^{\mathsf T}M^{-1}\mathbf p)/\partial\mathbf p = M^{-1}\mathbf p$, because $M^{-1}$ is symmetric; so the first pair
of (1.14) is (1.12) again, nothing new: the speeds are the momenta divided by the inertia.

**The second pair.** Differentiating (1.13) in $\theta_i$ at fixed $\mathbf p$ is untidy, because $\theta$ sits in $D$ too. A
short identity avoids it. Write $H(\boldsymbol\theta, \mathbf p) = \mathbf p\cdot\dot{\boldsymbol\theta}(\boldsymbol\theta, \mathbf p) - \mathcal L(\boldsymbol\theta, \dot{\boldsymbol\theta}(\boldsymbol\theta, \mathbf p))$ and differentiate in $\theta_i$:

$$ \frac{\partial H}{\partial\theta_i} = \mathbf p\cdot\frac{\partial\dot{\boldsymbol\theta}}{\partial\theta_i} - \frac{\partial\mathcal L}{\partial\theta_i} - \frac{\partial\mathcal L}{\partial\dot{\boldsymbol\theta}}\cdot\frac{\partial\dot{\boldsymbol\theta}}{\partial\theta_i} = -\frac{\partial\mathcal L}{\partial\theta_i}, $$

since $\partial\mathcal L/\partial\dot{\boldsymbol\theta} = \mathbf p$ cancels the first term. So $\dot p_i = \partial\mathcal L/\partial\theta_i$, computed
at fixed speeds. In (1.8) the angles appear in $\cos\Delta$ and in $V$. With $\Delta = \theta_2 - \theta_1$,
$\partial\cos\Delta/\partial\theta_1 = \sin\Delta$ and $\partial\cos\Delta/\partial\theta_2 = -\sin\Delta$; and
$\partial(U_i\cos\theta_i)/\partial\theta_i = -U_i\sin\theta_i$. Therefore

$$ \boxed{\;\dot\theta_1 = \frac{Bp_1 - C\cos\Delta\,p_2}{D},\quad \dot\theta_2 = \frac{Ap_2 - C\cos\Delta\,p_1}{D},\quad
\dot p_1 = +C\sin\Delta\,\dot\theta_1\dot\theta_2 - U_1\sin\theta_1,\quad \dot p_2 = -C\sin\Delta\,\dot\theta_1\dot\theta_2 - U_2\sin\theta_2\;} \tag{1.15} $$

with the speeds on the right taken from the first two. These are the equations every picture on this page integrates
(equation (3) of the live page).

**Why it holds, in one sentence.** The pins do no work and gravity has a potential, so the whole motion is fixed by the one
energy function (1.8), and (1.15) is nothing but "momentum changes at the rate of the torque" for each angle, the torque
including the push each rod gets from the other through the moving elbow.

## 1.10 Checks

*Units.* $p^2/(\mathrm{kg\,m^2})$ is $\mathrm{kg\,m^2/s^2} = \mathrm J$, so (1.13) is an energy; $C\,\dot\theta_1\dot\theta_2$ and $U_i$ are
torques in $\mathrm{N\,m}$, so $\dot p_i$ is in $\mathrm{kg\,m^2/s^2}$, as a rate of change of angular momentum must be.

*Energy is kept.* Along (1.14),
$\dot H = \sum_i(\partial_{\theta_i}H\,\dot\theta_i + \partial_{p_i}H\,\dot p_i) = \sum_i(\partial_{\theta_i}H\,\partial_{p_i}H - \partial_{p_i}H\,\partial_{\theta_i}H) = 0.$

*Only gravity turns the whole pendulum.* Add the last two equations of (1.15): the $C$ terms cancel, and
$\dot L = \dot p_1 + \dot p_2 = -U_1\sin\theta_1 - U_2\sin\theta_2$, the torque of the two weights about the pin. With $g = 0$,
$L$ is kept; chapter 9 is built on this.

*No tie, no coupling.* With $C = 0$ (which needs $a_2 = 0$, a lower rod hung at its middle, and then also $U_2 = 0$), (1.15)
splits into a plain pendulum, $\dot\theta_1 = p_1/A$, $\dot p_1 = -U_1\sin\theta_1$, and a free spinner, $\dot p_2 = 0$.

## 1.11 The strike

A hammer blow on a hanging rod lasts about a millisecond. In that time the rod cannot turn noticeably, but its speed jumps.
You know this from a door: push it at the handle and it swings easily; push it the same way next to the hinge and it barely
moves. Where the blow lands decides how much turning it buys.

Add a force $\mathbf F(t)$ acting on one point $\mathbf r_P(\boldsymbol\theta)$ of the pendulum. Its work in a small change of
the angles is $\mathbf F\cdot\delta\mathbf r_P = \sum_i(\mathbf F\cdot\partial\mathbf r_P/\partial\theta_i)\,\delta\theta_i$, so it adds the
**generalised force** $Q_i = \mathbf F\cdot\partial\mathbf r_P/\partial\theta_i$ to the right of (1.9): $\dot p_i = \partial\mathcal L/\partial\theta_i + Q_i$.
Integrate over the blow, from $0$ to $\varepsilon$:

$$ p_i(\varepsilon) - p_i(0) = \int_0^\varepsilon\frac{\partial\mathcal L}{\partial\theta_i}\,dt + \int_0^\varepsilon Q_i\,dt . $$

The first integral is a bounded quantity times $\varepsilon$ and vanishes as $\varepsilon\to0$. In the second the angles, and so
$\partial\mathbf r_P/\partial\theta_i$, do not change during the blow. With the impulse $\hat{\mathbf J} = \int\mathbf F\,dt$ (in N·s):

$$ \Delta p_i = \hat{\mathbf J}\cdot\frac{\partial\mathbf r_P}{\partial\theta_i}. \tag{1.16} $$

A sideways blow, $\hat{\mathbf J} = (\hat J, 0)$, on the hanging pendulum ($\theta_1 = \theta_2 = 0$, so every $\cos\theta_i = 1$):

- on the upper rod at the distance $r$ below the pin, $x_P = r\sin\theta_1$: $\Delta\mathbf p = (\hat J r,\ 0)$;
- on the lower rod at the distance $r$ below the elbow, $x_P = l_1\sin\theta_1 + r\sin\theta_2$: $\Delta\mathbf p = (\hat J l_1,\ \hat J r)$.

The second blow changes $p_1$ too, because moving a point of the lower rod sideways also swings the upper rod. Two blows
reach any $(p_1, p_2)$. So $p_1$ and $p_2$ are not abstract: they say how hard, and where, the hanging pendulum was hit.

**The energy a strike gives.** Hanging, $\Delta = 0$ and $\cos\Delta = 1$, so $M$ is the fixed matrix
$M_0 = \bigl(\begin{smallmatrix}A & C\\ C & B\end{smallmatrix}\bigr)$ and $V = -(U_1 + U_2)$. The strike adds the kinetic energy

$$ K(p_1, p_2) = \tfrac12\mathbf p^{\mathsf T}M_0^{-1}\mathbf p = \frac{B\,p_1^2 - 2C\,p_1p_2 + A\,p_2^2}{2(AB - C^2)} . \tag{1.17} $$

For the equal rods, $2(AB - C^2) = \tfrac{7}{18}$, so dividing each coefficient by it,

$$ K = \tfrac{18}{7}\Big(\tfrac13p_1^2 - p_1p_2 + \tfrac43p_2^2\Big) = \tfrac67\,p_1^2 - \tfrac{18}{7}\,p_1p_2 + \tfrac{24}{7}\,p_2^2\quad(\mathrm J,\ p\ \text{in}\ \mathrm{kg\,m^2/s}). \tag{1.18} $$

The cross term, $-\tfrac{18}{7}p_1p_2$, comes from the tie $C$ alone. It is why strikes of equal energy lie on a tilted
ellipse, the outline of the eye (chapter 7).

**Worked example.** Strike the hanging equal rods with $\mathbf p = (3.03,\ 4.03)\ \mathrm{kg\,m^2/s}$.

- Speeds, by (1.12) with $M_0^{-1} = \tfrac{36}{7}\bigl(\begin{smallmatrix}1/3 & -1/2\\ -1/2 & 4/3\end{smallmatrix}\bigr)$:
  $\dot\theta_1 = \tfrac{36}{7}(1.010 - 2.015) = -5.17\ \mathrm{rad/s}$ and $\dot\theta_2 = \tfrac{36}{7}(-1.515 + 5.373) = 19.84\ \mathrm{rad/s}$.
  The upper rod starts **backwards**, though both momenta are positive: the leg's backward pull, measured.
- Energy, by (1.18): $\tfrac67(9.181) - \tfrac{18}{7}(12.211) + \tfrac{24}{7}(16.241) = 7.87 - 31.40 + 55.68 = 32.15\ \mathrm J$.
- Check by the other route, $K = \tfrac12\,\mathbf p\cdot\dot{\boldsymbol\theta} = \tfrac12(3.03\times(-5.17) + 4.03\times19.84) = \tfrac12(-15.66 + 79.96) = 32.15\ \mathrm J$. Same number.
- The total energy just after the strike is $E = K + V = 32.15 - 19.6 = 12.55\ \mathrm J$.

> **Key result.** Two rods, two angles: $T$ (1.5) with the three inertias $A$, $B$ and the tie $C$; $V$ (1.7) with $U_1$,
> $U_2$; Hamilton's equations (1.15), four first-order equations for the state $(\theta_1, \theta_2, p_1, p_2)$. The momenta
> are angular momenta: $p_1 + p_2$ about the pin, $p_2$ of the lower rod about the elbow. A strike changes only the momenta,
> by (1.16), and gives the energy (1.17); for equal rods $K = \tfrac67p_1^2 - \tfrac{18}{7}p_1p_2 + \tfrac{24}{7}p_2^2$.

### Problems

1. A point mass $m$ on a massless rod is the limit $I_i \to 0$, $a_i = l_i$. Write $A$, $B$, $C$, $U_1$, $U_2$ for two equal
   point masses and check $AB - C^2 > 0$.
2. Show from (1.16) that a pair of equal and opposite blows on the lower rod, a distance $d$ apart (a couple), changes $p_2$
   by $\hat J d$ in size and $p_1$ by nothing. Why does it still set the upper rod moving?
3. Snap the shin: $\mathbf p = (0,\ 1)\ \mathrm{kg\,m^2/s}$. Find $\dot\theta_1$, $\dot\theta_2$, the sideways speed of the elbow and
   of the tip, and the energy given. (Answers on the live page: $-2.57$ and $6.86\ \mathrm{rad/s}$; $-2.57$ and $+4.29\ \mathrm{m/s}$.)

---

## Notes on the sample (for Numa)

- What changed against today's section 2: the energies are derived, not stated (1.1–1.7); the Lagrangian appears here, not
  in Part IV; the momenta are shown to be angular momenta (1.11), which sections 6, 8 and 29 use without proof; the
  inversion of $M$ and the positivity of $AB - C^2$ are shown; the step from $H$ to (1.15) is shown with the identity
  $\partial H/\partial\theta = -\partial\mathcal L/\partial\theta$; the strike rule is derived from the generalised impulse; a worked
  example is checked two ways.
- Length: about 2 400 words against about 600 today. Opinion: worth it here, because chapters 2 to 21 then cite (1.15),
  (1.16) and (1.17) instead of restating the model four times (audit 1.4).
- Under ★ (skippable) in the final version: 1.7 (the angular-momentum proof) and the identity in 1.9.
