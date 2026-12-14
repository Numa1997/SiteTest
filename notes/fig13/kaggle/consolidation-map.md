# Fig. 13 on Kaggle: consolidation map (proposal, nothing changed yet)

14 December 2026. This replaces options A–C of [`plan.md`](plan.md). Numa's decision, as the coordinator passed it on:
reorganise for real, combine and improve, **never delete anything for good**, a few clean notebooks instead of many, one
runnable notebook per computation family with a setting that picks the run, and every past computation must be able to
run again from the new notebooks. Nothing on Kaggle changes until Numa says yes to this map.

## 1. Earlier organising work I found and reuse

| Found | What it settled | Reused here |
|---|---|---|
| `docs/kaggle-pipeline.md`, section "Layout on Kaggle" (rule of 14 Nov 2026) | one notebook per figure; a rerun is a new version, not a new notebook; one private dataset per figure | the notebook layout. Fig. 13 differs in one point: its data lives in R2, not a Kaggle dataset (rule of 7 Dec: R2 only, each file once) |
| `tools/kaggle/figures/build.py` and `fig-15-resonant-tunnelling/build.py` | the figure notebook is written by a build script in the repo: an intro with a **job table** (job, what it computes, machine, pinned commit, old notebooks), then a config cell `JOB = "check"` or a job name. `check` (CPU, free) verifies every stored file against its manifest by size and SHA-256 | the intro, job table and config cell; NOT the `check` job (no computation, Numa 14 Dec) |
| `tools/kaggle/pinned-code/<commit>/…` (26 commits) and `docs/method/rebuild.md` | solver files copied exactly as they were at the commit that made the data, so runs can be recomputed without git history | the same for the ten Fig. 13 run commits (none is on `main`, see `inventory.md` finding 5). This replaces the git tags I proposed in `plan.md` |
| `notes/inventory/` (14–18 Nov): `BRIEF.md`, `STATE.md`, `raw/kaggle-copies/`, `raw/kaggle-deletions.md` | before a notebook was retired, its source, log, metadata and output list were copied, and the code of **every version** was fetched | the same copy before archiving. The 14 Nov session read old versions through the raw API with its own key. The connector cannot: `get_notebook_info` with `versionLabel "9"` answers "Not found" (tried 14 Dec). So old versions' code comes from git, at the commits in the run table |
| `docs/kaggle-sims.md`, skill `phyein-usul-kaggle-pregenerate` | a notebook clones the repo at an exact commit; `kaggle kernels push` exits 0 even on a refusal; the GitHub secret `KAGGLE_API_TOKEN` exists | the new notebooks fetch code at a pinned commit; the archive copy runs as a GitHub workflow with that secret |
| Kaggle Collections (`docs/kaggle-pipeline.md` line 52) | Kaggle has folders, called Collections, but only in the web page, not in the API | archiving (section 4) |
| skills `kaggle-gpu-run`, `fig13-project-rules` | run card and yes before any launch; Kaggle for data only; R2 only | everything below |

## 2. Data safety before anything is touched

1. A GitHub workflow on a transit branch (`film-transit-kaggle-archive-*`, the usual R2 route) does this for each of the
   33 notebooks. It runs on GitHub's CPU, uses no Kaggle GPU and runs no notebook:
   - It pulls the latest version's source, session log and output with the `kaggle` tool.
   - It computes each file's SHA-256 and compares it with the R2 indexes in `notes/fig13/runs/r2/`.
   - It uploads only files R2 does not hold yet, to `data/fig13/kaggle-archive/<slug>/v<N>/`, and reads each one back.
   - It writes one `manifest.json` per notebook (every file with size, SHA-256 and either its new R2 key or the existing key
     that already holds the same bytes).
   That keeps each file once.
2. I: this is needed because archiving a notebook in place makes a new version, and Kaggle then serves only that new
   version. The last run's output and log would become unreachable.
