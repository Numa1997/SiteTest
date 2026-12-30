```
Chapter 01 · The machine · Part 1
Draws on: page sections 2 (first half), 27 (51)–(54), 44 ("the mirror"); sample-machine.md (approved draft)
Fixes: audit §1.3 (T, V, ℒ, H not derived), audit sec. 2 (S, J, U codes), audit §1.10.2 and derivation-check 2.6.3
       (fixed set of the reversal is four planes, not one), derivation-check §5 (the sample's "[source]" places and
       its one wording point)
Provides anchors: (1.1)–(1.18) as in the sample; (1.19) 1:mirror; (1.20) 1:reversal
Notation added: none. τ (motor torque at the upper pin) is used once, in the ★ box of §1.12, with the meaning
       notation.md gives it for chapter 14.
Open: none in the physics. Changes against the sample: D → det M(Δ); ε → t_b; V = 0 hanging in (1.7), (1.8), (1.13),
       §1.5 and the worked example; sources filled in; §1.12 (symmetries) and the motor box added.
Cold read (12 Dec): König named as our name for Tong's (3.30) split; the ★ passages of §1.7 and §1.9 now end visibly, and
       ṗ_i = ∂ℒ/∂θ_i is stated outside the ★; the 32.15 J sentence says "or … but not both at once"; check tags moved from
       the problems to Data note 1; problems 2 and 4 have answers; Tong chapters 2, 3, 4 reread (section and equation
       numbers confirmed), source line updated.
```

# 1 The machine

## 1.1 The picture

Stand on one leg and swing the other. Your thigh turns about the hip, your shin about the knee. Let the leg hang loose and
give it a small push: thigh and shin sway together, and after a while the sway passes back and forth between them. Now snap
the shin forward hard, as in a kick. You feel the thigh pulled backwards at the hip in the same instant. Nothing pushed the
thigh. It moved because the shin hangs from the knee, and the knee is the end of the thigh.

A double pendulum is that leg, made of two stiff rods and two frictionless hinges. Our aim in this chapter is to turn what
you just felt into equations. It turns out that everything later in this story, the eye, the butterflies, the parting twins,
follows from one function of the two angles and their rates, and we build that function from nothing but the positions of the
two rods.

## 1.2 The model

Two rigid uniform rods move in a vertical plane. The upper rod hangs from a fixed pin; the lower rod hangs from a second pin
at the lower end of the upper rod, the **elbow**. The pins have no friction, the air has no drag, and gravity is uniform,
$g = 9.8\ \mathrm{m/s^2}$, pointing down.

Rod $i$ ($i = 1$ upper, $2$ lower) has **mass** $m_i$ and **length** $l_i$. Its **centre of mass** lies at the distance $a_i$
below its own upper pin, and $I_i$ is its **moment of inertia** about that centre. For a uniform rod $a_i = l_i/2$ and
$I_i = m_i l_i^2/12$ [Tong, *Classical Dynamics*, §3.2, eq. (3.23)]. The default is two equal rods, $m_i = 1\ \mathrm{kg}$ and
$l_i = 1\ \mathrm m$; every formula is written first for any rods.

The **pose** is fixed by two angles, $\theta_1$ and $\theta_2$, each the angle of a rod from straight down, positive when the rod
swings to the right (the same sense for both). The **bend of the elbow** is $\Delta = \theta_2 - \theta_1$: zero when the arm is
straight, $\pi$ when the lower rod is folded back along the upper one.

We put the origin at the fixed pin, $x$ to the right and $y$ **downwards**, so that a hanging rod points along $+y$. The
**height** of a point is $h = -y$.

## 1.3 Where the parts are

The centre of the upper rod sits $a_1$ along that rod; the elbow sits $l_1$ along it; the centre of the lower rod sits a
further $a_2$ along the lower rod:

$$
\mathbf r_{c1} = a_1\begin{pmatrix}\sin\theta_1\\ \cos\theta_1\end{pmatrix},\qquad
\mathbf r_{e} = l_1\begin{pmatrix}\sin\theta_1\\ \cos\theta_1\end{pmatrix},\qquad
\mathbf r_{c2} = l_1\begin{pmatrix}\sin\theta_1\\ \cos\theta_1\end{pmatrix} + a_2\begin{pmatrix}\sin\theta_2\\ \cos\theta_2\end{pmatrix}. \tag{1.1}
$$

## 1.4 The energy of motion

A rigid body's kinetic energy is the energy of its centre moving plus the energy of its turning about the centre. Tong
derives this split and concludes that "the dynamics separates into the motion of the centre of mass … together with
rotation about the centre of mass" [Tong, *Classical Dynamics*, §3.3, eq. (3.30)]; the split is usually called König's
theorem, a name Tong does not use. For a rod turning in the plane at the rate $\dot\theta_i$,

$$ T_i = \tfrac12 m_i\,|\dot{\mathbf r}_{ci}|^2 + \tfrac12 I_i\,\dot\theta_i^2 . \tag{1.2} $$

