```
Chapter 14 · Catching the butterfly · Part 4
Draws on: page sections 26, 28 (the target), 29–34; 27 removed (the model is chapter 1, the motor torque enters here)
Fixes: audit sec. 30–31 (the 1/20 and the weight 0.05 stated as choices), sec. 32 (Gramian, Riccati, dynamic programming
       explained, the LQR lecture cited), sec. 34 (design() out of the prose; ψ, a, b, c_ψ, k_ψ renamed; "rotating orbits" →
       turning rosettes); Part IV P → L, τ for the motor only, Q → w (same vector in (14.5) and (14.8), checked in the
       code), σ dropped, E*, s* → E_B, z_B; energies re-zeroed to V = 0 hanging (+19.6 J, Data note 14.1)
Provides anchors: 14:power, 14:Lmotor, 14:pump, 14:Vdecay, 14:distance, 14:lqr, 14:lock
Notation added: Γ_Ė = 2 s⁻¹ and Γ_L̇ = 1.5 s⁻¹, the rates asked of the energy and angular-momentum loops of the lock (page
                c_E, c_L; Γ family). E_R, the energy of the target turning rosette (E family). L_reach as in notation.md.
                Δt here is the controller's step, t_lap/N_lap = 1.108 ms (notation: a change of t).
Open: the 0.0017 split of {12:floquet} (ch. 12). (w_τ unit now fixed in the notation tables by the lead; was: not mine, told
      to the lead). (α₀, α₁, α_Ψ and Γ_{I,E}, Γ_{I,A}: resolved in the seam repair, 12 Dec.)
Cold read (12 Dec): reader-P4 items 1, 3, 4, 7, 10, 11, 12, 13, 19, 20, 21, 22, 23, 25, 26, 29 worked in; 2 and 24 answered
      in the log. L read as slow momentum plus the spinner's share; Gramian derived by splitting the torques (no Lagrange
      multipliers, so no λ); eigenvalue order called unit-dependent; w_τ in s·(N·m)⁻²; LaSalle named for (14.4); code lines,
      check tags and page energies moved to Data notes; the motor's butterfly list set beside chapter 13's.
```

# 14 · Catching the butterfly

## 14.1 The picture

A child on a playground swing who wants to go higher does not fight the swing. She waits for the right moment in each
swing and pushes a little, in step with the motion. A juggler does not grab a falling club anywhere: she lets it come to
her hand and only then closes her fingers.

So far we have only watched. Now that we know the butterfly closes and is only weakly unstable, we would like to make a
pendulum draw it, and for that we need hands on the machine.

Catching the butterfly is both of these. The double pendulum of the butterfly is a slow pendulum (the upper rod, swinging
out to about ±135° and jerked further, to ±157°, by every whirl) carrying a fast spinner (the lower rod, whirling round 24 times a lap) (chapter 13). A motor at the top pin
can only turn the upper rod. First it pushes in step with the motion to give the pendulum the right energy and the right
size of swing, as the child does. Then it switches off and lets the motion come close to the butterfly by itself, as the
juggler does, and only then holds it with small, quick corrections. When the corrections have done their work, it lets
go, and the pendulum keeps drawing the butterfly on its own, for about 400 s (almost seven minutes) in the median before it drifts 0.1
away, because the butterfly is only weakly unstable {12:floquet}.

Two facts make this possible, and both are exact: torque times angular speed is power (14.1), and the motor is the only
torque besides gravity that changes the angular momentum of the whole pendulum about the pin (14.2).

## 14.2 The motor in the equations

The model is chapter 1's: two equal uniform rods, $l_1 = l_2 = 1$ m, 1 kg each, frictionless pins, with
$A = \tfrac43$, $B = \tfrac13$, $C = \tfrac12$ kg·m², $U_1 = 14.7$ J and $U_2 = 4.9$ J. Add a motor between the fixed support
and the upper rod. It exerts the torque $\tau$ (N·m) on the upper rod, and the support takes $-\tau$. Turn the upper rod by
a small angle $\delta\theta_1$ with the lower rod's angle held: the motor does the work $\tau\,\delta\theta_1$. Turn only the lower
rod: the motor does no work. So $\tau$ is a generalised force on $\theta_1$ alone, and Hamilton's equations (1.15) become

$$ \dot\theta_i = \frac{\partial H}{\partial p_i},\qquad \dot p_1 = -\frac{\partial H}{\partial\theta_1} + \tau,\qquad \dot p_2 = -\frac{\partial H}{\partial\theta_2}. $$

The motor is limited to $|\tau| \le 60$ N·m, about four times $U_1$ (Fact, page sec. 27; Data note 14.2).

**Power.** Follow $H$ along a motion:

$$ \frac{dH}{dt} = \sum_i\Big(\frac{\partial H}{\partial\theta_i}\dot\theta_i + \frac{\partial H}{\partial p_i}\dot p_i\Big)
= \sum_i\Big(\frac{\partial H}{\partial\theta_i}\frac{\partial H}{\partial p_i} - \frac{\partial H}{\partial p_i}\frac{\partial H}{\partial\theta_i}\Big) + \frac{\partial H}{\partial p_1}\,\tau . $$

The bracket cancels term by term, and $\partial H/\partial p_1 = \dot\theta_1$:

$$ \frac{dE}{dt} = \tau\,\dot\theta_1 . \tag{14.1} % anchor 14:power $$

A push on the upper rod in the way it is already turning feeds energy in; a push against it takes energy out. This is the
child's rule.

**Angular momentum.** Let $L = p_1 + p_2$, the angular momentum of the whole pendulum about the pin (chapter 1). The kinetic
part of $H$ depends on the angles only through the bend $\Delta = \theta_2 - \theta_1$, so
$\partial/\partial\theta_1$ and $\partial/\partial\theta_2$ of it are equal and opposite, and they cancel in $\dot p_1 + \dot p_2$. What
is left is the height energy's part, $\partial V/\partial\theta_i = U_i\sin\theta_i$:

