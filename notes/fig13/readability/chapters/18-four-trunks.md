```
Chapter 18 · High energy: the four trunks · Part 6
Draws on: page section 50 (the tree, the trunks, the width law), its Figure 50.1, problem 6 of section 55
Fixes: audit sec. 50 (name before picture; run names and "the session …" in the prose; no source for the width law;
       three topics in one section); audit 1.6; audit 1.1 (φ → χ, w(E) → χ_w(E)); derivation check §2 row 50
       (the width law: C− Inference, source added); "6.3 standard errors" made exact (6.38); σ never used for a standard error
Provides anchors: 18:tree (18.1), 18:width (18.4)
Notation added: m_f, the fold margin (was q, which is ch. 11's closure numerator); ε_c, the constant of the log law (was c,
      which is ch. 11's time-scale factor). Both chapter-local; to be entered in notation.md by the lead. χ_w(E) as measured; see Open
Open: (1) notation.md calls χ_w(E) a half-width; the page's measured width is the full chaotic width of the 60° layer plus
      that of the 120° layer (Fact: tree-edges data, see note 18.4). This draft defines χ_w as the page measures it. The
      exponent of (18.4) does not depend on the choice. Resolved in the seam repair (12 Dec): notation.md now calls χ_w
      the full width. (2) The frequency argument of §18.4 cites {11:scaling}, which is not
      in part 6's "may assume" list; it is cited by anchor only. (3) At 600 J the ring count (4.3 %) exceeds the window count
      with the finer step (3.22 %) by 1.1 points; the coarser step and the ring's coarse spacing are candidates, not separated
      (§18.4, note 18.4). (4) Whether the soft trunk edge of §18.3 is chaos or slow drift is not tested (parting test only).
      (5) The shares at and below 200 J are the first run's; the follow-up could raise one ring by up to 0.4 points, and the
      per-ring follow-up counts are in R2, not in the repo.
Cold read (12 Dec): ring step (1/1200 s, no projection) and the two-pass watch stated in §18.2; the 4.3 % vs 2.43 % gap split
      into what is measured and what is open; window step, spacing and watch stated; soft edge marked untested for drift; fold
      margin q -> m_f (q is the closure numerator of ch. 11); log constant c -> ε_c (c is the time-scale factor); χ² ->
      "chi-square"; equation tags (9:epsilon), (9:chis) shown as (9.3), (9.12); why only 60° and 120° are measured;
      Shevchenko's slow limit marked unchecked; "never end" limited to the measured range; pupil line made consistent with
      ch. 0; check names and page talk moved to the Data notes.
```

# 18 High energy: the four trunks ★

## 18.1 The picture

Throw a stick end over end, hard. It whirls like a propeller and lands somewhere you could have guessed, because at that
speed its weight hardly bends the spin. Throw it gently and the weight takes over: it tumbles, and where it tumbles to
depends on how you let go. Somewhere between these two throws the weight and the spin are an even match, and that is where
small differences in the throw decide the outcome.

A double pendulum struck very hard is that propeller. Gravity is then a small shake on a fast, orderly motion, and one might
guess that chaos is simply gone. We ask where it survives when the strike is hard, and how fast it disappears as the strike
grows. It survives on four thin layers only. It does not disappear anywhere in the measured range (to 19 200 J), and it thins a
little more slowly than the simplest theory says, which we did not expect from that theory.

## 18.2 Rings of strikes

On the spin and fold axes the energy of a strike is a sum of two squares {8:XY}:

$$ E = X^2 + Y^2 , $$

because with the height energy counted from the hanging pendulum ($V = 0$ hanging, chapter 1) the energy of the motion
just after a strike is the strike's energy $K$ alone. So the strikes of one energy $E$ form a **ring** of radius $\sqrt E$,
and a strike on it is fixed by one angle, its angle $\chi$ from pure spin (chapter 9):

$$ X = \sqrt E\cos\chi ,\qquad Y = \sqrt E\sin\chi . \tag{18.1} % anchor 18:tree $$

$\chi = 0$ is a pure spin (the pendulum turns as one straight stick), $\chi = 90°$ a pure fold (the elbow bends and the
pendulum as a whole does not turn). A ring is the natural way to ask the question of this chapter: every strike on it carries
the same energy, so a difference between two of its strikes is a difference of *direction* only.