**Upper rod.** Differentiate $\mathbf r_{c1}$ in time: $\dot{\mathbf r}_{c1} = a_1\dot\theta_1(\cos\theta_1,\ -\sin\theta_1)$, so
$|\dot{\mathbf r}_{c1}|^2 = a_1^2\dot\theta_1^2(\cos^2\theta_1 + \sin^2\theta_1) = a_1^2\dot\theta_1^2$ and

$$ T_1 = \tfrac12\,(m_1a_1^2 + I_1)\,\dot\theta_1^2 . \tag{1.3} $$

For a uniform rod $m_1a_1^2 + I_1 = m_1l_1^2/4 + m_1l_1^2/12 = m_1l_1^2/3$, the moment of inertia of a rod about its end, as it
must be: the upper rod simply turns about the pin.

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
lower rod's whole mass at its end. $B$ is the lower rod turning about the elbow. $C$, **the tie**, exists only because the
lower rod hangs from a moving point; it is the only term that mixes the two rods. For the equal rods

$$ A = \tfrac14 + \tfrac1{12} + 1 = \tfrac43,\qquad B = \tfrac14 + \tfrac1{12} = \tfrac13,\qquad C = 1\cdot1\cdot\tfrac12 = \tfrac12\ \ \mathrm{kg\,m^2}. $$

In matrix form $T = \tfrac12\dot{\boldsymbol\theta}^{\mathsf T}M(\Delta)\,\dot{\boldsymbol\theta}$ with the **mass matrix**

$$ M(\Delta) = \begin{pmatrix} A & C\cos\Delta\\ C\cos\Delta & B\end{pmatrix}. \tag{1.6} $$

The same form, with the same three inertias under other names, is the starting point of Heyl's study of this pendulum
[Heyl, *The Double Pendulum Fractal*, 2008, eq. 4] and of Dullin's [Dullin 1994, eqs. (1)–(2), where $M_1 = A$, $M_2 = B$,
and the tie is also called $C$].

## 1.5 The energy of height

The potential energy of each rod is its weight times the height of its centre above some fixed level. We choose the level so
that **the energy of height is zero when both rods hang straight down**. The centre of rod 1 is lower than the pin by
$a_1\cos\theta_1$ and so higher than its hanging place by $a_1(1 - \cos\theta_1)$; the centre of rod 2 is higher than its hanging
place by $l_1(1 - \cos\theta_1) + a_2(1 - \cos\theta_2)$. Multiply by the weights $m_ig$ and add:

$$ V = m_1 g\,a_1(1 - \cos\theta_1) + m_2 g\,\big(l_1(1 - \cos\theta_1) + a_2(1 - \cos\theta_2)\big) = U_1(1 - \cos\theta_1) + U_2(1 - \cos\theta_2) ,\qquad
U_1 = g\,(m_1a_1 + m_2l_1),\quad U_2 = g\,m_2a_2 . \tag{1.7} $$

For the equal rods $U_1 = 9.8\times1.5 = 14.7\ \mathrm J$ and $U_2 = 9.8\times0.5 = 4.9\ \mathrm J$. The upper angle counts three
times as much because turning the upper rod lifts the lower rod too. Hanging still, $V = 0$. Raising rod $i$ from straight
down to straight up changes $\cos\theta_i$ from $+1$ to $-1$, so $1 - \cos\theta_i$ from 0 to 2, and costs $2U_i$: 9.8 J for the
lower rod, 29.4 J for the upper one, 39.2 J for both. These are the eye's thresholds of chapter 6. Dullin writes the
height energy of the same pendulum in exactly this form, $V_i(1 - \cos\varphi_i)$ [Dullin 1994, eq. (1)].

Any other choice of the level adds a constant to $V$. A constant does not change any force, because forces come from
derivatives of $V$ (§1.6). This choice makes the energy of the hanging pendulum zero, so the energy of a struck pendulum is
the energy of the strike alone (§1.11).

## 1.6 One function for the whole motion

The **Lagrangian** is the energy of motion minus the energy of height,

$$ \mathcal L(\theta_1, \theta_2, \dot\theta_1, \dot\theta_2) = T - V
= \tfrac12 A\,\dot\theta_1^2 + \tfrac12 B\,\dot\theta_2^2 + C\cos\Delta\,\dot\theta_1\dot\theta_2 - U_1(1 - \cos\theta_1) - U_2(1 - \cos\theta_2) . \tag{1.8} $$

Hamilton's principle says that the real motion between two given poses at two given times makes the integral
$\int\mathcal L\,dt$ stationary, and that this is equivalent to one equation per angle, the Euler–Lagrange equation
[Tong, *Classical Dynamics*, §2.1, "The principle of least action"]:

$$ \frac{d}{dt}\frac{\partial\mathcal L}{\partial\dot\theta_i} = \frac{\partial\mathcal L}{\partial\theta_i}\qquad(i = 1, 2). \tag{1.9} $$

