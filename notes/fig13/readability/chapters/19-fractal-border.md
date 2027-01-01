```
Chapter 19 · Into a border: a fractal that looks straight · Part 6
Draws on: page section 51 (the uncertainty exponent, the two windows, the controls, the Cantor picture), problem 7 of section 55
Fixes: audit 1.1 (α → γ; φ → χ); audit 1.6 (run names z3, z4 → "the coarse window", "the fine window"; file paths to the
       Data note); "the tree's calm island" located (E 25 to 36 J, χ 88.5° to 97.5°, its right edge); the one-line
       argument for γ = 1 − D_cut added (19.3); audit 1.9 (the uncertainty exponent now has an open source)
Provides anchors: 19:uncertainty (19.1), (19.2)
Notation added: υ, the aim error: the size of a shift of a strike on the map grid, in grid steps (see Open)
Open: notation.md writes the uncertainty exponent as f ∝ d₀^γ, and parts.md (part 6, "Must add") asks for f(d₀) ∝ d₀^γ
      "with d₀ the twins' start". But d₀ is the twins' fixed starting gap, 10⁻⁴, the same for every verdict; the exponent of
      page section 51 is measured by shifting the *strike* on the map grid by 0.1 to 30 grid steps (the page's k). These are
      different quantities, so writing d₀ would make the claim false. This draft uses the free letter υ from notation.md's
      list for the shift. γ itself is as notation.md has it. Reported as a fault in the shared ground; resolved in the seam
      repair (12 Dec): notation.md and parts.md now write f(υ) ∝ υ^γ. Still open: the island's extent beyond the coarse
      window (not mapped); the letter υ beside the glow value v (reader P6 item 35, a shared-notation question for the lead).
Cold read (12 Dec): Problem 19.3 corrected (f ≈ 4rυ/L², the two crescents, not 2πrυ/L²); the stripe control corrected (0.71 is
      six smooth stripes plus 0.5 % noise, not the sixty) and explained by its local slopes; the two exponents read as one
      dimension with their difference as error; the island located only as far as known (no meta-Inference); γ = 0.45 in
      Problem 19.1 marked as a rounded value; check names and page talk moved to the Data notes.
```

# 19 Into a border: a fractal that looks straight ★

## 19.1 The picture

A coastline measured with a 100 km ruler is shorter than the same coastline measured with a 1 km ruler, because the small
ruler follows bays the big one stepped across. How fast the length grows as the ruler shrinks is the coastline's
**dimension**: a ruler-independent number between 1 (a smooth line) and 2 (a line so crinkled it fills the plane).

There is a second way to feel the same thing, closer to an experiment. Throw darts at a map where a border separates two
countries, and suppose your hand wobbles by a distance $\upsilon$. Darts aimed far from the border land in the right country
whatever the wobble. Only darts aimed within $\upsilon$ of the border can land on the wrong side. Steady your hand to
$\upsilon/2$: for a smooth border the wrong landings halve. For a crinkled border they fall by less, because the border
reaches into more of the map than its straight length suggests. How much less is the subject of this chapter.

For the double pendulum the two countries are the strikes that part and the strikes that do not (the parting test, {5:gap}),
and the wobble is how precisely we can set a strike. Our aim is to find out how much a steadier hand actually buys. In
pictures, without the mathematics: film 15, part 3, "A map of every kick", from 2:17.

## 19.2 Where the border was examined

In the tree of chapter 18 {18:tree}, at a few tens of joules, chaos is widespread: around 22.5 J 96 % of a ring parts. Inside
this chaotic crown lies a **calm island**, a patch of strikes near the pure fold ($\chi \approx 90°$) that do not part. Its
full extent was not mapped. The grids below were laid across its right-hand edge, the side of larger $\chi$ when $\chi$ runs
across as in the tree: the calm side lies towards smaller $\chi$, and in the coarse window 57 % of the strikes part within
958 s (Fact, note 19.1). Two grids of strikes were laid across that edge:

- **The coarse window**: $E = 25$ to 36 J and $\chi = 88.5°$ to $97.5°$, 1100 × 1800 strikes, so one strike every 0.01 J and
  every 0.005°.
- **The fine window**: ten times finer, inside the coarse window's most mixed block, $E = 32.155$ to 33.254 J and
  $\chi = 94.3525°$ to $95.252°$.

Every strike not yet parted was followed to $t_w = 958$ s. The fine window spans 110 × 180 points of the coarse grid, so the
two grids share 110 × 180 = 19 800 strikes; on every one of them the two runs give the same verdict (Fact,
note 19.1). Where the coarse window looked like noise, the fine one resolves it into **straight stripes of many widths**.

This chapter measures that border; it does not map the island beyond the coarse window.

## 19.3 The uncertainty exponent

**Model.** Lay the verdicts on a grid in a plane (here $E$ and $\chi$). Shift every strike by $\upsilon$ grid steps in one
direction, and let $f(\upsilon)$ be the share of strikes whose verdict changes. This is the dart experiment with a wobble
$\upsilon$. It needs no picture of the border, only verdicts on a grid.

**Algebra.**

*Step 1.* A strike's verdict can change under a shift $\upsilon$ only if the border passes within $\upsilon$ of it. So $f(\upsilon)$ is,
up to a factor of order one, the area within $\upsilon$ of the border divided by the area of the window.

*Step 2.* Cover the border with square boxes of side $\upsilon$. Let $N(\upsilon)$ be how many are needed. The **box
dimension** $D$ of the border is defined by

$$ N(\upsilon) \propto \upsilon^{-D}\qquad(\upsilon \to 0). $$

A smooth line needs its length divided by $\upsilon$ boxes, so $D = 1$; a region needs its area divided by
$\upsilon^2$, so $D = 2$.

*Step 3.* The boxes of Step 2 cover the strip of width about $\upsilon$ around the border, and each has area $\upsilon^2$. So

$$ f(\upsilon) \approx \frac{N(\upsilon)\,\upsilon^2}{\text{area}} \propto \upsilon^{-D}\upsilon^2 = \upsilon^{2-D} \equiv \upsilon^{\gamma},
\qquad D = 2 - \gamma . \tag{19.1} % anchor 19:uncertainty $$

$\gamma$ is the **uncertainty exponent**. A smooth border has $\gamma = 1$: the wrong verdicts are proportional
to the wobble. A rough border has $\gamma < 1$.

**Meaning.** Halve the wobble: by (19.1) $f(\upsilon/2)/f(\upsilon) = 2^{-\gamma}$, so the better aim removes only
$1 - 2^{-\gamma}$ of the wrong verdicts. For $\gamma = 1$ that is half; for $\gamma = 0.47$ it is $1 - 2^{-0.47} = 0.28$. The
other way round: to halve $f$ the wobble must shrink by $2^{1/\gamma}$, a factor 2 for a smooth border and $2^{1/0.47} = 4.4$
here. A rough border is a border where precision buys little.

**Source.** This is the final-state sensitivity of Grebogi, McDonald, Ott and Yorke (Phys. Lett. A 99, 415, 1983; not read
here, known through the next source). Daza and co-workers state it in exactly this form: the uncertainty exponent is the
dimension of the space minus the box dimension of the border, their eq. (1), $\alpha = D - d$ in their letters; and with the
boxes of side $\varepsilon$ on the border counted as $N_k = n_k\varepsilon^{-D_k}$ against all $N = \tilde n\varepsilon^{-D}$, the
share of boxes on the border is $N_k/N \propto \varepsilon^{\alpha_k}$, their eq. (9) [Daza, Wagemakers, Georgeot,
Guéry-Odelin, Sanjuán, "Basin entropy", arXiv:1605.02342, §1 eq. (1) and §2 eqs. (5), (6), (9)]. Their letters $D$, $d$,
$\alpha$, $\varepsilon$ are, in this text, 2, $D$, $\gamma$ and $\upsilon$. Their systems have basins of attraction or escape
basins; here the two "basins" are *parted by $t_w$* and *not parted by $t_w$*. Daza and co-workers apply the same counting to
the escape basins of a Hamiltonian system (Hénon and Heiles, their §3), so friction is not needed for it (Fact, same source).