**The measurement** (Fact, note 18.1). 2048 strikes were spaced evenly round each ring, one ring every 0.1 J from 0 to
200 J and every 0.5 J from 200 to 600 J, about 5.7 million strikes in all. The motion was computed with the classical
Runge–Kutta step of 1/1200 s and no correction of the energy {A:steps}; chapter 20 shows that at this step the energy of the
hardest strikes drifts slowly over a long watch. Each strike was watched with its twin (chapter 5) in two passes. First every
strike was watched 95.8 s. Then every strike still together and lying within 8 strikes of a parted one was followed on to
$t_w = 958$ s.

The strikes far from any parted one thus had only the short watch at first. Below 200 J a second run followed all of them,
1 994 237 strikes, to 958 s: 1 007 more parted, 0.05 % of them, never more than 8 of the 2048 on one ring. The shares quoted
below are those of the first run. The second run raises a ring's share by at most 8/2048 = 0.4 points, and on average by far
less; how much it adds at exactly 200 J is not in these notes (Open, note 18.1). Above 200 J no such follow-up was made. At
600 J a later run watched every strike of the ring to 958 s at the same step: it found 90 parted strikes where the first run
found 88 (Fact, note 18.4).

**The tree.** Now stack the rings: $\chi$ across, from 0° to 360°, and $E$ upwards. Paint the strikes that did *not*
part black. The black region looks like a fir tree standing on its tip at $E = 0$; this chapter calls it **the tree**. Read
it from the bottom up (Fact, note 18.1):

- Below about 5 J almost nothing parts, even in 958 s: the bottom of the stack is black all the way round. This lies inside
  the pupil of the eye (strikes below 9.8 J, chapter 6). Between about 5 and 9.8 J, still in the pupil, a few strikes part on
  this long watch that do not part on the short watch of chapter 6.
- Around 22.5 J, 96 % of a ring parts. This is the widest crown of chaos, in the iris (chapter 6).
- Above it the parted share falls: 50 % at 80 J, 8.4 % at 200 J, 4.3 % at 600 J (88 of 2048 strikes).
- What chaos remains above a few hundred joules runs upwards in **four thin vertical bands**, the **trunks**. Between them
  the black returns.

## 18.3 Why four, and why at 60°

**Gravity's shake.** Gravity can give or take at most the energy of lifting both rods from hanging to straight up,
$2(U_1 + U_2) = 39.2$ J for the equal rods (chapter 1). Against the energy $E$ of the motion that is the small number

$$ \varepsilon = \frac{2(U_1 + U_2)}{E} = \frac{39.2\ \mathrm J}{E} \tag{9.3} $$

of chapter 9: $\varepsilon = 0.065$ at 600 J, $0.002$ at 19 200 J.

**Gravity off.** Set $\varepsilon = 0$. Then nothing turns the whole pendulum about the pin, so the angular momentum
$L = p_1 + p_2$ is kept as well as the energy, and with two kept quantities for two angles the motion is orderly
(chapter 9). In it the elbow does one of two things: it swings back and forth, or it **folds through**, the lower rod
passing the upper one again and again. Between the two lies the **separatrix**, the motion that just reaches the folded
position with no bend speed left {9:separatrix}. Chapter 9 showed that a strike folds through when its energy exceeds
$(I_s/I_f)\,X^2$, the spin energy multiplied by the ratio of the straight to the folded inertia {9:fold}, and so that the
separatrix lies where

$$ \cos^2\chi_s = \frac{I_f}{I_s} = \frac{2/3}{8/3} = \frac14 \tag{9.12} $$

for the equal rods. On a full ring, $0 \le \chi < 360°$, the equation $\cos^2\chi = \tfrac14$ has four solutions,
$\cos\chi = \pm\tfrac12$:

$$ \chi = 60°,\quad 120°,\quad 240°,\quad 300° \qquad(\text{that is } \pm\chi_s \text{ and } 180° \pm \chi_s). $$

Each is a direction of strike, the same at every energy, because both sides of the fold-through
condition grow like $E$.

