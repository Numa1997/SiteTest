# Combined film (ellipse + dome + islands): verification, point by point

Started 7 December 2026. Every point of the unverified groundwork (`groundwork-unverified.json`) is checked here by hand: the code line
read, the number rerun. Verdicts: **Confirmed** (the film or note is wrong), **Refuted** (the film was right), **Unsure**.
Each verdict carries the command that produced it, so Numa can rerun it.

## 1. "Nothing pumps the swing" (islands scene 12, also scene 10 "Calm: K barely moves") — Confirmed wrong; truth measured

Command: `python3 notes/fig13/collection/islands-film/checks/p01_swing.py tools/fig13/gift/topology_film.json`

- Along the calm path the curvature K has mean −0.0051 and spread 0.0203 (J s)⁻²; it is on saddles (K < 0) 57 % of the time
  (island orbits overall: median 57 %, sea orbits 40 %, stored in `topology_film.json` checks).
- "Spread 0.02 against 0.95" compared numbers per unit of Jacobi arc length s. In real time (ds/dt = 2T) the swing's stiffness K(2T)² swings
  from −164 to +265 s⁻² on the calm path, spread 96 s⁻², more than the wild path's 62 s⁻². The wild path dawdles where the motion
  energy T is small (down to 1.0 J), which inflates its K per unit of s. So "K barely moves" was a units artefact.
