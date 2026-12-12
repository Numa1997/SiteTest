```
Chapter 18 · High energy: the four trunks · Part 6
Draws on: page section 50 (the tree, the trunks, the width law), its Figure 50.1, problem 6 of section 55
Fixes: audit sec. 50 (name before picture; run names and "the session …" in the prose; no source for the width law;
       three topics in one section); audit 1.6; audit 1.1 (φ → χ, w(E) → χ_w(E)); derivation check §2 row 50
       (the width law: C− Inference, source added); "6.3 standard errors" made exact (6.38); σ never used for a standard error
Provides anchors: 18:tree (18.1), 18:width (18.4)
Notation added: none (χ_w(E) is used as the page measures it; see Open)
Open: (1) notation.md calls χ_w(E) a half-width; the page's measured width is the full chaotic width of the 60° layer plus
      that of the 120° layer (Fact: tree-edges data, see note 18.4). This draft defines χ_w as the page measures it. The
      exponent of (18.4) does not depend on the choice. Resolved in the seam repair (12 Dec): notation.md now calls χ_w
      the full width. (2) The frequency argument of §18.4 cites {11:scaling}, which is not
      in part 6's "may assume" list; it is cited by anchor only.
```

# 18 High energy: the four trunks ★

## 18.1 The picture

Throw a stick end over end, hard. It whirls like a propeller and lands somewhere you could have guessed, because at that
speed its weight hardly bends the spin. Throw it gently and the weight takes over: it tumbles, and where it tumbles to
depends on how you let go. Somewhere between these two throws the weight and the spin are an even match, and that is where
small differences in the throw decide the outcome.

A double pendulum struck very hard is that propeller. Gravity is then a small shake on a fast, orderly motion. This chapter
asks where chaos survives when the strike is hard, and how fast it disappears as the strike grows. The answer: it survives
only on four thin layers, it never disappears, and it thins a little more slowly than the simplest theory says.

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
200 J and every 0.5 J from 200 to 600 J, about 5.7 million strikes in all. Each was watched with its twin (chapter 5) to
$t_w = 958$ s and marked parted or not parted.

**The tree.** Now stack the rings: $\chi$ across, from 0° to 360°, and $E$ upwards. Paint the strikes that did *not*
part black. The black region looks like a fir tree standing on its tip at $E = 0$, and the page calls it the Christmas tree;
this chapter calls it **the tree** from here on. Read it from the bottom up (Fact, note 18.1):

- Below about 5 J almost nothing parts: the bottom of the stack is black all the way round. This is the pupil of the eye
  (chapter 6) seen ring by ring.
- Around 22.5 J, 96 % of a ring parts. This is the widest crown of chaos, in the iris (chapter 6).
- Above it the parted share falls: 50 % at 80 J, 8.4 % at 200 J, 4.3 % at 600 J.
- What chaos remains above a few hundred joules runs upwards in **four thin vertical bands**, the **trunks**. Between them
  the black returns.

For the strikes below 200 J that were at first watched only 95.8 s, a second watch carried all of them to 958 s. Of those
1 994 237 strikes, 1 007 more parted, 0.05 %, and never more than 8 of the 2048 on one ring, so every share above holds to
the digits given (Fact, note 18.1).

## 18.3 Why four, and why at 60°

**Gravity's shake.** Gravity can give or take at most the energy of lifting both rods from hanging to straight up,
$2(U_1 + U_2) = 39.2$ J for the equal rods (chapter 1). Against the energy $E$ of the motion that is the small number

$$ \varepsilon = \frac{2(U_1 + U_2)}{E} = \frac{39.2\ \mathrm J}{E} \tag{9:epsilon} $$

of chapter 9: $\varepsilon = 0.065$ at 600 J, $0.002$ at 19 200 J (check `18.eps`).

**Gravity off.** Set $\varepsilon = 0$. Then nothing turns the whole pendulum about the pin, so the angular momentum
$L = p_1 + p_2$ is kept as well as the energy, and with two kept quantities for two angles the motion is orderly
(chapter 9). In it the elbow does one of two things: it swings back and forth, or it **folds through**, the lower rod
passing the upper one again and again. Between the two lies the **separatrix**, the motion that just reaches the folded
position with no bend speed left {9:separatrix}. Chapter 9 showed that a strike folds through when its energy exceeds
$(I_s/I_f)\,X^2$, the spin energy multiplied by the ratio of the straight to the folded inertia {9:fold}, and so that the
separatrix lies where