**Gravity back on.** Far from the separatrix the shake only bends the rhythms of the motion a little: a swinging elbow
keeps swinging, a folding one keeps folding. On the separatrix the elbow arrives at the fold almost stopped and lingers
there; a small push from gravity then decides, passage by passage, whether it goes over or falls back, and two strikes a
hair apart are decided differently. That is chaos, confined to a thin layer around each of the four directions. The
argument is the standard picture of chaos near a separatrix (chapter 9 gives it with its sources); here it is the
prediction to test.

**The test** (Fact, notes 18.2 and 18.3).

- *Where the trunks stand.* The parted strikes between 150 and 200 J sit at the mean angles 61.3°, 120.2°, 241.3° and
  300.2°. Four trunks, at the four directions.
- *They are the eye's streaks.* The two streaks of the eye (chapter 6), the lines where the elbow just reaches the fold
  (chapter 9), are the same separatrix seen on the sheet of strikes. The tree is the eye followed upwards in energy, ring by
  ring. (Inference: the same condition {9:chis} fixes both.)
- *The edge of a trunk is soft.* Across the outer edge of the 60° trunk, between 100 and 150 J and from 64.5° to 67.5°,
  540 × 960 strikes were watched. Every strike parts up to about 65.3°. Then the parted share falls, from 95 % at 65.4°
  through 46 % at 66.0° to 5 % at 66.6°: an edge about one degree wide. Watching ten times longer, 958 s instead of 95.8 s,
  moves it out by about 0.2°: at 66.0° the share rises from 26 % to 46 %. This edge was measured with the parting test only,
  at the step of the rings. Part of it may not be chaos: §18.4 shows that beside a trunk some orderly strikes part by slow
  drift, and a slow drift reaches 0.1 later, so a longer watch would push such an edge outwards, as seen. A chaotic layer that
  some strikes enter only late would do the same. Which of the two makes the 0.2° was not tested (Open).

> **Why it holds, in one sentence.** With gravity off, the strike's energy and angular momentum fix the elbow's motion
> completely, and the only place where a small push can change its course is the knife-edge between swinging and folding,
> which lies at the four directions $\cos^2\chi = I_f/I_s$.

## 18.4 How fast the trunks thin

**What is measured.** Let $\chi_w(E)$ be the width, in degrees of $\chi$, of chaos at energy $E$, defined as the width of
the chaotic layer at 60° plus that of the layer at 120°. Each is counted as the number of chaotic strikes in a narrow window
across the trunk times the spacing of the strikes (Fact, note 18.4). At 600 J it is $2.333° + 2.042° = 4.375°$. The layers
at 240° and 300° need no count of their own. The mirror $(\boldsymbol\theta, \mathbf p) \to (-\boldsymbol\theta, -\mathbf p)$
of appendix B.2.4 turns a strike from rest into the strike $-\mathbf p$, which sits at $\chi + 180°$ on the ring; so the 240°
layer is the mirror image of the 60° layer, and the 300° layer that of the 120° layer. The 60° and 120° layers are not mirror
images of each other, so both are measured.

*The windows.* 768 strikes lie in a window 16° wide at 600 J, centred on 60° or on 120°. The window halves with each doubling
of the energy, so the strikes lie 1/48° apart at 600 J and 1/1536° apart at 19 200 J. At 19 200 J the two layers still hold
222 and 117 chaotic strikes, so the spacing does not limit the count. To compare energies fairly, the step and the watch were
scaled with the turning rate, which grows like $\sqrt E$: a step of 1/2400 s at 600 J, shorter in proportion to $1/\sqrt E$
above, and a watch of as many turns as 958 s gives at 600 J (169 s at 19 200 J). With these steps the energy drifted by at
most 0.024 % in any window (Fact, note 18.4).

"Chaotic" here is not the parting test used elsewhere in this chapter and in chapters 15 to 20. Each strike's largest
Lyapunov exponent $\sigma$ {5:lyapunov} was estimated: 9 216 strikes in the twelve windows (60° and 120°, six energies from
600 to 19 200 J), every one watched to the end of the scaled watch. The chaotic and the orderly strikes differ in $\sigma$ by a
factor of about a thousand, with an empty gap between the two groups (Fact, note 18.4). So whether a strike is chaotic is not
a matter of where a threshold is put, and the width is a count, not a fit.

**The first-order expectation, step by step.**

