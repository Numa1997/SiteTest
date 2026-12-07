# Long watches: what the not-yet-parted share N(T) should do, and how to read it

Task key `longwatch`, question Q1, experiment E1 of `../HANDOFF-FABLE.md`. Written 3 December 2026.
Code: `longwatch_cpu.py` in this folder. Every number below names the command that printed it.
Arrays and JSON results are in the scratch folder
`/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad/deep/longwatch/` (not in the repository).
Machine: 4 CPU cores shared with other work; the longest single command took 74 s.

Each statement is marked **(measured)**: computed here; **(derived)**: worked out here, steps given; **(source: name)**: taken
from a paper read in full; **(abstract only)**: not read in full.

Symbols. Kick (p1, p2) in kg m²/s. Twin offset d0. Gap d(t). Growth factor F(t) = d(t)/d0. t\*: first time d ≥ threshold.
N(T): share of kicks with t\* > T. One natural unit = √(l/g) = 0.319438 s, so 100, 300, 1000, 3000 units are 31.94, 95.83,
319.44, 958.31 s. "The map's twin" is the twin of A1, A2 and the CPU run: θ1 = d0 = 1e-4 rad, same momenta.

## 0. The answer in short

1. **The map's twin is a special twin.** The kick starts at θ1 = θ2 = 0, on the mirror plane of the pendulum's time-reversal
   symmetry. A twin moved in angle only stays on the same family of tori to first order. Its gap in regular motion does not
   grow in proportion to time. It stays bounded (F about 3 to 15), and only a term of second order grows:
   d(t) ≈ β d0 + c d0² t. (derived in section 2, measured in section 3)
2. **So the shear parting time of the map's twin goes as 1/d0², not 1/d0**: t_shear ≈ (threshold − β d0)/(c d0²).
   Measured c: median 1.18 per s per rad in the calm centre, 413 far out. For d0 = 1e-4 and threshold 0.1 this gives a median of
   8.4e6 s (2.6e7 units) in the centre and 2.4e4 s (75,000 units) far out; the earliest of 94 far kicks is 7,270 s (22,750 units).
   Integrating the 8 fastest far kicks to that time confirmed it: they part at 7,250 to 16,090 s, measured/predicted 0.997 to 1.027.
3. **A watch of 300, 1000 or 3000 units therefore shows no regular kick parting at threshold 0.1.** At threshold 0.01 the
   far corners begin to part by shear from about 2,100 units on (1 of 94 sample kicks before 3000 units; one regular pilot kick
   crossed 0.01 at 2,992 units). With offsets 1e-6 and 1e-8 the shear times are 1e4 and 1e8 times longer.
4. **A pilot E1 on the CPU** (1000 random kicks of the eye, 3000 units): N = 0.603 at 100 units, 0.575 at 300, 0.566 at 1000,
   0.566 at 3000 (each ± 0.016). Nothing parted between 1000 and 3000 units. Of the 566 kicks left, a twin at 1e-7 shows a
   flat, bounded gap for 561 and a slowly rising gap for 5. So the share that is regular at 3000 units is 0.547 to 0.561
   (± 0.016) of the eye. It does not shrink to nothing.
5. **The 100-unit record already pointed there.** A power law with a floor fitted to A1's eye on 30 to 100 units gives a floor
   of 0.5745. A1's N(100) = 0.6119 carried on with the pilot's survival gives 0.574 ± 0.006 at 1000 and at 3000 units. The
   exponential form gives 0.606 and is ruled out (5 standard errors).
6. **The three thresholds of A1 show exponential growth, not shear**: the median of t(0.1)/t(0.01) is 1.515 and of
   t(1)/t(0.1) is 1.315; exponential growth from the start gives 1.5 and 1.333, shear gives about 10 and 10. No pixel of
   3,105,667 has both ratios between 7 and 13.
7. **How the offset separates the two kinds** (all measured): chaotic t\* moves by an added ln(ratio)/λ (median 3.98 s when
   the offset goes from 1e-4 to 1e-6); shear t\* of a momentum twin is multiplied by the ratio (9.91 for a factor 10); shear
   t\* of the map's twin is multiplied by the ratio squared (10.3 for a factor √10).
8. **Two warnings for the other experiments.** (a) With the map's twin direction the mean MEGNO of a regular kick tends to
   0, not 2 (measured: median 0.004 and −0.0004; with a momentum twin 1.68 and 1.95). (b) Kernels that do not bring the angles
   back into (−π, π] gather a rounding gap of 1.2e-8 at 100 units and 2.4e-6 at 1000 units for far regular kicks (medians);
   that is as large as an offset of 1e-8 already at 100 units.

## 1. What is being asked

Q1 asks whether the share of kicks that "never part" falls to nothing when the watch grows. The handoff and `state.md` expected
this: regular motion parts too, because neighbouring tori shear, so with d0 = 1e-4 and threshold 0.1 a regular kick parts once
F = 1000, and the time for that scales as 1/d0. This note tests that picture on this pendulum, corrects it, reads the
literature on slow chaotic kicks, and proposes how E1 should be run and read.

## 2. Growth of the gap in regular motion (derivation)

### 2.1 Generic twin: the gap grows in proportion to time

**(derived)** Take a kick whose motion is regular: it lies on an invariant torus. Near it use action-angle variables
(φ1, φ2, I1, I2): the Hamiltonian depends on the actions only, H = H(I). Hamilton's equations are then

- dI/dt = −∂H/∂φ = 0, so I(t) = I(0);
- dφ/dt = ∂H/∂I = ω(I), so φ(t) = φ(0) + ω(I) t.

Take the kick at (φ0, I0) and a twin at (φ0 + δφ0, I0 + δI0). Subtract the two solutions:

- δI(t) = δI0, constant;
- δφ(t) = δφ0 + [ω(I0 + δI0) − ω(I0)] t. This is exact. To first order ω(I0 + δI0) − ω(I0) = M δI0 with the 2 × 2 matrix
  M = ∂ω/∂I = ∂²H/∂I². So δφ(t) = δφ0 + M δI0 t: the twin runs at a slightly different frequency and drifts ahead or behind
  at a constant rate. That drift is the shear between neighbouring tori.

The map measures the gap in (θ, p), not in (φ, I). Write the coordinates as functions z = Z(φ, I), periodic in φ. For a small
difference, δz(t) = Z_φ(φ(t)) δφ(t) + Z_I(φ(t)) δI0, with Z_φ = ∂Z/∂φ and Z_I = ∂Z/∂I. Insert δφ(t):

d(t) = | a(t) + b(t) t |, with a(t) = Z_φ δφ0 + Z_I δI0 and b(t) = Z_φ M δI0.

Z_φ and Z_I are evaluated on the torus, so a(t) and b(t) are bounded and oscillate (quasi-periodically). Their sizes are
proportional to d0. The upper envelope of the gap is therefore

d(t) ≤ d0 (β + κ t), κ = max over the torus of |Z_φ M δI0| / d0 (unit 1/s), β = max |a|/d0.

