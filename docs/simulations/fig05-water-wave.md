# Fig. 5 · Circular Water Waves

| | |
|---|---|
| Page | [public/simulations/water-wave.html](../../public/simulations/water-wave.html) (893 lines, 164 715 bytes) |
| Walkthrough | [public/scripts/walk/water.js](../../public/scripts/walk/water.js) (216 lines, 12 steps, key `water`) |
| Thumbnail | [public/images/sims/water-wave.webp](../../public/images/sims/water-wave.webp) (800 × 500 px, 15.0 kB) |
| Catalog entry | [public/scripts/catalog.js#L115](../../public/scripts/catalog.js#L115) (lines 115–131, `id: 'water-wave'`, `fig: 5`) |

The reader sees a cross-section of deep water under a travelling wave: a burgundy surface line, a rose tint under it, and rows
of dots, one row per depth layer, each dot a parcel of water running round its own circle. The middle column of parcels is drawn larger and
in burgundy, with a line from each orbit centre to its parcel, so the reader can follow one vertical line of water from the
surface down. The side panel sets the amplitude, wavelength
and frequency, the number of parcels per layer and of layers, and two switches: the orbits and the deep-water law
$\omega^2 = gk$. Four readouts give the phase speed, the period,
the steepness and the size of the deepest orbit. Below the figure
come the lecture note and the walkthrough "From symbols to code".

In this page, "px" without a qualifier means a pixel of the drawn field, with 100 px = 1 m; "css px" means a screen pixel of the canvas.

## The physics in one picture

**Everyday picture.** A gull resting on the swell rises, slides forward, sinks into the trough, slides back, and ends almost
where it started. A diver a few metres down hardly feels short chop but still feels a long swell. After a distant storm the
long waves arrive first. The lecture note opens with these three facts (Section 01).

**Model.** Water is incompressible, has no friction and does not spin; the wave is small ($ak \ll 1$, linear or Airy theory);
the water is deep; gravity and pressure are the only forces (Section 02). The note derives Laplace's equation for the velocity potential
(Section 03), the three boundary conditions (Section 04), the dispersion relation $\omega^2 = gk$ (Section 05), the circular
orbits that shrink as $e^{kz}$ (Section 06) and the Stokes drift that linear theory hides (Section 07). The page itself
shows only the end results, read from the stored files.

**What was evaluated** (on Kaggle, once). Symbols and units:

- $\lambda$: wavelength, px (slider `lambda`); $\lambda/100$ in m.
- $k = 2\pi/\lambda$: wave number, rad/px; $k_\mathrm{m} = 100\,k$, rad/m.
- $g = 9.81$ m/s².
- $f$: frequency, Hz. With the dispersion switch on, from $\omega^2 = g k_\mathrm{m}$; with it off, the slider value:

$$f = \frac{\sqrt{g\,k_\mathrm{m}}}{2\pi}, \qquad \omega = 2\pi f, \qquad T = \frac{1}{f}, \qquad c = \frac{f\,\lambda}{100}, \qquad c_g = \frac{c}{2}$$

  with $\omega$ in rad/s, $T$ in s, the phase speed $c$ and the group speed $c_g$ in m/s.
- $A$: the amplitude slider, px. The amplitude used is capped so that the surface never folds over:

$$a = \min\left(A,\ \frac{0.9}{k}\right), \qquad ak \le 0.9 .$$

- Layer $j = 0, 1, \dots, L-1$ sits at rest depth $z_0 = -56\,j$ px (0.56 m apart); its orbit radius is
 

$$r_j = a\,e^{k z_0} .$$

- Parcel $i = 0, \dots, N-1$ of a layer has its orbit centre at $X_0 = 30 + i\,(W - 60)/(N - 1)$ px, where $W$ is the field
  width, 800 px, or 400 px on a canvas narrower than 560 css px.
- With the accumulated phase $\omega t$ (rad), each parcel's phase $\theta$ (rad), displacement $(\xi, \zeta)$ (px, $\zeta$
  upwards) and velocity $(u, w)$ (px/s) are