$$ \cos^2\chi_s = \frac{I_f}{I_s} = \frac{2/3}{8/3} = \frac14 \tag{9:chis} $$

for the equal rods. On a full ring, $0 \le \chi < 360°$, the equation $\cos^2\chi = \tfrac14$ has four solutions,
$\cos\chi = \pm\tfrac12$:

$$ \chi = 60°,\quad 120°,\quad 240°,\quad 300° \qquad(\text{that is } \pm\chi_s \text{ and } 180° \pm \chi_s). $$

(Check `18.chis`.) Each is a direction of strike, the same at every energy, because both sides of the fold-through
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
  moves it out by about 0.2°: at 66.0° the share rises from 26 % to 46 %.

> **Why it holds, in one sentence.** With gravity off, the strike's energy and angular momentum fix the elbow's motion
> completely, and the only place where a small push can change its course is the knife-edge between swinging and folding,
> which lies at the four directions $\cos^2\chi = I_f/I_s$.

## 18.4 How fast the trunks thin

**What is measured.** Let $\chi_w(E)$ be the width, in degrees of $\chi$, of the chaotic layer at energy $E$. As the page
measures it, $\chi_w$ is the width of the 60° layer plus the width of the 120° layer, each counted as the number of chaotic
strikes in a narrow window across the trunk times the window's spacing (Fact, note 18.4). At 600 J it is
$2.333° + 2.042° = 4.375°$ (check `18.width`).

"Chaotic" here is not the parting test of the rest of Part V. Each strike's largest Lyapunov exponent $\sigma$ {5:lyapunov}
was estimated, 9 216 strikes in narrow windows across the trunks at 60° and 120°, from 600 to 19 200 J, every one watched to
the end of its run. The chaotic and the orderly strikes differ in $\sigma$ by a factor of about a thousand, with an empty
gap between the two groups (Fact, note 18.4). So whether a strike is chaotic is not a matter of where a threshold is put,
and the width is a count, not a fit.

**The first-order expectation, step by step.**

*Step 1: an angle is an energy margin.* At a fixed energy, how far a strike is from the separatrix can be measured by its
**fold margin**, the share of the energy left over after paying the barrier of the fold:

$$ q(\chi) = \frac{E - (I_s/I_f)X^2}{E} = 1 - \frac{I_s}{I_f}\cos^2\chi , $$

by (18.1). $q > 0$ folds through, $q < 0$ swings, $q = 0$ is the separatrix. Differentiate in $\chi$:

$$ \frac{dq}{d\chi} = \frac{I_s}{I_f}\,2\cos\chi\sin\chi = \frac{I_s}{I_f}\sin 2\chi . $$

At $\chi_s$, with $\cos\chi_s = \sqrt{I_f/I_s}$ and $\sin\chi_s = \sqrt{1 - I_f/I_s}$,

$$ \frac{dq}{d\chi}\bigg|_{\chi_s} = 2\,\frac{I_s}{I_f}\sqrt{\frac{I_f}{I_s}}\sqrt{1 - \frac{I_f}{I_s}} = 2\sqrt{\frac{I_s}{I_f} - 1} = 2\sqrt3 \tag{18.2} $$

for the equal rods, 0.0605 per degree (checks `18.dq`, `18.dqdeg`). Near a trunk the angle and the margin are
proportional: a layer of margin $\Delta q$ is a layer of angle $\Delta q/(2\sqrt3)$ radians. So whatever law the margin
obeys, the angle obeys it too.