$$ \frac{dL}{dt} = \tau - U_1\sin\theta_1 - U_2\sin\theta_2 . \tag{14.2} % anchor 14:Lmotor $$

This is the torque balance about the pin for the whole pendulum: the motor's torque and gravity's, nothing else. Without
gravity $L$ would be kept: turning the whole pendulum about the pin changes nothing, and that symmetry keeps $L$
{9:Lkept}. Both (14.1) and (14.2) are checked symbolically (Data note 14.5).

**What $L$ measures on the butterfly.** Averaged over one whirl of the lower rod, $L$ is the slow swing's momentum (the
upper rod's inertia $A$ times its whirl-averaged speed) plus a share carried by the spinner, which stays nearly constant,
6.6 to 10.1 kg·m²/s over the lap (§13.5). The lower rod whirls fast; averaged over one whirl, $U_2\sin\theta_2$ nearly cancels
and (14.2) reads $\dot L \approx \tau - U_1\sin\theta_1$: with the spinner's share constant, the equation of a pendulum driven
by the motor (Inference, the averaging of §13.5). So the motor feeds or brakes the slow swing through $L$. On the butterfly $L$
swings between 1.23 and 15.77 kg·m²/s each lap (Fact, page sec. 29), about a mean of 8.5: the spinner's offset plus the swing,
never changing sign. Its largest size over the last 3 s,

$$ L_\text{reach} = \max_{\text{last 3 s}} |L|,\qquad L_{\text{reach},B} = 15.77\ \mathrm{kg\,m^2/s}\ \text{on the butterfly}, $$

is the offset plus the swing's amplitude. At a fixed spin, a larger $L_\text{reach}$ means a wider swing: the further out the
upper rod swings.

## 14.3 The target, and why it has to be caught

The target is the butterfly of chapter 13: the motion $\mathbf z_B(t)$ that starts hanging with the strike (13.1) and
returns after $t_\text{lap} = 2.659405$ s with the lower rod 24 turns further on. Its energy is $E_B = 410.38$ J (13.1); the
height energy can take at most 39.2 J of it, under a tenth. Gravity turns the slow swing round but moves little of the
energy (§13.3).

The butterfly is a saddle in the strobe picture {12:floquet}: one direction grows by 1.98 % a lap, one shrinks by the same
factor. A saddle is never reached by free motion in a finite time. Only the states on a thin surface approach it at all,
and only as time runs to infinity: its **stable manifold** (the states whose distance to the loop shrinks for ever). A
passing motion crosses near that surface only now and then. Without friction nothing can make the free pendulum settle on the butterfly; with friction it would lose
the 410 J. Something has to put energy in, choose the swing, and correct the last error: the motor.

The catch runs in four phases: **pump and steer** (§14.4), **wait** (§14.5), **catch and hold** (§14.6), **let go** (§14.7).

## 14.4 Pump and steer

First give the pendulum the butterfly's energy and the butterfly's swing. The motor follows the law (Fact, page sec. 30;
Data note 14.2)

$$ \tau = \Big[\Gamma_E\,(E_B - E) + \Gamma_{I,E}\!\int\!(E_B - E)\,dt\Big]\,\dot\theta_1
\;+\;\Big[\Gamma_A\,(L_{\text{reach},B} - L_\text{reach}) + \Gamma_{I,A}\!\int\!(L_{\text{reach},B} - L_\text{reach})\,dt\Big]\,L, \tag{14.3} % anchor 14:pump $$

clipped to $|\tau| \le 60$ N·m, with $\Gamma_E = 0.01$ s, $\Gamma_A = 0.05$ kg⁻¹m⁻², $\Gamma_{I,E} = 2.5\times10^{-4}$ (a pure number) and $\Gamma_{I,A} = 0.005$ kg⁻¹m⁻²s⁻¹
(two gains with different units, Data note 14.3), and the integrals running from the moment the motor starts.

**The energy term** is energy shaping, the method Åström and Furuta used to swing a pendulum up from hanging (Åström and
Furuta 1996, §3, eqs. (3)–(4)). Their pendulum gains energy at the rate $-mul\,\dot\theta\cos\theta$ from a pushed cart, and
they push with the sign of $\dot\theta\cos\theta$, times the energy error. Here the motor turns the rod directly, the rate is
$\tau\dot\theta_1$ by (14.1), and the push is $\dot\theta_1$ itself times the energy error. Alone, the energy term gives by (14.1)

$$ \dot E = \Gamma_E\,(E_B - E)\,\dot\theta_1^2 . $$

To see that this always helps, follow the square of the error:

$$ \frac{d}{dt}\Big[\tfrac12(E - E_B)^2\Big] = (E - E_B)\,\dot E = -\Gamma_E\,(E - E_B)^2\,\dot\theta_1^2 \;\le\; 0 . \tag{14.4} % anchor 14:Vdecay $$

The energy error never grows, and it shrinks whenever the upper rod moves. A quantity that can only fall along every motion is
a **Lyapunov function** (named after A. M. Lyapunov, who used such functions to prove that a state, or here an energy level,
is approached). A falling error alone shows only that the error does not grow. Together with LaSalle's invariance principle
(the error can stop falling only along a motion on which it stays put, here one with $\dot\theta_1 = 0$ for good), (14.4)
shows that the energy term alone brings $E$ to $E_B$ unless the upper rod stands still for good; for the pendulum that means
a pendulum at rest (Inference). The clip at 60 N·m keeps the sign of the torque, so (14.4) still holds with the clip, only
more slowly. (Data note 14.5.)

**The swing term** pushes along $L$ when the swing is too small and against it when it is too big: by (14.2) it feeds or
brakes the slow pendulum. The two **memory terms** (the integrals) remove a steady leftover error, as in the PID control of
Fig. 9: a push proportional to the error alone needs some error to keep pushing. The energy memory is weighted $\Gamma_{I,E}$,
the swing memory $\Gamma_{I,A}$; in number $\Gamma_{I,E} = \Gamma_{I,A}/20$. The factor 1/20 has no derivation: it is a
**tuning choice** (Fact, Data note 14.3). The two terms interact: energy given to the swing
is taken from the spin at fixed total, so (14.3) as a whole has no Lyapunov proof like (14.4); it is tuned and measured
(Fact, page sec. 30).