$$\theta = k X_0 - \omega t, \qquad \xi = -r\sin\theta, \qquad \zeta = r\cos\theta, \qquad u = r\omega\cos\theta, \qquad w = r\omega\sin\theta .$$

  These are equations (17) and (16) of the note, evaluated at the rest position. The velocity is the time derivative of the
  displacement.
- The surface is the curve of all surface parcels, a trochoid, traced for $X = -60, -57, \dots, W + 60$ px
 :

$$x = X - a\sin(kX - \omega t), \qquad \eta = a\cos(kX - \omega t) .$$

- Stored as theory, never drawn: the surface Stokes drift $U_S = \omega\,k_\mathrm{m}\,a_\mathrm{m}^2$ in m/s, with
  $a_\mathrm{m} = a/100$, and the size of the deepest orbit relative to
  $a$, $e^{-k \cdot 56\,(L-1)}$.

At the defaults ($\lambda$ = 260 px, $A$ = 24 px, dispersion on), measured in headless Chromium: $f$ = 0.7749 Hz,
$k_\mathrm{m}$ = 2.4166 rad/m, $c$ = 2.0148 m/s, $T$ = 1.2905 s, $ak$ = 0.580, $U_S$ = 0.678 m/s, orbit radii 24, 6.20, 1.60,
0.414 and 0.107 px for the five layers.

## How the code gets its numbers

The wave numbers are not computed in the browser. `tools/sims/water_wave.py` computed them once on Kaggle, and the page
reads them from four files of the newest checked run (wiring: `tools/sims/water_wave.play.json`, player:
[player.md](../scripts/player.md)).

| File | One row per | Holds |
|---|---|---|
| `common.bin` | wavelength (2801) | k, f, ω, T, c, c_g, the depth decay of five layers |
| `amp.bin` | wavelength and amplitude | a after the cap, ak, Stokes drift, surface speed, crest fraction |
| `free.bin` | frequency, and wavelength for c | ω, T and c with dispersion off |
| `phase.bin` | 3601 angles of one turn | sine and cosine |

**State.** The only time-dependent state is the phase `omegaT` (rad). The page adds 2π f Δt to it on every frame, with f
read from the store, so the motion stays continuous when f changes.

**The frame loop.** `draw()` first asks `Sim.play.ready()`: until the files have arrived and their SHA-256 matches, nothing
is drawn. It then reads a, ω and each layer's decay, and for every surface point and parcel forms the running phase
kX − ωt and takes its sine and cosine from `phase.bin`, blending the two neighbouring entries (`sc()`, error below
4·10⁻⁷).

**Still computed in the browser:** ωt and kX − ωt, the blend in the sine table, r = a × decay, the offsets and velocities
of the parcels (a product of r, ω and the sine or cosine), pixel positions, the orbit circles, and with dispersion off the
surface speed ω a, the Stokes drift ω k a² and c_g = c/2. The data panel's Check recomputes the stored numbers from the
formulas; that is its purpose.

**Tests.** `tools/sims/test_water_wave.cjs` compares the four files with the formulas. `tools/sims/test_played.cjs
water_wave <folder>` runs the page as it is on those files and compares what it reads with the panel's Check. Both run on
every pull request.

## Function map

