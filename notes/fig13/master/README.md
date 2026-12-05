# Fig. 13: is the eye one slice of a master picture? (experiments, 4 December 2026)

Numa's question: the eye map looks like a subspace of something bigger; the ratio study's 81 maps (9 mass ratios μ × 9 length ratios λ)
hint at it. These experiments read the ratio study's stored arrays from R2 (all 81 SHA-256 checked) and integrate nothing.

- `overlay.py`: each map redrawn on e = kick energy / E_top (E_top = 2U₁ + 2U₂, both rods can stand up) and u = kick direction from the
  spin axis in units of the streak angle α (u = ±1 streak, ±2 fold). Mean, spread, likeness, pupil edge.
- `slices.py`: cuts through the 4-D stack (e, u, μ, λ), which knob matters, the calm bay, the streak direction.
- `results-2026-12-04.json`: the numbers. Pictures are in the session scratchpad (to R2 if kept).

Findings (facts from the stored maps):
1. Three walls are the same in all 81 shapes:
   - the streaks sit at u = ±1 (brightest direction above 4 E_top: 0.95 to 1.05, grid step 0.017);
   - chaos starts at the lowest energy at which a rod can stand up: K_pupil / min(2U₁, 2U₂) has median 1.05, range 0.92 to 1.32;
   - along pure spin, chaos ends at 1.16 to 1.45 E_top (median 1.23), and beyond that there is a calm bay between the streaks.
2. Inside the walls the maps do not collapse: the pairwise correlation of rescaled maps has median 0.50.
3. λ changes the picture much more than μ: maps at μ = 1/4 and 4 (same λ) correlate 0.56; maps at λ = 1/4 and 4 (same μ) correlate 0.30.
4. The morph along λ: for a short lower rod the chaos lies between the streaks (an H). For a long lower rod it lies outside them, towards
   the fold axis (a comb). Chaos at pure fold appears only for λ ≥ 1.
5. A kick mirrored about the spin axis (u → −u) is not equivalent: each map correlates with its own mirror only 0.65 (median).

## The borders of the blue eye (4 December 2026, later)
Numa's point: the borders of the blue eye are sharply defined, as if the picture wants a complementary element, or is a cut of something
more fundamental. Literature read: Kaheman, Bramburger, Kutz, Brunton, "Saddle transport and chaos in the double pendulum",
arXiv:2209.10132 (read: sections 1 to 4.3 in full; 4.4 to 7 not yet). They show that the stable and unstable manifolds ("tubes") of the
periodic orbits around the two saddles (Down-Up, Up-Down) are codimension-1 surfaces that separate motions passing over a saddle from
motions turning back, as in the three-body problem. Also found, not yet read: arXiv:2312.13436 (regular and chaotic phase-space fraction)
and arXiv:2403.07000 (Lagrangian descriptors).

- `itinerary.py`: for 1920 × 1080 kicks of the eye, which rod goes over the top first, second and third, and in which direction (30 s watch).
  Never flips: 7.22 % (run A2: 7.19 %). First event: lower rod 81.0 %, upper rod 11.8 %.
- Test of "the blue eye's border is where the itinerary changes": **it is not.** Of the border pixels between parted and not parted
  (95.8 s), 4.9 % lie within 2 pixels of a first-event border (those cover 5.4 % of the picture: chance level), and 11.8 % within 2 pixels of
  a first-three-events border (19.1 % of the picture). The itinerary map is a different picture with its own sharp, smooth borders.
- What does relate: a kick that flips once and never again within 30 s parts in 99.6 % of cases; kicks whose first flip is the upper rod
  part in 69 % of cases, the lower rod 39 %, no flip 17 %.
- Next idea, running: `winding.py`, the mean turning rates of the two rods for every kick. On a regular motion these are the torus's two
  frequencies; the black would then carry a frequency map, with resonances as lines.

## What fills the black (5 December 2026): `winding.py`, 640 × 360 kicks, 60 s
Each kick's mean turning rates W₁, W₂ (rad/s) of the two rods, over 60 s and over the first 30 s. Painted: hue = direction of (W₁, W₂),
white where neither rod turns, dim where the two halves disagree by more than 0.05 rad/s (not settled).
- Settled: 91.3 % of the black (not parted in 95.8 s), 9.6 % of the blue. So the black is regular motion with steady rhythms; the blue is not.
- The black is made of a few large families of motion (shares of the black):
  - neither rod turns, both only swing: 10.2 % (the pupil);
  - the upper rod swings while the lower rod turns round and round: 36.9 %;
  - both rods turn: 52.9 %, of which 20.9 % at exactly 1:1 (the two rods turn together as one stick) and 2.8 % at −1:1.
- In the picture `eye_filled.png` the blue eye lies along the borders between these families: each arm of the blue separates two
  differently coloured regions. Reading (inference): the blue is the broken border zone between the families of regular motion, where a
  motion cannot decide which family it belongs to. The black and the blue are complementary.

## The angle map (5 December 2026): `angle_map.py`, 400 × 400 starts held at (θ₁, θ₂) and let go from rest, watched 95.8 s
- Same twin, threshold, step and colour scale as the kick map. Parted: 77.8 %. By energy: below 9.8 J 19.2 % part, 9.8–29.4 J 95.2 %,
  29.4–39.2 J 100 %. (A release carries at most 39.2 J; the kick map reaches several hundred joules.)
- Test of "a release is a kick half a lap later": closest approach of each released motion to both rods hanging straight (96 s).
  Below 9.8 J: 77 % pass within 0.01 rad (median 0.0033 rad); 9.8–29.4 J: 11 % (median 0.095 rad); 29.4–39.2 J: 1.7 % (median 0.30 rad).
  So at low energy almost every release nearly becomes a kick; in the chaotic range almost none does.
- The closest-approach map shows a dark X through the centre: releases that pass exactly through hanging straight.
- Algebra (fact): the motion has two time reversals, R₁: (θ, p, t) → (−θ, p, −t), whose fixed set θ = 0 is the plane of kicks, and
  R₀: (θ, p, t) → (θ, −p, −t), whose fixed set p = 0 is the plane of releases. A motion that meets both planes is symmetric under both,
  and so periodic: if it is at rest at t₀ and hanging straight at t₁, it repeats with period 4|t₁ − t₀|. The X is the set of releases on such
  periodic motions; on the kick map they are curves too. The two eyes are the two mirror planes of the same dynamics, and the periodic
  motions are where they are joined.
