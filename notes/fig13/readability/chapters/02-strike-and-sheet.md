```
Chapter 02 · The strike and the sheet of strikes · Part 1
Draws on: page sections 2 (second half: the strike's energy, the ellipse), 3 (the sheet, the tip (5), the mirror),
       44 (74)–(75) (the two sides, the cheapest strike); 12 (how the cells are drawn: only what the reader needs)
Fixes: audit sec. 3 ("range P = 20" → the window; the sign-change symmetry gets its check; "four-dimensional space"
       used before it is introduced), audit §1.2.6 (one tip convention), audit sec. 2 S code (the inverse of M₀ and the
       principal values are now shown or cited, not quoted bare)
Provides anchors: 2:sheet (2.1); 2:tip (2.2); 2:ellipse (2.4); 2:sides (2.5); 2:Kmin (2.6)
Notation added: none
Open: none on the window: seam repair (12 Dec) writes the half-width 35.56 kg·m²/s, as the data files do (Data note 2);
       the page rounds it to 35.6.
Cold read (12 Dec): the hall is a floor plan of photographs, taps run both ways from the centre; the butterfly's p₁ is the
       refined 3.5573 of the closed orbit, found on the column p₁ = 3.556 (both named, Data note 2); "range P = 20" moved
       to Data note 2.
```

# 2 The strike and the sheet of strikes

## 2.1 The picture

Hang a hundred identical pendulums in a hall, in ten rows of ten, and give each one a different tap. Where a pendulum hangs
in the hall tells you how it was tapped. Along a row, from left to right, the tap on the upper rod runs from hard to the
left, through none at the middle, to hard to the right; from the front row to the back, the tap on the lower rod runs the
same way. All taps lie in the plane in which the pendulums swing. What it then does is its own business. Walk through the hall and you see how the motion changes as
the tap changes. The hall is a table of experiments laid out by their cause, like a seed tray in which each seed is planted a
little deeper than its left neighbour and a little wetter than the one in front.

Fig. 13 is a plan of that hall: at each pendulum's place lies a photograph of the path its tip traced. We have the machine
from chapter 1; now we must say exactly how we set it going. Hence this chapter fixes which experiments the figure lists, how
each one is drawn, and what the energy of a strike looks like on the table.

## 2.2 The sheet

Chapter 1 showed that a state of the pendulum is four numbers, $\mathbf z = (\theta_1, \theta_2, p_1, p_2)$, and that a strike
(§1.11) changes only the momenta of a pendulum hanging at rest. Every experiment of Fig. 13 therefore starts at
$\theta_1 = \theta_2 = 0$ with some momenta $(p_1, p_2)$, and nothing else distinguishes one experiment from another. The set of
all such starts is a plane in the four-dimensional space of states:

$$ \text{the sheet} = \{\,\mathbf z = (0,\ 0,\ p_1,\ p_2)\,\},\qquad \text{one point of the sheet} = \text{one strike}. \tag{2.1} % anchor 2:sheet
$$

The sheet is a two-dimensional slice of a four-dimensional space. A pendulum released from a raised pose, or struck while it
swings, starts off the sheet; chapter 4 places the sheet among all states, and chapter 16 shows how special a slice it is.

**The window.** Fig. 13 draws the part of the sheet with $|p_1| \le 35.56$ and $|p_2| \le 20\ \mathrm{kg\,m^2/s}$, $p_1$ from left to
right and $p_2$ from bottom to top. That rectangle is the **window**. Its width is $\tfrac{16}{9}$ of its height, the shape of
a wide screen. It is cut
into $N_c \times N_c$ **cells**, $N_c = 10$ by default, so one cell is 7.11 kg·m²/s wide and 4 kg·m²/s tall. At the centre of
each cell stands one pendulum, struck with that centre's momenta: $p_1 = \pm3.56, \pm10.67, \pm17.78, \pm24.89, \pm32.00$ and
$p_2 = \pm2, \pm6, \pm10, \pm14, \pm18\ \mathrm{kg\,m^2/s}$ (Fact: page sec. 3).

## 2.3 What each cell draws: the tip

Inside its cell, each pendulum draws the path of the **tip** of its lower rod in ordinary space, in metres, with the pin at
the cell's centre and down pointing down the page. From the positions (1.1), going $l_1$ along the upper rod and $l_2$ along the
lower one,

