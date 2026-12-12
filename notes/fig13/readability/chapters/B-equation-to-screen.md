```
Appendix B · Equation to screen · Part 6
Draws on: page sections 12 and 37 ("Equation to screen"); the interface text of sections 5 ("Press Energy limits"),
          9 ("Change the pendulum, keep the question"), 11 (the plate), 35 (Run.prototype.ctrl, PEND.design()), 53 (the shape
          station); the stations #shapes (fig13/shapes.html), #catch (fig13/live-catch.html), #eye-live (fig13/eye-live.html);
          every figure on the page
Fixes: sec. 12's mirrored backward passes stated and derived (B.2.4); sec. 12's Poincaré-section definition left to
       chapter 4 (4:strobe), only the picture described here (parts.md conflict 10); interface text moved out of the
       physics: "Press Energy limits" (sec. 5), the shape station (secs. 9, 53), Run.prototype.ctrl and PEND.design()
       (sec. 35); apparatus symbols of notation.md used (t_trail, Δt_frame, Ξ, Ξ₀; ν, t_c, r_w, ω_w listed); every figure
       and station registered with its marks, axes, units and colour (B.6, anchor B:figures)
Provides anchors: B:figures (the register, B.6)
Notation added: none
Open: (1) the text beside the shape station (page, "Move the mass and the length freely") says 192 shapes were computed
      and that between the four lines the stored map "can be off by a factor of about 1.7"; the station itself (rebuilt
      8 December) says 17 × 17 grid shapes (285 of 289) plus the four lines, and blends four grid maps while a bar moves.
      The station's own text is the current one (Fact: both texts quoted in B.4); the page text is out of date.
      (2) notation.md gives t_c the unit s; on the page its τ_c is a screen position, τ = k·a with k in pixels per second.
      Here t_c is the time ago at the panel's centre, in s, drawn at k·t_c pixels. (3) The zoom figure (B.6, row 13) uses
      γ = 0.45 for its factor 1.37; chapter 19 measures 0.47 along χ and 0.40 along E: now said in row 13 (0.45 is a rounded
      value between them). (4) closed in the seam repair: notation.md now gives E_B = 410.38 J with V = 0 hanging (B.4).
      (5) notation.md's Δt_frame row says "time between two frames"; it is model time (code: the fade uses the model time
      advanced), to be aligned by the lead.
Cold read (12 Dec): Δt_frame is model time; the lever condition given with symbol and unit; code names (the design step, the
      phase machine) and the page path moved to Data note B.1; the coil current written without I (inertia); row 13 says
      which γ; check names moved to Data note B.2.
```

# Appendix B Equation to screen

## B.1 The picture

An instrument is only as honest as its legend. A barometer whose dial says "fair" and "stormy" but not "hPa" can be read,
but not checked. This appendix is the legend of every picture on the Fig. 13 page: what each mark is, which equation draws it,
its axes and units, and where the drawing differs from the model. The physics is in the chapters; here is only how it reaches
the screen. Every colour that encodes a parting time is the Fig. 13 scale of chapter 15 {15:scale} and is not described again.

## B.2 The sheet (page Fig. 13)

**A cell's place: the strike.** Each of the hundred cells is one strike of the hanging pendulum {2:sheet}. The small numbers
along the left edge are $p_2$ of each row, those along the bottom $p_1$ of each column, in kg·m²/s.

**A cell's drawing.** The path of that pendulum's tip {2:tip}, in metres, with the pin at the cell's centre; 2 m, the full
reach of the two rods, is 0.4 of the cell's shorter side. The button **Rods** draws the two rods themselves.

**The glow.** The map value $v$ for the strike at that point of the sheet (chapter 5), from 921 600 strikes, each with its
twin, watched 6.67 s; drawn from wine to rose, transparent where $v = 0$; "chaotic" means $v > 0.5$. This is not the parting-time
scale of chapter 15; it is the older, short-watch map.

