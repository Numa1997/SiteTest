# Fig. 13 · Spirographs in Momentum Space, the Flower Hunt, the dashboard and the films

Published 8 November 2026 at Numa's word. English only (`ENGLISH_ONLY` in `tools/i18n/build.py`). In the catalog
(`public/scripts/catalog.js`, entry `momentum-spirographs`, fig 13; its German and Arabic catalog strings are not translated, as Fig. 12's)
and in the Fig. links of every simulation page since 10 November 2026 (the two project pages, double-inverted-pendulum and rods-in-liquid,
carry no Fig. list).

## The physics, in one place

A compound double pendulum: two equal uniform rods (1 kg, 1 m, g = 9.8 m/s²), angles θ₁, θ₂ from straight down, conjugate
momenta p₁, p₂. Hamilton's equations for the general family (masses, lengths, rods or point masses) are in the head comment of
`public/simulations/momentum-spirographs.html` and in `tools/fig13/chaos_map.py` (`coefficients`, `deriv`).

- **Momentum space** is only where a pendulum is placed: each one hangs still and is kicked with the (p₁, p₂) of its place.
  What it draws is the real path of its lower rod's tip, as a long exposure.
- **The tip as a complex number.** With z = x + i h, x = l(sin θ₁ + sin θ₂), h = −l(cos θ₁ + cos θ₂), so
  z = −i l (e^{iθ₁} + e^{iθ₂}): the two rods are two rotating arrows. The plane of z is the wall the pendulum swings in.
- **The butterfly** is the periodic orbit kicked with p = (3.557312977, 12.211005484) kg·m²/s: its state returns after
  T = 2.659405 s to about 1e-11 (Newton's method, DOP853, `tools/fig13/butterfly.py`), θ₂ having gained exactly 24 turns.
  Trace of its return map 2.000385: weakly unstable, an error grows by about 2 % per lap. Energy 390.78 J, far above the
  ±19.6 J range of the potential, so the motion is close to the integrable g = 0 rotor.
- **Turning the paper.** Each instant is the point (x, h, τ), τ = k·(age). Turned by φ about the vertical axis through τ_c:
  screen x = τ_c + (τ − τ_c) cos φ + x sin φ, screen y = h. φ = 0 is the wave h(t); φ = 90° is the path (x, h).

## Pages (public/)

| File | What it is |
|---|---|
| `simulations/momentum-spirographs.html` | Fig. 13, the one page that holds everything (11 November 2026; the sheet's layout, handles and speed redone 20 November 2026, see the end of this page): the live grid over the chaos map with its bar of buttons and the pinned pendulum; a guide of six jumps at the top; the stations of section `#inside`, each opening in place in a frame (`#butterfly` the dashboard, `#hunt` the flower hunt, `#catch` the live catch, `#films` the eight films, each started by its own button); and one lecture note, since 12 December 2026 the story in 21 chapters and appendices A to D (187 numbered equations), written into the page by `tools/fig13/story_build.py` from `notes/fig13/readability/chapters/*.md` (see "The story on the page" at the end). **Since 13 December 2026 the page is one story** (see "One story" at the end): start film, the sheet, the list of fifteen films, then six parts in which every film and station sits in its chapter. |
| `scripts/fig13-eye.js` | The animation and graph of section `#eye`, "Act I · What the map is" (titled "One strike, one point" since 1 December 2026; see "The eye as one story" below). An animation of 31 s in five steps, with Play, a step button for each step and a time slider: (1) two strikes and their twins integrated live (the equations, step, twin offset and capped-distance measure of `chaos_map.py`), at the centres of map pixels (703, 324) in the pupil and (694, 287) in the iris, the live value shown beside the pixel's (iris: 0.923 live, 0.922 map; near these strikes the two agree to 0.0023, the 8-bit rounding of the image); (2) the map revealed row by row; (3) the ellipses K = 9.8, 29.4, 39.2 J and the pupil; (4) the iris band and 196 J; (5) the fold lines, the lashes. Below it a graph: share of strikes with v > 0.5 against the strike's energy, 48 bins evenly spaced in log K from 0.5 to 5000 J, counted from the map image in the browser (the same pixels the sheet shows; the bands give 0.0 %, 42.4 %, 63.8 % and 2.3 %, as the note's table). Tap the graph (or arrow keys) to pin an energy: the share is read out below and its ellipse is drawn on the eye. The animation starts when it comes into view and stops off screen; it follows the page's Night / Paper choice. Measured 24 November 2026: ready within 1.5 s, 60 frames a second on a phone-sized and a desktop screen. |
| `scripts/fig13-straight.js`, `images/fig13/eye-struck.webp`, `eye-spin-fold.webp`, `eye-unrolled.webp` | "The eye, straightened" (section `#straight` of the Fig. 13 page, between the eye and the repeating motions). Three drawings of the same fine chaos maps, written by `tools/fig13/spin_fold.py … web`; no pendulum is run. **As struck**: the page's axes (p₁ across, p₂ up, ±14.4 × ±8.1), with the energy ellipses 9.8, 29.4, 39.2 J, the two streaks and the spin and fold axes drawn in. **Spin and fold**: axes X = (p₁ + p₂)/√(2I_s) and Y = √(μ/2)(ω₂ − ω₁), I_s = 8/3 kg·m², μ = 7/96 kg·m², on which K = X² + Y², the ellipses are circles and the streaks sit at ±60° (cos² = I_f/I_s = 1/4: the folded stick has a quarter of the straight stick's moment of inertia). **Unrolled**: direction atan(Y/X) from −90° to 90° across, energy 1 to 3000 J on a log scale up (the whole-sheet map, grey beyond its edge); drawn 4:3 below 640 px. Each view has its explanation in plain words: why the sheet leans (the two momentum axes stand at 139° by energy), why 60°, the near mirror symmetry (same verdict at mirrored strikes 69 % in the iris, 97 % above 196 J), which of the two numbers of a strike matters where, and that the lower edge of the band depends on the watch time (pure spin: chaotic from about 16 J at 6.67 s, about 12 J at 26.67 s; measured on the two maps). Lettering is set by the page in the house mono font over the pictures. A tap pins a strike, which stays pinned across the three views, and reads its momenta, spin energy X², fold energy Y², their sum, the split angle and whether fold exceeds three times spin. Since 1 December 2026 the figure sits inside section `#straight`, "Act II", and the text around it is the story described under "The eye as one story" below; the exact matrix block is a fold-out ("The transformation, exactly") and the literature list (`#st-lit`) moved to the end of `#sixty`. Before that, two text blocks (27 November 2026): **What the sheet shows, and the transformation, exactly** (`#st-exact`): what a point, the two axes and the brightness mean; the role of gravity (d(p₁ + p₂)/dt = −(g/2)(3 sin θ₁ + sin θ₂)); the matrix T = [[√3/4, √3/4], [−(5/4)√(3/7), (11/4)√(3/7)]], its inverse [[11/(4√3), −√(7/3)/4], [5/(4√3), √(7/3)/4]], determinant 3/√7, and its factorisation T = Q·D·S into the shear S = [[1, −3/2], [0, 1]] (amount C/B), the stretch D = diag(√(6/7), √(3/2)) and a rotation Q by −62.114°; p₁ − (3/2)p₂ = (7/12)ω₁; zero coupling removes both the shear and the chaos. All of it is derived from the Lagrangian and checked symbolically in `tools/fig13/spin_fold_check.wl` (run 27 November 2026 in the Wolfram Language: K − X² − Y² = 0 for the rods and for general A, B, C; streaks at ±60°; p₂ = angular momentum of the lower rod about the elbow, p₁ + p₂ = total about the pin). **What others have found** (`#st-lit`): Heyl 2008, Rafat, Wheatland & Bedding (arXiv:0812.0393), Dullin 1994, Haham & Kol (arXiv:2608.20276), Shapiro's lecture notes, each read in full text and quoted, and a plain statement of what was not found in them (the strike map on spin and fold axes, the 60°). Tested 26 November 2026 in Chromium at 390 px and 1440 px: a strike on the note's line p₁ = 0.6697 p₂ reads 60.1° to 60.2°; no overflow, no errors. |
| `scripts/fig13-families.js`, `images/fig13/families-petals.webp`, `families-stability.webp`, `chaos-sheet-fine.webp`, `chaos-eye-fine.webp`, `chaos-zoom0.webp` … `chaos-zoom5.webp` | "Where the repeating motions live" (section `#families` of the Fig. 13 page, between the eye and the catalogue) and "Into the border between order and chaos" (`#zoom-title`). The script computes nothing about the pendulum: it shows pictures made once and explains each. First figure, four views: the family lines of closed orbits coloured by petals |n₁ − n₂| (butterflies white; `closed_map.py` 1920 × 1080, painted over the fine chaos map at half strength); the same lines coloured by stability (`closed_stability.py` on 258,868 line points: stable 20.5 %, neutral 28.6 %, unstable 42.3 %, unstable with flip 8.7 %); the fine chaos map of the whole sheet alone (3840 × 2160 strikes, 6.67 s, 5.5 % chaotic); the eye close (±14.4 × ±8.1 kg·m²/s, 26.67 s, 37 % chaotic). Each view has its own legend and its own explanation in plain words under the picture. Measured with `tools/fig13/families_ground.py`: 0.5 % of stable, 0.0 % of neutral, 7.2 % of unstable and 74 % of flip-unstable line points lie on chaotic ground (v > 0.5); the median growth of a push per lap is 1.35 for unstable and 62 for flip-unstable. Magnify 1×, 2×, 4× (the picture then scrolls); the 228 catalogue orbits are small rings (off by default below 760 px). Nothing reacts to the pointer crossing: a tap pins a strike (snapping to a ring within 22 px) and reads, in a fixed place under the picture, its two momenta, its energy K = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂², and the nearest catalogue orbit, with **Run it in the catalogue** (`window.__fig13cat.choose`). Second figure: seven pictures, the sheet and six zooms of about 8× each down to a width of 0.000244 kg·m²/s (291,271 times closer), computed on two GPUs by `kaggle_fractal.py` (float64, RK4, the map's own measure) and painted by `render_fractal.py`; step buttons, Play, and a frame on each picture marking the next (tap it to go in). Chaotic share at the six zooms: 47, 51, 48, 49, 47, 46 %. The text gives the fractal argument, the uncertainty exponent 0.45 (dimension near 1.55) and the limit set by the watch time. The arrays behind the pictures are not in the repository (output of the private Kaggle notebook). Tested 26 November 2026 in Chromium at 390 px and 1440 px: no page overflow, no script errors, hover changes no text. |
| `scripts/fig13-ratios.js`, `data/fig13/ratios/index.json`; in R2: `/r2/data/fig13/ratios/2026-12-03/` (`pictures/*.webp`, `maps.json`, `arrays/*.npy`, `kaggle/`, `checks/`) | "Change the pendulum, keep the question" (section `#ratios`, after the catalogue; 2 December 2026, branch `fig13-ratio-study`, not yet on `main`). Two figures side by side (one above the other below 1100 px). **The shape**: sliders μ = m₂/m₁ and λ = l₂/l₁ (nine values each, 1/4 to 4 in factors of √2: 81 maps, one per pair, no interpolation), watch τ (10.43, 20.87, 83.48 in √(l₁/g)) and twin offset (1e-6, 1e-4 rad); the map is drawn on spin and fold axes X, Y in √(m₁gl₁) (window ±14.2 × ±8 for equal rods, scaled by √((1 + 2μ + μλ)/4) so every map reaches the same multiple of its own top energy: 16 times at the top edge, about 67 times in the corners), so the energy curves μλ, 1 + 2μ, 1 + 2μ + μλ are circles and the fold lines stand at ±α, cos²α = I_f/I_s. Other watch times and offsets exist for equal rods only; moving one sets μ and λ back to 1 and says so. **The units**: sliders m, l (both rods alike) and g at 0.5, 0.75, 1, 1.5, 2 times 1 kg, 1 m, 9.8 m/s², one at a time, on the page's own axes (p₁ ±35.6, p₂ ±20 kg·m²/s) and watch (6.67 s); the text gives the three reasons these knobs change the picture although the shape does not change. Every number shown and every curve comes from `maps.json` (coefficients, energies, α, chaotic share, watch, steps), written by `notes/fig13/ratio-study/paint.py` from the Kaggle output (lossless WebP, 1280 × 720, 97 pictures, 7.7 MB); the script computes no pendulum. Since 3 December 2026 all files of the study live in Cloudflare R2 (bucket `phyein-usul-runs`, keys `data/fig13/ratios/2026-12-03/…`, served by `worker/r2.js` under `/r2/`), not in the repository: the 97 pictures, `maps.json`, the 97 raw arrays (`arrays/<name>.npy`, float32, 720 × 1280, the mean capped twin gap d), both Kaggle runs' `maps.json` and `progress.log`, and the checks of `post_run3.py` (merged index, measures, contact sheet). `notes/fig13/ratio-study/r2_store.py` stored them (a key is never overwritten; each upload is read back and its size and SHA-256 compared) and wrote `data/fig13/ratios/index.json`, the only file of the study in the repository; the page fetches `maps.json` and each picture through `/r2/` and checks its size and SHA-256 against that index before using it. Proved 3 December 2026 on all 97 maps: stored chaotic share equals the share recomputed from the arrays exactly; stored α equals cos²α = I_f/I_s from μ, λ to 2.5e-14°; every picture is opaque and every pixel equals the ramp colour of its stored value (gap 0 of 255). All 81 slider positions load their picture in Chromium with no error. Only the sliders change the figures; the words under them are rewritten at most four times a second. Test hook `window.__fig13ratios`. The derivation is section 9 of Part I of the note, "Other proportions" (`#n-ratios`, equations 34 to 41). |
| `scripts/fig13-catalogue.js`, `scripts/fig13-catalogue-data.js` | "The catalogue of closed drawings" (section `#catalogue` of the Fig. 13 page, after the eye). 228 closed orbits, each one strike from hanging still: the 14 of the flower hunt and 214 found on the family map (`tools/fig13/closed_map.py`, `closed_pin.py`), one of each mirror pair. The data file holds only strike, period, turns per lap of each rod (n₁, n₂), energy and the stability index s (trace of one lap's monodromy − 2, `closed_stability.py`; it reproduces the flower hunt's traces on its 14 orbits to 0.001, the unstable flower −14.82 against −14.79). Every picture is integrated in the browser from the strike (RK4, steps ≤ 0.2 ms). Tiles: the drawing, (n₁, n₂), energy and period, a bar coloured by stability (53 stable |s| < 1.99, 81 neutral within 0.01 of ±2, 94 unstable). Filters (all, stable, neutral, unstable, flowers n₁ ≠ 0, butterflies n₁ = 0, the first 14) and order (energy, period, petals |n₁ − n₂|, stability). Tapping a tile runs that pendulum in the viewer over its faint ideal lap; **Push it** turns the upper rod by 0.02 rad, so stability is seen directly; **Show its strike on the sheet** pins the strike on the sheet (`window.__fig13.strikeAt`). The viewer runs only while on screen. Measured 25 November 2026 in Chromium: closure of the tip after one lap in the browser 4e-9 to 1.3e-4 m (five orbits from lowest to highest energy); tested with touch at phone width and at 1440 px. |
| `images/sims/momentum-spirographs.webp` | Fig. 13's card picture on the simulations list, 800 × 500: the eye, drawn by `tools/fig13/eye_thumb.py` from the chaos map with the pupil, iris and fold lines over it. |
| `simulations/flower-hunt.html` | The flower hunt: a garden of closed flowers and butterflies, a bench to test any kick, study notes. Since 13 December 2026 a visit to its own address goes to the station `#hunt` in chapter 12 of the story (a script in its head; `?embed=1` stays). |
| `simulations/butterfly-dashboard.html` | The dashboard: complex plane, h(t) to the right joined by a horizontal line, x(t) below joined by a vertical line, both wave panels turned by φ (by itself or by hand). A wheel and the butterfly. Wide and tall (phone) layouts are chosen by the width of the figure. Test hook `window.__dash`. Since 13 December 2026 a visit to its own address goes to the station `#butterfly` in chapter 11 of the story. |
| `simulations/fig13/bell.html` | Film: the bell above the floor (3-D), r = 2l cos(Δ/2). |
| `simulations/fig13/turning.html?scene=wheel\|butterfly` | Film: turning the paper, with the deck of earlier pictures. |
| `simulations/fig13/together.html` | Film: six pictures on one clock; the phone layout on a portrait screen. |
| `simulations/fig13/dive.html` | Film, phone first: from momentum space into one cell, then the exposure grows from an eye's 0.1 s to one lap. |
| `simulations/fig13/reem.html` | The film player, written by `film_page.py`: the eight live parts in order (the gift For رِيمْ, the construction, the catch, the dive, six pictures, turning the paper twice, the bell). `?part=k` starts at part k; `?embed=1` (inside the Fig. 13 page) hides the back link and tells the page each part's shape. The gift film itself (`tools/fig13/gift/reem.html`) writes رِيمْ and فَرَاشَتُكِ (each traced from a plate Numa chose) with 640 arrows each, then the butterfly by two arrows, then its dashboard with the paper turning, then the exact strike and why it is not chaos. Labels and captions in Instrument Sans. No recorded video is on the site. |
| `simulations/fig13/construction.html` | The player with the construction film alone (`tools/fig13/gift/construction.html`): h(t) beside the plane, x(t) below, the two time axes joined by a 45-degree mitre; for each instant a level and an upright line cross at the tip of the pendulum; a wheel first, then the butterfly. |
| `simulations/fig13/catch.html` | The player with the interactive catch alone (`tools/fig13/gift/catch.html`, drawn live from `pendulum.js`). The pendulum starts at rest with both rods nearly straight up, (θ₁, θ₂) = (2.85, 3.0) rad, and tumbles free at real speed. The reader can drag the tip (both rods follow, by the two-rod elbow construction; time stands still while held; works with a finger, tested with touch events), press Random chaos, or choose a strike on the eye. Nothing happens until the reader asks: **Catch it** asks for the pattern shown (first the 24-turn butterfly); **Choose a pattern** opens fourteen tiles, the ten flowers and four butterflies of the flower hunt (`PEND.TARGETS`, the strikes of `public/scripts/fig13-hunt-data.js`), each drawn live from its strike, and a tap asks for that one from wherever the pendulum is, also from another pattern (`Run.setTarget`). The motor at the top pin is drawn as a direct-drive torque motor (torque constant 2.5 N·m/A, assumed). Butterflies (swinging orbits): pump and steer, wait, catch with the periodic gains, as before. Flowers (whirling orbits, `design().whirl`): the motor sets the energy and the mean angular momentum p₁ + p₂ with τ = a θ̇₁ + b, then turns the whole flower into place by detuning the angular momentum in proportion to the turn ψ (`Run.whirlTau`, `phase`; six flowers), or hands over to the periodic gains (four flowers whose upper rod reverses during the lap). **Let go** switches the motor off. Measured in Node 22 on 12 November 2026, 60 starts per pattern, press after 4 s, held = still caught six seconds or six laps later, 300 s allowed: every flower 60 of 60 without starting over, median 2.6 to 5.7 s, slowest 14 s; butterflies of 12, 18, 24, 32 turns: 56, 60, 60, 60 of 60, median 12, 8, 21, 35 s, slowest 161 s; for the 24-turn butterfly the first catch holds in about six of ten tries (26 of 40 press times, 30 of 60 poses, 48 of 80 poses). The flower laws exist only in `pendulum.js`; there is no second implementation in Python to compare with. With `?auto=1` (the gift's sequence of films) the motor comes on by itself after 6 s for the butterfly, holds four laps and lets go, and the controls are hidden. |
| `simulations/butterfly-catch.html` | Catching the butterfly: the live catch (`fig13/live-catch.html` in a frame) with **Random chaos** (random angles and momenta) and **Choose a strike** (a tap on the Fig. 13 chaos map, p₁ ∈ [−12, 12], p₂ ∈ [−8, 16], strikes both rods from rest), each restarting the run computed live; then the lecture note on the theory and the method (13 sections, 15 numbered equations, the phase diagram, the checks). Body in `tools/fig13/catch_note_body.html`. English only. Since 13 December 2026 a visit to its own address goes to the station `#catch` in chapter 14 of the story; its note is chapter 14. |
| `simulations/fig13/watch-wall.html` | Film 14 of the films panel, *One kick, one map, one book: the parting time* (7 December 2026, organiser thread), poster `images/fig13/films/14.webp` (since 12 December 2026 a frame of the v2 film at 119 s; the earlier title card came from `tools/fig13/organiser/poster14.html`). Unlike films 1 to 13 it is not drawn live: its data (the parting time of millions of strikes) is in R2, so the page plays the rendered MP4, since 12 December 2026 the repaint on colour scale v2, `/r2/data/fig13/fractal-time/runs/film-combined-v2/fig13-one-kick-one-map-one-book-v2.mp4` (6:22, 1080 × 1920, SHA-256 e89d1723…, index `notes/fig13/runs/r2/film-combined-v2.json`); the first render (`film-combined/…`, c978c6e6…, the 5 December scale running the other way) stays in R2, unused. It speaks the panel's protocol: `FILM.frames()` is the duration × 30, `__ready` is set on `loadedmetadata` (or on an error, with a note and 382 s assumed), `renderFrame(f)` seeks when more than 0.5 s off, plays at 0.5, 1 or 2 × from the panel's frame rate while calls keep coming, and pauses 250 ms after they stop. Written by hand, listed in `film_page.py` as `WATCHWALL`. |
| `simulations/fig13/film.html` | The whole gift as one film, computed and drawn live in the browser, nothing recorded: the eight parts of `reem.html` (the same list), played in order; the page keeps the clock and asks each film for frame f. The motion comes from `pendulum.js`: the pendulum's Hamilton equations integrated by RK4 (the butterfly from its strike, matching `orbit24.json` to 4e-7 rad); for the catch, the orbit, its step maps and the motor's periodic-LQR gains are computed at start (about 0.1 s, gains equal to the Python ones to three decimals) and the controller of `butterfly_control.py` runs as the film plays (when it is caught depends on the device's arithmetic, see `catch.html` above); the catch film's clock follows the phases (chaos at half speed, the motor at a quarter, from a second after the catch at half). Play/pause, previous, next, from the start, Night/Paper, progress; loops. Written by `tools/fig13/gift/film_page.py`. The same film as one MP4 (about 60 MB) is too large for Cloudflare's 25 MiB per file; it is made from the three masters with ffmpeg and not committed. |

The four films are generated: edit `tools/fig13/gift/*.html` and run `python3 tools/fig13/gift/publish_films.py`, which rewrites the
asset paths, adds the two security meta tags and a link back to the dashboard. Opened without `?film=1` they loop live.

## The eye as one story (1 December 2026)

The explanation of the eye is told as one story in three acts, driven by seven questions (taken in the order 1, 2, 7, 3, 4, 5, 6):
what one point and its axes are (1), where gravity is (2), what "gravity off" means (7), why the eye leans (3), what the straightening
transformation is, why it can be undone and why this one (4), whether straightening changes the pendulum and which machines have an
upright map (5), and why 60° (6). The same story is told in four places, kept in step:

- **The page.** `#eye` "Act I · What the map is" (heading "One strike, one point"): a strike sets two angular momenta; the colour test;
  the existing animation and graph; where gravity is (place of a point and strike energy contain no g; thresholds and colour are
  gravity's; without gravity two conserved quantities and no chaos); gravity off as the pendulum lying flat on an air-hockey table, why
  that is allowed at the strike and for hard strikes, and not in the iris. `#straight` "Act II": the tie (push on the lower rod alone:
  ω = (−2.57, 6.86) rad/s), the lean (22.5°, 3.49, 138.6° by energy), the same pendulum described by the angles φ = (11θ₁ + 5θ₂)/16 and
  Δ = θ₂ − θ₁ (the centre of the act: T is the momentum map in these angles, scaled to √J), the three-view figure, shear/stretch/turn as
  one way to animate it, the fold-out "The transformation, exactly", the striking machine (hammer at 16l/11 below the pin: pure spin;
  elbow motor: pure fold) and the different machine with no tie. `#sixty` "Act III · Why 60°" (new section): the elbow's valley L²/2I(Δ)
  on the table, I_s = 4 I_f and the 60°, the lines p₁ = (19 ∓ 4√21)p₂, gravity back on (separatrix, shares near the lines, mirror
  agreement), what others have found. Each act opens with what it answers (`p.act`, `p.act__lede`) and ends with a line leading into the
  next (`p.act__next`); `#families` and `#catalogue` gained the same lead-in and lead-out lines. Eight drawings sit inline on white plates
  (`figure.story`), written into the page between `<!-- story:NAME -->` markers by `python3 tools/fig13/derivation_figs.py --page`
  (strike, table, tie, angles, twelve, moves, strikers, barrier), in IBM Plex Sans; below 640 px wide each plate keeps the drawing
  600 px wide and scrolls sideways, so its lettering stays about 11 px. The reader-visible words "flower" and "petals" left in
  `fig13-families.js` and `fig13-catalogue.js` became "rotating orbit" and "lobes" (filter button "Rotating", order "by lobes").
- **The lecture notes** `notes/fig13/derivation/straightening.md` → `straightening.pdf` (17 pages, 17 sections, 42 numbered equations,
  12 figures), built by `notes/fig13/derivation/build.cjs` (run from the repository root with `NODE_PATH` pointing at a folder holding
  `katex` 0.16.11 and `playwright`; fonts and KaTeX CSS come from `public/`). Markup: `@part`, `## Title {#key}`, `$$ … $$ {#key}`,
  `@figure NAME | caption`, `@box Title | text`, references `@{key}` (figures `@{fig:NAME}`); the builder refuses a key used twice.
  Every number: `tools/fig13/derivation_numbers.py`; every figure: `tools/fig13/derivation_figs.py notes/fig13/derivation/figs` (JPEG
  copies of the two map pictures keep the PDF at 1.2 MB). The PDF is copied to `public/simulations/fig13/straightening-derivation.pdf`.
  Checked by the repository agents run as general agents: `derivation-checker` (`notes/fig13/check.md`: 94 rows, 88 verified, 4 wrong,
  all four corrected) and `referee` (`notes/fig13/referee.md`; its faults corrected: unresolved reference in display maths, keys used
  twice, equation numbers over formulas, Figure 6 arrows, symbols with two meanings, a question as a heading, the striking machine's
  formulas written for symbols, a section on method and limits, links in the sources).
- **The films** and **the note on the page**: see `notes/fig13/cowork-state.md` for their state.

## Tools (tools/fig13/)
| `kaggle_fractal.py`, `render_fractal.py` | The chaos map fine and deep, on Kaggle GPUs: the measure of `chaos_map.py` (twin 1e-4 rad, RK4 h = 0.05/120 s, capped distance, 64-bit) in numba-CUDA, checked in the run against the same code on the processor (largest difference 8.75e-11 on 4096 strikes). Run 26 November 2026, private notebook `numakoudsie/fig-13-chaos-fractal-fine-and-deep`, two Tesla T4, 2.58e8 pendulum steps a second, 2 h 24 min: the whole sheet 3840 × 2160 (6.67 s watch, 512 s; chaotic share 5.5 %, as the 1280 × 720 map), six nested zooms of 1920 × 1080 with a 26.67 s watch, each 8 times smaller and centred on the most mixed spot of the last (widths 8 to 1/4096 kg·m²/s, magnification up to 32,768; chaotic share 47, 51, 48, 49, 47, 46 %: the boundary stays mixed at every scale), and the eye 3840 × 2160 (|p₁| ≤ 14.4, |p₂| ≤ 8.1, 26.67 s watch, 37 % chaotic). `render_fractal.py FOLDER` paints the downloaded arrays. The arrays (113 MB) are not in the repository. |
| `kaggle_ratio_study.py` | The 97 maps of section `#ratios` on Kaggle GPUs, in two runs chosen by `PART`: `all41` (run 2, 2 December 2026: the 41 maps below, 6947.7 s) and `grid9-new` (run 3, 3 December 2026: the 56 maps that widen μ, λ to nine values each, 1/4 to 4 in factors of √2, 8886.1 s, i.e. 2.610e8 steps a second; GPU against processor 3.07e-6, limit 1.96e-3). `notes/fig13/ratio-study/post_run3.py` merges the two runs with loud checks and writes the 9 × 9 contact sheet. Run 2: (numba-CUDA, float64, RK4, the measure of `chaos_map.py` operation for operation, coefficients passed per map). 25 maps over μ, λ in natural units (m₁ = l₁ = g = 1) on spin and fold axes, the step shrunk by √(μ_f/μ_f(1,1)) where the fold is lighter than for equal rods (up to 76 778 steps); two more watch times and one more offset for equal rods; 13 SI maps over m, l, g, the step shrunk by m l² below 1 kg·m² (up to 64 000 steps), the centre one being the published map. It first compares 4096 strikes with the processor, then measures its speed. Planned from 2.58e8 pendulum steps a second: 7319.1 s of computing. Tested in the workspace 2 December 2026: the processor kernel equals `chaos_map.twin_map` exactly (40 strikes × 16 000 steps); K = X² + Y² on every natural grid to 2.4e-15; halving the step at the highest-energy corners changes the gap by at most 2.5 % of about 1e-3 (v = 0 either way). `FIG13_SMOKE=1` (tiny) and `FIG13_PREVIEW=1` (160 × 90, full watch, processor) run without a GPU. `notes/fig13/ratio-study/paint.py` paints the output (ramp of `render_fractal.py`, no sharpening) and writes `maps.json`. |
| `ratio_study_check.wl` | Wolfram Language check of section 9 of the note for any two uniform rods: mass matrix and potential from the rods' centres, the strike, natural units (only μ, λ remain), the energies μλ, 1 + 2μ, 1 + 2μ + μλ, spin and fold with a = (A + C)/(A + B + 2C), shear C/B = 3/(2λ), least energy L²/2I(Δ), cos²α = I_f/I_s, I_f > 0 always. 22 of 22 true (2 December 2026). |
| `render_stability.py` | The family lines coloured by stability, from `closed_stability.py`'s array: on the full sheet 258,868 closed orbits pinned (40 min on 4 cores): 25.6 % stable, 65.8 % unstable, 8.7 % unstable with a flip each lap. |
| `closed_map.py`, `closed_pin.py`, `closed_stability.py`, `catalogue_build.py` | The closed orbits of the sheet. A strike from hanging still closes exactly when, at some time t*, both rods are straight (up or down) together; the lap is then T = 2t* and the rods have made θᵢ(t*)/π turns (checked on the flower hunt's 14). `closed_map.py W H TMAX OUT.npz` records, for every strike of a grid and each of the first 12 times the upper rod passes straight, the lower rod's signed distance from straight; a sign change between neighbouring strikes with the same turn numbers marks a family of closed orbits (1920 × 1080, 3 s: 452 s on 4 cores). `closed_pin.py` picks one strike per class, bisects to the exact strike and checks closure after one lap. `closed_stability.py` computes the stability index (and, given a map, for every line point). `catalogue_build.py PINNED.json` writes `public/scripts/fig13-catalogue-data.js`. |
| `families_ground.py` | `families_ground.py STABILITY.npy SHEET.npy`: for each stability class of the family-line points, its share, the share lying on chaotic ground of the fine chaos map, and the median growth of a push per lap. The numbers quoted in section `#families`. |
| `spin_fold.py` | `spin_fold.py SHEET.npy EYE.npy OUTDIR`: the eye redrawn in the coordinates X = (p₁ + p₂)/√(2I_s) (spin: the pendulum turning as one straight stick, I_s = A + B + 2C) and Y = √(μ/2)(ω₂ − ω₁) (fold: the elbow bending, μ = det M / I_s). It asserts K = X² + Y² on 1000 random strikes, prints the angle of the note's lines (9) from the spin axis (±60.000°, = acos √(I_f/I_s) with I_f = A + B − 2C), writes `eye_spin_fold.png` and `eye_unrolled.png` (direction against energy), and measures how often mirrored strikes (fold reversed) get the same call: 97.4 % above 196 J, 83.8 % from 39.2 to 196 J, 69.4 % from 9.8 to 39.2 J. With a fourth argument `web` it writes the three pictures of section `#straight` without lettering. |
| `derivation_numbers.py` | Every number of the lecture notes on the eye, computed exactly in SymPy (mass matrix, strike energy, tilt, 138.6°, the angles φ and Δ, T and its inverse, det T = 1/(2√det M₀), shear, stretch and turn, the hammer at 16l/11, the elbow motor, the valley L²/2I(Δ), the 60° and the two lines); each formula is asserted, so a wrong one stops the script. `python3 tools/fig13/derivation_numbers.py OUT.json`. |
| `derivation_figs.py` | The figures of the lecture notes as SVG, every coordinate from the formulas; `--page` writes eight of them inline into the Fig. 13 page in the house font. |
| `spin_fold_check.wl` | Wolfram Language script: derives the mass matrix of the two rods from the Lagrangian and checks every formula of section `#straight` symbolically, for the rods and for a general double pendulum; expected outputs are in its comments. |
| `gift/eye.html` | Film "Why the map is an eye", made 27 November 2026; since 30 November 2026 film 10 of the films panel (published as `simulations/fig13/eye.html` by `publish_films.py`, listed in `film_page.py` as `EYE`, poster `images/fig13/films/10.webp`), opened also by a card "Watch the film" at the top of sections `#eye` and `#straight` (`data-film="10"`). It has the night plate only: Paper in the player leaves it dark. 1080 × 1920, 30 frames a second, 3885 frames (129.5 s), 16 scenes with a caption each (kicker, title, one sentence, rising in line by line). The pendulum and its twin (0.0001 rad apart) are integrated in the page (RK4, steps of 1/2400 s; energy drift over 6.67 s: 6e-9 J); the iris strike (3.03, 4.03) parts from its twin (tips 0.13 m apart after 2 s, 2.4 m after 4 s), the pupil strike (3.53, 1.97) stays within 0.0002 m. The dots and the map are read from `chaos-sheet-fine.webp`. The linear map is animated as shear (s from 0 to 3/2), stretch (× √(6/7), × √(3/2)) and turn (62.114°); the matrix at the end equals T of `spin_fold_check.wl` to 2e-13, and the film then runs the three moves backwards. Every move is eased with smootherstep. The film carries its own checks (`FILM.checks()`: the matrix against its closed form, the moves undone at the end, energy drift, the twins parting or staying, the energies shown, reading time per scene), printed by `.claude/skills/explainer-film/scripts/check_film.cjs`. How it was made, as a method for any film, is the skill `.claude/skills/explainer-film/` (SKILL.md, three reference files, a working template, scripts to check, lay out stills and render, the three house fonts with their licences, and a copy of this film with its map picture as the worked example). Since 30 November 2026 the skill is self-contained: it runs from any folder, tested from a copy outside the repository. Frames: `node tools/fig13/gift/render.cjs dark OUT 1 all eye x 1080x1920` with a server on port 8766 at the repository root. |
| `gift/axes.html` | Film "Spin and fold in a real pendulum" (30 November 2026), the sequel to the eye film; since 1 December 2026 film 11 of the films panel (published as `simulations/fig13/axes.html`, poster `films/11.webp`, card in `#straight`). 1080 × 1920, 3495 frames (116.5 s), 13 scenes. Top: pendulums in real space, integrated in the page (RK4, 1/2400 s); bottom: the strike plane, first as on the page, then straightened by the three moves. It shows that straightening renames strikes and moves no pendulum; with gravity off, a push on the lower rod alone turns the upper rod backwards (ω₁ = −2.571 rad/s, the tie), p₁ = 1.5 p₂ keeps the upper rod still at the strike (the shear), a spin strike (5.5, 2.5) turns the pendulum as one straight stick (largest bend 0), a fold strike (1.2, −1.2) keeps p₁ + p₂ = 0; spin² + fold² = 9.35 + 22.81 = 32.15 J; at 40 J a strike 55° from pure spin swings back (largest |Δ| 2.48 rad) and one at 65° folds through; why 60° (folded stick, a quarter of the inertia); gravity on, at 100 J on the 60° line the twins part (0.72 m at 4 s); the machine with no tie (lower rod hung at its middle, A = 4/3, B = 1/12, C = 0) has upright energy ellipses and twins that stay within 1e-4 m. All of these are its own checks (`FILM.checks()`, 23 pass). |
| `gift/derive.html` | Film "The eye, derived step by step" (1 December 2026); film 12 of the films panel (published as `simulations/fig13/derive.html`, which loads the site's KaTeX from `vendor/katex`; poster `films/12.webp`; card in `#straight` with a link to the PDF `simulations/fig13/straightening-derivation.pdf`, a copy of `notes/fig13/derivation/straightening.pdf`): the derivation of `notes/fig13/derivation/straightening.md` in 48 steps (444.5 s), eight parts (the machine, kinetic energy, gravity, momenta, the map, the lean, straight axes, the 60° lines). Each step: a picture on top (the pendulum, its velocities and heights, the momentum map drawn through the changing matrix, the barrier L²/2I(Δ)), its equation typeset with the site's KaTeX (`public/vendor/katex`) below, the previous step's equation kept faint above it, and a caption. Each formula is measured as shown and shrunk to fit the panel (checked at three moments of every step: none outside). Motions with and without gravity are integrated in the page. Its own checks (11 mathematical, 48 reading times) pass: T against its closed form, K = X² + Y² on 50 strikes, eᵀM₀v = 0, μ = 7/96, det T = 3/√7, tilt 22.5°, ω = (−2.57, 6.86) for a push on the lower rod, the lash at 60.000°, energy 32.15 J, p₁ + p₂ = 0 in the fold run, the spin run straight. |
| `gift/ruler.html` | Film "A ruler for the pendulum" (7–8 December 2026), film 13 of the films panel (published as `simulations/fig13/ruler.html` by `publish_films.py`, which copies its data `islands_combined.json` to `simulations/fig13/ruler/` and points the page's fetch there; listed in `film_page.py` as `RULER`; poster `films/13.webp`, taken from frame 11220). It joins the three films of the fractal-time branch (the breathing ellipse, the fixed dome, islands in a sea) into one: 1080 × 1920, 30 frames a second, 16 290 frames (543 s, 9:03), 40 scenes in six acts. (1) The machine: two uniform rods (A = 4/3, B = 1/3, C = 1/2 kg m²), the height energy V = 14.7(1 − cos θ₁) + 4.9(1 − cos θ₂) J and the motion energy T computed on screen on a frozen pose, the momenta p = Mω. (2) The momentum plane at E = 40 J: the allowed ellipse pᵀM⁻¹p = 2(E − V), the calm kick (φ = 80.86°) and the wild kick (φ = 21.09°), the ellipse breathing for a minute (size ∝ (E − V)√det M, tilt within ±22.5°). (3) Round momenta (X, Y) = R S p, the circle of radius √(E − V) and the dome X² + Y² + Z² = E with Z = √V. (4) The strobe θ₁ = 0, ω₁ > 0: 2 kicks and 288 strobe starts, 37 island and 253 sea motions; the top island spins the lower rod forward, the bottom one backwards. (5) The Jacobi ruler: one step's action p·dθ = 2T dt = √(2(E − V))·√(dθᵀM dθ), shown with numbers (0.6651 J s = 8.155 × 0.0816), so ds² = 2(E − V) dθᵀM dθ; its ellipses drawn over the map of poses; the real path from A to B measured (14.862 J s, its action 14.859) and bent 380 ways, none shorter. (6) Neighbours on the ruler: the curvature K (−21.4 to 1.12 (J s)⁻², 43 % of the map saddle), J″ + K J = 0, the calm path's stiffness beating at 2.716 Hz (one-turn trace 0.40, bounded) and the wild path's with no beat. The motion is not integrated in the page: it is read from `islands_combined.json` (rows every 0.01 s: angles, momenta, V, T, X, Y, Z, ellipse size and tilt, K; integrated by RK4 in steps of 1/1200 s), and the page recomputes from those rows every number it prints (V, T, ω, the algebra lines) and checks them against the stored values. The data is the output of the Kaggle notebook `fig-13-islands-film-data` v4 (`tools/fig13/kaggle_islands_film_data.py` on the branch `fig13-fractal-time`; stored in R2 under `data/fig13/fractal-time/2026-12-08/islands-film-data-v4/`). Its own checks (`FILM.checks()`, 57) pass. The MP4 is not on the site; it is in `media/fig13-films/` on the branch `fig13-fractal-time` and in R2. |
| `eye_thumb.py` | Writes the card picture `public/images/sims/momentum-spirographs.webp` from the chaos map: crop |p₁| ≤ 14.4, |p₂| ≤ 9, the pupil (9.8 J), the iris (29.4, 39.2 J) and the fold lines drawn over it; no text. |

- `chaos_map.py` → `map_png.py` → `public/images/fig13/chaos-map-rods-P20.png` (1280 × 720 for p₁ ∈ ±35.6, p₂ ∈ ±20; row 0 is p₂ = +20).
- `hunt.py`, `hunt_inspect.py`, `hunt_export.py`, `butterfly.py`: the hunt for closed orbits; `hunt_export.py` writes `public/scripts/fig13-hunt-data.js`.
- `gift/orbit.py` → `gift/orbit24.json` (samples spaced T/(n−1), not exactly 1/3000 s; index by t/T·(n−1)).
- `gift/dive_data.py` → `gift/dive/dive.json` and `dive.bin` (not committed in tools/, about 47 s to regenerate; checks the butterfly cell against orbit24 to 3.6e-5 rad and every cell's energy to 1e-6).
- `gift/render.cjs THEME OUTDIR DSF [frames|all] [PAGE] [SCENE] [WxH]` renders a film to frames (local server on port 8766 in the repository root); ffmpeg makes the MP4. Videos are not committed.

## What makes the butterfly (checked on orbit24.json, 8 November 2026)

- At every petal the arm is straight (Δ = 2πn), and then tip = 2l·e^{iθ₁}: the petal points exactly along the upper rod.
- Over one lap the upper rod makes 0 net turns and swings between −156.7° and +156.7°, never over the top; the lower rod makes 24 turns
  (about 9 turns of the elbow per second). The butterfly is a slow pendulum (the upper rod, held by gravity) carrying a fast spinner
  (the lower rod); the wings are the turning points of the slow swing, where the petals pile up (±135.6° at the petals).
- Conditions: a hard kick mostly to the lower rod, so that the arm folds through (eq. 3 of the hunt note: 3p₁² − 114p₁p₂ + 75p₂² > 0)
  and the petals nearly do not creep without gravity (the one-petal resonance, δ/2π ≈ 0); gravity then holds the petal direction to a
  swing about straight down. If the upper rod went over the top, the petals would go all the way round: a flower, not a butterfly.
  It closes exactly when one swing takes a whole number N of petals (N = 24 at E = 390.8 J; the hunt found N = 12 to 32 on p₁ ≈ 3.556).

## The calligraphy of the gift (8-9 November 2026)

Tried and rejected by Numa, in order: a font drawn at random (Noto Nastaliq Urdu); my own reed-pen sketch (`qalam.py`); reed strokes over
Amiri composed as a mirror butterfly (`qalam2.py`); automatic re-inking of whole words (`qalam3.py`, worse than its model); ten more fonts.
Accepted: the reference plate Numa chose (a screenshot of an image made by Gemini), traced to vector outlines (`ref_trace.py`, `reem_ref.json`)
and set as gold on navy (`plate.py`). Its Arabic was checked by eye only: the third dot under the ya was wrong and removed; the vowel marks are
kept as drawn and have not been checked by a calligrapher.

**فَرَاشَتُكِ in the hand of رِيمْ (9 November 2026).** Measured on the traced name (stroke width against direction over 5282 skeleton samples): a flat
nib about 60 px wide held at 70 degrees (horizontal strokes 57-60 px, strokes at 60-75 degrees about 16 px); uprights about 40 px, as with the reed
turned to 45 degrees. `farashatuki.py` takes the plate's own ra, fathas, damma, kasra and the small hooked mark, and writes fa, alif, shin, ta, the
kaf and the dots with that nib, on the plate's habit of letters climbing from the upper right and the ra sweeping under what follows.

**فَرَاشَتُكِ, final (9 November 2026).** Numa rejected the composed versions (`farashatuki.py`: "just disconnected letters"; the three compositions
of `farashatuki_v2.py` were shown, not used) and chose the Diwani panel (03, top right) of a nine-style sheet of the word he sent, an image made by an
image generator. `farashatuki_trace.py` traces it like the name: gold ink brighter than the dark board, panel frame, labels and guide lines removed,
14 contours (letters, dots and the small Diwani marks), filled with the even-odd rule. As with the name, its vowel marks were not checked by a calligrapher.
Numa then sent the same panel full-screen (about 3.5 times sharper); the film uses that trace (`farashatuki_trace.py panel`, smoothed over the
phone zoom's JPEG blocks; the fa's head is solid there, as on the plate).

**Labels (9 November 2026).** At Numa's request ("old and scientific") the films' labels, readouts and captions are set in Instrument Sans
(SIL OFL; `tools/fig13/gift/fonts/`), with its tabular digits frozen into the font so that changing numbers do not jitter, and IBM Plex Sans
supplying Greek (φ, θ), which Instrument Sans lacks. This is the only place on the site with a font outside the house set; titles stay in
Instrument Serif. The player pages' buttons keep IBM Plex Mono.

## The butterfly physically (`tools/fig13/butterfly_physics.py`, 9 November 2026)

- The strike: both rods hanging still, the upper rod is set turning at −25.30 rad/s (4.0 turns a second, backwards), the lower at +74.59 rad/s
  (11.9 forwards); p = (3.557313, 12.211005) kg·m²/s, E = 390.78 J.
- Over a lap: the upper rod's speed swings between −32.7 and +33.1 rad/s, the lower rod never stops (44.7 to 74.6 rad/s, always forwards); the tip moves
  at 38 to 52 m/s; the top pin pulls with 905 N on average and up to 4.31 kN (220 times the pendulum's weight, 19.6 N; from the centre of mass's
  acceleration, sampled at 20 001 points).
- Stability from the exact variational equations (SymPy Jacobian, DOP853, rtol 1e-12; det of the lap map 1 to 2e-12): multipliers 1.01977 and 0.98062
  (plus the pair at 1 every periodic orbit has): unstable, an error grows ×1.0198 a lap. The finite-difference trace of `butterfly.py` (2.0004) could not
  tell this ('neutral'); this settles it.
- Twins struck 1e-6 apart in p₂: the butterfly pair stays within 0.32 mm (tip) after 40 laps (106 s); at 18 J (p = (2, 4)) a pair disagrees by 1 cm after
  6 s, at 65 J (p = (3, 6)) after 37 s.
- 1 500 laps (66 min) of butterflies struck 0, 1e-6 and 1e-3 off in p₂: the wing angle (largest petal direction) stays between 135.56° and 135.9°, the upper
  rod never goes over the top. The exact closed drawing is unstable; the butterfly shape is robust.
- Why it is not chaos, in one line: the motion carries 20 times the energy gravity can give or take (390.8 J against ±19.6 J), so gravity only steers.

## Catching the butterfly with a motor (`tools/fig13/butterfly_control.py`, 9 November 2026)

Method of the skill `phyein-usul-first-principles-control` (§8), applied to a periodic orbit instead of a resting point: a motor torque τ at the top pin
enters as a generalised force on θ₁ (dp₁/dt gains τ); the orbit is sampled at 2 400 points a lap and linearised step by step (variational equations);
controllability over one lap: all four Gramian eigenvalues positive (3.5e-8 to 4.0e-5, the smallest along the timing of the lap); periodic LQR
(Q = diag(1, 1, 0.05, 0.05), R = 1e-3 per (N·m)², |τ| ≤ 60 N·m): the closed-loop lap multipliers fall to 0.07 to 0.08. Verified on the nonlinear equations
(RK4 at the same step, torque held over a step), with the reference re-indexed to the nearest orbit point each step:
- nudged 0.1 rad off: back on the orbit within about 5 s, at most 8.3 N·m, then the torque falls to zero (holding the orbit costs nothing);
- pump, wait, catch: the motor pumps the energy to 390.8 J (τ = sat(0.02 (E* − E) θ̇₁)), switches off, and waits until the free motion passes within
  0.12 of the orbit, then catches. From p = (2, 4) (18 J, chaotic): pump 1.9 s, caught at 6.4 s, at most 2.2 N·m in the catch, then within 6e-4 of the orbit
  with zero holding torque. From p = (3, 6) (65 J): caught at 5.7 s. Not caught within 300 s from p = (5, −3), (−2, 5), (1, 8), (0, 0.5), (−4, 3): after the
  pump these sit on regular motions at the right energy that never come near the butterfly.
- Did not work: time-locked tracking (fights the lap's timing, the costliest direction); a transverse-only cost with saturated torque (drained the energy);
  steering a smoothed θ₁ (breaks when the upper rod goes over the top), the width or the average of P (the loops fight), braking going-round alone.

**Catch from anywhere (`catch_anywhere`, compiled with numba; settings `SETTINGS`).** P = p₁ + p₂ is the slow pendulum's momentum (dP/dt = τ − gravity's
torque), so one motor reaches both the energy and the swing:
1. pump and steer: τ = (kE (E* − E) + memory) θ̇₁ + (kA (P* − P_reach) + memory) P, where P_reach is the largest |P| over the last 3 s and P* = 15.77 its value
   on the butterfly (integral memories against steady errors, as in Fig. 9);
2. wait with the motor off until the free motion passes within 0.3 of the butterfly or of its mirror image (the same drawing flipped, held by the same gains
   with the torque reversed);
3. catch and hold with the periodic LQR;
4. a miss (steering not settled in 12 s, nothing near in 12 s, or a catch that slips past 1) drains the pendulum back to 60 J, into chaos, and tries again:
   each try is a fresh draw.
Integration: RK4 at four sub-steps per control step (2 400 steps a lap; at one sub-step the free orbit drifts about 1e-2 a lap and the motor
locked onto that drift: an earlier count of "30 of 30", made at one sub-step, was wrong and was withdrawn the same day); free motion by DOP853.
Result, |τ| ≤ 60 N·m, catch within 0.2: of 30 random strikes p ∈ [−8, 8]² kg·m²/s, 28 caught and held within 900 s (22 within 300 s; mean 163 s, slowest
794 s); 2 not caught in 900 s. Close in, the catch converges from 0.05 to 0.2 away to the exact orbit (error below 1e-4, energy 390.78 J).
Let go: released within 0.0003 of the orbit, the free pendulum stays within 0.1 of it for 275 laps (731 s), then wanders but stays within 0.13 for 1 500
laps (66 min), its wings 135.55° to 135.83° throughout, never over the top (DOP853).

**Interactive catch and new settings (9 November 2026, evening).** `pendulum.js` `Run` takes any start state. Settings `SET`: catch at
distance 0.6 (the catch's basin, measured: from 0.3 16/16, 0.4 13/16, 0.6 12/16, 0.8 9/16), settled at |E − E*| < 5 J and
|P_reach − 15.77| < 3, let go only after four laps and within 0.005. On 100 random starts (Node, the browser code): all caught and held,
median 16 s after the motor switches on, 82 within 60 s, 90 % within 87 s, slowest 188 s; released within 3e-4, at most 0.0034 four
laps later. The earlier settings (catch 0.2, settled at 1 J and 1) caught 29 of 40 within 400 s. A one-lap Gauss-Newton torque plan
(a "bridge", 12 segments) was tried and dropped: from 0.2 to 1.0 away it landed within 0.05 in 1 or 2 of 12 cases. `butterfly_control.py`
`SETTINGS` follow (its release is not distance-gated). The film's clock: a search after a miss runs at 4×, waiting at full speed.

**10 November 2026.** The gift player (`reem.html`, `film.html`) plays eight live parts: the gift, the construction, the catch, then the
dive, six pictures (phone layout), turning the paper (wheel, butterfly) and the bell; each part has its own stage size (portrait
1080 × 1920 or wide 1920 × 1080). Captions and subtitles of the gift, construction and catch films sit in fixed boxes and shrink their
type to fit (`fitBox`), so a browser's translation, longer than the English, never spills over the drawing.

**11 November 2026: the Fig. 13 page itself.** Until now `momentum-spirographs.html` was the bare figure: no axes, no legend for the
glow, no lecture note (the catalog's "Read the lecture note" led nowhere). Added:
- axes: the p₂ of each row along the left edge, the p₁ of each column along the bottom (`drawAxes`);
- **Explain the eye** (`drawAnatomy`): the ellipses K = 2U₂ (pupil) and K = 2(U₁ + U₂) from the strike's kinetic energy
  K = (B p₁² − 2C p₁p₂ + A p₂²)/(2(AB − C²)), and the two fold-through lines from K = (p₁ + p₂)²/(2(A + B − 2C)), all for the sliders' values;
- **Pinned pendulum**: a tap on a cell pins it (`setPin`): enlarged live view with the last 3 s of path, its strike, K, the map's value at
  the strike (`mapValue`, read from the PNG's alpha, v = (α/255)^(1/0.8)) and a sentence saying which part of the eye it is in;
- a square plate on screens up to 640 px wide (same sheet, drawings 1.8 times larger); S = 0.4·min(cell width, height)/(l₁ + l₂);
- the lecture note (11 sections, 9 numbered equations; source kept in `tools/fig13/fig13_note.html`): why a hundred pendulums share one
  sheet (position = strike, drawing = tip path), what a strike is (hammer impulses), what the glow measures, the eye, the two streaks.
Measured for the note on `chaos-map-rods-P20.png` (1280 × 720, chaotic = v > 0.5, 5.52 % of the sheet): K < 9.8 J 0.0 % chaotic;
9.8 to 29.4 J 42.4 %; 29.4 to 39.2 J 63.8 %; 39.2 to 78.4 J 32.2 %; 78.4 to 196 J 8.6 %; above 196 J 2.3 %, of which within 0.02 rad of a
fold line 65.9 %, 0.02 to 0.05 rad 13.6 %, 0.05 to 0.10 rad 2.2 %, beyond 0.10 rad 0.0 %. Of the 100 default cells: 2 in the pupil,
60 fold through, 38 do not; 6 chaotic by the map (corrected 11 November 2026, see the end of this page). Energy drift of the page over 10 s (RK4, h = 1/4500 s): median 2e-5 J, worst 0.14 J of
3450 J at (−32, 18). Test hook `window.__fig13` gained `strikeKE`, `foldsThrough`, `mapValue`, `energy`.

**11 November 2026, later: everything inside the Fig. 13 page.** A section "Inside Fig. 13" (`#inside`) under the figure: the catch
(`fig13/live-catch.html`) and the eight-part film player (`fig13/reem.html`) play in place in a frame on **Play here** (one at a time; the
sheet pauses while one plays and resumes on **Stop**), with links to the dashboard and the flower hunt. On plates narrower than 600 px the
axes are two range labels instead of a number per cell.

**11 November 2026, audit and continuation (a second session).** Checked independently (scripts kept: `tools/fig13/catch_stats.cjs`,
`tools/fig13/release_check.py`); what was wrong was corrected on the pages and here:
- The map's statistics, the model, the fold lines and the butterfly's numbers were recomputed and hold. Six cells, not five, are chaotic
  by the map: (17.78, 2) was missed because a cell's centre lies on a pixel corner and `mapValue` read one pixel; it now reads between
  the four nearest pixels, so mirror strikes read alike.
- The catch: 100 of 100 random starts are caught at 1, 4, 8 and 16 sub-steps and for the seeds 1, 2 and 2026 (median 17.5 to 18.9 s,
  slowest 229 s). Not reproducible and replaced by measurements: the film's "13.30 s" (see `catch.html` above); the basin (now 200
  random states per distance: 0.3: 140, 0.4: 112, 0.6: 62, 0.8: 26 held); "at most 0.0034 four laps after release" (median 0.0017, worst
  0.058 over 300 runs); "within 0.1 for 12 minutes" (median 403 s, shortest 41 s over 40 runs by DOP853); the free orbit's drift
  (2e-3 a lap at one sub-step, 4e-6 at four). The smallest Gramian direction is a change of energy, not of timing.
- Everything on the one page: `butterfly-dashboard.html` and `flower-hunt.html` take `?embed=1` (no header, no note; they report their
  height to the page that frames them); the player takes `?part=k`; the page's note is built by `tools/fig13/build_page.py` from
  `fig13_note.html` (Part I), the dashboard's note and `butterfly_note.html` (Part II), the hunt's notes (Part III) and
  `catch_note_body.html` (Part IV). After editing any of these run `python3 tools/fig13/build_page.py`; `--check` fails if the page is stale.
  Since 7 December 2026 a fifth source, `tools/fig13/organiser/part5.html`, is Part V (see "Part V: the parting time" below).
  Since 12 December 2026 these five sources no longer feed the page: `build_page.py` hands over to `story_build.py` (see "The story on the page").
- Translation: `publish_films.py` adds a guard to every film (table `GUARD`): titles and captions shrink to stay inside their boxes when a
  browser's translation makes them longer. Measured with text made 35 % and 100 % longer: no title or caption overlaps another in
  parts 2 to 8 (before: the title over the subtitle in part 5, the catch's title under its buttons). Not tested with a real translator.
- Arabic: `publish_films.py` also adds `AR_JS` (Arabic glyphs for the film fonts, right-to-left canvas text, KaTeX kept left to
  right, `window.__arFonts` for renderers); the words of films 1 to 13 go through `_t()`. See docs/i18n.md, "Fig. 13".
  On Arabic pages the films panel plays films 1 to 13 from their Arabic MP4s in R2 (`film_page.py` table `AR` -> `watch-wall.html?which=arNN`).
- Phone speed: a film's canvas was stage size times the device's pixel ratio (3240 x 5760 px on a phone of ratio 3, shown at a third
  of that). The published films now cap the ratio to what is displayed (`DPR_JS` in `publish_films.py`; the player passes `?dpr=`).
  Measured in headless Chromium at 390 x 844, ratio 3, processor slowed four times: the gift film 27 frames a second (12 before, at
  ratio 2), the catch 23 (7.5 before). While a station is open the paused sheet is not redrawn. Not measured on a real phone.
- Removed: `tools/fig13/gift/video_pages.py` and `tools/fig13/gift/catch.json` (nothing used them since the videos left the site).

- Zoom, atlas and two more views of the pinned pendulum (11 November 2026, later; `simulations/momentum-spirographs.html`, hand-written
  part): the sheet is a window on the plane of strikes with a centre `c1, c2` and a half-height `P`. **Zoom in / Zoom out** halve or
  double `P` around the pinned strike (`goTo` puts that strike exactly on a cell's centre and keeps it pinned); **Whole sheet** goes back
  to ±35.6 by ±20. The chaos map is drawn as the matching part of the one stored picture, at any zoom (before, it was hidden unless
  `P` was 20). The **Atlas** is a list of the 14 closed curves in `scripts/fig13-hunt-data.js` (the page now loads that file); choosing
  one resets the pendulum to equal rods under g = 9.8, goes to the strike and shows ±1 kg·m²/s of p₂ around it. The small picture of
  the pinned pendulum has three views: **Tip path** (as before), **Angles** (θ₂ against θ₁, both wrapped, kept since pinning, on its own
  canvas so only new path is drawn) and **Section** (one dot at (θ₂, p₂) each time θ₁ passes a multiple of 2π; a backward pass is drawn
  mirrored; up to 8 000 dots). The note's section 11 explains all three. Measured in headless Chromium at 1400 x 900 and 390 x 844: all
  14 atlas strikes land on their value to 1e-15 and their state returns after one period to within 0.03 (the step is 1/4500 s); a closed
  curve gives 1 to 7 separate dots after five periods, a chaotic strike (3.56, −2.00, map value 0.83) scatters 44 dots in 60 s; zooming
  keeps the pinned strike exactly; the map canvas agrees with `mapValue` at 762 of 763 random points of a zoomed window. A change of
  the window's height alone (a phone's address bar) no longer rebuilds the sheet.
- Loose ends closed (11 November 2026, last pass):
  - **Two captions on top of each other.** In the gift, construction, catch and dive films the old caption faded out while the new
    one faded in at the same place, so for 14 frames two texts lay over each other (in the gift: "فَرَاشَتُكِ: your butterfly" under the
    sentence about the pendulum). Now the old caption leaves first and the new one comes after. Measured over every frame of the
    gift (2647), the construction (1944) and the catch (901): 0 frames with both captions visible.
  - **Catalog.** The Fig. 13 entry no longer claims the badge `check` (stored value, formula, pixel read back): the page has no such
    panel. German and Arabic texts of the Fig. 12 and Fig. 13 catalog entries are stored (28 each); `tools/i18n/build.py --check`
    reports 0 missing. New terms are in `docs/glossary.md`.
  - **Problems.** Part I and Part IV of the note (and `butterfly-catch.html`) end with a "Problems" box, as `notes/STANDARD.md` asks.
  - **Åström and Furuta.** The link to the paper now goes to its DOI (the university copy stopped answering).
  - `butterfly_control.py`: a comment says its 30-strike loop is a test of the Python controller, not the source of the page's counts.
  - Left as they are, on purpose: the film captions are 30 px on a 1080 px stage (11 px on a 390 px phone), because each film's layout
    gives its caption a fixed box; the flower hunt is long on a phone because it holds 14 tiles, a bench and a chart.
- Dedication (11 November 2026): one line under the lede of the Fig. 13 page, "To Rim" (`.dedication`), in the page's own language only.

**12 November 2026, the catch on request and fourteen targets.** The catch page waits for the reader (drag, then Catch it), and the
motor can be asked for any of the fourteen closed drawings of the flower hunt. `pendulum.js`: `TARGETS`, `orbit`, `design(tg)` (the lap
cut into round(T / 1.108 ms) control steps; `design()` for the butterfly is bit for bit what it was, checked on the gains and on three
runs), `Run.setTarget`, `Run.whirlTau` and `phase` for the whirling flowers. Measured with `node tools/fig13/catch_targets.cjs 60 300`;
the numbers are in the row of `simulations/fig13/catch.html` above and in section 9 of the catch note. Corrected the same day: an
earlier count for the butterfly ("median 6.1 s from the press") had counted first catches that then slipped; counted as held six laps
later it is a median of 16 to 22 s, and the first catch holds in about six of ten tries.

**20 November 2026, the sheet's display and speed.** Only the sheet at the top of the page changed; the stations, the films and the
catch page did not. State and measurements of the work: `notes/fig13/sheet-display-state.md`.
- **Layout.** On a desktop: the title, then the lede with the dedication and the links to the stations beside it, then the figure
  with a bar of large buttons under it (Pause, Restart, Zoom −, Zoom +, Whole, The eye, Rods, and the time *t*), and on the right a
  column that stays in view: the pinned pendulum first, then "Where on the sheet" (range, atlas, chaos map), Picture and Pendulum.
  On a phone (up to 900 px the same order in one column): the figure edge to edge directly under the title (a square plate, 390 px on
  a 390 px phone), its bar (seven buttons 56 px tall), the pinned pendulum with its picture beside its numbers, then the lede and
  the rest. The "Show rods" and "Explain the eye" switches became the bar's *Rods* and *The eye*; nothing was removed.
- **Handles.** The page opens with the butterfly's strike (3.557, 12.211) pinned, so the small picture is never empty. A ring marks
  the pinned strike; dragging it strikes the pinned pendulum afresh at the strike under the finger (at most about 11 times a second,
  anywhere, snapping to a cell within 8 % of a cell of its centre; `strikeAt`, a pendulum of its own beside the grid when between
  cells). A second tap on the pinned cell zooms in around it. With a mouse a drag moves the window over the plane of strikes. Keys on
  the focused figure: arrows move the pin by a cell, + and − zoom, space pauses. *Let go of the pin* unpins; *Whole* keeps the pin.
  Nothing reacts to a pointer passing over the figure; the panel's words change at most four times a second.
- **Speed.** The grid is integrated in a Web Worker, `public/scripts/fig13-sheet-worker.js`, which receives the model and the
  strikes and answers each request of n steps with the tip positions recorded every 5 steps and the states. The page paints, keeps
  the pinned pendulum (its own copy of the state, stepped in step with the answers) and falls back to integrating on its own thread
  if there is no worker or the test hook `__fig13.advance` drives the sheet (`__fig13.worker()` says which). `rk4n` performs the same
  operations in the same order as `rk4`/`deriv`: 160 of 160 runs of 9000 steps identical bit for bit;
  `node tools/fig13/sheet_worker_check.cjs` fails if the page's and the worker's copies differ. The sheet stops while it is off the
  screen. The note is typeset only when it comes near (`data-tex="near"`, `docs/scripts/sim.md`). The plate's fading is applied in
  the paint pass, the pinned trail is a ring drawn in 16 strokes (2700 before), and the overlay (axes, eye, pin) is redrawn only when
  it changes.
- **Measured** in headless Chromium (phone = the iPhone 13 profile, 390 × 664 px visible, with the processor slowed four times;
  desktop 1440 × 900). Before → after. Phone: load event 8.3 → 1.5 s, first lit pixel of the sheet 10.9 → 1.7 s, top of the figure
  636 → 247 px, share of the first screen that is figure 3.9 → 58.7 %, controls under 40 px tall 13 → 1 (a range slider's label).
  Desktop: load 1.1 → 0.4 s, first lit pixel 1.3 → 0.5 s, 60 frames a second before and after, figure 31.5 → 42.6 % of the first screen.
  The phone's frame rate is in the state file. Not measured on a real phone.

**20 November 2026, later: the desktop, the demonstrations and the films.**
- The bar under the figure is a row of bordered buttons in three groups (run; zoom; overlays), Pause filled; on a desktop icon and
  word side by side, 48 px tall.
- **Try this** (`DEMOS`, `demo()` in the page): seven buttons under the figure, each with one sentence of what to look at: The eye,
  Into the chaos (goTo(3.557, −2, 2), section view), A flower that closes (atlas, 8 petals), The butterfly (atlas, 24 turns), No gravity,
  Heavy lower rod (mass ratio 3.00), Start values (`startValues()` and the butterfly pinned).
- **Parameters**: on a desktop no longer in the side column (where 1491 px of controls sat in an 876 px box) but in a panel under the
  figure, its three groups side by side; a slider away from its start value (`DEF`) is marked, and flashes when a demonstration moves
  it; *Back to the start values*. The side column holds only the pinned pendulum and stays in view.
- **Stations** on a desktop: a portrait frame (a film of 1080 × 1920, the catch) stands beside the station's text and list of films,
  as tall as the window allows (`sizeFrame`, class `is-side`); a wide film (1920 × 1080) takes the whole width (1284 × 876 at
  1440 × 900, 455 px wide in a 1342 px box before), and when the film changes shape the page keeps it in view. On a phone every
  frame takes the whole width (380 × 830 on a 390 px phone, 273 × 639 before this change).
- **Film player** (`tools/fig13/gift/film_page.py`, all four players): buttons at least 44 px with drawn icons (previous, play/pause,
  next, from the start), a speed of ½, 1 or 2, Night/Paper, and a scrub bar of one equal segment per film with marks between them:
  a tap or a drag jumps within the film showing at once, to another film on release; arrow keys step 3 s.
- Tested in headless Chromium at 1440 × 900, 1920 × 1080 and 390 × 844 (touch): every demonstration, the reset, the marked sliders,
  a wide and a tall film, the catch beside its text, scrubbing and speed; no page errors.

**20 November 2026, third round: the films on the page, proper names, less space.**
- **The films panel** (`#films`, under the sheet, before the stations): a dark panel headed by the two words of the gift as drawn in
  the film (`public/images/fig13/reem-night.svg`, `farashatuki-night.svg`, from the film's own outlines in `tools/fig13/gift/reem.json`
  by `tools/fig13/calligraphy_svg.py`). The film plays large; all nine films are cards beside it, each with a still taken from the
  film itself and its length (`public/images/fig13/films/1.webp` to `9.webp`; `node tools/fig13/film_posters.cjs` with public/ served on
  port 8765 writes PNGs, then they were scaled to 480 or 800 px wide WebP with Pillow). A portrait film stands beside the cards
  (411 × 884 px at 1440 × 900); a wide one takes the width with the cards below (1328 × 851); a phone shows it the whole width and
  the cards as a row to swipe. The player is `fig13/gallery.html` (generated by `film_page.py`, list `GALLERY`): the eight films of
  the gift and *One motion, six pictures* also in its wide layout, nine in all. The sheet pauses while a film plays and goes on
  after *Close the film*. The gift link `fig13/reem.html` is unchanged in content.
  Since 1 December 2026 films 11 (*Spin and fold in a real pendulum*, 1:57) and 12 (*The eye, derived step by step*, 7:25) follow. Since 8 December 2026 film 13 follows: *A ruler for the pendulum: ellipse, dome, islands* (`fig13/ruler.html`, poster `films/13.webp`, 9:03). Since 30 November 2026 a tenth film follows: *Why the map is an eye* (`fig13/eye.html`, poster `films/10.webp`, 2 min 10 s).
- **Names.** "Flower" is gone from what the reader sees: the closed drawings are **periodic orbits**, of two kinds, **rotating**
  (the upper rod turns round; the tip draws k lobes, before "k petals") and **swinging** (the butterflies, whose name stays). The flower
  hunt is **the hunt for periodic orbits** (title and heading of `flower-hunt.html`, whose file name is kept so that links hold). Changed
  in the text of `fig13_note.html`, `catch_note_body.html`, `butterfly_note.html`, `flower-hunt.html`, `butterfly-dashboard.html`,
  `butterfly-catch.html`, the catch film (`tools/fig13/gift/catch.html`) and the `name` strings of `PEND.TARGETS` in `pendulum.js`; the
  identifiers (`kind: 'flower'`, ids such as `#c-flowers`) and the data files are unchanged, and `node tools/fig13/catch_targets.cjs`
  catches every target as before. Not yet changed: the catalog entry in `public/scripts/catalog.js` (it has German and Arabic texts).
- **Energy limits** (before "The eye"): the button draws the two energy curves, 2U₂ = 9.8 J (below it no rod can go over the top) and
  2(U₁ + U₂) = 39.2 J, labelled with their energies, and the two fold lines; while it is on, the pendulum drawings and the map fade to
  28 % so the curves can be read. The panel's sentences say "below the lower energy limit", "between the energy limits", "above both".
  The note keeps "the eye" as the name of the shape these curves give the glow.
- **Space.** On a desktop the right column holds the pinned pendulum and *Try this* (in two columns); the parameters sit under the
  figure in four groups (Where on the sheet, Picture, Pendulum, Strikes and gravity); the three stations stand in one row of cards, and
  the one opened takes the whole row.

**3 December 2026: the page put in order (branch `fig13-page-layout`, notes in `notes/fig13/layout/`).** Nothing removed: an
inventory of the live page before (`tools/fig13/layout_inventory.cjs`: every section, heading, figure, picture, canvas, input, link,
equation number, text block by hash, script and test hook) and of the branch after, compared by `tools/fig13/layout_diff.py`
(fails on any missing item; caught 3 of 3 planted faults); report `notes/fig13/layout/inventory-report.md`. Changed:
- **On this page**: the links in the order of the page (the films first, as on the page), and the missing link to "Why the lashes
  stand at 60°" (`#sixty`). A comment marks where the link to the fractal-time subpage goes.
- **The ratio sliders** (`#ratios`): each knob as the sheet's sliders, its name and value on one row and the slider under them, with
  a scale of its stops under the slider (a tick at every stop; values written at 1/4, 1/2, 1, 2, 4 for μ and λ, at all three watch
  times, both offsets, and 0.5, 1, 2 times for m, l, g); a tap on a written value moves the slider there. Two knobs a row where the
  figure is wide enough. The slider's coloured fill now follows its thumb (it stood at 50 %: these sliders are not `Sim.slider`, so
  `fig13-ratios.js` sets `--p`). A key press fires `change` at every step, and `change` rewrote the words at once: a keyboard sweep
  rewrote them about 16 times a second; `change` now keeps the four-a-second limit (measured: 6 rewrites in 1.33 s, shortest gap 249 ms).
- **Films by their stations**: the butterfly station has chips for films 4 to 9, the catch station a button for film 3; they open
  the film in the films panel as the existing film cards do.
- `sim.js` no longer shows "This simulation stopped" for the browser's harmless "ResizeObserver loop" message (seen once in six loads
  of the live page at 1440 px).
Tested with `tools/fig13/layout_check.cjs` at 390 and 1440 px: all 81 (μ, λ) positions load their 1280-px picture and overlay;
scale taps set the slider, value and fill; a pointer sweep over both figures changes nothing; each film chip opens its film; no page
overflow, no errors.

## Part V: the parting time (7 December 2026, organiser thread)

The fractal-time work (branch `fig13-fractal-time`: the watches, the tree edges, the ruler) is written up as Part V of the page's note,
sections 40 to 54, equations (70) to (90), after Part IV. Source: `tools/fig13/organiser/part5.html`, written with its final numbers;
`build_page.py` reads it as Part V without shifting and asserts that its first equation follows Part IV's last. Plan and state:
`notes/fig13/organiser/PLAN.md`, `state.md`.

- 40 The picture (twins, a stopwatch). 41★ The parting time and the Lyapunov exponent: δ(t), t* (70); chaos t* ≈ ln 1000/σ (71) to
  within a burst; calm drift linear in time (72). 42 Watching longer (Figure 42.1, the share of the eye parted after 3, 10, 95.8 and 958 s:
  4.68, 31.04, 41.10, 42.13 %). 43 Film A (film 14) in the note. 44★ The kick map as the wall θ₂ = 0 of the book (θ₂, p₂, E), the
  reversal t → −t (73 to 75). 45 The dome X² + Y² + Z² = E (76, 77). 46 Islands, the Hill/Floquet trace (0.40, 78.4°). 47★ The Jacobi
  ruler, Maupertuis (78 to 80). 48★ Curvature and J″ + KJ = 0 (81, 82). 49 Film B (film 13) in the note. 50★ The Christmas tree: the
  ring X² + Y² = K (83), the four trunks at cos²φ = 1/4 (84), width ∝ E^(−0.866 ± 0.021) (85, Figure 50.1). 51★ The fractal border:
  uncertainty exponent, D = 2 − α ≈ 1.55 ± 0.05 (86, 87). 52 How we know. 53 Curve B (added below). 54 Problems and sources.
- Figures 42.1 and 50.1 are SVGs written by `tools/fig13/organiser/part5_figures.py` from `lyap_summary.json`, read with `git show` from
  `notes/fig13/tree-edges/data/` on `fig13-fractal-time` (one copy only, no duplicate on `main`); it refits the width exponent and asserts it equals the stored fit.
- Both films sit in the note as `<video>` figures (class `pfig--film`, styled inline on the page) with a button that opens them in the
  films panel. Their MP4s are served from R2 by `worker/r2.js`, which since 7 December 2026 sends the real media type (video/mp4 and
  the like) so that browsers play them.
- Check: `node tools/fig13/organiser/part5_check.cjs <url> <width> <shot-dir>` (the note typesets only near the viewport, so it scrolls
  there first): no page errors, KaTeX with no error and no raw delimiters, tags 70 to 87 once each, every contents link resolves, both
  film sources present, film 14 opens in the panel and reports ready, no horizontal overflow. Passed at 1440 and 390 px on 7 December 2026.
  `tools/fig13/layout_check.cjs` cannot run in a cloud session: it waits for the ratio maps, which come from R2.

## Start here: Film C (prepared 7 December 2026, published only after Numa has judged the film)

Film C, *A swing you can't predict* (9:04, 50 scenes, five parts, 1080 × 1920; source `tools/fig13/gift/swing.html` on the branch
`fig13-film-c`; R2 only, `data/fig13/fractal-time/2026-12-07/film-c/fig13-a-swing-you-cant-predict.mp4`, index
`notes/fig13/runs/r2/film-c.json`, SHA-256 f42b6be3…) is the film for a reader with no physics, so it opens the page:
- `#start`, between the title and the sheet: a film card (opens film 15 in the films panel) and the five parts with their start times
  (0:00, 1:25, 2:17, 5:18, 7:53, summed from the scene lengths of `swing.html`), each linked to the places that explain it: part 1 the
  sheet and §41; part 2 the eye, §41, §46; part 3 §42, §44, §51; part 4 §45, §47, §48; part 5 the catch and Part IV. "Start here" leads
  the "On this page" list.
- Film 15 of the films panel, played by `fig13/watch-wall.html?which=c` (the same page as film 14; its table `FILMS` holds the R2 key,
  poster and length of each recorded film). Poster `images/fig13/films/15.webp`, drawn by `tools/fig13/organiser/poster15.html`.
- In Part V, seven sections (40, 41, 42, 46, 47, 48, 51) carry a line `psec__seen` naming the part of film 15 that shows them in pictures.

## Curve B: short and heavy to long and light (prepared 7 December 2026, maps read 8 December 2026)

- Section 53 of the note (`#t-curve-b`, equations 88 to 90): the curve μλ = 1 (m₂l₂ = m₁l₁, sweep `canti48`, s = μ from 1/4 to 4).
  On it C = U₂ = 1/2 stay fixed, B = 1/(3s) and A, U₁ grow; top energy 2 + 2s (24.5 to 98 J); the two rhythms of (90) run from
  0.580, 1.453 (ratio 2.50) at s = 1/4 to 0.960, 4.685 (ratio 4.88) at s = 4, in √(g/l₁). The expectation (short, heavy parts least) is stated first, then what the 48 maps show.
- Station `#shapes` in section `#ratios`: `fig13/shapes.html?embed=1` (moved from `tools/fig13/gift/`; one copy). Its table `CURVES` names
  each curve's R2 folder: `sweeps-curves/lam48/`, `sweeps-curves/mu48/`, `sweeps-curves-cdiag48/cdiag48/`, `sweeps-curves-canti48/canti48/`.
  A curve whose `frames.json` is missing shows "computing" and is disabled; once the frames are stored in R2 it switches on with no change.
- 8 December 2026, rebuilt (Numa: laggy, no second bar, bar far above the map on a phone): two independent bars, μ = m₂/m₁ and λ = l₂/l₁,
  each from 1/4 to 4 on a log scale, and a small (μ, λ) square that can be dragged to move both at once. The page shows the stored map of the
  computed shape nearest to the chosen one (distance in log μ, log λ) and says how far off it is: the 192 computed shapes lie on four lines
  through (1, 1), so away from them the gap reaches a factor of about 1.7. The bars sit directly under the map (390 px: map, colour bar and both
  bars within the top 437 px of the screen). Smoothness: 192 small copies (`tools/fig13/shape_previews.py`, WebP 640 × 360, 3.3 MB, R2
  `data/fig13/fractal-time/runs/sweeps-curves-previews/`, index `notes/fig13/runs/r2/sweeps-curves-previews.json`) arrive first and are shown
  while a bar moves; the stored PNG (40.5 MB in all) replaces the copy when the bar rests. Each new picture is drawn once into one of two stacked
  canvases that fades in over 0.14 s (CSS opacity). Read-back: after the fade the canvas equals the stored PNG in all 518 400 pixels.
  Measured on an emulated phone (390 px, 10 Mbit/s, 80 ms, processor 4× slower), a 3 s sweep of λ through 48 shapes right after opening:
  before, 5 of 48 maps were ever seen; after, 44 to 46 of 48, median 25 to 38 ms from the bar's move to its map. With all pictures loaded:
  48 of 48, median 8 to 13 ms. Play walks one of the four curves and moves both bars with it.
- 8 December 2026, the 17 × 17 grid (Numa: don't wait, run the computation, make it smooth): Kaggle `numakoudsie/fig-13-shape-grid` v1
  (`tools/fig13/kaggle_sweep.py`, sweep `grid17`, 2 × T4, 04:03 to 05:34 Berlin, 38 s per map) computed μ = 2^(i/4−2), λ = 2^(j/4−2),
  i, j = 0..16, kick maps 480 × 270, same 31.9 s watch, step, twin and threshold as the four curves; the 9 × 9 sub-grid first. It stopped at
  its time budget with 285 of 289 shapes (missing: (i, j) = (16, 9), (16, 11), (16, 13), (16, 15)). GPU and processor identical on 256 test
  kicks. Every kick not parted keeps its final state (pendulum and twin, 8 float64) so a longer watch can continue. Landing:
  `tools/fig13/grid17/act.py` + `land.yml` on a transit branch (raw maps, states and logs in R2 `.../runs/kaggle/grid17/`, index
  `notes/fig13/runs/r2/kaggle-grid17.json`); painted in the container with `tools/fig13/paint_sweep_frames.py` (read back identical), small copies
  320 × 180 with `shape_previews.py <in> <out> grid17`; R2 `.../runs/sweeps-grid17/grid17/` and `.../runs/sweeps-grid17-previews/grid17/`
  (indexes `sweeps-grid17.json`, `sweeps-grid17-previews.json`). The station now chooses among 477 shapes; no chosen shape is more than about
  a factor 1.13 from a computed one; on a tie the sharper line map wins. Grid maps are drawn enlarged twice; the read-back draws the stored PNG
  the same way and finds all 518 400 pixels identical. Measured (390 px, emulated phone, both bars moving off the lines, 48 steps in 3 s):
  0 frames over 50 ms, median 13 ms from a move to its map.
- 8 December 2026, afternoon (Numa on his phone: still laggy, can look much better; and: no orange, a new colour scale). Measured cause, with
  6× processor slowdown, 1.6 Mbit/s and a real finger drag: the page's own 2-D canvas work (74 stalls over 50 ms in one drag, even with every
  picture cached) and pictures that jumped between computed shapes and between sharp and soft copies. The station now draws with WebGL:
  the maps are textures sampled NEAREST; while a bar moves, the chosen shape lies in one grid cell and the picture is a dissolve of the
  cell's four computed maps (each map pixel shows ONE of the four, chosen by a fixed noise pattern against the bilinear weights; no colour
  mixed or invented). On release the bars glide (0.26 s) to the nearest computed shape and the picture is its stored map;
  `window.__check()` renders it at its own size and finds every pixel equal to the stored PNG. Stalls over 50 ms in the same drag: 28 warm,
  39 cold (before 74 warm). Loading: grid copies first, nearest first, then grid PNGs, then line copies; line PNGs only near the shape.
- Colour scale yr (Numa, 8 December 2026): `tools/fig13/watch_scale.py` keeps the old scale and adds `colour_yr`: black = not parted;
  s = ln(t/0.3 s)/ln(10 000 s/0.3 s) clamped to 0..1; sRGB linear between s = 0 #ffe94a, 0.15 #ff6b5e (1.4 s), 0.40 #e00f1a (19 s), 1 #6a0010 (stops fixed by Numa: one ramp black, dark red, red, light red, yellow). A 31.9 s watch
  ends at s = 0.448. `tools/fig13/shape_yr.py` repaints all 477 maps from the stored t* arrays (grid: R2 `kaggle/grid17/`; lines: read
  back from R2 by `act.py` mode `raw`), reads every PNG back (identical), checks the parted share against the old `frames.json`, and makes
  the small copies (worst mean colour error 3.1 of 255). R2 `.../runs/sweeps-yr/<set>/` and `.../runs/sweeps-yr-previews/<set>/`
  (same file names as `sweeps-v2/`; no index kept, see below). Under the map: the bar of
  scale yr from 0.3 s to 31.9 s with real times, a black square "not parted in 31.9 s", and below the station the rule in words.
  At equal rods the bulk of parted kicks (10–90 % between 2.7 and 15.5 s) lands at s = 0.21–0.38, from light red #f7544d to red #e31720.
  Stored in R2 `sweeps-yr/` and `sweeps-yr-previews/` once (959 files, the first stops #e8101a and #400006), then superseded the same afternoon;
  never read by the live page; deleted from R2 on 10 December 2026 with Numa's consent (index notes/fig13/runs/r2/sweeps-yr.json kept).
- Colour scale v2 (Numa, 8 December 2026, made in the eye-film thread: `tools/fig13/scale/fig13_scale_v2.py`, R2
  `data/fig13/scale-tests/2026-12-08/fig13-scale-v2.json`, SHA-256 0df61f08…): up to 2000 s, s = 0.06 + 0.94 (1 − 0.7 F − 0.3 G) frozen at
  64 knots in ln t (F the share of parted kicks of the wide 600 J eye, G the log time), an open tail after 2000 s; colour from a 1024-entry
  CIELAB table from #5a000c (latest) to #ffe94a (earliest); never parted black. `tools/fig13/shape_paint.py <scale json> <key> sweeps-v2 …`
  repaints all 477 maps from the stored t* with it exactly (asserting the scale's own reference function gives the same colours), reads every
  PNG back (identical) and makes the small copies (worst mean colour error 3.4 of 255). R2 `.../runs/sweeps-v2/<set>/` and
  `.../runs/sweeps-v2-previews/<set>/` (indexes `notes/fig13/runs/r2/sweeps-v2.json`, `sweeps-v2-previews.json`); the station reads these and
  fetches the scale JSON from R2 to draw its colour bar: vertical, beside the map and as tall as it, 0.3 s (top) to the 31.9 s watch (bottom),
  ticks at real times (0.3, 1, 3, 10, 31.9 s; 1 s hidden on a phone); under the map a black square "not parted within 31.9 s" and one line
  with the rule. At equal rods the bulk (2.7–15.5 s) runs from #ffa632 to #b50a1c. A test still of this map on the first frozen scale:
  R2 `data/fig13/scale-tests/2026-12-08/shape-slider-mu1-lam1-still.png` (+ `.json`).
- 8 December 2026, 15:00 UTC (Numa on his phone: tiny stars sparkle while dragging). Cause confirmed: the per-pixel pick among the four
  nearest maps by a fixed noise threshold; as the weights change, single map cells switch from one map's colour to another's, and on
  the fractal's sharp colour edges that reads as twinkling (film of the same finger drag before and after: R2
  `data/fig13/fractal-time/runs/sweeps-v2-checks/sparkle-before-after.mp4`; share of map pixels jumping by more than 80 of 255 between
  frames, median 0.17 % before, 0 after). Now the shader draws the weighted mean of the four stored colours (NEAREST sampling, the maps
  are only enlarged, so no mipmaps and no shimmer); at rest the weights are (1, 0, 0, 0) and the picture is the stored map, pixel for
  pixel (`__check`: 0 differing). A caption under the map says "between computed shapes: blend of nearest maps" while moving and
  "stored map of μ = …, λ = …" at rest.
- Smoothness after the colour work (same finger drag, cold cache, 6× CPU, 1.6 Mbit/s): frame time median 17 ms, 95th percentile 50 ms,
  worst 67–83 ms, 17–28 of about 460 frames over 50 ms; long tasks 28–35 (live page before: 74). The side pictures follow at most 20 times a
  second and at most one map texture is uploaded per display frame; the bars' thumbs are 28 px and their touch band 52 px on a phone.
- The maps landed on 8 December 2026 (Kaggle `numakoudsie/fig-13-curve-b`; R2 `data/fig13/fractal-time/runs/kaggle/canti48/` and
  `data/fig13/fractal-time/runs/sweeps-curves-canti48/canti48/`). Section 53 now gives the reading and Figure 53.1 (`fig-curveb.svg`, slot
  `@FIG_CURVEB@` in `build_page.py`): the share parted within 31.9 s falls at every step, 29.0 % at s = 1/4, 20.4 % at s = 0.97, 9.9 % at s = 4.
- `curve_b.py` takes either the stored `frames.json` (all checks) or `--log` with the Kaggle run log's 48 lines
  (`S_canti48_kick_NN.npy: mu .. lam .., parted ..`; read-back and E_top need `frames.json` and are skipped). The figure was drawn from the log,
  because R2 and the site are not reachable from a cloud container; the numbers agree with the R2 index `notes/fig13/runs/r2/sweeps-curves-canti48.json` (branch `fig13-fractal-time`).
- Figure 53.2 (8 December 2026): the film of curve B, `<video class="is-wide">` playing
  `/r2/data/fig13/fractal-time/runs/sweeps-films-canti48/canti48-kick-smooth.mp4` (43 s, 1920 × 1270, 69 MB; index
  `notes/fig13/runs/r2/sweeps-films-canti48.json` on `fig13-fractal-time`), with a link to its contact sheet. No copy in git, no poster:
  `preload="metadata"` and `#t=0.5` show its first frame. The page's CSS `.pfig--film video.is-wide` gives landscape films their own aspect
  ratio. It is not in the films panel, whose films are portrait 9:16. `part5_check.cjs` now expects three Part V videos.

- 9 December 2026 (organiser thread, takeover): the curve B indexes are on main now (PR 270).
- Section 54 "The eye watched for an hour" (`#t-eye-long`, equations 91 to 94; "Limits, problems and sources" is now section 55). The
  merged eye of 823,471 starting points watched to step 9,360,000 = 3900 s (RK4 at 1/2400 s with energy projection; why the step was made
  finer, and what that changes against the older 958 s and 2000 s eyes); Figure 54.1 (`fig-eyelong.svg`, slot `@FIG_EYELONG@`, drawn by
  `tools/fig13/organiser/eye_long.py` from the survey numbers in R2 `data/fig13/fractal-time/eye-live/v1/checks/organiser-survey-2026-12-09/survey.json`):
  16.93 % parted by 3900 s, about one more per second still at the end. Station `#eye-live` (iframe `fig13/eye-live.html?embed=1`, kind
  auto: the page sizes the frame from the player's height message). Figure 54.2: the still `sheared13-v4-1024.png` from R2 (2-D).
  Figure 54.3: the film `eye-in-time-v4-1024.mp4` (portrait 1080 × 1920, 3:15; poster `images/fig13/films/eye-v4.webp`); its caption states
  the height axis (parting speed 1/t*, up = faster) and that the 3-D scenes follow the 2-D ones. Not in the films panel.
- Section 50 now says that run r200 followed r1's 1,994,237 black strikes below 200 J to 958 s (1,007 more parted, shares unchanged) and
  gives the trunk-edge profile of run w1 (edge about 1° wide near 65.8–66.2°, 0.2° further out at 958 s). Section 52 updated to match.
- `part5_check.cjs` now expects 16 Part V sections, tags 70 to 94 and four videos.

## The story on the page (12 December 2026, live-page thread)

The article `#paper` is the rewritten story: chapters 0 to 21 and appendices A, B, C, D, written in `notes/fig13/readability/chapters/*.md`
(the only source; `notation.md`, `parts.md`, `outline.md` beside them). `tools/fig13/story_build.py` turns them into HTML and writes the
article into `momentum-spirographs.html`; `--check` fails if the page is stale. `tools/fig13/build_page.py` now only calls it.

- Markdown to HTML: `$…$` and `$$…$$` become KaTeX `\(…\)` and `\[…\]` (typeset by `sim.js`); `\tag{n.m}` gets an anchor `eq-n-m`;
  `{N:key}` anchors, "(n.m)", "§n.m", "Figure n.m", "Table n.m", "chapter N", "appendix X" and "film N" become links, and every link is
  asserted to land. Chapters are level-1 folds (`section.psec`, ids `ch-0` … `ch-21`, `ch-a` … `ch-c`), their `##` sections level-2
  parts (`h4`, ids `s-n-m`); the chapter groups of `parts.md` make the contents list.
- Nothing lost: every figure, film and station of the earlier article sits at the chapter that discusses it, renumbered (`FIG_RENUMBER`:
  8.1 → 9.1, 42.1 → 15.1, 50.1 → 18.1, 53.1/53.2 → 10.1/10.2, 54.1/54.2/54.3 → 20.1/20.3/20.4); the station `#eye-live` is Figure 20.2.
  The two SVGs only the earlier article held are kept in `tools/fig13/story/` (`fig-valley.svg`, Figure 9.1; `fig-catch-phases.svg`,
  Figure B.1). Every old section id (`#t-time`, `#t-curve-b`, `#t-limits`, `#part-iv`, …, 55 ids and the Part ids) is an empty
  `span.panchor` at the chapter or section that now holds its content (`OLD_IDS`), so old links still open the right place.
- Every film in the article is a `figure.pfig--film` with a poster and a plain link to its MP4, so a print or PDF shows where to watch it;
  the films panel items carry the same kind of link (`.films__file`, shown only in print). Figure 10.2 (curve B film) has a new poster,
  `images/fig13/films/canti48.webp` (its frame at 5 s); that film still uses the earlier colour scale, and its caption says so.
- Visuals check (12 December 2026, `notes/fig13/visuals-check/state.md`): Figure 10.2 now plays the repaint on colour scale v2,
  `/r2/data/fig13/fractal-time/runs/sweeps-films-canti48-v2/canti48-kick-smooth-v2.mp4` (43 s, 1920 × 1270, 83 MB; index
  `notes/fig13/runs/r2/sweeps-films-canti48-v2.json`; old film and contact sheet kept), made by `tools/fig13/curveb_v2/film.py`
  (`sweep_film.py` with `curveb_v2/v2.py` colours, R² = 4·E_top asserted per frame, two legend lines), poster
  `images/fig13/films/canti48-v2.webp` (frame at 5 s), contact sheet by `curveb_v2/contact.py`, colour proof by `curveb_v2/proof.py`.
  `story_inventory.py` lists the swap in SWAPS. Figure 20.3's caption now says what the picture is (the window map as struck, mixed
  958 s and 2000 s watches; read-back `notes/fig13/visuals-check/fig20-3-readback.json`). The catch station (`fig13/live-catch.html`)
  and the closed-orbit catalogue (`scripts/fig13-catalogue.js`) show energies counted from hanging still (+19.6 J), as the lecture
  note does. `paper.css` lets file paths in figure captions wrap on a phone.
- The earlier article (53 sections, five Parts) is at commit d453a15; chapter 0 explains the "page sec. N" handles of the Data notes.
- Inventory before and after: `tools/fig13/story_inventory.py` (`--compare`), results in `notes/fig13/story-live/`; browser check
  `tools/fig13/story_check.cjs <url> <width> <dir> [--live]` (KaTeX, raw maths, anchors, old ids, films, stations, film 14, overflow,
  failed requests). `tools/fig13/organiser/part5_check.cjs` checked the five-Part article and no longer applies.
- Station texts above the article now point to chapters (film 15's parts: chapters 5, 15, 16, 17, 19 and 14). The catch note
  (`catch_note_body.html`, `butterfly-catch.html`) follows §13.3 (the slow swing to ±135°, the jerk to ±157°) and §12.6 (the 0.0017 split
  is Open). In `fig13/pendulum.js` the 24-turn butterfly is "weakly unstable", the 18 and 32 "trace 2.00, unresolved" (was "neutral").

## The whole page as one PDF (12-13 December 2026)

`tools/fig13/pdf/` builds one A4 PDF of the live page and everything it opens (see its README): cover, contents with page
numbers and links, bookmarks; the lecture note with KaTeX as vector text; each film as stills taken from the film itself with
times, title, running time, what you will see (`films.json`) and the link that plays it; each station as captures in several states
with its live link; the three subpages printed whole; the derivation PDF at the end. It runs in a GitHub job on a temporary branch
`film-transit-pdf-*` (the container cannot reach the site) and stores the result in R2 under `data/fig13/pdf/<date>/`, index in
`notes/fig13/runs/r2/`. The films panel's words now also say that Film 1 counts energy from the pin (390.8 J) where the lecture note
counts from both rods hanging still (410.4 J).

The stored book (13 December 2026): <https://phyeinusul.com/r2/data/fig13/pdf/2026-12-12/fig13-story.pdf>, 493 pages,
29.0 MB, SHA-256 `2730b4df…3e15` (index `notes/fig13/runs/r2/fig13-pdf.json`). Each chapter starts on a new page; WebGL and
canvas pictures on the subpages are photographed on screen before printing (they print blank otherwise); `live_check.py` reads
the stored file back through the site. A variant with the five MP4s attached was not made: they weigh 445 MB.


## One story (13 December 2026, thread "Make the Fig. 13 page simple and shareable")

Numa's decision: the page and its subpages become one story to scroll, every film shown in its place with what it shows and what to
watch for, every station with its bars explained and settings to try. Plan: `notes/fig13/combine/outline.md`; state: `notes/fig13/combine/state.md`.

- Order of the page: the start film (Film 15, the recording, `#film-15`, with its five parts), the live sheet `#sheet` with its "Try
  this" row, the list of all fifteen films `#films` (each a link to its place; written by `story_build.py` between the
  `films-index` comments), then the article: part bands `#story-part-0`, `-5`, `-9`, `-12`, `-15`, `-18`, `-a`, the chapters, the appendices.
- The dashboard sections that stood above the note were cut out into `tools/fig13/story/blocks/*.html` and are placed by
  `story_build.py`: the former Acts I and II open Part II (`#eye`, `#straight`), Act III opens Part III (`#sixty`), "other proportions"
  with the shape station sits in chapter 10 (`#ratios`, `#shapes`), the butterfly station in chapter 11 (`#butterfly`, and the old
  `#inside`), the repeating motions, the catalogue and the hunt in chapter 12 (`#families`, `#catalogue`, `#hunt`), the catch in chapter 14
  (`#catch`), the zoom into the fractal border in chapter 19 (`#zoom`, `#zoom-title`). Their scripts are unchanged; they find their
  elements by id wherever they stand.
- Films: `tools/fig13/story/films.py` holds the words (what it shows, what to watch for), written from the films' own stills
  (`tools/fig13/book/short/stills.cjs`) and captions. Films 1-12 are `figure.sfilm#film-N`: a poster button; a tap loads
  `fig13/gallery.html?embed=1&only=1&part=N` in place (`only=1`, new: this film alone, the bar spans it, it stops at its end, no
  previous/next). One film or station at a time; the sheet pauses meanwhile. Film 6 is the wide version of 5 (a second button in its
  block). Films 13 and 14 are the recordings in chapters 17 and 15 (`#film-13`, `#film-14`), with a "what to watch for" box after them.
  A `[data-film=N]` button anywhere goes to film N and plays it.
- Chapters 0-21 read open (`section.psec.is-story`): their opening, part n.1, the parts in `FRONT` (the short book's front matter plus the
  parts that hold a film or a station: 0.2, 0.3, 1.2, 2.2, 2.3, 10.9, 15.6, 20.6), the films and stations, and the key result (its own
  `h4.pkey`). Every other part, and Problems, Data and checks, Sources used, is a closed fold whose heading starts "The working"
  (`h4.pwork`; `fold.js` folds only those in a story chapter). Appendices A-C stay closed cards. Every word of the chapters is still on the page.
- Stations get their controls and "Try this" (`STATION_TEXT`): shapes (numbers from the table of §10.7), butterfly, hunt, catch, eye-live.
- Old addresses: `butterfly-dashboard.html`, `flower-hunt.html`, `butterfly-catch.html` without `?embed=1` replace themselves by
  `momentum-spirographs.html#butterfly`, `#hunt`, `#catch`; the page opens the station named in its hash (also `#shapes`, `#eye-live`).
  The film pages in `fig13/` and `gallery.html?part=N` are unchanged, so shared film links still play full screen.
- Check: `tools/fig13/story_check.cjs` now taps every film poster and asserts that the player loads that film alone and its page draws
  (11 posters), besides KaTeX, anchors (old ids incl. `#films`, `#inside`, `#eye`, ...), stations and overflow.
- Text stays in HTML, so the German and Arabic pages can translate it (the page is still in `ENGLISH_ONLY` of `tools/i18n/build.py`).

## Appendix D: how it was computed on Kaggle (14 December 2026)

`notes/fig13/readability/chapters/D-kaggle.md` is the fourth appendix. It says where the numbers of chapters 5 to 20 were computed: the model and the kernel (D.2), Table D.1 of the 35 recorded jobs, the eye run in full (D.4), the software and libraries (D.5), the six record notebooks (D.6), the pins to git commits and the R2 results (D.7) and what was not recorded (D.8). Table D.1 is not typed: `tools/fig13/kaggle_pdf/page_d.py` fills it, between the `jobs-table` comments, from the JOBS tables of the six notebooks in `tools/kaggle/figures/fig-13/` (`tools/fig13/kaggle_pdf/jobs.py` reads them; nothing is run). `story_build.py` knows the letter D in its chapter list and in the heading, anchor, section and appendix-link patterns.

**Translated (15 December 2026).** The chapter and its contents entry no longer carry `translate="no"` (`NOT_YET_TRANSLATED` in `story_build.py` is empty), and the "English only for now" paragraph is gone from `D-kaggle.md`; its 141 pieces are in `i18n/{de,ar}/simulations__momentum-spirographs.html.json`. The computation PDF it links to is English (the paragraph says so). In Arabic, Latin names and expressions in the text (`T4`, `t*`, `E = 91.06 J`, `3840 × 2160`) are wrapped in LRI…PDI, and `styles/i18n.css` sets `unicode-bidi: plaintext` on the cells of the appendix's tables so that a machine or run name reads left to right. The line of the page head that says "three appendices" and the appendices band are translated text from before the appendix and were not changed.
The appendix links to the computation PDF in R2 (`data/fig13/kaggle-pdf/2026-12-14/fig13-kaggle-computations.pdf`); upload it before the page is merged.

## The page map: a menu and six sections (15 December 2026)

Numa opened the page on a phone and could not find his way (120 000 px of scroll, the live sheet far down, the strongest material buried).
The page is now six numbered sections, in this order, under one sticky menu (`nav.f13menu`, `data-fold-bar`, so the fold headers pin below it;
44 px pills that scroll sideways on a phone; the current section is marked `aria-current` by a small script at the foot of the page).
Every section opens with a kicker, a title and one plain line of purpose (`.f13sec__head`).

1. **Watch** (`#start`): Film 14, the v2 repaint of "One kick, one map, one book", comes first: the map of strikes filling in like an eye, coloured by the parting time on the log-time scale v2 (the text says what the colours mean and that they never mean height). Film 15 (the five-part plain-words film, `#film-15`) follows. The list of all fifteen films is a closed `<details id="films">` under them (written by `story_build.py`; a link to `#films` opens it). The start film has the id `film-start`; `#film-14` is still the copy in chapter 15.
2. **Explore** (`#explore`): the live sheet with its handles, "Try this" and parameters (unchanged), then `#stations`, five cards that jump to the stations in chapters 10, 11, 12, 14 and 20.
3. **Understand** (`#story`): the article (chapters 0-21, appendices A-D). Each chapter now carries one plain line under its title (`CH_PURPOSE` in `tools/fig13/story/films.py`, class `psec__purpose`). The article's head lost its file-path byline.
4. **Derivations** (`#derivations`), 5. **Computing** (`#computing`), 6. **Downloads** (`#downloads`): written by `story_build.py` between `<!-- hubs -->` and `<!-- /hubs -->` (checked by `--check`). Derivations lists every chapter that has "The working" folds and a button, `data-open-working`, that clicks the fold script's "Expand all". Computing points to appendices A-D. Downloads links the short book, the whole-story PDF, the Kaggle computations PDF, the 17-page derivation and the MP4s of films 14, 15 and the eye over an hour; all of them are R2 files that exist (`notes/fig13/runs/r2/`) or `fig13/straightening-derivation.pdf`.
- Nothing was removed: every id and anchor of the earlier page is kept (the menu replaced only the row of "On this page" pills).
- German and Arabic: the 117 new pieces are in `i18n/de` and `i18n/ar` (source `notes/fig13/menu/tr_menu.py`, stored with `tools/i18n/fill.py`); chapter titles in the Derivations list reuse the translated chapter headings.
- Checked with `tools/fig13/story_check.cjs` at 390 px and 1280 px (ALL PASS, no overflow) and screenshots at both widths, also of the Arabic and German pages at 390 px. State: `notes/fig13/menu/state.md`.

## Seven sections, a contents panel, a Data log, calm frames, brackets that fit (16 December 2026)

Thread "Fix visual flaws and navigation on Fig. 13". State: `notes/fig13/visual-nav/state.md`. Nothing was removed or cut; every
id and anchor of the page is kept.

- **Seven sections.** The menu (`nav.f13menu`) now names seven numbered sections: 1 Watch `#start`, 2 Explore `#explore`, 3 Understand
  `#story`, 4 Derivations `#derivations`, 5 Computing `#computing`, 6 Data log `#data-log`, 7 Downloads `#downloads`. On a desktop
  (1100 px and wider) the seven links sit in the bar; on a phone the bar shows a Contents button, the section you are in with the
  name of the part or chapter under it ("3 · Understand / The eye, straightened"), and a thin progress line. All of it is set by the
  script at the foot of the page from the scroll position (one `requestAnimationFrame` per scroll).
- **Contents panel** (`#f13toc`, between `<!-- f13toc -->` and `<!-- /f13toc -->`, written by `contents()` in
  `tools/fig13/story_build.py`, checked by `--check`): a drawer from the reading side (left in English and German, right in Arabic),
  420 px on a desktop, the full width on a phone, with the seven sections and under each its parts: the two films and the film list;
  the live sheet and the stations; the six parts and 22 chapters of the story; appendices A-C; appendix D and the data sets. The
  place you are in is marked (`aria-current`). It closes with its Close button, the backdrop, Esc or a link, and gives the focus back.
  The story's own list of chapters (`.paper__toc`, desktop) now stays in view below the menu and scrolls by itself.
- **Data log** (`#data-log`, written by `datalog()`, `story_build.py:598`): where each number was computed (cards to appendix D,
  appendix A and the Kaggle PDF) and every one of the 99 data sets in R2 (9.2 GB), read from the index files
  `notes/fig13/runs/r2/*.json` and grouped by `DATA_GROUPS` (`story_build.py:568`): Kaggle runs and sweeps, derived arrays and
  studies, films and film data, pictures and maps, documents. Each row: the set's name, date, number of files, size (SI units,
  `size_si()`), its stored English description (`lang="en"`, not translated) and a link to its index file on GitHub. Computing now
  points to the Data log for the Kaggle runs.
- **Frames.** One calm style instead of many: no drop shadows on folds, fold heads, stages, panels or play buttons; "The working"
  parts in the story are hairline rows, not cards; display equations lose the wine bar on their left; "Try this" and "Watch" boxes are
  a hairline box; one corner radius (8 px). Section heads get a hairline above, a larger title and 56 px of space, so the seven
  sections read as a hierarchy while scrolling. The scientific pictures and films keep their colours (scale v2).
- **Brackets.** `public/scripts/bracket-fit.js` (`<body data-bracket-fit>`) sizes every bracket to what it holds, keeps inline
  formulas from breaking inside a bracket, and mends what still does not fit; the equation rows of `sim.js` no longer break inside a
  bracket. Scanner: `tools/fig13/bracket_scan.cjs`. Before: 158 failures at 390 px; after: 0 in English, German and Arabic at 390 and
  1440 px. Details: `docs/scripts/bracket-fit.md`.
- **Flaws found while checking, fixed** (all were on the live page): 19 equation marks (`% anchor 9:epsilon` …) showed as text after
  their equation, because a mark written on the line after `\]` fell outside the maths: `story_build.py` now drops the marks once the
  anchors are read (`ANCHOR_MARK`). The energy button (`#anat`) was cut apart on the German and Arabic pages (`<svg viewBox` lost),
  because a tag with two translated attributes (aria-label and title) got two edits over the same span: `tools/i18n/build.py`
  `translate()` now rewrites such a tag once. The list of fifteen films sat in a 33 px column (a `.f13start li` grid rule meant for
  the Watch section's own list): `.f13start .films-index li` resets it. Phone toolbar labels were cut to "Neusta…": on phones they
  now wrap to a second line. A full stop or comma after an inline formula could start the next line ("0.065" / ". A strike"):
  `bracket-fit.js` `glue()` now keeps it with the formula.
- German and Arabic: the 44 new pieces are in `i18n/de` and `i18n/ar` (source `notes/fig13/visual-nav/tr_nav.py`, which stores them
  with `tools/i18n/fill.py`); `tools/i18n/build.py --check` reports 0 untranslated.
- Checked: `story_check.cjs` ALL PASS at 390 and 1280 px; bracket scan 0 at 390 and 1440 px in all three languages; screenshots of
  the whole page before and after at 390 and 1440 px in all three languages (links in the state note).
- Speed, main before → after (`tools/fig13/speed_check.cjs`, median of 3; desktop 1280 px; phone 390 px, CPU 4× slower, 1.6 Mbit/s,
  150 ms; the scroll test is 30 screens from `#story`, so its totals differ from the table below):

  | | desktop before → after | phone before → after |
  |---|---|---|
  | bytes received at load | 1 177 → 1 191 kB | 1 177 → 1 191 kB |
  | load event | 0.41 → 0.46 s | 7.27 → 7.32 s |
  | longest main-thread block at load | 59 → 62 ms | 300 → 246 ms |
  | layout time at load | 0.07 → 0.09 s | 0.59 → 0.64 s |
  | longest block while scrolling the story | 142 → 87 ms | 979 → 938 ms |
  | long tasks summed while scrolling the story | 0.50 → 0.42 s | 13.7 → 13.0 s |

  No regression: the 14 kB are `bracket-fit.js` and the new styles; the differences in load time are within run-to-run spread.

## Arabic punctuation, words inside formulas, long phrases on phones (17 December 2026)

A last walk of the whole page at 390 and 1440 px in English, German and Arabic (every screen photographed, about 800 shots, and an
overflow scan of every element) found three things, now fixed:

- **Arabic punctuation.** A full stop or comma after an inline formula could start a line on the Arabic page (22 places at 390 px,
  14 at 1440 px). `bracket-fit.js` `glue()` now glues formula and mark on right-to-left pages too, and `puncts()` checks it; see
  [bracket-fit.md](../scripts/bracket-fit.md). The sum after "By (7.8)" in §7 was split in two at its "=" in
  `notes/fig13/readability/chapters/07-lean.md` (and its German and Arabic entries re-keyed), being too long for a phone line.
- **English inside German and Arabic formulas.** 66 phrases (`\text{the sheet}`, "that is", "maps every motion to a motion." …)
  are now translated by `tools/i18n/build.py` `math_text()` from `i18n/<lang>/math-text.json`; see [i18n.md](../i18n.md).
- **Long phrases on phones.** In equation rows a phrase like "the angular momentum of the whole pendulum about the fixed pin" (1.11)
  ran out of its row; it now breaks between its words (`sim.js` `eqKeepBrackets`, [sim.md](../scripts/sim.md)), in all languages.

Checks: bracket scan (now with `punct`) 0 failures in all three languages at 390 and 1440 px (one German 1440 run showed one `tall`
by 0.16 em that did not come back on the rerun, nor on main); `story_check.cjs` ALL PASS at 390 and 1280; no element outside the
screen except the skip link and the tables that scroll by design. Speed (`speed_check.cjs`, phone, median of 3), main → branch:
Arabic load 8.98 → 9.01 s, longest block while scrolling 1 100 → 941 ms, long tasks summed while scrolling 10.8 → 11.8 s (the same
main measured 11.9 s in an earlier run); English load 7.33 → 7.31 s, scrolling 12.1 → 11.2 s. No regression beyond run-to-run spread.

## Speed (15 December 2026)

Measured in headless Chromium against a local gzip server, once as a desktop (1280 px) and once as a phone (390 px, CPU 4× slower, 1.6 Mbit/s, 150 ms latency); /r2/ files are not served locally, so videos are not in these numbers (all are `preload="none"`; no iframe loads before a tap). The page: 14 000 elements, 235 canvases (228 of them the catalogue's), 6 785 formulas.

| | desktop before → after | phone before → after |
|---|---|---|
| bytes received at load | 1 988 → 881 kB | 1 988 → 881 kB |
| load event | 1.8 → 0.76 s | 15.3 → 7.5 s |
| longest main-thread block at load | 295 → 114 ms | 2 086 → 336 ms |
| layout time at load | 0.96 → 0.19 s | 6.0 → 0.93 s |
| longest block while scrolling into the story (KaTeX) | 4 373 → 176 ms | 21 337 → 1 019 ms |
| main-thread blocked while scrolling into the story | 8.3 → 0.8 s | 51 → 4.0 s |

Causes found by measurement: (1) KaTeX typeset all 6 785 formulas in one block as soon as the story came within 1 600 px (`public/scripts/sim.js`); (2) the browser laid out the whole 14 000-element article at load; (3) three station scripts fetched 1 MB of images far below the fold at load.
Fixes: `runLazy()` in `sim.js` typesets the host element of each formula (found by a text walk) when it comes within 900 px of the window, 10 ms at a time, so a formula in a closed fold is typeset when the fold opens; a link to an anchor typesets that part at once, `beforeprint` and `window.typesetAll()` typeset everything (`story_check.cjs` calls it). `content-visibility: auto` on the story's blocks and the three hubs (off when printing); a small script re-scrolls to a far anchor while the layout settles (until the reader scrolls). `fig13-families.js` and `fig13-straight.js` set `img.loading = 'lazy'`.
Not measured: the time to the first frame of a film, which is the download of its MP4 from R2 after the tap (poster first, 20-40 kB). Real compression on Cloudflare is brotli, so the HTML (1.06 MB, 330 kB gzip) is smaller still.

## Smaller and in order (20 December 2026, thread "Shrink and reorder the Fig. 13 page")

Numa: the page was too big and too disorganised. The one scrolling page is now nine pages, and nothing was deleted. Plan, measurements and state: `notes/fig13/shrink/plan.md`, `notes/fig13/shrink/state.md`.

- **Order.** `momentum-spirographs.html` keeps the story: Watch, Explore, Understand (chapters 0-21 with the working folded out), then the doors and Downloads. The end of every chapter has one link, "The working of this chapter", to `simulations/fig13/working-<i…vi>.html#wk-N`, one page per part of the story (I Foundations, II Twins and the eye, III Hard strikes and tip drawings, IV Closed orbits and the butterfly, V First long watches, VI Last long watches). Each working page has a tab bar (The story, I-VI, Computing, Data log) and a link back to the chapter. Appendices A-C are `fig13/computing.html`; appendix D and the 99 data sets are `fig13/data-log.html`. The Derivations door on the story page lists the six parts and their chapters; the contents panel lists parts and chapters only.
- **Nothing lost.** `python3 tools/fig13/shrink_lost.py [rev]` compares the page before (default `4ad9e1f`) with the nine pages: 756 old ids and 3 301 text blocks, 0 lost (the sentences rewritten on purpose are named in the file). All 187 equation tags are present once, plus two deliberate restatements.
- **Links.** English text and `#anchors` are unchanged; `public/scripts/fig13-where.js` and `fig13-where.json` send a link to an id that sits on another page to that page ([docs/scripts/fig13-where.md](../scripts/fig13-where.md)). The old story anchors still work from outside.
- **Built by** `tools/fig13/story_build.py` (`Out` lines are tagged front or working at each `h4`; `sub_page()` writes the subpages; `--check` verifies all nine pages and the JSON). Never edit the generated pages. The inline style moved to `public/styles/fig13-story.css` ([styles.md](../styles.md)).
- **German and Arabic.** Nine pages each, per-page tables ([i18n.md](../i18n.md)); `build.py --check` is clean.
- **Check.** `NODE_PATH=$(npm root -g) node tools/fig13/shrink_check.cjs http://localhost:8731/simulations <1280|390> <dir>` (all nine pages: errors, KaTeX, raw formulas, overflow, failed requests, unique ids, dead links, equation tags, a cross-page click). It replaces `story_check.cjs` for the split page, which still expects the whole article on one page.

| Measured (local server, `speed_check.cjs`) | before | after |
|---|---|---|
| story page HTML (de / ar) | 1 136 kB (1 239 / 1 457) | 343 kB (366 / 414) |
| bytes received at load | 2 343 kB | 1 621 kB |
| page height at 1280 px | 63 713 px | 55 833 px |
| elements | 14 808 | 4 332 |
| phone load event | 13.1 s | 9.4 s |
| phone main thread blocked while scrolling | 14.5 s | 0.35 s |
| desktop load event | 0.53 s | 0.44 s |

The text is the same, moved: 114 350 words once, now 21 255 on the story page and 98 000 on the eight others (in-page tables of contents counted twice). The working pages are 80-123 kB each.

Since 27 December 2026 the abstract, the guide and the opening of chapters 1 to 21 speak in Numa's voice ("we", the aim first, the link to the chapter before). The chapters stay the source; `notes/fig13/voice_rewrite.py` records which paragraphs changed. The derivations are unchanged.
