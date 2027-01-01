```
Chapter 16 · Where the strikes sit among all motions · Part 5
Draws on: page section 44 (wall and mirror parts; the strobe and leaf themselves are chapter 4), section 55 problems 2–3
Fixes: (73) is (1.13) at θ₁ = 0, now said and rewritten with V = 0 hanging; leaf, book and wall get one picture (16.1);
       the reversal's fixed set is four planes, not "exactly θ = 0" (notation.md "mirror"; audit Part V, sec. 44);
       page problem 3 ("the strikes, and only they") rewritten; file names out of the prose (Data note 16.x)
Provides anchors: 16:wall (16.5)–(16.6), 16:islands-on-mirror (16.12) and the argument around it
Notation added: E_k(θ₂) = E − U₂(1 − cos θ₂), the motion energy left at the flash (1), merged into notation.md as
                E_k = E − V. Seam repair (12 Dec): the second involution is written R𝒫 (no letter; U is the height-energy
                family); the reversed motion is θ_R, p_R (not ϑ, π); times t_r (flash to flash) and t_h (half period) replace τ, u, v, w;
                the state is z (not x). (Old note: U is Latin U, not U₁, U₂; if the assembly finds the clash
                too close, ς or ι from notation.md §6 can replace it.)
Open: (1) [resolved in the seam repair, 12 Dec: notation.md keeps the strobe θ̇₁ > 0 and says that the stored leaf and
      book data are the branch θ̇₁ < 0, the same picture turned half a turn] the stored leaf is the branch θ̇₁ < 0, while notation.md defines the strobe with θ̇₁ > 0; section 16.3 shows the
      two leaves are one picture turned half a turn, but the assembly should say once which branch every leaf figure
      shows. (2) The second mirror line of the leaf, θ₂ = π (lower rod straight up), has not been counted in the data.
      (3) The full text of Lamb and Roberts 1998 was not read; it is now only listed, not used.
Cold read (12 Dec, P5): the wall is the sheet *folded* along θ̇₁ = 0 (one branch shows one side; the other side arrives by
      the point mirror); root formula numbered (16.3a); section references written §16.5; R named "time reversal with the
      mirror" where it is introduced; the reversal check of §16.6 limited to islands and sea (finite-watch verdicts at Rz
      are about the motion before z); wall-against-leaf offsets given as three rings at 91.0, 91.1, 91.2 J and in the gap's
      own units; "So the islands … are of the first kind" softened to an expectation; "middle, the widest place" → "axis of
      symmetry"; remarks about the page and file names moved to the Data notes.
```

# 16 Where the strikes sit among all motions

## 16.1 The picture

A dancer is photographed by a strobe light: every flash catches her at one moment, and a hundred flashes on one plate show
her whole dance at once. Chapter 4 built such a strobe for the pendulum {4:strobe}: flash whenever the upper rod passes
straight down, and write down only the lower rod, its angle $\theta_2$ and its momentum $p_2$. One energy gives one plate,
the **leaf**.

Now think of a library shelf, read from the side. Each leaf is a page lying flat, $\theta_2$ across and $p_2$ deep; the
pages are stacked upward by their energy $E$, low energies at the bottom. That stack is the **book**, a solid block with
axes $(\theta_2, p_2, E)$. Push a knife straight down through the middle of the book, along the line $\theta_2 = 0$ of
every page. The cut face is a flat **wall** standing upright inside the book, $p_2$ across and $E$ up.

The map of times raises a question: why is our sheet of strikes so much calmer than we might expect? The answer is that the
wall is the sheet of strikes of Parts I and II, stood on its edge and folded once, for every strike is a flash with the lower
rod hanging. Each point of the wall stands for two strikes, one on each side of the line where the upper rod is left still; a
book of one strobe branch shows one side directly, and the other side as its point-mirror image. The wall is also not a random
cut through the book. It is a **mirror line** of the time reversal: the book is symmetric about it, and the calm islands of
every page sit on it like beads on a string. That is why the sheet of strikes is so much more orderly than a typical slice of
the pendulum's motion.

(Film 14, scenes on the strobe and the book, shows this picture moving: the map stands up as a wall in a book of leaves.
Its pointer and caption are in chapter 15, section 15.6, because the film also uses chapter 17.)

## 16.2 The model

All of this is already defined.

- The state is $(\boldsymbol\theta, \mathbf p) = (\theta_1, \theta_2, p_1, p_2)$; the energy is (1.13) with the height
  energy zero when both rods hang:
  $$ H = \tfrac12\,\mathbf p^{\mathsf T}M(\Delta)^{-1}\mathbf p + U_1(1-\cos\theta_1) + U_2(1-\cos\theta_2),\qquad
     \Delta = \theta_2 - \theta_1 . \tag{16.1} $$
  For the equal rods $A = \tfrac43$, $B = \tfrac13$, $C = \tfrac12$ kg m², $U_1 = 14.7$ J, $U_2 = 4.9$ J (chapter 1).