3. F: the only known Kaggle-only data is the 25–26 Nov chaos map (`fig-13-chaos-fractal-fine-and-deep` v1, about 113 MB).
   The workflow will tell us if there is more.

## 3. The new notebooks: 33 become 6

Numa's rule (14 Dec, after the first draft): **no computation of any kind** in this task, and nothing may ever run by itself.
So each new notebook is a record that can be run, not a run. It follows `build.py` in layout:
- an intro with a job table: job, what it computed, notebook and version that made it, pinned commit, parameters, card and wall
  time, the R2 folder of its output;
- a config cell `JOB = None`; with `None` the notebook stops at once and computes nothing;
- code that, only when Numa sets a job name himself, fetches that job's script from `tools/kaggle/pinned-code/<commit>/` and
  reruns it exactly. There is no `check` job and no default run.

Saving on Kaggle without running: F: the connector's `save_notebook` has `kernelExecutionType` with the value `QuickSave`,
"save without running" (skill `kaggle-gpu-run`, schema read 11 Nov 2026), as opposed to `SaveAndRunAll`; `kaggle kernels push`
always runs, so it is not used. I: a quick save makes a version with no session and no output. Before the first push I read the
live `save_notebook` schema again; if `QuickSave` is gone or I cannot confirm that it does not run, I push nothing and the six stay
in the repository for Numa to decide.

| New notebook (slug and title) | Jobs it can rerun (run ids of `RUNS.md` / `inventory.csv`) | Script, pinned commit | Machine |
|---|---|---|---|
| `fig-13-chaos-map`: "Fig 13 · chaos map (mean twin gap)" | `cf1` sheet, zooms, eye (6.67 s / 26.67 s); `rs2`, `rs3` the 97 ratio maps | `kaggle_fractal.py` (commit to find); `kaggle_ratio_study.py` at `b82516d0`, `eb27b0b2` | 2× T4 |
| `fig-13-parting-time`: "Fig 13 · parting time of the twins" | `A1`, `A2` sheet, zooms, eye; `v3`, `v4` eye at 300 units; `t1`, `f-eye1`, `f-eye2` eye tails to 3000 units; `v5`, `t2` border windows; `s1` the leaf; `eyetime1` eye to 2000 s; `merge` (CPU) the full eye | `kaggle_ratio_study.py`, `kaggle_fractal_time.py`, `kaggle_fractal_deep.py` at `c1138052` (eye tails), `eye_time/kaggle_eyetime.py` | 2× T4; `merge` CPU |
| `fig-13-energy-stack`: "Fig 13 · energy stack (the trees)" | `r1` rings 0–600 J; `z1`–`z4` zooms; `w1` trunk edge; `r200` ring tails | `kaggle_fractal_deep.py` at `17db60ba`, `4b31e0d`, `d89b5098`, `48086452`, `c1138052` | 2× T4 |
| `fig-13-pendulum-shapes`: "Fig 13 · other pendulum shapes (μ, λ)" | `lam48`, `mu48`, `one`, `cdiag48`, `canti48`, `grid17` | `kaggle_sweep.py` at `d839e765` and the others' commits | 2× T4 |
| `fig-13-eye-long-watch`: "Fig 13 · the eye watched to 3900 s" | `kaggle1` the endless watch resumed from its R2 checkpoint; `fill` the 1024 lattice (needs a strong 64-bit card) | `eye_live/kaggle_watch.py` at `1eb90fad`, `kaggle_fill.py` at `1b6fe7ac` | CPU; `fill` A100 or H100 |
| `fig-13-islands`: "Fig 13 · islands at 40 J (sections, Lyapunov, control)" | `topology`, `control`, `islands-film-data`, `film-combined-data` (leaf mirror), `film-data-refresh` | `kaggle_topology.py`, `kaggle_control.py`, `kaggle_islands_film_data.py`, `film_data_refresh.py` | CPU |

- O: six families, because each shares one physics question and one kernel; putting the trees and the shape sweeps in one
  notebook would stack things that do not belong together. This differs from the 14 Nov "one notebook per figure" rule, by
  Numa's new instruction.