*Step 1: an angle is an energy margin.* At a fixed energy, how far a strike is from the separatrix can be measured by its
**fold margin** $m_{\rm f}$, the share of the energy left over after paying the barrier of the fold:

$$ m_{\rm f}(\chi) = \frac{E - (I_s/I_f)X^2}{E} = 1 - \frac{I_s}{I_f}\cos^2\chi , $$

by (18.1). $m_{\rm f} > 0$ folds through, $m_{\rm f} < 0$ swings, $m_{\rm f} = 0$ is the separatrix. Differentiate in $\chi$:

$$ \frac{dm_{\rm f}}{d\chi} = \frac{I_s}{I_f}\,2\cos\chi\sin\chi = \frac{I_s}{I_f}\sin 2\chi . $$

At $\chi_s$, with $\cos\chi_s = \sqrt{I_f/I_s}$ and $\sin\chi_s = \sqrt{1 - I_f/I_s}$,

$$ \frac{dm_{\rm f}}{d\chi}\bigg|_{\chi_s} = 2\,\frac{I_s}{I_f}\sqrt{\frac{I_f}{I_s}}\sqrt{1 - \frac{I_f}{I_s}} = 2\sqrt{\frac{I_s}{I_f} - 1} = 2\sqrt3 \tag{18.2} $$

for the equal rods, 0.0605 per degree. Near a trunk the angle and the margin are
proportional: a layer of margin $\Delta m_{\rm f}$ is a layer of angle $\Delta m_{\rm f}/(2\sqrt3)$ radians. So whatever law the margin
obeys, the angle obeys it too.

*Step 2: the margin is shaken by an amount proportional to $\varepsilon$.* Over one turn gravity moves at most
$2(U_1 + U_2) = \varepsilon E$ between height and motion, and its torque changes $L$, so the barrier $L^2/2I(\Delta)$ of the
elbow's valley (chapter 9) moves up and down by a share of order $\varepsilon$ of the energy. The theory of a periodically
shaken separatrix, in its simplest form, says the chaotic layer is as wide in energy as the shake is large: Shevchenko
derives the layer's half-width in energy as proportional to the perturbation's amplitude at a fixed ratio of frequencies
[Shevchenko, arXiv:1312.7099, §3, eq. (8)], and in the limit of slow shaking finds the half-width equal to $2\varepsilon$
in his relative energy units ["slowly pulsating separatrix", same section, the paragraph after eq. (8)]; whether the shake
here is slow in his sense has not been checked. His model is a pendulum pushed by an outside clock. Treating the double
pendulum's own turning as such a clock, which shakes the elbow's pendulum-like motion, is itself an Inference.

*Step 3: the ratio of frequencies does not change with $E$.* "At a fixed ratio of frequencies" matters, because the
layer's width also depends on how fast the shake is compared with the motion it shakes. Here it does not change. With
gravity off, a strike $c$ times harder gives the same motion run $c$ times faster {11:scaling}; so the elbow's own rhythm
grows like $\sqrt E$. Gravity's push repeats once per turn of the pendulum, and the turning rate grows like $\sqrt E$ as well.
Their ratio is the same at every energy (Inference from {11:scaling}). Only the size of the shake, $\varepsilon \propto 1/E$,
changes.

*Result.* At first order the layer's width in margin is proportional to $\varepsilon$, so by (18.2) its width in angle is
too:

$$ \chi_w(E) \propto \varepsilon \propto \frac1E\qquad(\text{first order}). \tag{18.3} $$

(Inference, from Steps 1 to 3 and the cited theory.)

**What was measured** (Fact, note 18.4; Figure 18.1):

$$ \chi_w(E) \propto E^{-0.866\,\pm\,0.021}\qquad(\text{chi-square } 2.4\ \text{for 4 degrees of freedom}), \tag{18.4} % anchor 18:width $$

the weighted fit of a power law to the widths at the six energies 600, 1200, 2400, 4800, 9600 and 19 200 J. The number after
± is the fit's standard error; the chi-square says how well one power law fits all six widths (six widths, two fitted numbers,
four degrees of freedom). Two readings of the exponent:

- Each doubling of the energy keeps $2^{-0.866} = 0.549$ of the layer, not $2^{-1} = 0.50$.
- The exponent lies $(1 - 0.866)/0.021 = 6.38$ standard errors from $-1$. The first-order law (18.3) is excluded.

**Why shallower than −1: one candidate.** The simple theory is not the whole story near a separatrix. Soskin, Mannella and
Yevtushenko show that the chaotic layer's width in energy can be larger than the shake by a *logarithmic* factor: for one
class of shaken systems the width is of order $h\ln(1/h)$, where $h$ is the size of the shake, for another it stays of
order $h$ with a large numerical factor [Soskin, Mannella, Yevtushenko, arXiv:0711.4827, §1 (introduction), and §4,
eqs. (9)–(11)]. Suppose the first case applied here, $\chi_w \propto \varepsilon\ln(\varepsilon_c/\varepsilon)$ with some
number $\varepsilon_c$.
Take logarithms and differentiate in $\ln E$, using $d\ln\varepsilon/d\ln E = -1$:

$$ \ln\chi_w = \ln\varepsilon + \ln\ln\frac{\varepsilon_c}{\varepsilon} + \text{const},\qquad
\frac{d\ln\chi_w}{d\ln E} = -1 + \frac{1}{\ln(\varepsilon_c/\varepsilon)} . \tag{18.5} $$

The local slope is shallower than $-1$, as measured, and creeps towards $-1$ as $E$ grows. To give
$-0.866$ in the middle of the measured range ($E = \sqrt{600 \times 19\,200} = 3394$ J, $\varepsilon = 0.0116$) it needs
$\ln(\varepsilon_c/\varepsilon) = 7.46$, $\varepsilon_c \approx 20$; the local slope would then run from $-0.825$ at
600 J to $-0.891$ at 19 200 J. This is an Inference, not a test: $\varepsilon_c$ is not known from theory here, and which of
the two classes the double pendulum belongs to is not settled. Nor can the six widths decide it. The slopes between
neighbouring energies are $-0.88$, $-0.81$, $-1.04$, $-0.74$ and $-0.83$, each uncertain by 0.11 to 0.14 (Fact, note 18.4).
A drift of 0.07 across the whole range is smaller than the error of any one of them, so these widths can neither show it nor
exclude it (Inference).

**What follows for whole rings** (Fact, note 18.4). Four layers, of total width $2\chi_w$, make the chaotic share of a
ring $2\chi_w/360°$: 2.43 % at 600 J, 0.37 % at 4800 J and 0.12 % at 19 200 J. There is no floor. An earlier fit of the ring
counts with a constant floor of 3.6 % is rejected.

The parting test of §18.2 gives more at 600 J: 4.3 % of the ring parts, against 2.43 % chaotic. The gap is 1.9 points, 6.7°
of the ring. Part of it is measured; part is not.

- *0.8 points: strikes that part without being chaotic.* In the two windows at 600 J, watched with the finer step, 278 strikes
  part and 210 of them are chaotic. The other 68, 1.42° for the 60° and 120° layers together, are orderly. In a ring that is
  $2 \times 1.42°/360° = 0.8$ points, and the windows' whole parted share is $2 \times 5.79°/360° = 3.22$ %. Most of these
  strikes lie beside a trunk's edge. Their twins drift apart slowly and steadily, as twins on neighbouring tori do {4:twist},
  and over a long watch even that slow drift reaches 0.1. Sorted by how fast the twins part, this drift band is 1.1° wide
  (the two layers together) at 600 J. It narrows up to 2400 J and then stops narrowing, at about 0.29° from 2400 to
  19 200 J; above about 5000 J it is the larger part of what parts. A count of parted strikes therefore mixes a layer that
  thins with a band that does not, which is why a floor once looked plausible.
- *1.1 points: not accounted for.* The ring of §18.2 parts 4.3 %, the windows 3.22 %. Twin, threshold and watch are the same
  at 600 J, and the windows contain every parted strike of the ring. Two things differ: the ring's step is twice as long
  (1/1200 s against 1/2400 s), and its strikes lie 0.18° apart against 1/48° in the windows. Fact: of the ring's strikes inside
  the windows, 14 that parted have a window strike less than 0.011° away that did not, and all 14 parted late, after 100 s;
  only one such pair differs the other way. Inference: the longer step, whose energy error grows with the watch (chapter 20),
  probably makes many of these late partings. But a strike 0.01° away is not the same strike, and the ring's count of 88 has a
  counting error of about ±9 strikes, ±0.45 points. So the cause of this part is Open.