κ depends on the kick (through M and Z_φ) and on the direction of the offset (through δI0 = (∂I/∂z) δz0), not on its size.
Setting d = threshold gives the shear parting time of a generic twin:

t_shear = (threshold/d0 − β)/κ, proportional to 1/d0 when threshold/d0 is much larger than β.

Two limits of the formula. (i) The first-order form holds while δφ is small. Beyond that the exact statement remains: the phase
difference grows as [ω(I0 + δI0) − ω(I0)] t. For rods that only swing, the torus is bounded and the gap saturates at the
torus's diameter; a kick whose torus is smaller than the threshold can never part. For rods that turn over, the gap uses
unwrapped angles and keeps growing. (ii) Below 9.8 J no rod can turn over, and a kick's momenta swing between about +p and −p,
so the diameter is about 2|p|: only kicks with |p| below about 0.05 can never reach 0.1, and |p| below about 0.5 can never
reach 1. **(derived, not measured)**

### 2.2 The map's twin: the first-order shear is zero

**(derived)** The Hamiltonian of the task contains the angles only through cos(θ1 − θ2), cos θ1 and cos θ2. So it is even in
the angles: H(−θ, p) = H(θ, p). Call R the mirror map R(θ, p) = (−θ, p).

Step 1: R reverses time. Since H is even in θ, ∂H/∂p is even in θ and ∂H/∂θ is odd in θ. Let (θ(t), p(t)) be a solution and
set Θ(t) = −θ(−t), P(t) = p(−t). Then dΘ/dt = (dθ/dt)(−t) = ∂H/∂p(θ(−t), p(−t)) = ∂H/∂p(Θ, P), and
dP/dt = −(dp/dt)(−t) = ∂H/∂θ(θ(−t), p(−t)) = −∂H/∂θ(Θ, P). So (Θ, P) is again a solution: R maps motions to motions, run
backwards.

Step 2: every kick starts on the mirror plane. A kick is z0 = (0, 0, p1, p2), so R z0 = z0. Its motion run backwards is its own
mirror image, and the torus it fills is mapped onto itself by R.

Step 3: the actions are even in the angle offset. R maps the torus through a point z onto the torus through Rz. The two tori
have the same actions (the action integrals ∮ p·dθ change sign under R and the loops change direction, which cancels). So
I(Rz) = I(z) near a kick. Differentiate at z0 = R z0 for a pure angle offset (δθ, 0): R turns it into (−δθ, 0), so
dI·(δθ, 0) = dI·(−δθ, 0) = −dI·(δθ, 0), hence dI·(δθ, 0) = 0. An offset in angle alone does not change the actions to first
order. By the same symmetry I is even in the offset: δI0 = ½ (∂²I/∂θ1²) d0² + O(d0⁴).

Step 4: insert δI0 ∝ d0² into 2.1. The term b(t) t is now of order d0² t, and a(t) of order d0 stays bounded:

d(t) ≤ β d0 + c d0² t, c = ½ max |Z_φ M ∂²I/∂θ1²| (unit: gap per rad² per s, written "per s per rad" below).

In terms of the growth factor, F ≤ β + (c d0) t: the map's twin shears with an effective κ = c d0 that is itself
proportional to the offset. Its shear parting time is

t_shear = (threshold − β d0)/(c d0²), proportional to 1/d0² (and to the threshold) when β d0 is much smaller than the threshold.

A picture of the same thing. The twin is the same kick given to a pendulum whose upper rod is turned by d0. Hanging straight
is where both the potential energy and the kinetic energy at fixed momenta are stationary in the angles (dp/dt = −∂H/∂θ = 0
at θ = 0 for any momenta). So the twin has the same energy to first order, and the same holds for the second conserved
quantity of a regular motion. Its frequencies differ only by an amount proportional to d0², and it drifts out of step at a
rate proportional to d0².

The note `indicator.md` in this folder states the same symmetry independently; nothing here relies on it.

### 2.3 Chaotic motion, for comparison

**(derived)** If the gap grows as d(t) = a d0 e^(λt), then t\*(threshold) = ln(threshold/(a d0))/λ.

- Offset smaller by a factor r: t\* grows by the added amount ln(r)/λ.
- Threshold larger by 10: t\* grows by ln(10)/λ. With a = 1 and one rate from the start, t(0.1)/t(0.01) = ln(10³)/ln(10²) = 1.5
  and t(1)/t(0.1) = ln(10⁴)/ln(10³) = 1.333 for d0 = 1e-4, whatever λ is.
- Shear instead: a generic twin gives t(0.1)/t(0.01) = (1000 − β)/(100 − β), about 10.4 for β = 4; the map's twin gives
  (0.1 − β d0)/(0.01 − β d0), about 10.6 for β = 6.

So the three thresholds tell the two kinds apart without any other tool: ratios near 1.5 and 1.33 mean exponential growth,
ratios near 10 mean shear.

## 3. The CPU test on this pendulum

### 3.1 Kicks and method

**(measured, `sample`)** Seed 20261203.

- Calm centre: 200 kicks, uniform in the ellipse "kick energy below 9.8 J" (the ellipse reaches |p1| = 5.11, |p2| = 2.56).
  Energies 0.029 to 9.78 J. A1's eye stores 193 of them as never parting.
- Far out: 100 kicks, uniform in the eye rectangle with 12 ≤ |p| ≤ 14, kept only if A1's pixel says never (100 kept of 137
  drawn in the ring). Energies 47.8 to 566.9 J.
- Random eye: 2000 kicks uniform in the eye rectangle 28.8 × 16.2 (used in sections 4 and 6).

Integration: RK4, h = 0.05/120 s, float64, the equations of `cut.py`. Watch 1000 units (319.4 s). The largest gap in every
0.5 s is stored. The angles of the kick are brought back into (−π, π] after each step and the twin is moved by the same 2π;
both subtractions are exact in float64, so the gap is unchanged (section 3.6 says why this matters).

Three trajectories per kick (`triple th1 1e-7 D0 1000`): the kick, a twin at θ1 = 1e-7, a twin at θ1 = D0. Stored: the gap of
each twin, and the remainder r(t) = |(z_D0 − z) − (D0/1e-7)(z_1e-7 − z)|, the part of the big twin's gap that is not D0 times
the first-order response. Momentum twins (`growth p1 D0 1000`, `growth p2 1e-6 1000`) have two trajectories.

Envelopes: the largest value in windows of 16 s, fitted by a straight line against the window end-time, first two windows left
out (`kappa`).

### 3.2 Which sample kicks are regular

**(measured, `kappa` part A)** F of the twin at θ1 = 1e-7 over 1000 units splits into two groups with a wide gap between them.
Rule: regular if the largest F is below 30 and the envelope of the last 80 s is below 1.2 times that of the first 80 s; chaotic
if F reaches 1000.

| Group | Kicks | Regular | Chaotic | Unclear | Largest F of the regular ones, 5 / 50 / 95 % | Late/early envelope, 5 / 50 / 95 % |
|---|---|---|---|---|---|---|
| Centre | 200 | 171 | 26 | 3 | 3.4 / 4.1 / 8.4 | 0.997 / 1.000 / 1.023 |
| Far | 100 | 94 | 5 | 1 | 3.2 / 6.3 / 14.5 | 0.989 / 1.000 / 1.011 |