**When steering ends.** When $|E - E_B| < 5$ J and $|L_\text{reach} - L_{\text{reach},B}| < 3$ kg·m²/s, and at least 3 s after
the motor started, the pendulum moves like a butterfly of nearly the right size; only its **phase** (where it is along the
loop, compared with the spin) is still wrong. The motor switches off (Fact, page sec. 30; Data note 14.2).

## 14.5 Wait, and the mirror butterfly

The motor switches off and watches. This is the idea of Ott, Grebogi and Yorke (1990): a motion that wanders near an unstable
closed orbit comes close to it from time to time by itself; wait for that moment, then use small corrections only (Ott,
Grebogi and Yorke, PRL 64, 1196 (1990), as summarised in Wikipedia, "Control of chaos", OGY section: one "waits until it comes
near a desired periodic orbit in the section").

**How close.** Store the butterfly at $N_\text{lap} = 2400$ points $\mathbf z_B(t_n)$, $t_n = n\,\Delta t$, over one lap. The
distance of a state $\mathbf z$ from the butterfly is the distance to the nearest stored point, with the angles compared
modulo $2\pi$:

$$ d_B(\mathbf z) = \min_n\Big(\sum_{i=1}^4 w_i\,\big[z_i - z_{B,i}(t_n)\big]^2\Big)^{1/2},\qquad \mathbf w = (1,\ 1,\ 0.05,\ 0.05), \tag{14.5} % anchor 14:distance $$

taking the smaller of this and the same distance to the mirror butterfly $-\mathbf z_B$ (below). The weights make $d_B$ a pure
number: $w_{1,2}$ in rad⁻², $w_{3,4}$ in (kg·m²/s)⁻². With $w_3 = 0.05$, a momentum error of 1 kg·m²/s counts as much as an
angle error of $\sqrt{0.05} = 0.22$ rad. That a momentum error of 1 kg·m²/s matters about as much as an angle error of
0.2 rad is a judgement, not a derivation: **the weight 0.05 is a choice** (Opinion of the designers, page sec. 31). The same
vector **w** weights the cost of the catch (14.8) (Fact, Data note 14.2).

The distance asks "how far from the loop", not "how far from where the butterfly is now": the minimum over $n$ forgets the
timing.

**The mirror.** $H$ is even: $H(-\boldsymbol\theta, -\mathbf p) = H(\boldsymbol\theta, \mathbf p)$, because $\cos$ is even and the kinetic
part is quadratic in $\mathbf p$. So every right-hand side of the equations of §14.2 is odd: if $\mathbf z(t)$ is a motion with
the torque $\tau(t)$, then $-\mathbf z(t)$ is a motion with $-\tau(t)$ (Data note 14.5). The mirror butterfly $-\mathbf z_B(t)$, the same
drawing flipped left to right, is as good a target, held by the same feedback with the torque reversed. The motor takes
whichever comes first.

When $d_B$ falls below 0.6, the catch begins. If nothing comes within 0.6 in 12 s, it is a miss (§14.7) (Fact, page sec. 31;
Data note 14.2).

## 14.6★ The catch: feedback designed on the orbit

Near the loop the motion is nearly linear, and for a linear motion the best feedback can be computed exactly. This section
builds it in four steps: linearise, ask what one motor can reach, choose a cost, minimise it backwards.

**Step 1: linearise along the loop.** Cut the lap into $N_\text{lap} = 2400$ steps of
$\Delta t = t_\text{lap}/N_\text{lap} = 1.108$ ms, the motor's control period. (In this chapter $\Delta t$ is this control
step, not the integration step of chapter 5; the motion inside a step is followed more finely, Data note 14.2.) Hold the
torque constant over each step. A state close to the loop, $\mathbf z = \mathbf z_B(t_n) + \delta\mathbf z_n$, moves in one step to
$\mathbf z_B(t_{n+1}) + \delta\mathbf z_{n+1}$, and to first order in the small error and the small torque,

$$ \delta\mathbf z_{n+1} = \Phi_n\,\delta\mathbf z_n + \mathbf b_n\,\tau_n,\qquad \Phi_n = \frac{\partial\mathbf z(t_{n+1})}{\partial\mathbf z(t_n)}\Big|_{\mathbf z_B},\qquad \mathbf b_n = \frac{\partial\mathbf z(t_{n+1})}{\partial\tau}\Big|_{\mathbf z_B}. \tag{14.6} $$

$\Phi_n$ is the flow's Jacobian over one step (a 4×4 matrix); $\mathbf b_n$ is the column of how a unit torque held for one step
moves the state. Both are computed by central differences around the stored lap (Fact, Data note 14.2). The product
$\Phi_{N_\text{lap}-1}\cdots\Phi_0$ is the monodromy matrix of {12:floquet}. The matrices repeat every lap: a linear system with
periodic coefficients.

**Step 2: what one motor can reach.** Torques $\tau_0, \dots, \tau_{N_\text{lap}-1}$ applied from an exact start move the end
of the lap by

$$ \delta\mathbf z_\text{end} = \sum_n \mathbf g_n\,\tau_n,\qquad \mathbf g_n = \Phi_{N_\text{lap}-1}\cdots\Phi_{n+1}\,\mathbf b_n , $$

by applying (14.6) step after step: the torque of step $n$ moves the state by $\mathbf b_n\tau_n$, and the steps after it carry
that change forward. Which end changes are cheap? Measure the effort as $\sum_n\tau_n^2\,\Delta t$ (torque squared, summed over
time) and ask for the least effort that gives a chosen $\delta\mathbf z_\text{end}$.