Within the measured range, then, the trunks do not end; they thin. That they never end is an Inference from (18.3) and
(18.5), which have no floor; nothing was measured beyond 19 200 J.

**Figure 18.1** (page Figure 50.1). The width $\chi_w$ of the chaotic layer against the strike energy $E$, as defined above:
the chaotic widths of the 60° and the 120° layer added. Across: $E$ in
joules, logarithmic, 500 to 20 000 J. Up: $\chi_w$ in degrees of $\chi$, logarithmic, 0.1° to 5°. Dots: the six measured
widths with their standard errors (the bars are short: at most ±7 % of the width, at 600 J). Solid line: the weighted fit (18.4). Dashed line: $1/E$ through the first point, the
first-order law (18.3). On logarithmic axes a power law is a straight line whose slope is the exponent; the fit's line is
visibly shallower than the dashed one.

> **Key result.** On a ring of strikes of energy $E$ (18.1), chaos above a few hundred joules lives only on four thin
> trunks at $\chi = 60°, 120°, 240°, 300°$, the separatrix directions $\cos^2\chi = I_f/I_s$ {9:chis}. Their width falls
> as $E^{-0.866 \pm 0.021}$ (18.4), more slowly than the first-order $1/E$ (18.3), which is excluded by 6.4 standard
> errors; a logarithmic factor (18.5) is a candidate cause, untested. As far as measured, to 19 200 J, the trunks thin
> and do not end.

### Problems

**Problem 18.1.** (Page problem 6 of section 55.) The 60° and 120° layers together are 4.375° wide at 600 J. With (18.4), how wide is it at 76 800 J? With the
   first-order law $1/E$? *Answer:* $76\,800/600 = 128 = 2^7$; by (18.4) $4.375° \times 128^{-0.866} = 0.0655°$; by $1/E$
   $4.375°/128 = 0.0342°$, half as wide. Seven doublings at 0.549 against seven at 0.5.
**Problem 18.2.** Show from (18.2) that for rods of any shape a layer of fold margin $\Delta m_{\rm f}$ is
   $\Delta m_{\rm f}/\bigl(2\sqrt{I_s/I_f - 1}\bigr)$ radians of $\chi$ wide. For which shape would a given margin be the widest
   angle? *Hint:* $I_s/I_f \to 1$; what does it mean for the folded and the straight pendulum?
**Problem 18.3.** Using (18.5), at what energy would the local slope reach $-0.95$ if $\varepsilon_c = 20$? *Answer:* $\ln(20/\varepsilon) = 20$, so
   $\varepsilon = 20e^{-20} \approx 4.1\times10^{-8}$, $E = 39.2\ \mathrm J/\varepsilon \approx 10^{9}$ J. Opinion: this is why
   a logarithmic correction is hard to see in any measured range.

### Data and checks

18.1 The rings: run r1 (Kaggle), index `notes/fig13/runs/r2/kaggle-r1.json` (pass A to 300 units = 95.8 s on every strike;
pass B to 3000 units = 958 s on the unparted strikes within 8 grid points of a parted one). Step: `step_mult=2`, that is
1/1200 s, no energy projection: `tools/fig13/kaggle_fractal_deep.py` lines 57–85 and 100; appendix A, Table A.1. The
follow-up of 1 994 237 strikes from 95.8 s to 958 s on 8 December: run r200,
`notes/fig13/runs/r2/kaggle-full-tails-r200.json` (1 007 parted, at most 8 per ring; the per-ring counts are in R2, not in the
repo, so the change at 200 J is not stated here). The shares 96 % (22.5 J), 50 % (80 J), 8.4 % (200 J), 4.3 % (600 J) are
r1's, as on the page, section 50, which cites r1 for them. The page's "every share quoted here holds to the digits given" is
not repeated, because 8 of 2048 is 0.4 points. "The Christmas tree" is the page's name for the tree (sec. 50).

18.2 The mean angles of the parted strikes between 150 and 200 J: `notes/fig13/bigstructure/freelimit.py` (as cited by the
page).