- A motion stays on its **floor**, $H = E$ {4:floor}.
- The **strobe** flashes when $\theta_1 = 0$ with the upper rod turning one chosen way; it records $(\theta_2, p_2)$
  {4:strobe}. The flash-to-flash map is the return map $\mathcal P$ {4:return-map}.
- A **strike** is the state $\theta_1 = \theta_2 = 0$ with momenta $(p_1, p_2)$; its energy is $E = K(p_1,p_2)$, (1.17),
  (1.18) {2:sheet}.
- The **mirror** (1.19) is $(\boldsymbol\theta, \mathbf p) \to (-\boldsymbol\theta, -\mathbf p)$ {1:mirror}; the
  **time reversal** (1.20) is $R: (\boldsymbol\theta, \mathbf p, t) \to (-\boldsymbol\theta, \mathbf p, -t)$
  {1:reversal}. It is time reversal *with the mirror*: the reversal a physicist first thinks of, $\mathbf p \to -\mathbf p$
  at fixed angles, is $R$ followed by the mirror (1.19). This chapter proves what (1.20) states and uses it.

## 16.3 The leaf: which momenta a flash allows

At a flash $\theta_1 = 0$, so $\Delta = \theta_2$ and $\cos\Delta = \cos\theta_2$. Write $c = \cos\theta_2$ and
$\det M = AB - C^2c^2$ (it lies between 0.194 and 0.444 kg² m⁴ for the equal rods). Put $\theta_1 = 0$ into
(16.1) and use the inverse matrix (1.12):

$$ E = \frac{B\,p_1^2 - 2Cc\,p_1p_2 + A\,p_2^2}{2\det M} + U_2(1 - \cos\theta_2). \tag{16.2} $$

It is nothing new: it is the energy (1.13) evaluated on the strobe, with the height energy zero when both rods hang
(Data note 16.2a).

**The motion energy left at the flash.** Move the height term to the left and name what remains,

$$ E_k(\theta_2) = E - U_2(1-\cos\theta_2). \tag{16.3} $$

It is the energy of motion the pendulum has at that flash: the total, less what it costs to lift the lower rod to the
angle $\theta_2$.

**Solve for $p_1$.** Multiply (16.2) by $2\det M$ and collect the powers of $p_1$:

$$ B\,p_1^2 - 2Cc\,p_2\,p_1 + \big(A\,p_2^2 - 2\det M\,E_k\big) = 0 . $$

The two roots are

$$ p_1 = \frac{Cc\,p_2 \pm \sqrt{\mathcal D}}{B},\qquad
   \mathcal D = C^2c^2p_2^2 - B\big(A\,p_2^2 - 2\det M\,E_k\big). \tag{16.3a} $$

Simplify the discriminant $\mathcal D$. Its $p_2^2$ terms are $(C^2c^2 - AB)\,p_2^2 = -\det M\,p_2^2$, so

$$ \mathcal D = \det M\,\big(2B\,E_k - p_2^2\big). \tag{16.4} $$

**Which root is which.** The upper rod's speed is the first of Hamilton's equations, (1.14), $\dot\theta_1 = \partial H/\partial p_1$.
At the flash this is

$$ \dot\theta_1 = \frac{B\,p_1 - Cc\,p_2}{\det M}. $$

Put in the root: $B p_1 - Cc\,p_2 = \pm\sqrt{\mathcal D}$. So

$$ \dot\theta_1 = \pm\frac{\sqrt{\mathcal D}}{\det M} = \pm\sqrt{\frac{2B\,E_k - p_2^2}{\det M}} . \tag{16.5} $$

The plus root is the upper rod passing the bottom one way, the minus root the other way. Choosing one root is choosing the
strobe's "one chosen way".

**What the leaf covers.** A flash exists only where $\mathcal D \ge 0$. Since $\det M > 0$, (16.4) asks

$$ p_2^2 \le 2B\,E_k(\theta_2) = 2B\big[E - U_2(1-\cos\theta_2)\big]. $$

*Picture.* On the edge of the leaf, $\dot\theta_1 = 0$: the upper rod is momentarily still at the bottom. Then the lower
rod carries all the motion, $p_2 = B\dot\theta_2$, and its energy of motion is $\tfrac12 B\dot\theta_2^2 = p_2^2/(2B)$. The
edge is where that energy uses up all of $E_k$. Inside the leaf the upper rod moves too, and the two roots tell which way.

*Check, equal rods, $\theta_2 = 0$:* $p_2^2 \le \tfrac23 E$. At the stored leaf's 91.06 J, $|p_2| \le \sqrt{60.71} =
7.79$ kg m²/s, the range of the stored leaf's middle column (Data note 16.2).

**The two roots are one picture.** The mirror (1.19) sends $(\theta_1, \theta_2, p_1, p_2)$ to $(-\theta_1, -\theta_2, -p_1,
-p_2)$. It keeps $\theta_1 = 0$, keeps $E$ (the energy is even in $\boldsymbol\theta$ and quadratic in $\mathbf p$), and by
(16.5) with $p_1, p_2 \to -p_1, -p_2$ it flips the sign of $\dot\theta_1$. So the leaf of the minus root is the leaf of the
plus root turned half a turn about its centre, $(\theta_2, p_2) \to (-\theta_2, -p_2)$. The stored leaf is the minus
root, $\dot\theta_1 < 0$ (Data note 16.2); chapter 4's strobe takes the plus root; they show the same thing.