**Press Energy limits** (interface text of page sec. 5). The button draws the curves of chapter 6 on the sheet: the green
ellipse is $K = 2U_2 = 9.8$ J (the pupil's edge), the yellow one $K = 2(U_1 + U_2) = 39.2$ J, both from the strike energy of
chapter 2 with the sliders' values; the dashed lines are the fold-through directions {9:fold} in their general form.

**The pinned pendulum.** The page opens with the butterfly's strike $(p_1, p_2) = (3.557, 12.211)$ kg·m²/s pinned; a tap on a
cell pins another. A ring marks the pinned strike. Dragging the ring strikes the pinned pendulum afresh at the strike under the
finger, about eleven times a second, anywhere on the sheet; a strike within 8 % of a cell of its centre takes that cell. The
panel shows the strike, $K$, the map's $v$ at that strike and the part of the eye it lies in, rewritten at most four times a
second. The small picture has three views:

1. **Tip path**: the pinned pendulum enlarged, with the last 3 s of its tip's path.
2. **Angles**: $\theta_2$ (up) against $\theta_1$ (across), each between −180° and +180°, hanging straight down in the middle.
   Left and right edges are the same line, as are top and bottom: the square is a torus cut open and laid flat. A rod that
   goes over the top leaves through one edge and returns through the opposite one. The path is kept from the moment of
   pinning.
3. **Section**: the strobe of chapter 4 {4:strobe}: one dot at $(\theta_2, p_2)$ each time the upper rod passes straight down,
   $\theta_1 = 0 \pmod{2\pi}$. The moment of passing is found inside one integration step of 1/4500 s by a straight line
   between the two states on either side. **Backward passes are mirrored**, see B.2.4.

**Zoom.** The sheet is a window on the plane of strikes. *Zoom +* (or a second tap on the pinned cell) halves its width and
height around the pinned strike; the cells are computed afresh for the new strikes. The glow behind is one stored picture with
a value every 0.056 kg·m²/s; zoomed in further, it shows its own grain and nothing new. With a mouse the window can be dragged.
*Whole* goes back and keeps the pin.

**Try this** (buttons): the energy limits; ten times closer around a chaotic strike, with the section; a closed rosette of
8 lobes; the butterfly of 24 turns; gravity off; a lower rod three times as heavy; the start values. Every parameter a button
changes is marked in the panel *Parameters*, which has a button back to the start values.

**Atlas.** The fourteen closed curves of the orbit hunt (chapter 12): ten closed rosettes and four butterflies. Choosing one
sets equal rods under $g = 9.8$ m/s², puts that strike on the centre of a cell, pins it, and shows 1 kg·m²/s of $p_2$ either
side, so the neighbours show how the curve opens when the strike is slightly off.

### B.2.4 Why backward passes are mirrored, and what that means

**Fact** (page sec. 12): a pass with the upper rod turning backwards ($\dot\theta_1 < 0$) is drawn at $(-\theta_2, -p_2)$.

**Derivation.** The energy (1.13) depends on the angles only through $\cos\theta_1$, $\cos\theta_2$ and $\cos(\theta_2 - \theta_1)$,
and on the momenta only through a quadratic form. So it is unchanged by the **mirror** $(\boldsymbol\theta, \mathbf p) \to
(-\boldsymbol\theta, -\mathbf p)$:

$$ H(-\boldsymbol\theta, -\mathbf p) = H(\boldsymbol\theta, \mathbf p) $$

Differentiate: $\partial H/\partial\mathbf p$ and $\partial H/\partial\boldsymbol\theta$ change sign under the
mirror. Hamilton's equations $\dot{\boldsymbol\theta} = \partial H/\partial\mathbf p$, $\dot{\mathbf p} = -\partial H/\partial\boldsymbol\theta$
therefore carry over: if $\mathbf z(t)$ is a motion, so is $-\mathbf z(t)$, with the same energy. A pass of $\mathbf z$ through
$\theta_1 = 0$ with $\dot\theta_1 < 0$ is a pass of $-\mathbf z$ through $\theta_1 = 0$ with $\dot\theta_1 > 0$, at
$(-\theta_2, -p_2)$.

**Meaning.** The picture is a strobe with $\dot\theta_1 > 0$ only, but it holds the forward passes of the motion *and* those of
its mirror image. For a motion that is its own mirror image (up to a time shift) nothing extra appears. For any other motion
the section overlays two motions: a torus and its mirror torus, or a closed orbit's dots and their mirror dots. A reader who
counts the dots of a closed orbit in the Section view should expect up to twice the dots of the one-sided strobe of
chapter 4. (Inference from the derivation.)

### B.2.5 Where drawing and model differ

- **The plate forgets; the model does not.** See B.3.
- **The sheet stops while it is off the screen**, and on a slow device it runs slower than real time rather than skipping steps,
  so the time $t$ under the figure is the model's time, not the clock's.
- **The colour of the paths is a logarithm of the exposure** (B.3).
- **The glow is 6.67 s of twins**, so a strike whose twins part only later counts as regular there.

## B.3 The plate (interface text of page sec. 11)

The hundred live pendulums are integrated with the classical fourth-order Runge–Kutta step of 1/4500 s {A:steps}. The tip
is recorded every fifth step, $4500/5 = 900$ points a second. Each short piece of path deposits light on the
pixels it crosses, the same amount per unit length, so a place the tip visits ten times is ten times as exposed: the
brightness counts passes, as on a long-exposure photograph. Call that exposure $\Xi$.

Every frame, the whole plate fades:

$$ \Xi \to \Xi\,e^{-\Delta t_{\text{frame}}/t_{\text{trail}}} , $$

where $\Delta t_{\text{frame}}$ is the model time advanced between two frames and $t_{\text{trail}}$ the plate's memory, 1.5 s
by default. On a slow device a frame advances less model time (B.2.5), and the plate fades by that model time, not by the
clock's. After
$t_{\text{trail}}$ of model time an old pass keeps $e^{-1} = 37\ \%$ of its light. The exposure becomes colour through

$$ \ln(1 + \Xi/\Xi_0) , $$

with a reference exposure $\Xi_0$: this keeps both faint single passes and bright crossings visible. The glow behind (B.2) was
computed once, offline, and is shown as an image under the plate.

## B.4 The stations

### The shape station (#shapes; interface text of page secs. 9 and 53)

**What it shows.** The parting-time map of one pendulum shape: across, the spin $X$; up, the fold $Y$ ({8:XY}, in the shape's own
units, energy $m_1 g l_1$); each pixel a strike; colour its parting time on {15:scale}, from 0.3 s to the end of the watch,
31.9 s, which is $100\sqrt{l_1/g}$; "not parted within 31.9 s" in its own colour.

**The controls.** Two bars, one for the mass ratio $\mu = m_2/m_1$ and one for the length ratio $\lambda = l_2/l_1$ (chapter
10), each from 1/4 to 4, and a small square in which one finger moves both. *Play* walks one of four lines through the
equal-rod pendulum: length only, mass only, both together, and "short heavy → long light" ($\mu\lambda = 1$).

**What was computed** (Fact: the station's own text). A grid of 17 × 17 shapes, $\mu$ and $\lambda$ in steps of a factor
$2^{1/4} = 1.19$, of which 285 of the 289 were computed (the run stopped at its time limit before four shapes
at $\mu = 4$); and four lines of 48 shapes each. Grid maps are 480 × 270 pixels, line maps 960 × 540. The marks on the bars and
the dots in the small square are the computed shapes.

**Where drawing and model differ.** While a bar moves, the shape asked for lies between four computed grid shapes, and the
picture is a **blend**: every pixel the weighted mean of the four stored colours there, the nearer map weighing more. A blend
is not a map, and a caption says so. When the finger lifts, the bars glide (0.26 s) to the nearest computed shape and the
picture becomes that stored map, pixel for pixel.

**The text beside it** was rewritten on 12 December 2026 from the station's own text above (477 shapes, the 17 × 17 grid and the four lines; a blend while moving, the stored map at rest). The earlier text gave 192 shapes and a gap of "a factor of about 1.7"; both described an earlier station.

**The two fixed figures of page sec. 9** are listed in B.6 (rows 15 and 16).

### The catch station (#catch; page sec. 37 and the program of sec. 35)

**What each drawn thing is** (Fact: page sec. 37).

- **The rods**: $\theta_1, \theta_2$ of the live run. The pen at the tip draws $x = l(\sin\theta_1 + \sin\theta_2)$,
  $h = -l(\cos\theta_1 + \cos\theta_2)$ ({2:tip}; $h$ is height, negative below the pin). The trail is the last
  0.8 s while the pendulum is free or being searched for, the last two laps once caught.
- **The motor**: six stator coils glow in proportion to the size of the current, $|\tau|/k_t$. The motor constant $k_t = 2.5$ N·m/A
  is assumed (a direct-drive torque motor; 60 N·m at 24 A); it is not part of the model, which takes the torque $\tau$ as
  given (chapter 14). The four rotor magnets turn with $\theta_1$. The arc beside the motor is $\tau$, its length
  $|\tau|/(60\ \mathrm{N\,m})$ of a full arc.
- **The faint butterfly** is the target $\mathbf z_B(t)$; it fades once the pendulum is held.
- **Energy** is the bar of $H$; its mark is the butterfly's energy $E_B = 410.38$ J. (Since 12 December 2026 the station shows energies counted from hanging still, as this story does: 410.4 J. Before, it wrote 390.78 J: that is the same energy with the height energy counted from the pin, $V = -19.6$ J hanging, as page sec. 38's own problem shows. With $V = 0$ hanging, the zero of this story, $E_B = K = 410.38$ J for the strike (3.557, 12.211) kg·m²/s.) **Distance** is $d_B(\mathbf z)$, shown from the waiting phase on.
- **The clock**: the free pendulum at real speed; the motor at work and the butterfly at half speed (the butterfly's lower rod
  turns nine times a second); a new try after a miss at double speed. The physics does not change with the clock, only what
  one second of film shows.

**The program** (interface text of page sec. 35; the physics of each law is in chapter 14). The **design step** runs once
before the film starts, about 0.1 s in the browser: it integrates the butterfly from its strike and stores its 2401 states; obtains
each one-step map $\Phi_n$ and torque column $\mathbf b_n$ by central differences of one control step ($10^{-6}$ in the state,
$10^{-3}$ N·m in the torque); runs the Riccati recursion around the lap until $\Pi_n$ changes by less than $10^{-9}$ of itself
in a lap; keeps the $N_{\text{lap}} = 2400$ gain rows $\Gamma_n$.

The **phase machine** has five phases (page Fig. 1 of sec. 35; register row 18). It is stepped every control step of
$t_{\text{lap}}/2400 = 1.108$ ms, with the torque held over the step and integrated by four Runge–Kutta sub-steps of
0.277 ms:

| Phase | Torque | Leaves when |
|---|---|---|
| 1 chaos | motor off | the reader presses *Catch it* or taps a pattern → 2 |
| 2 pump | pump-and-steer law (chapter 14) | $|E - E_B| < 5$ J and $|L_{\text{reach}} - L_{\text{reach},B}| < 3$ kg·m²/s, with $L_{\text{reach},B} = 15.77$ kg·m²/s (chapter 14) → 3 |
| 3 wait | motor off; $d_B$ watched | $d_B < 0.6$ → 4; 12 s with nothing near → miss |
| 4 catch, hold | $\tau_n = -\Gamma_n\,\delta\mathbf z_n$ around the nearest point of the butterfly or its mirror | $d_B > 1$ (slip) → miss; held until *Let go* → 5 |
| 5 let go | motor off | |

A miss drains the energy to 60 J on the page's zero (79.6 J with $V = 0$ hanging) with the same pump law, lets chaos scramble the state, and tries again. The torque is always
clipped to ±60 N·m. The film's clock asks for the state at its own time and the run integrates just ahead of it (0.15 s),
so the motion is computed as one watches, never recorded.

### The disc-map station (#eye-live)

Figure 20.2 of chapter 20. The station is a player of a finished recording: *Play*/*Pause*, speed real time, 10 or 100 times
faster (pendulum seconds per second), *Restart* from 0 s; a clock in pendulum seconds. Across, the spin of the strike; up, its
fold {8:XY}, out to 600 J. Colour by {15:scale}, black not parted. Nothing is computed; every colour comes from the stored
parting step.

### The films panel

The films of the page play in one panel; each film is registered in B.6 with its figure. Film 1 of the panel (the gift) writes the strike's energy as 390.8 J, counted from the pin; this note counts
from both rods hanging still, which gives 410.4 J for the same strike, 19.6 J more.

## B.5 Apparatus symbols

These letters belong to the drawing, not to the physics (notation.md, "Apparatus only").

| Symbol | Meaning | Unit | Used in |
|---|---|---|---|
| $t_{\text{trail}}$ | memory of the plate, 1.5 s by default | s | B.3 |
| $\Delta t_{\text{frame}}$ | model time advanced between two frames | s | B.3 |
| $\Xi$, $\Xi_0$ | exposure of the plate (passes counted) and its reference | 1 | B.3 |
| $\nu$ | turning angle of a view in the butterfly dashboard | rad | chapter 13, dashboard box |
| $t_c$ | time ago at the centre of a dashboard panel (drawn $k\,t_c$ pixels from the edge, $k$ in pixels per second) | s | chapter 13, dashboard box |
| $r_w$, $\omega_w$ | radius and angular rate of the drawing wheel | m, rad/s | chapter 13, dashboard box |

## B.6 Register of figures and stations

`% anchor B:figures`

The chapter column says where each picture belongs in the rewritten story; it follows the section-to-chapter table of
parts.md (Inference where a figure sits outside a numbered section). The numbers in brackets are lines of the page's
source (Data note B.1).

| # | Page figure (line) | Chapter | Marks | Axes and units | Colour |
|---|---|---|---|---|---|
| 1 | Fig. 13, the sheet (432) | 2; B.2 | one tip path per cell; ring = pinned strike; Energy-limit ellipses and dashed fold lines on request | across $p_1$, up $p_2$, kg·m²/s; tip paths in m (2 m = 0.4 cell) | glow $v$, wine to rose (B.2) |
| 2 | One strike, one point (588) | 2 | the strike as two numbers, $p_2$ and $p_1 + p_2$ | sketch | — |
| 3 | How the eye is built (591) | 5, 6 | the eye from the stored map; live re-measurement of two strikes beside the map's value | the same map as the sheet (row 1); the explainer's own axes not checked here | $v$, "chaotic" $v > 0.5$ |
| 4 | The air-hockey table (613) | 9 | weight (blue) and air cushion (gold) cancel; blows in the table's plane | sketch | — |
| 5 | The tie (630) | 7 | arrows: horizontal velocities of elbow and tip after three strikes | sketch | — |
| 6 | The bend and the overall direction (636) | 8 | the bend $\Delta$ and the overall direction; spin and fold motions with elbow and tip speeds | sketch | — |
| 7 | Twelve strikes of 20 J (642) | 8 | gold: pure spin; blue: pure fold | left: $p_1$, $p_2$; right: $X$, $Y$ in √J | — |
| 8 | Three views of the eye (645) | 8 | "As struck", "Spin and fold" (map watched 26.67 s), "Unrolled" (whole sheet, 6.67 s) | $p_1, p_2$ in kg·m²/s; $X, Y$ in √J | $v$ |
| 9 | Three moves (660) | 8 | grey: the old $p_1, p_2$ grid carried along; wine: the 9.8 and 39.2 J energies; dashed gold and blue: spin and fold directions | the plane of strikes | — |
| 10 | Two strikers (682) | 8 | hammer at 16/11 of a rod length below the pin (pure spin); motor at the elbow (pure fold); right: a machine with no tie | sketch | — |
| 11 | The elbow's valley (696), page Figure 8.1 (1107) | 9 | the floor $L^2/2I(\Delta)$ in units of $X^2$: 1 straight, 4 folded; strikes 55° (swings, turns back at ±142°) and 65° (folds through) from pure spin | across $\Delta$, rad; up energy / $X^2$ | — |
| 12 | Where closed orbits live (725) | 12 | lines where the lower rod's angle at a pass changes sign; small rings = the 228 motions of the catalogue; lines drawn wider than they are | across $p_1$ ±35.56, up $p_2$ ±20, kg·m²/s | stability from one lap of the linearised motion; its marks are in the page's legend, not described here |
| 13 | Zoom into the border (744) | 19 | successive zooms; the factor 1.37 is $2^{0.45}$, with 0.45 a rounded value between chapter 19's two measured exponents, 0.47 along $\chi$ and 0.40 along $E$ | as row 12 | $v$ |
| 14 | The catalogue viewer (763) | 12 | one closed drawing at a time with its facts | tip path, m | — |
| 15 | Change the pendulum, keep the question (798) | 10 | circles: the three energies $\mu\lambda$, $1 + 2\mu$ (dashed), $1 + 2\mu + \mu\lambda$, in $m_1 g l_1$; two lines at $\pm\chi_s$, $\cos^2\chi_s = I_f/I_s$ | $X$ across, $Y$ up, in $\sqrt{m_1 g l_1}$; each window reaches 16 times the top energy at its edge | $v$; watch in units of $\sqrt{l_1/g}$, 20.87 = 6.67 s |
| 16 | Why the units seem to matter (813) | 10 | ellipses at $mgl$, $3mgl$ (dashed), $4mgl$; blue: the fold-through lines | across $p_1$ ±35.56, up $p_2$ ±20, kg·m²/s | $v$, watch 6.67 s |
| 17 | The shape station (#shapes) | 10 | B.4 | $X$, $Y$ in the shape's units | {15:scale}, watch 31.9 s |
| 18 | The phases of the catch program (1514, page "Fig. 1" of sec. 35) | 14; B.4 | five phases; arrows carry the condition that changes the phase | diagram | — |
| 19 | The catch station (#catch) | 14; B.4 | B.4 | pendulum in m; torque arc $|\tau|/60$ N·m | — |
| 20 | Page Figure 42.1 (1655) | 15 | the window map's share parted against the watch length | across $t_w$, s; up share, % | — |
| 21 | Film 14, "One kick, one map, one book", 6:22 (1666) | 15, 16 | a clock hand sweeps 0.3 to 958 s; a strobe makes a section; the map stands up as a wall | as the window map | {15:scale} |
| 22 | Film 13, "A ruler for the pendulum", 9:03 (1741) | 17 | the machine, the breathing ellipse, the fixed dome, the strobe islands, the Jacobi ruler | various, labelled on screen | — |
| 23 | Page Figure 50.1 (1758) | 18, as Figure 18.1 | dots with standard errors; wine line: fit (18.4); dashed: $1/E$ | across $E$, J, log; up $\chi_w$, degrees, log | — |
| 24 | Page Figure 53.1 (1803) | 10 | share parted within 31.9 s on each of the 48 maps of the $\mu\lambda = 1$ line; dashed: equal rods | across the shape parameter (log), up share, % | — |
| 25 | Page Figure 53.2, film of the $\mu\lambda = 1$ line, 43 s (1870) | 10 | each shape beside its map; between stored maps a cross-fade (a blend, not a map) | $X$, $Y$ | {15:scale}, watch 31.9 s |
| 26 | Page Figure 54.1 (1892) | 20, as Figure 20.1 | cumulative share; dashed at 958 s and 2000 s | across $t$, s, log; up share, % | — |
| 27 | Play the hour back (#eye-live) | 20, as Figure 20.2 | B.4 | $X$, $Y$ in √J, to 600 J | {15:scale}, black not parted |
| 28 | Page Figure 54.2 (1918) | 20, as Figure 20.3 | the middle of the disc map at 3900 s | $X$, $Y$ in √J | {15:scale} |
| 29 | Page Figure 54.3, film "The eye, in time", 3:15 (1923) | 20, as Figure 20.4 | 17 scenes; scenes 13 to 17 in 3-D, height $1/t^*$ in partings per second, up = faster | $X$, $Y$ in √J; height 1/s | {15:scale} |

Not on the list: the butterfly dashboard and the other "Inside Fig. 13" pieces (wheel, turning, bell, dive), which chapter 13's
dashboard box owns, and the films panel's other films, which are registered with the chapters that show them.

### Data and checks

B.1 Page text: `public/simulations/momentum-spirographs.html` at main 8d81caa, sections 5, 9, 11, 12, 35, 37, 53; figure lines
as in B.6 refer to this file. The design step is `PEND.design()`, the phase machine `Run.prototype.ctrl`, both in
`fig13/pendulum.js`. The plate's fade: `momentum-spirographs.html` near line 2098 (`decay *= Math.exp(-sec / tau)`, `sec` the
model time advanced) and line 2157 (`Math.exp(-m.n * H / tau)`); the slow-device rule in `request(dt)` (line 2159). Stations: `public/simulations/fig13/shapes.html`, `fig13/live-catch.html`, `fig13/eye-live.html` (visible text
and their head comments). The glow map: `tools/fig13/chaos_map.py` (921 600 twin pairs, 16 000 steps each). The catch program:
`Run.prototype.ctrl` in `fig13/pendulum.js`, `catch_anywhere` in `butterfly_control.py`. The shape maps' colour: R2
`data/fig13/scale-tests/2026-12-08/fig13-scale-v2.json`.

B.2 Algebra and arithmetic: `part6_checks.py` (output `part6_checks.out.txt`, 0 failures): `B.mirror` (the mirror invariance
of the equal-rod energy, symbolically), `B.trace` (B.2.4), `B.plate` (900 points a second), `B.watch` (31.9 s, 6.67 s),
`B.grid` ($2^{1/4}$), `B.pen` (the pen), `B.ctrl` (1.108 ms, 0.277 ms), `B.EB`, `B.zoom` ($2^{0.45}$), `B.circles` (row 15).

### Sources used

- None beyond the page and the code: this appendix describes the apparatus. The mirror symmetry is derived here from the
  energy (1.13); chapter 1 owns the fact.