Split any list of torques into two parts. The first has the form $\tau_n = \mathbf g_n\cdot\mathbf a$ for some fixed column
$\mathbf a$ of four numbers; the second, $\tau_n'$, moves the end not at all, $\sum_n\mathbf g_n\tau_n' = 0$. (Any list splits so:
the lists of the first form are spanned by four columns, and the second part is whatever is left at right angles to them.)
The second part adds effort and does nothing, since the cross term $\sum_n(\mathbf g_n\cdot\mathbf a)\,\tau_n' = \mathbf a\cdot\sum_n\mathbf g_n\tau_n'$
vanishes; the least effort has none of it. Put the first part into the end condition:
$\sum_n\mathbf g_n\mathbf g_n^{\mathsf T}\mathbf a = \delta\mathbf z_\text{end}$, so $\mathbf a = (\Delta t\,W)^{-1}\delta\mathbf z_\text{end}$ with $W$ below, and the
least effort is

$$ \sum_n\tau_n^2\,\Delta t = \delta\mathbf z_\text{end}^{\mathsf T}\,W^{-1}\,\delta\mathbf z_\text{end},\qquad W = \sum_n \frac{\mathbf g_n\mathbf g_n^{\mathsf T}}{\Delta t} \tag{14.7} $$

(Data note 14.5). $W$ is the **controllability Gramian**. Along an eigenvector of $W$, a unit change costs the effort
1/(its eigenvalue): large eigenvalues are cheap directions, small ones dear. If an eigenvalue were zero, that direction
could not be reached at all.

For the butterfly the eigenvalues were computed with the sum written as $\sum_n\mathbf g_n\mathbf g_n^{\mathsf T}\,\Delta t$, where (14.7)
has $/\Delta t$: $3.5\times10^{-8}$, $2.6\times10^{-7}$, $2.0\times10^{-5}$, $4.0\times10^{-5}$ (Fact, page sec. 32). That form multiplies
every eigenvalue by $\Delta t^2 = 1.23\times10^{-6}$ s², so $W$'s own eigenvalues are 0.029, 0.21, 16 and 33 (a constant
factor, not an error; Data note 14.6). All four are positive: **the pendulum can be steered in all four directions through the top pin alone**, although one motor drives a
system with two angles (it is **underactuated**). That all are positive does not depend on units. Which direction is
dearest does: rescaling the state's units (radians against kg·m²/s) changes the eigenvalues and turns the eigenvectors, and
can change their order. In plain units, angles in rad and momenta in kg·m²/s, the dearest direction lies within 8°
of the gradient of $H$, a change of energy (Fact, page sec. 32; not rechecked). In these units, changing the energy is the
dearest thing the motor can do.

**Step 3: a cost.** Ask the torques to keep the error small without wasting effort. Weigh both in one number:

$$ \mathcal J = \sum_n\Big(\sum_i w_i\,\delta z_{n,i}^2\,\Delta t + w_\tau\,\tau_n^2\Big),\qquad w_\tau = 10^{-3}\ \mathrm{s\,(N\,m)^{-2}}, \tag{14.8} $$

with the weights **w** of (14.5). The first term is a pure number times seconds, so $w_\tau$ carries the unit
s·(N·m)⁻² for the two terms to add. A larger $w_\tau$ means gentler torques and a slower correction. ($w_\tau\tau_n^2$ is not
multiplied by $\Delta t$; every step has the same $\Delta t$, so this only rescales $w_\tau$: written as a weight per second of
torque, $\sum_n(w_\tau/\Delta t)\,\tau_n^2\,\Delta t$, it is $w_\tau/\Delta t = 0.90$ (N·m)⁻². Both weights are choices; Fact, Data
note 14.2.)

**Step 4: minimise backwards, one step at a time.** This is **dynamic programming**: the best torques from step $n$ on cannot
depend on how the state got to step $n$, so the problem can be solved from the end backwards (Lall, EE363, slide 14, "dynamic
programming principle"). Suppose the least cost from step $n+1$ on, starting from the error $\delta\mathbf z_{n+1}$, is a quadratic
form $\delta\mathbf z_{n+1}^{\mathsf T}\Pi_{n+1}\delta\mathbf z_{n+1}$, with $\Pi_{n+1}$ a symmetric 4×4 matrix (true at the end, where it is zero or any
chosen end cost). At step $n$, with the error $\delta\mathbf z_n$ and the torque $\tau_n$, the cost is this step's share plus the
least cost of the rest:

$$ \delta\mathbf z_n^{\mathsf T}\,\mathrm{diag}(\mathbf w)\Delta t\,\delta\mathbf z_n + w_\tau\tau_n^2 + (\Phi_n\delta\mathbf z_n + \mathbf b_n\tau_n)^{\mathsf T}\,\Pi_{n+1}\,(\Phi_n\delta\mathbf z_n + \mathbf b_n\tau_n). $$

Multiply out the last term and collect by powers of $\tau_n$:

$$ \delta\mathbf z_n^{\mathsf T}\big(\mathrm{diag}(\mathbf w)\Delta t + \Phi_n^{\mathsf T}\Pi_{n+1}\Phi_n\big)\delta\mathbf z_n
+ 2\tau_n\,\mathbf b_n^{\mathsf T}\Pi_{n+1}\Phi_n\,\delta\mathbf z_n + \tau_n^2\,\big(w_\tau + \mathbf b_n^{\mathsf T}\Pi_{n+1}\mathbf b_n\big). $$

This is a parabola in $\tau_n$ with positive curvature $c_n = w_\tau + \mathbf b_n^{\mathsf T}\Pi_{n+1}\mathbf b_n$. Complete the square:
with $\Gamma_n = \mathbf b_n^{\mathsf T}\Pi_{n+1}\Phi_n / c_n$ (a row of four numbers), the last two terms are
$c_n(\tau_n + \Gamma_n\delta\mathbf z_n)^2 - c_n(\Gamma_n\delta\mathbf z_n)^2$. The square is smallest, zero, at $\tau_n = -\Gamma_n\delta\mathbf z_n$, and
what is left is again a quadratic form in $\delta\mathbf z_n$. So the least cost from step $n$ on is $\delta\mathbf z_n^{\mathsf T}\Pi_n\delta\mathbf z_n$
with

$$ \Pi_n = \mathrm{diag}(\mathbf w)\Delta t + \Phi_n^{\mathsf T}\Pi_{n+1}\Phi_n - \frac{\Phi_n^{\mathsf T}\Pi_{n+1}\mathbf b_n\;\mathbf b_n^{\mathsf T}\Pi_{n+1}\Phi_n}{w_\tau + \mathbf b_n^{\mathsf T}\Pi_{n+1}\mathbf b_n},\qquad
\Gamma_n = \frac{\mathbf b_n^{\mathsf T}\Pi_{n+1}\Phi_n}{w_\tau + \mathbf b_n^{\mathsf T}\Pi_{n+1}\mathbf b_n},\qquad \tau_n = -\Gamma_n\,\delta\mathbf z_n . \tag{14.9} % anchor 14:lqr $$

The guess "the cost to go is quadratic" reproduces itself, so it holds at every step (Data note 14.5). The first relation
is the **Riccati recursion**; the controller is the **linear-quadratic regulator (LQR)**: linear because the torque is a fixed
row times the error, quadratic because the cost is. The same formulas are Lall's slides 19 (optimal input) and 20 (the
recursion) with $Q \to \mathrm{diag}(\mathbf w)\Delta t$, $R \to w_\tau$, $A \to \Phi_n$, $B \to \mathbf b_n$; there $A$ and $B$ are constant, here
they change with $n$, as on slide 27 ("time-varying").