$$ x = l_1\sin\theta_1 + l_2\sin\theta_2,\qquad y = l_1\cos\theta_1 + l_2\cos\theta_2,\qquad\text{or in one complex number}\quad
\zeta = y + i\,x = l_1e^{i\theta_1} + l_2e^{i\theta_2}. \tag{2.2} % anchor 2:tip
$$

The complex form follows from $e^{i\theta} = \cos\theta + i\sin\theta$: the real part collects the cosines ($y$, downwards), the
imaginary part the sines ($x$, to the right). It is the one convention for the tip in the whole story: real axis pointing
down, imaginary axis to the right, height $h = -y$. In it the tip is the sum of two arrows of fixed lengths $l_1$ and $l_2$
turning at the rates $\dot\theta_1$ and $\dot\theta_2$, which is why the drawings look like spirographs (chapter 11).

The tip can reach at most $l_1 + l_2 = 2\ \mathrm m$ from the pin; Fig. 13 draws that reach as 0.4 of the cell's shorter side
(Fact: page sec. 3). So a drawing never leaves its cell, and two cells never touch. **Two spaces share one sheet of paper**:
the position of a cell is read in momenta (the cause, kg·m²/s), the drawing inside it in metres (the effect). No pendulum
feels its neighbour; if two neighbouring drawings look alike, it is because two nearly equal strikes led to nearly equal
motions.

## 2.4 The mirror on the sheet

The mirror (1.19) sends the state $(\mathbf 0, \mathbf p)$ to $(\mathbf 0, -\mathbf p)$: it maps the sheet onto itself, by a half turn
about its centre. So the pendulum struck with $-\mathbf p$ moves as the mirror image of the one struck with $\mathbf p$, and by
(2.2) its tip is at $(-x, y)$ whenever the other's is at $(x, y)$, because $x$ is odd in the angles and $y$ even. **Every
drawing on Fig. 13 is the left-right mirror image of the drawing in the cell opposite it through the centre of the sheet.**
This is the first thing a reader can check by eye.

## 2.5 The energy of a strike on the sheet

The energy a strike gives is $K(\mathbf p) = \tfrac12\mathbf p^{\mathsf T}M_0^{-1}\mathbf p$, (1.17); for the equal rods
$K = \tfrac67p_1^2 - \tfrac{18}{7}p_1p_2 + \tfrac{24}{7}p_2^2$, (1.18). Because $V = 0$ at the strike, $K$ is the energy $E$ of the
whole motion that follows (§1.11). Two facts about $K$ on the sheet carry the rest of the story.

**The slope of $K$ is the speed.** Differentiate (1.17): $M_0^{-1}$ is symmetric, so

$$ \frac{\partial K}{\partial\mathbf p} = M_0^{-1}\mathbf p = \dot{\boldsymbol\theta}\big|_{\text{just after the strike}} . \tag{2.3} $$

The rates at which the rods start to turn are the slope of the energy on the sheet. Changing the strike by $d\mathbf p$
changes its energy by $dK = \dot{\boldsymbol\theta}\cdot d\mathbf p$: a strike changed at right angles to $\dot{\boldsymbol\theta}$ keeps its energy.

**Strikes of equal energy lie on an ellipse.** $K$ is a quadratic form in $(p_1, p_2)$ and it is positive for every
$\mathbf p \ne 0$, because it is a kinetic energy and no motion of the rods has zero kinetic energy (§1.8). Algebraically: the
matrix $M_0^{-1}$ has the positive diagonal entry $B/(AB - C^2)$ and the positive determinant $1/(AB - C^2)$, and a symmetric
2 × 2 matrix with both is positive definite. A positive quadratic form set equal to a constant is an ellipse centred on the
origin. Write $K = \mathbf p^{\mathsf T}G\,\mathbf p$ with $G = \tfrac12M_0^{-1}$; its two principal values $G_+ > G_-$ (the eigenvalues
of $G$) and their directions give the ellipse's axes: along the direction of $G_\mp$ the ellipse $K = \text{const}$ reaches out to
$\sqrt{K/G_\mp}$. For the equal rods, worked out in chapter 7 {7:G},

$$ K = \text{const}:\ \text{an ellipse with semi-axes}\ \sqrt{K/G_-}\ \text{and}\ \sqrt{K/G_+},\qquad
G_\pm = \tfrac{15 \pm 9\sqrt2}{7} = 3.961,\ 0.3246\ \mathrm{(kg\,m^2)^{-1}},\qquad
\text{long axis}\ \beta = 22.5^\circ\ \text{above the}\ p_1\ \text{axis}. \tag{2.4} % anchor 2:ellipse
$$