The rods' constraint forces at the pins do no work in any motion the pins allow, so they never appear: this is why two
angles, not four coordinates and two unknown forces, are enough. The constants $-U_1 - U_2$ hidden in (1.8) drop out of
$\partial\mathcal L/\partial\theta_i$, which is why the choice of the zero of $V$ changes nothing in the motion.

## 1.7 The momenta, and what they mean

The **momentum conjugate** to an angle is $p_i = \partial\mathcal L/\partial\dot\theta_i$. From (1.8),

$$ p_1 = A\,\dot\theta_1 + C\cos\Delta\,\dot\theta_2 ,\qquad p_2 = C\cos\Delta\,\dot\theta_1 + B\,\dot\theta_2 ,\qquad
\text{that is}\quad \mathbf p = M(\Delta)\,\dot{\boldsymbol\theta}. \tag{1.10} $$

They are angular momenta, measured in $\mathrm{kg\,m^2/s}$. Which ones is shown in the ★ paragraph below; the result is
(1.11).

★ *The proof.* The angular momentum of a rigid body about a point $O$ is the turning about its centre plus the motion of the
centre seen from $O$, $\ell = I\dot\theta + m\,(\mathbf r_c - \mathbf r_O)\times\dot{\mathbf r}_c$ (the turning part is Tong's
$\mathbf L = I\boldsymbol\omega$ about the centre [*Classical Dynamics*, §3.2.2, eq. (3.27)]; the second term is the centre's motion,
split off as in (1.2)). In the plane, $\mathbf u\times\mathbf v$ is the single number $u_xv_y - u_yv_x$; with
$\mathbf e_i = (\sin\theta_i, \cos\theta_i)$ and $\mathbf e_i' = (\cos\theta_i, -\sin\theta_i)$ one finds
$\mathbf e_i\times\mathbf e_j' = -\cos(\theta_i - \theta_j)$, the same sign for every pair, which we absorb by counting angular
momentum positive in the sense of increasing $\theta$.

*The lower rod about the elbow.* $\mathbf r_{c2} - \mathbf r_e = a_2\mathbf e_2$ and $\dot{\mathbf r}_{c2} = l_1\dot\theta_1\mathbf e_1' + a_2\dot\theta_2\mathbf e_2'$, so
$\ell_2 = I_2\dot\theta_2 + m_2a_2(a_2\dot\theta_2 + l_1\dot\theta_1\cos\Delta) = B\dot\theta_2 + C\cos\Delta\,\dot\theta_1 = p_2$.

*Both rods about the fixed pin.* The upper rod gives $(m_1a_1^2 + I_1)\dot\theta_1$. The lower rod gives
$I_2\dot\theta_2 + m_2(l_1\mathbf e_1 + a_2\mathbf e_2)\times(l_1\dot\theta_1\mathbf e_1' + a_2\dot\theta_2\mathbf e_2')
= I_2\dot\theta_2 + m_2\big(l_1^2\dot\theta_1 + a_2^2\dot\theta_2 + l_1a_2\cos\Delta\,(\dot\theta_1 + \dot\theta_2)\big)$.
Adding and comparing with (1.5) gives the sum $p_1 + p_2$. *(End of ★.)*

$$ L \equiv p_1 + p_2 = \text{the angular momentum of the whole pendulum about the fixed pin}, \qquad p_2 = \text{that of the lower rod about the elbow}. \tag{1.11} $$

This is the leg again. Snap the shin, $\mathbf p = (0, p_2)$: the shin gains angular momentum about the knee, and the thigh must
start moving to make the bookkeeping of (1.10) come out. Section 1.11 puts a number on it.

## 1.8 From momenta back to speeds

To write the motion in momenta we must solve (1.10) for the speeds. A 2 × 2 matrix is inverted by swapping the diagonal,
changing the sign off it, and dividing by the determinant:

$$ \dot{\boldsymbol\theta} = M^{-1}\mathbf p ,\qquad
M^{-1} = \frac{1}{\det M(\Delta)}\begin{pmatrix} B & -C\cos\Delta\\ -C\cos\Delta & A\end{pmatrix},\qquad \det M(\Delta) = AB - C^2\cos^2\Delta . \tag{1.12} $$

**$\det M(\Delta)$ is never zero.** Multiply out $AB - C^2$ with (1.5): $AB = (m_1a_1^2 + I_1)B + m_2l_1^2(m_2a_2^2 + I_2)$, and
subtracting $C^2 = m_2^2l_1^2a_2^2$ leaves

$$ AB - C^2 = (m_1a_1^2 + I_1)\,B + m_2\,l_1^2\,I_2 > 0 , $$