**Periodic.** Run (14.9) backwards round the lap, then round again from where it ended, and so on: $\Pi_n$ settles on a
solution that repeats every lap (here after 5 laps), and its rows $\Gamma_n$ are the controller (Fact, page sec. 32). With
them the error obeys $\delta\mathbf z_{n+1} = (\Phi_n - \mathbf b_n\Gamma_n)\,\delta\mathbf z_n$, and the closed loop's monodromy
$\prod_n(\Phi_n - \mathbf b_n\Gamma_n)$ has all four multipliers of size 0.074 to 0.081 (Fact, page sec. 32): an error shrinks to 8 %
of itself each lap, where the free butterfly lets it grow by 2 %.

**Following the loop, not a clock.** The reference point in $\delta\mathbf z_n = \mathbf z - \mathbf z_B(t_n)$ (or $\mathbf z + \mathbf z_B(t_n)$ for the
mirror) is chosen again at every step as the nearest point of the loop by (14.5), searching 30 steps on either side of the
last one. A reference locked to a clock would ask the motor to correct the timing too. The timing can only change through the
energy (a change of energy changes the lap time {12:floquet}), and (14.7) shows energy is the dearest direction in plain
units; tried, it
saturated the motor and lost the pendulum (Fact, page sec. 32). The moving reference lets the pendulum keep its own timing and
corrects only the error across the loop.

**How far away it can catch.** From 200 random states at each distance (Fact, page sec. 32): from 0.1 the catch holds 199
times, from 0.2 171, from 0.3 140, from 0.4 112, from 0.6 62, from 0.8 26. The start at 0.6 is a trade: a catch from a
random state at that distance holds about one time in three, and a slip (distance above 1) means a new try, but a closer pass
is rarer and waiting for one costs more time than the lost tries (with the start at 0.2, only 29 of 40 runs were caught within
400 s; Data note 14.2).

## 14.7 Hold, let go, and miss

The motor holds the pendulum for at least four laps and until $d_B < 0.005$, then switches off. Held, the corrections shrink
below 0.1 N·m, and the distance at release is usually far below the threshold: $10^{-4}$ in the median on the 40 runs of
§12.6. Released, the pendulum is free and keeps drawing the butterfly, drifting away by the slow growth of {12:floquet}, faster
in the first laps (§12.6). On 300 released runs: four free laps after release the distance was 0.0017 in the median, below
0.016 in nine of ten, 0.058 at worst (Fact, page sec. 33). It then stays within 0.1 for about 400 s in the median (§12.6).

A **miss** (steering not settled within 12 s, nothing within 0.6 after 12 s of waiting, or a catch that slips past
$d_B = 1$) makes the motor drain the pendulum to 79.6 J with the energy term of (14.3) aimed at that energy, for at most 6 s,
and start again (Fact, page sec. 33; Data notes 14.1, 14.2). **Inference** (not measured in these chapters): at
about 80 J the double pendulum is chaotic for most states, so chaos scrambles the next approach, and each try is a fresh draw
from the many ways of having the right energy and swing. Where in energy the double pendulum parts its twins is the
subject of chapters 5 and 6.

## 14.8 Turning rosettes: the same motor, a different lock

The search of chapter 12 found ten closed **turning rosettes** (closed rosettes whose lobe direction goes all the way round,
chapter 11), and the motor's list holds them together with three more butterflies, of 12, 18 and 32 turns of the bend (a
butterfly of $N$ turns has $N$ lobes, §13.4) (Fact, Data note 14.2). The butterflies of 14 and 16 lobes of chapter 13 were
found by the same kind of search but are not on the motor's list. The reader can ask the motor for any drawing on the list.
The rosettes need a different law, and it works better than the butterfly's.

**The picture.** A skater in a spin who pulls her arms in turns faster, but nothing pushes her round: her angular momentum stays
what it was. A double pendulum that whirls fast is nearly that skater. The height energy can change by 39.2 J at most; a
turning rosette carries 281.6 to 989.6 J (Data note 14.1). Gravity is a ripple. Without gravity two things
would stay exactly constant with the motor off: the energy $E$, and by (14.2) the angular momentum $L$.

Measured on the ten rosettes: over a lap the standard deviation of $L$ is 1 to 8 % of its lap mean $\bar L$ (the standard
deviations run from 0.3 to 0.8 kg·m²/s and the means from 7.6 to 27.3 kg·m²/s; which goes with which is not recorded);
on the butterfly $L$ runs from 1.2 to 15.8 (Fact, page sec. 34). So the closed drawings come in two kinds, and the program tells them apart by that spread: **swinging** (the butterflies: the upper rod swings to
and fro) and **whirling** (the rosettes: both rods go round).

