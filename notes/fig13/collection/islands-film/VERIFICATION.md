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