## 16.4 The wall: the strikes stood on edge ★

Every strike starts with $\theta_1 = \theta_2 = 0$. That is a flash ($\theta_1 = 0$) whose lower rod hangs
($\theta_2 = 0$). So every strike is a point of the line $\theta_2 = 0$ of the leaf of its own energy, on the branch
given by the sign of its $\dot\theta_1$. Collect them over all energies, and the strikes fill the part of the plane
$\theta_2 = 0$ above the bowl (below), once on each branch: the wall.

**The fold.** The renaming below sends two strikes to each wall point $(p_2, E)$, the two roots of (16.3a): one with
$\dot\theta_1 > 0$, one with $\dot\theta_1 < 0$. So a book of one branch holds only half the sheet, the strikes on one side of
the line $\dot\theta_1 = 0$. The other half is not lost: the mirror (1.19) sends a strike $(p_1, p_2)$ with $\dot\theta_1 > 0$
to the strike $(-p_1, -p_2)$ with the same energy and $\dot\theta_1 < 0$, which sits on the same wall at $(-p_2, E)$. So the
wall of one branch is the whole sheet folded along the line $\dot\theta_1 = 0$, with the far half turned through its centre
first. The fold line is the bowl, the wall's lower edge.

To draw the sheet of strikes as the wall, each strike $(p_1, p_2)$ must be renamed by its wall coordinates $(p_2, E)$ and
its side, the sign of $\dot\theta_1$. Here is the renaming, one step at a time.

*Energy.* $E = K(p_1, p_2)$ by (1.18).

*Side.* At $\boldsymbol\theta = 0$, $c = 1$ and $\det M = AB - C^2 = \tfrac49 - \tfrac14 = \tfrac{7}{36}$ kg² m⁴, so

$$ \dot\theta_1 = \frac{B\,p_1 - C\,p_2}{AB - C^2} = \frac{36}{7}\Big(\frac{p_1}{3} - \frac{p_2}{2}\Big)
   = \frac{12}{7}\,p_1 - \frac{18}{7}\,p_2 . \tag{16.6} % anchor 16:wall $$

It vanishes on the line $p_1 = \tfrac{C}{B}p_2 = \tfrac32 p_2$, the line that cuts the sheet into its two sides {2:sides}.
Strikes on one side leave the upper rod swinging one way, those on the other side the other way.

*Back from $(p_2, E)$ to $p_1$.* For given $p_2$ and $E$, the roots (16.3a) with (16.4) at $\theta_2 = 0$ ($c = 1$,
$E_k = E$) give the two strikes

$$ p_1 = \tfrac32\,p_2 \pm \tfrac{\sqrt{\mathcal D}}{B} = \tfrac32\,p_2 \pm 3\sqrt{\tfrac{7}{36}\big(\tfrac23E - p_2^2\big)}
   = \tfrac32\,p_2 \pm \tfrac{7}{12}\sqrt{\tfrac{24}{7}E - \tfrac{36}{7}p_2^2}. $$

(Last step, in terms of the one quantity $\tfrac23E - p_2^2$: on the left $3\sqrt{\tfrac{7}{36}(\tfrac23E - p_2^2)} = \tfrac{\sqrt7}{2}\sqrt{\tfrac23E - p_2^2}$;
on the right $\tfrac{24}{7}E - \tfrac{36}{7}p_2^2 = \tfrac{36}{7}(\tfrac23E - p_2^2)$, so $\tfrac{7}{12}\sqrt{\tfrac{36}{7}(\tfrac23E - p_2^2)}
= \tfrac{7}{12}\cdot\tfrac{6}{\sqrt7}\sqrt{\tfrac23E - p_2^2} = \tfrac{\sqrt7}{2}\sqrt{\tfrac23E - p_2^2}$. The same.) The stored wall was drawn with
this formula (Data note 16.1).

**The bowl.** The wall has a lower edge: at a given $p_2$ there is a cheapest strike. Two ways to find it, and they must
agree.

*From the leaf's edge.* Strikes exist where $\mathcal D \ge 0$, that is $E \ge p_2^2/(2B) = \tfrac32 p_2^2$.

*By minimising the energy.* Hold $p_2$ fixed and minimise (1.18) over $p_1$:
$\partial K/\partial p_1 = \tfrac{12}{7}p_1 - \tfrac{18}{7}p_2 = 0$, so $p_1 = \tfrac32 p_2$, and

$$ K_{\min}(p_2) = \tfrac67\big(\tfrac32p_2\big)^2 - \tfrac{18}{7}\big(\tfrac32p_2\big)p_2 + \tfrac{24}{7}p_2^2
   = \Big(\tfrac{27}{14} - \tfrac{54}{14} + \tfrac{48}{14}\Big)p_2^2 = \tfrac32\,p_2^2 . \tag{16.7} $$

