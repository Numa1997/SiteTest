```
Chapter 05 · How to tell order from chaos: twins · Part 2
Draws on: page sections 4 and 41 (merged), 40 (the picture); page problem 1 of sec. 55
Fixes: audit sec. 4 (units of d, v > 0.5 ⇔ d̄ > 0.032, "Runge–Kutta", "2swap's program"), audit 1.2.1 and sec. 40
       (colour scale: not described here, cited from 15:scale), audit 1.2.2 / derivation check "41 vs 54" (no step quoted:
       cites A:steps), audit sec. 41 (σ only a phrase; τ → t₀; tori and actions cited), audit 1.3 (v and t* never related)
Provides anchors: 5:gap (5.1), 5:glow (5.3), 5:lyapunov (5.5), 5:tstar (5.8)
Notation added: none (uses d, d₀, d̄, v, σ, t*, t_w, Φ(t) of notation.md; the unit vector n̂ of a direction is written in words)
Open: the step of the glow map is read from the code in the Data note and left to appendix A to state (A:steps); the
      intercept of the fitted line of the slope-0.829 strike is not stored (Data note 3), so the cause of the 2.3 s gap
      between 8.3 s and 5.99 s in §5.6 and §5.8 stays open
Cold read (12 Dec): hair "about"; units of p₁ and why 35.56; §5.2 points to 5.5 and 5.6; (5.2) written with a column
      and a matrix, growth time t_g defined; calm strike's slope 0.35 in prose; v = 1 read correctly; Oseledec and the
      bound |c₁|s₁ ≤ d/d₀ ≤ s₁ added after (5.6); "within a burst or two" withdrawn (8.3 s against 5.99 s is three burst
      widths); t₀ line tied to the watches used; clip bounds; new §5.8 worked example (strike (−6, 2), glow read from
      the stored map), Checks now §5.9
```

# 5 How to tell order from chaos: twins

## 5.1 The picture

Drop two leaves side by side into a mountain stream. In a calm pool they drift together for minutes, drawing apart only
slowly. Over the rapids they are a metre apart within seconds. Nobody pushed one leaf harder than the other: the water
itself pulls neighbours apart, gently in the pool and violently in the rapids.

The double pendulum is a stream of that kind, with pools and rapids, and we want to know which is which. So we strike it,
and we strike a **twin** the same way, except that the twin's upper rod starts turned by a ten-thousandth of a radian: 0.1 mm
at the end of a 1 m rod, about the thickness of a hair. Both follow the same equations (1.15) exactly. If they stay side by
side, the motion is predictable, because a small error in how we struck it stays small. If they part, a hair decides the
future. We turn this test into two numbers, a quick verdict over a short watch (the **glow** $v$) and a clock (the **parting
time** $t^*$), and we show that both measure one quantity of the motion, the **Lyapunov exponent** $\sigma$.

In pictures, without the mathematics: film 15, part 1, "A swing you can't predict", from 0:00, and part 2, "Some swings
are calm", from 1:25. The eye station "One strike, one point", step 1, runs the twin test live for two strikes.

## 5.2 The model: twins and their gap

Take a strike $\mathbf p = (p_1, p_2)$ of the hanging pendulum (chapter 1). Its state just after the strike is
$\mathbf z(0) = (0, 0, p_1, p_2)$. The twin starts at

$$ \mathbf z'(0) = \mathbf z(0) + (d_0,\ 0,\ 0,\ 0),\qquad d_0 = 10^{-4}\ \mathrm{rad}, $$

the same strike with the upper rod turned by $d_0$. Both states then move by (1.15), the pendulum with no friction and
gravity $g = 9.8\ \mathrm{m/s^2}$. The **gap** between the twins at time $t$ is the plain distance between their four numbers,

