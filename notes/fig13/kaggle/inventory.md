# Fig. 13 on Kaggle: inventory of every notebook and run

Written 14 December 2026 by the thread "Document the Kaggle computations behind Fig. 13". Step 1 of that work: read only.
Nothing was run, saved, renamed or deleted on Kaggle. The machine-readable table is [`inventory.csv`](inventory.csv)
(one row per run, 18 columns). The proposal for tidying up is [`plan.md`](plan.md).

Marks used below: **F** fact, with the place you can check it; **I** inference, my reasoning from facts;
**O** opinion, my judgement.

## 1. How this was read, and what could not be read

- F: every call went through the Kaggle connector, read tools only (`get_notebook_info`, `get_notebook_session_status`,
  `list_notebook_session_output`, `search_notebooks`). Account `numakoudsie`.
- F: Kaggle only shows the **latest version** of a notebook: its source, its session log and its output files. Asking for an
  older version by number fails (`versionLabel "9"` answers "Kernel version with label '9' not found"). So for
  `fig-13-fractal-time` v1–v6, `fig-13-fractal-tail` v1–v9, `fig-13-ratio-study-maps` v1–v2 and `fig-13-eye-fill-1024` v1
  the record is this repository: [`notes/fig13/RUNS.md`](../RUNS.md), the 9 December quota audit
  [`notes/fig13/gpu-audit/REPORT.md`](../gpu-audit/REPORT.md), the ratio-study state file
  [`notes/fig13/ratio-study/state-prompt-b.md`](../ratio-study/state-prompt-b.md) and the R2 indexes in
  [`notes/fig13/runs/r2/`](../runs/r2/).
- F: every notebook's "last run time" reads 11 December 09:36–09:38. I: that is a bulk metadata touch, not 33 runs in two
  minutes; the logs below carry the true dates.
- The logs I read whole (latest version, 14 December): `fig-13-chaos-fractal-fine-and-deep` v1,
  `fig-13-divergence-time-and-ratio-study` v1, `fig-13-ratio-study-maps` v3, `fig-13-fractal-time` v7 (r1),
  `fig-13-fractal-tail` v10 (z4), `fig-13-one` v1, `fig-13-trunk-edge` v1, both full-tails eye notebooks, `fig-13-full-tails-r200`,
  `fig-13-curve`, `fig-13-curve-b`, `fig-13-eye-fill-1024` v2. Not yet read: `fig-13-eye-in-time`, `fig-13-shape-grid` and the
  CPU notebooks (their numbers below come from the audit and project notes).

## 2. The account at a glance

| Kind | Notebooks | Runs | Wall time |
|---|---:|---:|---:|
| GPU data runs, 25 Nov – 4 Dec (before the audit week) | 5 | 12 | 69,388 s = 19.3 h (sum of the rows in `inventory.csv`) |
| GPU data runs, 5 – 12 Dec (the audit week) | 12 | 20 | 100,763 s = 28.0 h (audit, reconciled with 8 quota readings) |
| CPU data notebooks (no GPU quota) | 8 | 8 | not all read |
| CPU film-render notebooks (superseded) | 10 | ≥ 10 | not read |

- I: about 47 GPU hours of two Tesla T4 cards in total; 4.49 h of them wasted (audit: r200 run after the cancel order,
  z4 v9 duplicate, trunk-edge not collected at first, `one` v5 output lost).