So the first-order response of the map's twin is bounded and flat on regular kicks. This is β of section 2.2.

**(measured, `kappa` part G)** Of the 193 centre kicks that A1 stores as never (watch 100 units), 171 are regular, 19 are
chaotic and 3 unclear. The 1e-7 twin of those 19 has grown 1000 times (what the map's twin needs to part) by 72 to 579 units:
1 before 100 units, 12 before 300, all 19 before 1000. Of the 100 far kicks, 94 are regular, 5 chaotic (grown 1000 times
by 92 to 200 units), 1 unclear. So about a tenth of the centre's "never" in A1 is slow chaos that a 1000-unit watch removes.

### 3.3 The growth laws

**(measured, `kappa` parts B, C, D; regular kicks only: 171 centre, 94 far)**

| Quantity | Centre, 5 / 50 / 95 % (min, max) | Far, 5 / 50 / 95 % (min, max) |
|---|---|---|
| κ of a p1 twin (offset 1e-6), 1/s | 0.040 / 0.56 / 2.5 (0.0018, 5.5) | 1.8 / 23.0 / 31.7 (0.23, 32.8) |
| κ of a p2 twin (offset 1e-6), 1/s | 0.090 / 1.14 / 5.5 | 2.0 / 61.6 / 70.4 |
| R² of the straight-line fit (p1) | 0.76 / 0.9995 / 1.0000 | 0.997 / 1.0000 / 1.0000 |
| κ(offset 1e-4)/κ(offset 1e-6) | 0.9933 / 0.9999 / 1.0012 | 0.9984 / 0.9989 / 1.0000 |
| κ(offset 1e-8)/κ(offset 1e-6) | 0.99997 / 1.00000 / 1.00006 | 0.9998 / 1.0000 / 1.0001 |
| slope of the θ1 twin's first-order envelope, divided by κ(p1) | −3.1e-3 / −1.0e-6 / 1.2e-3 | −5.2e-5 / −1.2e-7 / 7.2e-5 |
| c of the θ1 twin (remainder/d0² = a + c t, d0 = 1e-3), per s per rad | 0.32 / 1.18 / 3.3 (0.005, 15.2) | 5.4 / 413 / 634 (2.5, 1364) |
| R² of that fit | 0.67 / 0.9996 / 1.0000 | 0.998 / 1.0000 / 1.0000 |
| c(d0 = 1e-4)/c(d0 = 1e-3) | 0.991 / 0.999 / 1.015 | 0.985 / 1.000 / 1.007 |
| c(d0 = 3e-3)/c(d0 = 1e-3) | 0.997 / 1.000 / 1.007 | 0.996 / 0.997 / 1.001 |
| c(d0 = 1e-2)/c(d0 = 1e-3) | 0.994 / 1.000 / 1.055 | 0.67 / 0.77 / 1.00 |

Reading.

- A momentum twin grows in proportion to time, with a κ that does not depend on the offset (ratios 1.000). This is section 2.1.
- The map's twin has no such term: its first-order slope is zero within a millionth of κ (median). This is section 2.2.
- Its remainder grows as c d0² t with the same c for offsets from 1e-4 to 3e-3 (ratios 1.000 ± 0.01). This is the
  second-order law. At d0 = 1e-2 the far kicks leave that regime (the remainder reaches several radians within the watch).
- Far kicks have c about 350 times larger than centre kicks. c grows with the kick energy in the far sample (c = 2.5 at 76 J,
  about 320 at 206 J, about 600 at 480 J; the largest, 1364, is the kick (−13.61, 0.83) at 190 J).

**(measured, `kappa` part H)** What the map's own twin (1e-4) shows on regular kicks at 1000 units: F = 3.3 / 4.1 / 7.3
(5 / 50 / 95 %) in the centre, flat; 3.3 / 13.6 / 25.6 far out, rising in proportion to time (largest 44.8).

### 3.4 Predicted shear parting times

**(derived from the measured β and c; `kappa` part E)** Map's twin: t = (threshold − β d0)/(c d0²). Momentum twin (p1):
t = (threshold/d0 − b)/κ. Times in seconds; in brackets the number of sample kicks predicted to part within 300 / 1000 /
3000 units.

| Twin, offset, threshold | Centre (171 kicks): 5 % / median / 95 %, earliest | Far (94 kicks): 5 % / median / 95 %, earliest |
|---|---|---|
| θ1, 1e-4, 0.1 (the map) | 3.0e6 / 8.4e6 / 3.1e7, 6.4e5 [0 / 0 / 0] | 1.57e4 / 2.41e4 / 1.85e6, 7.27e3 [0 / 0 / 0] |
| θ1, 1e-4, 0.01 | 2.8e5 / 8.2e5 / 3.0e6, 4.7e4 [0 / 0 / 0] | 1.46e3 / 2.28e3 / 1.8e5, 672 [0 / 0 / 1] |
| θ1, 1e-4, 1 | 3.0e7 / 8.5e7 / 3.2e8, 6.6e6 [0 / 0 / 0] | 1.58e5 / 2.42e5 / 1.9e7, 7.3e4 [0 / 0 / 0] |
| θ1, 1e-6, 0.1 | 3.0e10 / 8.5e10 / 3.2e11 [0 / 0 / 0] | 1.58e8 / 2.42e8 / 1.9e10, 7.3e7 [0 / 0 / 0] |
| θ1, 1e-8, 0.1 | 3.0e14 / 8.5e14 / 3.2e15 [0 / 0 / 0] | 1.58e12 / 2.42e12 / 1.9e14 [0 / 0 / 0] |
| p1, 1e-4, 0.1 | 400 / 1.77e3 / 2.5e4, 181 [0 / 3 / 54] | 31.8 / 44.0 / 561, 30.8 [78 / 82 / 90] |
| p1, 1e-6, 0.1 | 4.0e4 / 1.77e5 / 2.5e6 [0 / 0 / 0] | 3.2e3 / 4.35e3 / 5.6e4 [0 / 0 / 0] |
| p1, 1e-8, 0.1 | 4.0e6 / 1.77e7 / 2.5e8 [0 / 0 / 0] | 3.2e5 / 4.35e5 / 5.6e6 [0 / 0 / 0] |

In units: the far median for the map is 75,300 units and the earliest 22,750 units; the centre median is 2.6e7 units and the
earliest 2.0e6 units. At threshold 0.01 the far median is 7,150 units and the earliest 2,100 units.

**What a watch of 300, 1000 and 3000 units will show for regular kicks** (derived from the table; confirmed by the pilot of
section 6):

- With the map's twin at 1e-4 and threshold 0.1 or 1: nothing parts. The black of the corners and of the centre stays black.
  What changes is the gap itself: far out it has grown to F about 10, 20 and 45 (model β + c d0 t, medians) at the three
  watches; the pilot measured a median F of 21.8 and a largest F of 103 at 3000 units.
- At threshold 0.01: the far corners with the largest c begin to part by shear from about 2,100 units on. This is not chaos.
- With offsets 1e-6 and 1e-8: no shear parting in any watch that can be run (times 1e4 and 1e8 times longer). In kernels
  without angle wrapping the gap of far regular kicks is then set by rounding, not by the offset (section 3.6).
- For contrast: had the map used a momentum twin of 1e-4, 78 of the 94 far regular kicks would part within 300 units (median
  44 s = 138 units), and those corners would be painted as parted, by shear alone.

### 3.5 Verification by integrating to the predicted time

**(measured, `verify`)** Pairs integrated until the gap reaches 0.1 (angles wrapped).

| Test | Kicks | Offset | Predicted t at 0.1, min / median / max, s | Measured, s | Measured/predicted, 5 / 50 / 95 % |
|---|---|---|---|---|---|
| V1: the map's twin on the 8 far regular kicks with the largest c | 8 | θ1, 1e-4 | 7,269 / 15,400 / 15,947 | 7,248 / 15,600 / 16,088 | 1.001 / 1.010 / 1.026 (0.997 to 1.027) |
| V2: far regular kicks with c > 150 | 78 | θ1, 1e-3 | 67 / 210 / 488 | 74 / 215 / 491 | 1.002 / 1.009 / 1.150 |
| V2 | 78 | θ1, 3.162e-4 | 714 / 2,190 / 5,420 | 725 / 2,210 / 5,410 | 1.000 / 1.003 / 1.045 |
| V3: 24 centre regular kicks with 1 < c < 4 | 24 | θ1, 1e-2 | 65 / 412 / 599 | 342 / 565 / 853 (22 reached) | 1.04 / 1.31 / 3.74 |
| V3 | 24 | θ1, 3.162e-3 | 3,020 / 5,550 / 8,440 | 2,720 / 6,300 / 9,280 | 1.007 / 1.093 / 1.251 |
| V4: far regular kicks | 26 | p1, 1e-4 | 31.2 / 38.0 / 58.0 | 30.9 / 38.1 / 58.2 | 0.991 / 1.002 / 1.011 |
| V4 | 26 | p1, 1e-5 | 307 / 378 / 573 | 307 / 378 / 574 | 0.998 / 1.000 / 1.003 |

- V1 is the direct test of the title question. Regular kicks do part with the map's own twin, at 7,248 to 16,088 s, which is
  22,700 to 50,400 units, as predicted from a 319 s record. Their ratios t(0.1)/t(0.01) are 9.5 to 10.8, the shear value.
- Scaling with the offset, same kicks: offset smaller by √10 makes t\* longer by 9.55 / 10.34 / 11.04 (5 / 50 / 95 %, V2, 78
  kicks); second order predicts 10, first order 3.16. In the centre the ratio is 8.7 / 11.9 / 13.1 (V3, 22 kicks); there the
  larger offset 1e-2 is spoiled by its bounded first-order part (β d0 = 0.04 against a threshold of 0.1), which is also why
  the V3 prediction at 1e-2 is poor.
- Momentum twin, offset smaller by 10: t\* longer by 9.79 / 9.91 / 9.98 (V4); the formula predicts 9.82 / 9.91 / 9.99.

### 3.6 Rounding

**(measured, `kappa` part F)** The same pairs with and without bringing the angles back into (−π, π].

- Centre: identical to the last bit (no rod turns over, nothing is wrapped).
- Far regular kicks: the absolute difference between the two gaps is 1.2e-8 at 100 units, 1.1e-7 at 300 and 2.4e-6 at 1000
  units (medians; 95 %: 4.8e-8, 8.8e-7, 1.6e-5), the same for offsets 1e-8 and 1e-4 and for θ1 and p1 twins. It grows as
  about t^2.3 to t^2.6.
- With an offset of 1e-8 and no wrapping, F at 1000 units is 236 (median) instead of 6.0. With wrapping the 1e-8 twin shows the
  same bounded F as the 1e-7 twin.

**(derived)** Cause: a turning rod's angle reaches about 1e4 rad in 319 s. Its rounding error is then about 2e-12 per step and
grows in proportion to t. The two members of a pair round differently. That acts as a small random offset in a generic
direction, which the shear then stretches in proportion to time: sum of steps (t^1.5) times shear (t) gives t^2.5. Extended
to 3000 units this gives about 4e-5 (median) to 3e-4 (95 %).

Consequences. For the map's offset 1e-4 and thresholds 0.01 to 1 the verdicts up to 3000 units are safe (3e-4 against 0.01).
For offsets 1e-6 and 1e-8 (E6) the gap of far regular kicks is rounding from about 100 units on; the verdict at threshold
0.1 is still safe, any growth-factor or gap-maximum reading is not. Wrapping costs four comparisons per step and removes it.

## 4. Chaotic kicks and the offset

**(measured, `chaos`)** The first 1000 random eye kicks with the map's twin at 1e-4, 1e-6 and 1e-8, watched 300 units, angles
wrapped. Parted at 0.1: 425, 419 and 404. All three partings exist for 404 kicks.

| Quantity | 5 / 25 / 50 / 75 / 95 % | Expectation |
|---|---|---|
| t\*(1e-6) − t\*(1e-4), s | 1.29 / 2.69 / 3.98 / 6.22 / 16.2 | ln(100)/λ |
| t\*(1e-8) − t\*(1e-6), s | 1.27 / 2.35 / 3.41 / 5.89 / 16.6 | the same |
| t\*(1e-6)/t\*(1e-4) | 1.24 / 1.45 / 1.69 / 2.04 / 2.97 | 5/3 = 1.667 exponential; 1e4 shear of the map's twin; 1e2 shear of a momentum twin |
| t\*(1e-8)/t\*(1e-4) | 1.48 / 1.98 / 2.45 / 2.99 / 4.51 | 7/3 = 2.333; 1e8; 1e4 |
| first shift / twice the time per decade of the 1e-4 twin, (t(1) − t(0.01))/2 | 0.48 / 0.73 / 1.00 / 1.37 / 2.37 | 1 |
| second shift / first shift | 0.30 / 0.56 / 0.93 / 1.50 / 2.80 | 1 |
| λ = ln(100)/first shift, 1/s | 0.28 / 0.74 / 1.16 / 1.71 / 3.58 | |
| λ = ln(1000)/t\*(1e-4), 1/s | 0.24 / 0.74 / 1.30 / 1.79 / 3.22 | |

No shift is negative. The correlation of the first shift with twice the time per decade is 0.79. So for chaotic kicks the
offset moves t\* by an added ln(ratio)/λ, kick by kick, with a scatter of about ± 35 % (quartiles) because the gap grows in
bursts (finding 1 of `state.md`).

**The separation rule, in one place.**

| Kind of kick and twin | Offset smaller by r | Threshold ratios t(0.1)/t(0.01), t(1)/t(0.1) | Measured here |
|---|---|---|---|
| Chaotic, any twin | t\* + ln(r)/λ | about 1.5, 1.33 | + 3.98 s for r = 100 (median); 1.515, 1.315 in A1 (section 5) |
| Regular, twin with a momentum part | t\* × r | about 10, 10 | × 9.91 for r = 10 |
| Regular, the map's twin (angle only, start at θ = 0) | t\* × r² | about 10, 10 | × 10.3 for r = √10; 9.5 to 10.8 |

## 5. What the stored arrays already say

**(measured, `nt`)** N(T) from A1's eye (3840 × 2160, three thresholds) and from the CPU run's eye (480 × 270).

| T, units | N, threshold 0.01 | N, threshold 0.1 | N, threshold 1 | CPU eye, threshold 0.1 |
|---|---|---|---|---|
| 10 | 0.8298 | 0.9430 | 0.9864 | 0.9431 |
| 20 | 0.6903 | 0.7681 | 0.8550 | 0.7680 |
| 30 | 0.6485 | 0.6949 | 0.7404 | 0.6945 |
| 50 | 0.6176 | 0.6477 | 0.6713 | 0.6480 |
| 70 | 0.6046 | 0.6273 | 0.6460 | 0.6276 |
| 100 | 0.5951 | 0.6119 | 0.6256 | 0.6119 |

The two runs agree to 0.0005 at every watch.

**The three curves are one curve stretched in time.** The watch at which each threshold's N falls to the same level:

| Level N | T at 0.01 | T at 0.1 | T at 1 | T(0.1)/T(0.01) | T(1)/T(0.1) |
|---|---|---|---|---|---|
| 0.90 | 7.43 | 12.22 | 17.20 | 1.65 | 1.41 |
| 0.80 | 11.30 | 17.66 | 23.86 | 1.56 | 1.35 |
| 0.70 | 18.77 | 28.83 | 38.10 | 1.54 | 1.32 |
| 0.65 | 29.42 | 48.42 | 65.89 | 1.65 | 1.36 |
| 0.63 | 39.44 | 66.60 | 91.62 | 1.69 | 1.38 |

The ratios are near 1.5 and 1.33, the values of exponential growth from the start. So threshold 0.01 at a watch T shows
roughly what threshold 0.1 will show at 1.5 T: A1's N(0.01, 100) = 0.595 is a preview of N(0.1, 150).

**Pixel by pixel** (the 37.44 % of pixels that crossed all three thresholds):

| Quantity | 5 / 25 / 50 / 75 / 95 % |
|---|---|
| t(0.1) − t(0.01), s | 0.42 / 1.05 / 1.83 / 3.03 / 6.78 |
| t(1) − t(0.1), s | 0.41 / 1.03 / 1.77 / 2.94 / 6.57 |
| t(0.1)/t(0.01) | 1.12 / 1.30 / 1.515 / 1.86 / 2.85 |
| t(1)/t(0.1) | 1.07 / 1.19 / 1.315 / 1.51 / 2.07 |

- The delay between thresholds is not one number. Its median rises with t\*: 0.47 s for t(0.1) below 2 s, 1.68 s for 4 to 6 s,
  3.31 s for 8 to 12 s, 6.78 s for 16 to 24 s. The ratio stays near 1.5 in every bin (medians 1.44 to 1.56). That is what
  d = d0 e^(λt) with a different λ for each kick gives: the delay is ln(10)/λ = t\*/3.
- No pixel of 3,105,667 has both ratios between 7 and 13. A1's eye holds no shear parting. This agrees with section 3.4:
  the earliest shear parting at 0.01 is near 2,100 units.
- 4,116 of 3,219,027 pixels (0.13 %) have t(0.1)/t(0.01) between 7 and 13. They cannot be shear (their t(0.01) is far below
  the shear time); they are kicks whose gap crossed 0.01 early and then waited, the bursts of finding 1.
- Stalled between thresholds at 100 units: 1.68 % of the eye crossed 0.01 but not 0.1; 1.37 % crossed 0.1 but not 1.

**Fits with a floor on the 100-unit record** (A1, threshold 0.1, one point per unit):

| Range, units | Power law c T^(−γ) + N∞: γ, N∞, rms | Exponential c e^(−T/τ) + N∞: τ, N∞, rms |
|---|---|---|
| 10 to 100 | 1.05, 0.575, 4.5e-3 | 14.1, 0.621, 6.0e-3 |
| 10 to 50 | 0.90, 0.544, 5.8e-3 | 11.4, 0.641, 2.5e-3 |
| 20 to 100 | 1.18, 0.586, 9.6e-4 | 19.9, 0.614, 3.1e-3 |
| 30 to 100 | 0.97, 0.5745, 1.5e-4 | 27.9, 0.606, 7.7e-4 |
| 50 to 100 | 0.96, 0.574, 5.8e-5 | 35.9, 0.600, 7.8e-5 |

The exponential's τ and floor drift with the range (τ from 11 to 36 units): it is not the right form. The power law is steady
from 30 units on (γ about 0.97, floor 0.574). The pilot below agrees with that floor. The exponent near 1 must not be read as
a stickiness exponent: up to 100 units N(T) is mostly the spread of ordinary growth rates among the chaotic kicks
(t\* = 6.9/λ, λ from 0.24 to 3.2 per s).

## 6. A pilot E1 on the CPU

**(measured, `pilot 3000 …`, `pilottan …`, `pilotsum`)** The first 1000 random eye kicks, the map's twin at 1e-4, watch
3000 units (958.3 s), thresholds 0.01, 0.1, 1, angles wrapped. Four batches of 250, 44 to 55 s each.

| T, units | N, threshold 0.01 | N, threshold 0.1 | N, threshold 1 |
|---|---|---|---|
| 10 | 0.820 | 0.934 | 0.983 |
| 30 | 0.655 | 0.697 | 0.724 |
| 100 | 0.583 | 0.603 | 0.621 |
| 300 | 0.563 | 0.575 | 0.580 |
| 1000 | 0.561 | 0.566 | 0.567 |
| 2000 | 0.560 | 0.566 | 0.566 |
| 3000 | 0.558 | 0.566 | 0.566 |

Binomial standard error 0.016 at each entry (0.008 and 0.004 at the first two entries of the last two columns' top row).
Check against A1: 605 of the 1000 kicks lie in pixels that A1 stores as never; this run has 603 not parted at 100 units;
597 are in both sets.

Partings later than 100 units, threshold 0.1: 28 in (100, 300], 9 in (300, 1000], 0 in (1000, 3000]. Threshold 1: 41, 13, 1.
Threshold 0.01: 20, 2, 3.

Carried on from A1's precise N(100) = 0.6119: the pilot's 603 kicks not parted at 100 units have 575 survivors at 300 units
and 566 at 1000 and at 3000. So N(300) = 0.5835 ± 0.0052, N(1000) = N(3000) = 0.5744 ± 0.0060. The power fit of 30 to 100
units predicts 0.5875, 0.5786, 0.5759; the exponential fit predicts 0.606 at all three.

**Are the 566 kicks left regular?** Each was integrated again for 3000 units with a twin at θ1 = 1e-7 (`pilottan`), stopped if
the gap grew 10⁴ times. Rule: "flat" if the largest F in the last tenth of the watch is below 1.2 times the largest F in the
first tenth.

| Verdict | Kicks | Detail |
|---|---|---|
| Flat, F below 30 | 547 | largest F 3.5 / 5.1 / 14.1 (5 / 50 / 95 %); last tenth / first tenth 0.93 / 1.000 / 1.07 |
| Flat, F from 30 to 270 | 14 | bounded but large first-order response; last/first 0.64 to 1.06 |
| Rising | 5 | last/first 1.34, 1.87, 2.72, 9.85, 15.9; kick energies 4.7, 8.5, 11.6, 159.6, 378.5 J |
| Grew 10⁴ times | 0 | |

So at 3000 units the regular share of the eye is 0.547 ± 0.016 (strict) to 0.561 ± 0.016 (all flat ones), and 0.005 ± 0.002
of the kicks are still rising slowly: these five are the candidates for chaos that clings. Scaled to A1's N(100) the regular
share is 0.555 to 0.569.

By kick energy (kicks / not parted at 100 units / at 3000 units / flat below 30 / flat above 30 / rising):
0 to 9.8 J: 68 / 67 / 61 / 59 / 0 / 2. 9.8 to 39.2 J: 171 / 16 / 13 / 9 / 3 / 1. 39.2 to 80 J: 219 / 72 / 58 / 55 / 3 / 0.
80 to 160 J: 270 / 180 / 167 / 158 / 8 / 1. 160 to 400 J: 207 / 203 / 202 / 201 / 0 / 1. Above 400 J: 65 / 65 / 65 / 65 / 0 / 0.

The map's own twin on the 547 regular kicks: its largest F within 3000 units is 3.8 / 21.8 / 61.9 (5 / 50 / 95 %), largest 103.
That is the second-order shear of section 3: a gap of up to 0.0103, just over the threshold 0.01.

Eight kicks crossed 0.01 but not 0.1: four "flat, large F" (the bounded response alone exceeds 0.01; F up to 270 means a gap
of 0.027), three "rising", and one regular kick, (13.02, −0.34) at 157 J, that crossed 0.01 at 2,992 units by shear, as
section 3.4 predicts for the far region. So threshold 0.01 is not a clean sign of chaos at long watches; threshold 0.1 is
(it would need a bounded F of 1000; the largest seen is 270).

The tail. With S(T) = N(T) − N(3000): S(100) = 37/1000, S(300) = 9/1000, S(1000) = 0/1000 (95 % upper bound 3/1000).
The local slope is −1.3 between 100 and 300 units and steeper than −0.9 between 300 and 1000. A tail as slow as the
literature's T^(−0.25) to T^(−0.6) (section 7) is not seen up to 3000 units; if it is there, its amplitude is below about
0.5 % of the kicks (the five rising ones). 1000 kicks cannot say more.

## 7. Literature on stickiness

Copies and text extracts are in the scratch folder `…/deep/longwatch/papers/` (downloaded earlier in this task; the arXiv
copies carry their numbers, the two journal PDFs do not record where they came from).

**Karney 1983**, Physica D 8, 360–380; read in full in the author's arXiv reprint nlin/0501023 (30 pages with appendices and
figure captions; the fraction in section 5 was checked on the rendered page). **(source: Karney)**
- System: the area-preserving quadratic map y' = y + 2(x² − K), x' = x + y', made periodic so that a single orbit samples the
  chaotic sea around one island evenly. Fixed-point arithmetic so that the map is one-to-one.
- Measured: the trapping statistics f_t (number of orbit segments that stay near the island for t steps), the survival
  probability P_t (a segment that began at 0 is still trapped at t), and the correlation C_τ = Σ_{t≥τ} P_t/α. C_τ is also "the
  fraction of particles remaining" after τ steps when many particles start uniformly in the chaotic sea.
- Results: near the island's birth the decay is fast (a cut-off for K < 0; f_t ∝ t^(−7), C_τ ∝ τ^(−5) at K = 0; exponential
  exp(−K^(1/4) t) for small K > 0). At K = 0.1, where the island is ringed by chains of smaller islands, the decay is slow and
  algebraic out to 1e7 steps: the local exponent of C_τ varies between about 1/4 and 3/2; for τ below about 1e4 it is about
  1/4, so P_t ∝ t^(−5/4). 1600 orbits of 2e9 steps. The asymptotic form "is very difficult to determine numerically". The
  three longest segments stuck near three different island chains; the longest (6e7 steps) near a chain of order 138.