Both give $\tfrac32 p_2^2$ {2:Kmin}. They must: $\partial K/\partial p_1$ is (16.6) itself, because
$\dot\theta_1 = \partial H/\partial p_1$. The cheapest strike for a given $p_2$ is the one that leaves the upper rod still,
and it sits on the line between the two sides. In words: to set the lower rod turning with momentum $p_2$ costs at least
$\tfrac32 p_2^2$ joules, and the cheapest way does not move the upper rod at all.

**Wall and leaf meet on one line.** A leaf is the horizontal floor at height $E$ in the book; the wall is the upright plane
$\theta_2 = 0$. They cross along the line $\theta_2 = 0$ of that leaf, which is the wall's row at height $E$. Two stored
pictures, made by different runs on different grids, can be compared there. At 91.06 J the stored wall and the stored leaf
give the same verdict, parted within 319 s or not, on 98.0 to 98.2 % of that line; their parting times differ by a median
factor of 1.23 to 1.25 (Fact: Data note 16.3). The grids do not sample quite the same states. The leaf's middle columns lie
0.0008 rad from $\theta_2 = 0$, eight times the twin's offset of $10^{-4}$. The wall's rows nearest the leaf are rings at
91.0, 91.1 and 91.2 J, so the nearest lies 0.04 J off (Fact, same note). At fixed $p_2$ an energy step $dE$ moves the strike
by $dp_1 = dE/\dot\theta_1$, because $\partial K/\partial p_1 = \dot\theta_1$ (16.6); in the middle of the line
$|\dot\theta_1| \approx \sqrt{2BE/\det M} = \sqrt{312} \approx 18$ rad/s by (16.5), so 0.04 J moves $p_1$ by about
0.002 kg m²/s, twenty times the twin's offset in the units of the gap (chapter 5) (Inference, arithmetic). A parting time
depends on its starting state at that scale (chapter 5), so a factor of 1.23 is what two neighbouring samples give
(Inference).

## 16.5 Time reversal ★

**The claim.** Run a film of the pendulum backwards *and* look at it in a mirror held across the pin, so that every angle
changes sign. What you see is again a possible motion of the pendulum. In symbols: if $(\boldsymbol\theta(t), \mathbf
p(t))$ solves Hamilton's equations, so does

$$ \boldsymbol\theta_R(t) = -\boldsymbol\theta(-t),\qquad \mathbf p_R(t) = \mathbf p(-t). \tag{16.8} $$

(The label $R$ marks the reversed motion.)

**Why, one step at a time.** Everything follows from one property of (16.1): the energy depends on the angles only through
$\cos\theta_1$, $\cos\theta_2$ and $\cos\Delta$, and cosine is even. So

$$ H(-\boldsymbol\theta, \mathbf p) = H(\boldsymbol\theta, \mathbf p). \tag{16.9} $$

Differentiate (16.9). The derivative in $\mathbf p$ is unchanged, and the derivative in $\boldsymbol\theta$ changes sign
(chain rule, inner derivative $-1$):

$$ \frac{\partial H}{\partial\mathbf p}(-\boldsymbol\theta, \mathbf p) = \frac{\partial H}{\partial\mathbf p}(\boldsymbol\theta, \mathbf p),\qquad
   \frac{\partial H}{\partial\boldsymbol\theta}(-\boldsymbol\theta, \mathbf p) = -\frac{\partial H}{\partial\boldsymbol\theta}(\boldsymbol\theta, \mathbf p). \tag{16.10} $$

Now check the two equations of (1.14) for (16.8). Write $t' = -t$ for the reversed time.

