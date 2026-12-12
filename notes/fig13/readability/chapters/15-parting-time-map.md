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
Open: (1) the scale's two curves crowd and even (F and G of the approved notes) are described from the approved formula and the measured shares; the script that
      made them is not in the repository (Data note 15.4). (2) Film 14 is painted on the earlier colour scale, opposite
      to (15.4) (Data note 15.5); Numa decides whether its caption says so or the film is repainted. (3) Σ is merged into notation.md (seam repair).
```

# 15 The parting time as a map

## 15.1 The picture

Drop two leaves side by side into a mountain stream. In a calm pool they drift together for minutes and only slowly draw
apart. Over the rapids they are a metre apart within seconds. Now do it a million times, from a million starting places,
and write on each starting place how long its two leaves stayed together. The result is a map of the stream drawn in time:
dark where the water is calm, bright where it is wild, and, wherever a pool meets a rapid, a fringe of places where the
leaves held together for a long while and then let go.

Chapter 5 built the pair of leaves for the pendulum, the twins, and the stopwatch that times them, the parting time $t^*$
{5:tstar}. Chapter 6 painted the sheet of strikes by a yes or a no: parted within 6.67 s, or not. This chapter keeps the
whole stopwatch reading. Every strike of the window gets its own time, and the sheet becomes a map of times.

## 15.2 The model

Everything here is already defined; this section only collects it.

- A **strike** gives the hanging pendulum the momenta $\mathbf p = (p_1, p_2)$ (chapter 1, (1.16)); its energy is
  $E = K(\mathbf p)$, (1.17), because the height energy is zero hanging.
- Its **twin** is the same strike with the upper rod started $10^{-4}$ rad further round. The gap $d(t)$ between the two
  states is {5:gap}, and the **parting time** is the first time the gap reaches 0.1, {5:tstar}:

$$ t^*(\mathbf p) = \min\{\,t : d(t) \ge 0.1\,\}. \tag{15.1} $$

- A strike is followed for a fixed time, the **watch** $t_w$. If $d$ has not reached 0.1 by $t_w$, the strike is **not
  parted within the watch**. It has no $t^*$ on this map; it may part later.
- The **window map** is $t^*$ over $3840 \times 2160 = 8\,294\,400$ strikes evenly spaced over the window
  $|p_1| \le 35.56$, $|p_2| \le 20\ \mathrm{kg\,m^2/s}$, watched for $t_w = 958$ s (`notation.md` §7). The steps of the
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
never. Chapter 17 shows that the twins of a calm strike drift apart in proportion to time, not exponentially, so a calm
strike would part eventually, in hours; black on a calm island means "parting slowly", not "parting late" (Fact: page
sec. 41, measured growth seventeenfold in 958 s on one calm strike; Inference: hours, not measured). Every map in this
part states its watch.

## 15.4 A short watch can fake a structure

A long exposure shows stars a short one misses; a short one can also invent shapes that are not there.

The first parting-time map of this window (Data note 15.2) watched every strike for only 31.9 s. Its black, not-parted
region was cut by fine stripes, and their fractal dimension was measured as 1.68 to 1.71, the mark of a fractal border
(Fact: page sec. 42; how such a dimension is measured is chapter 19). The same window was then watched for 95.8 s, and
99.77 % of the first map's black had parted (Fact: page sec. 42). The stripes were strikes whose twins had not yet had time
to part. The "dimension" measured where the 31.9 s line happened to fall, not a border of the motion.

The rule this teaches (Inference): a border on a map of parting times is a property of the pendulum only where lengthening
the watch no longer moves it. Chapter 19 measures a border that way.

## 15.5 The colour scale ★

This section is the only place where the colours of the parting-time pictures are defined. Every other chapter, appendix
B and every station cite it as {15:scale}.

**What it must do.** The parting times on the maps run from a fifth of a second to an hour: the first pair on the disc map
parts at 0.19 s, the last at 3900 s (Fact: page sec. 54). That is more than four powers of ten. On a scale even in $t$,
everything before 100 s, which is 95 % of all partings (Fact: page sec. 54), would get the same colour. So the scale is even
in the **log time**, written $\ln t$ for short,

$$ \ln\big(t / 1\ \mathrm s\big), \tag{15.4} $$

on which equal *ratios* of time get equal steps: 1 s to 10 s is as long as 100 s to 1000 s.

**The position on the colour bar.** Each parted strike gets a number $\mathrm{pos}$ between 0 and 1, its place on the bar, and $\mathrm{pos}$
decides the colour. For $t^* \le 2000$ s

$$ \mathrm{pos} = 1 - \big[\,0.7\,\mathrm{crowd}(\ln t^*) + 0.3\,\mathrm{even}(\ln t^*)\,\big]. \tag{15.5} % anchor 15:scale $$

Both $\mathrm{crowd}$ and $\mathrm{even}$ rise from 0 to 1 as $\ln t$ runs over the range of the scale, so $\mathrm{pos}$ falls from 1 (earliest) to near 0
(latest).

- $\mathrm{even}$ is even in $\ln t$: equal ratios of time, equal steps of colour.
- $\mathrm{crowd}$ follows the partings themselves: it rises steeply where many strikes part and slowly where few do, so that the colour
  changes fastest where the picture holds the most points. It was measured once on the stored disc map up to 2000 s and
  then **frozen**: it is the same function on every picture, whatever map or watch the picture shows.

(Description of $\mathrm{crowd}$ and $\mathrm{even}$: Inference. The formula (15.5) and "F frozen from the stored eye to 2000 s" (the approved notes call $\mathrm{crowd}$ F and $\mathrm{even}$ G) are the approved
definition, project decision of 8 December 2026; the shares of the bar measured on it (Data note 15.4) are what such a $\mathrm{crowd}$
and $\mathrm{even}$ give: 53 % of the bar for partings between 1 s and 10 s, where most strikes part, against 10 % for 100 s to
1000 s. The script that built $\mathrm{crowd}$ and $\mathrm{even}$ is not in the repository; Data note 15.4.)

The weights say how the bar is shared: seven tenths of it follows where the partings are, three tenths keeps every decade
of time visible, even a decade in which almost nothing parts.

**After 2000 s.** A strike can part after 2000 s on a longer watch. Its colour must stay darker than every earlier one and
must never become black, because black is reserved for "not parted". The tail

$$ \mathrm{pos}(t) = \frac{\mathrm{pos}(2000\ \mathrm s)}{1 + \log_{10}(t/2000\ \mathrm s)}, \qquad t > 2000\ \mathrm s, \tag{15.6} $$

does both. At $t = 2000$ s the denominator is 1, so the tail joins (15.5) without a jump. Each further factor of ten in
time adds 1 to the denominator, so $\mathrm{pos}$ keeps falling, by less and less, and is never zero for any finite $t$. Check with the
stored values (Fact: Data note 15.4): $\mathrm{pos}(2000\ \mathrm s) = 0.06$, so (15.6) gives
$\mathrm{pos}(20\,000\ \mathrm s) = 0.06/2 = 0.03$ and $\mathrm{pos}(200\,000\ \mathrm s) = 0.06/3 = 0.02$, the two stored values. At 958 s the
stored value is $\mathrm{pos} = 0.0961$.

**The colours.** The position $\mathrm{pos}$ is turned into a colour along one ramp of reds, from dark to bright:

| | not parted | latest partings | | | | | earliest partings |
|---|---|---|---|---|---|---|---|
| colour | black | `#5a000c` | `#6a0010` | `#d01020` | `#ff6b5e` | `#ff9a2e` | `#ffe94a` |
| reads as | black | very dark red | dark red | red | light red | orange | yellow |

