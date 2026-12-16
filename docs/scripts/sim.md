# public/scripts/sim.js

| | |
|---|---|
| File | [public/scripts/sim.js](../../public/scripts/sim.js), 508 lines, 27.8 kB (27 779 bytes; measured 29 October 2026) |
| Loaded by | the eleven simulation pages in `public/simulations/`, as the second shared script, after `fold.js` and before `dataset.js` (table below); the three pages of Iron, Cotton and the Head (`portfolios/impact/index.html`, `de.html`, `ar.html`), first, before `dataset.js`, for the data panel ([portfolios.md](../portfolios.md#the-data-panel-of-the-study)); the ideal and servo presses inside the Hydraulic Press Study's frames (in all three languages) ([portfolios.md](../portfolios.md#the-data-panel-of-the-two-simulations-since-23-october-2026)); and Droplet Collection, first, before `dataset.js` and the inline script, for the data panel ([portfolios.md](../portfolios.md#the-data-panel-the-bookkeeper-since-24-october-2026)); and the simulation and wind tabs of Rotor Pendula ([portfolios.md](../portfolios.md#rotor-pendula-rotor-pendula)). No other page loads it (checked 29 October 2026). A walkthrough is loaded only for an element `#walk` that names one in `data-walk`. |
| Defines | `window.Sim` ([sim.js:494](../../public/scripts/sim.js#L494)), a fresh object with 12 members |
| Reads | `window.WALK` ([sim.js:488](../../public/scripts/sim.js#L488)), `window.Fold` ([sim.js:407](../../public/scripts/sim.js#L407)), `window.Sim.live` ([sim.js:392](../../public/scripts/sim.js#L392)), `window.renderMathInElement` from KaTeX ([sim.js:434](../../public/scripts/sim.js#L434)) |
| Emits | the DOM event `typeset` on `document` ([sim.js:445](../../public/scripts/sim.js#L445), [sim.js:476](../../public/scripts/sim.js#L476)) |

`sim.js` is the toolbox every simulation page stands on. It gives the page a colour palette, canvases that stay sharp on
high-density screens, labels set like typeset mathematics, axis ticks, a pixel read-back for the data panel's Check,
styled sliders and a clock that can pause. When the page has finished loading it does three more things on its own: it
typesets the lecture note with KaTeX, it loads the page's walkthrough file and builds the "From symbols to code" section,
and it shows a visible error banner if any script on the page throws.

## Load order on the pages

Every simulation page loads the shared scripts at the end of `<body>`, in this order. The page's own inline script sits
between `dataset.js` and `datalog.js`; Figs. 9, 10 and 11 load their data panel's ledger (`scripts/ledger/<page>.js`) just
before `datalog.js`, on the same line. Since 30 October 2026 the pages with a parameter curve also load `scripts/curve.js`
([curve.md](curve.md)), right after `dataset.js` on the same line (Fig. 1 line 508, Fig. 2 453, Fig. 3 549, Fig. 4 735, Fig. 5 567, Fig. 6 492, Fig. 7 663, Fig. 8 621, Fig. 9 601, Fig. 10 550, Fig. 11 421): all eleven. Line numbers measured 29 October 2026.

| Fig. | Page | `fold.js` | `sim.js` | `dataset.js` | page script | `datalog.js` |
|---|---|---|---|---|---|---|
| 1 | [Circular Wave Interference Visualization.html](../../public/simulations/Circular%20Wave%20Interference%20Visualization.html#L506) | L506 | L507 | L508 | L509 | L905 |
| 2 | [Double Pendulum.html](../../public/simulations/Double%20Pendulum.html#L451) | L451 | L452 | L453 | L454 | L929 |
| 3 | [Interactive Double-Slit Experiment Visualization.html](../../public/simulations/Interactive%20Double-Slit%20Experiment%20Visualization.html#L547) | L547 | L548 | L549 | L550 | L946 |
| 4 | [Transverse and longitudinal waves.html](../../public/simulations/Transverse%20and%20longitudinal%20waves.html#L733) | L733 | L734 | L735 | L736 | L1084 |
| 5 | [water-wave.html](../../public/simulations/water-wave.html#L565) | L565 | L566 | L567 | L568 | L890 |
| 6 | [wave-interference.html](../../public/simulations/wave-interference.html#L490) | L490 | L491 | L492 | L493 | L975 |
| 7 | [phasor-sums.html](../../public/simulations/phasor-sums.html#L661) | L661 | L662 | L663 | L664 | L1477 |
| 8 | [draw-decompose.html](../../public/simulations/draw-decompose.html#L619) | L619 | L620 | L621 | L622 | L1414 |
| 9 | [driven-oscillator.html](../../public/simulations/driven-oscillator.html#L599) | L599 | L600 | L601 | L602 | L1931, after `ledger/driven-oscillator.js` on the same line |
| 10 | [wind-turbine.html](../../public/simulations/wind-turbine.html#L548) | L548 | L549 | L550 | L551 | L1169, after `ledger/wind-turbine.js` on the same line |
| 11 | [pendulum-control.html](../../public/simulations/pendulum-control.html#L607) | L419 | L420 | L421 | L422 | L1347, after `ledger/pendulum-control.js` on the same line |

The scripts are plain `<script src>` tags at the end of the body, so they run while the document is still loading. That is
why `sim.js` defers its own start to `DOMContentLoaded` ([sim.js:491](../../public/scripts/sim.js#L491)), and why
`fold.js`, which registered its start first ([fold.js:411](../../public/scripts/fold.js#L411)), folds the lecture note
before `sim.js` typesets it.

## How it works

### When the file runs (synchronously, while the page loads)

1. It defines the palette `theme` ([sim.js:6-23](../../public/scripts/sim.js#L6-L23)): the site colours as hex strings and
   two canvas fonts, IBM Plex Mono for labels and italic Latin Modern Roman for symbols.
2. It finds the site root `ROOT` from its own address: the `src` of the running script with `scripts/sim.js` cut off
   ([sim.js:26-29](../../public/scripts/sim.js#L26-L29)). If the browser cannot say which script is running, it falls back to
   `'../'`. KaTeX is later loaded from this root.
3. It installs a `window` `error` listener that turns the first uncaught error into a banner
   ([sim.js:230](../../public/scripts/sim.js#L230)).
4. It schedules `boot()` for `DOMContentLoaded` ([sim.js:491-492](../../public/scripts/sim.js#L491-L492)).
5. It assigns `window.Sim` ([sim.js:494-507](../../public/scripts/sim.js#L494-L507)). This replaces any earlier `Sim` object,
   so anything that wants to add to `Sim` (`dataset.js`, `datalog.js`, the page) must run after this file.

The page's own script then runs and uses the helpers: it sizes its canvases, wires its sliders, starts its clock.

### The helpers, as a page uses them

- **Sharp canvases.** A screen with a device pixel ratio of 2 has four physical pixels under each CSS pixel. `canvas2d`
  sizes the canvas bitmap to the CSS box times that ratio and scales the drawing context by the same factor, so the page
  draws in CSS pixels and the result is sharp ([sim.js:32-46](../../public/scripts/sim.js#L32-L46)). The ratio is capped at 2
  ([sim.js:37](../../public/scripts/sim.js#L37)) to bound the cost of large canvases.
- **Typeset labels on a canvas.** `tex(ctx, 'c_{p}', x, y)` draws a label the way the lecture notes set it. `texRuns`
  splits the string into runs: plain text, a subscript `_{…}`, a superscript `^{…}`, or upright text `\mathrm{…}`
  ([sim.js:53-77](../../public/scripts/sim.js#L53-L77)). Each run is then split again into letters, which are set in
  italic, and everything else (digits, signs, capital Greek), which stays upright; a subscript of two or more Latin letters is
  a word and stays upright ([sim.js:79-86](../../public/scripts/sim.js#L79-L86)). Sub- and superscripts are drawn at 0.7 of
  the size, shifted down by 0.28 or up by 0.4 of the size ([sim.js:94](../../public/scripts/sim.js#L94),
  [sim.js:105](../../public/scripts/sim.js#L105)). The parser finds the first `}` after the opening brace, so braces cannot
  nest ([sim.js:68](../../public/scripts/sim.js#L68)).
- **Axis ticks.** `ticks(lo, hi, n)` divides the range by `n` (default 4), rounds that raw step to 1, 2, 5 or 10 times a
  power of ten, and lists the multiples of the step inside the range, with the number of decimals the step needs
  ([sim.js:113-118](../../public/scripts/sim.js#L113-L118)).
- **Pixel read-back.** `readPixel(box, x, y, r, test)` reads the canvas in a square that reaches $r$ CSS pixels to each side of
  $(x, y)$ (rounded to device pixels) and returns the pixel nearest the centre that is not transparent and passes `test`
  ([sim.js:122-138](../../public/scripts/sim.js#L122-L138)). A transparent pixel never passes
  ([sim.js:130](../../public/scripts/sim.js#L130)): the read-back first asks whether anything was drawn there, as the house
  rule in CLAUDE.md requires. `isBurgundy` is the retained accent-colour test: red is 40 above green, 30 above blue, and below 215.
- **Sliders.** `slider(id)` binds an `<input type="range">` and its optional `<output id="<id>-out">`, writes the filled
  fraction of the track into the CSS variable `--p`, and calls `onInput` with the new number
  ([sim.js:152-173](../../public/scripts/sim.js#L152-L173)).
- **The clock.** Think of a stopwatch that only advances while it runs. `clock(tick)` starts one `requestAnimationFrame`
  loop and calls `tick(dt, t)` every frame ([sim.js:176-197](../../public/scripts/sim.js#L176-L197)). The step `dt` is the
  real time since the last frame in seconds, but never more than 0.05 s ([sim.js:179](../../public/scripts/sim.js#L179)), so a
  tab that was hidden for a minute does not make the simulation jump a minute ahead. While paused, `tick` still runs every
  frame but with `dt = 0` and `t` does not grow ([sim.js:181-183](../../public/scripts/sim.js#L181-L183)); the page can still
  redraw. The clock starts paused when the reader's system asks for reduced motion
  ([sim.js:177](../../public/scripts/sim.js#L177)). `playButton` ties a button to a clock: its label reads Pause while
  playing and Play while paused ([sim.js:199-207](../../public/scripts/sim.js#L199-L207)).
  Since 31 October 2026 the clock also holds while nothing that shows the run is on screen: neither the figure (`.sim__head`,
  `.sim__grid`) nor the walkthrough (`#walk`), watched by an IntersectionObserver with a 200 px margin, and the data panel neither
  open nor recording (`showing()`, [sim.js:508-551](../../public/scripts/sim.js#L508-L551)). While held, `tick` is not called and no frame is asked for; a
  timer looks again every 200 ms, and the first frame after it starts with `dt = 0`, so the simulation's time stands still, as in a
  hidden tab, and goes on from the same instant ([sim.js:178](../../public/scripts/sim.js#L178)). A refit by `Sim.onResize` clears a
  canvas, and several pages draw it again only on their next tick, so after each refit (and before printing) a held clock runs for
  a second ([sim.js:533-542](../../public/scripts/sim.js#L533-L542)); without that, a page opened deep in its note kept a blank figure. Before, a figure kept the main
  thread 56 to 100 % busy while the reader read the note below it ([performance.md](../performance.md), change 3).
- **Numbers.** `fmt(v, digits)` is `toFixed` with a typographic minus sign (U+2212) and never prints `-0.00`
  ([sim.js:210-214](../../public/scripts/sim.js#L210-L214)).

### At `DOMContentLoaded`: `boot()`

`boot()` ([sim.js:481-490](../../public/scripts/sim.js#L481-L490)) runs two steps in order.

1. `typeset()` ([sim.js:418-461](../../public/scripts/sim.js#L418-L461)) sets the mathematics.
   - It collects every `.paper` (the lecture note) and every `.stage__cap` and `.formula` (figure captions)
     ([sim.js:419](../../public/scripts/sim.js#L419)). With no paper but captions, `mathIn` sets only the captions, and since 23 October 2026 only if a caption contains `\(`, so a
     page without mathematics in its captions (the impact study) loads no KaTeX
     ([sim.js:420](../../public/scripts/sim.js#L420), [sim.js:470-479](../../public/scripts/sim.js#L470-L479)).
   - It adds a "Skip to the lecture note" link at the top of the body ([sim.js:422-426](../../public/scripts/sim.js#L422-L426)).
   - It loads `vendor/katex/katex.min.js`, then `vendor/katex/contrib/auto-render.min.js`, one after the other, from `ROOT`
     ([sim.js:431-432](../../public/scripts/sim.js#L431-L432)). `load()` calls the next step on success and on failure alike
     ([sim.js:411-417](../../public/scripts/sim.js#L411-L417)).
   - In each paper, KaTeX's auto-render replaces `\[ … \]` by display mathematics and `\( … \)` by inline mathematics,
     skips elements with class `notex`, and does not stop on a bad formula (`throwOnError: false`)
     ([sim.js:435-441](../../public/scripts/sim.js#L435-L441)). Captions get inline mathematics only, and the root element gets
     the class `tex-ready` ([sim.js:464-469](../../public/scripts/sim.js#L464-L469)).
   - Each paper gets the class `is-typeset` ([sim.js:427-429](../../public/scripts/sim.js#L427-L429)). The stylesheet hides
     the paper body until then ([paper.css:24](../../public/styles/paper.css#L24)), so the reader never sees raw TeX. If
     KaTeX has not arrived after 4 s the paper is shown anyway ([sim.js:430](../../public/scripts/sim.js#L430)).
   - Opt-in, since 20 November 2026: a page whose `<body>` carries `data-tex="near"` (only Fig. 13, `simulations/momentum-spirographs.html`)
     typesets its paper only when the paper comes within 1600 px of the screen (an `IntersectionObserver`), on a jump to a `#hash`
     inside it, or before printing; the 4 s fallback starts then. The figure at the top therefore starts without waiting for the
     note: on Fig. 13, in headless Chromium at phone size with the processor slowed four times, the load event came at 1.5 s instead
     of 8.3 s. Every other page typesets at once, as before.
   - It then fires `typeset` on `document` ([sim.js:445](../../public/scripts/sim.js#L445)). `fold.js` listens for it to
     re-aim a `#hash` link, because the page grew taller ([fold.js:402](../../public/scripts/fold.js#L402)).
   - Independently, an `IntersectionObserver` marks the contents-list link of the section being read with `is-here`. A
     section counts as "being read" while it crosses the band from 20 % to 30 % of the window height, the margins
     `-20% 0px -70% 0px` ([sim.js:449-460](../../public/scripts/sim.js#L449-L460)).
2. The walkthrough. If the page has `#walk`, `boot()` appends a script tag for `scripts/walk/<data-walk>.js` under the site root and, once it
   has loaded, calls `walkthrough(window.WALK[<key>])` ([sim.js:483-489](../../public/scripts/sim.js#L483-L489)). The engine is
   described in [walk.md](walk.md); in short:
   - it writes the section's HTML: heading, intro, a "Hold the numbers" switch, a numbered step list and one card
     ([sim.js:327-331](../../public/scripts/sim.js#L327-L331));
   - `show(i)` fills the card with the step's title, place in the code, formula, note, code excerpt and a symbol table
     whose "Now" column is empty at first ([sim.js:360-384](../../public/scripts/sim.js#L360-L384));
   - `update()` fills the "Now" column from `Sim.live()` every 200 ms, writing a cell only when its text changes and skipping
     while the walkthrough is out of view ([sim.js:395-403](../../public/scripts/sim.js#L395-L403));
   - finally it hands the section to `Fold.walk` so it becomes a fold ([sim.js:407](../../public/scripts/sim.js#L407)).

## Public interface

| Name | Lines | Arguments | What it does / returns |
|---|---|---|---|
| `Sim.theme` | [6-23](../../public/scripts/sim.js#L6-L23) | none | Object of colours (`paper`, `card`, `cardSoft`, `ink`, `ink2`, `ink3`, `muted`, `rule`, `ruleSoft`, `accent`, `accentDark`, `rose`, `tan`, `tanInk`) and two canvas font strings (`mono`, `serif`). |
| `Sim.canvas2d` | [32-46](../../public/scripts/sim.js#L32-L46) | `canvas` element | Returns `box = { canvas, ctx, w, h, dpr, fit }`, already fitted. `w`, `h` are the CSS size in px. |
| `box.fit` | [35-44](../../public/scripts/sim.js#L35-L44) | none | Re-reads the CSS box, resizes the bitmap to `w·dpr × h·dpr`, resets the transform. Returns `box`. Resizing clears the canvas. |
| `Sim.tex` | [89-110](../../public/scripts/sim.js#L89-L110) | `ctx, s, x, y, o` with `o.size` (default 15 px), `o.align` (`'left'`, `'center'`, `'right'`), `o.baseline`, `o.color`, `o.upright`, `o.measure` | Draws the label and returns its width in CSS px; with `o.measure` only measures. Restores the caller's font, alignment and colour. |
| `Sim.ticks` | [113-118](../../public/scripts/sim.js#L113-L118) | `lo, hi, n` | `{ step, values, digits }`. |
| `Sim.readPixel` | [122-138](../../public/scripts/sim.js#L122-L138) | `box, x, y, r, test` (x, y, r in CSS px) | `{ found, rgba, dist, text }`: the nearest non-transparent passing pixel within `r`, its distance in CSS px, and a sentence such as `rgb(122, 31, 43), 1.5 px away` or `nothing (transparent)`. |
| `Sim.isBurgundy` | [139](../../public/scripts/sim.js#L139) | `rgba` array | True for the accent colour family. |
| `Sim.onResize` | [141-149](../../public/scripts/sim.js#L141-L149) | `el, fn` | Calls `fn` 80 ms after the element stops changing size (`ResizeObserver`; window `resize` as a fallback). |
| `Sim.slider` | [152-173](../../public/scripts/sim.js#L152-L173) | `id, { format, onInput }` | `{ el, value (getter), set(v), paint() }`. `set` does not call `onInput`. |
| `Sim.clock` | [176-197](../../public/scripts/sim.js#L176-L197) | `tick(dt, t)` | `{ playing (getter), set(p), toggle(), onChange(fn) }`. |
| `Sim.playButton` | [199-207](../../public/scripts/sim.js#L199-L207) | `button, clock` | Binds the button to the clock and keeps its label in step. |
| `Sim.fmt` | [210-214](../../public/scripts/sim.js#L210-L214) | `v, digits` | String with fixed decimals and a typographic minus. |
| `Sim.showError` | [217-229](../../public/scripts/sim.js#L217-L229) | `message` | Inserts `#sim-error` ("This simulation stopped. … Reload the page to try again.") at the top of `<main>`, once per page. Line 230 calls it for every uncaught error except the browser's "ResizeObserver loop completed with undelivered notifications", which only says a resize waited a frame (since 3 December 2026: it had put the banner over Fig. 13 on 1 of 6 loads at 1440 px). |

Which page uses which helper (occurrences of `Sim.<name>` counted with grep in the eleven pages, 29 October 2026): every page uses `Sim.theme`,
`Sim.slider` and `Sim.clock`; every page except Fig. 3, which draws SVG, uses `Sim.canvas2d`, `Sim.onResize`,
`Sim.playButton` and `Sim.fmt`; `Sim.tex` is used by Figs. 5, 6, 8, 9, 10 and 11; `Sim.ticks`, `Sim.readPixel` and
`Sim.isBurgundy` by Figs. 9, 10 and 11 only; no page calls `Sim.showError` directly.

## Internal functions

| Name | Lines | What it does |
|---|---|---|
| `ROOT` (IIFE) | [26-29](../../public/scripts/sim.js#L26-L29) | Site root from `document.currentScript.src`. |
| `texRuns` | [53-88](../../public/scripts/sim.js#L53-L88) | Splits a label into runs `{ t, lv, up }`: text, level (−1 sub, 0, +1 super), upright or italic. |
| `font` (in `tex`) | [92-95](../../public/scripts/sim.js#L92-L95) | CSS font string for one run; upright runs fall back to `KaTeX_Main`, italic runs to `KaTeX_Math`. |
| `paint` (in `slider`) | [157-161](../../public/scripts/sim.js#L157-L161) | Writes `--p` and the `<output>` text. |
| `frame` (in `clock`) | [178-185](../../public/scripts/sim.js#L178-L185) | One animation frame: computes `dt`, advances `t`, calls `tick`, requests the next frame. |
| `paint` (in `playButton`) | [200-203](../../public/scripts/sim.js#L200-L203) | Sets the label and `aria-pressed`. |
| `esc` | [233](../../public/scripts/sim.js#L233) | Escapes `&`, `<`, `>`. |
| `markup` | [236-244](../../public/scripts/sim.js#L236-L244) | Turns each `⟦key\|text⟧` into `<span class="k" data-k="key" tabindex="0">text</span>`; escapes the text in between when asked. |
| `walkthrough` | [323-408](../../public/scripts/sim.js#L323-L408) | Builds and runs the "From symbols to code" section. |
| `light` (in `walkthrough`) | [355-359](../../public/scripts/sim.js#L355-L359) | Toggles `is-lit` on every element of the card with the same `data-k`. |
| `show` (in `walkthrough`) | [360-384](../../public/scripts/sim.js#L360-L384) | Renders step `i` and forces one update of the "Now" column. |
| `read` (in `walkthrough`) | [391-393](../../public/scripts/sim.js#L391-L393) | Calls `Sim.live()`; returns `{}` if it is missing or throws. |
| `update` (in `walkthrough`) | [395-402](../../public/scripts/sim.js#L395-L402) | Writes each `[data-v]` cell from the live (or held) values; a missing key shows `—`. |
| `load` | [411-417](../../public/scripts/sim.js#L411-L417) | Appends a script to `<head>`; calls `done` on load or error. |
| `typeset` | [418-461](../../public/scripts/sim.js#L418-L461) | KaTeX for papers and captions, skip link, contents highlighter. |
| `show` (in `typeset`) | [427-429](../../public/scripts/sim.js#L427-L429) | Adds `is-typeset` to every paper. |
| `renderCaps` | [464-469](../../public/scripts/sim.js#L464-L469) | Inline mathematics in captions; adds `tex-ready` to `<html>`. |
| `mathIn` | [470-479](../../public/scripts/sim.js#L470-L479) | Captions only (no paper on the page); 4 s fallback for `tex-ready`. |
| `boot` | [481-490](../../public/scripts/sim.js#L481-L490) | `typeset()` and the walkthrough loader. |

## State it keeps

- Module constants: `theme`, `ROOT`, `TEX_FAMILY`, `TEX_UPRIGHT` ([sim.js:51-52](../../public/scripts/sim.js#L51-L52)), the
  regular expression `MARK` ([sim.js:234](../../public/scripts/sim.js#L234)), whose `lastIndex` is reset before each use
  ([sim.js:238](../../public/scripts/sim.js#L238)).
- Per clock: `playing`, `last` (last frame time stamp), `t` (accumulated play time in s), `listeners`
  ([sim.js:177](../../public/scripts/sim.js#L177)).
- Per walkthrough: `cur` (current step), `held`, `snap` (the frozen values) ([sim.js:326](../../public/scripts/sim.js#L326),
  [sim.js:333](../../public/scripts/sim.js#L333)).
- No `localStorage` or `sessionStorage`.
- DOM it writes: the canvas bitmap size; `style="--p: …"` on sliders; button text and `aria-pressed`; `#sim-error`;
  `a.skip-link` at the top of `<body>`; class `is-typeset` on `.paper`; class `tex-ready` on `<html>`; class `is-here` on
  contents links; the whole content of `#walk`, class `is-held` on it, class `is-lit` on marked spans and table rows,
  `aria-selected` on step buttons.
- DOM it reads: `#walk[data-walk]`, `.paper`, `.paper[id]`, `.stage__cap`, `.formula`, `.paper__toc a[href^="#"]`, `main`.

## Timing and events

| What | Rate or delay | Where |
|---|---|---|
| Each `Sim.clock` | one `requestAnimationFrame` loop, every display frame while the figure, the walkthrough or the open data panel is on screen; otherwise held, looked at again every 200 ms; `dt ≤ 0.05 s` | [sim.js:178-186](../../public/scripts/sim.js#L178-L186), [sim.js:508-551](../../public/scripts/sim.js#L508-L551) |
| `Sim.onResize` | 80 ms after the last size change; then a held clock runs for 1 s, so the refit (cleared) canvas is drawn again | [sim.js:145](../../public/scripts/sim.js#L145), [sim.js:533-542](../../public/scripts/sim.js#L533-L542) |
| Walkthrough "Now" column | looked at every 200 ms for the life of the page; a cell is rewritten only when its text changes, and nothing while the walkthrough is out of view | [sim.js:394-403](../../public/scripts/sim.js#L394-L403) |
| Paper shown without KaTeX | after 4000 ms | [sim.js:430](../../public/scripts/sim.js#L430), [sim.js:471](../../public/scripts/sim.js#L471) |
| `typeset` event | once, after both KaTeX scripts have loaded or failed | [sim.js:445](../../public/scripts/sim.js#L445) |

Listeners: `window` `error` ([sim.js:230](../../public/scripts/sim.js#L230)); `DOMContentLoaded`
([sim.js:491](../../public/scripts/sim.js#L491)); `input` on each slider ([sim.js:162](../../public/scripts/sim.js#L162));
`click` on play buttons ([sim.js:204](../../public/scripts/sim.js#L204)); in the walkthrough: `change` on Hold
([sim.js:334](../../public/scripts/sim.js#L334)), `click` and `keydown` on each step button (arrow keys, Home, End;
[sim.js:342-351](../../public/scripts/sim.js#L342-L351)), `mouseover`/`focusin` and `mouseout`/`focusout` on the card
([sim.js:385-390](../../public/scripts/sim.js#L385-L390)), `click` on Previous and Next
([sim.js:380-382](../../public/scripts/sim.js#L380-L382)).

## Contracts with other files

- **Simulation pages** provide `<section class="walk" id="walk" data-walk="<key>">`, an `article.paper` with `\( \)` and
  `\[ \]`, captions `.stage__cap`, and a function `Sim.live()` that returns an object of display strings keyed by the
  walkthrough's symbol keys (for example [Double Pendulum.html:746](../../public/simulations/Double%20Pendulum.html#L746)).
  See [walk.md](walk.md).
- **`walk/<key>.js`** must define `window.WALK[<key>]` ([walk.md](walk.md)).
- **`fold.js`** must load before `sim.js` so that `window.Fold` exists when the walkthrough calls `Fold.walk`
  ([sim.js:407](../../public/scripts/sim.js#L407), [fold.js:342](../../public/scripts/fold.js#L342)); it listens for
  `typeset` ([fold.js:402](../../public/scripts/fold.js#L402)). See [fold.md](fold.md).
- **`dataset.js`** adds `Sim.dataset` and **`datalog.js`** adds `Sim.colourMap` to the object made here
  ([dataset.js:17](../../public/scripts/dataset.js#L17), [datalog.js:103](../../public/scripts/datalog.js#L103)); both must
  load after `sim.js`. `datalog.js` uses `Sim.fmt` for every number it prints
  ([datalog.js:86](../../public/scripts/datalog.js#L86)). See [dataset.md](dataset.md) and [datalog.md](datalog.md).
- **KaTeX** files are self-hosted: [vendor/katex/katex.min.js](../../public/vendor/katex/katex.min.js) and
  [vendor/katex/contrib/auto-render.min.js](../../public/vendor/katex/contrib/auto-render.min.js). The KaTeX stylesheet comes
  through `sim.css` ([sim.css:8](../../public/styles/sim.css#L8)).
- **Styles**: `.walk__*`, `.k`, `.is-lit`, `.is-held` ([sim.css:137-172](../../public/styles/sim.css#L137-L172)),
  `.sim-error` ([sim.css:132](../../public/styles/sim.css#L132)), `.skip-link`
  ([sim.css:191](../../public/styles/sim.css#L191)), `html:not(.tex-ready) .stage__cap .tx`
  ([sim.css:228](../../public/styles/sim.css#L228)), `.paper__toc a.is-here`
  ([paper.css:38](../../public/styles/paper.css#L38)). See [../styles.md](../styles.md).

## How to change it safely

- Keep the load order `fold.js` → `sim.js` → `dataset.js` → page script → `datalog.js`. [Line 494](../../public/scripts/sim.js#L494) creates `Sim` afresh, so
  anything attached to `Sim` before it is lost.
- Adding a helper: define it inside the IIFE and add it to the object at [lines 494-507](../../public/scripts/sim.js#L494-L507). Removing or renaming one: grep the
  eleven pages first (the counts above).
- `readPixel` must keep refusing transparent pixels ([line 130](../../public/scripts/sim.js#L130)); the Check of Figs. 9, 10 and 11 relies on it to tell "drawn" from
  "not drawn".
- `tex()` understands only `_{…}`, `^{…}` and `\mathrm{…}` without nested braces. A label with nesting needs a parser
  change, not a different string.
- The walkthrough HTML ([lines 327-377](../../public/scripts/sim.js#L327-L377)) is styled by `sim.css`; class names are a contract with the stylesheet. The step and
  symbol fields are inserted as HTML except `where`, the code excerpt `code` (escaped around its marks by `markup(st.code, true)`)
  and the code column of `syms`, which are escaped ([sim.js:367](../../public/scripts/sim.js#L367),
  [sim.js:372](../../public/scripts/sim.js#L372), [sim.js:375](../../public/scripts/sim.js#L375)).
- After a change, open all eleven pages and check: no banner, the lecture note typeset, every "Now" cell filled (a missing key
  shows `—`), the walkthrough folds. A headless check of all ten pages of the time (before Fig. 11; Chromium, 1.5 s after load) found no page errors
  and a `Sim.live()` value for every symbol key of every walkthrough.

## Notes for maintainers

1. Fixed on 2026-10-15: the unused derivation-card builder, boot call and unused selectors were removed; active equation and walkthrough styles remain (commit [8982ed3](https://github.com/Numa1997/SiteTest/commit/8982ed35e78161ea7cdd82ae1794f44ccfe39f3c)).
2. Fixed on 2026-10-15: the unused isInk helper and export were removed (commit [8982ed3](https://github.com/Numa1997/SiteTest/commit/8982ed35e78161ea7cdd82ae1794f44ccfe39f3c)).
3. Since 3 November 2026 the walkthrough file is loaded from `ROOT + 'scripts/walk/'` ([sim.js:487](../../public/scripts/sim.js#L487)),
   like KaTeX and the translated walkthroughs ([sim.js:431](../../public/scripts/sim.js#L431)), so a page at any depth finds it; before, the
   relative path `'../scripts/walk/'` worked only one folder below `public/`. The project Double Pendulum under Control, two folders
   down, needed the change; for the simulation pages the address is the same.
4. The header comment ([sim.js:1-2](../../public/scripts/sim.js#L1-L2)) lists only the helpers, not the typesetting and the
   walkthrough engine that make up half the file.
5. `playButton` sets `aria-pressed="true"` while the clock is paused and the label reads "Play"
   ([sim.js:202-202](../../public/scripts/sim.js#L202-L202)), so a screen reader announces "Play, pressed" while nothing
   plays. Whether this is intended is not determined from the code.
6. The `error` listener ([sim.js:230](../../public/scripts/sim.js#L230)) reacts to any uncaught error on the page, also one
   thrown by `datalog.js` or a walkthrough file, and always says "This simulation stopped", even if the animation goes on.
7. The "Now" column is looked at every 200 ms ([sim.js:403](../../public/scripts/sim.js#L403)), 5 times a second; since 31 October
   2026 a cell is rewritten only when its text changes and not while the walkthrough is out of view, but the interval keeps running
   while the walkthrough is folded away inside the view. CLAUDE.md asks for "about 4 per second" for readouts of a
   running figure; this column sits outside the figure, so the rule may not apply.

## The Algebra column is typeset (21 October 2026)

`algebra(math)` in `sim.js` splits a step's `math` field at each `<br>`, translates each line from the light HTML it is written in (`<sub>`, `<sup>`, Unicode symbols, upright `<span style="font-style: normal">` words) to TeX with `htmlToTex()`, and typesets it with KaTeX, the same mathematics as the lecture note. A mark `⟦key|…⟧` becomes `\htmlClass{k}{\htmlData{k=key}{…}}`, so hovering still lights the formula, the code and the table together. A line KaTeX cannot read stays as written. The walkthrough is drawn again when KaTeX has loaded (the `typeset` event). Checked on all ten pages: 270 of 270 lines typeset, no sideways scroll at 390 px.

## The page's words in other languages: `_t()` and `T()` (since 23 October 2026)

The first statement of the file ([sim.js:4](../../public/scripts/sim.js#L4)) defines one translator under two names,
`window._t` and `window.T`, unless a page already has a `T`. `_t('Play')` looks the English string up in `window.I18N`, the
table that `scripts/i18n/strings-<lang>.js` sets on a German or Arabic page, and returns the English unchanged when there is no
table (every English page) or no entry. `{name}` placeholders are filled from the second argument, and an entry that is an
object of plural forms is chosen with `Intl.PluralRules` for the page's language when the call passes `n`
(`_t('{n} sources', { n: n })`). The pages pass every word they write for the reader through `_t()`; how the tables are made
and checked is in [i18n.md](../i18n.md).

On a translated page `boot()` also loads the walkthrough in the page's language: when `window.I18N_WALK` is set, the file is
`scripts/walk/<lang>/<key>.js` instead of `scripts/walk/<key>.js` ([sim.js:487](../../public/scripts/sim.js#L487)).


## Long equations (1 November 2026)

A display equation wider than its box is set again in rows, as a typeset page breaks a long line (code appended at the end of
`sim.js`, after `holdUntilShown`; styles at the end of `styles/paper.css`). After the notes are typeset (`typeset` event), each
`.paper .katex-display` gets a hidden sibling `.eq-rows` holding the same TeX (from KaTeX's own annotation, without its `\tag`)
typeset as `\displaystyle` inline maths, which the browser may break. The TeX of the note is never changed.

- An `aligned` or `gathered` block is split into its rows; alignment marks are dropped and a second column gets its own row.
- Each row is cut into pieces: the left-hand side with its first relation and what follows, then each further relation of the
  chain (`=`, `≈`, `⟹` …) with the stretch after it. Pieces are kept whole, so a row breaks before a later relation first.
- A piece wider than the row by itself breaks at `+` and `−` between brackets, never inside a bracket (since 16 December 2026; before,
  a bracket too wide by itself was broken inside, which left its two halves on two lines, and `\left( … \right)` pairs were
  rewritten as `\Bigl( … \Bigr)`, which let fractions stick out of them). A bracketed piece still too wide for the row is set
  smaller, down to 0.7 of the text size, and only then scrolls in its own space (`bf-scroll`). `eqScan` records each token's bracket
  depth for this. In that breakable form a phrase of words (`\text{…}` with spaces, outside brackets and subscripts) may break
  between its words (17 December 2026: "the angular momentum of the whole pendulum about the fixed pin" in (1.11) ran out of its row
  on phones). An Arabic phrase is kept whole, because its words would come out in left-to-right order.
- Pages with `data-bracket-fit` on `<body>` (Fig. 13) load `scripts/bracket-fit.js` before KaTeX, which sizes the brackets of every
  formula to what they hold and keeps inline formulas from breaking inside a bracket: see [bracket-fit.md](bracket-fit.md).
- A row that runs on is indented 2rem (the same in every language); the number stays at the right, centred on the rows; a piece no row can hold (a fraction or
  matrix wider than the column) scrolls inside its own space, clear of the number.
- The choice is made per equation and again whenever its box changes width (a phone turned, a fold opened, the data panel opened
  beside the note), when a font arrives, and before printing. An equation that fits keeps its original one-line form.

Measured on 1 November 2026 (`notes/verify.mjs`, and a probe of every display at 1440, 1600 and 390 px): equations wider than
their box went from 1 to 0 at 1440 px, from 20 to 0 at 1600 px and from 112 to 9 at 390 px. The 9 are each one fraction or matrix
wider than a phone column; making them fit needs the maths rewritten in the note. German: the same (0, 0, 9). Arabic: 1, 3 and 24,
because the Arabic pages set the text, and so the maths, larger in the same column; the pieces left are single fractions,
matrices or products of bracketed factors, which have no + or − to break at. The Arabic pages isolate every formula
(`i18n.css:36`, `unicode-bidi: isolate`), which keeps it on one line; the rows lift that (`unicode-bidi: normal`), the maths
being left to right anyway. Every one of the 195 display equations of the
eleven notes, in every form, typesets without a KaTeX error.