*Angles.* $\dfrac{d\boldsymbol\theta_R}{dt} = -\dfrac{d}{dt}\boldsymbol\theta(-t) = +\dot{\boldsymbol\theta}(t')
= \dfrac{\partial H}{\partial\mathbf p}(\boldsymbol\theta(t'), \mathbf p(t'))
= \dfrac{\partial H}{\partial\mathbf p}(\boldsymbol\theta_R(t), \mathbf p_R(t))$, by the first half of (16.10). ✓

*Momenta.* $\dfrac{d\mathbf p_R}{dt} = \dfrac{d}{dt}\mathbf p(-t) = -\dot{\mathbf p}(t')
= +\dfrac{\partial H}{\partial\boldsymbol\theta}(\boldsymbol\theta(t'), \mathbf p(t'))
= -\dfrac{\partial H}{\partial\boldsymbol\theta}(\boldsymbol\theta_R(t), \mathbf p_R(t))$, by the second half. ✓

Two signs cancel in each line: one from running time backwards, one from the mirror. Note what the first line says: the
angular speeds $\dot\theta_i$ keep their sign under $R$, because both the angle and the time flip.

*In the equations of motion (1.15)*, the same check by eye: the right-hand side of $\dot{\boldsymbol\theta}$ holds only
$\mathbf p$ and $\cos\Delta$, unchanged; the right-hand side of $\dot{\mathbf p}$ holds $\sin\theta_1$, $\sin\theta_2$,
$\sin\Delta$, each of which changes sign, while $\dot\theta_1\dot\theta_2$ does not; and the left-hand side $\dot{\mathbf p}$
changes sign because time runs backwards. Both sides flip together.

**Its fixed set: four planes.** Which states does $R$ leave alone? $R(\boldsymbol\theta, \mathbf p) = (\boldsymbol\theta,
\mathbf p)$ asks $-\theta_i = \theta_i$ *as an angle*, that is up to whole turns: $2\theta_i = 0$ or $2\pi$, so
$\theta_i = 0$ or $\pi$. The momenta are free. So the fixed set is

$$ \mathrm{Fix}(R) = \{(\theta_1, \theta_2) \in \{0, \pi\}^2,\ \mathbf p \text{ arbitrary}\}, \tag{16.11} $$

four planes in the four-dimensional state space, one for each pose with both rods vertical: both down (the strikes), upper
down and lower up, upper up and lower down, both up. This is (1.20) {1:reversal}. Note that $-\pi$ and $\pi$ are the same
angle, so the fixed set is four planes, not one (Data note 16.2a). **The strikes are one of the four fixed planes.**

**A motion through a fixed plane is its own reversal.** Let a motion pass a state $\mathbf z_0 \in \mathrm{Fix}(R)$ at
$t = 0$. Build the reversed motion (16.8) from it. At $t = 0$ it starts at $R \mathbf z_0 = \mathbf z_0$, the same state. Hamilton's
equations have one solution per starting state, so the two motions are the same:

$$ \boldsymbol\theta(-t) = -\boldsymbol\theta(t),\qquad \mathbf p(-t) = \mathbf p(t). $$

In words: what a struck pendulum does after the strike is what it did before, played backwards in the mirror. Every strike
motion is symmetric. (Devaney calls such orbits *symmetric*; Sources, Devaney 1976 §1.)

**Two fixed planes make a period.** Let the same motion meet a fixed plane again at a time $t_h > 0$. The argument above,
run about $t_h$ instead of 0, gives $\mathbf z(t_h + t') = R\,\mathbf z(t_h - t')$ for every $t'$; about 0 it gave
$\mathbf z(-t'') = R\,\mathbf z(t'')$ for every $t''$. Write $t_h - t' = -(t' - t_h)$ and use the second relation with $t'' = t' - t_h$, then
$R^2 = 1$:

$$ \mathbf z(t_h + t') = R\,\mathbf z\big(-(t' - t_h)\big) = R\,R\,\mathbf z(t' - t_h) = \mathbf z(t' - t_h). $$
With $t'' = t' - t_h$: $\mathbf z(t'' + 2t_h) = \mathbf z(t'')$ for all $t''$. The
motion is periodic with period $2t_h$. So a struck pendulum that later passes again through a pose with both rods vertical
repeats itself for ever. Conversely, a symmetric periodic motion meets the fixed set exactly twice in each period (Sources:
Devaney 1976, after Proposition 4.3). These are the simplest calm motions, and they are tied to the fixed planes.

## 16.6 The reversal on the leaf ★

**$R$ maps the leaf to itself.** $R$ keeps $\theta_1 = 0$ (since $-0 = 0$). It keeps the sign of $\dot\theta_1$ (first
line of the check in §16.5). And it keeps $E$, by (16.9). So $R$ maps the leaf of energy $E$, on the chosen branch, to
itself, by

$$ (\theta_2, p_2) \to (-\theta_2, p_2): $$

a reflection in the line $\theta_2 = 0$, which is also a reflection in the line $\theta_2 = \pi$ (because $-\pi = \pi$).
The leaf has **two mirror lines**: the middle line, lower rod hanging, which is the wall's row; and the side edge
$\theta_2 = \pm\pi$, lower rod straight up. They are where the leaf meets the fixed planes (16.11) with $\theta_1 = 0$.

**$R$ turns the strobe map into its inverse.** Let $\mathbf z$ be a flash and $\mathcal P \mathbf z$ the next flash, a time $t_r$ later.
Reverse the piece of motion from $\mathbf z$ to $\mathcal P \mathbf z$: by §16.5 it is a motion that starts at $R\mathcal P \mathbf z$ and reaches
$R \mathbf z$ after the same time $t_r$, with no flash in between (a flash in between would be the reversal of a flash between $\mathbf z$
and $\mathcal P \mathbf z$, and there is none). So the next flash after $R\mathcal P \mathbf z$ is $R \mathbf z$:

$$ \mathcal P(R\,\mathcal P\,\mathbf z) = R\,\mathbf z\quad\Longrightarrow\quad R\,\mathcal P\,R = \mathcal P^{-1}. \tag{16.12} % anchor 16:islands-on-mirror $$