*Step 2: the margin is shaken by an amount proportional to $\varepsilon$.* Over one turn gravity moves at most
$2(U_1 + U_2) = \varepsilon E$ between height and motion, and its torque changes $L$, so the barrier $L^2/2I(\Delta)$ of the
elbow's valley (chapter 9) moves up and down by a share of order $\varepsilon$ of the energy. The theory of a periodically
shaken separatrix, in its simplest form, says the chaotic layer is as wide in energy as the shake is large: Shevchenko
derives the layer's half-width in energy as proportional to the perturbation's amplitude at a fixed ratio of frequencies
[Shevchenko, arXiv:1312.7099, §3, eq. (8)], and in the limit of slow shaking finds the half-width equal to $2\varepsilon$
in his relative energy units ["slowly pulsating separatrix", same section, the paragraph after eq. (8)].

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

$$ \chi_w(E) \propto E^{-0.866\,\pm\,0.021}\qquad(\chi^2 = 2.4\ \text{for 4 degrees of freedom}), \tag{18.4} % anchor 18:width $$

the weighted fit of the widths measured at 600 to 19 200 J; the number after ± is the fit's standard error. Two readings
of the exponent:

- Each doubling of the energy keeps $2^{-0.866} = 0.549$ of the layer, not $2^{-1} = 0.50$ (check `18.85a`).
- The exponent lies $(1 - 0.866)/0.021 = 6.38$ standard errors from $-1$ (check `18.85b`). The first-order law (18.3) is
  excluded. (The page says 6.3; the quotient is 6.38, which rounds to 6.4.)

**Why shallower than −1: one candidate.** The simple theory is not the whole story near a separatrix. Soskin, Mannella and
Yevtushenko show that the chaotic layer's width in energy can be larger than the shake by a *logarithmic* factor: for one
class of shaken systems the width is of order $h\ln(1/h)$, where $h$ is the size of the shake, for another it stays of
order $h$ with a large numerical factor [Soskin, Mannella, Yevtushenko, arXiv:0711.4827, §1 (introduction), and §4,
eqs. (9)–(11)]. Suppose the first case applied here, $\chi_w \propto \varepsilon\ln(c/\varepsilon)$ with some number $c$.
Take logarithms and differentiate in $\ln E$, using $d\ln\varepsilon/d\ln E = -1$:

$$ \ln\chi_w = \ln\varepsilon + \ln\ln\frac c\varepsilon + \text{const},\qquad
\frac{d\ln\chi_w}{d\ln E} = -1 + \frac{1}{\ln(c/\varepsilon)} . \tag{18.5} $$

