# Inspection of the stored data for Figs. 3 to 8

26 December 2026, on `main` at `eed5975`, PR 334 at `5c5dc765`, PR 338 at `305fa6c9`. Read-only: no run, no merge, no deletion.
**Fact** = run or read for this report. **Inference** = concluded, not run.

## Result

| Fig. | Data correct | Data complete (every state and display) | Page plays it | What is missing |
|---|---|---|---|---|
| 3 | yes | yes for every slider position | on `main` no; PR 338 yes | merge of 334 and 338 after their conflicts are resolved |
| 4 | yes | every slider step; not parameter curves | no | loading code; a player feature for one file per 100 px of λ |
| 5 | yes | no: moving parcels, two numbers with dispersion off, parameter curves | no | play sheet; parcels need a decision |
| 6 | yes | waves are composed in the browser from a sine table | no | own loading code; the player reads this file wrongly |
| 7 | yes | 10 preset paths only; edited, random and audio-driven shapes are computed live | no | own loading code; the player cannot read its files |
| 8 | yes | 6 presets; hand drawing stays live by decision | no | loading code keyed by preset name |

## 1. The chain, figure by figure (Fact)

Model (`tools/sims/<name>.py`) → Kaggle run → index (`public/data/sims/generations.json` and `<name>/<date>/index-<name>.json`) → R2,
served at `/r2/sims/<name>/<run>/` (`worker/r2.js`) → page. For all six the first four links exist (runs v26 to v31,
status `live_ok`). For all six the chain stops at the page: none of the six pages on `main` loads `simdata.js`, and the registry
lists `"pages": []` for each. Where each page computes, in `public/simulations/`:

| Fig. | Page | Computing lines |
|---|---|---|
| 3 | `Interactive Double-Slit Experiment Visualization.html` | 626 (L1, L2), 628 (δs), 716 (exact curve), 742 (bright directions) |
| 4 | `Transverse and longitudinal waves.html` | 801 `longAmp`, 836 `draw`, 980 (ωt) |
| 5 | `water-wave.html` | 638 `k`, 640 `f`, 745 (parcel position) |
| 6 | `wave-interference.html` | 624 `y(w, X)`, 729 `lines` |
| 7 | `phasor-sums.html` | 815 `sumAt`, 846 `refinal`, presets at 671 |
| 8 | `draw-decompose.html` | 755 `dft`, 772 `chainAt`, 814 `rebuild` |

## 2. What `live_ok` proves

Fact (`tools/sims/verify_live.py`, `check_r2` from line 29, pages from line 132): on 25 December the live site listed the run from
that code commit, and every file under `/r2/` had the size and SHA-256 written in `generations.json` (all six sets are below the
100 MB limit, so every file was read whole).

It does not prove: that the values are right (the SHA-256 compares the copy with what Kaggle wrote), that any page reads them (no
page was opened, the list is empty), that they cover the page's states, or that the model's own checks passed (`wave_bench` writes
no `checks_passed` flag). It says nothing about today: phyeinusul.com is blocked from cloud sessions.

## 3. Data against the models and the pages

**Models (Fact).** All six models were run locally. Every binary file listed in the index is byte-identical (SHA-256). The summary
JSON files differ only in the run time `wall_s`, and for Fig. 5 also in the last digits of the integrated Stokes paths. This needs
NumPy 2.1.3, SciPy 1.16.3 and AVX-512 switched off (`NPY_DISABLE_CPU_FEATURES`), as on the Kaggle machine; otherwise last digits
differ.

**Pages (Fact).** Local data against the values the pages on `main` compute, headless Chromium, largest absolute difference:

| Fig. | Positions compared | Largest difference |
|---|---|---|
| 3 | 317 (defaults, all corners, 300 random), 397 338 numbers, with PR 338's `wire_test.cjs`, page merged with `main` | 1.3e-13; 0 pixels differ |
| 4 | λ 8 values incl. 100 and 400, with 4 (A, N, f) sets incl. both ends | 1.4e-12 |
| 5 | λ 7 values incl. 120 and 400, 4 (A, f) sets, dispersion on and off | 6.7e-16, except the two numbers below |
| 6 | 3 presets, 3 edits of wave 1 incl. ends, 6 waves | 4.3e-6 px (model's bound 1.2e-5 px) |
| 7 | 10 preset closed paths at 1500 points; one arm sum per preset | 1.2e-7 (float32) |
| 8 | 6 shapes, K = 1, 2, 24, 77, 119, 120 | 7e-12; phases differ only for terms of amplitude about 4e-16 |

The repository's own tests `test_<name>.cjs` also pass for all six on `main` merged with PR 338.

**Not covered by stored data** (Fact from page code and model headers unless marked):

- All figures with parameter curves: a curve moves a slider between its steps (`curve.js`, `loosen`): Fig. 4 amp, freq, lambda;
  Fig. 5 amp, lambda, freq; Fig. 6 wave 2 (Inference for Fig. 6). PR 338 sets Fig. 3's knobs to whole steps.
- Fig. 3: screen geometry, the wavelet animation, and the two cos² intensity curves are still computed in the browser (the stored
  path difference enters the exact one).
- Fig. 4: sin and cos of the running phase ωt are in a 3600-row table (blend error 4e-7); crest and compression positions and the
  products Ak, Aω, ρ extremes are arithmetic in the browser.
- Fig. 5: parcel positions and velocities and the surface line need sin and cos of kX − ωt at running time: **not stored**. With
  dispersion off the page's u_surf and Stokes drift use the slider frequency; the stored ones use the dispersion frequency
  (differences up to 2.7 and 2.2). Both are products of stored ω and a, so no new run is needed.
- Fig. 6: the page samples one point per screen pixel (933 at 1400 px width), the stored unit and preset tables are on 801 whole
  px; only the sine table serves every case. Sum, peak, edited spectrum lines and beat numbers are computed in the browser.
- Fig. 7: only the unit circle table serves edited arms; their sum, closed path, period, morphing, Randomise, audio and dance,
  easing curves and recordings are computed in the browser.
- Fig. 8: hand drawing (by decision). The turning arms at a time between two of the 601 stored phases need either the nearest
  phase (Inference: visible stepping at a 30 s loop, 1800 frames against 600 steps) or cos and sin in the browser.

## 4. PRs 334 and 338

- **Fact: both conflict with `main`** in `docs/files.md`, `public/scripts/i18n/strings-de.js` and `strings-ar.js` (all generated;
  GitHub reports 334 `dirty`; 338's base is 334's branch). Resolving: take either side, then `python3 tools/i18n/build.py` and
  `python3 tools/inventory.py`. The CI job `checks` runs on the merge and should be seen green before either is merged.
- **Fact: merged locally that way, 338 works**: the test above, the registry's page probe passes on the English, German and Arabic
  pages at 390 px with no page errors, and with `/r2/` answering 404 the figure shows "could not be loaded" instead of numbers.
  `redirects.py`, `inventory.py` and `i18n/build.py --check` pass. The rebuild also updates commit stamps in about 90 translated
  pages.
- **Fact: `player.js` of 334 cannot read all stored files.** `unpack` (line 19 and 22) assumes the arrays follow one another with
  no padding and that the header has `arrays`. `wave_bench/tables.bin` pads to 8 bytes: everything after `sine` is read as
  nonsense without an error. `phasor_sums/presets.bin` has no `arrays`: it throws. Figs. 3, 4, 5 and 8 files read correctly.
  No live effect today, only Fig. 3 is wired.
- Inference, minor: `sims-wire.yml` pushes without pulling first, so a data commit landing meanwhile makes the run fail (the site
  stays unchanged). A newer run of the same `format` with another layout would be picked up by a wired page without a test.
- Inference: merging 338 makes Fig. 3 depend on R2 at view time, and adds a short wait when b changes (two files, about 0.8 MB).
- No other fault that would break the live site was found. Not run: the workflow `sims-wire.yml` itself.

## 5. Smallest change for each page to play its data

- **Fig. 4.** In `player.js`, let a file name and axis derive from a control (λ → file `kx_100 … kx_390`, index inside the file);
  then a play sheet. Set the three curve knobs to whole steps. No new Kaggle run.
- **Fig. 5.** A play sheet with the dispersion switch written into the replaced lines; u_surf and Stokes drift with dispersion off
  as products of stored ω and a; curve knobs to whole steps. No new run for this. **Decision for the owner:** keep sin and cos of
  the parcels in the browser, or add a phase table as in Fig. 4 (one new Kaggle run).
- **Fig. 6.** About 20 lines in the page: load `tables.bin`, replace `y(w, X)` by A × table lookup. Fix `unpack` to use the
  header's `offset` if the player is used. No new run.
- **Fig. 7.** Load `unit.bin`, replace the cos and sin in `sumAt` (and in the velocity loop) by the table blend; presets may use
  `presets.bin`. Needs its own reader or `unpack` handling headers without `arrays`. No new run.
- **Fig. 8.** In `decompose` and `rebuild`, for a preset read `<shape>.bin` and `<shape>_full.bin`; hand drawings keep the current
  code. **Decision for the owner:** moving arms at the nearest stored phase, or turned live from stored amplitude and phase. No
  new run.

In Figs. 6, 7 and in the choices for 5 and 8 the browser still multiplies, adds or looks up. "No physics computed in the browser"
in the strict sense is therefore not met by these changes; whether such arithmetic counts is the owner's call.

## Not verified

The live site and R2 as they are today; the Kaggle run logs; the workflow run of `sims-wire.yml`; browsers other than headless
Chromium; positions between those sampled for Figs. 4 to 8.
