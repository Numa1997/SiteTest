# player.js and wire_page.py: putting a page onto its stored data

[`public/scripts/player.js`](../../public/scripts/player.js), [`tools/sims/wire_page.py`](../../tools/sims/wire_page.py),
[`tools/sims/wire_test.cjs`](../../tools/sims/wire_test.cjs), [`.github/workflows/sims-wire.yml`](../../.github/workflows/sims-wire.yml).
Since 26 December 2026.

## What it does, in plain words

A figure's page used to compute its physics in the browser. A **play sheet**, written together with the Kaggle script, says which
stored numbers take the place of which computed ones. The workflow "Wire pages to stored data" applies the sheet to the page,
compares the page before and after in a headless browser, and keeps the change only if they agree. No session and no language model
is involved. Later Kaggle runs need nothing: `simdata.js` picks the newest good run by itself.

## The play sheet: `tools/sims/<name>.play.json`

| Key | Meaning |
|---|---|
| `sim`, `format`, `page`, `figure` | simulation name, data format, the page's file, the CSS selector of the figure |
| `controls` | each control: `key` (stored axis), `input` (element id), `symbol`, `unit`, `min`, `max`, `step` |
| `axes` | stored axes that are no control (a direction, an order): `min`, `step`, `count`; `periodic: true` wraps |
| `files` | the files of one state; `{b:2}` is the control `b` written with at least 2 digits |
| `derive` | keys worked out from a control for data split by ranges of it (Fig. 4: `lbin`, the 10 px range of λ, names the file) |
| `quantities` | each: `file` (key of `files`), `array` (name in the file's header), `index` (axes, slowest first) |
| `replace` | exact text of the page and what takes its place; each must occur exactly once. This is how calculations inside a closed function are reached without editing the page by hand |
| `blank` | what is emptied or dashed, and where the message goes, when a file is missing or altered |
| `finder` | the data finder: element it follows, CSV name, `outer` control, columns |
| `compare` | what the test reads: element ids of texts, store variables to skip, pictures, tolerances |

A column combines stored values in one of five ways (`op`): `lookup` (default); `scale` (times a control to a `power`);
`intensity` (cos²(π value / control)); `shift` (look up at an axis moved by a control times `factor`, for travelling or
phase-shifted profiles); `sum` (over every point of an axis, for several items).

The files are the ones the Kaggle script writes: 4 bytes of label, a uint32 header length, a JSON header whose `arrays` lists
`name`, `shape`, `dtype` (and optionally `scale` and `offset`, counted from the first byte after the header), then the arrays.
A header without `arrays` describes one array by its own `kind`, `shape` and `dtype` (Fig. 7).

A control with `"text": true` holds a name that goes into the file name as it is (Fig. 8's hidden `#shape`); with `"values"`
and `"click"` the wiring test chooses it by the page's own buttons, which the page had before wiring too. A file's header
numbers are read with `Sim.play.table(file, '_head')`. `compare.phase_of` names, for an angle, the amplitude below which
(1e-12) it is rounding noise and not compared.

`Sim.play.own()` is called when the reader's own input takes the place of the stored one (Fig. 8's drawing): it puts the
emptied numbers back, removes the note of a refused or slow file, and stops a file still on its way from clearing the figure.

Two tests run on every pull request for a wired figure: `tools/sims/test_<name>.cjs` compares the stored files with the
formulas, and `tools/sims/test_played.cjs <name> <folder>` runs the page as it is on a local build of the files and
compares what it picks out of them with the data panel's own Check, at the corners of the controls and 60 other positions,
so that a broken row, column or file fails (Fig. 8's own test does both). Only quantities with a Check are covered.

A replaced line calls `Sim.play.get(name, {axis: value})`, or takes a whole stored array with `Sim.play.table(file, array)` and
`Sim.play.state()` and indexes it itself (Fig. 4). `Sim.play.loose(checks, {name: tol})` lets the Data panel's check of a value
read from a blended table allow that table's stated error. A Check recomputes with the browser's own formula, not with the
table it is testing, so a wrong table shows as a mismatch (Figs. 6 and 7). A redraw function starts with `if (!Sim.play.ready(redraw)) return;`.
`groups: [Sim.play.group(ds), ` adds the run address and file names to the data panel. While the files of the chosen settings are not there (longer than 0.3 s on their way, or missing or altered), the
figure is emptied, the readouts show a dash the panel's numbers go empty and the walkthrough's "Now" column shows dashes (`Sim.play.missing()`, read by
`sim.js`), also on the first load; a refused file is not asked for again until
the page is reloaded.

## The switch and the step

`"wire": true` in the figure's entry of `tools/sims/registry.json` turns wiring on; it is off by default.
`wire_page.py <name> --data <folder>` tries it locally (`--force` ignores the switch; the tree is left wired).

The test sets 317 positions on both pages (defaults, all corners of the controls, 300 seeded random ones) and compares every
number in the page's store and the listed texts within `tolerance`; it compares the pictures and the data panel as it opens at the defaults, requires no console
errors, and checks the finder's row for the defaults. Pass: one commit with this figure's page, its German and Arabic pages, the
translation strings, the generated sheet and the status file. Fail: the files are put back and the failing case is written under
`wire` in `public/data/sims/status/<name>.json`.

**Undo:** revert that one commit **and** set `wire` to `false`, or the next run wires the page again.

## What a session still writes per figure

The Kaggle script and its play sheet. The sheet needs someone who has read the page: they name the exact lines that compute. A
page edited later may no longer match its sheet; the step then fails without touching the site.

## Limits

- The walkthrough and the lecture note quote page lines and describe browser computing; wiring does not rewrite them.
- The finder cannot yet list a quantity on a free axis (a whole curve or profile).
- If a page builds its state from a running integration (not from controls), this player does not fit.

## Which figures fit (checked on paper against their studies, 26 December 2026)

Only the studies in `notes/sims/reports/` were read, not the page code of Figs. 4 to 8.

| Figure | Fits? | Why |
|---|---|---|
| 5 circular water waves | yes, with two conditions | Fixed files over λ, A, f. The curve knobs must keep to the slider steps (the study proposed interpolating; the player only takes stored values). The dispersion switch must be written into the replaced lines, since a sheet has no notion of a mode. |
| 4 transverse and longitudinal | wired 26 December 2026 | With `derive` and `table`; the page lines compose the two tables themselves. |
| 6 wave bench | no | The reader adds and removes waves, so the controls are not a fixed list; the sine table is read at a computed argument between entries. |
| 7 phasor sums | no | A list of arms of any length, a running clock and a random button. |
| 8 draw and decompose | no | The preset is chosen by name, not by a number, and a hand-drawn curve must still be computed live; the player has no live path. |

A sheet's control may name a slider that the reader can remove (Fig. 6's wave cards). While it is absent it holds no value;
such a control must not appear in a file name.