The long axis is $\sqrt{G_+/G_-} = 3.49$ times the short one. Along the long axis a strike carries the least energy for its
size, so a pendulum can be struck hardest there for a given energy. The three energies of §1.5 are three such ellipses
nested inside each other: $K = 9.8$ J (semi-axes $\sqrt{9.8/0.3246} = 5.49$ and $\sqrt{9.8/3.961} = 1.57\ \mathrm{kg\,m^2/s}$),
29.4 J and 39.2 J. They outline the eye (chapter 6 {6:thresholds}); chapter 7 explains why the ellipse leans, and the
cross term $-\tfrac{18}{7}p_1p_2$ of (1.18), the tie, is the whole reason.

## 2.6 Two sides of the sheet

Which way does the upper rod start? By (1.12) at $\Delta = 0$,

$$ \dot\theta_1 = \frac{B\,p_1 - C\,p_2}{AB - C^2}\quad\Big(= \tfrac{12}{7}p_1 - \tfrac{18}{7}p_2\ \text{for equal rods}\Big),\qquad
\dot\theta_1 = 0 \iff B\,p_1 = C\,p_2 \iff p_1 = \tfrac{C}{B}\,p_2 = \tfrac32\,p_2 . \tag{2.5} % anchor 2:sides
$$

The line $p_1 = \tfrac32 p_2$, at $\arctan(2/3) = 33.7°$ above the $p_1$ axis, splits the sheet into two halves. Below
and to the right of it, $Bp_1 > Cp_2$, and the upper rod starts to the right, $\dot\theta_1 > 0$; above and to the left it starts
to the left. The worked example of chapter 1, $\mathbf p = (3.03, 4.03)$, lies on the left side: $\tfrac{12}{7}\cdot3.03 - \tfrac{18}{7}\cdot4.03
= 5.19 - 10.36 < 0$, so the upper rod starts backwards, as found there. Chapter 4 needs this split, because its strobe counts
the passes of the upper rod in one direction only.

## 2.7 The cheapest strike

To set the lower rod turning with a given momentum $p_2$ about the elbow, how little energy can a strike spend? Hold $p_2$ fixed
and vary $p_1$. By (2.3), $\partial K/\partial p_1 = \dot\theta_1$, so $K$ is smallest where $\dot\theta_1 = 0$, on the line (2.5), and the
second derivative $\partial^2K/\partial p_1^2 = B/(AB - C^2) > 0$ says it is a minimum. Put $p_1 = (C/B)\,p_2$ into (1.17):

$$ K = \frac{B\,\frac{C^2}{B^2}p_2^2 - 2C\,\frac{C}{B}p_2^2 + A\,p_2^2}{2(AB - C^2)} = \frac{p_2^2\,(A - C^2/B)}{2(AB - C^2)} = \frac{p_2^2\,(AB - C^2)/B}{2(AB - C^2)} ,$$

$$ K_{\min}(p_2) = \frac{p_2^2}{2B}\quad\Big(= \tfrac32\,p_2^2\ \text{for equal rods}\Big). \tag{2.6} % anchor 2:Kmin
$$

**Meaning.** The cheapest strike leaves the upper rod still. Then only the lower rod turns, about the elbow, with
$p_2 = B\dot\theta_2$ by (1.10), and its energy is $\tfrac12B\dot\theta_2^2 = p_2^2/(2B)$: exactly (2.6). Any motion of the upper rod is
extra energy for the same $p_2$. Geometrically, the line (2.5) passes through the top and the bottom point of every ellipse
(2.4): at the highest point of an ellipse the slope $\partial K/\partial p_1$ must vanish. So an ellipse of energy $K$ reaches up
to $|p_2| = \sqrt{2BK}$; for the pupil's edge, 9.8 J, that is $\sqrt{2\cdot\tfrac13\cdot9.8} = 2.56\ \mathrm{kg\,m^2/s}$. Chapter 16 uses
(2.6) as the lower edge, the bowl, of the wall of strikes {16:wall}.

**Why it holds, in one sentence.** The slope of the energy on the sheet is the starting speed of the rods, (2.3), so the
energy is least, for a fixed turn of the lower rod, where the upper rod does not start to turn.

## 2.8 Checks

*Units.* In (2.6), $p_2^2/B$ is $(\mathrm{kg\,m^2/s})^2/(\mathrm{kg\,m^2}) = \mathrm J$. In (2.5), $Bp_1/(AB - C^2)$ is
$\mathrm{kg\,m^2}\cdot\mathrm{kg\,m^2/s}/(\mathrm{kg^2m^4}) = 1/\mathrm s$, a rate.