$$ d(t) = \sqrt{\delta\theta_1^2 + \delta\theta_2^2 + \delta p_1^2 + \delta p_2^2}\,,\qquad
\delta\theta_i = \theta_i'(t) - \theta_i(t),\quad \delta p_i = p_i'(t) - p_i(t), \tag{5.1} % anchor 5:gap
$$

so that $d(0) = d_0$.

**A word on units.** (5.1) adds radians to $\mathrm{kg\,m^2/s}$. It is a number only once we fix the units: radians for
the angles and $\mathrm{kg\,m^2/s}$ for the momenta of these rods (1 kg, 1 m). Another choice, say momenta in
$\mathrm{g\,m^2/s}$, would weigh the momentum differences a thousand times more. Section 5.5 shows that the exponent $\sigma$
does not depend on the units at all, and section 5.6 that the parting time moves by at most a known amount,
$|\ln c|/\sigma$ when the momenta are measured in units smaller by the factor $c$.

**How the two are followed.** The twins are not solved by hand; (1.15) is integrated step by step on a computer, with
the method and the step size stated once, in appendix A ({A:steps}). Here only the result matters: two state curves
$\mathbf z(t)$ and $\mathbf z'(t)$, and their gap $d(t)$.

## 5.3 Two ways a gap can grow

**Order: two runners.** Two runners at almost the same pace start together. After one minute they are a few metres apart,
after ten minutes ten times as far: the gap grows in proportion to time. This is how twins part in a calm motion.
Chapter 4 showed that a calm motion of the pendulum winds round a torus, with two angles $\psi_1, \psi_2$ that advance at
steady rates $\Omega_1, \Omega_2$ set by the two actions $J_1, J_2$ ({4:tori}). The twin starts on a neighbouring torus,
its rates differ by a small fixed amount, and its angles slide away from the pendulum's at a constant speed ({4:twist}).
Write the two torus angles as a column $\boldsymbol\psi = (\psi_1, \psi_2)$, their rates as $\boldsymbol\Omega$ and the two
actions as $\mathbf J$. The difference of the actions, $\delta\mathbf J$, is a fixed column, and the rates change with the
actions through the 2 × 2 matrix $\partial\boldsymbol\Omega/\partial\mathbf J$ (the twist), so

$$ \delta\boldsymbol\psi(t) = \delta\boldsymbol\psi(0) + \frac{\partial\boldsymbol\Omega}{\partial\mathbf J}\,\delta\mathbf J\;t . \tag{5.2} $$

The angles and momenta $(\theta_1, \theta_2, p_1, p_2)$ are smooth, bounded functions of the angles on the torus, so a
difference of the torus angles that grows in proportion to $t$ makes a gap $d$ that grows at most in proportion to $t$.
If $d(t) \approx d_0\,(1 + t/t_g)$, with some growth time $t_g$, a thousandfold growth needs $t \approx 1000\,t_g$.

Measured on one calm strike at 75.6 J, the largest value of $d(t)$ over the watch grew only seventeenfold in 958 s, from
$10^{-4}$ to $1.7\times10^{-3}$ (Fact: page sec. 41; Data note 3). On a log-log plot this largest gap rises with a slope of
about 0.35 (Fact, an estimate from one sample per second; Data note 3), less than the slope 1 of a gap that grows in
proportion to time. Inference: much of the gap is a bounded wobble that does not accumulate.

There is a reason for that wobble. Our twins differ only in the angle $\theta_1$, and every strike starts hanging, at a
point of the reversal's fixed set (the planes $\theta_1, \theta_2 \in \{0, \pi\}$, {1:reversal}). A torus that crosses
this set is carried onto itself by the reversal, so its actions take the same value at $(\theta, \mathbf p)$ and at
$(-\theta, \mathbf p)$; at $\theta = 0$ their slope along $\theta_1$ is zero. A twin shifted only in $\theta_1$ therefore
starts on the *same* torus to first order: $\delta\mathbf J$ is of order $d_0^2 = 10^{-8}$, and the steady drift of (5.2) is
that much smaller. What is left is the bounded wobble of a shifted phase. A twin shifted in a momentum would drift at
the steady rate of (5.2). (Derivation: the symmetry argument above; measured on calm strikes in chapter 17, §17.5.)

