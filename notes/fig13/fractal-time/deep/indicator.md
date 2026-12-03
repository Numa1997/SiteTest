# Fig. 13 parting-time fractal: an indicator of regular or chaotic motion without a threshold or a twin distance

Written 3 December 2026. Code: `indicator_cpu.py` in this folder (numba, float64, RK4, every parameter named at the top).
Results and pictures: scratch folder
`/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad/deep/indicator/` (JSON, npz, three PNG).
Each statement below is marked **[measured]** (with the task of `indicator_cpu.py` that produced it), **[derived]**, or
**[source]**.

## 0. The result in short

1. **Use the tangent form.** Integrate the linearised equations with the orbit. It has no twin distance and no gap threshold.
   It costs 8 more sin/cos calls per RK4 step (a second trajectory costs 16) and 0.35 to 0.45 of a trajectory in time
   on the CPU [measured, `speed`].
2. **A new fact about this map.** Every kick starts at the hanging position, which lies on the mirror line of a
   time-reversal symmetry. A displacement in angle there (the map's twin, theta1 + 1e-4) lies along the torus of a regular
   kick. So for a regular kick the gap stays bounded. It does not grow by shear [derived, section 5; measured, section 6].
   The MEGNO mean of a regular kick therefore tends to **0**, not to the textbook 2. A tangent vector started along a momentum
   gives the textbook 2.
3. **The rule.** With the tangent vector started along theta1: chaotic at watch T if <Y>(T) > 1. Error rates against the
   verdict at the longest watch, on 2,048 kicks of the eye: 16.4 % at 10 units, 5.0 % at 30, 1.9 % at 100, 0.59 % at 300,
   0.24 % at 1000 [measured, `classify`]. Nearly all errors are slow chaotic kicks not yet visible at that T.
4. **The shadow form (second trajectory at 1e-8) fails for regular kicks whose rods keep turning.** The angles reach
   thousands of radians, the subtraction loses digits, and the lost digits act as noise that grows. At 1000 units it calls
   225 of 512 sample kicks chaotic that are regular [measured, `shadowset`]. Taking the same whole turns off both
   trajectories at each pull-back repairs it (0 of 512 verdicts differ from the tangent form).
5. **t\* is not the Lyapunov time.** On the 3,072 kicks of the line: t\* = (18.3 ± 0.6) s + (0.66 ± 0.03) · 6.908/λ(300 units),
   correlation 0.51, scatter 7.6 s [measured, `line`]. The first time the tangent growth reaches 1000 reproduces t\*
   (correlation 0.988).

## 1. Sources

Read in full:

- **Cincotta and Simó 2000**, Astron. Astrophys. Suppl. Ser. 147, 205-228. PDF from aas.aanda.org, 24 pages. Section 4.1
  defines the indicator: eq. (21) the Lyapunov number σ = lim (1/t) ln(δ(t)/δ0); eq. (22) J(T) = (2/T) ∫_0^T (δ̇/δ) t dt;
  eq. (23) J ≈ 2(1 − ln(1 + λT)/(λT)) + oscillation for a quasi-periodic orbit whose gap grows as δ0(1 + λt); eq. (24)
  J ≈ σT for a chaotic orbit; eq. (25) the mean values: 2 for regular, σT/2 for chaotic; eq. (26) the mean taken as a sum over
  the time steps (ΔT ≈ 0.06), "alternatively" as (1/T) ∫ J dt. The paper writes J and J-bar; later papers write Y and <Y>.
- **Cincotta, Giordano and Simó 2003**, Physica D 182, 151-178. PDF from the CONICET repository (handle 11336/37093), 28
  pages. Eq. (6) Y(t) = (2/t) ∫_0^t (δ̇/δ) t' dt'; eq. (10) <Y>(t) = (1/t) ∫_0^t Y dt'; eq. (7) the gap of a quasi-periodic
  orbit δ ≈ δ0[1 + w(t) + t(λ + u(t))]; eqs. (9), (11) Y → 2; eqs. (12), (13) Y ≈ σt, <Y> ≈ σt/2. Below eq. (11): close to a
  stable periodic orbit λ → 0 and <Y> → 0, "the oscillations of Y about the value 0 are due to the term w(t)". Eq. (16): a rate
  a1 for the first half of the time and a2 for the second gives Y = (a1 + 3a2)T/4. Eqs. (49), (50): the form for maps,
  Y(N) = (2/N) Σ k ln(|v_k|/|v_(k−1)|), <Y>(N) = (1/N) Σ Y(k). Section 3.1 counts as chaotic the orbits with <Y> above 1.998 in
  a system whose regular orbits approach 2 from below.
- **Benettin, Galgani, Giorgilli and Strelcyn 1980**, Meccanica 15, 9-20 (Part 1, theory) and 21-30 (Part 2, numerical
  application). Scans from the page of A. Giorgilli (Università di Milano); read as page images. Part 2, section 3.2 gives
  the method for the largest exponent: start with a unit vector w0; every s steps apply the tangent map, record the length
  α_k, rescale to length 1; χ1 = lim (1/(k s)) Σ ln α_i. Part 1 gives the theory (Oseledec theorem; exponents of a
  Hamiltonian flow come in pairs ±χ, Theorem 8 and Corollary 9).

Not obtained:

- **Benettin, Galgani and Strelcyn 1976**, Phys. Rev. A 14, 2338. Only the abstract could be read. Roads tried: Exa search,
  WebSearch, the APS page (paywall), the Padua repository (record without file), academia.edu (abstract only). It is **not
  cited as read** here. What is known of it comes from the 1980 paper, Part 2, section 3.2, which calls it "a minor variant
  of this method". The two-trajectory rule of section 4 below is derived here, not taken from that paper.

## 2. The quantities

[source: definitions as above] Let δ(t) be the length of an infinitesimal displacement carried along the orbit.

- Log-growth: L(t) = ln(δ(t)/δ(0)).
- Lyapunov estimate: λ(T) = L(T)/T.
- MEGNO: Y(T) = (2/T) ∫_0^T (δ̇/δ) t dt.
- Its running mean: <Y>(T) = (1/T) ∫_0^T Y(t) dt.

[derived] Since δ̇/δ = dL/dt, integrate by parts: ∫_0^T L'(t) t dt = T L(T) − ∫_0^T L dt. So

    Y(T) = 2 [ L(T) − (1/T) ∫_0^T L(t) dt ].                                   (1)

Y is twice the excess of the present log-growth over its own time average. Three exact cases follow from (1):

| Gap | L(t) | Y(T) | <Y>(T) |
|---|---|---|---|
| e^(λt) | λt | λT | λT/2 |
| 1 + st | ln(1 + st) | 2 − 2 ln(1 + sT)/(sT) | 2 + 2 Li2(−sT)/(sT), tends to 2 |
| bounded, oscillating about a mean | ℓ(t), mean 0 | 2ℓ(T) + O(1/T) | tends to 0 |

Second row: ∫_0^T ln(1 + st) dt = [(1 + sT) ln(1 + sT) − sT]/s, put into (1). Then (1/T) ∫_0^T 2 ln(1 + st)/(st) dt =
(2/(sT)) ∫_0^(sT) ln(1 + x)/x dx = −(2/(sT)) Li2(−sT). For large sT, Li2(−x) ≈ −π²/6 − ln²(x)/2, so
<Y> ≈ 2 − [ln²(sT) + π²/3]/(sT): the approach to 2 is from below and slow.

## 3. The discrete rule (the same for both forms)

Sample every τ = R h. Let g_j = ln(δ_j/δ_(j−1)) be the log-growth during sample j (j = 1, 2, ...). Then L_j = Σ g_i.

[derived] Apply the trapezoid rule to ∫ L dt in (1), with L_0 = 0:
∫_0^(Jτ) L dt ≈ τ [Σ_(j<J) L_j + L_J/2]. Then
J L_J − [Σ_(j<J) L_j + L_J/2] = Σ_(j≤J) (j − 1/2) g_j (reorder the double sum: g_j appears in L_j, ..., L_J, that is J − j + 1
times in J L_J minus J − j + 1/2 times in the bracket). So

    W_J = Σ_(j≤J) (j − 1/2) g_j,     Y_J = 2 W_J / J,                            (2)
    M_J = Σ_(j≤J) (Y_(j−1) + Y_j)/2  with Y_0 = 0,     <Y>_J = M_J / J.           (3)

Y_0 = 0 is exact: Y(t) → 0 as t → 0. A thread carries three numbers per kick, L, W, M, and updates them once per sample:

    L += g;   W += (j − 1/2) g;   Y = 2 W / j;   M += (Yprev + Y)/2;   Yprev = Y.

Yprev need not be stored: Yprev = 2 W_old/(j − 1).

**Quadrature error** [derived]. (2) is the trapezoid rule on L, so by the Euler-Maclaurin formula its error in ∫ L dt is
−(τ²/12)[L'(T) − L'(0)] + O(τ⁴). With r = δ̇/δ = L':

    Y_J − Y(T) = (τ²/(6T)) [r(T) − r(0)] + O(τ⁴ r''/T).                          (4)

The error does not add up with time; it falls as 1/T. r is at most the largest stretching rate of the flow (a few 1/s for
soft kicks, about 10 1/s for hard ones). With τ = 0.05 s and T = 32 s: |Y error| ≲ 0.05² · 10/(6 · 32) = 1.3e-4 from the
first term. (3) is again a trapezoid rule, error (τ²/(12T))[Y'(T) − Y'(0)] in <Y>, of the same size.
Using the weight j instead of j − 1/2 (the map form, eq. 49 of the 2003 paper, applied to a sampled flow) adds
(2/J) Σ g_j/2 = L_J/J = λτ to Y: a first-order bias. For λ = 0.7 1/s and τ = 0.05 s the excess is 0.035 [measured, `laws`:
0.03500]. This is why (2) uses j − 1/2.

**Tests on exact growth laws** [measured, `laws`; T = 95.85 s, 1,917 samples of 0.05 s]:

| Law | Quantity | Rule | Exact |
|---|---|---|---|
| δ = e^(0.7t) | Y, <Y> | 67.0950, 33.5475 | 67.095, 33.5475 (λT, λT/2) |
| δ = 1 + 0.1t | Y, <Y> | 1.507682, 1.145028 | 1.507681, 1.145027 |
| δ = 1 + 3t | Y, <Y> | 1.960612, 1.877186 | 1.960599, 1.877119 |
| δ = 1 + 1000t | Y, <Y> | 2.00093, 2.00762 | 1.99976, 1.99859 |
| δ = t (from the first sample) | Y, <Y> | 1.99904, 1.99154 | limit 2 |
| δ = t² | Y, <Y> | 3.99808, 3.98308 | limit 4 |
| rate 0.2 then 1.0 (2003 paper, eq. 16) | Y; λ | 76.70000; 0.60021 | 76.68; 0.6 |
| δ = 1 + 0.5 sin 3t | <Y> | −0.0201 | limit 0 |

Sampled at every step (τ = h) the same laws agree to 5e-9 or better, except δ = 1 + 1000t (3e-7 in Y, 3e-6 in <Y>). The one
visible error (δ = 1 + 1000t at τ = 0.05 s: +0.009 in <Y>) is the case where the rate changes by a factor 50 inside the first
sample; formula (4) says the same: τ² r(0)/(6T) = 0.0025 · 1000/575 = 0.004 in Y.

## 4. The two forms

### (a) Tangent form

State x = (θ1, θ2, p1, p2), ẋ = f(x). With Δ = θ1 − θ2, c = cos Δ, s = sin Δ, D = AB − C²c²:

    w1 = (B p1 − C c p2)/D,   w2 = (A p2 − C c p1)/D,   e = C w1 w2 s,
    f = ( w1,  w2,  −e − U1 sin θ1,  e − U2 sin θ2 ).

[derived] e is ∂T/∂Δ of the kinetic energy T = N/(2D), N = B p1² − 2C c p1 p2 + A p2². Proof: ∂N/∂Δ = 2C s p1 p2 and
∂D/∂Δ = 2C² c s, so ∂T/∂Δ = C s [p1 p2 D − C c N]/D². The bracket is A B p1 p2 + C² c² p1 p2 − B C c p1² − A C c p2², which
is (B p1 − C c p2)(A p2 − C c p1). Hence ∂T/∂Δ = C s w1 w2 = e. This is the right-hand side of `cut.py`.

The tangent vector v = (v1, v2, v3, v4) obeys v̇ = J(x) v, J = ∂f/∂x. Derivatives, one at a time:

    D' = ∂D/∂Δ = 2 C² c s
    w1' = ∂w1/∂Δ = (C s p2 − w1 D')/D          (quotient rule; ∂(B p1 − C c p2)/∂Δ = C s p2)
    w2' = ∂w2/∂Δ = (C s p1 − w2 D')/D
    ∂w1/∂p1 = B/D,   ∂w1/∂p2 = ∂w2/∂p1 = −C c/D,   ∂w2/∂p2 = A/D
    e' = ∂e/∂Δ = C [ (w1' w2 + w1 w2') s + w1 w2 c ]
    ∂e/∂p1 = w1',   ∂e/∂p2 = w2'.