**Why two numbers are almost enough.** Without gravity nothing marks a direction in space: turn the whole pendulum about the
pin by any angle and it moves as before. Then $H$ depends on the angles only through $\Delta$, $L$ is kept, and with $L$ fixed
the motion of $(\Delta, p_2)$ has one degree of freedom with the energy kept: it runs along one level curve of $H$. So every
motion with the rosette's $E$ and $\bar L$, bending in the same sense, draws the same rosette, turned by some angle
(**Inference**, from this reduction; with gravity it holds only approximately, which is why the lock below needs feedback).
Set $E$ and $\bar L$ and the pen draws the right rosette; a third number, the angle $\Psi$ by which it is turned, puts it in
place.

**Setting two things with one torque.** Take the torque law $\tau = \alpha_0\,\dot\theta_1 + \alpha_1$. Average (14.1) and (14.2)
over a few lobes, so that gravity's terms average out, and write $\langle\cdot\rangle$ for that running mean:

$$ \dot E = \alpha_0\,\langle\dot\theta_1^2\rangle + \alpha_1\,\langle\dot\theta_1\rangle,\qquad \dot L = \alpha_0\,\langle\dot\theta_1\rangle + \alpha_1 . \tag{14.10} % anchor 14:lock $$

Ask both to close on their targets at chosen rates, $\dot E = \Gamma_{\dot E}(E_R - E)$ and $\dot L = \Gamma_{\dot L}(L_\text{ref} - \langle L\rangle)$,
with $\Gamma_{\dot E} = 2$ s⁻¹ and $\Gamma_{\dot L} = 1.5$ s⁻¹. Solve the second of (14.10) for $\alpha_1 = \dot L - \alpha_0\langle\dot\theta_1\rangle$ and
put it into the first: $\dot E = \alpha_0(\langle\dot\theta_1^2\rangle - \langle\dot\theta_1\rangle^2) + \dot L\langle\dot\theta_1\rangle$. So

$$ \alpha_0 = \frac{\dot E - \langle\dot\theta_1\rangle\,\dot L}{\langle\dot\theta_1^2\rangle - \langle\dot\theta_1\rangle^2},\qquad \alpha_1 = \dot L - \alpha_0\,\langle\dot\theta_1\rangle \tag{14.11} $$

(Data note 14.5). The denominator is the **variance** of the upper rod's turning rate,
$\langle(\dot\theta_1 - \langle\dot\theta_1\rangle)^2\rangle$. If the rod turned perfectly evenly it would be zero, and one torque could not set two things: a steady push would
change both together. The rod speeds up and slows down with each lobe, and that unevenness is the motor's second handle. (The
denominator is kept above 4 rad²/s², and the running means are exponential with time constant 0.2 s; Data note 14.4.)

While $E$ is far below the target, the motor simply pumps with the energy term of (14.3) (Data note 14.1 gives the threshold).
Of the two mirror images the motor takes the one whose lower rod already turns the right way: it holds the upper rod and cannot
quickly reverse the lower one (Fact, page sec. 34).

**Turning the rosette into place.** Turning the whole pendulum changes neither the bend $\Delta$ nor the two momenta. So matching
$(\Delta, p_1, p_2)$ to the stored lap gives the place $n$ on the lap, and then the turn is $\Psi = \theta_1 - \theta_{1,R}(t_n)$. A little too
much angular momentum makes the whole rosette creep forward:

$$ \dot\Psi = \alpha_\Psi\,\big(\langle L\rangle - \bar L\big). \tag{14.12} $$

**Inference** for why: at fixed energy, $L$ sets the lobe turn of chapter 11 {11:scaling}, so a small excess of $L$ changes the turn
a little and the lobes drift round. The rate $\alpha_\Psi$ is measured once per rosette: change the strike slightly along
$(-\dot\theta_2, \dot\theta_1)$ in $(p_1, p_2)$, run one lap, and read the turn. That direction leaves the energy unchanged to first order,
since $\delta K = \dot{\boldsymbol\theta}\cdot\delta\mathbf p = -\dot\theta_1\dot\theta_2 + \dot\theta_2\dot\theta_1 = 0$, while it changes $L$ by
$(\dot\theta_1 - \dot\theta_2)$ per unit. It comes out between 0.58 and 4.46 rad/s per kg·m²/s (Fact, page sec. 34).

So the motor asks for a slightly wrong angular momentum on purpose:

$$ L_\text{ref} = \pm\bar L - \frac{\Gamma_\Psi}{\alpha_\Psi}\,\Psi\quad\Longrightarrow\quad \dot\Psi = -\Gamma_\Psi\,\Psi,\qquad \Gamma_\Psi = 0.8\ \mathrm{s^{-1}}, \tag{14.13} $$

never more than 12 % off $\bar L$ (Data notes 14.2, 14.5). The arrow holds once $\langle L\rangle$ follows $L_\text{ref}$, which it does
at the faster rate $\Gamma_{\dot L} = 1.5$ s⁻¹. The inner loop is only about twice as fast as the outer one, a weak separation
of time scales that guarantees nothing by itself; that the cascade works is measured (Fact, the Table below). The turn
dies away with the time constant $1/\Gamma_\Psi = 1.25$ s, and the detuning with it. This is a **phase-locked loop**, the
circuit that keeps a radio on its station: run a little fast while behind, a little slow while ahead.

A rosette counts as caught when the distance (14.5), measured to the rosette's own lap, falls below 0.2, and as lost above
0.7; a lost rosette still has its energy and angular momentum, so the motor steers on without starting over. Four rosettes are caught instead with
the LQR of §14.6, at a distance below 0.6 once $E$ and $\bar L$ are set: the 5 lobes at 787.6 J and at 688.6 J, the unstable
7 lobes at 332.6 J and the 8 lobes at 525.6 J (Data note 14.1). On these the upper rod stops and turns back during the lap,
so the turn loop (14.12) has no steady whirl to work on (Fact, page sec. 34).

