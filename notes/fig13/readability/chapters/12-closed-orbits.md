```
Chapter 12 · Closed orbits and their stability · Part 4
Draws on: page sections 22 and 28 (stability part); the closure condition (50), the trace test, (55), (56)
Fixes: audit 1.10.1, sec. 22 (two roots, DOP853, Jacobian, finite differences), sec. 28 (monodromy, Jordan block,
       stable manifold, the 0.0017 marked as Inference); derivation-check 2.6.1 (area in (θ₂, L), weight ρ), 2.6.2 (neutral
       vs weakly unstable), sec. 22 "(50) C−", sec. 23 Poincaré–Birkhoff without source
Provides anchors: 12:shooting, 12:area, 12:trace, 12:floquet, 12:pb
Notation added: Θ (the closure gap of a trial strike, a 2-vector; seam repair 12 Dec: it was Υ, which chapter 3 uses for
                the mode shape ratio);
                "alignment strobe" (the moments when the arms line up, Δ ≡ 0 mod 2π, θ̇₂ of a fixed sign): a second strobe
                beside the strobe θ₁ = 0 of chapter 4; its return map is written 𝒫 as every return map is
Open: the energy zero. The page counts the energies of Parts II–IV from V = −19.6 J hanging; this draft counts them from
      V = 0 hanging (notation.md §3), so every page energy gains 19.6 J here (Data note 12.3). See also the report on E_B.
```

# 12 · Closed orbits and their stability

## 12.1 The picture

Push a child on a swing once and step back. If you could switch off the air and the friction in the chains, the swing
would come back to your hand at the same height, with the same speed, every period, for ever. Its motion is **closed**:
after one period the whole state, place and speed, is what it was.

Now give the swing a tiny extra nudge as it passes. Two things can happen. The swing may simply circle its old motion a
little higher or lower, a little early or late, and never drift away: a marble at the bottom of a bowl, nudged, rolls
round the bottom. Or the nudge may grow, period after period, until the old motion is lost: a marble balanced on a
saddle, nudged, rolls off. The first motion is **stable**, the second **unstable**.

Chapter 11 showed that the double pendulum's tip draws a rosette whose lobes turn by an angle δ, and that the drawing
closes when δ/2π is a fraction q/k {11:closure}. Without gravity this needs only the right direction of the strike
{11:scaling}. With gravity the closure must be found for the whole motion, and then the same two questions as for the
swing must be asked of it: does it close, and does a nudge stay small? This chapter answers both, with one tool: a map
that looks at the pendulum only at the moments its arms line up.

## 12.2 What "closed" means here

The pendulum starts hanging, $\theta_1 = \theta_2 = 0$, struck with $\mathbf p = (p_1, p_2)$ (chapter 1). A rosette of $k$
lobes is closed if, after its $k$-th lobe, the pendulum is back in its starting state:

- both rods pointing straight down again, the lower rod having made a whole number $N_2$ of extra turns,
  $\theta_1 = 0$ and $\theta_2 = 2\pi N_2$;
- the same momenta, $p_1$ and $p_2$.

Angles that differ by $2\pi$ are the same pose, so "back" means back modulo whole turns. The time this takes is the
period of the closed orbit, **one lap**, of duration $t_\text{lap}$.

**The alignment strobe.** A lobe ends when the arms line up, $\Delta = \theta_2 - \theta_1 = 0$ modulo $2\pi$
{11:lobe}. We look at the pendulum only at those moments, and only when the lower rod turns the same way as at the start.
Call $t_k$ the time of the $k$-th such moment. We call this way of looking the **alignment strobe**: like the strobe of
chapter 4 {4:strobe}, it turns a continuous motion into a sequence of snapshots, but its flash fires when the arms line up,
not when the upper rod passes the bottom.

A fact about the alignment strobe saves much work. At every flash $\cos\Delta = 1$, so the mass matrix is
$M(0) = M_0$, the same as when hanging (1.6). The kinetic energy at a flash is therefore given by the hanging formula
(1.17), $K(p_1, p_2)$, whatever the angle of the arm. Only the height energy depends on where the arm points. With both
rods at the same angle $\theta_2$ (and $V = 0$ hanging, notation.md §3),

$$ E = K(p_1, p_2) + (U_1 + U_2)(1 - \cos\theta_2)\qquad\text{at every flash.} \tag{12.1} $$