## 19.4 The measurement

The share $f$ was counted on both windows for shifts along $\chi$ and along $E$ (Fact, note 19.1).

- **Along $\chi$**: $f(\upsilon) \propto \upsilon^{0.47}$ from 0.1 to 30 coarse grid steps, a range of 300, that is
  $\log_{10}300 = 2.5$ decades. Below one coarse step only the fine window can supply the counts (Inference from the grid steps).
- **Along $E$**: $f \propto \upsilon^{0.40}$, until $f$ saturates (at large shifts nearly every strike near the border has
  changed).

By (19.1),

$$ D = 2 - \gamma \approx 1.55 \pm 0.05 . \tag{19.2} $$

The two directions give $2 - 0.47 = 1.53$ and $2 - 0.40 = 1.60$. A box dimension does not depend on the direction of the
shift: for straight stripes, a shift that is not along them moves each strike across the stripes by a fixed fraction of
$\upsilon$, which changes the factor in front of $f$ but not the power. So the two values measure one $D$, and their difference, 0.07,
is a measure of the error of the measurement; $1.55 \pm 0.05$ spans both (Inference). A border of dimension 1.55 is far from a
smooth line.

## 19.5 A second count: cutting across the stripes

**The argument in one line.** If the border is a set of points $C$ on a line multiplied by a line (straight stripes), then the
share of strikes within $\upsilon$ of the border is the share of a single cut within $\upsilon$ of a point of $C$, which is
$N_C(\upsilon)\,\upsilon \propto \upsilon^{-D_{\text{cut}}}\,\upsilon$:

$$ \gamma = 1 - D_{\text{cut}} ,\qquad D = 2 - \gamma = 1 + D_{\text{cut}} . \tag{19.3} $$

Written out: along one straight cut across the stripes, the verdict switches at the points of $C$, whose box dimension is
$D_{\text{cut}}$ (Step 2 of §19.3 on a line: $N_C(\upsilon) \propto \upsilon^{-D_{\text{cut}}}$). A point of the cut is
within $\upsilon$ of a switch if it lies in one of the $N_C(\upsilon)$ intervals of length about $\upsilon$ around them, a share
$\propto N_C(\upsilon)\upsilon = \upsilon^{1 - D_{\text{cut}}}$ of the cut. Every parallel cut meets the same $C$, because the
stripes are straight, so the share over the whole window is the same. Compare with (19.1). (Note 19.4 tries this on the
Cantor set of §19.7.)

**Measured** (Fact, note 19.2). Against the grid step, $D_{\text{cut}} = 0.57$ along $E$ and $0.52$ along $\chi$, against
$1 - \gamma = 0.60$ and $0.53$ from §19.4. Two counts that share no step agree to 0.03. A first estimator of
$D_{\text{cut}}$ had disagreed; tried on a set with a known answer, the Cantor set of §19.7, it gave 0.615 for the true 0.631,
so it was biased, and the corrected estimator is the one quoted.

## 19.6 The controls

A power law fitted over a whole range proves little, because many curves look straight enough on logarithmic axes. Three
controls were run (Fact, notes 19.1 and 19.3).