**Measured** (Fact, page sec. 34; 60 starts for each drawing, "Catch it" pressed after 4 s, "held" means still caught six seconds
or six laps later, 300 s allowed):

| Drawing | Held | Time to catch |
|---|---|---|
| each of the ten turning rosettes | 60 of 60, never starting over | half within 2.6 to 5.7 s; slowest 14 s |
| butterfly, 12 turns | 56 of 60 | median 12 s |
| butterfly, 18 turns | 60 of 60 | median 8 s |
| butterfly, 24 turns | 60 of 60 | median 21 s, slowest 122 s |
| butterfly, 32 turns | 60 of 60 | median 35 s, slowest 161 s |

For the 24-turn butterfly the first catch holds in about six tries of ten; the others slip and the motor starts over. That
is better than the one in three of the basin test of §14.6. **Inference**: a real approach is not a random state at distance
0.6; the free motion comes near the butterfly along its stable manifold (§14.3), where the error is mostly in the shrinking
direction, which shrinks by itself.

The six rosettes on the lock stay within 0.04 to 0.09 of their loop on average (0.18 at worst), with a mean torque of 0.3 to 1.1 N·m:
the lock keeps trimming and never quite rests. The four caught with the LQR settle towards zero torque. Twenty seconds after
letting go, the stable rosettes (3, 5 and 8 lobes) are still within 0.04; those whose trace lies inside the test's blind band
{12:trace} have drifted by up to 0.6 (the rosette turns slowly); the unstable 7-lobe rosette is gone (1.5), as it must be.

## 14.9 Checks

*Units.* (14.1): N·m × rad/s = W = J/s. (14.3): $\Gamma_E$ in s turns J × rad/s into N·m; $\Gamma_A$ in kg⁻¹m⁻² turns
(kg·m²/s)² into N·m. (14.9): $\Gamma_n\delta\mathbf z_n$ is in N·m.

*Limits.* With $\tau = 0$, (14.1) and (14.2) give the free pendulum's $\dot E = 0$ and $\dot L = -U_1\sin\theta_1 - U_2\sin\theta_2$.
With $w_\tau \to \infty$ in (14.9), $\Gamma_n \to 0$: torque infinitely dear, no correction. With the rod turning evenly,
the denominator of (14.11) is zero and the lock has no solution, as argued.

*Symmetry.* The mirror of §14.5 maps the feedback for $\mathbf z_B$ into the feedback for $-\mathbf z_B$ with $\tau \to -\tau$.

All algebra of this chapter is checked symbolically (Data note 14.5).

---

> **Key result.** The motor's torque feeds energy at the rate $\tau\dot\theta_1$ (14.1) and angular momentum at the rate $\tau$
> (14.2). The catch pumps with energy shaping, whose energy error can only fall (14.4), and steers the swing; it waits for
> the motion to pass within 0.6 of the butterfly or its mirror (14.5); it holds with the periodic LQR (14.9), found by one
> dynamic-programming step repeated backwards round the lap, which shrinks an error to 8 % a lap; it lets go below 0.005. A
> turning rosette is set by two numbers, $E$ and $\bar L$, which one torque $\alpha_0\dot\theta_1 + \alpha_1$ can set because the upper
> rod turns unevenly (14.11), and is turned into place by a phase-locked loop (14.13).

### Problems