**Chaos: compound interest.** Money at a fixed rate of interest does not grow by a fixed amount each year; it grows by a
fixed *factor*. A chaotic gap does the same: it multiplies by about the same factor every fraction of a second, so that
$\ln d$ climbs a straight line in time, $d(t) \approx d_0\,e^{\sigma t}$. The slope $\sigma$ of that line is the subject
of section 5.5.

## 5.4 The glow: a quick verdict over 6.67 s

The first of the two numbers is the **glow**. Each strike of the window ($|p_1| \le 35.56\ \mathrm{kg\,m^2/s}$,
$|p_2| \le 20\ \mathrm{kg\,m^2/s}$; the width $20 \times 16/9 = 35.56$ gives the window the 16 : 9 shape of a screen),
on a grid of $1280 \times 720 = 921\,600$ strikes, is watched with its twin for $t_w = 6.67\ \mathrm s$. After every step
of the computation the gap is capped at 1 (two twins farther apart than that are as unrelated as two strangers), and the
capped gap is averaged over the watch:

$$ \bar d = \big\langle \min\big(1,\ d(t)\big) \big\rangle_{0 \le t \le t_w},\qquad
v = \operatorname{clip}\!\Big(\frac{\ln(1000\,\bar d)}{\ln 1000},\ 0,\ 1\Big). \tag{5.3} % anchor 5:glow
$$

Here $\operatorname{clip}(x, 0, 1)$ is $x$ held inside $[0, 1]$. The glow is $v = 0$ when $\bar d \le 10^{-3}$: the twins
stayed within ten times their start on average. It comes close to $v = 1$ only when the capped gap sits at 1 for nearly the
whole watch, that is, when the twins parted almost at once; twins that part late in the watch get a middling $v$. In between, $v$ counts powers of ten of $\bar d$, on a scale where three powers fill the range.

**Where 0.5 sits.** We call a strike **chaotic by the glow** when $v > 0.5$. Put $v = \tfrac12$ into (5.3):

$$ \ln(1000\,\bar d) = \tfrac12\ln 1000 \quad\Longrightarrow\quad 1000\,\bar d = \sqrt{1000}
\quad\Longrightarrow\quad \bar d = \frac{1}{\sqrt{1000}} = 0.0316 . \tag{5.4} $$

So $v > 0.5$ means $\bar d > 0.032$: on average over the watch the twins were more than 300 times their starting gap apart.
By this count 5.5 % of the window is chaotic by the glow (Fact: page sec. 4).

The glow is a finite-time verdict. It answers "did the twins part within 6.67 s?", not "is this motion chaotic?". A
motion whose gap grows slowly, or late, is called calm by the glow. Chapter 6 meets exactly this case below 9.8 J.

## 5.5 The Lyapunov exponent

**The definition.** Let the twins start a distance $d_0$ apart and let $d_0$ shrink to zero, so that the twin stays close
to the pendulum for as long as we like. The **largest Lyapunov exponent** of the motion that starts at $\mathbf z(0)$ is

$$ \sigma = \lim_{t\to\infty}\ \lim_{d_0\to0}\ \frac1t\,\ln\frac{d(t)}{d_0}\qquad(\text{in }1/\mathrm s). \tag{5.5} % anchor 5:lyapunov
$$

[ChaosBook, ch. 6 "Lyapunov exponents", §6.2, eqs. (6.5) and (6.7).] The inner limit makes the twin infinitesimally close,
so that its gap obeys the equations of motion linearised about the pendulum's own path; the outer limit averages the
growth rate over the whole motion. A calm motion has $\sigma = 0$: by (5.2) its gap grows like $t$, and
$(\ln t)/t \to 0$. A chaotic motion has $\sigma > 0$.