Black means "not parted within the watch". A parted strike runs from dark red ($\mathrm{pos}$ near 0, the latest partings) through
red and orange to yellow ($\mathrm{pos}$ near 1, the earliest). **Yellow is first, dark red is last, black has not parted.** The
lightness rises strictly along the ramp, from 16.5 at the dark end to 91.7 at the yellow end (CIELAB lightness, on a scale of 0 to 100) (Fact: Data note
15.4), so the order of times is also the order from dark to light, and it survives a grey print.

Why this direction (Opinion): the eye is drawn to light colours first, and the first partings are the strongest chaos;
the late fringes, the subject of chapter 19, sit darkly at the borders of the black calm, which is where they are.

**Correction.** The page's section 40 describes the opposite direction ("dark red for a pair that parts in a third of a
second … to a pale yellow for one that holds together for 958 s"). That was an earlier scale, used for the pictures and
films of 5 to 7 December; the scale above replaced it on 8 December (Data note 15.5). Every new picture uses (15.5)–(15.6).

## 15.6 Film: one kick, one map, one book

Film 14, *One kick, one map, one book* (6:22, 41 scenes; the page's figure "Film 14"), shows this chapter's map grown by a
clock hand, then uses the next two chapters' ideas: a strobe light makes a section, and the map stands up as a wall inside
a book of sections. It is best watched **after chapter 17**; its first part, the clock hand, belongs here.

A caption for it, to replace the page's (Opinion on wording; facts as marked):

> **Film 14.** *One kick, one map, one book*, 6:22. **Part 1, flat:** a clock hand sweeps from 0.3 s to 958 s over the
> window map and lights each strike when its twins part; fast chaos appears first, the fringes last. **Part 2, in three
> dimensions:** the strobe of chapter 4 and the book of chapter 16. The book's three axes are the lower rod's angle
> $\theta_2$ at the flash (across, in rad), its momentum $p_2$ (in kg·m²/s) and the energy $E$ (**up**, in J); the map of
> strikes stands in it as the wall $\theta_2 = 0$. Height is energy; colour is the parting time alone and does not depend
> on height. The colours of this film are the earlier scale, **dark red earliest, pale gold latest**, the reverse of
> {15:scale} (Data note 15.5). Every number on screen is read from the stored arrays; 144 of 144 checks pass.

(Fact for the axes: page sec. 44 defines the book as $(\theta_2, p_2, E)$ and the wall as its plane $\theta_2 = 0$ with
$p_2$ across and $E$ up; page sec. 43 for the checks. Whether the film draws $E$ upwards with exactly these units: from the
page text, not checked against the film here; Open.)

## 15.7 Checks

*Units and range.* $\ln(t/1\ \mathrm s)$ is a pure number; (15.5) and (15.6) give $\mathrm{pos} \in (0, 1]$: in (15.5) because
$0 \le 0.7\mathrm{crowd} + 0.3\mathrm{even} \le 1$; in (15.6) because $\mathrm{pos}(2000\ \mathrm s) > 0$ and the denominator is at least 1.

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
group, 4 361 866 strikes, to 958 s); all on two Kaggle T4 cards in 64-bit arithmetic, each run checked against the
processor on its own sample (page sec. 42). The near-group size 523 536 is derived above, not quoted by the page.

