```
Chapter 15 · The parting time as a map · Part 5
Draws on: page sections 40 (colour paragraph only), 42, 43; run history to the Data note
Fixes: audit 1.2.1 (colour scale backwards in sec. 40), 1.2.5 ("the eye" names two data sets), 1.6 (run names in prose),
       sec. 42 (box dimension before it is explained; Figure 42.1 caption about storage), sec. 43 (film shown before its
       chapters; 3-D axes not stated); derivation-check §2 rows "40", "42 vs 54" (with the 4 361 866 slip of that row
       corrected: 42.13 % is of 8 294 400)
Provides anchors: 15:scale (15.4)–(15.6), 15:window (15.3) and the share table
Notation added: Σ(t), share of the strikes of a map parted by the time t (1), from the free letters of notation.md §6.
                Seam repair (12 Dec): the position of a parted strike on the colour bar is the upright word pos (0 to 1),
                and the scale's two curves are crowd and even, because ς is chapter 3's mode coordinate, F the force and
                G = ½M₀⁻¹. The approved scale's own notes call them s, F, G and the log time u; s is the Jacobi arc length
                (ch. 17) and u the weight of ch. 8, so here they are pos, crowd, even and ln t.
Open: (1) the script that built the scale is not in the repository; its rule, knots and stops were read from the R2 scale file
      itself (Data note 15.4), so (15.5) is now the stored rule. (2) Whether a calm twin ever reaches 0.1 is not measured (§15.3).
Cold read (12 Dec): Film 14 is described on the approved scale (15.5)–(15.6) (project decision, 12 Dec: the film is
      repainted on it); the page's sec. 40 colour sentence is replaced by §15.5, without a correction paragraph.
Cold read (12 Dec, P5): 99.77 % now says it is of the black of A1's zoom 4 (run v3); calm twins: "drift in proportion to time"
      replaced by the same-doughnut argument of §17.5 and the measured slow growth; (15.5) corrected to the stored rule
      pos = 0.06 + 0.94[1 − 0.7 crowd − 0.3 even] with even and crowd defined (crowd is from the wide 2000 s view, not the disc
      map); colour stops' positions given; F/G and "approved notes" out of the prose; "same colour" → "first 2.6 % of the bar";
      the Film 14 caption's check count explained and its Open moved to Data note 15.5; notation.md out of the prose.
```

# 15 The parting time as a map

## 15.1 The picture

Drop two leaves side by side into a mountain stream. In a calm pool they drift together for minutes and only slowly draw
apart. Over the rapids they are a metre apart within seconds. Now do it a million times, from a million starting places,
and write on each starting place how long its two leaves stayed together. The result is a map of the stream drawn in time:
dark where the water is calm, bright where it is wild, and, wherever a pool meets a rapid, a fringe of places where the
leaves held together for a long while and then let go.

Chapter 5 built this pair of leaves for the pendulum, the twins, and the stopwatch that times them, the parting time $t^*$
{5:tstar}. Chapter 6 painted the sheet of strikes by a yes or a no: parted within 6.67 s, or not. That throws away most of
what the stopwatch knows. Hence we now keep the whole reading, give every strike of the window its own time, and turn the
sheet into a map of times.

## 15.2 The model

Everything here is already defined; this section only collects it.

- A **strike** gives the hanging pendulum the momenta $\mathbf p = (p_1, p_2)$ (chapter 1, (1.16)); its energy is
  $E = K(\mathbf p)$, (1.17), because the height energy is zero hanging.
- Its **twin** is the same strike with the upper rod started $10^{-4}$ rad further round. The gap $d(t)$ between the two
  states is {5:gap}, and the **parting time** is the first time the gap reaches 0.1, {5:tstar}:

$$ t^*(\mathbf p) = \min\{\,t : d(t) \ge 0.1\,\}. \tag{15.1} $$

- A strike is followed for a fixed time, the **watch** $t_w$. If $d$ has not reached 0.1 by $t_w$, the strike is **not
  parted within the watch**. It has no $t^*$ on this map; it may part later.
- The **window map** is $t^*$ over $3840 \times 2160 = 8\,294\,400$ strikes evenly spaced over the middle of the window,
  $|p_1| \le 14.4$, $|p_2| \le 8.1\ \mathrm{kg\,m^2/s}$ (the frame of the eye, 16 by 9 like the window itself), watched
  for $t_w = 958$ s (Fact: Data note 15.1). The steps of the
  computation are in appendix A {A:steps}.

