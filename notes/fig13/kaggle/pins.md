---
name: fig13-kaggle-pins
description: Which git commit holds the exact code of each Fig. 13 Kaggle run, and how that was established
---
# Fig. 13 Kaggle runs pinned to git commits (14 December 2026)

Method: reading only, nothing run. Each run's `params.json`, `progress.log` and result JSON were read back from R2
(transit branch `film-transit-records-100027`, deleted afterwards). A run is pinned in one of three ways:

- **stamped (Fact):** the run wrote its own commit into `params.json` (`RUN.commit`).
- **text match (Fact for the text, Inference for the commit):** the run's stored note and settings in `params.json` occur
  word for word only from that commit on, and the commit is the last one before (or within a minute of) the run's start.
  A run launched from the working copy a minute before the commit has the commit's text.
- **line diff (Fact):** the Kaggle source was compared line by line with the git file.

Times: run start from the first line of `progress.log` (Berlin, UTC+1); commit times UTC.

| Run | Notebook, version | Script | Commit | How | Note |
|---|---|---|---|---|---|
| cf1 | fig-13-chaos-fractal-fine-and-deep 1 | tools/fig13/kaggle_fractal.py | df16bf76 | text match (latest Kaggle source) | file unchanged in its physics since |
| A1 | fig-13-divergence-time-and-ratio-study 1 | tools/fig13/kaggle_ratio_study.py | 0da7bb01 | text match (latest Kaggle source); start 23:07 Berlin 2 Dec | the file then held the t* kernel |
| A2 | fig-13-fractal-time 2 | tools/fig13/kaggle_fractal_time.py | 7f0d7014 | only commit of the file before the start (02:21 Berlin 3 Dec) | |
| rs2 | fig-13-ratio-study-maps 2 | tools/fig13/kaggle_ratio_study.py | b82516d0 | first commit with the picture-based GPU check rule | the file had no PART line yet: it ran all 41 maps |
| rs3 | fig-13-ratio-study-maps 3 | tools/fig13/kaggle_ratio_study.py | eb27b0b2 | text match (latest Kaggle source, PART grid9-new) | |
| v3 | fig-13-fractal-time 3 | tools/fig13/kaggle_fractal_deep.py | 65cd5c88 (or b30b6ed1) | settings match; start 06:40:07 Berlin, 65cd5c88 at 05:40:37 UTC | the two differ by an assert and one error-path line, no physics |
| v4 | fig-13-fractal-time 4 | kaggle_fractal_deep.py | 4c6c5560 | text match | |
| v5 | fig-13-fractal-time 5 | kaggle_fractal_deep.py | d31ed5bb | text match (v5 centre 10.28625, 7.48875 first appears here, 38 s after start) | |
| t1 | fig-13-fractal-tail 1 | kaggle_fractal_deep.py | 0aefb179 | text match (t1 and `job_mask` first appear here) | |
| t2 | fig-13-fractal-tail 2 | kaggle_fractal_deep.py | e0c0fcec | text match; launcher set budget 2.6 h (file: 3.0 h) | |
| s1 | fig-13-fractal-tail 3 | kaggle_fractal_deep.py | fe597ef8 | text match | d9eae028 differs only in a comment |
| r1 | fig-13-fractal-time 7 | kaggle_fractal_deep.py | 17db60ba | stamped | |
| z1 | fig-13-fractal-tail 6 | kaggle_fractal_deep.py | 4b31e0d2 | stamped | |
| z2 | fig-13-fractal-tail 7 | kaggle_fractal_deep.py | b9fe83a3 | stamped | |
| z3 | fig-13-fractal-tail 8 | kaggle_fractal_deep.py | c354d209 | stamped | |
| z4 | fig-13-fractal-tail 10 | kaggle_fractal_deep.py | d89b5098 | stamped | v9 ran the same job (inventory finding 1) |
| w1 | fig-13-trunk-edge 1 | kaggle_fractal_deep.py | 48086452 | line diff (stamp e1bfebe4 does not exist) | |
| f-eye1, f-eye2, f-r200 | numakoudsie-fig-13-full-tails-eye1/eye2, fig-13-full-tails-r200 | kaggle_fractal_deep.py | c1138052 | line diff | start masks injected by the launcher |
| lam48, mu48 | fig-13-fractal-tail 4, fig-13-fractal-time 6 | tools/fig13/kaggle_sweep.py | 53d7dbc8 | only commit before the start (02:11 Berlin 5 Dec) | |
| one | fig-13-fractal-tail 5, fig-13-one 1 | kaggle_sweep.py | 78d28011 | commit that adds sweep 'one' | |
| cdiag48 | fig-13-curve 1 | kaggle_sweep.py | 355fd6a6 | commit that adds the curve sweeps (3 min before start) | |
| canti48 | fig-13-curve-b 1 | kaggle_sweep.py | 355fd6a6 | last change of the file before the start (00:45 Berlin 8 Dec); d839e765 named in the inventory only stores the cdiag48 index | |
| grid17 | fig-13-shape-grid 1 | kaggle_sweep.py | 816630b2 | grid job first appears here (committed 54 min after the start) | Inference |

Software on every run whose log names it (Fact, from `progress.log`): numba 0.61.2, numpy 2.1.3, python 3.13.16,
two Tesla T4 cards. Docker image of the latest versions: `gcr.io/kaggle-private-byod/python@sha256:fc720c15…` (from
`get_notebook_info`).