(Second step: apply $R$ on the left of $\mathcal P R \mathcal P = R$ and use $R^2 = 1$: $R\mathcal P R\mathcal P = 1$, so
$R\mathcal P R$ undoes $\mathcal P$.) A map with (16.12) is called **reversible**. Equivalently, $R\mathcal P$ satisfies
$(R\mathcal P)^2 = R\mathcal P R\mathcal P = 1$, so $\mathcal P = R\,(R\mathcal P)$ is a product of two reflections, the form Devaney's §4 starts
from.

*Consequence for the pictures.* If a curve of dots is invariant under $\mathcal P$, its reflection by $R$ is invariant under
$\mathcal P^{-1}$, hence under $\mathcal P$ as well. So the reflection of an island is an island, and the reflection of the
sea is sea. That is a statement about the whole motion, forwards and backwards for ever. A parting time is not: it watches
only the *future* of a state, and by (16.8) the future of $R\mathbf z$ is the mirror image of the *past* of $\mathbf z$.
Deep inside an island or the sea, past and future behave alike; near an island's edge, over a finite watch, they need not.
The stored leaf gives the same verdict at reflected points on **99.81 %** of its 8 062 820 states (Fact: Data note 16.2).
The rest has two causes (Inference): the verdict at $R\mathbf z$ is about the motion *before* $\mathbf z$, which over 319 s
need not match the motion after it near an island's edge; and the twin of a state sits $10^{-4}$ rad further round in
$\theta_1$, while the reflection of that twin is not the twin of the reflection (same reason as the next paragraph).

**The other symmetry.** The mirror (1.19) maps the sheet of strikes onto itself through its centre,
$(p_1, p_2) \to (-p_1, -p_2)$. The stored window map gives the same verdict at the two points on 99.95 % of the strikes,
but the same $t^*$ on only 62.0 % (Fact: Data note 16.4). The motion is exactly symmetric. The twin is not: the image of
the twin $\theta_1 + 10^{-4}$ is a twin at $\theta_1 - 10^{-4}$, a different twin, and $t^*$ depends on which twin is
used, by a burst rather than by its verdict (chapter 5).

## 16.7 Why the wall is darker than the floor

**The data.** On the whole leaf at 91.06 J, 95.9 % of the states part within 319 s. On its middle line, the line of
strikes, only 40.4 % do. Step off the line and the share climbs: 51 % at 0.01 rad, 73 % at 0.02, 76 % at 0.05, 80 % at
0.1, 84 % at 0.2 and 96 % at 0.5 rad (Fact: Data note 16.2). The wall is a far calmer place than a typical line of the leaf.

**Why the islands sit on the mirror lines.** Take one calm island, a connected region of the leaf whose twins do not part. By
§16.6 its reflection is also an island. Two cases:

1. The island is its own reflection. Pick a point $\mathbf z$ in it on one side of the mirror lines; its image $R\mathbf z$ is in the
   island too, on the other side. The two sides of the leaf (the strips $0 < \theta_2 < \pi$ and $-\pi < \theta_2 < 0$)
   are separated by the two mirror lines, so any path inside the island from $\mathbf z$ to $R\mathbf z$ must cross one of them. The
   island straddles a mirror line. (Fact: this step is plain topology.)
2. It is not; then it has a twin island on the other side, and the two form a reflected pair.

Which case is common? An island surrounds a periodic motion that is stable. Symmetric periodic motions of a reversible
system are not rare accidents: they come in one-parameter families, and they meet the fixed set (Devaney 1976, sections 4
and 7). Stable periodic motions that are not symmetric also exist; they come in mirror pairs (Devaney, after
Proposition 4.3), and their islands are of the second kind. The theory alone does not say which kind is more common here.
We expect most of the large islands to be of the first kind and to straddle the mirror lines (Inference; the data below
test it).

**The data say so directly.** Of the 2 414 separate black regions (twins not parted within 319 s) of the stored leaf, only
22 cross the middle line, and those 22 hold 57 % of all the black (Fact: Data note 16.5). A few large islands strung on the
mirror line, like beads on a string, carry most of the calm.

**What it means for the strikes.** All strikes lie on a mirror line. They pass through the symmetric islands along the
islands' own axis of symmetry. A line laid across the leaf at random would mostly miss them. That is why
the sheet of strikes of Parts I and II has so much more order than a typical slice of the pendulum's motion (Inference,
supported by the shares above).

## 16.8 Checks

- *Units of (16.2).* $p^2/\det M$: (kg m²/s)²/(kg² m⁴) = 1/s²; times $B$ (kg m²) gives kg m²/s² = J. ✓ $U_2(1 - \cos\theta_2)$
  is in J. ✓
- *Units of (16.5).* $(2BE_k - p_2^2)/\det M$: (kg m² · J)/(kg² m⁴) = (kg m²)²/s² /(kg² m⁴) = 1/s². Square root: rad/s. ✓
- *Limit $\theta_2 = 0$:* (16.2) becomes (1.17) with $\det M = AB - C^2$, and $E_k = E$: the leaf's middle line is the
  strikes. ✓