- The true difference is the rhythm. Calm: 97 % of the stiffness variance lies in sharp lines at 2.716 Hz (exactly the lower rod's turn rate)
  and its harmonics. Wild: broadband, its four strongest lines hold 27 %.
- Floquet test of J″ + K(s) J = 0 over one turn of the calm path (25.44 J s of arc): trace 0.402, 0.427, 0.399 from t = 1, 20, 40 s;
  det 1.0000. |trace| < 2: the swing is pumped hard but at a rhythm that misses resonance, so neighbours stay bounded (largest stretch over
  58 s: e^2.27, not growing). Wild: e^78.7 over the same 58 s, 1.36 /s, matching its twins (1.32 /s).
- For the film: islands hold not because the road is flat but because it is bumped at a steady beat that does not resonate (a swing pushed
  off-beat). The sea's bumps come at no steady beat.

## 2. "Geometry alone predicts the chaos" (islands scene 11) — Confirmed overstated

- `islands.html:320`: the median ratio 0.997 and correlation 0.998 are computed over the 253 sea orbits only (`cha.map`).
- In two dimensions J″ + K J = 0 is the linearised motion across the path on the energy shell, rewritten (Casetti, Pettini, Cohen,
  Phys. Rep. 337 (2000), exact for two degrees of freedom). Equal rates confirm that the geometry code is right; they are not a prediction.

## 3. "290 kicks" (islands scene 5) — Confirmed wrong

- `tools/fig13/kaggle_topology.py:181`: `S = np.vstack([calm, wild, S])` with S from `section_starts`; the stored starts: exactly 2 have both
  angles 0 (the calm and wild kicks from hanging); all 290 have θ₁ = 0. So 2 kicks and 288 motions started on the strobe plane.

## 4. "The same two kicks as in the last film" (islands scene 1) — Confirmed wrong for the wild kick

- Earlier films (ellipse, dome, trajectory) start from crowd member 0 of `crowds.json`; the islands film from the exact ring point
  `kick(40, φ)`. Calm: |Δp| = 1.08e-3, paths stay within 0.1 rad for 60 s. Wild: |Δp| = 6.5e-4, paths more than 0.1 rad apart from t = 1.9 s.
- Command: `python3 notes/fig13/collection/islands-film/checks/p04_kicks.py`
- Fix: the combined film uses one start per kick and one integrator throughout.

## 5. "One more quantity is kept: every full turn of the lower rod carries the same action ∮p₂dθ₂" (islands scene 7) — Confirmed overstated

- `tools/fig13/kaggle_topology.py:112-114`: the code sums p₂ dθ₂ over each stretch in which θ₂ advances 2π. That stretch is not a closed loop
  in phase space (θ₁ and p₁ differ at its ends), so "∮" is wrong; it is a per-turn integral. It is nearly constant on the calm path
  (spread 0.4 %) because that motion is locked 1 : 1 (one lower-rod turn per upper-rod swing, 2.716 Hz both, point 1).
- The clean evidence of a second conserved quantity is the closed curve on the strobe (nearest-neighbour slope 0.99 against 0.5 for an area):
  the curve is a level line of that hidden quantity. The combined film says this, and shows the per-turn integral only as "nearly the same".

## 6. "calm: twins never part" (islands scene 13 label, `islands.html:265`) — Refuted for the minute shown, but "never" is too strong

- Calm twins' gap over 0–60 s (stored ln_twin): 1.2, 2.3, 1.6, 3.0, 1.3, 1.5 times the start at t = 1, 5, 10, 20, 40, 60 s; the largest over every
  stored row is 4.7 times (ln 1.54, `kaggle_islands_film_data.py` twin_ln_max; corrected 7 Dec: six sampled times had shown only 3.0); no trend
  (slope 0.0002 /s). Over 600 s the stored rate 0.010 /s means about 400 times the start (still 4e-6 rad from 1e-8). Say "stay together".

## 7. Units and the growth strip (islands scene 10) — Confirmed wrong

- `islands.html:172` labels K in "1/m²·J⁻¹". With M in kg m² = J s², ds² = 2(E − V) dθᵀ M dθ is in J² s², s in J s, K in (J s)⁻².
- `islands.html:174`: strip drawn to 10³² with no clip; the wild curves pass 32 decades at 54.6 s (twins) and 55.2 s (swing), end at 35.0 and
  34.4 decades. The twins are shrunk back every 120 steps; the curve is the accumulated stretch, not a distance. The film never said so.

## 8. Ellipse film: "The ellipse shrinks and turns" (scene 2) and "Only one thing is kept" (scene 4) — Confirmed wrong

- Area of the momentum ellipse relative to the hanging-straight one: (E − V)√det M / (E √det M₀), det M = 4/9 − cos²(θ₁−θ₂)/4 runs 7/36…4/9
  (`checks/pJ_algebra.py`, step 6). Calm path: 0.755…1.375, larger than the dashed ellipse 69 % of the time (height never above 9.8 J).
  Wild: 0.026…1.375, larger 22 % of the time.
- It never turns round; its long axis rocks between −22.5° and +22.5° from the p₁ axis (½ arctan(2C/(A − B)) = 22.5° exactly), set only by the
  fold angle θ₁ − θ₂, not by height. Height shrinks it; folding fattens it (up to 1.51 times).
- "Only one thing is kept" is false for the calm kick (point 5).

## 9. Dome film — Confirmed, three defects

- `dome.html:167`: "spin X" and "fold Y" are pure spin and pure fold only when the rods are in line (R fixed by R S(0) = the spin/fold matrix).
- `dome.html:200`: "dome covered in 60 s" is printed from the first frame of scene 5, before the minute is drawn.
- `trajectory.html:60` (the film the dome builds on): "Black on the map: the trajectory has a groove" — black means only that the twins did not
  part within the map's watch at its threshold. Not used in the combined film.

## 10. Holes (never defined on screen): p, φ, M, V, K; K used for both motion energy and curvature; the Jacobi metric not derived

- Design items, answered in the storyboard: T for motion energy, K only for curvature; every symbol defined where it first appears.
- The Jacobi metric, checked step by step: `python3 notes/fig13/collection/islands-film/checks/pJ_algebra.py` (all steps True):
  p = Mω; T = ½pᵀM⁻¹p; p·dq = 2T dt = √(2(E − V)) √(dqᵀM dq) on the shell, so the abbreviated action is ∫ds_J with ds_J² = 2(E − V) dqᵀM dq
  (Maupertuis: real paths make it stationary, they are the geodesics); ds_J = 2T dt; and pᵀg_J⁻¹p = 1: the breathing ellipse is the unit
  circle of the Jacobi metric. Highest V = 39.2 J < 40 J, so the metric never vanishes.

## 11. Wrong wording still in files — fixed 7 Dec

- `tools/fig13/kaggle_control.py` header: island B "swings and never turns over" → spins backwards; "the sea carries it for free" → costs time,
  not cheaper counting failures.
- `notes/fig13/bigstructure/state.md:188`: the "swings" line marked corrected (the history stays, flagged).
- `notes/fig13/runs/r2/control-40J.json` note: the 7.00 vs 9.51 comparison marked withdrawn.
- Check: `grep -rn -i "lower rod swings and\|never turns over\|for free;" tools/fig13 notes/fig13/runs` returns nothing.

## 12. Twin rates of the topology run use unwrapped angles — a known limitation, no film number affected

- `tools/fig13/kaggle_topology.py` measures the twin gap on unwrapped angles, as control v3 did. Over 600 s this reads island orbits up to
  0.04 /s instead of about 0.001–0.006 /s (control v4 test, wrapped: calm kick 0.0013 /s at 600 s and 0.0003 /s at 2400 s, the same for
  d0 = 1e-6 and 1e-8). Sea orbits read 0.88 /s and up, so the island/sea split (threshold 0.1 /s) stands. The combined film shows the
  island rates only as "near 0" (grey dots, scene 20) and its calm-twin numbers come from the 60 s film series, where the angles stay below
  about 1000 rad (rounding 2e-13 against an offset of 1e-8). Fix for any later topology run: the wrapped twin of control v4.
