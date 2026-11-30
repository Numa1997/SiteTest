---
name: double-pendulum-momentum-map
description: What is known and checked about the chaos map of the double pendulum over its initial momenta ("momentum space", "the eye", 2swap's spirographs) - what a point, the axes and the brightness mean, why the centre is dark, the iris, the two streaks, why the map leans, the exact spin-and-fold change of axes with its inverse and shear, the 60 degree angle, the machine with no coupling, and the sources read in full. Use whenever the double pendulum, its chaos map, Fig. 13 of Phyein Usul, momentum-space pictures of pendulums, or a shear or straightening of such a map comes up, so that no number is guessed.
---

# The double pendulum's momentum map

Every number here was computed from the equations, checked symbolically (`references/spin_fold_check.wl`, Wolfram Language), or
quoted from a source read in full. Use them; do not re-derive by memory.

## The machine

Two equal uniform rods, 1 kg and 1 m each, g = 9.8 m/s². Mass matrix at the hanging position M = [[A, C], [C, B]] with
A = 4/3, B = 1/3, C = 1/2 kg·m² (in general C cos(θ₁ − θ₂)). Potential −U₁ cos θ₁ − U₂ cos θ₂, U₁ = 14.7 J, U₂ = 4.9 J.

## What one point of the map is

One experiment: the pendulum hangs still, is struck once, then is left alone. Across is p₁, up is p₂ (kg·m²/s): p₂ is the
angular momentum the strike gives the lower rod about the elbow, p₁ + p₂ the angular momentum of the whole pendulum about the pin
(checked by integrating along the rods). The strike's energy is K = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂².

Brightness (2swap's measure, verified in his repository swaptube): a twin starts with θ₁ larger by 0.0001 rad; the 4-D distance
between the two, capped at 1, is averaged over the watch time; v = clip(log(1000 d)/log 1000). Bright, v > 0.5: chaotic, the
twin goes its own way. Dark: regular, the twin stays beside it. Dark does not mean periodic.

## Why it looks like an eye

- Pupil, dark: K < 9.8 J; no rod can go over the top. Thresholds 9.8 J (lower rod up), 29.4 J (upper rod up), 39.2 J (both up).
- Iris, bright: the strike's energy is of the size gravity trades; at each near miss at the top a hair decides. Chaotic shares
  by energy: 9.8–29.4 J 42.4 %, 29.4–39.2 J 63.8 %, 39.2–78.4 J 32.2 %, 78.4–196 J 8.6 %, above 196 J 2.3 %.
- Far out, dark: gravity hardly matters; without gravity p₁ + p₂ is conserved (d(p₁ + p₂)/dt = −(g/2)(3 sin θ₁ + sin θ₂)) and
  the motion is regular (Rafat, Wheatland, Bedding: two degrees of freedom and two conserved quantities "cannot exhibit chaos").
- Two streaks: p₁ = (19 ∓ 4√21) p₂, where the elbow just reaches the folded position (Dullin: without gravity a stable orbit
  stretched, Δ = 0, and an unstable one folded, Δ = π). With gravity, chaos lives in a thin layer around them.
- The border is a fractal: uncertainty exponent about 0.45, chaotic share about half at every depth of six zooms to 291,000×.

## Why it leans, and the straight axes

The term −(18/7)p₁p₂ comes from the coupling C: a push on one rod drags the other (with gravity off, a strike (0, 1) gives
ω₁ = −2.571 rad/s: the upper rod moves backwards). Measured by energy the p₁ and p₂ axes stand at 138.59°, not 90°.

Spin and fold: X = (p₁ + p₂)/√(2 I_s), Y = √(μ/2)(ω₂ − ω₁), with I_s = A + B + 2C = 8/3, μ = det M / I_s = 7/96. Then K = X² + Y².

```
X =  0.4330 p₁ + 0.4330 p₂  = (√3/4)(p₁ + p₂)          p₁ = 1.5877 X − 0.3819 Y = (11X − √7 Y)/(4√3)
Y = −0.8183 p₁ + 1.8003 p₂  = (√(3/7)/4)(11p₂ − 5p₁)   p₂ = 0.7217 X + 0.3819 Y = (5X + √7 Y)/(4√3)
det = 3/√7 = 1.134
```

T = Q·D·S: shear p₁ → p₁ − (3/2)p₂ (3/2 = C/B), stretch × √(6/7) across and × √(3/2) up, turn by −62.114°. After the shear the
horizontal axis is (7/12) ω₁. Spin strike (Y = 0): both rods turn together as a straight stick (p ∝ (11, 5)). Fold strike (X = 0):
p₁ = −p₂, angular momenta cancel, only the elbow bends.

The streaks sit at ±arccos √(I_f/I_s) from the spin axis, I_f = A + B − 2C = 2/3: exactly 60° for equal rods, because a folded
stick has a quarter of the inertia, so passing the fold needs fold² > 3 spin². Checked without gravity at 40 J: 50°, 55°, 58°
swing back; 62°, 65°, 70° fold through. With gravity the picture on these axes is nearly a mirror image about the spin axis
(same verdict for mirrored strikes 69 % in the iris, 97 % above 196 J), not exactly.

A coordinate change moves no pendulum. The machine whose own map is upright is a different one: C = 0 (lower rod hung at its
middle: A = 4/3, B = 1/12, U₂ = 0). Its rods do not drag each other, its energy ellipses are upright, and it is never chaotic
(twins within 1e-4 m). No tie, no lean, no eye.

## Sources read in full

- 2swap, "Double Pendulums are Chaoticn't" (2025) and swaptube: the picture and the measure.
- J. S. Heyl, "The Double Pendulum Fractal" (2008): the momenta, the energy argument for flips, a fat-fractal border.
- M. Z. Rafat, M. S. Wheatland, T. R. Bedding, arXiv:0812.0393: regular, chaotic, regular again with energy; high energy has
  two conserved quantities.
- H. R. Dullin, "Melnikov's method applied to the double pendulum", Z. Phys. B (1994): gravity-free stretched and folded orbits;
  the uncoupled case C = 0 is integrable.
- P. Haham, B. Kol, arXiv:2608.20276: integrable limits at low and high energy.
- J. A. Shapiro, Rutgers lecture notes: the mass matrix as a metric.
Not found in these: the map drawn on spin and fold axes, or the 60°. Five papers are not the whole literature.

## Where it lives

Phyein Usul, Fig. 13 (https://phyeinusul.com/simulations/momentum-spirographs.html): sections #eye, #straight, #families;
films 10 ("Why the map is an eye") and 11 ("Spin and fold in a real pendulum"); repository Numa1997/SiteTest,
tools/fig13/spin_fold.py, spin_fold_check.wl, families_ground.py, tools/fig13/gift/eye.html and axes.html.