a sum of positive terms for any real rods. Since $\cos^2\Delta \le 1$, $\det M(\Delta) \ge AB - C^2 > 0$ in every pose. For the
equal rods $AB - C^2 = \tfrac49 - \tfrac14 = \tfrac{7}{36}\ \mathrm{kg^2m^4}$. Physically: no motion of the rods has zero kinetic
energy, so the speeds are always fixed by the momenta.

## 1.9 The Hamiltonian and Hamilton's equations

The **Hamiltonian** is $H = \mathbf p\cdot\dot{\boldsymbol\theta} - \mathcal L$ written in $(\boldsymbol\theta, \mathbf p)$
[Tong, *Classical Dynamics*, §4.1, the Legendre transform]. With $\mathbf p = M\dot{\boldsymbol\theta}$,
$\mathbf p\cdot\dot{\boldsymbol\theta} = \dot{\boldsymbol\theta}^{\mathsf T}M\dot{\boldsymbol\theta} = 2T$, so $H = 2T - (T - V) = T + V$, the total
energy. In momenta, $T = \tfrac12\dot{\boldsymbol\theta}^{\mathsf T}M\dot{\boldsymbol\theta} = \tfrac12\mathbf p^{\mathsf T}M^{-1}\mathbf p$, and with (1.12)

$$ H(\boldsymbol\theta, \mathbf p) = \frac{B\,p_1^2 - 2C\cos\Delta\,p_1p_2 + A\,p_2^2}{2\,(AB - C^2\cos^2\Delta)} + U_1(1 - \cos\theta_1) + U_2(1 - \cos\theta_2) . \tag{1.13} $$

Hamilton's equations replace the two second-order equations (1.9) by four first-order ones [Tong, *Classical Dynamics*,
§4.1; worked out for this pendulum in Heyl 2008, eqs. 5–10]:

$$ \dot\theta_i = \frac{\partial H}{\partial p_i},\qquad \dot p_i = -\frac{\partial H}{\partial\theta_i}. \tag{1.14} $$

Four first-order equations need four starting numbers, $(\theta_1, \theta_2, p_1, p_2)$: that is the **state**, written
$\mathbf z$.

**The first pair.** $\partial(\tfrac12\mathbf p^{\mathsf T}M^{-1}\mathbf p)/\partial\mathbf p = M^{-1}\mathbf p$, because $M^{-1}$ is symmetric; so the first pair
of (1.14) is (1.12) again, nothing new: the speeds are the momenta divided by the inertia.

**The second pair.** Differentiating (1.13) in $\theta_i$ at fixed $\mathbf p$ is untidy, because $\theta$ sits in
$\det M(\Delta)$ too. A short identity avoids it. Its result is all we need:
$$ \dot p_i = -\frac{\partial H}{\partial\theta_i}\Big|_{\mathbf p} = \frac{\partial\mathcal L}{\partial\theta_i}\Big|_{\dot{\boldsymbol\theta}} , $$
the rate of change of a momentum is the slope of the Lagrangian in its angle, taken at fixed speeds.

★ *The identity.* Write
$H(\boldsymbol\theta, \mathbf p) = \mathbf p\cdot\dot{\boldsymbol\theta}(\boldsymbol\theta, \mathbf p) - \mathcal L(\boldsymbol\theta, \dot{\boldsymbol\theta}(\boldsymbol\theta, \mathbf p))$ and differentiate in $\theta_i$:

$$ \frac{\partial H}{\partial\theta_i} = \mathbf p\cdot\frac{\partial\dot{\boldsymbol\theta}}{\partial\theta_i} - \frac{\partial\mathcal L}{\partial\theta_i} - \frac{\partial\mathcal L}{\partial\dot{\boldsymbol\theta}}\cdot\frac{\partial\dot{\boldsymbol\theta}}{\partial\theta_i} = -\frac{\partial\mathcal L}{\partial\theta_i}, $$

since $\partial\mathcal L/\partial\dot{\boldsymbol\theta} = \mathbf p$ cancels the first term. *(End of ★.)*

So we differentiate $\mathcal L$ at fixed speeds. In (1.8) the angles appear in $\cos\Delta$ and in $V$. With $\Delta = \theta_2 - \theta_1$,
$\partial\cos\Delta/\partial\theta_1 = \sin\Delta$ and $\partial\cos\Delta/\partial\theta_2 = -\sin\Delta$; and
$\partial V/\partial\theta_i = U_i\sin\theta_i$. Therefore

$$ \boxed{\;\dot\theta_1 = \frac{Bp_1 - C\cos\Delta\,p_2}{\det M(\Delta)},\quad \dot\theta_2 = \frac{Ap_2 - C\cos\Delta\,p_1}{\det M(\Delta)},\quad
\dot p_1 = +C\sin\Delta\,\dot\theta_1\dot\theta_2 - U_1\sin\theta_1,\quad \dot p_2 = -C\sin\Delta\,\dot\theta_1\dot\theta_2 - U_2\sin\theta_2\;} \tag{1.15} $$

with the speeds on the right taken from the first two. These are the equations every picture of the story integrates.

