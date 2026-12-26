# Phyein Usul (Numa Koudsie's physics website) — ownership and update notes

This is Numa Koudsie's physics website, Phyein Usul. Owner: Numa. Changes need Numa's explicit request.

The GitHub repository `Numa1997/SiteTest` is its source: `index.html` and `public/` are the site; `README.md`, `docs/` (what every file
and script is and how it works) and `tools/` sit beside them. It runs in one place:
- Primary, since 20 October 2026: <https://phyeinusul.com> (and www), Cloudflare Worker `phyein-usul`: static assets plus `worker/r2.js`, which serves run data from R2 (read `docs/usul.md`, "The run store"), built from
  `main` (`npm run build`, then `npx wrangler deploy`; settings in `wrangler.jsonc`). Since 21 October 2026 Cloudflare Workers Builds
  runs both commands by itself on every push or merge to `main`, so merging into `main` publishes the live site. See `docs/usul.md`.
- GitHub Pages, <https://numa1997.github.io/SiteTest/>: switched off (Numa, 9 December 2026).
Change the repository first, build and check it, update the `docs/` pages that describe the change, and run
`python3 tools/inventory.py` (it rewrites `docs/files.md` and fails if a file is undescribed). After adding, renaming or removing
a page, run `python3 tools/redirects.py` (it rewrites `public/_redirects`, which serves each page at its short address on
Cloudflare; `--check` fails if it is out of date). Work on a branch. Merging into `main` deploys. When a change is finished,
checked against the other sessions' work on `main` and tested in a real browser, merge it and publish without asking, then
verify the live site (Numa, 3 November 2026, confirmed 26 December 2026). Unfinished or untested work stays a pull request. A
film goes on the site only after Numa has judged it, walkthrough files change only with his permission, and a manual
`wrangler deploy` happens only when Numa asks.
Languages (since 23 October 2026): English is the only source. `tools/i18n/build.py` writes the German and Arabic pages into
`public/de/` and `public/ar/` from the English pages and the tables in `i18n/<lang>/`; after changing an English page that has a
translation, `scripts/catalog.js`, a script using `T('…')` or a stylesheet with an `.rtl.css` copy, run it (`--check` fails on
anything untranslated) and commit what it writes. Never edit `public/de/`, `public/ar/`, `scripts/i18n/` or `*.rtl.css` by hand.
Terms: `docs/glossary.md`; mechanism: `docs/i18n.md`. Arabic pages give the name as نعمة سائر قدسية.
Out of bounds for writes: the ChatGPT version `numa-physics-lab-chatgpt-k0ixwk` (its earlier copy `sitetest-chatgpt-r14hvr` was deleted)
and the unrelated app `physik-radar-xvy59b`. This is a project instruction, not a technical access control.