- **No fractal at all.** Maps with smooth borders, made up with a known answer and measured the same way, can fake a small
  exponent. Sixty smooth stripes of random widths give a fitted $\gamma = 0.34$, where a smooth border should give 1. The
  reason shows in the **local slope** $d\ln f/d\ln\upsilon$: it is about 1 at small shifts, as it must be, and then drops,
  because once the shift is as large as the narrower stripes and gaps, $f$ stops growing (a strike shifted across a whole
  stripe is wrong no more often than one shifted halfway). One straight line fitted across that bend returns a number
  between, which is no dimension. Six smooth stripes with 0.5 % of the verdicts flipped at random give 0.71. Here the flipped
  verdicts change under any shift, so they lay a floor under $f$ at small shifts; the local slope starts near 0.5 and rises
  towards 1 as the border's own share takes over, and again one fit returns a number between. Six smooth stripes alone give a
  local slope of 0.9 to 1 throughout. So a single fitted number is not enough. What separates a fractal from these controls is
  a local slope that stays flat over decades, and the pendulum's stays flat over the 2.5 decades of §19.4.
- **The watch length.** A verdict depends on how long one watches ($t_w$): a strike that has not parted by 31.9 s may part by
  958 s. The coarse window's local slope was measured at $t_w = 31.9$, 95.8, 319 and 958 s, and is the same within ±0.05.
  The exponent is a property of the border, not of the watch.
- **A claim that did not survive.** Earlier box counts of the window map's border {15:window} give a local slope that bends
  from 1.2 to 1.8 across the scales. A bending slope is no dimension, so none is claimed for that border.

## 19.7 A fractal that looks straight

The stripes of the fine window are straight. That does not contradict (19.2). Take a strip; cut out its middle third; cut
the middle third out of each of the two pieces left; and go on forever. The pieces are straight bands, but any line across
them meets a **Cantor set**. After $n$ cuts there are $2^n$ pieces of length $3^{-n}$, so $N(3^{-n}) = 2^n$ boxes of side
$3^{-n}$ cover the set, and by Step 2 of §19.3

$$ D_{\text{cut}} = \frac{\ln N}{\ln(1/\text{side})} = \frac{\ln 2^n}{\ln 3^n} = \frac{\ln 2}{\ln 3} = 0.631 $$

The strip's border has $D = 1.631$ and, by (19.3), $\gamma = 1 - 0.631 = 0.369$. The roughness lies in
how the stripes are spaced, not in their shape. The island's border is of this kind: a stack of straight stripes whose widths
repeat at every scale.

Why such borders should arise is a separate question. Inference: in a chaotic Hamiltonian system the strikes that take a
long time to part lie close to a set of motions that never part, and borders that are a Cantor set times a line are the
**locally disconnected** kind of fractal border that McDonald, Grebogi, Ott and Yorke classify (Physica D 17, 125, 1985;
abstract read only). This chapter does not show that mechanism for the pendulum.

> **Key result.** The share of strikes whose verdict flips under an aim error $\upsilon$ falls as $\upsilon^\gamma$, and the
> border's dimension is $D = 2 - \gamma$ (19.1). At the right edge of the calm island ($E$ 25 to 36 J, $\chi$ 88.5° to
> 97.5°), $\gamma \approx 0.47$ along $\chi$ and 0.40 along $E$, so $D \approx 1.55 \pm 0.05$ (19.2), confirmed by an
> independent cut count through $\gamma = 1 - D_{\text{cut}}$ (19.3). The border is made of straight stripes spaced like a
> Cantor set.

### Problems

**Problem 19.1.** (Page problem 7 of section 55.) A border has $\gamma = 0.45$ (a rounded value between the two measured,
0.40 and 0.47). What is its dimension? By how much must the aim improve to halve the share of wrong verdicts? *Answer:*
$D = 2 - 0.45 = 1.55$; $2^{1/0.45} = 4.67$ times finer. Halving the aim removes only $1 - 2^{-0.45} = 0.27$ of the wrong verdicts.

**Problem 19.2.** Remove the middle *half* of a strip instead of the middle third, and repeat. Find $D_{\text{cut}}$, $D$ and
$\gamma$. *Answer:* $2^n$ pieces of length $4^{-n}$, $D_{\text{cut}} = \ln2/\ln4 = 0.5$, $D = 1.5$, $\gamma = 0.5$.

