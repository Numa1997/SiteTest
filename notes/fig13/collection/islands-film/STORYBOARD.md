# Storyboard: one pendulum, one minute, one ruler (the ellipse, the dome and the islands, combined)

7 December 2026. Combines "The breathing ellipse", "The fixed dome" and "Islands in a sea" (tools/fig13/gift/). Written after the
point-by-point verification in `VERIFICATION.md` (V1–V11 below). Every number shown is marked with its source: **V#** = verified there,
**D** = to be computed in the data step (step 2) from one start per kick and one integrator, never typed by hand.
Symbols, fixed for the whole film: θ₁, θ₂ angles of the upper and lower rod from straight down; ω = θ̇; p momenta; M mass matrix; V height
energy; **T motion energy** (the old films called it K); **K only for curvature**; E = 40 J; s Jacobi arc length.

## The thread (what the viewer should leave with)

The momentum ellipse of the first film, the dome of the second and the curved ground of the third are one object seen three ways: the
**Jacobi metric** g_J = 2(E − V)M. Its unit circle in momentum space is the breathing ellipse (V10); the dome makes that circle round; the real
paths are its straightest lines. Curvature makes neighbouring paths ride a swing. Islands are not flat ground: their swing is pushed hard but at
a steady beat that misses resonance; the sea pushes at no steady beat (V1). New insight against the three old films.

## Act I — The machine and its momenta (from the ellipse film, corrected)

| # | On screen | Kicker · title | Sentence | Number shown | s |
|---|---|---|---|---|---|
| 1 | The pendulum hanging, then lifted; θ₁, θ₂ drawn as arcs; a height bar | 1 · THE MACHINE · Two rods, two angles | Two uniform rods, 1 kg and 1 m each, angles from straight down. Height energy V = 14.7(1 − cos θ₁) + 4.9(1 − cos θ₂) J. | V at the pose; highest V = 39.2 J (V10) | 14 |
| 2 | The formula lines up line by line: L = ½ωᵀMω − V → p = Mω, with M written out | 2 · MOMENTA · What p₁ and p₂ are | The momenta are p = Mω. The coupling C cos(θ₁ − θ₂) lets one rod push the other. p₁ + p₂ is the whole pendulum's turning momentum about the pivot; p₂ the lower rod's about the elbow. | A = 4/3, B = 1/3, C = 1/2 kg m² (V10); the meaning of p₁ + p₂ and p₂: **D** (sympy check) | 18 |
| 3 | Momentum plane (p₁, p₂); the dashed ellipse T = 40 J with the rods straight; the kick angle φ drawn | 3 · THE KICK · Every 40 J kick | With the rods hanging straight, every kick of 40 J lies on this ellipse, T = ½pᵀM⁻¹p. A kick is one angle φ around it. | φ formula and inverse; calm φ 80.86°, wild φ 21.09° (**D**: one start each) | 14 |
| 4 | The moving ellipse ½pᵀM(θ)⁻¹p = E − V over the first seconds; two gauges: √(E − V) and the fold angle θ₁ − θ₂ | 4 · THE ELLIPSE BREATHES · Height shrinks it, folding rocks it | Height takes energy from motion, so the ellipse shrinks. Folding the rods changes M: the ellipse rocks by up to ±22.5° and grows up to 1.5 times. | calm area 0.755–1.375 of the dashed one, larger 69 % of the time; wild 0.026–1.375 (V8, redo on **D**) | 16 |
| 5 | A minute: both momentum points, each always on its own moving ellipse | 5 · ENERGY IS KEPT · On its ellipse, always | Neither point stays on the dashed ellipse, but each always sits on its moving one: motion plus height never changes. | energy drift over 60 s (**D**) | 14 |

## Act II — Making it round (from the dome film, corrected)