Layout (paths below are under `public/`, which the build serves at the site root; `index.html` and the build files sit at the root): `index.html`; `styles/site.css` and `styles/sim.css`;
`scripts/curve.js` (since 30 October 2026, on the figures that have one so far, see `docs/scripts/curve.md`: a parameter curve, a knob that moves by itself along a chosen or
drawn curve while the figure runs; every number in the page's store; `docs/scripts/curve.md`);
`images/phyein-usul-mark.svg` (the logo: above the name with a short note on the home page, and linking home in the top bar of
the catalog, Portfolios and every simulation page); `_headers` (Cloudflare's response headers); `scripts/sim.js` (shared helpers, lecture-note typesetting, walkthrough engine);
`scripts/walk/<key>.js` ("From symbols to code", one file per page, chosen by the page's `data-walk` key:
each equation paired with the page's own code lines; keep the excerpts identical to the page code when either
changes; live values come from `Sim.live()` in each page); `simulations/*.html` (the figures listed in `scripts/catalog.js`, Fig. 11 being Double Pendulum under Control, `simulations/pendulum-control.html`, figures from `tools/fig11/`, and Fig. 12 A Pint of Guinness on a One-Wheel Cart, `simulations/beer-slosh.html` (rebuilt 6 November 2026: a live 3D Navier–Stokes solution of the stout by APIC in `scripts/stout-cart.js`, in the Guinness tulip glass measured from a drawing (`scripts/guinness-glass.js`, `tools/fig12/glass_profile.py`), open at the rim so it spills, coupled both ways to a one-wheel cart with a DC drive motor, a PI speed loop and a skyhook suspension, drawn by `scripts/stout-view.js`; English only, excluded from `tools/i18n/build.py` by `ENGLISH_ONLY`; docs/simulations/fig12-beer-slosh.md); and the project Balancing Two Rods on a Cart, `simulations/double-inverted-pendulum.html`, a real-time page with walkthrough `dipc` and, since 5 November 2026, a data panel (logs of every 1 ms step and every controller sample; its ledger sits in the page's own `Sim.data`), kept in this folder so that `tools/i18n/build.py` makes its German and Arabic pages, docs/simulations/fig11-double-inverted-pendulum.md. On 4 November 2026 the two swapped back: Double Pendulum under Control is Fig. 11 again, in all three languages, and the old address `portfolios/pendulum-control/` answers with a 301 redirect, `tools/redirects.py`).
Folds: `scripts/fold.js` + `styles/fold.css`, the fold-out mechanism of Physik Radar and the project apps, in one colour (no colour
coding). Level 1 is a section card with a header band (number, title, a line of counts, round toggle) that pins to the top of the window
while open; level 2 is a part inside it, pinned under its section's band; cards keep details behind More / Less. It turns, at load:
each lecture-note section `.psec` (and each `h4` part in it), the walkthrough `#walk` (called by `sim.js` once drawn), the home page
sections, each Portfolios project and its numbered parts. The simulations list is one card per simulation, titled with its name and
numbered by its figure, in figure order; it opens as a column of closed titles (no search, chips or counter since 3 November 2026, at Numa's request). Everywhere every card starts closed, and what a reader opens or closes lasts for that visit only (Numa, 3 November 2026); Expand all / Collapse all move as one smooth motion; a link into a
closed fold opens it first and lands below the pinned headers; printing opens everything. A page bar that sticks across the whole width
(the home index on phones) carries `data-fold-bar`, so the headers pin below it. Without JavaScript every page reads fully open.
Simulations page: `simulations.html` lists every simulation as one fold card, in one column in figure order (see Folds above); an open card
shows its paper abstract (thumbnail with a numbered caption, field and year, summary, the key equation typeset by KaTeX, model, method,
what the reader sets, concepts, links to the figure and to its lecture note). It draws itself from
the registry `scripts/catalog.js` (`SIMULATIONS`, `SIM_FIELDS`, `SIM_TOOLS`) with `styles/catalog.css`; thumbnails are
`images/sims/<id>.webp`, 800 × 500 px stills of each page's main figure. To add a simulation: its page in `simulations/`, one entry in
`SIMULATIONS` (and its field in `SIM_FIELDS` if new), its thumbnail (a missing one shows the Fig. number instead), and its number in the
hand-written Fig. links at the top of every simulation page. Simulation pages link back to `simulations.html`; the home page keeps its plates
and links to the catalog from the hero button, the section intro and a button under the plates.
Design: the house design, as the stylesheets implement it and `docs/styles.md` records it (read it before changing styles): titles in
Instrument Serif at weight 400 on the simulation, catalog and Portfolios pages (`styles/sim.css`, `styles/catalog.css`), and in IBM Plex
Serif at weight 600 on the home page alone (`styles/site.css`); IBM Plex Sans text, IBM Plex Mono labels, every box outlined, no card shadows. Accent wine `#7a1f2b`. Explanations are lecture
notes set like the house LaTeX write-up: `styles/paper.css` (prose and symbols in Latin Modern Roman, self-hosted in `fonts/lm/`, token
`--tex`; mathematics by KaTeX 0.16.11, self-hosted in `vendor/katex/`, woff2 only; abstract box, wine section badges, numbered display
equations on the quote ground, figures on white plates with "Figure n" captions, exercise boxes). Each simulation page ends with
`<article class="paper" id="paper">`: motivation, model, derivation (★ marks the heavier parts), numerical method, what is on screen,
limits and further reading; `sim.js` loads KaTeX and typesets `\( … \)` and `\[ … \]` in every `.paper`. No question-and-answer format.
Plotted figures in the notes are inline SVG made with the house chart style (white plate, clipped plot, Plex Mono ticks) from the page's own
formulas; every number in a note comes from a computation or the page code.
Figs. 9 (driven oscillator), 10 (wind turbine control) and 11 (Double Pendulum under Control) solve the whole run first (RK4), store every sample in the dataset, then play the
stored samples back; nothing is integrated while the reader watches.
Portfolios: `portfolios.html` introduces seven long research projects. Five are pages generated from their source in `portfolios-src/<name>/`
(not served) and never edited by hand; the fifth, Balancing Two Rods on a Cart (`simulations/double-inverted-pendulum.html`, project 05 since 4 November 2026, vacuum and air since 7 November 2026), and the sixth, Balancing Two Rods in a Liquid (`simulations/rods-in-liquid.html`, project 06 since 7 November 2026: the liquid work with a machine that can swing up there, docs/simulations/project06-rods-in-liquid.md), are written by hand like simulation pages and run the same script, each with its settings block `#dipc-page`; keep the two scripts identical; see docs/portfolios.md. `portfolios/droplet-collection/` (Droplet Collection:
`python3 portfolios-src/droplets/tools/build.py --site`), `portfolios/rotor-pendula/` (Rotor Pendula: lecture notes, simulation and
turbulent-wind tabs in one page, `python3 portfolios-src/rotor-pendula/tools/build_combined.py --site`), `portfolios/hydraulics/`
(the Hydraulic Press Study: one page with three tabs, which links the site's font files, `#servo`, `#ideal`, `#theory`, generated by
`python3 portfolios-src/hydraulics/tools/build_combined.py --site`) and `portfolios/impact/` (Iron, Cotton and the Head, written by
`python3 portfolios-src/impact/build.py --site`; the Arabic page alone links `fonts/arabic.css`, Amiri and Noto Naskh Arabic under
the OFL, added on Numa's request on 22 October 2026). The Hydraulic Press Study and Iron, Cotton and the Head also have German and
Arabic pages (`de.html`, `ar.html`).
Data panel, a pipeline in three files. `scripts/dataset.js`: `Sim.dataset()` gives a page one named store (dims, typed-array variables,
scalars, attrs; the shape of an xarray/NetCDF dataset) and the page writes every number into it at the line that computes it, every frame,
overwriting the last frame; nothing is recomputed for display. `scripts/datalog.js` + `styles/data.css`: the panel, which only reads the
store and does no work while closed (since 24 October 2026 a bookkeeper, skill `phyein-usul-bookkeeper`): a headline of the 3 to 7
numbers the animation is about, live, with sparklines; one table in causal sections (symbol, meaning, value aligned on the decimal
point, unit, Δ, how obtained, check), its words rewritten at most 4 times a second while the simulation plays, Live on by default;
the books, each balance with its residual stored by the page and added again by the panel; arrays as rows that open in place into
tables copied at one instant. A page declares this in `Sim.data.ledger` (Figs. 9, 10 and 11 and the simulation and wind tabs of Rotor Pendula, in `scripts/ledger/<page>.js`; Droplet Collection, in its `datahooks.js`; project 05, Balancing Two Rods on a Cart, inside the page); without
it the panel shows the page's `groups` in the same table. Read values:
a switch in each figure's caption, off by default (a hover readout over the running figure proved disruptive and was removed); while on, a click
or tap pins the object under it (rings up to 22 px around the point), a drag moves the pin, the page's own pointer actions are held back,
the marker follows the object every frame and its values sit in a strip under the figure, rewritten 4 times a second. Check: stored
value, the formula recomputed from the stored inputs, the pixel or SVG element read back from the picture, at one frame. Record one round:
`Sim.data.round` says what a round is (one period, one loop, ten seconds); every frame of it is copied (all scalars and the pinned point,
at most 600 samples), then shown as charts and a table and saved as .npz + CSV; at most five rounds are kept. Save: the store as .npz +
dataset.json + the rounds as CSV + README. The contract is at the top of datalog.js. A page loads dataset.js after sim.js and datalog.js
after its own script (all eleven figures, the Fig. 12 page computed on Kaggle (`simulations/guinness-kaggle.html`, whose `guinness-playback.js` appends datalog.js once its store is declared), project 05 Balancing Two Rods on a Cart (`simulations/double-inverted-pendulum.html`, whose store is proved honest by the tests in `notes/fig11/panel/`), the Droplet Collection page, the three pages (English, German, Arabic) of Iron, Cotton and the Head, whose hooks are in
`portfolios-src/impact/datahooks.js`, and the ideal and servo presses of the Hydraulic Press Study, whose store and hooks sit in their
own pages, and the simulation and wind tabs of Rotor Pendula, whose stores sit in `portfolios-src/rotor-pendula/rotor_sim.html` and `rotor_wind.html` and
whose links to the shared files `tools/build_combined.py --site` rewrites). `Sim.live()` reads the store too. Keep the taps where the page computes a value; keep the
walkthrough excerpts untouched (insert after a quoted line, never inside a quoted pair).
How Numa expects Claude to work (persistence, plain language, build when clear) is in CLAUDE.md.
Security (October 2026): every page, the portfolio pages included, opens its head with the charset line, then a Content-Security-Policy meta tag and `<meta name="referrer" content="strict-origin-when-cross-origin">`. One exception (checked 29 October 2026): the CV page `cv/index.html` (added 25 October 2026) has a stricter policy of its own (scripts only from the site and none inline) and no referrer tag; on phyeinusul.com `_headers` sets the referrer rule for it anyway. The policy admits the site's own files and nothing else; inline scripts stay allowed because every page keeps its code inline. Two studies add `'unsafe-eval'` to `script-src` and `blob:` to `worker-src`, because their solver worker is built at run time from a `blob:` address: the Hydraulic Press Study (its three pages) and Rotor Pendula (`tools/build_combined.py` adds them); a meta policy binds only its own page. A new page copies both meta tags; a new outside resource needs its origin added to the policy in every page. Fonts are self-hosted in `fonts/` (`plex.css`, `instrument-plex.css`, and `arabic.css` for the Arabic pages and for the Portfolios page in English and German, whose Arabic labels need it; IBM Plex and Instrument Serif under the SIL Open Font License, `fonts/OFL-*.txt`), the same files Google Fonts serves: never link fonts.googleapis.com again, it sends every visitor's address to Google. The portfolio generators write both meta tags and inline or self-host their fonts; no page links Google Fonts (checked 29 October 2026: `grep -rl fonts.googleapis public index.html` finds nothing). Response headers: on phyeinusul.com they come from `public/_headers` (nosniff, framing only by the site itself, referrer, permissions, opener isolation, HSTS for one year, and since 31 October 2026 a year of caching for `*.woff2` font files only, so a changed face needs a new file name; see `docs/usul.md`).