**Counting what is left free.** A state has four numbers. At a flash one of them is fixed, $\theta_1 = \theta_2$. Energy is
kept along the motion (chapter 1, §1.10), so (12.1) fixes a second, $p_2$, once $\theta_2$ and $p_1$ are known; we show
next that it fixes it up to a choice between two values, and how the choice is made. Two numbers remain:
$(\theta_2, p_1)$. One flash leads to the next, so the motion defines a map of that plane into itself, the **return map**
$\mathcal P$ {4:return-map}. A closed rosette of $k$ lobes is a point that $\mathcal P^k$ (the map applied $k$ times) sends
back to itself, $\theta_2$ shifted by $2\pi N_2$.

**The second root.** (12.1) is quadratic in $p_2$. With (1.17), $K = (Bp_1^2 - 2Cp_1p_2 + Ap_2^2)/[2(AB - C^2)]$, the
coefficient of $p_2^2$ is $A/[2(AB - C^2)]$ and that of $p_2$ is $-Cp_1/(AB - C^2)$. The two roots of a quadratic add up to
minus the ratio of these two coefficients, so

$$ p_2 + p_2' = \frac{2C}{A}\,p_1 ,\qquad\text{the roots lie symmetrically about } p_2 = \frac{C}{A}\,p_1 . \tag{12.2} $$

For equal rods $C/A = 3/8$, so $p_2' = \tfrac34p_1 - p_2$, the second root the derivation check found (derivation-check §2,
sec. 22). Which one belongs to the motion? Solve (1.10) at $\Delta = 0$ for the lower rod's speed, as in (1.12):

$$ \dot\theta_2 = \frac{Ap_2 - Cp_1}{AB - C^2} = \frac{A}{AB - C^2}\Big(p_2 - \frac{C}{A}p_1\Big). \tag{12.3} $$

The point of symmetry of (12.2) is exactly where the lower rod stands still. So the two roots always turn the lower rod in
**opposite directions**, and the flash rule "the lower rod turns the same way as at the start" picks one root. That is the
sign argument the page left out. For the rosettes of this chapter the lower rod never reverses (for the butterfly it turns
at 44.7 to 74.6 rad/s all lap long; Fact, page sec. 19), and the page's closure test compares all four numbers of the
state, which settles the root a second time (Data note 12.2).

## 12.3 Finding a closed orbit: shooting with Newton's method

Treat the strike as a guess and measure how badly it misses. For a strike $\mathbf p$ follow the motion to the $k$-th flash
and record

$$ \Theta(\mathbf p) = \Big(\theta_2(t_k) - 2\pi N_2,\;\; p_1(t_k) - p_1\Big), \tag{12.4} % anchor 12:shooting $$

the **closure gap**: how far the lower rod is from pointing straight down after its $N_2$ turns, and how far the upper
momentum is from its starting value. (At $t_k$ the arms are lined up, so $\theta_2 = 2\pi N_2$ also puts $\theta_1$ at the
bottom; and by §12.2 a matching $p_1$ and energy give back $p_2$.) A closed orbit is a strike with $\Theta(\mathbf p) = 0$:
two equations for the two unknowns $p_1, p_2$. In the language of the return map, $\mathcal P^k$ sends the start
$(0, p_1)$ to $(2\pi N_2, p_1)$. This is the page's (50), with the residual renamed $\Theta$ because $F$ is the force of a
blow (notation.md).

This way of finding an orbit, adjusting the start until the end comes out right, is called **shooting**, after an archer
correcting the aim by where the last arrow landed.

**Newton's method.** Near a guess $\mathbf p$, the gap changes almost linearly with a small change $\delta\mathbf p$ of
the strike:

$$ \Theta(\mathbf p + \delta\mathbf p) \approx \Theta(\mathbf p) + \frac{\partial\Theta}{\partial\mathbf p}\,\delta\mathbf p , $$

where $\partial\Theta/\partial\mathbf p$ is the $2\times2$ matrix of the gap's partial derivatives. Ask the linear
approximation to vanish and solve for the correction:

$$ \delta\mathbf p = -\Big(\frac{\partial\Theta}{\partial\mathbf p}\Big)^{-1}\Theta(\mathbf p),\qquad \mathbf p \to \mathbf p + \delta\mathbf p . \tag{12.5} $$

Repeat until the gap is as small as the arithmetic allows [ChaosBook, ch. 16 "Fixed points, and how to get them", eq.
(16.2), and for a Hamiltonian flow at fixed energy (16.10)]. Close to the answer each step roughly squares the remaining
error; ChaosBook says the iterations approach the solution "super-exponentially" (same chapter, after (16.10)).

The derivatives are found by **finite differences**: run the motion again from $p_1$ moved by a small amount, divide the
change of $\Theta$ by that amount, and the same for $p_2$. The motion itself is followed by a standard high-accuracy
method (an eighth-order Runge–Kutta scheme with automatic step control, DOP853, told to keep each step's relative error
below $10^{-11}$; appendix A explains these words). The first guess is the gravity-free rosette of chapter 11 at a strike
size of 18 or 30 kg·m²/s (Fact, page sec. 22).

