# Storyboard: "How long until the twins part?" (Fig. 13, divergence-time fractal)

Film: `tools/fig13/gift/fractal-time.html`, 1920 × 1080, 30 frames a second, 16 scenes, 139 s. No sound.
Layout: the picture on the left (1080 × 1080 square window onto the plane of kicks), captions and readout on the right (760 px column).
Every picture of the map is read from the Kaggle arrays (painted by `render_fractal_time.py`); nothing is drawn from guesswork.
Numbers in [brackets] are filled in from the run's measurements before the build; the film's checks compare each with its file.

| # | Kicker | Title | On screen, what moves | Sentence the viewer reads | Readout | s |
|---|---|---|---|---|---|---|
| 1 | 1 · ONE KICK | A pendulum, struck once | Two equal rods hang still; a kick (p₁, p₂) = ([ex. kick]) arrives as two arrows on the rods; it swings. | Two rods, one metre and one kilogram each, hang from a pin. We give them a single kick and let go. | `kick p₁ = …, p₂ = … kg·m²/s · energy … J` | 8 |
| 2 | 2 · ITS TWIN | The same kick, a hair apart | A second, translucent pendulum starts with the upper rod turned 0.0001 rad; both swing together. | Its twin gets the same kick, but its upper rod starts turned by a ten-thousandth of a radian: a hair no eye can see. | `twin offset 1e-4 rad · time t` | 8 |
| 3 | 3 · THE GAP | How far apart they are | Under the pendulums, a graph of the gap d(t) on a log scale grows from 1e-4; a line at 0.1; where it crosses, t* is marked and the pendulums visibly differ. | We measure how far apart the two are, in angle and momentum together. When the gap reaches 0.1, we say the twins have parted. | `gap d = … · t* = … s = … units` | 11 |
| 4 | 4 · A CALM KICK | Some twins never part | A second example kick, gentler; its gap stays near 1e-4 … 1e-3 for the whole 31.94 s; label "never". | A gentler kick makes the two swing side by side for the whole watch of 31.94 seconds. Its twins never part. | `gap stays below … · never` | 9 |
| 5 | 5 · ONE POINT | Each kick becomes a dot | The two example kicks shrink into dots on the plane of kicks (p₁ across, p₂ up), coloured by the bar: cream = parts early, wine = parts late, night = never. | Every kick is one point of a plane. We colour it by how long its twins took to part. | colour bar 1.2 s … 31.94 s, never | 8 |
| 6 | 6 · THE WHOLE MAP | Two million kicks | The whole map (1920 × 1080 kicks, ±35.56 × ±20 kg·m²/s) fills in row by row, then rests. | Here are 2,073,600 kicks at once. Dark kicks never part; bright ones part within a few seconds. | `never parts: [..] % · median t*: [..] s` | 11 |
| 7 | 7 · THE EYE | Where chaos begins | Camera moves into the eye (±14.4 × ±8.1); its 3840 × 2160 picture fades in; energy circles 9.8, 29.4, 39.2 J drawn from the formula K = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂². | Near the centre the kicks are too weak to send a rod over the top, and nothing parts. Past 9.8 joules, colour floods in. | `never parts: [..] % of the eye` | 10 |
| 8–13 | 8 · ZOOM 1 … 13 · ZOOM 6 | Closer, and closer again | Continuous dive into the six nested zoom windows (widths 8, 1, 1/8, 1/64, 1/512, 1/4096 kg·m²/s), each about 8 times closer; gold frame marks the next window before each move. | Zoom 1: "Dark tongues of calm kicks reach into a sea of quick partings." Zoom 2: "The edge of each tongue is made of thinner tongues." Zoom 3: "And their edges again." Zoom 4: "Late partings, dark wine, crowd along every edge." Zoom 5: "The window is now two thousandths of a unit wide." Zoom 6: "291,271 times closer than the whole map, and the border is still ragged." | `width … kg·m²/s · … × closer · never [..] %` | 6 × 7 = 42 |
| 14 | 14 · IS IT A FRACTAL? | Measured, not guessed | The deepest picture stays; three numbers appear with their small plots: box count N(s) against s, uncertain share f(ε) against ε, the fat-fractal fit. | We count how much of the picture lies near the border at every scale. The border has dimension [D], and it [does / does not] keep a fat core μ(0) = [..]. | `box dimension [..] · uncertainty exponent [..] · μ(0) = [..], β = [..]` | 12 |
| 15 | 15 · WATCH LONGER | The picture grows with time | The eye at T_max = 10, 30, 100 units (3.19, 9.58, 31.94 s) side by side, then cross-fading; never-share falls. | Watch only ten units and most of the eye looks calm. Watch a hundred and the late partings fill in its border. | `T_max 10 / 30 / 100 units: never [..] / [..] / [..] %` | 10 |
| 16 | 16 · WHO DID THIS FIRST | Earlier pictures of this kind | Names and one-line descriptions (from `sources.md`): J. S. Heyl, preprint, UBC 2008 (same two rods, starting angles at rest, time to first flip, fat fractal μ(0) ≈ 0.057); C. M. Bender, J. Feinberg, D. W. Hook, D. J. Weir, Pramana 2009 (point masses, symplectic Gauss–Legendre, then complex phase space); J. P. Parker, D. Goluskin, G. M. Vasil, Chaos 2021 (flip times to t = 100, proofs that some starts cannot flip before t = 6); 2swap, 2025 (the kick map and the twin measure). | Heyl coloured starting angles by the time until a rod first flips over. 2swap drew the plane of kicks by how far twins drift. New here: the time at which the twins part. | credits | 10 |

Total: 8 + 8 + 11 + 9 + 8 + 11 + 10 + 42 + 12 + 10 + 9 = 139 s. (Close to the asked 2 min; scenes 1–2 can be cut to 7 s each.)

Rules the text keeps: full sentences, teaching voice; every number computed or read from the run's files; never "without gravity".
At the map's corners the kick's energy is 4,283.6 J, so gravity's largest possible share, 39.2 J, is 0.92 % of it; scene 6 says so
if hard kicks are mentioned.

Checks the film carries: each map picture's never-share read back from its pixels equals the stored share; the example kick's t*
in the page equals the Kaggle value for that pixel; the zoom windows nest; magnification 291,271; reading time of every scene;
energy circles from the formula, at 9.8, 29.4 and 39.2 J.