**Problem 19.3.** A circle of radius $r$ in a square of side $L$ separates two verdicts. Show directly, without boxes, that
$f(\upsilon) \approx 4r\,\upsilon/L^2$ for small $\upsilon$, so $\gamma = 1$. *Hint:* the strikes whose verdict changes are those
inside the disc but outside its shifted copy, or the other way round: two thin crescents, each of area about $2r\upsilon$.
Why is the factor of order one in Step 1 of §19.3 (here $4r$ against the perimeter $2\pi r$) harmless for $\gamma$?

### Data and checks

19.1 The coarse window: run z3, `notes/fig13/runs/r2/z3-fractal-tests.json` (also the four watch lengths 31.9 to 958 s and
the stripe controls); run card in `tools/fig13/kaggle_fractal_deep.py` (version z3: "the right edge of the calm island of the
tree"); step 1/1200 s (`step_mult=2`). Parted share of the coarse window 49.5 % at 31.9 s and 56.9 % at 958 s, the controls'
local slopes (60 stripes: about 1 at small shifts, then dropping; 6 stripes + 0.5 % noise: rising from about 0.5; 6 smooth
stripes: 0.9 to 1): `notes/fig13/bigstructure/state.md`, 6 December entry; the controls are made by
`notes/fig13/bigstructure/fractal_tests.py` (`smooth_stripes`, `with_noise`, `SYN`: the noise control is six stripes, not
sixty). The fine window: run z4, `notes/fig13/runs/r2/kaggle-z4.json`. Exponents and the 19 800 shared strikes as on the
page, section 51; the page names the island and the window's place on it. The page's single value $D = 1.55 \pm 0.05$ is
kept; the reading of the 0.07 difference as error is this chapter's.

19.2 The cut dimension, the biased estimator and its Cantor test: `notes/fig13/runs/r2/kaggle-z4.json`;
`notes/fig13/collection/daughter/INDEX.md`, section 6.

19.3 The bending box counts of the window map's border: page section 42 and `notes/fig13/borders/border_from_stored.py`.

19.4 Algebra and arithmetic: `part6_checks.py` (output `part6_checks.out.txt`, 0 failures): `19.grid` (spacings, 19 800),
`19.D` ((19.1)), `19.Dmean` (1.53, 1.60), `19.cut` (1 − γ), `19.cutslope` ((19.3) on the Cantor set), `19.cantor` (0.631),
`19.pr7` (problem 19.1), `19.pr3` (problem 19.3: the two crescents, 2(πr² − lens) = 4rυ + O(υ³)).

### Sources used

- A. Daza, A. Wagemakers, B. Georgeot, D. Guéry-Odelin, M. A. F. Sanjuán, "Basin entropy: a new tool to analyze uncertainty
  in dynamical systems", Sci. Rep. 6, 31416 (2016), open at <https://arxiv.org/abs/1605.02342>: §1 eq. (1) (uncertainty
  exponent = dimension of the space − box dimension of the border; $\alpha = 1$ smooth, $\alpha < 1$ fractal) and §2
  eqs. (5), (6), (9) (box counts) (read in full).
- C. Grebogi, S. W. McDonald, E. Ott, J. A. Yorke, "Final state sensitivity: an obstruction to predictability", Phys. Lett.
  A 99, 415 (1983): the original definition; not read (no open copy found), cited through Daza et al. ref. 15.
- S. W. McDonald, C. Grebogi, E. Ott, J. A. Yorke, "Fractal basin boundaries", Physica D 17, 125 (1985): abstract read at
  <https://ireap.umd.edu/node/3586> (locally connected and locally disconnected fractal borders).
- "Uncertainty exponent", Wikipedia, <https://en.wikipedia.org/wiki/Uncertainty_exponent> ($f \sim \varepsilon^\gamma$,
  $D_0 = N - \gamma$) (read).