**Worked example: the seven-lobe daisy.** The strike $\mathbf p = (-28.032,\ 0.476)$ kg·m²/s closes after $k = 7$ lobes in
$t_\text{lap} = 0.794$ s; after seven lobes the state differs from the start by $1.8\times10^{-11}$ (Fact, page Example
22.1). Its energy by (1.18): $\tfrac67(785.79) - \tfrac{18}{7}(-13.343) + \tfrac{24}{7}(0.2266) = 673.54 + 34.31 + 0.78 = 708.6$ J,
18.1 times the 39.2 J it takes to lift both rods straight up. (The page writes 689.0 J and 17.6 times: the same motion with
the energy counted from −19.6 J; Data note 12.3.) Every orbit of the page's garden closes to better than $10^{-9}$ (Fact,
page sec. 22).

## 12.4 Does the return map keep area? ★

A closed orbit is only worth drawing if it survives a nudge. The nudge is a small step away from the fixed point of
$\mathcal P^k$ in the $(\theta_2, p_1)$ plane, and its fate is decided by the Jacobian $D\mathcal P^k$ (the $2\times2$ matrix
of first derivatives of the map, chapter 4). For a map that comes from Hamiltonian motion this matrix has a special
property, but **only in the right coordinates**. The page states it in $(\theta_2, p_1)$, where it is not true in general.
This section shows which coordinates are right and why the page's stability test survives anyway.

**Canonical coordinates for the arms.** Change from $(\theta_1, \theta_2, p_1, p_2)$ to $(\theta_1, \Delta, L, p_2)$ with
$\Delta = \theta_2 - \theta_1$ and $L = p_1 + p_2$ (1.11). Substitute $p_1 = L - p_2$ and $d\theta_2 = d\theta_1 + d\Delta$ into
the sum $\mathbf p\cdot d\boldsymbol\theta$:

$$ p_1\,d\theta_1 + p_2\,d\theta_2 = (L - p_2)\,d\theta_1 + p_2\,(d\theta_1 + d\Delta) = L\,d\theta_1 + p_2\,d\Delta . \tag{12.6} $$

The form keeps its shape, "momentum times d(angle)", with $L$ paired to $\theta_1$ and $p_2$ paired to $\Delta$. A change of
variables that keeps $\mathbf p\cdot d\boldsymbol\theta$ in this shape is **canonical**: Hamilton's equations hold in the new
pairs, and Liouville's theorem (phase-space volume is kept, {4:liouville}) holds for them [Tong, *Classical Dynamics*, §4.4
(canonical transformations), §4.2 (Liouville); as read by the derivation check].