The last line: ∂e/∂p1 = ∂²T/∂p1∂Δ = ∂w1/∂Δ, because w1 = ∂T/∂p1 (equality of mixed derivatives). A direct check:
∂e/∂p1 = C s (B w2 − C c w1)/D, and p2 = C c w1 + B w2 (the momenta are the mass matrix times the angular velocities), so
B w2 − C c w1 = p2 − 2C c w1, which gives (C s p2 − w1 D')/D = w1'. With vΔ = v1 − v2 and
σ = e' vΔ + w1' v3 + w2' v4:

    (J v)1 = w1' vΔ + (B v3 − C c v4)/D
    (J v)2 = w2' vΔ + (A v4 − C c v3)/D
    (J v)3 = −σ − U1 cos θ1 · v1
    (J v)4 = +σ − U2 cos θ2 · v2.

**Check of the Jacobian** [measured, `jac`; 2,000 random states, angles ±50 rad, momenta ±15 kg m²/s]:

| Against | Largest error / largest element | Largest element-wise relative error |
|---|---|---|
| central differences, 4th order, step 1e-3 | 4.1e-10 | 1.4e-8 |
| central differences, 6th order, step 4e-3 | 1.4e-11 | 7.1e-10 |
| complex-step derivative, step 1e-30 | 6.4e-15 | 1.6e-13 |

Element-wise means over the elements larger than 1e-3 of the largest element of the same matrix. The finite differences
agree to better than 1e-8; the complex-step value shows the remaining 7e-10 is the error of the differences, not of the
formula. Ω^T J is symmetric to rounding (0.0), as a Hamiltonian system requires.

**Update rule.** One RK4 step advances (x, v) together: each of the four stages evaluates f at the stage state and J at
the same stage state times the stage vector. This is the exact derivative of the RK4 map of the orbit, so the vector
measures the growth of the computed orbit's neighbours. Every R steps:

    r = |v|;   g = ln r;   v = v/r;   update (L, W, M) with g.

Renormalising does not change the direction or the sum of the logs, because the equations are linear in v. R only sets
the sampling of (2), (3). It must only keep |v| below the float64 range: growth below e^709 between renormalisations, safe
for R·h up to tens of seconds.

### (b) Shadow form (the handoff's twin at 1e-8)

A second trajectory x' starts at x + d0 e (d0 = 1e-8, e along θ1). Both advance with the same RK4. Every R steps
(R h = 0.05 s):

    Δx = x' − x;   r = |Δx|;   g = ln(r/d0);   x' = x + (d0/r) Δx;   update (L, W, M) with g.

[derived] Δx/d0 follows the tangent equation up to two errors per pull-back:
- curvature: the neglected second-order term, relative size about d0 · |f''|/|f'| · growth, of order d0;
- rounding: each coordinate of x' and x is stored to ε|x| (ε = 1.1e-16), so Δx carries an error ε|x|/d0 relative to itself
  **per step**. For |x| = 1 this is 1e-8. For an angle of 10,000 rad it is 1e-4.

The two errors pull d0 in opposite directions. Section 7 measures what they do.

## 5. Why a regular kick gives 0 here, not 2

[derived] The map S: (θ1, θ2, p1, p2) → (−θ1, −θ2, p1, p2) leaves H unchanged (H depends on the angles through cosines) and
reverses the flow: f(Sx) = −S f(x) (check: w1, w2 are even in the angles, so θ̇ keeps its value while S flips the sign of
the θ part; ṗ is odd in the angles, while S leaves the p part). So if x(t) is a motion, S x(−t) is one too.

Every kick starts at x0 = (0, 0, p1, p2), which S leaves fixed. So the motion is its own mirror image: x(−t) = S x(t).
The set of such points, {θ1 = θ2 = 0}, is a plane with coordinates (p1, p2).

Take a regular kick on a torus with actions I. Nearby tori are labelled by two numbers. The start plane is also
two-dimensional, and each of its points is the start of a symmetric motion. In the generic case the map
(p1, p2) → I is one-to-one near x0. Then every nearby torus meets the start plane and is mapped onto itself by S. In
angle-action coordinates (φ, I) with φ = 0 at x0, S acts as (φ, I) → (−φ, I). The tangent space at x0 splits into the
part S leaves unchanged and the part S reverses. The reversed part is, in the original coordinates, the displacements in
angle (δθ1, δθ2); in angle-action coordinates it is the displacements δφ along the torus. They are the same two-dimensional
space. So:

- a displacement in **angle** at the start lies **along the torus**: δI = 0. It is carried round the torus and keeps a
  bounded, quasi-periodic length. No growth by shear. L is bounded, Y oscillates about 0, <Y> → 0. This is the case λ = 0
  of eq. (7) of the 2003 paper.
- a displacement in **momentum** changes the actions, so the two motions have different frequencies and the gap grows in
  proportion to time. <Y> → 2.

Consequences:
1. The map's twin (θ1 + 1e-4) of a regular kick does not part by shear, to first order in the offset. "Never parts" is, in
   the limit of a long watch, the same as "regular". The remark in `state.md` that regular motion also parts in the end by
   shear does not hold for this twin.
2. With the tangent vector along θ1 the two classes sit at <Y> ≈ 0 and <Y> ≈ λT/2. A cut is easy to place.

## 6. Tests on the pendulum

All with h = 0.05/120 s, R = 120 (0.05 s), natural unit 0.319438 s. Checkpoints 10, 30, 100, 300, 1000 units are at
3.20, 9.60, 31.95, 95.85, 319.45 s (the sample nearest to each).

### 6.1 The regular kick: 2 J at 0° [measured, `kicks`]

p1 = 1.527525, p2 = 0 kg m²/s (K = (6/7) p1² = 2 J). In the stored CPU eye it is pixel column 265, row 135: stored −1
(never parts); the 3 × 3 block around it is all −1. Its real twin (1e-4) does not part within 1000 units either. Largest
angle 0.897 rad. Energy drift over 1000 units 1.8e-11 J.

| T (units) | L, vector along θ1 | <Y>, along θ1 | L, vector along p1 | <Y>, along p1 | <Y>, shadow |
|---|---|---|---|---|---|
| 10 | 0.812 | 0.1457 | 1.314 | 0.832 | 0.1457 |
| 30 | 1.130 | 0.0611 | 2.308 | 1.395 | 0.0611 |
| 100 | 1.072 | 0.0229 | 3.499 | 1.764 | 0.0229 |
| 300 | 1.043 | 0.0094 | 4.593 | 1.903 | 0.0093 |
| 1000 | 0.869 | 0.0027 | 6.056 | 1.965 | 0.0024 |

- Along θ1 the largest growth factor in 319 s is 4.29. Along θ2 it is 1.91 and <Y>(1000) = 0.0004. Along p2,
  <Y>(1000) = 1.969. This is section 5 exactly: angle directions bounded, momentum directions linear.
- Real twins with offsets 1e-6, 1e-4, 1e-3, 1e-2, 3e-2: the largest gap divided by the offset is 4.288, 4.288, 4.287, 4.279,
  4.272 over the whole watch, and 4.285, 4.284, 4.276, 4.202, 4.092 in the last tenth of it. No growth with time, even for
  an offset of 0.03 rad.
- λ(T) = L/T falls as 1/T along θ1 (0.0027 1/s at 1000 units) and as ln(T)/T along p1 (0.019 1/s).

### 6.2 The wild kick: 25 J at 70° [measured, `kicks`]

p1 = 1.127281, p2 = 3.097179. Its twin parts at t\* = 2.6208 s (the stored value 2.6208 s). The tangent growth first
reaches 1000 at 2.6196 s (3 steps earlier), 1e5 at 4.760 s, 1e7 at 7.075 s.

| T (units) | λ along θ1 (1/s) | <Y> along θ1 | <Y> along p1 | <Y> shadow | λT/2 |
|---|---|---|---|---|---|
| 10 | 2.515 | 4.019 | 4.542 | 4.019 | 4.02 |
| 30 | 1.919 | 9.660 | 10.002 | 9.660 | 9.21 |
| 100 | 1.499 | 22.481 | 22.639 | 22.481 | 23.94 |
| 300 | 1.423 | 65.314 | 65.384 | 65.315 | 68.21 |
| 1000 | 1.372 | 217.093 | 217.120 | 217.093 | 219.12 |

<Y> follows λT/2 (eq. 13 of the 2003 paper). The two start vectors agree once the vector has turned into the growing
direction; L differs by a constant 0.49. Energy drift 4.1e-8 J; largest angle 119 rad.

Picture of both kicks, <Y>(t) and λ(t), three curves each:
`.../scratchpad/deep/indicator/kicks_megno_lambda.png`.

**Quadrature, measured.** Sampling every 120 steps against every step, at 100 units: Y differs by −1.4e-6 (regular) and
−2.2e-3 (wild); <Y> by −1.4e-4 and +4.5e-3; L by less than 1e-13 (renormalising changes nothing, as derived).

### 6.3 The line of 3,072 kicks [measured, `line`; 146 s on 3 cores]

Kicks of `cut_z4_h1.npz`; they part between 22.36 s and 84.20 s (median 31.43 s). Quantiles are min, 5 %, median, 95 %, max.

| T (units) | L along θ1 | <Y> along θ1 | share with <Y> > 1 |
|---|---|---|---|
| 10 | 0.8067 for all | 0.1330 for all | 0 |
| 30 | 0.894, 0.899, 0.949, 1.005, 1.012 | 0.183 to 0.185 | 0 |
| 100 | 2.60, 3.72, 6.43, 13.15, 20.79 | 1.51, 1.72, 2.73, 4.88, 7.63 | 1.000 |
| 300 | 8.37, 19.04, 31.22, 45.10, 63.41 | 3.11, 9.19, 15.66, 23.59, 35.49 | 1.000 |

- For the first 9.6 s all 3,072 kicks look regular: the gap has grown by a factor 2.6 only (e^0.95). They share that
  stretch because they start 3.2e-8 apart. By 100 units all are recognised as chaotic, though half have not yet parted.
- λ(300 units): 0.087, 0.199, 0.326, 0.471, 0.662 1/s.
- **The fit asked for**, least squares, x = 6.908/λ(300 units) with the vector along θ1:

      t* = a + b x,   a = 18.32 s,   b = 0.660,   r = 0.511,   rms residual 7.62 s.

  Standard errors: from the residuals 0.47 s and 0.020; from a bootstrap over kicks 0.64 s and 0.030. The kicks are not
  independent (256 share a pixel of 8.2e-6): on the 12 pixel means the fit is a = −13 ± 17 s, b = 2.0 ± 0.8 (bootstrap),
  so the true uncertainty is larger than the kick-wise numbers say.
  Variants: shadow form a = 18.32, b = 0.659; x from 2<Y>/T instead of λ: a = 18.20 ± 0.42, b = 0.652 ± 0.019, r = 0.663;
  vector along p1: a = 13.98 ± 0.83, b = 1.052 ± 0.048, r = 0.503.
- **Reading.** t\* is not 6.908/λ. Two reasons, both measured. (i) A delay: the gap does not grow for the first 10 to 20 s
  (table above); a ≈ 18 s is that delay. (ii) λ(300 units) averages 96 s of motion, most of it after the parting; it says
  little about the burst that carried the gap through 0.1. With r = 0.51 the slope is also pulled down by the scatter in x.
  The vector along p1 shows how fragile b is: its L is larger by a constant 6.44 (growth by shear during the quiet start;
  λ larger by 0.0672 1/s for 95 % of the kicks), and b moves from 0.66 to 1.05.
- **What does reproduce t\*.** The first time the tangent growth along θ1 reaches 1000 (= 0.1/1e-4): correlation with t\*
  0.988; median difference −0.027 s; 66.5 % within 0.05 s, 89.6 % within 1 s; largest difference 15.1 s (where the gap
  hovers near the threshold, the finite twin and the infinitesimal vector cross it at different bursts).
  Picture: `.../scratchpad/deep/indicator/line_tstar_vs_lambda.png`.

### 6.4 The sample: 2,048 kicks of the eye [measured, `sample`, `long`, `classify`]

Random pixel centres of the CPU eye (480 × 270, seed 7). Both tangent vectors to 1000 units (two batches, 115 s and 91 s).
The 76 borderline kicks and 192 others were watched to 3000 units (92 s). Reference verdict: <Y> along θ1 above 1 at the
longest watch the kick has.

- Reference: 43.5 % chaotic, 56.5 % regular (binomial standard error 1.1 %). The stored eye calls 59.9 % of the same kicks
  "never". No kick that parted within 100 units is regular (0 of 2,048). 68 kicks (3.3 %) stored as "never" are chaotic.
- Regular class at 1000 units: <Y> along θ1: −0.249, −0.0024, 0.0013, 0.042, 1.92; <Y> along p1: 0.064, 1.814, 1.982,
  2.015, 3.154; largest growth factor of the θ1 vector: 2.6, 3.6, 5.1, 17.9, 307; largest angle up to 20,388 rad
  (median 9,367 rad: most regular kicks of the eye are spinning ones).
- Chaotic class at 1000 units: λ: 0.0013, 0.157, 1.158, 1.531, 1.806 1/s; 2<Y>/T: 0.0030, 0.152, 1.164, 1.559, 1.900 1/s.
- Histograms at the five checkpoints: `.../scratchpad/deep/indicator/sample_Ymean_histograms.png`.

Error of the rule at each checkpoint, against the reference (2,048 kicks):

| T (units) | along θ1, cut 1: wrong | chaotic called regular | regular called chaotic | along p1, cut 4: wrong |
|---|---|---|---|---|
| 10 | 335 (16.4 %) | 327 | 8 | 839 (41.0 %) |
| 30 | 102 (5.0 %) | 98 | 4 | 332 (16.2 %) |
| 100 | 39 (1.9 %) | 31 | 8 | 108 (5.3 %) |
| 300 | 12 (0.59 %) | 8 | 4 | 30 (1.5 %) |
| 1000 | 5 (0.24 %) | 3 | 2 | 7 (0.34 %) |

- The cut is not delicate: with the cut at 0.5 or at 2 the θ1 rule is wrong for 7 or 4 kicks at 1000 units, 15 or 11 at
  300, 35 or 60 at 100. The p1 rule is delicate: cut 2 gives 100 wrong at 1000 units, because its regular class sits at 2.
- At the longest watch the two start vectors disagree on 3 kicks. Between 1000 and 3000 units 5 of the 268 kicks changed
  verdict (θ1 vector). So the reference itself is uncertain at the level of a few kicks in 2,048 (0.2 %): slow chaos can
  still show later than 3000 units.

## 7. Tangent form against shadow form: where they differ and why

[measured, `kicks`, `line`, `shadow`, `shadowset`]

**Where they agree.** Small angles or chaotic motion. Regular 2 J kick: |L_shadow − L_tangent| ≤ 5e-5 in the first 100
units, ≤ 1.7e-3 over 1000. Wild kick: ≤ 4e-4 and ≤ 7e-3; <Y> at 1000 units differs by 3e-4 of 217. Line: λ(300) differs by
2e-5 1/s (median), no verdict differs. A chaotic orbit pulls any displacement into the growing direction, so the errors
of the shadow are forgotten.

**Where they differ.** Regular kicks whose rods keep turning. Test kick p = (12.81, −3.27), 285 J, regular, angles up to
32,199 rad in 3000 units:

| Variant (R·h, d0) | <Y> at 100, 300, 1000, 3000 units | L at 3000 units |
|---|---|---|
| tangent form | 0.011, 0.004, 0.0009, 0.0003 | 0.58 |
| shadow 0.05 s, 1e-8 | −0.15, 0.24, 13.0, 89.7 | 192 |
| shadow 0.05 s, 1e-10 | 5.7, 45.6, 284, 1174 | 2352 |
| shadow 0.05 s, 1e-6 | 0.013, 0.028, 1.44, 5.21 | 8.2 |
| shadow 0.005 s, 1e-8 | −0.37, 1.53, 13.1, 98.2 | 193 |
| shadow 0.5 s, 1e-8 | 0.42, 1.53, 13.2, 84.4 | 176 |
| shadow 0.05 s, 1e-8, whole turns taken off | 0.012, 0.002, −0.07, −0.24 | 0.53 |
| shadow 0.05 s, 1e-10, whole turns taken off | −0.08, −0.91, 2.99, 8.89 | 16.9 |
| shadow 0.05 s, 1e-6, whole turns taken off | 0.017, 0.063, 0.68, 3.37 | 6.6 |

The plain shadow reports a false exponent of 192/958 s = 0.20 1/s for a regular kick. For the 2 J kick (angles below
0.9 rad) every variant agrees with the tangent form to 0.04 in <Y>.

**Why.**
- *Cancellation.* At an angle of 10,000 rad float64 resolves 1.8e-12 rad. A gap of 1e-8 then has 4 digits; each step
  rounds it by 1e-4 of itself. On a torus this noise is not forgotten: it puts a small part of the displacement across
  the torus, that part grows by shear, and the pull-back keeps feeding it. The gap grows without end. Evidence: smaller d0
  is worse (1e-10: 100 times the noise, <Y> 284 instead of 13 at 1000 units); taking whole turns off removes the growth
  at 1e-8. The tangent form has no subtraction: the angle only enters sin and cos, whose error at 10,000 rad is 1e-12.
- *Curvature.* A larger d0 has less noise but the gap is no longer infinitesimal: d0 = 1e-6 with whole turns taken off
  still drifts to <Y> = 3.4 at 3000 units. So d0 has a narrow useful window, and it depends on the kick's energy.
- *Pull-back interval.* 0.005 s, 0.05 s and 0.5 s give the same false growth (13.1, 13.0, 13.2 at 1000 units). The interval
  is not the cause; the noise enters at every step, not at the pull-back.

**How often.** First 512 kicks of the sample, shadow at 1e-8 and 0.05 s, against the tangent form:

| T (units) | plain: verdicts that differ | regular called chaotic | whole turns taken off: verdicts that differ |
|---|---|---|---|
| 10, 30 | 0, 0 | 2, 0 | 0, 0 |
| 100 | 2 | 5 | 0 |
| 300 | 92 (18 %) | 93 | 0 |
| 1000 | 224 (44 %) | 225 | 0 |

At 1000 units the plain shadow calls regular kicks chaotic in 225 of 512 cases; the median error in L of a regular kick
is 13.3. With whole turns taken off, the median error in L is 0.06 and the largest 2.0. So the handoff's E2 method (twin
at 1e-8, rescaled every 0.05 s) would paint most of the eye's regular region as weakly chaotic at 300 units and beyond.