*A limit.* With no tie, $C = 0$, the line (2.5) is $p_1 = 0$: only a strike with no $p_1$ leaves the upper rod still, as it
must when the rods are not coupled. The energy (1.17) is then $K = p_1^2/(2A) + p_2^2/(2B)$, a sum of two separate rods'
energies with no cross term, so its ellipses have their axes along $p_1$ and $p_2$ and do not lean. The tilt comes from $C$
alone.

*Two routes to one number.* For the equal rods at $p_2 = 2$, (2.6) gives 6 J. Directly from (1.18) at $p_1 = 3$, $p_2 = 2$:
$\tfrac67\cdot9 - \tfrac{18}{7}\cdot6 + \tfrac{24}{7}\cdot4 = 7.71 - 15.43 + 13.71 = 6.00$ J. Same number.

## 2.9 Worked example: the butterfly's strike

The strike $\mathbf p = (3.557,\ 12.211)\ \mathrm{kg\,m^2/s}$ draws the butterfly of chapter 13. (It lies 0.002 to the right of
the column of cells at $p_1 = 3.556$; the closed orbit was searched for along that column and found here, chapter 13.)

- Energy by (1.18): $\tfrac67(12.652) - \tfrac{18}{7}(43.435) + \tfrac{24}{7}(149.109) = 10.84 - 111.69 + 511.23 = 410.38\ \mathrm J$, which is
  10.47 times the 39.2 J needed to stand both rods up.
- Side by (2.5): $\dot\theta_1 = \tfrac{12}{7}(3.557) - \tfrac{18}{7}(12.211) = 6.098 - 31.400 = -25.30\ \mathrm{rad/s}$: the upper rod starts
  backwards. And $\dot\theta_2 = \tfrac{36}{7}\big(-\tfrac12\cdot3.557 + \tfrac43\cdot12.211\big) = 74.59\ \mathrm{rad/s}$.
- Check by the other route: $K = \tfrac12\,\mathbf p\cdot\dot{\boldsymbol\theta} = \tfrac12\big(3.557\times(-25.30) + 12.211\times74.59\big) = \tfrac12(-90.0 + 910.8) = 410.4\ \mathrm J$. Same
  number, within the rounding of the speeds.
- The cheapest strike with the same $p_2$ costs $K_{\min} = \tfrac32(12.211)^2 = 223.7\ \mathrm J$, (2.6). The butterfly's strike pays
  186.7 J more, all of it for setting the upper rod turning backwards.

> **Key result.** The sheet (2.1) is the plane $\theta_1 = \theta_2 = 0$ of the four-dimensional state space: one point, one
> strike. Fig. 13 shows the window $|p_1| \le 35.56$, $|p_2| \le 20\ \mathrm{kg\,m^2/s}$, cut into $10 \times 10$ cells, each drawing its
> tip (2.2) in metres. Mirror cells through the centre draw mirror images. On the sheet the energy $K = E$ has the starting
> speeds as its slope (2.3), its level curves are tilted ellipses (2.4), the line $p_1 = \tfrac32p_2$ (2.5) separates the two ways
> the upper rod can start, and on that line lie the cheapest strikes, $K_{\min} = p_2^2/(2B) = \tfrac32p_2^2$ (2.6).

### Problems

1. Where does the pupil's edge, $K = 9.8$ J, cross the two axes of the sheet? Set $p_2 = 0$ in (1.18), then $p_1 = 0$. Why is
   the ellipse wider than it is tall? (Answers: $|p_1| = \sqrt{9.8\cdot7/6} = 3.38$, $|p_2| = \sqrt{9.8\cdot7/24} = 1.69\ \mathrm{kg\,m^2/s}$.
   A strike with $p_2 = 0$ costs $K = p_1^2/(2\cdot\tfrac{7}{12})$, one with $p_1 = 0$ costs $K = p_2^2/(2\cdot\tfrac{7}{48})$: by (1.18) the
   inertia that $p_1$ alone meets is $\det M_0/B = A - C^2/B = 7/12\ \mathrm{kg\,m^2}$, the one $p_2$ alone meets is
   $\det M_0/A = B - C^2/A = 7/48\ \mathrm{kg\,m^2}$, four times smaller. $p_2$ is the angular momentum of the light lower rod about
   the elbow; it needs a fast spin, and so much energy. Inertias in the ratio 4 make the ellipse twice as wide as tall.)