**Why almost every twin grows at the largest rate.** Write the small gap as a column $\delta\mathbf z$. In the linear
limit the gap at time $t$ is the starting gap carried by the Jacobian of the flow, chapter 4's $\Phi(t)$:

$$ \delta\mathbf z(t) = \Phi(t)\,\delta\mathbf z(0),\qquad \Phi(t) = \frac{\partial\mathbf z(t)}{\partial\mathbf z(0)} . $$

Square its length: $d(t)^2 = \delta\mathbf z(0)^{\mathsf T}\,\Phi^{\mathsf T}\Phi\,\delta\mathbf z(0)$. The matrix
$\Phi^{\mathsf T}\Phi$ is symmetric and positive, so it has four orthogonal unit directions $\mathbf u_1, \dots, \mathbf u_4$
along which it simply multiplies, by $s_1^2 \ge s_2^2 \ge s_3^2 \ge s_4^2 > 0$: the four stretches of a small ball of
starting states after time $t$. The directions $\mathbf u_k$ depend on $t$, but for long times they settle to fixed
directions, so the numbers $c_k$ below settle to fixed numbers too (the Oseledec multiplicative ergodic theorem; ChaosBook,
remark 6.1, which states that the limits exist for almost every starting point). Split the starting gap along them, $\delta\mathbf z(0) = d_0\sum_k c_k\mathbf u_k$ with
$\sum_k c_k^2 = 1$. Then

$$ \frac{d(t)^2}{d_0^2} = \sum_{k=1}^{4} c_k^2\,s_k^2 = c_1^2\,s_1^2\,\Big(1 + \sum_{k\ge2}\frac{c_k^2}{c_1^2}\,\frac{s_k^2}{s_1^2}\Big). \tag{5.6} $$

[ChaosBook, §6.2, the expansion after eq. (6.10).] In a chaotic motion $s_1$ grows like $e^{\sigma t}$ and outgrows every
other stretch exponentially, so the bracket tends to 1. Take the logarithm and divide by $t$:
$\tfrac1t\ln(d/d_0) = \tfrac1t\ln|c_1| + \tfrac1t\ln s_1 + (\text{a term that tends to } 0)$, and the first term tends to
0 as well, because $c_1$ settles to a fixed number. The same follows without the bracket: since $\sum_k c_k^2 = 1$ and $s_1$
is the largest stretch, (5.6) gives $|c_1|\,s_1 \le d/d_0 \le s_1$, and both ends grow at the rate of $s_1$. So the limit (5.5) is the growth rate of the largest stretch **for every starting direction with $c_1 \ne 0$**.
Only the twins started exactly at right angles to $\mathbf u_1$ escape, and a direction picked without knowledge of the
motion, such as "turn the upper rod a little", is never exactly at right angles. In the picture of the stream: whatever
way you place the two leaves, the rapids soon line them up along the direction in which the water pulls hardest.

**Why the units do not matter for $\sigma$.** Measure momenta in other units; then each $\delta p_i$ is multiplied by a fixed
factor $c$, and the new gap $d'$ lies between $\min(1, c)\,d$ and $\max(1, c)\,d$. Then
$\tfrac1t\ln(d'/d_0')$ differs from $\tfrac1t\ln(d/d_0)$ by at most $\tfrac1t|\ln c|$ plus a fixed amount from the start,
which vanishes as $t \to \infty$. So $\sigma$ is the same in every units. (Inference, from the definition; ChaosBook
remark 6.1 warns that the *finite-time* stretches do depend on the choice of distance, which is why the next section says how
much the parting time can move.)

**The bursts.** The limit (5.5) is an average. Over a finite time the gap does not climb a straight line in $\ln d$: it
climbs in bursts, each time the motion passes near a pose where the rods are nearly folded. For one chaotic strike, a
least-squares line through $\ln d(t)$ has the slope 0.829 per second; the bursts scatter about the line by a factor of
about $e^{0.6} \approx 1.8$ (Fact: page sec. 41; Data note 3). In a system with calm islands among the chaos a motion can
also stick near an island for a long time, and over that stretch its growth rate dips towards zero [ChaosBook, §6.2, the
paragraph after eq. (6.11)].

