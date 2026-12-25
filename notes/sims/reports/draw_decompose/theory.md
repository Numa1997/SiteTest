# Fig. 8, draw and decompose: theory notes from producing the data

Facts for the thread that writes the lecture note. All numbers are **computations** (no measurement), by
`tools/sims/draw_decompose.py` (25 December 2026). Lengths are the page's scale-free units.

## Model and assumptions
- A closed curve in the plane as one complex number z = x + iy of the loop parameter t = 2πs/L (s: arc length). t is a
  place on the loop, not a time; the speed slider changes nothing in the coefficients.
- Constant speed along the curve is a **choice**, not physics: another parametrisation of the same outline has other
  coefficients. An ellipse (a cos u, b sin u) is two circles, (a+b)/2 at k = +1 and (a−b)/2 at k = −1, only when sampled
  evenly in u. Sampled evenly in arc length, as the page samples, it needs more.
- Kinematics only: no force, mass or energy. "Energy" in Parseval is the mean square ⟨|z|²⟩ of the distance from the
  centre (for equal masses at the samples: moment of inertia / total mass).

## Where each term comes from, and the steps that need care
1. c_k = (1/N) Σ z_n e^(−2πikn/N): multiply z_n = Σ_j c_j e^(2πijn/N) by e^(−2πikn/N) and average; the sum over n of
   e^(2πi(j−k)n/N) is N if j ≡ k (mod N) and otherwise (1 − w^N)/(1 − w) = 0 with w = e^(2πi(j−k)/N).
2. Only j ≡ k (mod N) survives, so c_k on samples is c_k + c_(k+N) + c_(k−N) + … of the continuous curve (aliasing).
3. Parseval with a kept set S: e² = (1/N) Σ |z_n − z̃_n|² = Σ_(k∉S) |c_k|² = ⟨|z|²⟩ − Σ_(k∈S) |c_k|². The cross terms
   vanish only because the kept frequencies are distinct mod N. It holds at the samples, not between them.
4. e is a square root of the dropped share: 94.3 % kept (heart, K = 1) is still a 23.9 % error.
5. Largest radii first is optimal for least squares at the samples. **With equal radii the choice is not unique.**
6. c_0 is missing because the sample mean is subtracted. The mean is not exactly the centre of the wire: the first and
   last sample are the same point (spacing L/(N−1)), so it counts twice.

## Limiting cases
- K = 120 does not give zero: what is left is exactly the energy at |k| > 60. Heart: e_120 = 4.91e-4 = that remainder.
- Corner (velocity jumps): |c_k| ~ 1/k². Jump (open stroke, closed by the series): |c_k| ~ 1/|k|, and Gibbs ringing.
- Square by symmetry z(t + π/2) = i z(t): only k = 1 − 4m, apart from the small circles left by the doubled point.

## Ties (found while producing the data)
Figure eight, square and open wave have pairs or groups of exactly equal radius (first: eight k = ±1, both 0.39611;
wave k = ±1, both 0.27164). The page sorts by the computed |c_k|, so their order is set by the last bit of a rounded sum,
and an odd K in such a pair draws one of two different curves with the same error. A plain Python transcription put 18 of
720 ranks in another order than Chromium did, and curves then differed by up to 0.136. The model records the page's order.
The order on another browser engine was **not** checked.

## Verified numbers (reproduce: `python3 tools/sims/draw_decompose.py <dir>`, then read `<shape>.bin`)
| # | Number | Value | Where |
|---|---|---|---|
| 1 | Heart ⟨\|z\|²⟩ and length | 0.515045, 5.42763 | header `E`, `L` |
| 2 | Heart first circles k, radius | −1: 0.69692; 2: 0.09449; −3: 0.08798 | `k`, `amp` |
| 3 | Heart e_K at K = 1, 10, 24, 120 | 0.171291, 0.020570, 0.005406, 0.000491 | `err` |
| 4 | Square radii at k = 1, −3, 5 | 0.80308, 0.09031, 0.03171 (k²·r = 0.803, 0.813, 0.793) | `amp` |
| 5 | Square first twelve k | 1, −3, 5, −7, 9, −11, 13, −15, 17, 2, −2, −1 | `k` |
| 6 | Open wave overshoot at K = 24, 50, 120 | 0.0995, 0.1343, 0.1619 | `over` |
| 7 | Open wave relative error at K = 24, 120 | 20.5 %, 8.4 % | `err` / √`E` |
| 8 | Largest \|measured − Parseval error\|, all shapes and K | 7.8e-13 | `draw_decompose.json`, `checks` |
| 9 | Stored values against the page's code (720 shape-K rows) | largest difference 6.8e-12 | `node tools/sims/test_draw_decompose.cjs <dir>` |

## Against the present lecture note
- Section 5 says measured and Parseval errors agree within 3 parts in 10¹⁰ for every K of the heart. The model's own two
  values differ by up to 1.6 parts in 10⁹ (K = 119), a cancellation effect that depends on the order of rounding. The
  page's figure was not re-measured; say "to about one part in 10⁹".
- Box "Keep the largest circles": true, but for eight, square and wave the best set of K circles is not always unique.
  The note does not mention ties.
- Numbers 3 to 7 agree with the note's. Not checked: its aliasing comparison with 65 536 samples, its corner distances for
  the square at K = 10, its decay figures for the figure eight computed "from the shape itself", and its timings.

## What stays live
A hand-drawn curve: samples, transform, sorting and every K-dependent number. The note should not claim the page
computes nothing.