The window map is one data set. "The eye" is not: it is the *shape* that every map of the sheet shows, pupil, iris and two
streaks (chapter 6). The disc map of chapter 20, watched to 3900 s on another grid, is a different data set; its shares
cannot be compared with this chapter's without saying so {20:disc}.

## 15.3 How much has parted, and by when

**The share curve.** Count the strikes whose twins have parted by the time $t$ and divide by the number of strikes:

$$ \Sigma(t) = \frac{\#\{\mathbf p : t^*(\mathbf p) \le t\}}{8\,294\,400}. \tag{15.2} $$

$\Sigma$ can only grow with $t$, because a strike that has parted stays parted. It is the fraction of the map that is coloured
when the watch is $t$ long.

**Measured** (Fact: page sec. 42 and Figure 42.1; handle in Data note 15.1):

| watch $t$ | 3 s | 10 s | 95.8 s | 958 s |
|---|---|---|---|---|
| share parted $\Sigma(t)$ | 4.68 % | 31.04 % | 41.10 % | 42.13 % |

$$ \text{median of } t^* \text{ over the parted strikes} = 5.76\ \mathrm s. \tag{15.3} % anchor 15:window $$

Read the table as a story. Within three seconds only one strike in twenty has parted. In the next seven seconds a quarter
of the window goes: that is the fast chaos, the strikes whose parting time is set by a large Lyapunov exponent,
$t^* \approx \ln 1000/\sigma$ {5:tstar}. After ten seconds the curve flattens hard. The ninety seconds after that add ten
points; the last 862 seconds, nine tenths of the whole watch, add one point.
That last point, from 41.10 % to 42.13 %, was measured with the map's own step of 1/1200 s only; no part of it was
re-checked with a finer step (appendix A, {A:steps}, says how far a share can move with the step).

**Where the last point comes from.** The 958 s watch was not run on every strike from the start (Fact: page sec. 42).
Every strike was first watched to 95.8 s. Of those not yet parted, the ones next to a parted strike were followed on to
958 s first; then all the others, 4 361 866 strikes, were followed to 958 s as well. Of these 4 361 866, 0.075 % parted, about
3 270 strikes (Fact: page sec. 42). The arithmetic of the two numbers shows where the late partings sit (Inference,
arithmetic on the page's numbers):

- not parted at 95.8 s: $8\,294\,400 \times (1 - 0.4110) = 4\,885\,402$ strikes;
- of them, followed first because a parted strike lay next to them: $4\,885\,402 - 4\,361\,866 = 523\,536$;
- parted between 95.8 s and 958 s, all together: $8\,294\,400 \times (0.4213 - 0.4110) = 85\,432$ strikes;
- of these, from the far group: about 3 270; so from the near group about $85\,432 - 3\,270 = 82\,162$, which is
  $82\,162 / 523\,536 \approx 16\ \%$ of the near group.

A strike next to a parted strike is about two hundred times more likely to part late ($16\ \%$ against $0.075\ \%$) than
one far from any. The late partings sit on the borders of the calm regions. That is the fringe of the leaves at the edge
of the pool, now counted. (That they sit on the borders is also what the pictures show; Inference, page sec. 42.)

**Black means "not within this watch".** A strike that has not parted by 958 s is drawn black. It may part at 959 s or
never. On a calm island the twins hardly drift at all. Every strike starts with both rods hanging, a pose that the motion
passes through as its own mirror image (chapter 16), and a twin that differs only in an *angle* there starts on the very
same doughnut as its strike, not on a neighbouring one, as far as the offset is small (§17.5). The two then turn at the same rhythms, and their gap
wobbles instead of growing (Inference, §17.5). Measured on one calm strike at 75.6 J, the gap grew only seventeenfold in
958 s, more slowly than in proportion to time (Fact: page sec. 41; chapter 5, §5.3). Whether such a twin ever reaches
0.1 has not been measured (Open). So black on a calm island means "not parted, and drifting at most very slowly", while black
next to a fringe may mean "parts soon after the watch". Every map in this part states its watch.

## 15.4 A short watch can fake a structure

A long exposure shows stars a short one misses; a short one can also invent shapes that are not there.

The first parting-time map of this window (Data note 15.2) watched every strike for only 31.9 s. In its zoomed-in
pictures the black, not-parted region was cut by fine stripes, and their fractal dimension was measured as 1.68 to 1.71,
the mark of a fractal border (Fact: page sec. 42; how such a dimension is measured is chapter 19). One of those zooms, a
small square $1/64$ kg m²/s wide near $\mathbf p = (5.40, 2.03)$ kg m²/s, was then computed again with four strikes per old
pixel and watched for 95.8 s. In that square 14.8 % of the pixels had been black at 31.9 s; of those black pixels,
99.77 % now had all four strikes parted, and only 0.010 % of the square stayed black (Fact: Data note 15.2). The stripes
were strikes whose twins had not yet had time to part. The "dimension" measured where the 31.9 s line happened to fall,
not a border of the motion.

This is a statement about the striped zoom, not about the whole window. On the whole window the black hardly shrinks
between the two watches: 61.19 % at 31.9 s, 58.90 % at 95.8 s (Fact: Data note 15.2). Most of the window's black is calm
islands, which a longer watch does not erase.

The rule this teaches (Inference): a border on a map of parting times is a property of the pendulum only where lengthening
the watch no longer moves it. Chapter 19 measures a border that way.

## 15.5 The colour scale ★

This section is the only place where the colours of the parting-time pictures are defined. Every other chapter, appendix
B and every station cite it as {15:scale}.

**What it must do.** The parting times on the maps run from a fifth of a second to an hour: the first pair on the disc map
parts at 0.19 s, the last at 3900 s (Fact: page sec. 54). That is more than four powers of ten. On a scale even in $t$,
everything before 100 s, which is 95 % of all partings (Fact: page sec. 54), would be squeezed into the first 2.6 % of the
bar ($100/3900$). So the scale is even
in the **log time**, written $\ln t$ for short,

$$ \ln\big(t / 1\ \mathrm s\big), \tag{15.4} $$

on which equal *ratios* of time get equal steps: 1 s to 10 s is as long as 100 s to 1000 s.

**The position on the colour bar.** Each parted strike gets a number $\mathrm{pos}$ between 0 and 1, its place on the bar, and $\mathrm{pos}$
decides the colour. For $t^* \le 2000$ s

$$ \mathrm{pos} = 0.06 + 0.94\,\Big(1 - \big[\,0.7\,\mathrm{crowd}(t^*) + 0.3\,\mathrm{even}(t^*)\,\big]\Big). \tag{15.5} % anchor 15:scale $$

The two curves are:

- $\mathrm{even}(t) = \dfrac{\ln(t/0.3\ \mathrm s)}{\ln(2000\ \mathrm s/0.3\ \mathrm s)}$, held at 0 below 0.3 s and at 1 above 2000 s. It
  is even in $\ln t$: equal ratios of time, equal steps of colour.
- $\mathrm{crowd}(t)$ is the share of parted strikes whose parting time is at most $t$. It follows the partings themselves:
  it rises steeply where many strikes part and slowly where few do, so that the colour changes fastest where the picture
  holds the most points. It was counted once, on the 315 947 parted strikes of a wide picture of the sheet (out to 600 J,
  watched 2000 s), and then **frozen**: it is the same function on every picture, whatever map or watch the picture shows.

Both rise from 0 to 1 between 0.3 s and 2000 s, so $\mathrm{pos}$ falls from 1 (earliest) to 0.06 at 2000 s (latest
before the tail). The stored scale holds $\mathrm{pos}$ at 64 times from 0.3 s to 2000 s and joins them by straight lines in
$\ln t$ (Fact for the rule, the counting set and the knots: Data note 15.4). What the weights do, measured on the stored
scale: 53 % of the bar goes to partings between 1 s and 10 s, where most strikes part, against 10 % for 100 s to 1000 s
(Fact: Data note 15.4).

The weights say how the bar is shared: seven tenths of it follows where the partings are, three tenths keeps every decade
of time visible, even a decade in which almost nothing parts.

**After 2000 s.** A strike can part after 2000 s on a longer watch. Its colour must stay darker than every earlier one and
must never become black, because black is reserved for "not parted". The tail

$$ \mathrm{pos}(t) = \frac{\mathrm{pos}(2000\ \mathrm s)}{1 + \log_{10}(t/2000\ \mathrm s)}, \qquad t > 2000\ \mathrm s, \tag{15.6} $$

does both. At $t = 2000$ s the denominator is 1, so the tail joins (15.5) without a jump. Each further factor of ten in
time adds 1 to the denominator, so $\mathrm{pos}$ keeps falling, by less and less, and is never zero for any finite $t$. Check with the
stored values (Fact: Data note 15.4): $\mathrm{pos}(2000\ \mathrm s) = 0.06$, so (15.6) gives
$\mathrm{pos}(20\,000\ \mathrm s) = 0.06/2 = 0.03$ and $\mathrm{pos}(200\,000\ \mathrm s) = 0.06/3 = 0.02$, the two stored values. At 958 s the
stored value is $\mathrm{pos} = 0.0961$. (The offset 0.06 in (15.5) is there so that the part up to 2000 s ends exactly
where the tail starts.)

**The colours.** The position $\mathrm{pos}$ is turned into a colour along one ramp of reds, from dark to bright, with six
colour stops evenly placed on the bar and smooth blending between them:

| | not parted | latest partings | | | | | earliest partings |
|---|---|---|---|---|---|---|---|
| at $\mathrm{pos}$ | — | 0 | 0.2 | 0.4 | 0.6 | 0.8 | 1 |
| colour | black | `#5a000c` | `#6a0010` | `#d01020` | `#ff6b5e` | `#ff9a2e` | `#ffe94a` |
| reads as | black | very dark red | dark red | red | light red | orange | yellow |

Black means "not parted within the watch". A parted strike runs from dark red ($\mathrm{pos}$ near 0, the latest partings) through
red and orange to yellow ($\mathrm{pos}$ near 1, the earliest). **Yellow is first, dark red is last, black has not parted.** The
lightness rises strictly along the ramp, from 16.5 at the dark end to 91.7 at the yellow end (CIELAB lightness, on a scale of 0 to 100) (Fact: Data note
15.4), so the order of times is also the order from dark to light, and it survives a grey print.

Why this direction (Opinion): the eye is drawn to light colours first, and the first partings are the strongest chaos;
the late fringes, the subject of chapter 19, sit darkly at the borders of the black calm, which is where they are.

Every parting-time picture and film of this story, Film 14 included, uses (15.5)–(15.6) (Data note 15.5).

## 15.6 Film: one kick, one map, one book

Film 14, *One kick, one map, one book* (6:22, 41 scenes; the page's figure "Film 14"), shows this chapter's map grown by a
clock hand, then uses the next two chapters' ideas: a strobe light makes a section, and the map stands up as a wall inside
a book of sections. It is best watched **after chapter 17**; its first part, the clock hand, belongs here.

A caption for it (Opinion on wording; facts as marked; it is meant to replace the page's caption, Data note 15.5):

> **Film 14.** *One kick, one map, one book*, 6:22. **Part 1, flat:** a clock hand sweeps from 0.3 s to 958 s over the
> window map (its 8 294 400 strikes cover $|p_1| \le 14.4$, $|p_2| \le 8.1$ kg·m²/s, the middle of the sheet; $p_1$ across,
> $p_2$ up) and lights each strike when its twins part; fast chaos appears first, the fringes last. **Part 2, in three
> dimensions:** the strobe of chapter 4 and the book of chapter 16. The book's three axes are the lower rod's angle
> $\theta_2$ at the flash (across, in rad), its momentum $p_2$ (in kg·m²/s) and the energy $E$ (**up**, in J); the map of
> strikes stands in it as the wall $\theta_2 = 0$. Height is energy; colour is the parting time alone and does not depend
> on height. The colours are those of {15:scale}: **yellow earliest, through orange and red, to dark red latest; black
> not parted**, on the log time. Every number on screen was checked against the stored arrays (147 checks on this
> repainted film, all passed).

(Fact for the axes and the checks: Data note 15.5.)

## 15.7 Checks

*Units and range.* $\ln(t/1\ \mathrm s)$ is a pure number; (15.5) and (15.6) give $\mathrm{pos} \in (0, 1]$: in (15.5) because
$0 \le 0.7\mathrm{crowd} + 0.3\mathrm{even} \le 1$, so $0.06 \le \mathrm{pos} \le 1$; in (15.6) because $\mathrm{pos}(2000\ \mathrm s) = 0.06 > 0$
and the denominator is at least 1. The bar's shares of Data note 15.4 add up to 93.97 % from 0.3 s to 2000 s, which is
$1 - 0.06$ to rounding. ✓

*Monotone.* $\mathrm{crowd}$ and $\mathrm{even}$ both rise with $\ln t$, so (15.5) falls; (15.6) falls because $\log_{10}$ rises. A later parting is
always darker. At $t = 2000$ s both formulas give $\mathrm{pos}(2000\ \mathrm s)$: no step in colour.

*Counting.* (15.2) at 958 s: $0.4213 \times 8\,294\,400 = 3\,494\,431$ strikes parted on the window map (Inference,
arithmetic; the stored count is not quoted on the page).

## Key result

> The window map times 8 294 400 strikes for 958 s. 4.68 % part within 3 s, 31.04 % within 10 s, 41.10 % within 95.8 s,
> 42.13 % within 958 s; the median parting time is 5.76 s (15.3). Late partings crowd the borders of the calm regions:
> next to a parted strike a strike is about two hundred times as likely to part between 95.8 s and 958 s as far from one.
> Black means "not within this watch". The colour of a parted strike is its log time, placed on one bar by (15.5) and
> (15.6): **yellow earliest, through orange and red, to dark red latest; black not parted.**

## Problems

1. Use the table of §15.3 to find what share of the window parts between 10 s and 95.8 s, and how many strikes that is.
   (Answer: 10.06 %, about 834 000 strikes.)
2. With (15.6) and $\mathrm{pos}(2000\ \mathrm s) = 0.06$, find the time at which $\mathrm{pos} = 0.015$. Explain why no finite time gives
   $\mathrm{pos} = 0$. (Answer: $1 + \log_{10}(t/2000) = 4$, $t = 2\times10^6$ s, about 23 days.)
3. A map is watched 31.9 s and shows a black stripe 2 pixels wide. Watched 95.8 s, the stripe is gone. Is the stripe a
   border of the motion? What watch would you need before you call a stripe a border? (Answer in §15.4.)
4. Two strikes part at 2 s and 20 s; two others at 200 s and 2000 s. On a scale even in $t$, which pair is further
   apart in colour? On $\mathrm{even}$ alone? (Answer: even in $t$, the second pair, by a factor 100; on $\mathrm{even}$, both pairs are one
   decade apart and get the same step.)

---

## Data and checks

**15.1 The share table.** Page sec. 42 and Figure 42.1. The four shares were counted from the stored arrays
`eye_t_3000.npy` and the merged full tails, R2 indexes `kaggle-v4.json`, `kaggle-t1.json`, `kaggle-f-eye1.json`,
`kaggle-f-eye2.json` in `notes/fig13/runs/r2/`, recounted in `notes/fig13/collection/films/audit/AUDIT.md`; the figure is
drawn by `tools/fig13/organiser/part5_figures.py`. 0.075 % of 4 361 866: `notes/fig13/collection/films/state.md`
(7 December, 19:30). The runs: v4 (every strike to 95.8 s), t1 (the near group to 958 s), f-eye1 and f-eye2 (the far
group, 4 361 866 strikes, to 958 s); all run on Kaggle with two T4 graphics cards, in 64-bit arithmetic, each run checked against the
processor on its own sample (page sec. 42). The near-group size 523 536 is derived above, not quoted by the page.
The map's frame: `tools/fig13/kaggle_fractal_deep.py` line 50 (`eye4k`, centre (0, 0), width 28.8 kg m²/s at 3840 × 2160,
so height 16.2; line 36: "centre and width in kg m^2/s"), lines 92, 96, 104 (the follow-on jobs, same frame);
`notes/fig13/fractal-time/deep/wall-relation.json`, key `eye` (p₁ from −14.4 to 14.4, p₂ from −8.1 to 8.1). An earlier
text of this chapter gave the whole window, |p₁| ≤ 35.56, |p₂| ≤ 20; that is the figure's window, not this map's frame.

**15.2 The short watch.** Run A1 (31.9 s, step 1/2400 s) and its derived set ft1 (box dimension 1.68–1.71 of the zooms);
run v3 (Kaggle `fig-13-fractal-time` v3, 3 December 2026, `F_E5_zoom4long`): A1's zoom 4, centre
(5.404650052, 2.027496781) kg m²/s, width 1/64, 3840 × 2160, step 1/1200 s, watch 300 t₀ = 95.83 s. Not parted at 95.83 s:
0.010 % (A1 at 31.94 s: 14.8 %); of A1's not-parted pixels, 99.77 % have all four new strikes parted within 95.83 s.
Whole window, run v4: not parted 58.90 % at 95.83 s against A1's 61.19 % at 31.94 s. Sources: `notes/fig13/RUNS.md` rows ft1
and v3; `notes/fig13/fractal-time/deep/state.md`, sections "Run v3" and "Run v4" (lines 59–75).

**15.2a Calm twins.** The same-doughnut argument and its measurements are in chapter 17, Data note 17.5a. The 75.6 J calm
strike (seventeenfold in 958 s, log-log slope about 0.35): chapter 5, Data note 3.

**15.3 Figure 42.1, caption in physics terms** (proposed): "Share $\Sigma(t)$ of the window map's 8 294 400 strikes whose
twins have parted by the time $t$, against $t$ on a logarithmic axis, at the four watches 3 s, 10 s, 95.8 s and 958 s.
The curve has nearly stopped rising after 10 s." The storage sentence moves here.

**15.4 The colour scale.** Approved by Numa on 8 December 2026 (project decision, recorded in the project's memory). The
scale file is in R2, `data/fig13/scale-tests/2026-12-08/fig13-scale-v2.json`, index
`notes/fig13/runs/r2/fig13-scale-v2.json`; that index records the measured lightness at the six stops (16.51, 20.45, 44.07,
63.83, 72.61, 91.7), the position (called $s$ there) at 958 s, 2000 s, 20 000 s and 200 000 s (0.0961, 0.06, 0.03, 0.02), and the share of the bar per
range of $t$ (0.3–1 s: 4.87 %; 1–10 s: 53.41 %; 10–100 s: 22.16 %; 100–1000 s: 10.11 %; 1000–2000 s: 3.42 %;
2000–20 000 s: 3 %). The script named there, `tools/fig13/scale/fig13_scale_v2.py`, is not in the repository. The R2 file
itself (<https://phyeinusul.com/r2/data/fig13/scale-tests/2026-12-08/fig13-scale-v2.json>, read 12 December 2026) holds the
rule: `s = 0.06 + 0.94 (1 - 0.7 F - 0.3 G)` up to 2000 s, "linear in ln t between knots; t < 0.3 s: the first knot";
F = "share of parted kicks with parting time <= t"; G = "ln(t / 0.3 s) / ln(2000 s / 0.3 s), clamped 0..1"; tail
`0.06 / (1 + log10(t / 2000 s))`; 64 knots from (0.3 s, 0.99965) to (2000 s, 0.06); stops at 0, 0.2, 0.4, 0.6, 0.8, 1.0;
`built_from`: the wide view of the film *The eye, in time* (stored window map plus run eyetime1, strikes out to 600 J,
watched 2000 s; `wide_t.bin`, index `notes/fig13/runs/r2/eye-in-time-film.json`), 315 947 parted strikes, t* from
0.1875 s to 1999.97 s. Its note `why_reweighted`: version 1 put s(2000 s) at 0.047, so the part up to 2000 s was rescaled
into [0.06, 1]. The earlier text of this chapter wrote (15.5) without the 0.06 + 0.94 and said crowd was counted on the
disc map; both corrected from this file. Here crowd = F and even = G. Open point recorded in the index: the darkest parted
colour reaches only 1.49:1 contrast against black at 2000 s (1.5:1 was asked).

**15.5 Which pictures use which scale.** The scale of Data note 15.4 colours every parting-time picture and film of the
story: the pictures of page sec. 54 (Figures 54.2, 54.3) state it, and Film 14's map and book are painted on it (project
decision of 12 December 2026; the R2 path of the film as placed on the page is recorded by the page, not here). The film
data come from `tools/fig13/film_watch_data.py` and `tools/fig13/gift/book3d.html`; their numbers on screen are read from
the stored arrays (page sec. 43: 144 of 144 checks pass for the first render; the repainted film on scale v2 passes 147 of
147, index `notes/fig13/runs/r2/film-combined-v2.json`), and the colour is a function of the stored $t^*$ alone. Axes:
page sec. 44 defines the book as $(\theta_2, p_2, E)$ and the wall as its plane $\theta_2 = 0$ with $p_2$ across and $E$ up.
Checked against the film itself (visuals check, 12 December 2026, frame at about 4:48 of the v2 film, scene 32 "The leaf"):
the screen says "height: energy E in joules, up = more energy" and "colour: parting time t*, the same scale as the map; not
the height"; the wall is labelled "θ₂ = 0, our map".

## Sources used

- No outside source is needed for this chapter's algebra. The parting time and the Lyapunov exponent are cited from
  chapter 5 ({5:tstar}, {5:lyapunov}), which carries their sources.
- Project data and code, as in the Data notes above (read in the repository, 12 December 2026).