## 5.6 The parting time: a clock

The second number is a stopwatch. Start it at the strike and stop it when the twins are clearly in different places:

$$ t^* = \min\{\,t : d(t) \ge 0.1\,\}. \tag{5.7} $$

The threshold 0.1 is a thousand times the starting gap. If the twins have not parted by the end of the watch $t_w$, the
strike gets no $t^*$, only the statement "not parted within $t_w$". (Chapter 15 maps $t^*$ over the window, with colours
stated once in {15:scale}: yellow for the earliest partings, through orange and red to dark red for the latest, black for
strikes not parted within the watch.)

**The clock reads the exponent.** For a chaotic strike put $d(t) \approx d_0\,e^{\sigma t}$ into (5.7):

$$ 0.1 = 10^{-4}\,e^{\sigma t^*}\quad\Longrightarrow\quad e^{\sigma t^*} = 1000\quad\Longrightarrow\quad
t^* \approx \frac{\ln 1000}{\sigma} = \frac{6.91}{\sigma} . \tag{5.8} % anchor 5:tstar
$$

So a map of $t^*$ is a map of $1/\sigma$, read backwards: a short parting time is a large exponent. The "approximately" is
earned: because of the bursts, the twins part when one burst first reaches 0.1, not when the average line does. For the
strike with slope 0.829 per second, (5.8) predicts $6.91/0.829 = 8.3\ \mathrm s$; the twins actually part at 5.99 s (Fact:
page sec. 41), 2.3 s early. One burst is a factor $e^{0.6}$ in the gap, or $0.6/0.829 = 0.72\ \mathrm s$ in time, so the miss
is about three burst widths, a factor $e^{0.829\times2.35} \approx 7$ in the gap. (5.8) assumes that the line starts at $d_0$
at $t = 0$. Where this strike's fitted line really starts is not stored, so how much of the miss comes from an early jump of
the gap and how much from one strong late burst is open (Data note 3). For this strike (5.8) gives the parting time to
within about a third, not to within a burst. Section 5.8 reads the same strike on the glow map.

**Units again.** If the gap is measured in other units, $d$ changes by at most a factor $c$ (section 5.5), so the
crossing of 0.1 moves by at most $|\ln c|/\sigma$, the time a chaotic gap needs to grow by the factor $c$. For
$\sigma \approx 1$ per second and a factor 10 that is about 2.3 s; the verdict "parted within the watch" changes only for
strikes that part near its end (Inference).

**The watches in the pendulum's own time.** The two long watches of later chapters, 95.8 s and 958 s, are 300 and 3000 of
the pendulum's time units $t_0 = \sqrt{l_1/g} = 0.31944\ \mathrm s$ ({3:t0}); the glow's 6.67 s is about $21\,t_0$.

## 5.7 How the glow and the clock relate

Both numbers watch the same gap; the glow averages it over a fixed 6.67 s, the clock records when it crosses 0.1. To link
them, take the simplest chaotic gap, $d(t) = d_0\,e^{\sigma t}$, which stays below the cap 1 for the whole watch. Its time
mean over $t_w$ is

$$ \bar d = \frac{1}{t_w}\int_0^{t_w} d_0\,e^{\sigma t}\,dt = \frac{d_0}{\sigma t_w}\big(e^{\sigma t_w} - 1\big). \tag{5.9} $$