- F: every GPU data run got two **Tesla T4** cards, numba 0.61.2, numpy 2.1.3, python 3.13 (every log's first lines).
  None got a strong 64-bit card: the two attempts to get one (eye-fill v1 asked P100, v2 asked A100) were given a T4 and the
  notebook stopped itself (log of v2: `card: {"name": "Tesla T4", "cc": [7, 5], "count": 2, "strong64": false}`, "STOP").
- F: all notebooks are private.

## 3. What every GPU data run shares (to be written out in full in step 2)

- The pendulum: two equal uniform rods, m = 1 kg, l = 1 m, g = 9.8 m/s², absolute angles from the downward vertical;
  Hamilton's equations with A = 4/3, B = 1/3, C = 1/2 kg·m² (U₁ = 14.7, U₂ = 4.9 N·m). The sweeps use the general rods
  (μ = m₂/m₁, λ = l₂/l₁). F: header comment of every source, e.g. `tools/fig13/kaggle_fractal_deep.py` lines 1–40.
- The kick: start (θ₁, θ₂, p₁, p₂) = (0, 0, p₁, p₂); the twin starts with θ₁ + 1e-4 rad; the gap d is the 4-D Euclidean
  distance in (θ₁, θ₂, p₁, p₂), not capped; parting time t* = first step with d ≥ threshold (0.01, 0.1, 1), times the step.
- The integrator: classical RK4 in float64, numba-CUDA, one thread per kick, tiles split over the two cards; finished kicks are
  removed when fewer than 80 % still run. Step h = 0.05/120 s = 0.41667 ms for measurements and checks, 2h = 0.83333 ms for
  pictures. Time unit √(l/g) = 0.31944 s: 100 units = 31.94 s, 300 = 95.83 s, 3000 = 958.3 s.
- The checks inside every run, before any data: (1) the same 1,024 kicks on the GPU and on the processor, 100 units at h:
  every z4/r1/w1/eye/r200 log shows `identical_share [1.0, 1.0, 1.0]`, `max_step_diff [0, 0, 0]`; (2) a speed test of
  2 × 1,048,576 kicks for 4,000 steps: 5.24–5.27e8 pendulum steps a second with two cards; (3) for the ring jobs, the kick
  energy K(p) = E to 1.1e-15 … 1.8e-15; (4) the sweeps: 256 starts of each kind, identical. The older measure (mean capped
  gap, ratio study and the 25 Nov chaos map) passes when the colour value differs by less than half a colour step.

## 4. The runs

Grouped by what they made. Run ids are those of `RUNS.md`; new ids are marked *new*. Wall times are from the run's own log
where I read it (F), otherwise from `RUNS.md` or the audit (F, second hand).

### 4.1 The old measure (mean capped gap), superseded

| Run | Notebook v | When (Berlin) | Wall | Made | R2 |
|---|---|---|---:|---|---|
| cf1 *new* | `fig-13-chaos-fractal-fine-and-deep` v1 | 25–26 Nov | 8,663 s | sheet 3840×2160 (6.67 s watch), six zooms, eye (26.67 s) | **none found** |
| rs1 *new* | `fig-13-ratio-study-maps` v1 | 3 Dec 04:19 | 27 s | stopped at its own GPU-vs-CPU check (1.2e-8 > 1e-8) | — |
| rs2 *new* | same, v2 | 3 Dec 05:43–07:39 | 6,948 s | 41 ratio maps | `data/fig13/ratios/2026-12-03/` |
| rs3 *new* | same, v3 | 3 Dec, queued 11:36, ran 15:20–17:48 | 8,886 s | 56 more maps (9 × 9 grid) | same |

### 4.2 Parting time t*: the map, the eye, the borders, the leaf

| Run | Notebook v | When | Wall | Made | R2 index |
|---|---|---|---:|---|---|
| A1 | `fig-13-divergence-time-and-ratio-study` v1 | 2 Dec 23:07 → 02:21 | 11,628 s | t* sheet, six zooms, eye; 31.94 s | `kaggle-A1.json` |
| A2 | `fig-13-fractal-time` v2 | 3 Dec 02:22 → 05:06 | 9,876 s | t* and flip time | `kaggle-A2.json` |
| v3 | `fig-13-fractal-time` v3 | 3 Dec 06:40 → 06:58 | 1,088 s | zoom 4, 300 units | `kaggle-v3.json` |
| v4 | `fig-13-fractal-time` v4 | 3 Dec 07:01 → 07:49 | 2,897 s | **the eye**, 300 units | `kaggle-v4.json` |
| t1 | `fig-13-fractal-tail` v1 | 3 Dec 10:54 → 11:34 | 2,376 s | eye tail near the border, 3000 units | `kaggle-t1.json` |
| v5 | `fig-13-fractal-time` v5 | 3 Dec 10:00 → 12:40 | 9,593 s | three border windows | `kaggle-v5.json` |
| t2 | `fig-13-fractal-tail` v2 | 3 Dec 17:22 → 18:49 | 5,176 s | border tails | `kaggle-t2.json` |
| s1 | `fig-13-fractal-tail` v3 | 3 Dec 21:49 → 22:26 | ~2,230 s | **the leaf**, θ₁ = 0 section at 91.06 J | `kaggle-s1.json` |
| f-eye1 *new row* | `numakoudsie-fig-13-full-tails-eye1` v1 | 7 Dec 16:10 → 18:48 | 9,526 s | rest of the eye to 3000 units, half 1 | `kaggle-f-eye1.json` |
| f-eye2 *new row* | `numakoudsie-fig-13-full-tails-eye2` v1 | 7 Dec 16:10 → 18:49 | 9,560 s | half 2 | `kaggle-f-eye2.json` |
| eyetime1 *new row* | `fig-13-eye-in-time` v1 | 8 Dec 02:59 | 19,326 s (audit) | straightened eye 1536² to 600 J, 2000 s | `kaggle-eyetime1.json` |

### 4.3 The energy stack (the trees) and its zooms

| Run | Notebook v | When | Wall | Made | R2 index |
|---|---|---|---:|---|---|
| r1 | `fig-13-fractal-time` v7 | 5 Dec 05:02 → 06:37 | 5,649 s | rings 0–600 J × 2,048 angles | `kaggle-r1.json` (+ pictures, 3-D) |
| z1 | `fig-13-fractal-tail` v6 | 5 Dec 12:17 → 13:00 | 2,320 s | zoom 1 | `kaggle-z1.json` |
| z2 | `fig-13-fractal-tail` v7 | 5 Dec 14:23 → 15:40 | 4,562 s | zoom 2 | `kaggle-z2.json` |
| z3 | `fig-13-fractal-tail` v8 | 5 Dec 16:08 | 4,555 s | zoom 3, island edge | `kaggle-z3.json` |
| z4 v9 | `fig-13-fractal-tail` v9 | 6 Dec ~03:10 | ~5,772 s | duplicate, output lost | — |
| z4 | `fig-13-fractal-tail` v10 | 6 Dec 04:13 → 05:49 | 5,762 s | zoom 4 | `kaggle-z4.json` |
| w1 *new row* | `fig-13-trunk-edge` v1 | 6 Dec 22:57 → 23:22 | 1,473 s | edge of the 60° trunk, 100–150 J | `kaggle-trunk-edge-w1.json` |
| r200 *new row* | `fig-13-full-tails-r200` v1 | 7 Dec 23:54 → 02:20 | 8,748 s | ring tails 0–200 J | `kaggle-full-tails-r200.json` |

### 4.4 Shapes of the pendulum (μ, λ)

| Run | Notebook v | When | Wall | Made | R2 index |
|---|---|---|---:|---|---|
| lam48 | `fig-13-fractal-tail` v4 | 5 Dec 02:11 → 03:42 | 5,457 s | 48 length ratios | `kaggle-lam48.json` |
| mu48 | `fig-13-fractal-time` v6 | 5 Dec 02:11 → 03:39 | 5,263 s | 48 mass ratios | `kaggle-mu48.json` |
| one | `fig-13-fractal-tail` v5 | 5 Dec 05:30 | ~171 s | μ = λ = 1, output lost | — (CPU copy `one-cpu.json`) |
| one-r | `fig-13-one` v1 | 6 Dec 01:05 → 01:08 | 166 s | rerun of `one` | `kaggle-one.json` |
| cdiag48 *new row* | `fig-13-curve` v1 | 7 Dec 22:06 → 23:04 | 3,484 s | curve A, μ = λ | `kaggle-cdiag48.json` |
| canti48 *new row* | `fig-13-curve-b` v1 | 8 Dec 00:45 → 01:43 | 3,464 s | curve B, μ = 1/λ | `kaggle-canti48.json` |
| grid17 *new row* | `fig-13-shape-grid` v1 | 8 Dec 04:03 → 05:34 | ~5,437 s | 17 × 17 grid, 285 of 289 | `kaggle-grid17.json` |

### 4.5 Failed or empty, and CPU notebooks

- `fig-13-eye-fill-1024` v1 (9 Dec 11:07) and v2 (9 Dec 18:24): both given a T4, both stopped themselves in about 5 s;
  nothing computed. The fill was done on GitHub runners instead (`eye-live.md` memory, PR 261).
- CPU data notebooks: `fig-13-eye-watch-to-7200` v1 (the endless eye watch resumed to its 3900 s guard, R2
  `data/fig13/fractal-time/eye-live/v1/`), `fig-13-topology` v3, `fig-13-control` v4, `fig-13-islands-film-data` v4,
  `fig-13-film-combined-data` v1, `fig-13-full-tails-merge` v1, `fig-13-paint-sweeps` v2, `fig-13-film-data-refresh` v1.
- CPU film-render notebooks, all with the header "check and render an explainer film ... on a Kaggle CPU session
  (Numa, 5 December 2026: 'everything must run on Kaggle')": `fig-13-films-ruler` v1, `fig-13-film-combined-final` v1,
  `fig-13-film-combined` v4, `fig-13-films-combined` v2, `fig-13-films-islands` v4, `fig-13-film-watch` v3,
  `fig-13-films-trajectory` v2, `fig-13-films-dome` v2, `fig-13-films-ellipse` v3, `fig-13-films` v4.
  F: Numa's later rule (7 December) is "Kaggle is for data only"; these are superseded.

## 5. Reconciliation: where the records disagree or have holes

1. **z4 v9.** `RUNS.md` says "v9 never ran". F: the audit's quota reading of 6 Dec 16:38 rose by 11,542 s while the only
   run it knew of billed 5,770 s. I: v9 ran as a duplicate of v10 and was billed about 5,772 s; its output was overwritten.
   `RUNS.md` should say so.
2. **eye-fill v2.** The audit says the A100 attempt "never started". F: the v2 log shows it started on 9 Dec at 17:24:54 UTC
   (18:24 Berlin), was given a Tesla T4 and stopped ("nothing computed"). Cost about 5 s; the conclusion stands.
3. **Commits that are not pinned.** F: the f-eye1, f-eye2 and r200 sources stamp only "see notes/fig13/fractal-time/deep/state.md".
   F: I compared the three Kaggle sources line by line with `git show c1138052:tools/fig13/kaggle_fractal_deep.py`
   (7 Dec 15:09): all 523 lines equal except `VERSION` and the injected start mask `MASK_B64`. So their code is commit
   `c1138052`. Check: extract the source with `get_notebook_info` and run `diff`.
4. **A pinned commit that does not exist.** F: the trunk-edge source stamps commit `e1bfebe4…`; `git cat-file -t e1bfebe4`
   answers "Not a valid object name". F: the source equals `git show 48086452:tools/fig13/kaggle_fractal_deep.py` except the
   three lines the launcher sets. So w1's code is commit `48086452` (6 Dec 13:30).
5. **No run commit is on `main`.** F: `git merge-base --is-ancestor <c> origin/main` fails for all ten run commits
   (`17db60ba`, `4b31e0d`, `d89b5098`, `48086452`, `c1138052`, `d839e765`, `b82516d0`, `eb27b0b2`, `1b6fe7ac`, `1eb90fad`),
   because `main` takes squash merges. They live only on feature branches (2 to 16 branches each). I: if those branches are
   deleted, the exact code of every run is gone. Proposal in `plan.md`, item 2.
6. **Mislabelled metadata inside outputs.** F: the window, trunk-edge and full-tail jobs write
   `notebook='numakoudsie/fig-13-fractal-time'` into their `params.json` whatever notebook ran them (trunk-edge source line 323).
   The R2 index of each run names the right notebook; the JSON inside does not.
7. **The 25–26 Nov chaos-map arrays are not in R2.** F: no index in `notes/fig13/runs/r2/` names them; the docs say "The arrays
   (113 MB) are not in the repository". F: it is that notebook's latest version, so Kaggle still serves its output.
   I: this is the only copy.
8. **Dates.** F: `docs/simulations/fig13-momentum-spirographs.md` says the chaos map ran 26 November; Kaggle's metadata says
   created 25 November; the log has no dates. I: it started on the evening of 25 November and finished on the 26th.
9. **Queued runs.** F: rs3 waited 3 h 44 min in Kaggle's queue with an empty log (`state-prompt-b.md`, 3 Dec 15:02 and 17:07);
   z4 v10 waited about 3 h. This is the root cause the audit names for v9, r200 and w1.
10. **fractal-time v1.** No record of version 1 of `fig-13-fractal-time` in `RUNS.md`, the audit or the R2 indexes. Open.

## 6. What a reader can and cannot trace today

- F: for every run in sections 4.2–4.4 except eyetime1 and grid17, a reader can trace notebook, version, equations,
  integrator, step, precision, grid, watch, thresholds, the in-run GPU-vs-CPU check, the card and the wall time, and the R2 folder.
- I: what is missing for full rigour: the exact code of A1–s1 and the sweeps is named by script only (no commit stamped);
  energy drift is checked only for the ring kicks (K = E at the start) and for the eye-live CPU watch, not along each GPU run;
  convergence in the step is shown once (2h against h on a test line: t* moved by more than 0.01 s on 0.07 % of kicks, 4h on
  0.62 %). Step 2 should say this plainly rather than imply more.