| # | On screen | Kicker · title | Sentence | Number shown | s |
|---|---|---|---|---|---|
| 6 | The moving ellipse turned into a circle by the map (X, Y) = R S(θ) p, S = (M⁻¹/2)^½; the map and its inverse written | 6 · ROUND MOMENTA · Axes that follow the shape | At each instant the momentum axes are re-drawn so that motion energy is X² + Y². Every moving ellipse becomes the same kind of circle. | X² + Y² − T residual (**D**); "spin/fold" said only for rods in line (V9) | 16 |
| 7 | Lift by Z = √V: the dome X² + Y² + Z² = 40 J | 7 · ADD THE HEIGHT · A dome that never moves | Height becomes a third axis. Each motion rides this one fixed dome; its rim is the kick ellipse made round. | radius √40 = 6.32 √J; highest reachable Z = √39.2 = 6.26 √J: a small cap is never reached (V10) | 15 |
| 8 | A minute of both motions on the dome; coverage counter appears only when the minute is complete | 8 · A MINUTE ON THE DOME · A band, or everywhere | The calm motion keeps to a band; the wild one wanders over most of the dome. | coverage of equal patches after 60 s (**D**) | 16 |

## Act III — The strobe: islands in a sea (from the islands film, corrected)

| # | On screen | Kicker · title | Sentence | Number shown | s |
|---|---|---|---|---|---|
| 9 | Strip θ₂ (0…2π, π at the centre) × p₂; one dot each time the upper rod passes the bottom moving right (θ₁ = 0, ω₁ > 0); zoom ×16 | 9 · A STROBE · One dot per swing | Each time the upper rod passes the bottom, we mark the lower rod's angle and momentum. The calm dots close into a small loop, the lower rod nearly upright. | within 4.5° of straight up; curve test slope 0.99 (**D**) | 18 |
| 10 | The wild dots spray | 10 · THE WILD KICK · The dots spray | The wild dots land everywhere and never close into a curve. | slope 0.53, an area gives 0.5 (**D**) | 12 |
| 11 | 2 kicks plus 288 motions started on the strobe itself | 11 · 290 MOTIONS · Islands in a sea | Two kicks and 288 motions started on the strobe, all at 40 J. Calm ones draw closed curves: islands. Wild ones fill the sea. | 37 island, 253 sea (V3) | 16 |
| 12 | Two islands labelled with a pendulum each: top, lower rod spinning forward; bottom, lower rod spinning backwards | 12 · TWO ISLANDS · Two steady spins | On the top island the lower rod spins forward; on the bottom one it spins backwards, in step with the upper rod. | turn rates (**D**: e.g. 2.716 turns/s calm, V1; bottom island about 2.6 turns/s backwards, to be recomputed) | 14 |
| 13 | The calm motion drawn on its doughnut; then its strobe loop as a cut through it | 13 · A SECOND RULE · Why the dots close | A calm motion keeps a second hidden quantity besides energy. Its dots lie on a level line of it, so they close into a curve. | per-turn ∫p₂dθ₂ nearly the same: 0.4 % calm, 33 % wild (V5; written ∫ per turn, not ∮) | 16 |

## Act IV — The Jacobi metric (new; the section Numa asked for)

| # | On screen | Kicker · title | Sentence | Number shown | s |
|---|---|---|---|---|---|
| 14 | Light bending through a lens whose glass is denser where the pendulum is fast | 14 · A LESSON FROM LIGHT · Paths that take the best route | Light picks the path whose travel is stationary. At fixed energy a pendulum does the same, if each step is weighed by how fast it may move there. | — | 16 |
| 15 | The derivation, one line at a time: p·dq = 2T dt = √(2(E − V)) √(dqᵀM dq) | 15 · MAUPERTUIS · The weight of a step | Along a real motion, momentum times step equals √(2(E − V)) times the step's length measured with M. That is the step's length on a new ruler. | sympy check, each line True (V10) | 20 |
| 16 | The angle torus (θ₁, θ₂) with the new ruler ds² = 2(E − V)dθᵀM dθ; the real path and the straightest line from the same start overlaid | 16 · THE JACOBI METRIC · The path is a straightest line | On this ruler the real path is a geodesic: the straightest line. The clock is recovered from dt = ds / (2(E − V)). | gap geodesic vs path over 10 s: 3.0e-5 rad (stored check; re-shown from **D**) | 18 |
| 17 | The breathing ellipse of scene 4 returns, now labelled as the ruler's unit circle; the dome of scene 7 beside it | 17 · ONE OBJECT · The ellipse was the ruler | The moving ellipse is the unit circle of this ruler in momentum space; the dome makes it round. Three films, one geometry. | pᵀg_J⁻¹p = 1 (V10) | 16 |

## Act V — Curvature and the swing (corrected; new mechanism)