- *Edge = bowl:* the leaf's edge at $\theta_2 = 0$, $p_2^2 = 2BE$, is the bowl (16.7), $E = \tfrac32 p_2^2$ with $B = \tfrac13$. ✓
- *(16.6) and (16.7) agree* because $\partial K/\partial p_1 = \dot\theta_1$ (Hamilton). ✓
- *Reversal:* $R$ applied twice is the identity; $R$ keeps $H$; (16.10) gives both of Hamilton's equations. Checked
  symbolically for the full equations (Data note 16.6).
- *Stored data:* same verdict at reflected points 99.81 % on the leaf (reversal), at mirrored points 99.95 % on the sheet (mirror (1.19)); wall against leaf 98.0–98.2 %.

## 16.9 Worked example

A strike with $p_2 = 4$ kg m²/s. Cheapest energy (16.7): $K_{\min} = \tfrac32\cdot 16 = 24$ J, at $p_1 = \tfrac32\cdot4 = 6$
kg m²/s, upper rod still: (16.6) gives $\tfrac{12}{7}\cdot 6 - \tfrac{18}{7}\cdot 4 = \tfrac{72 - 72}{7} = 0$. ✓

The same $p_2$ at $E = 91.06$ J: the two strikes are $p_1 = 6 \pm \tfrac{7}{12}\sqrt{\tfrac{24}{7}\cdot 91.06 -
\tfrac{36}{7}\cdot16} = 6 \pm \tfrac{7}{12}\sqrt{312.21 - 82.29} = 6 \pm \tfrac{7}{12}\cdot 15.163 = 6 \pm 8.845$, so
$p_1 = 14.85$ or $-2.85$ kg m²/s. Check the energy of the second with (1.18):
$\tfrac67(8.12) - \tfrac{18}{7}(-2.85)(4) + \tfrac{24}{7}(16) = 6.96 + 29.31 + 54.86 = 91.13$ J, equal to 91.06 J within the
rounding of $p_1$ to two decimals. ✓ The second strike has $\dot\theta_1 = \tfrac{12}{7}(-2.85) - \tfrac{18}{7}(4) = -15.2$
rad/s, negative: it is on the stored leaf's branch, on its middle line at $p_2 = 4$.

## Key result

> The strobe's leaf at energy $E$ is the energy (1.13) at $\theta_1 = 0$, (16.2); its two roots are the two ways the upper
> rod passes the bottom, $\dot\theta_1 = \pm\sqrt{(2BE_k - p_2^2)/\det M}$ (16.5). Every strike is a flash with the lower
> rod hanging, so the sheet of strikes is the wall $\theta_2 = 0$ of the book of leaves, folded once: each wall point holds
> two strikes, one per branch, and the fold line is the bowl $E = \tfrac32 p_2^2$, where the upper rod stays still. Time reversal $R$ keeps the energy; its fixed set is **four
> planes**, the poses with both rods vertical, and the strikes are one of them. On every leaf $R$ is a reflection with two
> mirror lines, $\theta_2 = 0$ and $\theta_2 = \pi$, and $R\mathcal P R = \mathcal P^{-1}$. Strike motions are symmetric,
> the main calm islands straddle the mirror line, and so the sheet of strikes cuts the calm regions along their axis of symmetry.

## Problems

1. Show from (1.18) that the strike with $p_1 = \tfrac32 p_2$ has $K = \tfrac32 p_2^2$, and that every other strike with
   the same $p_2$ costs more. (Hint: $K$ is a parabola in $p_1$ with positive leading coefficient $\tfrac67$.)
   *Answer:* (16.7); $K - K_{\min} = \tfrac67\big(p_1 - \tfrac32 p_2\big)^2 \ge 0$.
2. (Page problem 3, rewritten.) Check that $t \to -t$, $\boldsymbol\theta \to -\boldsymbol\theta$, $\mathbf p \to \mathbf p$
   leaves the equation for $\dot p_2$ in (1.15) unchanged. Which states does this reversal leave fixed? Show that the
   strikes are one of four such planes, and name the poses of the other three.
   *Answer:* each side of $\dot p_2 = -C\sin\Delta\,\dot\theta_1\dot\theta_2 - U_2\sin\theta_2$ changes sign (§16.5). The
   fixed states have $\theta_1, \theta_2 \in \{0, \pi\}$, any momenta (16.11): both rods down (strikes); upper down, lower
   up; upper up, lower down; both up.
3. A strike motion reaches the pose "upper rod down, lower rod straight up" at $t = 1.7$ s. What can you say about the
   motion? *Answer:* it is periodic with period 3.4 s (§16.5, two fixed planes).
4. On the leaf at 91.06 J, how far can $|p_2|$ go at $\theta_2 = \pi$? *Answer:* $E_k = 91.06 - 2\cdot4.9 = 81.26$ J,
   $|p_2| \le \sqrt{\tfrac23\cdot81.26} = 7.36$ kg m²/s.
