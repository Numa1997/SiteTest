```
Chapter 04 · Phase space in one chapter · Part 1
Draws on: page sec. 12 ("Section" in the list of controls), 22 (det J = 1), 28 (the flow's Jacobian), 44 (the strobe, the
       leaf (73), the book), 43 (72) (the twist), 46 ("Why a loop")
Fixes: sec. 12 ("Poincaré section" defined inside a list of controls → the strobe, defined here, §4.4; its mirrored backward
       passes stated as a fact, §4.4); sec. 22 (det = 1 holds for a conjugate pair, §4.5; ch. 12 applies it); sec. 44's
       leaf (73) rewritten with V = 0 hanging, and its two roots tied to the sign of θ̇₁ with the algebra written out;
       sec. 46 ("a closed loop means a second quantity … that does not change along the motion"): the double pendulum
       has no second global kept quantity; a loop is a KAM torus, §4.8
Provides anchors: 4:floor (4.2); 4:liouville (4.3); 4:strobe (4.5)–(4.7); 4:return-map (4.8); 4:pairs (4.9);
       4:tori (4.10); 4:twist (4.11); 4:kam (4.12)
Notation added: none new for the field: seam repair (12 Dec) writes the flow's velocity field ż(z) (it was 𝐟, which
       clashed with f(υ) of ch. 19); ∇·ż its divergence; p_ς, the momentum of a mode
       coordinate of chapter 3. Φ, 𝒫, D𝒫, ψ, Ω, J, Λ are notation.md's.
Open: the anchors 4:strobe and 4:return-map are attached to (4.5) and (4.8); a citing part that wants "the two roots"
       should cite (4.6) by number or 4:strobe. Not checked here: that Ω₁/Ω₂ changes from torus to torus on a fixed floor of
       the double pendulum (the iso-energetic twist of §4.8 is an Inference).
Cold read (12 Dec): "onion" → a stack of surfaces; Liouville–Arnold needs a connected bounded piece with independent
       quantities; the determinant is written det D𝒫 (no d, which is the twins' gap) and the complex multipliers carry no
       angle letter (α is chapter 14's); the borderline |tr| = 2 named, stability called linear, the island centre an
       Inference (with twist); the twist of the double pendulum marked Inference; ChaosBook cited by version 16 chapter
       titles (ch. 5 "Cycle stability" §5.3, ch. 8 "Hamiltonian dynamics" §8.4, both reread); the remarks on the page's
       (72), (73), sec. 22 and sec. 46 moved to Data note 3.
```

# 4 Phase space in one chapter

## 4.1 The picture: a map of all possible states

A weather map shows, at every place, which way the wind blows. Drop a leaf anywhere and the map tells you where it drifts.
The pendulum has such a map too, but its "places" are states. A state $\mathbf z = (\theta_1, \theta_2, p_1, p_2)$ is four numbers
(chapter 1), so the map is four-dimensional, and at every state Hamilton's equations (1.14) give the direction and speed
in which the state moves. This space of states is called **phase space**. This chapter collects the few facts about it that
the rest of the story uses: where a motion can go (§4.2), what the flow keeps (§4.3), how to see a four-dimensional motion
on a flat page (§4.4–4.5), and what calm and wild motion look like there (§4.6–4.8). One picture per idea.

The two rhythms of chapter 3 do not survive a hard strike, so we need a way of looking at a motion that does not assume
them. That is what the map of states gives us.

## 4.2 The flow and the floor

Write Hamilton's equations (1.14) as one equation for the state:

$$ \dot{\mathbf z}(\mathbf z) = \Big(\frac{\partial H}{\partial p_1},\ \frac{\partial H}{\partial p_2},\ -\frac{\partial H}{\partial\theta_1},\ -\frac{\partial H}{\partial\theta_2}\Big). \tag{4.1} $$

This **velocity field** $\dot{\mathbf z}(\mathbf z)$ is the wind of the weather map, and following it from a starting state is the **flow**. Two motions never cross:
at a crossing the same state would have two futures, which (4.1) forbids.