(Check `18.log`.) The local slope is shallower than $-1$, as measured, and creeps towards $-1$ as $E$ grows. To give
$-0.866$ in the middle of the measured range ($E = \sqrt{600 \times 19\,200} = 3394$ J, $\varepsilon = 0.0116$) it needs
$\ln(c/\varepsilon) = 7.46$, $c \approx 20$; the local slope would then run from $-0.825$ at 600 J to $-0.891$ at 19 200 J
(check `18.logn`). This is an Inference, not a test: $c$ is not known from theory here, which of the two classes the double
pendulum belongs to is not settled, and whether four widths with standard errors of about 0.02 in the exponent could see a
drift of 0.07 has not been checked. The page states the same suspicion ("a logarithmic correction near the separatrix … not
yet tested").

**What follows for whole rings** (Fact, note 18.4). The chaotic share of a ring is 2.43 % at 600 J, 0.37 % at 4800 J and
0.12 % at 19 200 J. There is no floor. An earlier fit of the ring counts with a constant floor of 3.6 % is rejected: a band
about 0.29° wide of orderly strikes right beside a trunk's edge *parts* in the twin test without being chaotic. Their twins
drift apart slowly and steadily, as twins on neighbouring tori do {4:twist}, and over a long watch even that slow drift
reaches 0.1. These strikes inflated the high-energy counts of the parting test. The trunks never end; they thin.

**Figure 18.1** (page Figure 50.1). The width $\chi_w$ of the chaotic layer against the strike energy $E$. Across: $E$ in
joules, logarithmic, 500 to 20 000 J. Up: $\chi_w$ in degrees of $\chi$, logarithmic, 0.1° to 5°. Dots: the measured
widths with their standard errors. Solid line: the weighted fit (18.4). Dashed line: $1/E$ through the first point, the
first-order law (18.3). On logarithmic axes a power law is a straight line whose slope is the exponent; the fit's line is
visibly shallower than the dashed one.

> **Key result.** On a ring of strikes of energy $E$ (18.1), chaos above a few hundred joules lives only on four thin
> trunks at $\chi = 60°, 120°, 240°, 300°$, the separatrix directions $\cos^2\chi = I_f/I_s$ {9:chis}. Their width falls
> as $E^{-0.866 \pm 0.021}$ (18.4), more slowly than the first-order $1/E$ (18.3), which is excluded by 6.4 standard
> errors; a logarithmic factor (18.5) is a candidate cause, untested. The trunks never end.

### Problems

**Problem 18.1.** (Page problem 6 of section 55.) The layer is 4.375° wide at 600 J. With (18.4), how wide is it at 76 800 J? With the
   first-order law $1/E$? *Answer:* $76\,800/600 = 128 = 2^7$; by (18.4) $4.375° \times 128^{-0.866} = 0.0655°$; by $1/E$
   $4.375°/128 = 0.0342°$, half as wide (check `18.pr6`). Seven doublings at 0.549 against seven at 0.5.
**Problem 18.2.** Show from (18.2) that for rods of any shape a layer of fold margin $\Delta q$ is
   $\Delta q/\bigl(2\sqrt{I_s/I_f - 1}\bigr)$ radians of $\chi$ wide. For which shape would a given margin be the widest
   angle? *Hint:* $I_s/I_f \to 1$; what does it mean for the folded and the straight pendulum?
**Problem 18.3.** Using (18.5), at what energy would the local slope reach $-0.95$ if $c = 20$? *Answer:* $\ln(20/\varepsilon) = 20$, so
   $\varepsilon = 20e^{-20} \approx 4.1\times10^{-8}$, $E = 39.2\ \mathrm J/\varepsilon \approx 10^{9}$ J. Opinion: this is why
   a logarithmic correction is hard to see in any measured range.

### Data and checks

18.1 The rings: run r1 (Kaggle), index `notes/fig13/runs/r2/kaggle-r1.json`; the follow-up of 1 994 237 strikes from 95.8 s
to 958 s on 8 December: run r200, `notes/fig13/runs/r2/kaggle-full-tails-r200.json`. Shares by energy as on the page,
section 50.

18.2 The mean angles of the parted strikes between 150 and 200 J: `notes/fig13/bigstructure/freelimit.py` (as cited by the
page).

18.3 The edge of the 60° trunk (540 × 960 strikes, 100 to 150 J, 64.5° to 67.5°, watches 95.8 s and 958 s): run w1,
`notes/fig13/runs/r2/kaggle-trunk-edge-w1.json`.

18.4 The width law, the Lyapunov windows, the ring shares 2.43 %, 0.37 %, 0.12 %, the rejected floor and the 0.29° drift
band: the work "the edges of the Christmas tree" (7 December 2026), `notes/fig13/tree-edges/REPORT.md` items 3 to 5, data
`notes/fig13/tree-edges/data/lyap_summary.json`. In that file the key `windows` holds, per energy and trunk, `width_deg`
(chaotic count × cell); at 600 J, `600_60.width_deg` = 2.3333 and `600_120.width_deg` = 2.0417, together the 4.375° of
problem 6. The report itself writes "6.4 sigma" where the page writes 6.3. Figure 18.1 was redrawn by
`tools/fig13/organiser/part5_figures.py` from the stored widths; the page states that the refit equals the stored
exponent, error and $\chi^2$ to 12 digits (not checked here).

18.5 Algebra: `part6_checks.py` in this folder, checks `18.*` (SymPy; output `part6_checks.out.txt`, 0 failures).

### Sources used

- I. I. Shevchenko, "The width of a chaotic layer", Phys. Lett. A 372, 808 (2008), open at
  <https://arxiv.org/abs/1312.7099>: §3 "The case of the least perturbed border", eq. (8), and the paragraph after it on the
  slowly pulsating separatrix (read).
- S. M. Soskin, R. Mannella, O. M. Yevtushenko, "Separatrix chaos: new approach to the theoretical treatment" (2007), open
  at <https://arxiv.org/abs/0711.4827>: §1 and §4, eqs. (8)–(11) (read).
- Chapter 9's sources for chaos near a separatrix (cited there, not restated).