**Why it holds, in one sentence.** The pins do no work and gravity has a potential, so the whole motion is fixed by the one
energy function (1.8), and (1.15) is nothing but "momentum changes at the rate of the torque" for each angle, the torque
including the push each rod gets from the other through the moving elbow.

## 1.10 Checks

*Units.* $p^2/(\mathrm{kg\,m^2})$ is $\mathrm{kg\,m^2/s^2} = \mathrm J$, so (1.13) is an energy; $C\,\dot\theta_1\dot\theta_2$ and $U_i$ are
torques in $\mathrm{N\,m}$, so $\dot p_i$ is in $\mathrm{kg\,m^2/s^2}$, as a rate of change of angular momentum must be.

*Energy is kept.* Along (1.14),
$\dot H = \sum_i(\partial_{\theta_i}H\,\dot\theta_i + \partial_{p_i}H\,\dot p_i) = \sum_i(\partial_{\theta_i}H\,\partial_{p_i}H - \partial_{p_i}H\,\partial_{\theta_i}H) = 0.$
The value of $H$ along a motion is its **energy** $E$.

*Only gravity turns the whole pendulum.* Add the last two equations of (1.15): the $C$ terms cancel, and
$\dot L = \dot p_1 + \dot p_2 = -U_1\sin\theta_1 - U_2\sin\theta_2$, the torque of the two weights about the pin. With $g = 0$,
$L$ is kept; chapter 9 is built on this. Rafat, Wheatland and Bedding make the same observation for their pendulum of plates:
without gravity "there is no torque" and the total angular momentum is conserved [Rafat et al. 2009, §III.B].

*No tie, no coupling.* With $C = 0$ (which needs $a_2 = 0$, a lower rod hung at its middle, and then also $U_2 = 0$), (1.15)
splits into a plain pendulum, $\dot\theta_1 = p_1/A$, $\dot p_1 = -U_1\sin\theta_1$, and a free spinner, $\dot p_2 = 0$. Dullin
lists the same two limits, $g = 0$ and $C = 0$, as the cases in which the double pendulum can be solved
[Dullin 1994, §2].

## 1.11 The strike

A hammer blow on a hanging rod lasts about a millisecond. In that time the rod cannot turn noticeably, but its speed jumps.
You know this from a door: push it at the handle and it swings easily; push it the same way next to the hinge and it barely
moves. Where the blow lands decides how much turning it buys.

Add a force $\mathbf F(t)$ acting on one point $\mathbf r_P(\boldsymbol\theta)$ of the pendulum. Its work in a small change of
the angles is $\mathbf F\cdot\delta\mathbf r_P = \sum_i(\mathbf F\cdot\partial\mathbf r_P/\partial\theta_i)\,\delta\theta_i$, so it adds the
**generalised force** $Q_i = \mathbf F\cdot\partial\mathbf r_P/\partial\theta_i$ to the right of (1.9): $\dot p_i = \partial\mathcal L/\partial\theta_i + Q_i$.
Integrate over the blow, which lasts from $0$ to $t_b$:

$$ p_i(t_b) - p_i(0) = \int_0^{t_b}\frac{\partial\mathcal L}{\partial\theta_i}\,dt + \int_0^{t_b} Q_i\,dt . $$

The first integral is a bounded quantity times $t_b$ and vanishes as $t_b\to0$. In the second the angles, and so
$\partial\mathbf r_P/\partial\theta_i$, change during the blow by an amount that also vanishes with $t_b$, because the speeds stay
bounded while the momenta jump by a finite amount. In the limit $\partial\mathbf r_P/\partial\theta_i$ can be taken out of the
integral. With the **impulse** $\hat{\mathbf J} = \int\mathbf F\,dt$ (in N·s):

$$ \Delta p_i = \hat{\mathbf J}\cdot\frac{\partial\mathbf r_P}{\partial\theta_i}. \tag{1.16} $$

This is the impulsive form of Lagrange's equations [Cline, *Variational Principles in Classical Mechanics*, LibreTexts,
§6.12 "Impulsive forces", eq. 6.79].

A sideways blow, $\hat{\mathbf J} = (\hat J, 0)$, on the hanging pendulum ($\theta_1 = \theta_2 = 0$, so every $\cos\theta_i = 1$):

- on the upper rod at the distance $r$ below the pin, $x_P = r\sin\theta_1$: $\Delta\mathbf p = (\hat J r,\ 0)$;
- on the lower rod at the distance $r$ below the elbow, $x_P = l_1\sin\theta_1 + r\sin\theta_2$: $\Delta\mathbf p = (\hat J l_1,\ \hat J r)$.

The second blow changes $p_1$ too, because moving a point of the lower rod sideways also swings the upper rod. Two blows
reach any $(p_1, p_2)$. So $p_1$ and $p_2$ are not abstract: they say how hard, and where, the hanging pendulum was hit. The
event "the hanging pendulum receives the momenta $\mathbf p$" is called a **strike**; a strike may be made of one blow or two.