The energy $H$ does not change along the flow (§1.9): $\dot H = \sum_i(\partial H/\partial\theta_i)\dot\theta_i + (\partial H/\partial p_i)\dot p_i =
\sum_i(\partial H/\partial\theta_i)(\partial H/\partial p_i) - (\partial H/\partial p_i)(\partial H/\partial\theta_i) = 0$. So a motion never leaves the set

$$ \text{the floor:}\qquad H(\mathbf z) = E, \tag{4.2} % anchor 4:floor
$$

a three-dimensional surface in the four-dimensional space, one for each energy. Every strike starts on the floor $E = K$
of its own strike energy (§1.11). Picture a stack of surfaces, one for each energy, that never cut each other: each motion
runs on one of them for ever.

## 4.3 The flow keeps volume (Liouville's theorem)

Take not one starting state but a small blob of them, a drop of ink in the wind. The blob moves, stretches and folds, but
its four-dimensional volume does not change.

**Why.** The volume of a small blob changes at the rate (outflow minus inflow per unit volume) × volume, and that rate is
the divergence of the wind:

$$ \nabla\cdot\dot{\mathbf z} = \sum_{i}\Big(\frac{\partial\dot\theta_i}{\partial\theta_i} + \frac{\partial\dot p_i}{\partial p_i}\Big)
= \sum_i\Big(\frac{\partial^2H}{\partial\theta_i\,\partial p_i} - \frac{\partial^2H}{\partial p_i\,\partial\theta_i}\Big) = 0,\qquad\text{so}\qquad \det\Phi(t) = 1 . \tag{4.3} % anchor 4:liouville
$$

Here $\Phi(t) = \partial\mathbf z(t)/\partial\mathbf z(0)$ is the Jacobian of the flow: a small change $\delta\mathbf z(0)$ of the start becomes
$\delta\mathbf z(t) = \Phi(t)\,\delta\mathbf z(0)$, and $\det\Phi$ is the factor by which small volumes grow. The step from $\nabla\cdot\dot{\mathbf z} = 0$ to
$\det\Phi = 1$: $\Phi$ obeys $\dot\Phi = D\dot{\mathbf z}\,\Phi$ with $\Phi(0) = 1$, and for any such matrix $\frac{d}{dt}\det\Phi = \operatorname{tr}(D\dot{\mathbf z})\det\Phi$; the trace of
$D\dot{\mathbf z}$ is the divergence, zero, so $\det\Phi$ stays 1.