Set it equal to the threshold (5.4), $\bar d = 1/\sqrt{1000}$, with $d_0 = 10^{-4}$ and $t_w = 6.67\ \mathrm s$, and solve
for $\sigma$ (one equation in one unknown; Newton's method or a few trials): $\sigma t_w = 7.81$, so

$$ \sigma = 1.17\ \mathrm{s^{-1}},\qquad t^* = \frac{6.91}{1.17} = 5.9\ \mathrm s,\qquad d(t_w) = 10^{-4}e^{7.81} = 0.25 < 1 . \tag{5.10} $$

The last number checks the assumption that the cap was not reached. **Reading (Inference, for the pure exponential gap):**
a strike is chaotic by the glow roughly when its twins part (reach 0.1) by about 5.9 s of the 6.67 s watch, that is, when
$\sigma$ exceeds about $1.2\ \mathrm{s^{-1}}$. A chaotic motion with a smaller exponent, $\sigma = 0.5\ \mathrm{s^{-1}}$ say,
would part only after $6.91/0.5 = 14\ \mathrm s$ and look calm on the glow map. The bursts blur this border by a factor of
about 1.8 in the gap, which is about $0.6/\sigma$, half a second near the border, in the time.

A calm gap that grows like (5.2), $d(t) \approx d_0(1 + t/t_g)$ with some growth time $t_g$, has the mean
$\bar d \approx d_0(1 + t_w/2t_g)$; to reach 0.0316 it would have to grow 630-fold within the watch. That is not what
regular twins do (the calm strike of section 5.3 grew seventeenfold in 958 s), so the glow and the clock agree that it
is calm.

So the two maps are one idea read two ways. The glow is a quick verdict that needs only 6.67 s per strike and draws the
whole window in fine detail; it sees chaos whose exponent is above about $1.2\ \mathrm{s^{-1}}$. The parting time is a clock
that keeps running as long as we can afford to watch; it sees slow chaos too, and it tells calm from chaotic without any
threshold on $\sigma$, provided the watch is long enough. Chapters 15 and 20 use it.

## 5.8 Worked example: one strike, read by the clock and by the glow

Take the strike $\mathbf p = (-6,\ 2)\ \mathrm{kg\,m^2/s}$, the chaotic strike of sections 5.5 and 5.6. By (1.18) its energy is
$\tfrac67\cdot36 + \tfrac{18}{7}\cdot12 + \tfrac{24}{7}\cdot4 = 30.86 + 30.86 + 13.71 = 75.43\ \mathrm J$. Its twins part at
$t^* = 5.99\ \mathrm s$ (Fact: page sec. 41), inside the 6.67 s watch of the glow. Section 5.7 says that a strike whose
twins part by about 5.9 s sits at the glow's border, $v \approx 0.5$. We check that in two ways.

*First way: the clock, through (5.9).* Read the exponent off the parting time as if the gap were a pure exponential,
$\sigma = 6.908/5.99 = 1.153\ \mathrm{s^{-1}}$, so $\sigma t_w = 7.69$. Then (5.9) gives
$\bar d = 10^{-4}\,(e^{7.69} - 1)/7.69 = 0.0283$, and (5.3) gives $v = \ln 28.3/\ln 1000 = 0.48$. The gap at the end of the
watch, $10^{-4}e^{7.69} = 0.22$, is below the cap, so (5.9) applies. The clock says: just below the border.

*Second way: the stored glow map.* The strike lies on the corner where four pixels of the map meet. Their glow values,
read back from the stored picture, are 0.44, 0.48, 0.59 and 0.61 (Fact: Data note 5): two just below the border, two just
above. The map, too, puts this strike on the border.

The two ways agree. The fitted slope does not: a pure exponential at $\sigma = 0.829\ \mathrm{s^{-1}}$ would have
$\bar d = 10^{-4}(e^{5.53} - 1)/5.53 = 0.0045$ and $v = 0.22$, well inside the calm side. The glow, like the clock, is set by
when the gap actually gets large, bursts included, not by the average slope.

For contrast, the calm strike of section 5.3 lies next to $(4,\ -3)$, which has exactly the same energy, 75.43 J; all four
pixels around $(4,\ -3)$ have $v = 0$ (Fact: Data note 5). Same energy, opposite verdicts: the energy alone does not decide (chapter 6).

**Why it holds, in one sentence.** The glow and the clock read the same gap, so a strike whose twins reach 0.1 just before
the end of the watch has a mean gap just at the border, wherever the bursts fall.

## 5.9 Checks

*Units.* $\sigma$ is in $1/\mathrm s$, so $\sigma t$ and $\ln 1000/\sigma$ have the right dimensions; $d$ is a number in the
fixed units of section 5.2.

*A limit.* As $\sigma \to 0$ in (5.9), $e^{\sigma t_w} - 1 \to \sigma t_w$ and $\bar d \to d_0$: a gap that does not grow
averages to its start, $v = \operatorname{clip}(\ln 0.1/\ln 1000,\ 0,\ 1) = \operatorname{clip}(-\tfrac13,\ 0,\ 1) = 0$. Dark, as it must be.

*The threshold factor.* From $d_0 = 10^{-4}$ to 0.1 is $\ln 1000 = 6.908$ e-foldings, the number in (5.8).

> **Key result.** Twins are a pendulum and its copy started $d_0 = 10^{-4}$ rad apart; their gap is (5.1). The largest
> Lyapunov exponent (5.5) is the long-time growth rate of an infinitely small gap; almost every starting direction grows at
> this rate, (5.6), and it does not depend on units. Calm twins part like runners, in proportion to time; chaotic twins
> part like compound interest, and the parting time (5.7) reads the exponent, $t^* \approx 6.91/\sigma$, (5.8), but only
> roughly: the bursts can move it by seconds (8.3 s predicted, 5.99 s found for one strike). The glow (5.3) is a quick verdict over 6.67 s; with a pure exponential gap it calls a strike chaotic when
> $\sigma \gtrsim 1.2\ \mathrm{s^{-1}}$, that is $t^* \lesssim 5.9\ \mathrm s$, (5.10).

### Problems

1. A chaotic strike has $\sigma = 1.2$ per second. Use (5.8) to estimate its parting time. By what factor does the gap grow
   in one more second? (Answer: $6.91/1.2 = 5.76\ \mathrm s$; $e^{1.2} = 3.32$.)
2. Show from (5.3) that $v = 1/3$ and $v = 2/3$ correspond to $\bar d = 0.01$ and $\bar d = 0.1$. (Answer:
   $1000\,\bar d = 1000^{v}$.)
3. In (5.6) take two directions only, with $s_1 = e^{t}$ and $s_2 = e^{-t}$ (the pair of a Hamiltonian flow, {4:pairs}), and
   a twin with $c_1 = 0.01$, $c_2 = 0.99995$. When does the first term overtake the second? (Answer: when
   $0.01\,e^{t} = 0.99995\,e^{-t}$, $t = \tfrac12\ln 99.995 = 2.3$ time units.)
4. With momenta measured in units ten times smaller ($c = 10$), how much earlier can a strike with $\sigma = 2\ \mathrm{s^{-1}}$
   part? (Answer: at most $\ln 10/2 = 1.15\ \mathrm s$.)

### Data and checks

1. *The glow map.* Made by `tools/fig13/chaos_map.py`; its line 24 sets `steps=16000, h=0.05 / 30 / 4`, that is
   16 000 steps of 1/2400 s = 0.417 ms, which is 6.67 s (Fact: read-only, file and line). The step is settled for the whole
   story in appendix A ({A:steps}); the page's sec. 41 and sec. 54 disagree about the steps of the later maps, which
   appendix A resolves. The map's measure is the one of 2swap's open-source renderer swaptube (his video "Double Pendulums
   are Chaoticn't", 2025, 7:08 to 7:20, cited on the page in sec. 14), computed here with a step four times finer
   (`chaos_map.py` lines 1–8).
2. *Integrator.* Fourth-order Runge–Kutta in 64-bit arithmetic (page sec. 4 and 41); appendix A.
3. *Measured numbers.* 5.5 % chaotic by the glow (page sec. 4); slope 0.829 per second, parting at 5.99 s, burst scatter
   $e^{0.6}$ (page sec. 41, handle `notes/fig13/collection/films/audit/a4_gaps.py`); the calm strike at 75.6 J grew
   seventeenfold in 958 s with log-log slope about 0.35 (page sec. 41, handle `notes/fig13/collection/films/audit/AUDIT.md`
   item 7). Copied from the page; not checked here. `a4_gaps.py` fits the line `np.polyfit(tw, ln gap, 1)` over 0 to
   5.99 s (7191 steps of 1/1200 s) and prints only its slope, the predicted time and the scatter; the intercept is printed
   nowhere and no output file is stored (searched 12 December 2026), so §5.6 leaves the cause of the 2.3 s miss open. The
   numbers belong to the film's pixels: the chaotic strike is (−5.996, 2.000), 75.33 J, stored t* = 5.9925 s; the calm one
   (4.001, −3.004), 75.56 J (AUDIT.md items 5 and 6; the exact strikes (−6, 2) and (4, −3) both have 75.43 J).
4. *Algebra.* (5.4), (5.8), (5.9)–(5.10) and problems 1–4 are checked in `check_part2.py`. The new numbers of §5.6 and §5.8
   (0.72 s, factor 7.0, 75.43 J, σ = 1.153, σt_w = 7.69, d̄ = 0.0283, v = 0.48 and 0.22, d(t_w) = 0.22) were checked in the
   cold read with SymPy and listed in `coldread/fixes-P2.md`; they are not yet lines of `check_part2.py`.
5. *Glow of the worked example.* Read back from `public/images/fig13/chaos-map-rods-P20.png` with the conventions of
   `coldread/recount_shares.py` (pixel centres as in `chaos_map.py`, v = (alpha/255)^(1/0.8), checked against the red
   channel, which is linear in v). Around (−6, 2): pixels (531, 323), (532, 323), (531, 324), (532, 324) at
   p = (−6.028, 2.028), (−5.972, 2.028), (−6.028, 1.972), (−5.972, 1.972) have v = 0.607, 0.481, 0.443, 0.589 (alpha 171,
   142, 133, 167). Around (4, −3): pixels (711–712, 413–414) all have alpha 0, v = 0. The map's step (1/2400 s) is half
   the step of `a4_gaps.py` (1/1200 s), and its pixels are 0.028 kg m²/s off the strike; the parting time is sensitive
   to that (the pixel at p₁ = −6.004 parts at 6.08 s, AUDIT.md item 6), so the agreement is "on the border", not a digit.

### Sources used

- P. Cvitanović et al., *ChaosBook.org*, version 16.0, chapter 6 "Lyapunov exponents", §6.2, eqs. (6.5)–(6.11) and the
  expansion after (6.10); the paragraph after (6.11) (a Hamiltonian orbit captured near an elliptic island, its finite-time
  exponent dipping "arbitrarily close to 0+"); remark 6.1 (dependence of finite-time stretches on the norm; the Oseledec
  multiplicative ergodic theorem, by which the limits (6.7)–(6.11) exist for almost every point).
  <https://chaosbook.org/chapters/Lyapunov.pdf>. Read in this thread; the after-(6.11) paragraph and remark 6.1 re-read in
  the cold read, 12 December 2026.
- V. I. Oseledec, "A multiplicative ergodic theorem. Lyapunov characteristic numbers for dynamical systems",
  Trans. Moscow Math. Soc. 19 (1968) 197–231. Cited through ChaosBook remark 6.1; not read in this thread.
- D. Tong, *Classical Dynamics* (Cambridge lecture notes), §4.5 (action-angle variables, the steady rates behind (5.2)),
  <https://www.damtp.cam.ac.uk/user/tong/dynamics/clas.pdf>. Read by the derivation-check thread; cited through {4:twist}.