**The energy a strike gives.** Hanging, $\Delta = 0$ and $\cos\Delta = 1$, so $M$ is the fixed matrix
$M_0 = M(0) = \bigl(\begin{smallmatrix}A & C\\ C & B\end{smallmatrix}\bigr)$, and $V = 0$. The strike adds the kinetic energy

$$ K(p_1, p_2) = \tfrac12\mathbf p^{\mathsf T}M_0^{-1}\mathbf p = \frac{B\,p_1^2 - 2C\,p_1p_2 + A\,p_2^2}{2(AB - C^2)} . \tag{1.17} $$

Because $V = 0$ at the strike, the energy of the motion that follows is $E = K$, for every strike. For the equal rods,
$2(AB - C^2) = \tfrac{7}{18}$, so dividing each coefficient by it,

$$ K = \tfrac{18}{7}\Big(\tfrac13p_1^2 - p_1p_2 + \tfrac43p_2^2\Big) = \tfrac67\,p_1^2 - \tfrac{18}{7}\,p_1p_2 + \tfrac{24}{7}\,p_2^2\quad(\mathrm J,\ p\ \text{in}\ \mathrm{kg\,m^2/s}). \tag{1.18} $$

The same quadratic form is in Heyl [2008, eqs. 5–7] and in Rafat et al. [2009, eq. 3]. The cross term, $-\tfrac{18}{7}p_1p_2$,
comes from the tie $C$ alone. It is why strikes of equal energy lie on a tilted ellipse, the outline of the eye (chapters 2
and 7).

**Worked example.** Strike the hanging equal rods with $\mathbf p = (3.03,\ 4.03)\ \mathrm{kg\,m^2/s}$.

- Speeds, by (1.12) with $M_0^{-1} = \tfrac{36}{7}\bigl(\begin{smallmatrix}1/3 & -1/2\\ -1/2 & 4/3\end{smallmatrix}\bigr)$:
  $\dot\theta_1 = \tfrac{36}{7}(1.010 - 2.015) = -5.17\ \mathrm{rad/s}$ and $\dot\theta_2 = \tfrac{36}{7}(-1.515 + 5.373) = 19.84\ \mathrm{rad/s}$.
  The upper rod starts **backwards**, though both momenta are positive: the leg's backward pull, measured.
- Energy, by (1.18): $\tfrac67(9.181) - \tfrac{18}{7}(12.211) + \tfrac{24}{7}(16.241) = 7.87 - 31.40 + 55.68 = 32.15\ \mathrm J$.
- Check by the other route, $K = \tfrac12\,\mathbf p\cdot\dot{\boldsymbol\theta} = \tfrac12(3.03\times(-5.17) + 4.03\times19.84) = \tfrac12(-15.66 + 79.96) = 32.15\ \mathrm J$. Same number.
- The energy of the motion after the strike is $E = K + V = 32.15 + 0 = 32.15\ \mathrm J$: enough to lift the lower rod over the
  top (9.8 J), or the upper rod with the lower one hanging from it (29.4 J), but not both rods up at once (39.2 J).

## 1.12 Two symmetries

Film the pendulum and watch the film in a mirror. What you see is again a possible motion: the mirror swaps left and right,
and gravity, the pins and the rods do not care about left and right. In the angles the mirror is $\theta_i \to -\theta_i$, so the
speeds and, by (1.10), the momenta change sign too:

$$ \text{mirror:}\qquad (\boldsymbol\theta, \mathbf p) \to (-\boldsymbol\theta, -\mathbf p) \quad\text{maps every motion to a motion.} \tag{1.19} % anchor 1:mirror
$$

*The one-line check.* In (1.15), $\cos\Delta$ is even and $\det M(\Delta)$ is even, so the right sides of $\dot\theta_1$, $\dot\theta_2$ are odd
in $\mathbf p$ and change sign, as $\dot\theta_i$ must. The products $\dot\theta_1\dot\theta_2$ keep their sign while $\sin\Delta$ and
$\sin\theta_i$ change it, so the right sides of $\dot p_1$, $\dot p_2$ change sign, as $\dot p_i$ must. For a strike it says: striking
with $-\mathbf p$ gives the mirror image of the motion struck with $\mathbf p$ [symmetries and what they keep: Tong,
*Classical Dynamics*, §2.4].

Now run the film backwards **and** watch it in the mirror. Backwards alone is not a motion of the same strike, but it is a
motion: without friction nothing in the equations prefers a direction of time. Played backwards, every speed changes sign;
seen in the mirror as well, every speed changes sign again, so the speeds, and with them the momenta, come out as they were,
while the angles are mirrored. Call this the **reversal** $R$:

$$ R:\qquad (\boldsymbol\theta, \mathbf p, t) \to (-\boldsymbol\theta, \mathbf p, -t) \quad\text{maps every motion to a motion.} \tag{1.20} % anchor 1:reversal
$$

