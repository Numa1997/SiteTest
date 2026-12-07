# As built: "A ruler for the pendulum" (`tools/fig13/gift/ruler.html`), 7–8 December 2026

The rework after Numa rejected "One pendulum, one ruler". Numa asked to see nothing before the film, so this storyboard is the record, written
from the page itself. Rules followed: one step per scene (no limit on scenes), the algebra computed on the pendulum with its own numbers, the
Jacobi metric worked through on one real step (scenes 23–31), an example before the many, every correction of `VERIFICATION.md` carried.
40 scenes, 543 s. Data: `notes/fig13/runs/r2/islands-film-data-v4.json` (Kaggle `fig-13-islands-film-data` v4, 37/37 checks).

| # | Kicker | Title | Sentence on screen | s |
|---|---|---|---|---|
| 1 | THE MACHINE | Two rods and one kick | Two equal rods, each 1 kg and 1 m long, hang from a pivot. One kick sets them moving. Nothing pushes them afterwards. | 9 |
| 2 | THE POSE | Where it is: two angles | Each rod’s angle is measured from straight down: θ₁ for the upper rod, θ₂ for the lower. Two numbers fix the pose. | 9 |
| 3 | THE SPEEDS | How it moves: two speeds | Each angle changes at its own rate, ω₁ and ω₂, in radians per second. Pose and speeds together are the whole state. | 9 |
| 4 | HEIGHT ENERGY | Height stores energy | Lifting the rods costs energy. The upper rod’s angle lifts both rods, so it counts three times as much as the lower rod’s. | 13 |
| 5 | MOTION ENERGY | Motion carries energy | Each rod’s turning carries energy, and a third term ties them together: when both turn, each drags the other. | 14 |
| 6 | ENERGY IS KEPT | The sum never changes | As the pendulum moves, energy flows between motion and height. Their sum stays at the 40 J the kick gave. | 13 |
| 7 | MOMENTUM | How hard each angle is carried | Each angle has a momentum. It mixes both speeds, because the rods are tied. Motion energy is half of momentum times speed, summed. | 14 |
| 8 | THE MOMENTUM PLANE | One point for the momenta | Plot p₁ across and p₂ up. The pendulum’s two momenta are now one moving point. | 12 |
| 9 | ALLOWED MOMENTA | Where the point may be | Freeze the pose. Its height energy is fixed, so the motion energy must be the rest of the 40 J. The momenta with that energy form an ellipse. | 14 |
| 10 | THE KICK | Every kick of 40 J | At the start the rods hang straight, and no energy is height. Every possible 40 J kick is a point on this ellipse. We follow two. | 13 |
| 11 | THE ELLIPSE BREATHES | Height shrinks it, folding rocks it | Rising rods take energy from motion, so the ellipse shrinks. Folding the rods changes how they drag each other, so it rocks and can grow. | 16 |
| 12 | A MINUTE | Tidy, or a scribble | Over a minute the blue point repeats a tidy figure. The pink point scribbles everywhere. Each sits on its own moving ellipse at every instant. | 13 |
| 13 | ROUND MOMENTA | Make the ellipse a circle | Rewind. Stretch and turn the momentum plane until the moving ellipse is a circle. In the new axes X and Y, motion energy is simply X² + Y². | 14 |
| 14 | ONE PICTURE | The circle breathes with height | The circle’s radius squared is the motion energy: 40 J minus the height. High pose, small circle. Both kicks now share one picture. | 13 |
| 15 | ADD THE HEIGHT | A dome that never moves | Raise each point by Z, the square root of its height energy. Then X² + Y² + Z² is always 40 J: both points ride one fixed dome. | 14 |
| 16 | A MINUTE ON THE DOME | A band, or everywhere | Blue keeps to a thin band. Pink wanders over most of the dome. Something holds blue in. | 15 |
| 17 | A STROBE | One dot per flash | Flash a light each time the upper rod passes straight down, moving right. At each flash, mark the lower rod’s angle and its momentum. | 14 |
| 18 | A CLOSED LOOP | The dots close a loop | Flash for ten minutes: ${NUM.calmHits} dots. Every one lands on the same closed loop, with the lower rod within ${NUM.upDev}° of straight up. | 14 |
| 19 | THE PINK KICK | Its dots spray | The pink kick’s dots land all over the strip and never close into a curve. | 12 |
| 20 | MANY MOTIONS | Islands in a sea | Two kicks and ${NUM.nStrobe} more motions, all at 40 J. Tidy ones draw closed curves: islands. Wild ones fill the sea between them. | 15 |
| 21 | TWO ISLANDS | Two steady spins | On the top island the lower rod spins forward. On the bottom island it spins backwards, in step with the upper rod. | 13 |
| 22 | THE DOUGHNUT | Why the dots close | The blue motion winds around one doughnut in its space of states and never leaves it. The strobe cuts the doughnut in a ring. | 15 |
| 23 | A MAP OF POSES | The motion as a path | Now set the momenta aside. Put θ₁ across and θ₂ up: every pose is a point, and the motion draws a path. | 13 |
| 24 | A QUESTION | Why this path? | Take two poses on the path, A and B. Countless lines join them. At 40 J the pendulum takes just this one. What singles it out? | 13 |
| 25 | ONE STEP | The action of a step | Follow the pendulum from A for a hundredth of a second. Multiply each momentum by the change of its angle, and add. This is the step’s action. | 14 |
| 26 | THE SAME NUMBER | From shape and place alone | Measure the step’s plain length with the masses M. Multiply by a weight set by the pose alone. The product is the very same action. | 15 |
| 27 | A RULER | Action is a length | So a path’s action is its length on a ruler that changes from pose to pose. No clock appears in it: only the path’s shape and place. | 13 |
| 28 | THE RULER, DRAWN | Small where the pendulum is fast | Each small ellipse holds all the steps of one ruler length. Low poses move fast: their ellipses are small, so each step there counts for more. | 14 |
| 29 | THE TEST | Bend the path, and it grows | Measure the real path from A to B on this ruler. Then bend it any way. Every bent path is longer: the real path is the shortest. | 17 |
| 30 | STRAIGHT ON | The pendulum goes straight | Start at A along the path and keep going straight on the ruler. That line, computed from the ruler alone, retraces the real motion. | 14 |
| 31 | ONE OBJECT | Three pictures of one ruler | The moving ellipse, the breathing circle and the ruler’s small ellipse are one thing, the masses and the motion energy, seen three ways. | 16 |
| 32 | NEIGHBOURS | Beside the blue path | Start nine pendulums at one pose with the same energy, aimed ${NUM.fanDeg}° apart. On the map their paths stay in one narrow ribbon. | 13 |
| 33 | NEIGHBOURS | Beside the pink path | Do the same on the pink path. Within a second the nine paths part company and scatter over the map. | 12 |
| 34 | CURVED GROUND | Domes and saddles | The ruler makes the map curved. On dome-like ground, blue, straight lines lean together. On saddle-like ground, red, they lean apart. | 13 |
| 35 | THE GAP | The gap is a swing | Call the gap between two neighbours J. Along the path it obeys J″ = −K·J: a swing whose spring is the curvature underfoot. | 14 |
| 36 | A CHECK | Checked on every sea motion | For all ${NUM.nSea} sea motions, the growth rate of this swing matches the rate at which real twins part. The geometry is right. | 13 |
| 37 | BLUE’S SPRING | It beats steadily | Under the blue path the spring swings between stiff and negative. But it repeats exactly, once for every turn of the lower rod. | 15 |
| 38 | BLUE’S SWING | It only turns | Plot the gap against its rate of change. Each beat turns the swing by about ${NUM.turnDeg}°, never a half or full turn, so pushes never add up. | 16 |
| 39 | PINK’S SWING | It is thrown outward | Under the pink path the spring jumps with no steady beat. The swing is thrown outward again and again: the gap grows ${NUM.wildGrow} in eight seconds. | 15 |
| 40 | WHAT HELD BLUE IN | A swing that only turns | Blue’s band on the dome, its closed loop and its doughnut go with one fact: its neighbours ride a swing that only turns. Pink’s is thrown out. | 15 |