5. Show that $R\mathcal P$ is an involution, $(R\mathcal P)^2 = 1$, using (16.12). If a strobe point lies on a mirror line of $R$
   and $\mathcal P$ maps it onto that line again, what is its period? *Answer:* $(R\mathcal P)^2 = R\mathcal P R\mathcal P =
   \mathcal P^{-1}\mathcal P = 1$. A point $\mathbf z$ with $R\mathbf z = \mathbf z$ and $R\mathcal P \mathbf z = \mathcal P \mathbf z$: the first step of
   (16.12), $\mathcal P(R\mathcal P \mathbf z) = R\mathbf z$, becomes $\mathcal P(\mathcal P \mathbf z) = \mathbf z$. Period 2 (or 1).

## Data and checks

**16.1 The wall.** Drawn by `tools/fig13/wall_data.py` (lines 1–9 state the renaming (p₁, p₂) → (p₂, E, side) and the
roots p₁ = 1.5 p₂ ∓ (7/12)√((24/7)E − (36/7)p₂²); lines 30–42 build the wall from the energy rings of run r1, every second
ring, 0.2 J per row, the branch θ̇₁ < 0 (the code's `w1 < 0`), watched 958 s). On the page, the wall's colours follow the scale of chapter 15,
{15:scale} (Data note 15.5).

**16.2a Corrections to the page.** The page's (73) is (16.2); the page writes $-U_1 - U_2\cos\theta_2$ because it puts the
zero of height energy at the pin, while this story puts it at hanging (notation.md §5), so the constant $U_1 + U_2$ is
gone. Page sec. 44 said the fixed points of the reversal are "exactly θ₁ = θ₂ = 0, the strikes"; that forgets that −π and
π are the same angle (16.11). Its sentence that the angular speeds keep their sign under R is right.

**16.2 The leaf.** Run s1 of `tools/fig13/kaggle_fractal_deep.py` (lines 41–43): the strobe θ₁ = 0 at E = 91.060 266 7 J
(height energy zero hanging; `sheet_grid`, lines 484–494, computes p₁ from E − U₂(1 − cos θ₂) exactly as (16.3)–(16.4)),
branch −1 (θ̇₁ < 0), 3840 × 2160 grid of which 8 062 820 states are reachable, watched 1000 t₀ = 319.4 s, step
1/1200 s (appendix A {A:steps}). Shares on and near the middle line and the mirror check 99.81 %:
`notes/fig13/collection/films/state.md` lines 23–25. Array `sheet_E91_4k_t.npy` (R2, run s1).

**16.3 Wall against leaf.** `wall_data.py` lines 44–53 (key `leaf_vs_wall`, stored in
`notes/fig13/fractal-time/deep/wall-relation.json`): the three rings nearest 91.06 J, labelled 91.0, 91.1 and 91.2 J
("rings are 0.1 J apart, so none is exactly at 91.06 J"), verdict at 319 s, 2 148 points each; same verdict 98.23 %,
98.04 %, 98.09 %; median parting-time ratio 1.228, 1.228, 1.252. The leaf's middle columns at θ₂ = ±0.0008 rad (line 46).
`notes/fig13/collection/films/audit/AUDIT.md` item 3 (the 0.04 J and 0.0008 rad offsets).

**16.4 Point mirror of the sheet.** `wall_data.py` lines 54–56 (key `mirror`); `AUDIT.md` item 2: same verdict 99.95 %,
same t* 62.0 %.

**16.5 Black regions.** `notes/fig13/runs/r2/film-combined-data.json`, note field (line 6): 22 of 2 414 black regions of the
s1 leaf cross the middle line and hold 57 % of the black (Kaggle CPU run of `tools/fig13/film_combined_data.py`,
7 December 2026).

**16.6 Symbolic checks** of (16.4), (16.5), (16.7), the worked example and the reversal of (1.15): `P5-check.py`, output
`P5-check.out.txt`, this folder.

## Sources used

- R. L. Devaney, "Reversible diffeomorphisms and flows", *Transactions of the American Mathematical Society* 218, 89–113
  (1976), read at <https://legacy-www.math.harvard.edu/~knill/diplom/lit/DevaneyReversible.pdf>: §1, Proposition 1.1
  (a reversing involution keeps H and satisfies φ_t R = R φ_−t, the flow form of 16.5); §1 text after it (a symmetric
  periodic orbit meets the fixed set exactly twice per period); §4, Propositions 4.1–4.3 (a reversible map is the
  product of two involutions; symmetric periodic points lie on the symmetry lines); text after Proposition 4.3 ("all
  symmetric periodic orbits have exactly two intersections with F(R) in any prime period"; non-symmetric ones come in
  pairs γ and R(γ)); §7 (symmetric periodic orbits come in one-parameter families). Devaney's example of a second,
  non-classical reversing involution (the Störmer problem, §2) is of the same kind as our R. Opened 12 December 2026.
- J. S. W. Lamb, J. A. G. Roberts, "Time-reversal symmetry in dynamical systems: a survey", *Physica D* 112, 1–39 (1998),
  abstract read at <https://www.ma.imperial.ac.uk/~jswlamb/papers/survey.abs> (reversing symmetries, symmetric periodic
  orbits). The full text was not reached; the statements used here are taken from Devaney, which was read.
- Project data and code, as in the Data notes above.