**15.2 The short watch.** Run A1 (31.9 s) and run v3 (95.8 s, same window); `notes/fig13/RUNS.md`, rows ft1 and v3.

**15.3 Figure 42.1, caption in physics terms** (proposed): "Share $\Sigma(t)$ of the window map's 8 294 400 strikes whose
twins have parted by the time $t$, against $t$ on a logarithmic axis, at the four watches 3 s, 10 s, 95.8 s and 958 s.
The curve has nearly stopped rising after 10 s." The storage sentence moves here.

**15.4 The colour scale.** Approved by Numa on 8 December 2026 (project decision, recorded in the project's memory). The
scale file is in R2, `data/fig13/scale-tests/2026-12-08/fig13-scale-v2.json`, index
`notes/fig13/runs/r2/fig13-scale-v2.json`; that index records the measured lightness at the six stops (16.51, 20.45, 44.07,
63.83, 72.61, 91.7), the position (called $s$ there) at 958 s, 2000 s, 20 000 s and 200 000 s (0.0961, 0.06, 0.03, 0.02), and the share of the bar per
range of $t$ (0.3–1 s: 4.87 %; 1–10 s: 53.41 %; 10–100 s: 22.16 %; 100–1000 s: 10.11 %; 1000–2000 s: 3.42 %;
2000–20 000 s: 3 %). The script named there, `tools/fig13/scale/fig13_scale_v2.py`, is not in the repository, and the
positions of the six colour stops along the bar are not in the index; both live in the R2 file (not read here). Open point
recorded in the index: the darkest parted colour reaches only 1.49:1 contrast against black at 2000 s (1.5:1 was asked).

**15.5 Which pictures use which scale.** `tools/fig13/watch_scale.py` lines 1–2 define the earlier scale, "dark red
(0.3 s) → … → pale gold (958 s)"; the film data of film 14's map and book are coloured with it
(`tools/fig13/film_watch_data.py` line 5 and line 59, `tools/fig13/gift/book3d.html` line 8: "colours on the fixed scale
of tools/fig13/watch_scale.py"). That film 14 itself was rendered from these data is Inference from the film's caption
(page sec. 43: "Every number on screen is read from the stored arrays") and `notes/fig13/runs/r2/film-combined.json`; not
checked frame by frame. The pictures of page sec. 54 (Figures 54.2, 54.3) state the new scale.

## Sources used

- No outside source is needed for this chapter's algebra. The parting time and the Lyapunov exponent are cited from
  chapter 5 ({5:tstar}, {5:lyapunov}), which carries their sources.
- Project data and code, as in the Data notes above (read in the repository, 12 December 2026).