## What is computed on screen (by the page, from the stored state, with the formula shown)
- Scene 4: V = 14.7(1 − cos θ₁) + 4.9(1 − cos θ₂) with the frozen pose's angles. Scene 5: T from the speeds, term by term. Scene 7: p₁, p₂ and T = ½(p₁ω₁ + p₂ω₂).
- Scene 9: T = 40 − V and the ellipse of momenta with that energy. Scene 13: the matrix S that makes it round. Scenes 14–15: radius² = 40 − V; X² + Y² + Z² = 40.
- Scene 25: the action of one real step, p·dθ. Scene 26: the same number as weight √(2(40 − V)) × plain length √(dθᵀM dθ). Scene 27: the ruler ds² = 2(40 − V) dθᵀM dθ.
- Scene 29: the real path's length on the ruler against 380 bent copies (none shorter). Scene 30: the straight line of the ruler retraces the motion.
- Scene 38: the swing's portrait (gap against its rate of change): about 78° per beat. Scene 39: the largest gap so far, pink against blue.

## Tests run before rendering
- 57 page checks pass (stored-notebook checks, the page's own recomputation of V, T, p, X, Y, the step identity, the lengths, the curvature).
- Readout lines measured on every 5th frame: none wider than the column (widest 983 of 996 px). Algebra drawn on the canvas: right-most edge 963 of 1024 px.
- Every caption at most 28 words and on screen long enough to read. Stills of all 40 scenes looked at.