*The check.* Let $\boldsymbol\theta(t), \mathbf p(t)$ be a motion and set $\tilde{\boldsymbol\theta}(t) = -\boldsymbol\theta(-t)$, $\tilde{\mathbf p}(t) = \mathbf p(-t)$.
Then $d\tilde\theta_i/dt = +\dot\theta_i(-t)$ and $d\tilde p_i/dt = -\dot p_i(-t)$. In (1.15) the right sides of $\dot\theta_i$ depend
on $\mathbf p$ and on $\cos\Delta$ only, which do not change when $\boldsymbol\theta \to -\boldsymbol\theta$; the right sides of $\dot p_i$
contain $\sin\Delta$ or $\sin\theta_i$ once, times things that do not change, so they change sign. Both are what the new motion
needs. Reversing symmetries of this kind, and the special role of the states they leave in place, are surveyed by Lamb and
Roberts [1998, abstract].

**Which states does $R$ leave in place?** Those with $\boldsymbol\theta = -\boldsymbol\theta$. Angles live on a circle, so this means
$2\theta_i = 0$ up to a whole turn, $\theta_i = 0$ or $\theta_i = \pi$, for each rod. The fixed set of $R$ is therefore **four
planes** in the four-dimensional space of states, one for each of the four poses $(\theta_1, \theta_2) \in \{0, \pi\}^2$, each plane
holding every pair of momenta:

| $(\theta_1, \theta_2)$ | pose |
|---|---|
| $(0, 0)$ | both rods hanging: **the strikes** |
| $(0, \pi)$ | upper rod hanging, lower rod standing straight up from the elbow |
| $(\pi, 0)$ | upper rod straight up, lower rod hanging from it, folded back along it |
| $(\pi, \pi)$ | both rods straight up, in one line |

These are the four poses in which the pendulum can stand still. The strikes are one of the four planes, not the whole fixed
set. A motion that passes through any of them is its own reversal: what it does after that moment is what it did before,
played backwards in the mirror. For a strike: the motion after the blow is the motion that would have arrived at the
hanging pose with exactly the momenta $\mathbf p$, mirrored and played backwards, $\boldsymbol\theta_\text{after}(t) =
-\boldsymbol\theta_\text{before}(-t)$. So the tip's path after the blow is the mirror image of its path before, run the other way.
Chapter 16 builds on this.

> **A motor at the pin** (used only from chapter 14 on; skip it until then). A motor between the fixed support and the upper rod applies a torque
> $\tau$ (in N·m). Its work in a small change of the angles is $\tau\,\delta\theta_1$, so its generalised force is $Q_1 = \tau$,
> $Q_2 = 0$, and of (1.15) only one equation changes: $\dot p_1 = +C\sin\Delta\,\dot\theta_1\dot\theta_2 - U_1\sin\theta_1 + \tau$.
> What the motor does to the energy and to $L$ is worked out where it is used, {14:power} and {14:Lmotor}. With $\tau$
> switched off, everything in this chapter holds as written.

> **Key result.** Two rods, two angles: $T$ (1.5) with the three inertias $A$, $B$ and the tie $C$; $V$ (1.7) with $U_1$,
> $U_2$, zero when both rods hang; Hamilton's equations (1.15), four first-order equations for the state
> $\mathbf z = (\theta_1, \theta_2, p_1, p_2)$, which keep the energy $E = H$ (1.13). The momenta are angular momenta: $p_1 + p_2$
> about the pin, $p_2$ of the lower rod about the elbow (1.11). A strike changes only the momenta, by (1.16), and gives the
> energy (1.17), which is the whole energy of the motion that follows, $E = K$. The mirror (1.19) and the reversal (1.20) map
> motions to motions; the reversal leaves four planes of states in place, and the strikes are one of them.

### Problems

1. A point mass $m$ on a massless rod is the limit $I_i \to 0$, $a_i = l_i$. Write $A$, $B$, $C$, $U_1$, $U_2$ for two equal
   point masses and check $AB - C^2 > 0$. (Answer: $A = 2ml^2$, $B = C = ml^2$, $U_1 = 2mgl$, $U_2 = mgl$, $AB - C^2 = m^2l^4$.)
2. Show from (1.16) that a pair of equal and opposite blows on the lower rod, a distance $d$ apart (a couple), changes $p_2$
   by $\hat J d$ in size and $p_1$ by nothing. Why does it still set the upper rod moving? (Answer: blows $+\hat J$ at $r$ and
   $-\hat J$ at $r + d$ below the elbow give, by the second line of (1.16), $\Delta p_1 = \hat Jl_1 - \hat Jl_1 = 0$ and
   $\Delta p_2 = \hat Jr - \hat J(r + d) = -\hat Jd$. The speeds are $M_0^{-1}\Delta\mathbf p$, and the off-diagonal entry of $M_0^{-1}$,
   the tie, gives $\dot\theta_1 = -C\,\Delta p_2/(AB - C^2) = C\hat Jd/(AB - C^2) \ne 0$: spinning the lower rod about the elbow
   pushes the elbow, as in the kick of §1.1.)