18.3 The edge of the 60° trunk (540 × 960 strikes, 100 to 150 J, 64.5° to 67.5°, watches 95.8 s and 958 s): run w1,
`notes/fig13/runs/r2/kaggle-trunk-edge-w1.json`.

18.4 The width law, the Lyapunov windows, the ring shares 2.43 %, 0.37 %, 0.12 %, the rejected floor and the drift band:
the work "the edges of the Christmas tree" (7 December 2026), `notes/fig13/tree-edges/REPORT.md` items 3 to 5 and "Checks
made", `notes/fig13/tree-edges/derivation.md` §§8–9, data `notes/fig13/tree-edges/data/lyap_summary.json` and
`windows_summary.json`.
- `lyap_summary.json`, key `windows`, per energy and trunk: `starts` 768; `cell_deg` 0.020833 at 600 J, 0.00065 at 19 200 J;
  `chaotic` 112 and 98 at 600 J, 222 and 117 at 19 200 J; `width_deg` = chaotic × cell (`600_60` 2.3333, `600_120` 2.0417,
  together the 4.375° of problem 6); `energy_drift_max` at most 2.4e-4. Key `fit`: exponent −0.86641, stderr 0.02118,
  chi2 2.395, dof 4.
- Step and watch of the windows: `tools/fig13/tree_edges/lyap_cpu.py` line 37, `run_lyap.sh`, `run_windows.sh`
  (h = 0.05/120 s × √(600/E); watch 3000 √(600/E) units; momentum part of the gap divided by √(E/600); half-width 8° × 600/E).
  No energy projection. Local slopes between neighbouring energies: derivation.md §9.3.
- Parting counts in the windows (`windows_summary.json`): `600_60` all 154 (drift class 38), `600_120` all 124 (drift 16);
  all-parted widths 3.208° and 2.583°, together 5.79°. The drift class (time ratio t(0.1)/t(0.01) above 5) by energy:
  derivation.md §8.3 (1.13° at 600 J, 0.28 to 0.30° from 2400 to 19 200 J); Lyapunov against parting classes: §9.2. Mirror
  images of the 240° and 300° trunks: derivation.md §8.1.
- The 600 J ring at r1's step with every strike to 958 s: `data/r600_full.json` (h 1/1200 s, 90 parted, energy drift max
  1.3 %, median 0.08 %); r1's 4.30 % and the start-by-start comparison: REPORT.md "Checks made". The 14 + 1 differing nearest
  neighbours: `data/r600_full.npz` against `data/w600_60.npz` and `w600_120.npz`, nearest window strike to each ring angle
  inside the windows (computed for this chapter on 12 December; arithmetic on stored arrays, no new run).
- The report writes "6.4 sigma" and the page 6.3; the quotient is 6.38. The page states the same suspicion of a logarithmic
  correction ("not yet tested"). Figure 18.1 was redrawn by `tools/fig13/organiser/part5_figures.py` from the stored widths;
  the page states that the refit equals the stored exponent, error and chi-square to 12 digits (not checked here).

18.5 Algebra and arithmetic: `part6_checks.py` in this folder (SymPy; output `part6_checks.out.txt`, 0 failures): `18.eps`
(ε at 600 and 19 200 J), `18.chis` (the four roots), `18.dq`, `18.dqdeg` (18.2), `18.width` (4.375°), `18.85a`, `18.85b`
(0.549 and 6.38), `18.log`, `18.logn` ((18.5) and ε_c ≈ 20), `18.pr6` (problem 18.1), `18.gap` (the split of the 600 J
gap), `18.cells` (window spacing and scaled watch).

### Sources used

- I. I. Shevchenko, "The width of a chaotic layer", Phys. Lett. A 372, 808 (2008), open at
  <https://arxiv.org/abs/1312.7099>: §3 "The case of the least perturbed border", eq. (8), and the paragraph after it on the
  slowly pulsating separatrix (read).
- S. M. Soskin, R. Mannella, O. M. Yevtushenko, "Separatrix chaos: new approach to the theoretical treatment" (2007), open
  at <https://arxiv.org/abs/0711.4827>: §1 and §4, eqs. (8)–(11) (read).
- Chapter 9's sources for chaos near a separatrix (cited there, not restated).