- He states that the analysis applies equally to Hamiltonians with two degrees of freedom, through the surface of section,
  with the island's period as the unit of time.

**Chirikov and Shepelyansky 1984**, Physica D 13, 395–400; read in full. **(source: Chirikov and Shepelyansky)**
- Systems: the whisker (separatrix) map of a stochastic layer, the standard map, and Karney's data.
- Measured: the integral statistics of Poincaré recurrences P(τ), the probability that a return takes longer than τ.
- Results: P(τ) ∝ τ^(−p). For Karney's data and their layer map p = 1.44 with an upper limit of 1.61; their earlier mean over
  layer parameters is 1.45. With the border of the layer set to the golden-mean rotation number the irregular oscillations of
  P(τ) shrink and p = 1.338 ± 0.014 and 1.321 ± 0.014 (fit over 1 < log τ < 4); they adopt 4/3 and estimate 9/7 from a scaling
  argument. For the standard map at the critical K, p = 0.975 ± 0.013. The correlation of a function that is constant along
  the border is "proportional to the measure of a region in which the sticking time is > τ" and decays as τ P(τ), exponent
  p − 1. External noise replaces the law by about τ^(−1/2) beyond a time set by the noise; dissipation makes it exponential.

**Meiss and Ott 1985** (Phys. Rev. Lett. 55, 2741) and **1986** (Physica D 20, 387): **not obtained.** Roads tried: WebSearch;
the first author's university pages (404); the university repository (403); OSTI (record 5211447 of the report version,
abstract only, no full text); Semantic Scholar and Unpaywall (both list the papers as closed); the fusion institute's report
archive (redirects to a general page); Exa search (publisher's abstract page only). **(abstract only)**: the two abstracts say
that the model treats transport as a Markov process on a tree of regions bounded by cantori, including islands around
islands, and that the survival probability decays as a power law t^(−z). I do not cite a value of z from them.
In their place I read sections V B and VI of **Meiss 2015**, "Thirty years of turnstiles and transport", arXiv:1501.04364
(those two sections in full; the rest of the review not read). **(source: Meiss 2015, sections V B and VI)**
- The cumulative recurrence distribution of area-preserving maps with islands decays as t^(−γ); many studies find γ about
  1.5, with fluctuations that persist; whether the law is asymptotic and universal is "still controversial".
- One island with cantori only gives γ = 3.05 or 3; islands around islands only gives 2.25; the self-similar Markov tree of
  Meiss and Ott gives 1.96 for reasonable scaling values, and each added branch lowers γ.
- An orbit is 19 times more likely to move away from a boundary circle than one level deeper (ratio 0.053); for a class
  step the ratio is 0.014. "For this reason, anomalous transport is observable only for extremely long trajectories."

**Cristadoro and Ketzmerick 2008**, Phys. Rev. Lett. 100, 184101; read in full as arXiv:0801.2756v1 (4 pages). The task named
arXiv:0801.3284; the copy with this title and these authors carries 0801.2756. **(source: Cristadoro and Ketzmerick)**
- A Markov tree whose scaling factors are random: every realisation has the same asymptotic exponent, although the early
  power laws differ.
- Numerics: 100 area-preserving maps p' = p − V'(q), q' = q + p', V = a q²/2 + b q³/3 with 1 < a, b < 2; 1e11 orbits per map
  started in a small box near the unstable fixed point; survival until leaving past it. The average over the maps decays as
  t^(−z), z = 1.57 ± 0.03, and the variance of the single maps around the average saturates.
- A start spread evenly over the chaotic part ("invariant" start) decays with z_I = z − 1; a start far from the island adds
  one to the exponent (they cite Meiss, Chaos 7, 139, which I have not read). So z_I is about 0.57.

**Zaslavsky 2002**, Phys. Rep. 371, 461–580; obtained (120 pages). Read in full: sections 2.2.2, 2.3, 2.4, 2.5, 9, 10.5, 10.6,
10.7, the opening of 11 and 11.1. Not read: the rest (fractional kinetics, sections 3 to 8, 10.1 to 10.4, 11.2 on, 12 to 17).
**(source: Zaslavsky 2002, the sections named)**
- For uniformly mixing systems the density of recurrence times is exponential, (1/τ_rec) exp(−t/τ_rec). A typical system with
  islands follows this "only for a finite time and then it follows an algebraic or another sub-exponential law".
- The density decays as t^(−γ) with γ > 2 (Kac's lemma: the mean recurrence time is finite). The escape-time density from a
  sticky zone has the same exponent. With several sticky zones the smallest exponent wins at the longest times, and other
  exponents show at intermediate times. Example: the standard map shows slopes −2.19 and −4.09 in one curve.
- He argues that critical exponents do not exist in a strict sense: they depend on the control parameter and the curves
  carry log-periodic wiggles that averaging does not remove.

### 7.1 What this implies for N(T) here

**(derived from the sources and sections 2 to 6)** Split N(T) = N_reg(T) + N_cha(T).

- N_reg: regular kicks. Constant until shear parts them: from about 2.3e4 units on (threshold 0.1) in the far corners, from
  2e6 units on in the centre (section 3.4). For every watch that can be run, N_reg is a floor.
- N_cha: chaotic kicks not yet parted. First the bulk parts within about 100 units (median t\* near 5 s, 17 units). Then
  comes a tail of kicks that started inside the sticky layers around islands. Our kicks cover the plane evenly, so the
  matching quantity in the papers is the survival for a start spread evenly over the chaotic part: Karney's C_τ (local
  exponent 1/4 to 3/2, about 1/4 up to 1e4 steps), Chirikov and Shepelyansky's τ P(τ) (exponent p − 1 = 0.3 to 0.45), and
  Cristadoro and Ketzmerick's z_I = z − 1 = 0.57. So the expectation is a tail N_cha(T) ∝ T^(−0.25 … −0.6), slower than 1/T.
- A kick that leaves its sticky layer parts within a few growth times of the open sea (ln 1000/λ = 6.9/1.2 s, about 18
  units). A kick may also part while still stuck. So the stuck share is an upper bound: N_cha(T) can fall faster than
  T^(−(γ−1)), not slower.
- The amplitude of that tail is small because deeper levels are rarely entered (Meiss: 0.053 and 0.014 per level). The pilot
  puts it below about 0.5 % of the kicks at 1000 to 3000 units.

### 7.2 What cannot be carried over

- **The clock.** The papers count map steps (one step is one island period) and find their power laws between 1e2 and 1e9
  steps, after an exponential start. Here 3000 units is 958 s: about 400 slow swings of the centre (the slow small-swing
  period is about 2.3 s, my estimate from the small-swing frequencies, not measured here) to about 5000 turns far out. E1
  sits at the very start of any algebraic regime.
- **The event.** They time leaving a region or returning to one. We time a gap reaching 0.1. The two are linked only by the
  argument of 7.1, which is an inequality.
- **The start.** They follow orbits that enter from the sea or start in one small box. We start once, everywhere, on the
  plane θ = 0. The exponent differs by one between the two kinds of start (Cristadoro and Ketzmerick).
- **One map or many.** Each result is for one map at one parameter (or an average over 100 maps). Each kick energy of the
  pendulum is a different two-dimensional section map (Karney's remark allows the transfer energy by energy). The eye mixes
  energies from 0 to about 700 J. That resembles the average over maps, which Cristadoro and Ketzmerick find smoother than
  any single map, but nothing guarantees their exponent for this mixture.
- **Universality itself is open** (Meiss 2015; Zaslavsky 2002). A fitted exponent from one decade of T proves nothing about
  the asymptotic law.
- That regular tori of positive area persist for ever in a system with two degrees of freedom is the KAM theorem; I state it
  as textbook knowledge and have read no source for it here.

## 8. How E1 should be run and read

**Runs.**

1. One run to 3000 units gives every shorter watch: N(T) for all T ≤ 3000 comes from the stored t\*. The separate 1000-unit
   run of the plan adds no data (776 s worst case saved), unless it is wanted as a rehearsal. Save partial results at 1000
   units inside the long run instead.
2. Bring the angles back into (−π, π] after each step, the twin by the same 2π (as `pairs` in `longwatch_cpu.py`). Without
   it the far regular kicks carry a rounding gap of about 4e-5 to 3e-4 at 3000 units (section 3.6).
3. Store, besides t\* at 0.01, 0.1 and 1, the largest gap in each of the time bins [0, 30], (30, 100], (100, 300],
   (300, 1000], (1000, 3000] units (five float32 per kick) rather than one maximum. Regular kicks are then flat (centre) or
   rise in proportion to time (far out); slow chaos rises faster and by bursts.
4. Add a third trajectory per kick: a twin at θ1 = 1e-7, same bins, never rescaled, stopped when it has grown 10⁴ times. It is
   the threshold-free verdict of section 6, and it is exact for this purpose because the map's twin direction has no shear.
   Cost on the eye 480 × 270 to 3000 units: worst case 3 × 129,600 × 2,299,980 steps / 2.5576e8 steps per s = 3,497 s; with 43 %
   of the kicks stopping early, about 2,000 s. If the quota is short, run the third trajectory only for the kicks left at the end
   (57 %), as `pilottan` does: about 0.57 × 2 × 129,600 × 2,299,980 / 2.5576e8 = 1,329 s.
5. `edge1` (centre (−12.09, −4.56), kick energy about 55 J) is in the mixed zone; expect a larger share of late partings
   there than in the eye. Same kernel.

**Offsets (E6).**

- 1e-6 and 1e-8 test the chaotic law: expect t\* to move by + ln(100)/λ per step of 100 (3 to 4 s at the median), ratios
  t\*(1e-6)/t\*(1e-4) near 1.69 and t\*(1e-8)/t\*(1e-4) near 2.45, and no change for regular kicks. Watch 300 units, not 100,
  so that the shifted partings are not cut (the 95 % shift is 16 s = 51 units per step). Wrap the angles.
- Smaller offsets cannot test shear: they push it 1e4 and 1e8 times further away. To see shear inside a watch use larger
  offsets on a small sample: θ1 twins at 1e-3 and 3.162e-4 on far kicks part at 74 to 491 s and 725 to 5,410 s (measured);
  the regular signature is a ratio of 10 between them, the chaotic one an added ln(3.16)/λ of about 1 s.

**Fits.**

- Report N(T) at 10, 30, 100, 300, 1000, 3000 units for each threshold with the binomial error √(N(1−N)/n); for n = 129,600 and
  N = 0.57 that is 0.0014.
- Fit N = N∞ + c T^(−γ) and N = N∞ + c e^(−T/τ) on logarithmically spaced T, weighted by the binomial errors, on the ranges
  30 to 3000, 100 to 3000 and 300 to 3000, and show how N∞ moves with the range (on the 100-unit record it moved from 0.544
  to 0.586 for the power law and from 0.600 to 0.641 for the exponential). Add the power law with γ fixed at 0.57 and at 0.25
  (the literature's range for an even start) to bracket how much a slow tail could still remove.
- Report the floor two ways and keep them apart: N∞ of the fits (a number that depends on the form) and N_reg, the share with
  a flat 1e-7 twin (a count). Only N_reg answers Q1.
- For the chaotic tail alone use S(T) = N(T) − N_reg and give its local slope d ln S/d ln T between 300 and 3000 units with
  its counting error. With 129,600 kicks the pilot's rates predict about 1,200 partings in (300, 1000] and fewer than 400 in
  (1000, 3000]. Compare with −0.25 to −0.6 and say that one decade cannot establish an asymptotic exponent.
- For every late parting give t(0.1)/t(0.01) and t(1)/t(0.1): near 1.5 and 1.33 is exponential growth; near 10 is shear.
  Kicks that cross 0.01 after about 2,000 units in the far corners and never reach 0.1 are shear, and kicks that cross 0.01
  with a flat 1e-7 twin are bounded responses; neither is chaos. Read N at threshold 0.01 with that in mind.

**What would falsify "a part of the eye is regular for ever".** No finite run proves "for ever"; these outcomes would
speak against it.

1. N_reg(T) does not level off: the share with a flat 1e-7 twin keeps falling between 300, 1000 and 3000 units as a power of
   T, with losses spread through the regular areas and not only along their rim. (Pilot: 0 of 566 left between 1000 and 3000
   units; 5 are rising.)
2. A long check fails: 256 kicks called regular at 3000 units, spread over centre and corners, watched 30,000 to 100,000 units
   with the 1e-7 twin and wrapped angles. If their F does not stay flat, they were not regular. (The map's 1e-4 twin cannot be
   used for this: far out it parts by shear at 22,700 to 50,400 units, as V1 measured.)
3. The offset law fails: a kick called regular whose t\* at θ1 offsets 1e-3 and 3.162e-4 differs by an added second or two
   instead of a factor near 10, or whose remainder does not scale as d0² (c the same for d0 = 1e-4 and 1e-3 within a few per
   cent), is not on a torus.
4. The threshold ratios of a "regular" kick's eventual parting are near 1.5 and 1.33 instead of near 10.

**Two consequences for other experiments** (outside E1, passed on because they follow from section 2.2).

- E2, MEGNO. **(measured, `megno`; definition as quoted in the handoff; I have not read Cincotta and Simó)** For 60 regular
  kicks of each group, 300 units, no rescaling: the mean ⟨Y⟩ with a twin at θ1 = 1e-7 is 0.004 in the centre (5 to 95 %:
  −0.013 to 0.099) and −0.0004 far out; with a twin at p1 + 1e-8 it is 1.68 (0.95 to 1.97) and 1.954 (1.65 to 1.96).
  **(derived)** For d ∝ 1 + κt the definition gives Y = 2 − 2 ln(1 + κt)/(κt), which tends to 2; for a bounded gap it gives
  Y = 2[ln d(t) − mean of ln d], which averages to 0. So with the map's twin direction "regular" reads 0, not 2. Either start
  the indicator twin with a momentum part to get the textbook 2, or take 0 as the regular value; in both cases chaos grows in
  proportion to time.
- E2, the finite-time Lyapunov exponent from a twin with a momentum part reads ln(κT)/T on regular kicks: for the far median
  κ = 23 per s and T = 300 units that is 0.080 per s, not far below slow chaos (the 5 % point of λ among parting kicks is 0.24
  to 0.28 per s). A cut on λ alone will mix the two. **(derived from measured κ)**

## 9. Open points

- The five "rising" pilot kicks and the 14 "flat, large F" ones were not followed further; a 30,000-unit watch would settle them.
- c was measured on 265 regular kicks only. Near the rim of regular regions c and β can be much larger (F up to 270 was seen),
  so single kicks can part by shear earlier than the sample's earliest (22,750 units). A map of c is not made here.
- Saturation of the gap at the torus diameter (section 2.1) is derived, not measured.
- The pilot has 1000 kicks: every share carries ± 0.016. The tail between 300 and 3000 units rests on 9 partings.
- Meiss and Ott 1985 and 1986 were not obtained. Zaslavsky 2002 and Meiss 2015 were read in part, as listed.
- The centre sample has 26 chaotic kicks of 200 (13 %), more than the 4 % that part within 100 units in A1; the difference
  is the slow chaos of section 3.2 (19 of them are "never" in A1).

## 10. Files

| File | What |
|---|---|
| `longwatch_cpu.py` (this folder) | all commands: `nt`, `sample`, `triple`, `growth`, `kappa`, `verify`, `chaos`, `pilot`, `pilottan`, `pilotsum`, `megno`; the run order is in its header |
| scratch `…/deep/longwatch/sample.npz` | the kicks |
| scratch `…/triple_th1_1e-07_*.npz`, `growth_*.npz` | gap records, 1000 units |
| scratch `…/kappa.json`, `kappa.npz` | sections 3.2 to 3.4 and 3.6 |
| scratch `…/verify.json` | section 3.5 |
| scratch `…/chaos.json`, `chaos.npz` | section 4 |
| scratch `…/nt.json` | section 5 |
| scratch `…/pilot_3000_*.npz`, `pilottan_*.npz`, `pilot.json`, `pilotverdict.npz` | section 6 |
| scratch `…/megno.json` | section 8, MEGNO |
| scratch `…/papers/` | the papers and their text extracts |

Inputs read, not changed: `../cpu-run-2dec/data/eye_tstar_s.npz` (since 3 December in R2: `https://phyeinusul.com/r2/data/fig13/fractal-time/2026-12-03/cpu-run-2dec/data/eye_tstar_s.npz`, see `../cpu-run-2dec/r2-index.json`); A1's eye
`/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad/kA1/eye_tstar.npy`.