| # | On screen | Kicker · title | Sentence | Number shown | s |
|---|---|---|---|---|---|
| 18 | Curvature map over the torus: blue domes, red saddles | 18 · DOMES AND SADDLES · How the ground bends | On a dome nearby straight lines close in; on a saddle they spread apart. | K from −21.4 to 1.12 (J s)⁻²; 43 % saddle (**D**, units V7) | 15 |
| 19 | Two neighbouring paths and the gap J between them | 19 · A SWING · Neighbours ride a swing | The gap obeys J″ + K J = 0, primes along s: a swing whose stiffness is the curvature under the path. | — | 16 |
| 20 | Rate from the swing against rate of real twins, 253 sea motions | 20 · A CHECK · Geometry and motion agree | In two dimensions this swing is the motion's own linear spread, rewritten. Measured, the two rates agree: the geometry is right. | median ratio 0.997, correlation 0.998, over the 253 sea motions (V2) | 15 |
| 21 | Calm: the path crosses saddles; its stiffness in real time beats at one note | 21 · WHY ISLANDS HOLD · A steady beat | The calm path is on saddles more than half the time, and its swing is pushed hard, but at one steady beat that misses resonance. | 57 % on saddles; stiffness −164…+265 s⁻²; 97 % of it at 2.716 Hz and harmonics; one-turn trace 0.40 (between −2 and 2: bounded) (V1) | 20 |
| 22 | Wild: the beat is noise; the swing grows; real twins part | 22 · WHY THE SEA SPREADS · No beat at all | The wild path's pushes come at no steady beat, so the swing grows and twins part. | 27 % in its strongest lines; e^78.7 over 58 s, 1.36 /s vs twins 1.32 /s (V1); strip clipped, "stretch accumulated" said (V7) | 16 |
| 23 | Side by side: doughnut and steady beat; whole sea and no beat | 23 · TWO KINDS OF MOTION · Beat or noise | Calm: a doughnut, two kept rules, a steady beat, twins stay together. Wild: one rule, no beat, the whole sea. | calm twins within 3× over the minute (V6) | 14 |

Total about 6 minutes. Long; the three old films were 49 + about 80 + 199 s.

## Not in this film (decided)

- Crossing the sea (the controller): verified to work (35 of 336 tries caught and held), but its run has two known defects (unwrapped
  angles in the hold test, energy drift) and no fixed control v4 yet. It gets its own film after v4, if Numa wants it.
- "Black on the map means a groove" (trajectory film): not used (V9).

## Withdrawn from the old films (must not appear)

"The ellipse shrinks and turns"; "only one thing is kept" for the calm kick; "290 kicks"; "the same two kicks as in the last film" (wild);
"∮p₂dθ₂"; "nothing pumps the swing" / "K barely moves"; "geometry alone predicts the chaos"; "twins never part"; K in "1/m²·J⁻¹"; the
coverage number before the minute ends; "spin/fold" axes at every pose; "the lower rod swings" (bottom island); K for motion energy.

## Step 2, the data (after Numa's yes on this storyboard)

One start per kick (one source of truth), one integrator, one data file for the whole film, written by one script, with its checks; stored in
R2 with an index in git; every **D** above read from it.

## As built (7 December 2026): `tools/fig13/gift/islands-combined.html`, "One pendulum, one ruler"

Built scene for scene from this storyboard (23 scenes, 365 s). Every **D** number is now read from `islands_combined.json`
(Kaggle `fig-13-islands-film-data` v2, 31/31 checks). Where the built film differs from the plan above:
- Title: "One pendulum, one ruler".
- Calm twins: largest gap over the minute 4.7 times the start (the plan's 3 came from six sampled times; corrected in VERIFICATION.md V6).
- Dome coverage after the full minute: calm 2.8 %, wild 82.6 % (the old dome film's 69 % came from a different wild start, V4).
- Curve test: slopes 0.944 (calm) and 0.495 (wild) with the data script's nearest-neighbour method (the old page's own method gave 0.99 / 0.53).
- Scene 12 shows the bottom island's own pendulum: lower rod −159.8 turns in 60 s, ω₂ never positive.
- Scene 14 (light) is a computed Snell ray through a schematic glass, labelled schematic on screen.
- Scenes 21–22 show the swing's stiffness in real time K·(2T)² over the first 3 s (the beat), not its spectrum; the spectral share is in the
  readout (97 % calm, 27 % wild).
- Readouts measured in the browser on every 10th frame: widest line 967 of 996 px.