**Meaning.** The flow is like an incompressible fluid. It can squeeze a blob in one direction only by stretching it in
another. There is nowhere for motions to pile up: a Hamiltonian system has no attractor, no state that nearby motions all
fall into. This is the difference between the frictionless pendulum and any real one. (Fact: Tong, §4.2, "Liouville's
theorem states that the area of phase space is invariant under any Hamiltonian evolution", in the words of §4.6.1;
Meiss, Scholarpedia, "Hamiltonian systems", Liouville's theorem section.)

**More than volume.** The flow keeps a finer thing than volume (§4.5 needs this result; only the step-by-step proof
(4.4) may be skipped ★). Take a closed loop of states and carry every point
along with the flow for the same time. The integral $\oint\mathbf p\cdot d\boldsymbol\theta$ does not change:

$$ \frac{d}{dt}\oint\mathbf p\cdot d\boldsymbol\theta = \oint\big(\dot{\mathbf p}\cdot d\boldsymbol\theta + \mathbf p\cdot d\dot{\boldsymbol\theta}\big)
= \oint\big(\dot{\mathbf p}\cdot d\boldsymbol\theta - \dot{\boldsymbol\theta}\cdot d\mathbf p\big)
= -\oint\Big(\frac{\partial H}{\partial\boldsymbol\theta}\cdot d\boldsymbol\theta + \frac{\partial H}{\partial\mathbf p}\cdot d\mathbf p\Big) = -\oint dH = 0 . \tag{4.4} $$

The second step moves the derivative off $d\dot{\boldsymbol\theta}$ by parts, which leaves no boundary term on a closed loop; the third
uses (4.1). $\oint\mathbf p\cdot d\boldsymbol\theta$ is a sum of areas, one in each plane $(\theta_i, p_i)$ of a coordinate and its momentum (by Green's
theorem), so (4.4) says the flow keeps the sum of the areas that a loop encloses in the two planes $(\theta_1, p_1)$ and
$(\theta_2, p_2)$. If the points of the loop are taken at different times, the same holds for $\oint(\mathbf p\cdot d\boldsymbol\theta - H\,dt)$ (Fact:
Meiss, Scholarpedia, "Hamiltonian systems", eq. (9), the Poincaré–Cartan integral invariant). This is what §4.5 uses.

## 4.4 The strobe, the leaf and the book

A four-dimensional motion cannot be drawn. A trick of Poincaré's makes it flat.

**The picture.** A dancer photographed by a strobe light: every flash catches her at one moment, and a hundred flashes on
one plate show her whole dance at a glance (page sec. 44).

**The strobe.** Flash every time the upper rod passes straight down, swinging forwards, and write down where the lower rod
is and how it turns:

$$ \text{strobe:}\quad \theta_1 = 0,\ \ \dot\theta_1 > 0;\qquad\text{record}\ (\theta_2,\ p_2). $$

At a flash $\theta_1 = 0$ is known and $(\theta_2, p_2)$ are recorded; the fourth number, $p_1$, is fixed by the energy. With $\theta_1 = 0$,
the difference of angles is $\Delta = \theta_2$, the height energy is $U_2(1 - \cos\theta_2)$, and (1.13) reads

$$ E = \frac{B\,p_1^2 - 2C\cos\theta_2\,p_1p_2 + A\,p_2^2}{2\det M(\theta_2)} + U_2(1 - \cos\theta_2),\qquad \det M(\theta_2) = AB - C^2\cos^2\theta_2 . \tag{4.5} % anchor 4:strobe
$$

**Its two roots.** Write $T = E - U_2(1 - \cos\theta_2)$: the energy left over for motion at this pose, which is the kinetic energy at the flash. Multiply (4.5) by
$2\det M$ and order by powers of $p_1$:

$$ B\,p_1^2 - 2C\cos\theta_2\,p_2\;p_1 + \big(A\,p_2^2 - 2\det M\,T\big) = 0 .$$

The quadratic formula gives $p_1 = \big[C\cos\theta_2\,p_2 \pm \sqrt{C^2\cos^2\theta_2\,p_2^2 - B(Ap_2^2 - 2\det M\,T)}\big]/B$. Under the root,
$C^2\cos^2\theta_2\,p_2^2 - AB\,p_2^2 = -\det M\,p_2^2$, so

$$ p_1 = \frac{C\cos\theta_2\,p_2 \pm \sqrt{\det M(\theta_2)\,\big(2BT - p_2^2\big)}}{B} . \tag{4.6} $$

Which root is which? By (1.12), $\dot\theta_1 = (B\,p_1 - C\cos\theta_2\,p_2)/\det M$. Put in (4.6): the $C\cos\theta_2\,p_2$ cancels and

$$ \dot\theta_1 = \pm\sqrt{\frac{2BT - p_2^2}{\det M(\theta_2)}} . \tag{4.7} $$

The upper sign is the forward pass, the lower the backward pass. So the strobe's rule "$\dot\theta_1 > 0$" picks the $+$ root,
and the recorded pair $(\theta_2, p_2)$ fixes the whole state.

**The leaf.** At one energy $E$ the recorded points fill the region where the root is real, $p_2^2 \le 2BT$, that is

$$ p_2^2 \le 2B\big[E - U_2(1 - \cos\theta_2)\big] .$$

This region is the **leaf** of energy $E$: a band over $-\pi < \theta_2 \le \pi$, widest at $\theta_2 = 0$, narrowest at $\theta_2 = \pi$. On its edge
$\dot\theta_1 = 0$: the upper rod passes the bottom at rest. At $\theta_2 = 0$ the edge is $E = p_2^2/(2B)$, the cheapest strike $K_{\min}$ of
(2.6): the leaf's edge and the bowl of chapter 2 are the same curve. If $E < 2U_2$ the lower rod cannot reach straight up and
the leaf does not reach $\theta_2 = \pi$. Stack the leaves by energy and you get the **book**, the three-dimensional space
$(\theta_2, p_2, E)$; chapter 16 places the sheet of strikes in it as a wall {16:wall}.

**Backward passes, mirrored.** A backward pass at the state $(0, \theta_2, p_1, p_2)$ is, by the mirror (1.19), a forward pass of
the mirror-image motion at $(0, -\theta_2, -p_1, -p_2)$. So recording a backward pass at $(-\theta_2, -p_2)$ draws a forward pass of a
true motion on the same leaf, and the strobe can use both passes without leaving the rule. Fig. 13's own section picture
does this (how it is drawn is appendix B {B:figures}).

The strobe is what other books call a **Poincaré section**; "strobe" is used here so that the word "section" can stay with
the parts of this text. Film 14, "One kick, one map, one book" (page sec. 43), shows the strobe flashing and the leaves
stacking.

## 4.5 The return map keeps area

Following the flow from one flash to the next defines a map of the leaf to itself:

$$ \mathcal P:\ (\theta_2,\ p_2)_n \mapsto (\theta_2,\ p_2)_{n+1},\qquad D\mathcal P = \frac{\partial(\theta_2, p_2)_{n+1}}{\partial(\theta_2, p_2)_n},\qquad \det D\mathcal P = 1 . \tag{4.8} % anchor 4:return-map
$$

**Why the determinant is 1.** Draw a small closed loop on the leaf. Its points have the same energy and $\theta_1 = 0$. Carry
each point along its motion to its next flash: the image is a loop on the same leaf, its points reached at
different times. By the Poincaré–Cartan invariant (§4.3), $\oint(\mathbf p\cdot d\boldsymbol\theta - H\,dt)$ is the same on both loops. On a
leaf two terms vanish: $d\theta_1 = 0$, since every point has $\theta_1 = 0$; and $\oint H\,dt = E\oint dt = 0$, since $H = E$ on the whole
loop and $t$ returns to its start. What remains is $\oint p_2\,d\theta_2$, the area the loop encloses in the plane $(\theta_2, p_2)$. So
the loop and its image enclose the same area, for every small loop, and a map that keeps every small area has
$\det D\mathcal P = 1$. (Fact: Meiss, Scholarpedia, "Hamiltonian systems", section on Poincaré maps: for the section $q_n = 0$,
$\dot q_n > 0$, $H = E$, "the resulting return map to Q is symplectic"; in two dimensions that is area-keeping.)

**Where it holds, and where not.** The argument used that the recorded pair is a coordinate and *its own* momentum, a
conjugate pair. In $(\theta_2, p_2)$ the return map keeps area exactly. In a pair that is not conjugate, such as $(\theta_2, p_1)$, it
need not; at a fixed point it still has determinant 1, but not in general (Data note 3). Chapter 12
applies (4.8) to closed orbits and gives the weight that converts one area into the other {12:area}.

## 4.6 Multipliers come in pairs

A **fixed point** of $\mathcal P$ is a point that returns to itself after one flash: a closed orbit of the pendulum. Near it,
$\mathcal P$ acts on a small displacement as the 2 × 2 matrix $D\mathcal P$. Its eigenvalues, the **multipliers** $\Lambda$, say what happens
to a small displacement in one lap: along an eigenvector it is multiplied by $\Lambda$. The eigenvalues of a 2 × 2 matrix solve
$\Lambda^2 - (\text{trace})\,\Lambda + \text{determinant} = 0$. With $\det D\mathcal P = 1$ from (4.8):

$$ \Lambda^2 - (\operatorname{tr}D\mathcal P)\,\Lambda + 1 = 0,\qquad \Lambda_+\Lambda_- = 1 . \tag{4.9} % anchor 4:pairs
$$

The product of the roots of a quadratic is its constant term. So the multipliers come as $\Lambda$ and $1/\Lambda$, and, apart from
the borderline $|\operatorname{tr}| = 2$ (a double root $\Lambda = \pm1$), there are two kinds of fixed point:

- $|\operatorname{tr}| < 2$: the roots are a complex pair, $\Lambda_\pm = \tfrac12\operatorname{tr} \pm \tfrac{i}{2}\sqrt{4 - \operatorname{tr}^2}$, both of size 1. In the
  linear picture a nearby point circles round the fixed point: **linearly stable** (elliptic). Inference: with twist (§4.8),
  the fixed point is the centre of an island of loops (Data note 3).
- $|\operatorname{tr}| > 2$: the roots are real, $\Lambda$ and $1/\Lambda$ with $|\Lambda| > 1$. A nearby point is pushed away along one direction by
  $\Lambda$ per lap while squeezed along the other: **unstable**, a saddle.

A fixed point that attracts from every side, $|\Lambda_\pm| < 1$, is impossible: it would shrink areas. The test on the trace
and its use for the butterfly belong to chapter 12 {12:trace}. (Fact: ChaosBook, version 16, ch. 8 "Hamiltonian dynamics",
§8.4: for a symplectic map, if $\Lambda$ is a multiplier so is $1/\Lambda$; ch. 5 "Cycle stability", §5.3: the multipliers of a closed
orbit are the same whichever point of it the strobe catches.)

## 4.7 Calm motion: tori, actions, angles

**The simplest case.** The small swings of chapter 3 are two separate springs. Each keeps its own energy, so the motion
keeps two numbers, and its state, four numbers with two kept, moves on a two-dimensional surface. Each spring runs round
its own ellipse in its own plane, $(\varsigma_i, \dot\varsigma_i)$ of chapter 3, so the surface is "an ellipse times an ellipse": a **torus**, the surface
of a doughnut. The two directions round the doughnut are the two rhythms.

**In general.** When a system of two coordinates keeps two independent quantities (the energy and one more, with a
technical condition, "in involution"), the Liouville–Arnold theorem says that each connected, bounded piece of a set where
both are fixed (and where the two are independent) is a torus, and that on it one can choose two **angles** $\psi_1, \psi_2$ that advance at steady rates and two **actions** $J_1, J_2$ that
label the torus (Fact: Tong, §4.5.2, eqs. (4.131)–(4.132) and the unnumbered "Liouville's Theorem on Integrable
Systems"; Meiss, Scholarpedia, "Hamiltonian systems", eq. (11)):

$$ \dot J_i = 0,\qquad \dot\psi_i = \Omega_i(J_1, J_2),\qquad J_i = \frac{1}{2\pi}\oint_{\text{round the }i\text{-th way}}\mathbf p\cdot d\boldsymbol\theta . \tag{4.10} % anchor 4:tori
$$

The action is an area divided by $2\pi$. **Check on one mode of chapter 3.** With mode coordinate $\varsigma$, inertia $\iota$ and momentum $p_\varsigma = \iota\dot\varsigma$, the ellipse
$p_\varsigma^2/(2\iota) + \tfrac12\iota\omega^2\varsigma^2 = E$ has semi-axes $\sqrt{2\iota E}$ and $\sqrt{2E/(\iota\omega^2)}$, so area $\pi\cdot2E/\omega$ and $J = E/\omega$. Then $E = \omega J$ and $\Omega = \partial E/\partial J = \omega$, the spring's rate,
as it must be.

**The torus on the strobe.** A torus in the three-dimensional floor meets the strobe's two-dimensional leaf in a closed
curve. A calm motion's flashes all fall on that curve, one after another, going round it: a **loop** of dots.

## 4.8 Twist, KAM, islands and the sea

**Twist.** Two nearby tori, actions $J$ and $J + \delta J$, have nearly equal rates. Start one motion on each. Their angles are
$\psi(t) = \psi(0) + \Omega(J)\,t$, so the difference grows as

$$ \delta\psi(t) = \delta\psi(0) + \frac{\partial\Omega}{\partial J}\,\delta J\;t . \tag{4.11} % anchor 4:twist
$$

The gap grows in proportion to time, like two runners at almost
the same pace, not exponentially as for chaotic motion {5:lyapunov}. $\partial\Omega/\partial J$ is the **twist**: how the rate changes from
torus to torus. On the strobe, twist means that neighbouring loops turn at different speeds, like the lanes of a running
track. The linear swings of chapter 3 have no twist ($\Omega_i = \omega_i$ for every $J$). Inference: a real pendulum swung wider is
slower (chapter 3, §3.6), so the double pendulum's calm motions twist too. Not checked here: that on a fixed floor the
*ratio* $\Omega_1/\Omega_2$ changes from torus to torus, which is what KAM needs below.

**Is the double pendulum one of these systems?** No. It keeps the energy, but no second quantity defined on the whole of
phase space. (Fact: H. R. Dullin, *Melnikov's method applied to the double pendulum*, Z. Phys. B 93, 521 (1994): "Melnikov's
method is applied to the planar double pendulum proving it to be a chaotic system", abstract, preprint read; Salnikov,
arXiv:1303.4904, proves non-integrability in constant gravity, abstract read.) Two special cases are integrable: no gravity
($g = 0$, where $L = p_1 + p_2$ is kept) and no tie ($C = 0$, two separate pendulums) (Fact: Dullin, §2).

**KAM in words.** The KAM theorem (Kolmogorov, Arnold, Moser) says what happens between these extremes. Take an integrable
system with twist,

$$ \det\Big(\frac{\partial\Omega_i}{\partial J_j}\Big) \ne 0\qquad\text{(the rates change from torus to torus)}, \tag{4.12} % anchor 4:kam
$$

and add a small push that is not integrable. Then most tori survive, slightly bent; the surviving tori fill more and more
of phase space as the push gets smaller. The tori that break are those whose two rhythms are in, or too near, a
whole-number ratio; there the push builds up lap after lap, and the torus breaks into a chain of small **islands** with thin
layers of chaotic motion between them. (Fact: Chierchia and Mather, "Kolmogorov–Arnold–Moser theory", Scholarpedia
5(9):2123, introduction: "most (in measure theoretic sense) of such tori persist (slightly deformed) under small Hamiltonian
perturbations"; "Remarks": non-degeneracy means the frequency map is a local diffeomorphism. Meiss, Scholarpedia,
"Hamiltonian systems", KAM section: island chains and chaotic layers.) On a fixed floor the condition that matters is that
the *ratio* of the two rates changes from torus to torus, Arnold's iso-energetic version (Chierchia and Mather, "Iso-energetic
tori and perpetual stability").

**Two degrees of freedom: walls.** For a system of two coordinates a surviving torus is a two-dimensional surface inside the
three-dimensional floor, and it divides the floor, as a closed surface divides a room. A motion between two tori can never
cross them (Fact: Chierchia and Mather, same section: "such tori separate the energy level, and a generic trajectory
either lies on an invariant torus or is trapped among two of them"). On the strobe the surviving loops are fences the
chaotic dots cannot cross.

**What a loop on the strobe means.** So the picture of the double pendulum's leaf is: closed loops (KAM tori) around stable
fixed points, the **islands**; between and around them, dots that scatter over an area, the chaotic **sea**. A calm motion
whose dots draw a loop does keep a second quantity, its action on that torus, but only there, for the motions of that
island; there is no formula for it that holds on the whole floor, because the sea has none. Film 15,
part 2, "Some swings are calm" (from 1:25), shows a loop and a scatter side by side; the islands of the strike sheet are
chapter 16 {16:islands-on-mirror}.

> **Key result.** States form a four-dimensional phase space; the flow (4.1) keeps the energy, so each motion runs on its
> floor $H = E$ (4.2), and it keeps volume, $\det\Phi = 1$ (4.3). The strobe ($\theta_1 = 0$, $\dot\theta_1 > 0$, record $(\theta_2, p_2)$) turns the
> motion into dots on a leaf (4.5); the energy fixes $p_1$ by one of two roots, the sign of $\dot\theta_1$ (4.6)–(4.7). The return map
> keeps area in the conjugate pair $(\theta_2, p_2)$ (4.8), so its multipliers come as $\Lambda$, $1/\Lambda$ (4.9). Calm motion lies on tori
> labelled by actions and turning at rates $\Omega(J)$ (4.10); nearby tori drift apart linearly through the twist (4.11). The
> double pendulum is not integrable: KAM (4.12) keeps most tori as islands in a chaotic sea, and each loop on the strobe is
> one of them, not a sign of a second kept quantity everywhere.

### Checks

*Units.* In (4.5), $Bp_1^2/\det M$ is $\mathrm{kg\,m^2}\cdot(\mathrm{kg\,m^2/s})^2/(\mathrm{kg^2m^4}) = \mathrm J$. In (4.7), $(2BT - p_2^2)/\det M$ is
$(\mathrm{kg\,m^2/s})^2/(\mathrm{kg^2m^4}) = \mathrm s^{-2}$, a squared rate. In (4.10), $\oint p\,d\theta$ is $\mathrm{kg\,m^2/s} = \mathrm{J\,s}$, an action.

*Limit.* At $\theta_2 = 0$, (4.7) gives $\dot\theta_1 = \pm\sqrt{(2BE - p_2^2)/(AB - C^2)}$, which vanishes at $E = p_2^2/(2B)$: the cheapest strike
(2.6) leaves the upper rod still, as chapter 2 found by another road.

*Worked example, checked two ways.* The strike of chapter 1, $\mathbf p = (3.03,\ 4.03)$, $E = 32.15$ J, is a state with $\theta_1 = \theta_2 = 0$,
so it lies on the strobe's plane at $\theta_2 = 0$. Its two roots by (4.6), with $\det M(0) = \tfrac{7}{36}$, $C = \tfrac12$, $B = \tfrac13$:
$2BE - p_2^2 = 21.433 - 16.241 = 5.192$; $\sqrt{\tfrac{7}{36}\cdot5.192} = 1.0048$; $p_1 = (2.015 \pm 1.005)\cdot3 = 9.06$ or $3.03$. The strike's own
$p_1 = 3.03$ is the minus root, so by (4.7) its upper rod passes backwards: $\dot\theta_1 = -\sqrt{5.192\cdot36/7} = -5.17$ rad/s, the value
chapter 1 found from (1.12). Other way: the plus root $p_1 = 9.06$ gives $\dot\theta_1 = \tfrac{12}{7}(9.06) - \tfrac{18}{7}(4.03) = 15.53 - 10.36 = +5.17$
rad/s. Same size, opposite sign, as (4.7) says.

### Problems

1. Show that at $E = 2U_2 = 9.8$ J (equal rods) the leaf just reaches $\theta_2 = \pi$, as a single point $p_2 = 0$. What does the
   pendulum do there? (Answer: $T = E - 2U_2 = 0$, so $p_2^2 \le 0$ and all speeds vanish. The only state there is the
   pendulum at rest in the pose $(0, \pi)$, upper rod hanging, lower rod straight up: a resting pose of the reversal's fixed
   set (1.20). It is an unstable equilibrium, which a motion of exactly this energy can only approach, never reach.)
2. Show that a 2 × 2 matrix with determinant 1 and trace 2.5 has the multipliers $\Lambda = 2$ and $1/\Lambda = \tfrac12$: a small
   step along one eigenvector doubles, one along the other halves, and a small circle goes to an ellipse of the same area.
   Why can a map of the leaf never have both multipliers below 1? (Answer: $\Lambda^2 - 2.5\Lambda + 1 = 0$ gives 2 and ½. The
   product of the multipliers is the determinant, 1 by (4.9), so if one is below 1 in size the other is above. Careful: the
   ellipse's half-axes are 2 and ½ only when the two eigenvectors are perpendicular; $\begin{pmatrix}2&1\\0&\frac12\end{pmatrix}$ has
   the same multipliers but stretches a circle into half-axes 2.25 and 0.44.)
3. For one mode, check $J = E/\omega$ by computing $\oint p_\varsigma\,d\varsigma$ along $\varsigma = \hat\varsigma\sin\omega t$, $p_\varsigma = \iota\hat\varsigma\omega\cos\omega t$ over one
   period. (Answer: $\oint p_\varsigma\,d\varsigma = \int_0^{2\pi/\omega}\iota\hat\varsigma^2\omega^2\cos^2\omega t\,dt = \pi\iota\hat\varsigma^2\omega$ and $E = \tfrac12\iota\omega^2\hat\varsigma^2$, so
   $J = \tfrac12\iota\hat\varsigma^2\omega = E/\omega$.)
4. Why does a backward pass, recorded at $(-\theta_2, -p_2)$, land on the same leaf? (Answer: the mirror (1.19) keeps $H$, so the
   mirror image has the same energy, and it passes forwards.)

---

### Data and checks

1. Algebra: `part1_checks.py` in this folder, tags `4.div` (4.3), `4.DfJS`, `4.sympl` (the stronger symplectic form of
   §4.3 ★), `4.loop` (4.4), `4.leaf` (4.5), `4.roots` (4.6), `4.sign` (4.7, checked numerically at three points),
   `4.edge` (leaf edge = (2.6)), `4.pairs` (4.9), `4.J` (action of a spring), `4.twist` (4.11), `4.ex` (worked example),
   `4.pb1`, `4.pb3` (problems). All pass.
2. Nothing in this chapter is measured. The pictures it names are the page's: Fig. 13's section view (page sec. 12, drawn
   as appendix B describes), film 14 and film 15 part 2.
3. Where this chapter corrects or renames the page. (4.5) is the page's (73) with the old zero of $V$: with $V = 0$ hanging,
   its $-U_1 - U_2\cos\theta_2$ becomes $U_2(1 - \cos\theta_2)$. (4.11) is the page's (72), with $\psi, J$ for its $\varphi, I$. The page's
   sec. 22 states det = 1 for the pair $(\theta_2, p_1)$; that holds at a fixed point (where the two maps are similar matrices) but not in general. The page's sec. 46 ("a closed loop of dots means a second quantity … that does
   not change along the motion") is true only in the local sense of §4.8. That an elliptic fixed point of an area-keeping
   map with twist is surrounded by closed loops is the form KAM takes for such maps (Moser's twist theorem); no source
   read for this chapter states it for maps in so many words, so §4.6 marks it Inference, and it was not checked for any
   particular fixed point of this pendulum.

### Sources used

- D. Tong, *Classical Dynamics*, §4.2 (Liouville's theorem; the sentence quoted is in §4.6.1), §4.4 (canonical
  transformations), §4.5.2 eqs. (4.131)–(4.132) and the unnumbered Liouville theorem on integrable systems,
  <https://www.damtp.cam.ac.uk/user/tong/dynamics.html>. Read in this thread (davidtong.org copy). Tong does not treat KAM or
  Poincaré sections.
- J. D. Meiss, "Hamiltonian systems", Scholarpedia 2(8):1943 (2007): eq. (1) the flow, Liouville's theorem, eq. (9)
  Poincaré–Cartan invariant, eq. (10) symplectic maps and the return map to a section, eq. (11) action-angle variables, KAM
  section, <http://www.scholarpedia.org/article/Hamiltonian_systems>. Read in this thread.
- L. Chierchia and J. N. Mather, "Kolmogorov–Arnold–Moser theory", Scholarpedia 5(9):2123 (2010): introduction, "Remarks",
  "Iso-energetic tori and perpetual stability", <http://www.scholarpedia.org/article/Kolmogorov-Arnold-Moser_theory>. Read in
  this thread.
- H. R. Dullin, *Melnikov's method applied to the double pendulum*, Z. Phys. B 93, 521–528 (1994): abstract, eqs. (1)–(2),
  §2 (integrable cases), §4; preprint <https://secure.maths.usyd.edu.au/u/dullin/preprints/dopePRELIM.pdf>. Read in this thread.
- Salnikov, non-integrability of the double pendulum in constant gravity, arXiv:1303.4904, <https://arxiv.org/abs/1303.4904>.
  Abstract read in this thread (author's initials not recorded here; take them from the arXiv page).
- P. Cvitanović et al., *ChaosBook.org*, version 16: ch. 5 "Cycle stability" (file `invariants.pdf`, hence the old
  label "Invariants"), §5.3 "Floquet multipliers are invariant"; ch. 8 "Hamiltonian dynamics", §8.4 "Symplectic maps"
  ("if Λ is an eigenvalue of J, so are 1/Λ, Λ* and 1/Λ*"), <https://chaosbook.org>. Read by the derivation-check thread;
  both places reread in the cold read, 12 December 2026.