1. *Power.* While the upper rod turns at $\dot\theta_1 = -25$ rad/s the motor gives its full 60 N·m forwards. How fast does the
   energy change, and which way? (Answer: −1500 W; the push is against the rod's motion, so energy is taken out.)
2. *The Lyapunov rate.* With only the energy term of (14.3), $\Gamma_E = 0.01$ s and a steady mean $\langle\dot\theta_1^2\rangle = 400$
   rad²/s², show that the energy error decays as $e^{-t/t_E}$ and find $t_E$. (Answer: $\dot E = -4\,(E - E_B)$ s⁻¹, $t_E = 0.25$ s,
   ignoring the clip at 60 N·m.)
3. *One DP step by hand.* For one state number, $\delta z_{n+1} = \delta z_n + \tau_n$ (so $\Phi = b = 1$), $w\Delta t = 1$, $w_\tau = 1$
   and $\Pi_{n+1} = 1$, find $\Gamma_n$ and $\Pi_n$ from (14.9). (Answer: $\Gamma_n = 1/2$, $\Pi_n = 1 + 1 - 1/2 = 3/2$.) Then show that
   repeating the step converges to $\Pi = (1 + \sqrt5)/2$.
4. *Why the variance.* Show that if $\dot\theta_1$ is constant, the two equations (14.10) are proportional, so no torque law of the
   form $\alpha_0\dot\theta_1 + \alpha_1$ can change $E$ without changing $L$ in a fixed ratio. What is that ratio? (Answer:
   $\dot E/\dot L = \dot\theta_1$.)

---

### Data and checks

14.1. **Energy zero.** The page and the code count energy from $V = -19.6$ J hanging (`pendulum.js:31–34`, `hunt.py:44–48`); this
chapter from $V = 0$ hanging (notation.md §3). Every page energy is 19.6 J higher here: drain 60 → 79.6 J; rosettes 262–970 →
281.6–989.6 J; 768, 669, 313, 506 → 787.6, 688.6, 332.6, 525.6 J (check 14m). The page's values appear only in this note;
the text uses the V = 0 values throughout. Energy differences (5 J, 15 J) do not change. The
code's pump threshold for rosettes, "below 0.6 E*" (`pendulum.js:275`, `pumpTo: 0.6`), is a fraction of the old-zero energy; in
this chapter's zero it reads $E < 0.6\,E_R + 7.84$ J. It is a ratio taken against an arbitrary zero, so it is a tuning choice
that only means "well below the target".

14.2. **Code behind the prose** (`public/simulations/fig13/pendulum.js` unless named). The thresholds and limits (5 J,
3 kg·m²/s, 3 s, 0.6, 12 s, 0.005, four laps, 6 s, 0.2, 0.7, 12 %) are the code's settings, l.77 (`SET`: `eTol: 5, aTol: 3,
catchAt: 0.6, waitMax: 12, releaseAt: 0.005`) and l.82 (`WH`: `kpsi: 0.8, detune: 0.12, lockAt: 0.2, lockOut: 0.7`),
matching `tools/fig13/butterfly_control.py` `SETTINGS` (l.366). Torque limit and weights: l.72, `TAU_MAX = 60`, `R = 1e-3`
(w_τ), `Qd = [1, 1, 0.05, 0.05]`; the same `Qd` is used for the distance (l.113) and the cost (l.154), and
`butterfly_control.py` l.29 and l.142 define one `Q`. Control step: l.72, `M = 2400, H = T / M`; the motion inside a step is
followed by `SUB = 4` Runge–Kutta sub-steps of H/4 = 0.277 ms. Φ_n and **b**_n by central differences: l.88. The pump law
(14.3): `butterfly_control.py` l.280, `pendulum.js` l.239. The drain after a miss: l.227–228 (`eLow: 60`, old zero). The
basin trade-off (catchAt 0.2: 29 of 40 within 400 s): comment l.73–76. The motor's list of drawings: `TARGETS`, l.46–61
(ten rosettes; butterflies of 12, 18, 24, 32 turns, with `k` = turns of the bend = lobes). The rosettes' search is the
page's station "The hunt" (page header).

14.3. **Units of the gains.** $\Gamma_E$: s. $\Gamma_A$: 1/(kg·m²). $\Gamma_{I,E}$: a pure number ($\Gamma_{I,E}$
multiplies J·s × rad/s to give N·m). $\Gamma_{I,A}$: 1/(kg·m²·s). The code uses the one number 0.005 (`kI`) for both and
multiplies by 0.05 in the energy memory (`butterfly_control.py` l.280 writes `kI*0.05*zE`, with no comment); with the
units written out these are two gains, so the story names them separately (seam repair, 12 Dec; this was the page's single
$k_I$). The torque weight of (14.8): $w_\tau$ in s·(N·m)⁻², because each state term carries a Δt (cold read, 12 Dec; the code's
`R = 1e-3` is the bare number); the notation tables now give s·(N·m)⁻² too.

14.4. **Running means in the lock.** "Running means over 0.2 s" (page sec. 34) are exponential means updated each control step
with weight $\Delta t/0.2$ s (`pendulum.js:222`); the denominator of (14.11) is floored at 4 rad²/s² (`pendulum.js:281`). Neither is on
the page.

14.5. `notes/fig13/readability/chapters/check_part4.py` checks 14a (14.1), 14b (14.2), 14c (mirror), 14d (14.4), 14e (√0.05),
14f (least effort (14.7); the check uses Lagrange multipliers, the text splits the torques; both give the same minimum), 14g, 14h (one DP step gives (14.9) and keeps the cost quadratic), 14i (14.11), 14j (variance), 14k (14.13), 14l
(energy-neutral strike change), 14m (re-zeroed energies), 14n (Δt = 1.1081 ms). Output in `check_part4.out.txt`, 0 failures. The
measured numbers of §14.6–14.8 (basin counts, multipliers 0.074–0.081, 403 s, 300 releases, Table) are page values, not rerun.

14.6. The page's sum (63) is W = Σ Φ…b_k b_kᵀ(Φ…)ᵀ h = Σ **g**ₖ**g**ₖᵀ h with h the control step (page sec. 32), so its eigenvalues
are Δt² times those of (14.7): 3.5×10⁻⁸/Δt² = 0.0285, 2.6×10⁻⁷ → 0.212, 2.0×10⁻⁵ → 16.3, 4.0×10⁻⁵ → 32.6 (Δt = 1.10809 ms).
The page calls the smallest "a change of the energy" without saying the order depends on units. LaSalle's invariance
principle for (14.4): a standard theorem of stability theory, named from general knowledge; no source was read for it
in this chapter (Open: cite a read source). The 80 J chaos of §14.7: page
sec. 33 says "at 60 J the double pendulum is chaotic" (old zero) with no measurement cited. The release distances of §14.7:
Data note 12.5. The page's own word for the four-step procedure is `design()`, the code's function name; it is kept out of the prose.
`pendulum.js:60` labels the 24-turn butterfly `stability: 'neutral'`; by chapter 12 it is weakly unstable. The label is in live
code and is not changed here.

### Sources used

- K. J. Åström and K. Furuta, "Swinging up a pendulum by energy control", 1996, §3 "Energy control", eqs. (3) and (4)
  (<https://www.control.utoronto.ca/~broucke/ece1653s/Intro/ast_fur96.pdf>). **Read**, 12 December 2026. Used for the energy term
  of (14.3) and its comparison.
- S. Lall, EE363 (Stanford), "Linear quadratic regulator: discrete-time finite horizon"
  (<https://ee363.stanford.edu/lectures/015_dlqr.pdf>): slide 3 (cost), 14 (dynamic-programming principle), 19 (optimal input
  $-(R + B^{\mathsf T}PB)^{-1}B^{\mathsf T}PA\,z$), 20 (Riccati recursion), 21 (summary), 26 (steady state), 27 (time-varying). **Read**,
  12 December 2026. parts.md called this "Boyd's lecture"; the fetched slides carry Lall's name (parts.md and appendix C corrected in the seam repair, 12 Dec).
- E. Ott, C. Grebogi and J. A. Yorke, PRL 64, 1196 (1990); open overview: Wikipedia, "Control of chaos", section "OGY method"
  (<https://en.wikipedia.org/wiki/Control_of_chaos>). **Read** (the overview only), 12 December 2026.
- The least-effort Gramian (14.7) is an **own derivation** with Lagrange multipliers (check 14f); the same matrix is the standard
  controllability Gramian of linear control texts, not reopened here.
- Floquet multipliers and the stable manifold: ChaosBook ch. 5, via {12:floquet}.