## 8. Recommendation for the kernel

**Form: tangent, vector started along θ1** (the direction of the map's twin).

**Cost per RK4 step** (sin/cos calls; a stage of f needs cos Δ, sin Δ, sin θ1, sin θ2; the Jacobian adds cos θ1, cos θ2):

| Kernel | sin/cos calls per step | CPU time per step [measured, `speed`, one core] |
|---|---|---|
| one trajectory | 16 | 132 to 138 ns |
| trajectory + twin (the present map) | 32 | 248 to 262 ns |
| trajectory + one tangent vector | 24 | 173 to 192 ns |
| trajectory + two tangent vectors | 24 | 195 to 209 ns |

The tangent vector costs 8 calls, half of what one more trajectory costs, and 0.35 to 0.45 of a trajectory in time (three
runs, the machine was shared). A second vector costs arithmetic only (0.52 to 0.57 in total). Where the GPU offers a
combined sincos, the two extra cosines are free. The indicator kernel (orbit + vector) is therefore cheaper per step than
the present pair kernel, by about a quarter on the CPU; the GPU ratio must be measured.

**State per kick:** 11 float64: x (4), v (4), L, W, M. The pair kernel carries 8. Optional: the largest L so far (1), the
steps of first passage of e^L through 1e3, 1e5, 1e7 (3 int32). The sample counter j is common to all kicks.

**Per step:** RK4 of (x, v). If a first-passage level is wanted: compare |v|² with (level · e^(−L))², both known.
**Every R = 120 steps:** r = |v|; g = ln r; v /= r; L += g; W += (j − 1/2) g; Y = 2W/j; M += (Yprev + Y)/2.

**Store at T = 10, 30, 100, 300, 1000 units**, float32 per kick: L(T) (λ = L/T), Y(T) = 2W/j, <Y>(T) = M/j, and the largest
L so far. Once per kick: the three first-passage steps (−1 if not reached). The step at which growth reaches 1000 is the
threshold-free counterpart of t\* (section 6.3).

**Rule at watch T:** chaotic if <Y>(T) > 1, else regular. Measured error on the 2,048-kick sample: 16.4 %, 5.0 %, 1.9 %,
0.59 %, 0.24 % at T = 10, 30, 100, 300, 1000 units; on the 3,072 kicks of the line (all chaotic by their t\*): 100 %, 100 %,
0 %, 0 % wrong at 10, 30, 100, 300 units (they are indistinguishable from regular kicks for their first 9.6 s). The errors
are almost all chaotic kicks that have not yet shown; they shrink with T, they are not noise of the method.

**Optional early stop.** A regular kick's θ1 vector grew at most by a factor 307 in the sample (L = 5.7). A kick whose L
passes ln(1e12) = 27.6 can be taken off the GPU as chaotic, with its first-passage steps stored and later checkpoints
marked as not computed. This keeps the saving of the present early stop. Not tested here.

**GPU against CPU check for the new kernel:** the two single kicks (tables 6.1, 6.2) and the first 64 sample kicks from
`sample_b0.npz` (arrays TV: L, Y, <Y>, largest L at the five checkpoints).

## 9. What is open

- The reference verdict is the longest watch computed (3000 units for 268 kicks, 1000 for the rest). 5 of 268 changed
  between 1000 and 3000 units. The regular share 56.5 ± 1.1 % is an upper bound on the share that stays regular for ever.
- Section 5 assumes the generic case (actions vary one-to-one over the start plane). It was checked on the 2 J kick (four
  start vectors, five twin offsets) and statistically on the sample (regular class: <Y> along θ1 near 0, along p1 near 2).
  It was not checked kick by kick near resonances.
- The second-order shear of a real twin (offset² effect) was looked for up to an offset of 0.03 rad on one kick and not
  seen. No bound on the time a regular twin of 1e-4 needs to part is given; it was not observed in 1000 units.
- The cost ratio on the GPU (T4, numba-CUDA, float64) is not measured.
- The fit of section 6.3 is for one line in one deep zoom. It should be repeated on the eye sample, where delays differ.
- Benettin, Galgani and Strelcyn 1976 could not be read.

## 10. How to reproduce

    python3 notes/fig13/fractal-time/deep/indicator_cpu.py jac | laws | speed | kicks | line
    python3 notes/fig13/fractal-time/deep/indicator_cpu.py sample 0 ; ... sample 1 ; ... long ; ... shadow ; ... shadowset ; ... classify

Each task runs under 3 minutes on 3 threads (measured walls: kicks 9 s, line 148 s, sample 115 s and 91 s, long 92 s, shadow
28 s, shadowset 167 s). Outputs go to the scratch folder named at the top (`OUT` in the code). `long` needs `sample`;
`classify` needs `sample`, `long`, `shadowset`.