**Why a strobe keeps area.** Take a small closed loop of states, all at the same energy $E$, all on the alignment strobe.
Each state runs to its next flash; the loop becomes a new loop on the strobe. Along any such tube of motions the quantity
$\oint(\mathbf p\cdot d\boldsymbol\theta - H\,dt)$ is the same for every loop that goes once round the tube (this is the
integral version of the area invariance of Hamiltonian flows [ChaosBook, ch. 8 "Hamiltonian dynamics", §8.5 "Poincaré
invariants", eq. (8.24)], with the time term added because our loops are not taken at one instant). On our loops
$H = E$ is constant and $\oint dt = 0$ (the time of a flash is a single-valued function round the loop), so the time term
vanishes and $\oint\mathbf p\cdot d\boldsymbol\theta$ is kept. On the strobe $d\Delta = 0$ and $d\theta_1 = d\theta_2$, so by
(12.6)

$$ \oint\mathbf p\cdot d\boldsymbol\theta = \oint L\,d\theta_2 = \text{the area enclosed by the loop in the } (\theta_2, L) \text{ plane} $$

by Stokes' theorem (up to the sign fixed by the direction round the loop). So **the return map keeps area in
$(\theta_2, L)$**, and its Jacobian in those coordinates has determinant 1. Sussman and Wisdom state the same for any
surface of section of a Hamiltonian system ["Hamiltonian surfaces of section preserve area", SICM, 1st ed., §4.2 "Linear
stability"].

**In the page's coordinates.** On the strobe at energy $E$, $p_2$ is a function of $(\theta_2, p_1)$ by (12.1), so
$dL = dp_1 + dp_2 = \big(1 + \partial p_2/\partial p_1\big)\,dp_1 + (\partial p_2/\partial\theta_2)\,d\theta_2$. The area element
becomes

$$ d\theta_2\,dL = \rho\;d\theta_2\,dp_1 ,\qquad \rho = 1 + \frac{\partial p_2}{\partial p_1}\Big|_{\theta_2, E} . $$

The derivative follows from differentiating $H(\boldsymbol\theta, \mathbf p) = E$ in $p_1$ at fixed angles:
$\partial H/\partial p_1 + (\partial H/\partial p_2)(\partial p_2/\partial p_1) = 0$, and $\partial H/\partial p_i = \dot\theta_i$ (1.14),
so $\partial p_2/\partial p_1 = -\dot\theta_1/\dot\theta_2$ and

$$ \rho = 1 - \frac{\dot\theta_1}{\dot\theta_2} = \frac{\dot\Delta}{\dot\theta_2}. \tag{12.7} % anchor 12:area $$

Area in $(\theta_2, L)$ is kept, so area weighted by $\rho$ is kept in $(\theta_2, p_1)$: a small patch of area $dA$ at the
point $x$ lands as a patch of area $dA'$ at $\mathcal P(x)$ with $\rho(x)\,dA = \rho(\mathcal P(x))\,dA'$. The ratio
$dA'/dA$ is the determinant of the Jacobian, so in the page's coordinates

$$ \det D\mathcal P(x) = \frac{\rho(x)}{\rho(\mathcal P(x))} . \tag{12.8} $$

It is 1 only where $\rho$ is the same at both ends, in particular **at a fixed point**, where $\mathcal P(x) = x$. The
weight is not 1 in general: hanging, with $\mathbf p = (3, 1)$, (1.12) gives $\dot\theta_1 = 18/7$ and $\dot\theta_2 = -6/7$
rad/s, so $\rho = (-6/7 - 18/7)/(-6/7) = 4$. For the butterfly's strike (chapter 13) $\rho = (74.585 + 25.301)/74.585 = 1.339$.

**The trace survives the change of coordinates.** Let $h$ be the change from $(\theta_2, p_1)$ to $(\theta_2, L)$. By the
chain rule the two Jacobians are related by $D\mathcal P_{(\theta_2, L)} = Dh(\mathcal P x)\,D\mathcal P_{(\theta_2, p_1)}(x)\,Dh(x)^{-1}$.
At a fixed point $\mathcal P x = x$, so this is $Dh\,D\mathcal P\,Dh^{-1}$: a similarity transformation, which keeps
eigenvalues, and with them trace and determinant [ChaosBook, ch. 5 "Cycle stability", §5.4, eq. (5.14) and the sentence
after it]. **So the stability test below, applied at a closed orbit, gives the same answer in either coordinates.** The
page's sentence should read: "In the canonical coordinates (θ₂, L) the map keeps area, so its Jacobian has determinant 1;
at a closed orbit the same is true in (θ₂, p₁)." (audit 1.10.1; derivation check 2.6.1, checks R22a–c here 12a–12c.)

## 12.5 The trace test

Let $D$ stand for $D\mathcal P^k$ at a closed orbit, a $2\times2$ matrix with $\det D = 1$ (§12.4). Its eigenvalues
$\Lambda$ (the factors by which it stretches its own special directions) solve $\det(D - \Lambda\,\mathbb 1) = 0$. For a
$2\times2$ matrix this is

$$ \Lambda^2 - (\operatorname{tr} D)\,\Lambda + \det D = \Lambda^2 - (\operatorname{tr} D)\,\Lambda + 1 = 0 ,\qquad
\Lambda_\pm = \tfrac12\operatorname{tr} D \pm \sqrt{\tfrac14(\operatorname{tr} D)^2 - 1}, \tag{12.9} $$

with $\Lambda_+\Lambda_- = 1$ (the product of the roots is the constant term). Three cases [SICM, §4.2: "for a fixed point
on a Hamiltonian surface of section the two eigenvalues must be inverses of each other"; elliptic, hyperbolic, parabolic]:

- $|\operatorname{tr} D| < 2$. The square root is imaginary; $\Lambda_\pm = \tfrac12\operatorname{tr} D \pm i\sqrt{1 - \tfrac14(\operatorname{tr} D)^2}$,
  both of modulus exactly 1. A nudge is turned, not stretched: nearby strikes circle the closed orbit on the strobe, like
  the marble in the bowl. **Stable** (elliptic).
- $|\operatorname{tr} D| > 2$. Both roots are real, one larger than 1 in size, the other its inverse. A nudge along the first
  direction grows by $|\Lambda_+|$ at every lap, like the marble on the saddle. **Unstable** (hyperbolic; with reflection if
  $\operatorname{tr} D < -2$, both roots negative, the nudge flips side each lap).
- $|\operatorname{tr} D| = 2$: the border (parabolic), $\Lambda_\pm = \pm1$.

$$ \text{stable} \iff |\operatorname{tr} D\mathcal P^k| < 2 ,\qquad \text{unstable} \iff |\operatorname{tr} D\mathcal P^k| > 2 . \tag{12.10} % anchor 12:trace $$

**Worked examples from the garden** (Fact, page sec. 22). The 3-lobe rosette at $\mathbf p = (24.42, 0.00)$ has
$\operatorname{tr} = 1.96$: $\Lambda_\pm = 0.98 \pm 0.199i = e^{\pm i\,11.5°}$, a nudge turns by 11.5° each lap and stays the
same size. Stable. The 7-lobe rosette at $(7.51, 12.34)$ has $\operatorname{tr} = -14.8$: $\Lambda = -14.73$ and $-0.068$,
a nudge grows almost fifteen times a lap and flips side each time. Unstable; the page shows it on purpose, so the reader can
watch it fall apart.

**What the test cannot see.** The page measures $D$ by finite differences and calls a trace within 0.01 of 2 "neutral",
because the finite differences cannot resolve it (Fact, page sec. 22). Solve $\Lambda + 1/\Lambda = 2.01$: $\Lambda = 1.105$.
So any growth slower than about 10 % a lap hides inside that band. A trace of "2.000" means "too weakly unstable or stable
for this test", not "neutral". The next section measures the butterfly's growth directly: 2 % a lap.

## 12.6 Floquet multipliers: the stability in the full state space

The return map hides two of the four directions of the state. Here is the full picture, with the butterfly as the
example (its strike and its lap are the subject of chapter 13).

**Following a nudge.** Write the motion (1.15) as $\dot{\mathbf z} = \mathbf f(\mathbf z)$ for the state
$\mathbf z = (\theta_1, \theta_2, p_1, p_2)$. A nearby motion $\mathbf z + \delta\mathbf z$ obeys, to first order in
$\delta\mathbf z$, the **variational equation** $\delta\dot{\mathbf z} = (\partial\mathbf f/\partial\mathbf z)\,\delta\mathbf z$,
where $\partial\mathbf f/\partial\mathbf z$ is the $4\times4$ matrix of partial derivatives of the right-hand sides, taken
along the closed orbit. Its solution is $\delta\mathbf z(t) = \Phi(t)\,\delta\mathbf z(0)$ with the Jacobian of the flow
$\Phi(t) = \partial\mathbf z(t)/\partial\mathbf z(0)$ (chapter 4). After one lap, $\Phi(t_\text{lap})$ (often called the
**monodromy matrix**, "one run round the track") maps every nudge to its fate a lap later. Its four eigenvalues are the
**Floquet multipliers** $\Lambda$ of the closed orbit [ChaosBook, ch. 5 "Cycle stability", §5.2.1, eq. (5.4) and around].

**Two multipliers are always 1.**

1. *A nudge along the orbit.* Starting a little further along the same closed orbit is the same motion, a little ahead.
   After one lap it is still exactly that much ahead. In formulas: the time derivative of $\mathbf z(t + s) = $ (flow for time
   $t$ of $\mathbf z(s)$) with respect to $s$ at $s = 0$ gives $\mathbf f(\mathbf z(t)) = \Phi(t)\,\mathbf f(\mathbf z(0))$;
   at $t = t_\text{lap}$ the orbit is back, $\mathbf f(\mathbf z(t_\text{lap})) = \mathbf f(\mathbf z(0))$, so the velocity
   $\mathbf f$ is an eigenvector with $\Lambda = 1$ [ChaosBook, §5.3.1, eqs. (5.11)–(5.12)].
2. *A nudge in energy.* Energy is kept, so its gradient is carried along: differentiating $H(\mathbf z(t)) = H(\mathbf z(0))$
   in $\mathbf z(0)$ gives $\nabla H(\mathbf z(t))^{\mathsf T}\Phi(t) = \nabla H(\mathbf z(0))^{\mathsf T}$, so after one lap
   $\nabla H$ is a left eigenvector with $\Lambda = 1$. Multipliers pair as $\Lambda, 1/\Lambda$ in any Hamiltonian system
   {4:pairs}, and the unit time multiplier is paired with this unit energy multiplier [ChaosBook, ch. 16, §16.3: "unit
   multiplier in the time direction implies a unit multiplier in its dual, the energy direction"].

These two ones are usually not two independent directions but a **Jordan block**: a $2\times2$ piece of the matrix of the
form $\bigl(\begin{smallmatrix}1 & c\\ 0 & 1\end{smallmatrix}\bigr)$, which has the eigenvalue 1 twice but only one eigenvector.
The reason is physical. A neighbour at a slightly higher energy runs on a neighbouring closed orbit whose lap is slightly
longer or shorter; after one lap of the reference time it is not where it started, but ahead or behind by
$-(dt_\text{lap}/dE)\,\delta E$ times the speed along the orbit. So a nudge in energy comes back as itself **plus** a shift
along the orbit, and the shift grows by the same amount every lap: linearly, not exponentially. (Check on the free rotor,
$\dot\theta = p/I$: a lap of $2\pi I/p$ at momentum $p + \delta p$ ends $2\pi\,\delta p/p$ further round; check 12o.)

**The other two pair up.** With the two ones accounted for, the remaining pair satisfies $\Lambda_+\Lambda_- = 1$ {4:pairs}:
$\Phi$ keeps phase-space volume (Liouville, {4:liouville}), and the four multipliers of a Hamiltonian closed orbit come as
$1, 1, \Lambda, 1/\Lambda$ [ChaosBook, ch. 8, §8.4 "Symplectic maps", eq. (8.21): "Real eigenvalues always come paired as
Λ, 1/Λ"]. These two are the same as the two eigenvalues of the return map $D\mathcal P^k$ of §12.5 [ChaosBook, ch. 5, §5.5,
eq. (5.19): the return map has the flow's multipliers except the marginal unit one]. So
$\operatorname{tr} D\mathcal P^k = \Lambda_+ + \Lambda_-$.

**The butterfly's multipliers.** Computed from the exact Jacobian of (1.15) along the butterfly's lap and an integration at
relative tolerance $10^{-12}$ (Fact, page sec. 28, eq. (56)):

$$ \Lambda_+ = 1.01977,\qquad \Lambda_- = 0.98062,\qquad 1 \pm 0.0017i,\qquad \det\Phi(t_\text{lap}) = 1 \pm 2\times10^{-12} . \tag{12.11} % anchor 12:floquet $$

Read them one at a time.

- $\Lambda_+\Lambda_- = 1.000007$: the pairing, to the five digits given.
- $\det\Phi = 1$: Liouville's theorem, the flow keeps four-dimensional volume.
- $1 \pm 0.0017i$: the Jordan block of time and energy. Exactly, both would be 1. A Jordan block is very sensitive: a
  perturbation of size $\epsilon_\text{num}$ of its entries splits the double eigenvalue by about $\sqrt{\epsilon_\text{num}}$,
  so the computer's rounding and tolerance can produce a split of this size. **Inference** (the page states it as fact): the
  0.0017 is the numerical splitting of that block; it has not been checked by a second computation.
- $\Lambda_+ = 1.01977$: one direction grows by 1.977 % a lap, the other shrinks by the inverse factor. The butterfly is a
  **saddle**: unstable, but **weakly**. An error is multiplied by $e$ in $1/\ln\Lambda_+ = 51.1$ laps; one of $10^{-6}$ needs
  $\ln(10^5)/\ln\Lambda_+ = 588$ laps, $588 \times 2.659405\ \text{s} = 26$ min, to reach 0.1.
- Its trace in the sense of §12.5 is $\Lambda_+ + 1/\Lambda_+ = 2.00038$: inside the 0.01 band, so the trace test reports
  "2.000". The page's "neutral" (sec. 23) and "weakly unstable" (sec. 18, 19, 28) describe the same numbers; the right word
  is **weakly unstable, too weakly for the trace test to see** (derivation check 2.6.2).

**What a saddle means for the motion.** The states that approach the orbit along the shrinking direction, and stay close
for ever, form a thin surface in the three-dimensional floor of the energy: the **stable manifold** of the orbit (ChaosBook
ch. 5, fig. 5.2: "an unstable periodic orbit repels every neighboring trajectory, except those on its center and stable
manifolds"). Every other nearby motion is pushed away along the growing direction, slowly. Chapter 14 uses both facts:
the free pendulum comes near the butterfly only now and then, and once there it stays near for a long time.

Measured on the full equations (Fact, page sec. 28): 40 pendulums released on the butterfly by the motor stayed within 0.1
of the orbit for 403 s in the median (about 150 laps), the shortest for 41 s, the longest beyond 800 s. That is shorter than
588 laps because the lap stretches a small error unevenly: within the first few laps it can grow twenty times before the
slow growth of $\Lambda_+$ takes over (Fact, same place).

## 12.7 Why closed orbits come in pairs: the Poincaré–Birkhoff theorem

The garden holds unstable butterflies of 12, 14 and 16 lobes (chapter 13). Where are the stable ones? A theorem says they
must exist.

**The picture.** Think of a record player whose turntable has rings that turn at different speeds, faster towards the
edge: a **twist map**. Without gravity the rosettes of chapter 11 are exactly this: on the alignment strobe each ring keeps
its own lobe turn δ, and on the ring where $\delta/2\pi = q/k$ every point comes back to itself after $k$ flashes, a whole
circle of closed orbits. Gravity is a small disturbance. Does the circle of closed orbits survive?

**The argument** [Sussman and Wisdom, *Structure and Interpretation of Classical Mechanics*, 1st ed., §4.5
"Poincaré–Birkhoff theorem", read in full]:

1. Inside the ring with $\delta/2\pi = q/k$ the rings turn more slowly, outside more quickly (twist). After $k$ flashes,
   points just inside have fallen behind and points just outside have got ahead. So on every radial line there is one point
   between, at some $p_1$, whose angle comes back unchanged. These points form a closed curve $C_0$.
2. The map moves $C_0$ to a curve $C_1$ (same angles, other radii, in general).
3. The map keeps area (§12.4). The region between a fixed inner boundary and $C_0$ has the same area as its image, the region
   between that boundary and $C_1$. So $C_0$ and $C_1$ cannot lie one inside the other: they must cross, and, being closed
   curves round the same centre, they cross an even number of times.
4. At a crossing the angle is unchanged (it is on $C_0$) and the radius is unchanged (it is on both curves): a fixed point
   of $\mathcal P^k$, a closed orbit.
5. Following the arrows of the map round the crossings, they alternate between points that nearby motions circle (stable,
   elliptic) and points nearby motions leave (unstable, hyperbolic).

$$ \text{For each fraction } q/k \text{ near which the map twists, a small disturbance leaves an even number of closed orbits, half stable, half unstable.} \tag{12.12} % anchor 12:pb $$

In Sussman and Wisdom's words: "typically for each rational rotation number there are a finite number of periodic points,
half of which are linearly stable and half linearly unstable" (SICM §4.5). The stable ones sit in the middle of the
**islands** of chapter 17; the unstable ones sit where the islands touch.

**Applied here.** Newton's method from a gravity-free guess lands on whichever member of a pair is nearer; for the 12-, 14-
and 16-lobe butterflies it found the unstable member. By (12.12) a stable partner should exist for each. They have not been
computed (Fact, page sec. 23 and sec. 24 "What is not shown yet"). **Inference**: the theorem is stated for a disturbance
that is small compared with the twist; at the butterfly's energy gravity can move at most 39.2 J of 410.4 J (chapter 13),
which is small, but how small is enough is not proven here.

## 12.8 Checks

*Units.* $\Theta$ has a first component in rad and a second in kg·m²/s; Newton's step (12.5) multiplies the inverse
of a matrix of matching units, so $\delta\mathbf p$ comes out in kg·m²/s. $\rho$ in (12.7) is a ratio of speeds, a pure number.
$\Lambda$ is a pure number.

*A limit.* With $g = 0$ the alignment strobe of a rosette is the twist map of §12.7 exactly, and every point of the ring
$\delta/2\pi = q/k$ is a fixed point of $\mathcal P^k$: $D\mathcal P^k$ is a shear $\bigl(\begin{smallmatrix}1 & *\\ 0 & 1\end{smallmatrix}\bigr)$ with trace 2.
This is why the page finds traces near 2 "common at high energy, where gravity is weak" (Fact, page sec. 22).

*Consistency.* $\operatorname{tr} D\mathcal P^k = \Lambda_+ + \Lambda_- = 1.01977 + 0.98062 = 2.00039$ for the butterfly, and
$\Lambda_+ + 1/\Lambda_+ = 2.00038$: the same within the last digit.

All algebra of this chapter is checked by `check_part4.py`, checks 12a–12o (0 failures; Data note 12.1).

> **Key result.** A closed orbit is a strike whose closure gap (12.4) vanishes; Newton's method (12.5) finds it. On the
> alignment strobe the return map keeps area in the canonical coordinates $(\theta_2, L)$; in $(\theta_2, p_1)$ only with the
> weight $\rho = \dot\Delta/\dot\theta_2$ (12.7), so its determinant is 1 at closed orbits (12.8). There the trace decides:
> $|\operatorname{tr}| < 2$ stable, $> 2$ unstable (12.10). In the full state the multipliers are $1, 1, \Lambda, 1/\Lambda$;
> the butterfly's are 1.01977 and 0.98062 (12.11): weakly unstable, 2 % a lap, invisible to the trace test. Stable and
> unstable closed orbits come in pairs (12.12).

### Problems

1. *The other root.* For equal rods hanging, take $\mathbf p = (3.557, 12.211)$. Find the second root $p_2'$ of (12.2) and the
   speed $\dot\theta_2$ it gives by (12.3). (Answer: $p_2' = -9.543$ kg·m²/s; $\dot\theta_2 = -74.59$ rad/s, the same speed
   backwards.)
2. *Area weight.* Show from (12.7) that $\rho = 0$ when the arms stop folding at a flash, $\dot\Delta = 0$, and explain why the
   alignment strobe cannot be used for a motion that only rocks its elbow (rings, not lobes).
3. *A trace of 2.04.* The 16-lobe butterfly has $\operatorname{tr} = 2.04$ (page sec. 23). Find $\Lambda_+$ and the number of
   laps for an error to grow tenfold. (Answer: $\Lambda_+ = 1.22$; $\ln 10/\ln 1.221 = 11.5$ laps.)
4. *Shooting by hand.* For the free rotor $\dot\theta = p/I$, $\dot p = 0$, the "closure gap" after a time $t_1$ is
   $\Theta(p) = p\,t_1/I - 2\pi$. Do one Newton step (12.5) from $p = 1.1 \times 2\pi I/t_1$ and show it lands exactly on the
   answer. Why does it take one step here and several for the pendulum?

---

### Data and checks

12.1. `notes/fig13/readability/chapters/check_part4.py`, output `check_part4.out.txt` (12 December 2026, 0 failures):
canonical pairs (12a), ρ = Δ̇/θ̇₂ for any rods and poses (12b), ρ = 4 and 1.339 (12c), the second root and its opposite
θ̇₂ (12d, 12e), the characteristic polynomial (12f), traces and multipliers (12g–12m), symplectic pairing on a random
symplectic matrix (12n), the Jordan-block shift on the free rotor (12o). No integration.

12.2. The garden and its numbers come from `tools/fig13/hunt.py` (search), `hunt_inspect.py` (traces by finite
differences), `butterfly.py` (the butterfly's closure and multipliers) (Fact, page sec. 24). Integrator DOP853 at relative
tolerance 10⁻¹¹ (search) and 10⁻¹² (multipliers) (page sec. 22, 28). Closure of the whole state to 10⁻⁹ or better (sec. 22).
Not rerun here.

12.3. **Energy zero.** The page's energies in Parts II–IV are counted from V = −(U₁ + U₂) = −19.6 J hanging: Fact,
`tools/fig13/hunt.py:44–48` and `public/simulations/fig13/pendulum.js:31–34` return K − U₁cosθ₁ − U₂cosθ₂. This draft
follows notation.md §3 (V = 0 hanging), so a page energy E_page is E_page + 19.6 J here: daisy 689.0 → 708.6 J (check
14m). Ratios to 39.2 J change accordingly (17.6 → 18.1).

12.4. Page wording replaced: "Jacobian J has determinant 1" (sec. 22) → (12.7)–(12.8); "neutral" (sec. 23, Example 23.1)
→ weakly unstable; "monodromy matrix", "Jordan block", "stable manifold" (sec. 28) defined in §12.6; the 0.0017 marked as
Inference.

### Sources used

- P. Cvitanović et al., *ChaosBook.org*, edition 16. Ch. 5 "Cycle stability" (<https://chaosbook.org/chapters/invariants.pdf>):
  §5.2.1 (Floquet multipliers, eq. (5.4)), §5.3.1 (marginal multiplier, eqs. (5.11)–(5.12)), §5.4 (eq. (5.14), similarity
  at a fixed point), §5.5 (eq. (5.19), return-map multipliers), fig. 5.2 (stable manifold). Ch. 8 "Hamiltonian dynamics"
  (<https://chaosbook.org/chapters/newton.pdf>): §8.4 eq. (8.21) (pairs Λ, 1/Λ), §8.5 eq. (8.24) (Poincaré invariant).
  Ch. 16 "Fixed points, and how to get them" (<https://chaosbook.org/chapters/cycles.pdf>): eq. (16.2) (Newton), §16.3
  (unit time and energy multipliers; super-exponential approach). **Read** at these places, 12 December 2026.
- G. J. Sussman and J. Wisdom, *Structure and Interpretation of Classical Mechanics*, 1st ed., MIT Press, §4.2 "Linear
  stability" (<https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/6509/sicm.zip/book-Z-H-50.html>)
  and §4.5 "Poincaré–Birkhoff theorem" (<https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/6509/sicm.zip/book-Z-H-53.html>).
  **Read**, 12 December 2026.
- D. Tong, *Classical Dynamics* (Cambridge lecture notes), §4.2 (Liouville), §4.4 (canonical transformations).
  **Read by the derivation-check thread** (derivation-check.md §2.6.1, §6); not reopened here.