3. Snap the shin: $\mathbf p = (0,\ 1)\ \mathrm{kg\,m^2/s}$. Find $\dot\theta_1$, $\dot\theta_2$, the sideways speed of the elbow and
   of the tip, and the energy given. (Answers: $-2.57$ and $6.86\ \mathrm{rad/s}$; $-2.57$ and $+4.29\ \mathrm{m/s}$; $3.43\ \mathrm J$.)
4. Check that the mirror (1.19) leaves the equation for $\dot p_1$ in (1.15) unchanged, and that the reversal (1.20) does
   too. Then take the state $(\theta_1, \theta_2) = (\pi, 0)$ with some momenta: describe in words the motion just before and just
   after it passes this pose, using (1.20). (Answer: under the mirror $\dot p_1 \to -\dot p_1$, and on the right $\sin\Delta$ and
   $\sin\theta_1$ change sign while $\dot\theta_1\dot\theta_2$ does not, so both sides change sign and the equation holds again. Under
   $R$ the left side $d\tilde p_1/dt = -\dot p_1(-t)$ changes sign, and so does the right side, for the same reason. The pose
   $(\pi, 0)$ is left in place by $R$, since $-\pi$ and $\pi$ are the same angle, so by §1.12 the motion is its own reversal
   about that moment: if a time $s$ before it the pose was $(\pi - a,\ b)$, a time $s$ after it is $(\pi + a,\ -b)$, with the
   same momenta. The upper rod passes over the top and goes on to the other side, the lower rod swings through its hanging
   position, and the second half of the passage is the mirror image of the first, run backwards.)

---

### Data and checks

1. All algebra of this chapter is rederived in SymPy: the sample's equations by `../check_derivations.py` (tags `(1,2)`,
   `(3a)`, `(3b)`, `(4)n`, `S1.*`), the changes of this draft by `part1_checks.py` in this folder (tags `1.7c`, `1.7h`,
   `1.13`, `1.15` for the new zero of $V$; `1.19`, `1.20`, `1.20f` for the symmetries; `1.ex` for $E = K = 32.153$ J). Rerun:
   `pip install sympy && python3 notes/fig13/readability/chapters/part1_checks.py` (0 failures on 12 December 2026; output
   in `part1_checks.out.txt`). The problems: tags `S1.pr1`, `S1.pr2`, `S1.pr3` of `../check_derivations.py` (problems 1 to 3);
   the answers to problems 2 and 4 were added in the cold read (12 December) and rest on (1.16), (1.12), §1.12.
2. The equations (1.15) are the page's (3) and (54) without and with the motor; the page integrates them in the browser and
   on Kaggle (appendix A).

### Sources used

- D. Tong, *Classical Dynamics* (Cambridge lecture notes), <https://www.damtp.cam.ac.uk/user/tong/dynamics.html>:
  §2.1 (principle of least action), §2.4 (symmetries), §3.2 eq. (3.23) (rod's moment of inertia), §3.2.2 eq. (3.27)
  (angular momentum), §3.3 eq. (3.30) (the kinetic-energy split; Tong does not call it König's), §4.1 (Legendre transform,
  Hamilton's equations). Cold read, 12 December 2026: chapters 2, 3 and 4 opened again (damtp.cam.ac.uk copies of
  chapters 2 and 3, the davidtong.org copy of chapter 4) and every section and equation number above checked at its place.
- J. S. Heyl, *The Double Pendulum Fractal* (2008), <https://www.famaf.unc.edu.ar/~vmarconi/fiscomp/Double.pdf>, eqs. 4–10.
  Read by the derivation-check thread.
- H. R. Dullin, "Melnikov's method applied to the double pendulum", Z. Phys. B 93 (1994) 521; preprint
  <https://secure.maths.usyd.edu.au/u/dullin/preprints/dopePRELIM.pdf>, eqs. (1)–(2) and §2. Read in this thread.
- M. Z. Rafat, M. S. Wheatland, T. R. Bedding, "Dynamics of a double pendulum with distributed mass", Am. J. Phys. 77 (2009),
  <https://arxiv.org/abs/0812.0393>, eq. 3, §III.B. Read by the derivation-check thread.
- D. Cline, *Variational Principles in Classical Mechanics* (LibreTexts), §6.12 "Impulsive forces", eq. 6.79. Read by the
  derivation-check thread.
- J. S. W. Lamb, J. A. G. Roberts, "Time-reversal symmetry in dynamical systems: a survey", Physica D 112 (1998) 1;
  abstract <https://www.imperial.ac.uk/~jswlamb/papers/survey.abs>. Abstract read by the derivation-check thread.
