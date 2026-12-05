# What the eye is a slice of, and what makes its borders (5 December 2026, working note)

Built in small steps. Each claim is computed (script named) or sourced; inferences are marked.

## 1. The full space
- A state is four numbers (θ₁, θ₂, p₁, p₂): the phase space is 4-D. Energy is kept, so each motion stays on a 3-D energy shell.
- The motion has two time reversals (both checked algebraically: the energy is even in θ and even in p):
  R₁: (θ, p, t) → (−θ, p, −t), whose mirror plane θ = 0 is the plane of KICKS (our blue eye);
  R₀: (θ, p, t) → (θ, −p, −t), whose mirror plane p = 0 is the plane of RELEASES from rest (the angle map, `angle_map.py`).
- So the two "eyes" are the two mirror planes of one dynamics (fact). In the RK4 computation the R₁ mirror holds bit for bit.
- A motion that meets both planes is symmetric under both, hence periodic, period 4 × (time from release to hanging straight)
  (standard result for reversible systems: Devaney, "Reversible diffeomorphisms and flows", Trans. AMS 218 (1976); Lamb & Roberts,
  Physica D 112 (1998)). These periodic motions are the seams that join the two eyes.

## 2. The X, and why releases come close to hanging straight (`bigspace/xperiodic.py`, `xstability.py`)
- At small swings the two linear normal modes: in-phase, θ₂ = 1.431 θ₁, period 2.346 s; anti-phase, θ₂ = −2.097 θ₁, period 0.874 s.
- Followed by shooting to large energy, each mode becomes a family of periodic motions (returns to its start after one period within
  1.5e-6). The two families lie exactly on the two arms of the X; the in-phase arm reaches 35.9 J, the anti-phase arm 38.8 J (near 39.2 J,
  where a release reaches the top).
- Stability (monodromy, finite differences): in-phase stable up to 22.4 J, then unstable; anti-phase stable up to 8.23 J, then unstable.
- On the kick map, the momenta of these periodic motions at the moment they hang straight trace two curves. Where the motion is stable,
  the curve lies 100 % in black (94 and 38 points); where unstable, 4.5 % and 3.6 % black (the rest blue).
- Answer: releases come close to hanging straight when they lie near a STABLE periodic motion: nearby motions wind round it on a torus
  and pass near its "hanging straight" moment again and again. That is why 77 % do below 9.8 J (both families stable around there) and
  almost none in the chaotic band, where both families have turned into saddles.

## 3. What makes the borders (facts + textbook)
- The black pupil is the island of regular motion around the stable in-phase family (and, at low energy, the anti-phase family); the
  pupil's long axis is that family on the kick map, and the black ends where the family turns unstable (22.4 J). (fact, `xstability.py`)
- In two degrees of freedom the energy shell is 3-D and invariant tori are 2-D: tori divide the shell, and chaos cannot cross an
  unbroken torus. The last surviving torus is a true wall, which is why the island borders are sharp (KAM; Wikipedia "Arnold diffusion",
  "Kolmogorov–Arnold–Moser theorem").
- The regular black is made of a few families of motion (`winding.py`): both rods swing; upper swings, lower spins; both spin. The blue
  runs along the borders between these families (picture; inference). The flip thresholds 9.8, 29.4, 39.2 J (saddles Down-Up, Up-Down,
  Up-Up) mark where new families become possible.

## 4. Gravity (`bigspace/gravity_scaling.py`)
- Gravity is a unit, not a new direction. With g' = s g: angles unchanged, t' = t/√s, p' = p √s gives exactly the same equations.
  Checked: for s = 1/4 and 4 (powers of 2, exact in floating point), the angles after 2,000 steps are bit-identical for 200 kicks, and t* is
  identical in steps. Caveat (inference from the formula): the gap adds rad to kg m²/s, so at other s or other gap definitions t* could
  shift slightly; in natural units it cannot.
- Gravity off (g = 0) is not a picture of its own either: it is the limit of very hard kicks. Then p₁ + p₂ is also kept, two conserved
  quantities for two degrees of freedom, so the motion is regular: the dark far region of the map.

## 5. More pendula (textbook; not yet computed)
- With three rods the energy shell is 5-D and tori are 3-D; they no longer divide the shell (dimension difference 2), so chaos can creep
  around them: Arnold diffusion (Wikipedia, "Arnold diffusion"). Expected: borders of black regions leak; the clean walls of the eye are
  a two-rod property. To compute: a triple-pendulum kick map at 320 × 180, CPU about 15 minutes.

## 6. Stacking energies: the 3-D figure (inference; to be drawn)
- H = T + V. The kick plane carries only T, which on spin/fold axes is the round bowl K = X² + Y²; the release plane carries only V, an
  egg-crate with a pit at 0 J, saddles at 9.8 and 29.4 J and a peak at 39.2 J. Stacking energies continuously turns the kick map into a
  cone/paraboloid (energy = height) and the angle map into the egg-crate landscape: not a pyramid, but the two faces of H = E, joined by
  the periodic motions of §2.

## 7. Open and next
- Draw §6 (both bowls coloured by t*), compute §5, and the family borders against the blue quantitatively.

## 6b. Stacking energies, drawn (`bigspace/bowls3d.py`, 5 December 2026)
- Release face: V(θ₁, θ₂) as height, painted by the angle map's t*: an egg-crate with its pit at 0 J, saddles at 9.8 J (lower rod up)
  and 29.4 J (upper rod up), peak 39.2 J. Kick face: K = X² + Y² as height on spin/fold axes, painted by the kick map's t*: a round bowl.
- From above, on the straightened (spin/fold) axes the black pupil of the kick map is nearly round and sits inside the 9.8 J ring; on the
  release face the black lies inside the 9.8 J contour except where it runs out along the in-phase family (stable to 22.4 J).
- Share parted on each energy level (1 J bins): releases rise from 0 below 5 J to 0.94 at 11.5 J and reach 1.00 from 23.5 J to 39.2 J;
  kicks rise from 0 below 5.5 J to 0.83 at 11.5 J, peak 0.96 at 22.5 J and fall slowly to 0.66 at 59.5 J (towards the regular high-energy
  limit). (`bigspace/share_vs_energy.json`; kick ellipses lie whole inside the stored window up to 77.8 J.)
- Answer to "a pyramid?": the stacked figure is two landscapes, not a pyramid: a bowl for kicks and an egg-crate for releases. Inference:
  their shape is set by the saddles of V; chaos switches on at the first saddle (9.8 J) on both faces.