| Function | What it does |
|---|---|
| (sliders' `format` callbacks) | Text in each slider's `<output>`: "24 px", "0.77 Hz", "18". |
| `k()` | Wave number, rad/px, read from `common.bin`. |
| `f()` | Frequency, read from `common.bin` with dispersion on, from `free.bin` with it off. |
| `a()` | Amplitude used (capped), read from `amp.bin`. |
| `couple()` | With dispersion on, sets the frequency slider to the deep-water value; enables or disables it; calls `readouts()`. Bound to the dispersion switch. |
| `readouts()` | Writes the four readouts and the caption speed; writes every parameter and derived scalar into the store. |
| `depthLabel(rest, x, y)` | Draws "z = −0.56 m" with `Sim.tex` on a pale box. |
| `draw()` | One frame: layout, water fill, surface, calm level, all layers and parcels; writes the arrays. |
| `Sim.live` | Live values for the walkthrough, read from the store. |
| clock callback `(dt, t)` | Advances `omegaT`, writes the time scalars, calls `draw()`. `Sim.playButton` binds the Pause button. |
| `sliderCheck(input, label)` | Check entry for a value that comes straight from a slider. |
| `at(q)` | Stored screen position of parcel `q`. |
| `parcelPixel(q)` | Read-back: the canvas pixel at the parcel's stored centre; passes if alpha > 0 and luminance < 130. |
| `qInputs(q)` | The inputs (layer, column, r, θ) shown in a parcel check. |
| `Sim.data.playing` | Clock state for the panel. |
| `Sim.data.rowLabel.z` | Row names "z0", "z1", … in array tables. |
| `Sim.data.colour.*` | Cell shading of `xi`, `zeta` (scale $a$) and `u`, `w` (scale $a\omega$) with `Sim.colourMap`. |
| `Sim.data.probe(x, y)` | Nearest drawn parcel within 14 css px of a point, as `{ q }`. |
| `Sim.data.inspect(ref)` | Title, position and eight rows ($X_0$, depth, $r$, θ, ξ, ζ, u, w) of a pinned parcel. |
| `Sim.data.locate(name, idx)` | Where an array cell is drawn: the parcel itself, or the followed parcel of a layer. |
| `Sim.data.check.*` | For 36 variables: the formula, its stored inputs and the recomputed value. |
| `Sim.data.drawn` | `px`, `py`, `xi`, `zeta` are read back with `parcelPixel`. |
| `Sim.data.round.label`, `.length`, `.point` | One round = one period $T$; the followed surface parcel is recorded. |
| `Sim.data.play` | Starts the clock before a round. |
| start-up | `couple()`, `draw()`, and a resize observer that refits the canvas. |

## Controls

| Control | Element id | Range / default | What it changes in the code |
|---|---|---|---|
| Pause / Play | `play` | playing at load, unless the reader prefers reduced motion ([sim.js:177](../../public/scripts/sim.js#L177)) | `clk.toggle` via `Sim.playButton`; paused frames get $\Delta t = 0$. |
| Show orbits | `orbits` | on | Orbit circles drawn when on and $r s > 1.2$; stored as `orbits`. |
| Deep-water dispersion ω² = gk | `disp` | on | `f()` uses the dispersion relation; `couple()` sets and disables the frequency slider. |
| Amplitude a (orbit radius) | `amp` | 5–50 px, step 1, default 24 | $A$; $a = \min(A, 0.9/k)$; calls `readouts()`. |
| Wavelength λ | `lambda` | 120–400 px, step 0.1, default 260 | $k$; calls `couple()`. |
| Frequency f | `freq` | 0.1–1.5 Hz, step 0.01, default 0.5; set to 0.77 at load by `couple()` | Used only with dispersion off; calls `readouts()`. |
| Particles per layer | `count` | 8–36, step 1, default 18 | $N$, read by `draw()` every frame; no callback. |
| Depth layers | `layers` | 1–5, step 1, default 5 | $L$ in `draw()`; the deepest-orbit readout; calls `readouts()`. |
| Read values | added by datalog.js into the caption | off | Pins a parcel; see [datalog.md](../scripts/datalog.md). |

## What the page writes into the data store

The store is created with
`Sim.dataset({ title: 'Water waves', attrs: { figure: 5, page, WORLD_W, DZ, PX_PER_M, g, length_unit } })`. How the store works
is in [dataset.md](../scripts/dataset.md). Every variable carries `symbol`, `units`, `long_name`, `computed_in` and a `formula`
or `source` string for the panel.

**Dimensions.** `p` (parcels per layer) and `z` (layers), declared with length 0 and resized every
frame to $N$ and $L$.

**Arrays** (Float64Array, written every frame in `draw()`):

| Name | Dims | Meaning |
|---|---|---|
| `X0` (coordinate) | p | orbit centre of each column, px |
| `depth` (coordinate) | z | depth of each layer, m |
| `r_z` | z | orbit radius of each layer, px |
| `cy_px` | z | screen height of the layer's orbit centres, css px |
| `theta`, `xi`, `zeta`, `u`, `w` | z × p | phase (rad), displacement (px), velocity (px/s) |
| `px`, `py` | z × p | screen position of each parcel, css px |

Two-dimensional arrays are row-major, one row per layer: parcel $i$ of layer $j$ is at index $q = jN + i$. `probe`, `inspect`, `locate` and `parcelPixel` all rely on this.

**Scalars.**

| Written in | Variables |
|---|---|
| `readouts()` (on control change) | `amp`, `lambda`, `lambda_m`, `f`, `dispersion`, `N`, `layers`, `k`, `k_m`, `omega`, `T`, `c`, `c_deep`, `cg`, `a`, `cap`, `ak`, `stokes`, `deep`, `r1`, `z_deep_px` |
| `draw()` (every frame) | `N`, `layers`, `world_w`, `s_px`, `ys`, `box_w`, `box_h`, `orbits`, `follow`; `layers_drawn` |
| clock callback (every frame) | `omegaT`, `periods`, `t`, `dt`, `fps`, `frames`, `playing` |

The scalars of the first row do not depend on time, so they are
written only when a control changes; the panel groups them as "Physical parameters" and "Derived physics".

**One round** (`Sim.data.round`): one period, length
`ds.get('T')` seconds of the time variable `t`, labelled "one period, T = … s". The chart column is `omegaT`, and the point
followed is the burgundy surface parcel, `{ q: follow }`. The panel samples every numeric scalar at most 600 times in the
round ([datalog.js:1052](../../public/scripts/datalog.js#L1052), [datalog.js:1081](../../public/scripts/datalog.js#L1081)).

**The panel hooks.** `Sim.data` also sets `kicker: 'Fig. 5 ·
data'` and `file: 'fig5-water-waves'` (the base name of the saved archive), the five groups, the `check` and `drawn` tests,
and the `about` paragraph. The contract is at [datalog.js:9-49](../../public/scripts/datalog.js#L9-L49).

**`Sim.live()`** reads only the store and returns formatted
strings for the walkthrough's "Now" column: `lam`, `k`, `km`, `f`, `c`, `T`, `cg`; for the followed surface parcel `X0`, `th`
(θ reduced to (−π, π] with `atan2`), `px` (ξ), `pz` and `eta` (both ζ); `r` (surface radius), `r1`, `z0` (depth of the
deepest layer, from `z_deep_px`), `deep`; `a`, `A`, `ak`; `wt` (ωt), `s`, `ys`. The walkthrough polls it every 200 ms
([sim.js:391-403](../../public/scripts/sim.js#L391-L403)).

**Three-way check, measured.** Paused at 1440 × 900 (canvas 770 × 366 css px), for the followed surface parcel: stored
`xi` = 23.985449954109615 px and the value recomputed by `check.xi` from the stored `r_z` and `theta` are identical; the same
holds for `zeta`, `u`, `w`, `theta`, `px` and `py`. The pixel read back at the stored centre (387.1, 103.3) css px is
rgb(122, 31, 43), the burgundy of the followed parcel, at full alpha.

## Page structure

**Head**: title, description, theme colour; the security policy and referrer rule ([build-and-deploy.md](../build-and-deploy.md#security));
stylesheets `../styles/sim.css` (which imports the self-hosted fonts, KaTeX's CSS and `paper.css`), `../styles/data.css`,
`../styles/fold.css`; an inline SVG favicon. No page-specific `<style>`. See [styles.md](../styles.md).

**Body.**

- Top bar: one span holding the Phyein Usul logo (a link to `../index.html` with `../images/phyein-usul-mark.svg`, 87 × 48)
  and the link back to the catalog, "← All simulations", then the
  hand-written Fig. 1–11 links, Fig. 5 marked `aria-current`.
- Heading: "Fig. 5 · fluid dynamics · particle motion", the h1 and the lede.
- The figure: `#stage` with aspect ratio 16 / 7.6, or 1 / 0.95 below 900 px viewport width
  ([sim.css:215](../../public/styles/sim.css#L215)), the canvas `#water`, and
  the caption with the speed `#cap-c`. datalog.js adds the
  Read values switch to this caption and the reading strip under the figure
  ([datalog.js:874-897](../../public/scripts/datalog.js#L874-L897)).
- The control panel: Run, Wave and Water groups, readouts, legend.
- The lecture note `<article class="paper" id="paper">`, "Deep-water
  waves: the sea moves in circles", with an abstract and a contents list. Ten sections, 23 numbered equations (1)–(23), four
  inline SVG figures, one result box, two exercises and one table:

| § | id | Title | Line | Contents |
|---|---|---|---|---|
| 01 | `p-gull` | A gull on the swell | | the everyday picture |
| 02 | `p-model` | The model | | assumptions; Figure 1, the model |
| 03 | `p-laplace` | Potential flow: Laplace's equation | | eqs. (1)–(4) |
| 04 | `p-edges` | Three conditions at the edges ★ | | eqs. (5)–(9) |
| 05 | `p-dispersion` | Gravity sets the pace: the dispersion relation | | eqs. (10)–(15); box ω² = gk; speed table; Figure 2, phase and group speed; Exercise 5.1 |
| 06 | `p-orbits` | Every parcel runs in a circle | | eqs. (16)–(19); Figure 3, radius against depth; Exercise 6.1 |
| 07 | `p-drift` | Stokes drift: the circles do not quite close ★ | | eqs. (20)–(21); Figure 4, RK4 path of a parcel |
| 08 | `p-method` | Computing the picture | | eq. (22), what is stored and what the browser works out per frame |
| 09 | `p-screen` | From metres to pixels | | eq. (23), the screen mapping; what differs from the store |
| 10 | `p-limits` | What the model leaves out | | finite depth, surface tension, steep waves, viscosity; further reading |

- The walkthrough host `<section class="walk" id="walk" data-walk="water">`. `sim.js` loads `../scripts/walk/water.js` from the `data-walk` key
  and builds the stepper ([sim.js:481-490](../../public/scripts/sim.js#L481-L490)); see [walk.md](../scripts/walk.md). The
  file has twelve steps, from the stored wave number to the screen pixels ([water.js:7-216](../../public/scripts/walk/water.js#L7-L216)).
- Footer, then the scripts in load order: `fold.js`, `sim.js`, `dataset.js`, the page's inline script, `datalog.js`.
  `fold.js` turns each `.psec` and the walkthrough into fold cards ([fold.md](../scripts/fold.md)); `sim.js` typesets the note
  with KaTeX ([sim.js:418-461](../../public/scripts/sim.js#L418-L461)).

## Where the drawing and the store differ

- **The surface line is not stored.** It runs through points every 3 px of rest position that are not parcels; at a surface parcel the stored `zeta` is the surface height.
  The page says so in its `about` paragraph and in note Section 09.
- **Pixel rounding.** Each parcel is drawn at its stored `px`, `py`; the canvas rounds to its own pixel grid.
- **Small orbits are hidden.** A circle is drawn only while its radius exceeds 1.2 css px; its numbers are stored regardless.
- **Layers below the canvas.** Every layer and parcel is computed and stored; drawing is skipped when its centre line lies within 8 css px of the bottom; `layers_drawn` counts visible rows only.
- **Stokes drift.** The orbits close exactly; `stokes` is stored as a theoretical number and labelled "theory, not drawn" (note Section 07).
- **The frequency slider rounds.** With dispersion on, the motion uses the exact $f$; the slider shows it to 0.01 Hz.
- **Readouts round.** The side-panel readouts show at most two decimals; the store keeps full precision.
- **The group speed** `cg` is a prediction: a single endless wave has no groups (note).

## How to change it safely

- **Constants appear in several places.** `DZ = 56`, `PX_PER_M = 100`, `G = 9.81`, the 30 px margin, the 0.9 cap, the 34 px and
  0.28 of the calm level, the 560 css px switch to a 400 px field and the 1.2 px orbit threshold are used in `draw()` and `a()`,
  repeated as text in the `formula` attributes, recomputed in
  the `check` functions and quoted as numbers in the lecture
  note (Sections 02, 06, 08, 09, Exercise 6.1). A change to one needs all four.
- **The lecture note's numbers come from the defaults** (abstract):
  λ = 2.6 m, $a$ = 0.24 m, $ak$ = 0.58, $c$ = 2.01 m/s, the five radii of Section 06. Changing a slider default
  means recomputing them, and the table and Figures 2–3.
- **Walkthrough excerpts.** `water.js` quotes lines of the page verbatim, and `node notes/walkcheck.cjs` checks that each
  quote still exists. Edit both in the same change, and edit `tools/sims/water_wave.play.json` when a line it replaces changes.
- **Write where you compute.** A new quantity gets a `ds.var` declaration, a `ds.set` (or an array write) on the line that
  computes it, an entry in a `groups` list, and, if it has a formula, a `check` entry that recomputes it from stored inputs
  only. Do not recompute in `Sim.live`.
- **Index layout.** If the order of the `z × p` arrays changes, update `probe`, `inspect`, `locate`, `qInputs`, `parcelPixel`
  and the check functions together.
- **Re-test** in a real browser: at a wide window (≥ 1000 px) and at a window 901–980 px wide, where the field switches to
  400 px. Open the data panel, pause, and check `xi`, `zeta`, `px`, `py` of a parcel (stored, recomputed and read back should
  agree); set the amplitude to 50 px at λ = 260 px and confirm the "(cap)" readout and $ak$ = 0.90; switch dispersion off and on;
  step through all twelve walkthrough steps and confirm every "Now" cell fills.

## Notes for maintainers

1. Fixed on 2026-10-15: all requested layers are computed and stored; at 960 × 900, 3 of 5 are drawn and the fifth stored depth is 2.24 m (commit [9d3175f](https://github.com/Numa1997/SiteTest/commit/9d3175f2cf50d0ad3f8792f1ee173e8ce56bab53)).
2. Fixed on 2026-10-15: the note and walkthrough cover both the 800 px field and the 400 px field below a 560 css-px canvas width (commit [74ef7d9](https://github.com/Numa1997/SiteTest/commit/74ef7d94571f467f31d2289be6c9668b6809a09f)).
3. Fixed on 2026-10-15: the skipped caption line is marked with an ellipsis (commit [43d8238](https://github.com/Numa1997/SiteTest/commit/43d82383f4294428a1cf027f2727644ccf7dc8a5)).
4. Fixed on 2026-10-15: frames is described as playing frames; it stays constant during paused drawing (commit [43d8238](https://github.com/Numa1997/SiteTest/commit/43d82383f4294428a1cf027f2727644ccf7dc8a5)).


## Teaching revision · 15 October 2026

The model section makes the first-order circular-orbit approximation and exaggerated default steepness visible. The vorticity argument states the constant-density, inviscid, conservative-force assumptions of circulation conservation. Simulation code, inline styles and figure SVGs match the latest live baseline. See the [theory audit](../research-theory-audit.md).

Fixed on 2026-10-16 (second repairs): the vorticity paragraph has its picture back (pressure through the centre, gravity at the centre, only friction could twist a parcel) with the three conditions of Kelvin's theorem named. See the [audit of the revision](../research-theory-audit.md).

Teaching review, 20 October 2026 (notes/fig05/plan.md): Sections 01, 03, 04, 06, 07, 09 and 10 (all but its reading list) judged clear and left alone. Four small repairs inside
the note, no line added or removed, so every line link above stays valid: the warning paragraph of Section 02 moved after
Figure 1 and defines $z_0$; the group velocity (15) is now reached from
two waves of nearly equal wave number; Section 08 says the 307 or 174
surface points are drawn but not stored; each further-reading item links
to a page that was opened.

## Repair round · 20 October 2026

After the independent referee and derivation checks (`notes/fig05/`), the lead made only these changes, each on its existing line, so no line link moved: Figure 1 caption: its two labels point to (4) and (9); §4.2: gz becomes gη at the surface; §07: the sin² half of the Stokes-drift picture; §08: W_field defined where first used. Checked in headless Chromium at 1440 × 900 and 390 × 844: no console or KaTeX errors, no sideways scroll, no display equation wider than its box at 1440 px (`notes/verify.mjs`).

## Second check round · 20 October 2026

From the derivation checks and blind referees that ran after the usage limit lifted (`notes/fig05/`), each change on its existing line: §08: Δt capped at 0.05 s; §09: the canvas antialiases, it does not round positions. Checked with `notes/verify.mjs` at 1440 × 900, 1600 × 900 and 390 × 844.

## Parameter curves · 30 October 2026

The page loads [`scripts/curve.js`](../scripts/curve.md) after `dataset.js` and builds it after the dispersion
switch's listener, placed under the Water group, with five knobs: a, λ, the number of layers, the parcels per
layer, and f. While *Deep-water dispersion* is on, the page takes f from ω² = gk and ignores the slider, so the f knob is
`live`: its first step turns dispersion off. The examples turn the switch on or off themselves (the engine's checkbox
`set`). The curve steps in the clock, after the line the walkthrough quotes for equation (22). The λ slider now
steps 0.1 px (L72; it stepped 5 px, and near λ = 120 px each step turned the far right of the field by up to a quarter
circle); the store shows λ with one decimal. Plan and numbers from a research agent, rerun by me; every number was computed
with the page's own formulas.

| Example | Knob, curve, preset | Numbers |
|---|---|---|
| Exercise 5.1, done smoothly: long waves run faster | λ 1.2 → 4.0 m in 8 s, minimum jerk; dispersion on, a 17 px | f 1.14 → 0.62 Hz by ω² = gk (equation 13); c 1.37 → 2.50 m/s, factor √(400/120) = 1.83 (equation 14); period 0.88 → 1.60 s; c<sub>g</sub> = c/2 (equation 15, §5.3) |
| Exercise 6.1: from swell to chop, the deep water falls still | λ 4.0 → 1.2 m in 20 s, steady in 1/λ; five layers, a 17 px | orbits a e<sup>kz</sup> (equation 18) shrink by a fixed factor a second, about 10 % at 0.56 m depth, a third at 2.24 m; at 0.56 m from 41 % to 5 % of the surface orbit; *Deepest orbit* from 3.0 % to 0.0 % (from λ ≈ 1.85 m) |
| Towards breaking: sharper crests, flatter troughs | a 5 → 50 px in 10 s, minimum jerk; λ 2.6 m, dispersion on | the trochoid (19): the part above the centre line shrinks from 46 % to 21 % of a wavelength; Miche's limit H/λ = 0.142 (ak = 0.446) passed at 3.9 s (J. Bosboom and M. J. F. Stive, *Coastal Dynamics*, §5.2.5, read: "In deep water … [H0/L0]max = 0.142 ≈ 1/7"); from 38 px (6 s) the cap holds a = 37.2 px, ak = 0.90 (§6.2); Stokes drift (21) ×55, valid only for small ak |
| Gravity switched off: a wave no water could make | f 0.40 → 1.20 → 0.40 Hz in 16 s, there and back; dispersion off, λ 2.6 m, a 24 px | c = fλ 1.04 → 3.12 m/s; the deep-water f for λ = 2.6 m (0.775 Hz) is passed at 3.7 s and 12.2 s; water would make 9.8 m and 1.1 m waves at 0.40 and 1.20 Hz |

New in the store, written in `readouts()` and declared at L602: `crest_frac` = ½ − ak/π, the part of a
wavelength above the line of orbit centres (exact for the trochoid), and `u_surf` = aω, the speed of a surface parcel on its
circle, in Derived physics, each with a Check. The round wraps into the rest of a running curve and
charts `f`, `c`, `ak` and `deep`; `about` adds that while λ changes a crest at x moves at c − x (dk/dt)/k. Headless Chromium, English and Arabic: every example runs, the curve's checks agree with the store, the chart's
dot reads back burgundy, no page errors, no sideways scroll. The walkthrough check finds 47 of 48 quoted lines, as before.

### Exact values on the sliders · 30 October 2026

A curve now puts its exact value on the slider instead of the nearest step, so the thumb glides and the page follows p(u)
itself; a hand on the slider puts it back on its steps ([curve.md](../scripts/curve.md), "Exact values on the slider"). On this page: the `about` sentence; Depth layers and Particles per layer keep whole steps (`steps: true`,
L652); with deep-water dispersion on, the Frequency slider now shows f from ω² = gk exactly (`Sim.curve.loosen`,
L647) instead of to 0.01 Hz; the labels of A and λ round to 1 px and 0.1 px.

## Data computed on Kaggle · 25 December 2026

[tools/sims/water_wave.py](../../tools/sims/water_wave.py) computes the same numbers once
on Kaggle and stores them in R2 (registry entry `water_wave`, `"store": "r2"`, `pages` empty). Three tables and the sine table, files of little-endian float64,
8.7 MB together: `common.bin` (per wavelength, 120 … 400 px in 0.1 px: k, ω, f, T, c, c_g, the amplitude cap 0.9/k and the decay
e^{−k·56j} of the five layers), `amp.bin` (per wavelength and amplitude: a, ak, the Stokes drift, the surface speed, the crest
fraction) and `free.bin` (dispersion switch off: ω and T per frequency, c per wavelength and frequency). `water_wave.json` holds the
parameters and the model's checks. A fourth file, `phase.bin` (since 26 December 2026), holds the sine and cosine at 3601 angles of one turn; the running phase
kX₀ − ωt has no end, but blending between two neighbouring rows gives its sine and cosine within 4·10⁻⁷.
[tools/sims/test_water_wave.cjs](../../tools/sims/test_water_wave.cjs) compares every stored value with the deep-water formulas, written out in the
test as the page computed them before it read the store. Study and notes: [notes/sims/reports/water_wave/](../../notes/sims/reports/water_wave/).

**Played by the page since 26 December 2026.** [`tools/sims/water_wave.play.json`](../../tools/sims/water_wave.play.json) wires the
page to the stored tables: k, f, ω, T, c, c_g, the capped amplitude, steepness, decay with depth and the sine and cosine of the
phase are read from the files, the walkthrough quotes those lines, and the data panel marks them "stored run". Still computed in
the browser: the running phase ωt, kX − ωt for each point, the blend between two rows of the sine table, products such as
r ω cos θ, the values with deep-water dispersion switched off that are products of stored numbers (surface speed, Stokes drift,
c/2), and pixel positions. A curve moves the sliders in their own steps.


## Voice revision · 27 December 2026

The note's prose and the walkthrough's introduction were rewritten in Numa's voice, following the sample written for Fig. 3
(aim stated first, "we", the physical picture before the formulas, open admissions of what was not measured or does not match).
New in the note: the hump-of-water picture of how the wave is passed on (§02), the pressure forces on a box of water, a short
derivation of Kelvin's theorem and of the identity behind Bernoulli's equation (§4.2), and the derivation of the crest fraction
and mean surface height (§6.2). Section 08 now says that the wave numbers and the sine table are read from the stored Kaggle
files. No equation was renumbered, no line was added to the page, and the figures and code are unchanged.