2. Show from (1.18) that the strike that leaves the upper rod still, $p_1 = \tfrac32p_2$, has $K = \tfrac32p_2^2$, and so by (2.6) it is
   the cheapest strike with that $p_2$.
3. Twist the upper rod alone, $\mathbf p = (1,\ 0)\ \mathrm{kg\,m^2/s}$. Find the starting speeds and show that the tip starts
   backwards at 0.86 m/s. (Answer: $\dot\theta_1 = \tfrac{12}{7} = 1.71$, $\dot\theta_2 = -\tfrac{18}{7} = -2.57\ \mathrm{rad/s}$; tip speed
   $l_1\dot\theta_1 + l_2\dot\theta_2 = -0.86\ \mathrm{m/s}$.)
4. Repeat §2.7 with $p_1$ fixed and $p_2$ free. Show that the cheapest strike now leaves the **lower** rod still and costs
   $p_1^2/(2A)$, and that the ellipse of energy $K$ reaches out to $|p_1| = \sqrt{2AK}$. (Answer: by (2.3) the minimum is where
   $\partial K/\partial p_2 = \dot\theta_2 = 0$. Then (1.10) at $\Delta = 0$ gives $p_1 = A\dot\theta_1$, so $K = \tfrac12A\dot\theta_1^2 = p_1^2/(2A)$.
   "Still" here means the lower rod does not turn: it keeps its direction and is carried along by the elbow. Its momentum
   about the elbow is not zero, $p_2 = C\dot\theta_1$, because the elbow itself moves. For the equal rods $\sqrt{2AK} =
   \sqrt{8K/3}$, which is 5.11 kg·m²/s at 9.8 J.)

---

### Data and checks

1. Algebra: `part1_checks.py` in this folder, tags `2.K` (1.18), `2.tip` (2.2), `2.dK` (2.3), `2.G`, `2.pupil`, `2.ratio`
   (2.4), `2.sides`, `2.sidesn` (2.5), `2.Kmin`, `2.Kminn`, `2.Kmin2`, `2.pb4`, `2.two`, `2.top` (2.6), `2.pb5` (problem 4), `2.pb1`–`2.pb3` (the butterfly's
   410.385 J and the problems). The principal values and the tilt are also checked by `../check_derivations.py`, tags
   `(12)`, `(13)`, `(13)b` (derivation check, section 2, rows for sec. 7).
2. Window and cells (Fact: page sec. 3): $p_1$ from −35.56 to +35.56, $p_2$ from −20 to +20 kg·m²/s; cell centres as listed in
   §2.2. The half-width 35.56 = 20 × 16/9 kg·m²/s is the one the data files use (Fact: `tools/fig13/kaggle_fractal_deep.py`
   line 33, `check_half=(35.5555555556, 20.0)`; `tools/fig13/kaggle_ratio_study.py` line 41, `SI_P, ASPECT = 20.0, 16 / 9`;
   `tools/fig13/families_ground.py` line 4), and the listed centres, ±3.556 … ±32.00 (the butterfly was searched for on the column
   $p_1 = 3.556$; the closed orbit found there has the refined $p_1 = 3.557313$, `tools/fig13/release_check.py` line 16),
   are those of that window. The page calls this window "range $P = 20$". The page rounds it to 35.6; the closed-orbit search keeps orbits with $|p_1| \le 35.6$
   (`tools/fig13/hunt.py` line 130), a rounding that only widens its filter by 0.04.
3. The drawing (Fact: page sec. 3 and 12): reach 2 m = 0.4 of the cell's shorter side; on a wide screen one cell's height
   stands for 4 kg·m²/s of strike and about 5 m of drawing; on a phone the sheet is drawn square. How each mark is drawn is
   appendix B {B:figures}.
4. Figure: Fig. 13 itself; its "Energy limits" button draws the ellipses (2.4) at 9.8 J and 39.2 J (page sec. 12).

### Sources used

- J. S. Heyl, *The Double Pendulum Fractal* (2008), eqs. 5–7 (the same quadratic form of the strike energy),
  <https://www.famaf.unc.edu.ar/~vmarconi/fiscomp/Double.pdf>. Read by the derivation-check thread.
- Principal axes of a quadratic form: D. Tong, *Classical Dynamics*, §2.6 (the same diagonalisation of a positive quadratic
  form, used for small oscillations), <https://www.damtp.cam.ac.uk/user/tong/dynamics.html>. Read in this thread.