- F: `film-data-refresh` and `film-combined-data` make film data, not pictures, so they stay as jobs. `paint-sweeps` painted
  PNGs on Kaggle, which the 7 Dec rule forbids, so it gets no job.

## 4. What gets archived (nothing deleted)

All 33 old notebooks stay on Kaggle, private. Their data and records are safe in R2 first (section 2). Two ways to mark them:

| Way | Cost | Risk |
|---|---|---|
| **Collections (my pick)**: Numa makes two Collections in the web page, "Fig 13 · current" (the 6) and "Fig 13 · archive" (the 33), and drags the notebooks in. About 5 minutes of his clicks | his clicks; the API cannot do it | none: no new version, nothing hidden |
| Retitle each old one "ARCHIVE · …" through the connector | none for him | every retitle saves a new version, which hides the last run's output from the API (hence section 2 first); the slug might change |

Old notebook → new home:

| Old notebook (versions) | Goes to |
|---|---|
| `fig-13-chaos-fractal-fine-and-deep` (1), `fig-13-ratio-study-maps` (3) | `fig-13-chaos-map` |
| `fig-13-divergence-time-and-ratio-study` (1), `numakoudsie-fig-13-full-tails-eye1` (1), `numakoudsie-fig-13-full-tails-eye2` (1), `fig-13-eye-in-time` (1), `fig-13-full-tails-merge` (1) | `fig-13-parting-time` |
| `fig-13-fractal-time` (7: A2, v3–v5 → parting time; mu48 → shapes; r1 → energy stack) | split by job |
| `fig-13-fractal-tail` (10: t1, t2, s1 → parting time; lam48, one → shapes; z1–z4 → energy stack) | split by job |
| `fig-13-trunk-edge` (1), `fig-13-full-tails-r200` (1) | `fig-13-energy-stack` |
| `fig-13-one` (1), `fig-13-curve` (1), `fig-13-curve-b` (1), `fig-13-shape-grid` (1) | `fig-13-pendulum-shapes` |
| `fig-13-eye-watch-to-7200` (1), `fig-13-eye-fill-1024` (2) | `fig-13-eye-long-watch` |
| `fig-13-topology` (3), `fig-13-control` (4), `fig-13-islands-film-data` (4), `fig-13-film-combined-data` (1), `fig-13-film-data-refresh` (1) | `fig-13-islands` |
| `fig-13-paint-sweeps` (2) and the ten film-render notebooks (`fig-13-films-ruler`, `-film-combined-final`, `-film-combined`, `-films-combined`, `-films-islands`, `-film-watch`, `-films-trajectory`, `-films-dome`, `-films-ellipse`, `-films`) | archive only. Painting and films are made in our container now |

## 5. What "re-runnable" means here (no runs)

1. Build the six notebooks in the repository (`tools/kaggle/figures/fig-13-*/build.py`) and copy each run's code exactly as it was
   at its commit into `tools/kaggle/pinned-code/<commit>/`.
2. Show re-runnability by reading, not running: for every job, the pinned file is compared byte for byte with the code Kaggle
   holds for that run (as already done for `c1138052` and `48086452`), and every parameter in the job table is traced to the run's
   own log or `params.json`. Where a run's code cannot be pinned exactly (no stamped commit), the table says so.
3. Nothing is executed: not on Kaggle, not on GitHub, not here.

## 6. Order of work

1. Running now, copying only (no physics): the R2 safety copy (section 2), then a report of what was Kaggle-only.

After Numa's yes:

2. The pinned code, the six builds and the reading checks (section 5).
3. Save the six notebooks on Kaggle with `QuickSave` only, if confirmed not to run (section 3); otherwise keep them in the repo.
4. Archiving (section 4).
5. Update `RUNS.md`, `inventory.md`, `docs/kaggle-pipeline.md` and the audit corrections.
6. Then the page section, book chapter, computation PDF and translations.
