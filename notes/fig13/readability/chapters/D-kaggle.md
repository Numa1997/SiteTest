```
Appendix D · How it was computed on Kaggle · written 14 December 2026
Draws on: notes/fig13/kaggle/{inventory.md, inventory.csv, pins.md, survey.json, consolidation-map.md, state.md};
          tools/kaggle/figures/fig-13/ (the six record notebooks); tools/kaggle/pinned-code/ (the 32 pinned scripts);
          the run records read back from R2 (params.json, progress.log, timing.json); tools/fig13/kaggle_pdf/ (survey, jobs)
Provides anchors: D:jobs (Table D.1)
Notation added: none. No new numbered equations: the equations are chapters 1, 2 and 5 and Appendix A.
Open: versions of scipy, sympy, matplotlib, scikit-image and Pillow are not recorded in any log (D.8)
```

# Appendix D How it was computed on Kaggle

Chapters 5 to 20 rest on numbers that no browser could produce: millions of pendulum pairs, each followed for minutes of
pendulum time at steps of a thousandth of a second. This appendix says where those numbers were computed, with what, and
how a reader can find the code, the machine, the time and the stored result of each one. It does not repeat the physics;
the equations are in chapter 1, the twin and the gap in chapter 5, the integrator in Appendix A.

*English only for now.* The German and Arabic pages do not yet carry this appendix; it is translated after the English is
final. The same material, with every library and function the code calls, is typeset as a separate PDF
(<https://phyeinusul.com/r2/data/fig13/kaggle-pdf/2026-12-14/fig13-kaggle-computations.pdf>), with its pages as pictures that
open on a phone.

## D.1 Why Kaggle, and what it is used for

A browser can integrate one pendulum pair in real time. The window map of chapter 15 follows 8 294 400 pairs, and the
eye of chapter 20 follows 8 294 400 pairs for 114 998 steps each. That is $1.31\times10^{12}$ pendulum steps for one run
(Fact: `timing.json` of run v4), which a two-core container does not finish in a lifetime and a graphics card does in 47
minutes. Kaggle lends two Tesla T4 graphics cards for sessions of up to twelve hours, free, within a weekly quota. The rule
of the project follows from that: **Kaggle computes data, once; the page only reads it.** Pictures, films and the book are
made elsewhere, from the stored data. Nothing on a page starts a computation.

The picture: a T4 is a hall with 2 560 small calculators that all do the same arithmetic in step. A kick is one
pendulum pair, so 2 560 kicks advance at once, and the hall is refilled whenever kicks finish. That is why the
computation is arranged as one thread per kick (D.2).

## D.2 What one run does

Every run of Table D.1 is the same machine with different settings (Fact: the pinned scripts, D.7).

**The model.** Two equal uniform rods, $m = 1$ kg, $l = 1$ m, $g = 9.8$ m/s², absolute angles $\theta_1,\theta_2$, with the
Hamiltonian of chapter 1. A kick is a pair of momenta $(p_1,p_2)$ given at rest at $\theta_1=\theta_2=0$. The run integrates
Hamilton's equations of chapter 1 for the kick and for its **twin**, which differs by $10^{-4}$ rad in $\theta_1$ (chapter 5).

**The gap.** The 4-dimensional distance between the two states is not capped. The first time it exceeds 0.01, 0.1 and 1 is the
*parting time* $t^*$ for that threshold, stored with a resolution of one step. A kick whose gap never reaches the threshold
within the watch is stored as unparted.

**The integrator.** Classical fourth-order Runge–Kutta, float64, base step $h = 0.05/120$ s $= 1/2400$ s. Pictures use $2h = 1/1200$ s
(Appendix A, Table A.1). The time unit of the plots is $\sqrt{l/g} = 0.31944$ s, so 300 units are $114\,998$ steps of $2h$, or 95.83 s.

**The graphics card.** The kernel is written with `numba.cuda` and is launched per chunk of 2 000 steps. After each chunk the
kicks that have parted are removed, and when fewer than 80 % of a tile are still running the tile is compacted, so the cards
do not spend steps on finished kicks. A tile has at most $2^{21}$ kicks and never more than half a job. Two Python threads
run one card each (`select_device`). The speed with nothing stopping is $5.24\times10^{8}$ pendulum steps per second for the two
cards together (Fact: `F_E5_eye4k.json`).

**The old measure.** The first chaos map (cf1) and the ratio study (rs2, rs3) used the *mean capped gap* of the twins,
not the parting time; chapter 10 says which pictures those are.

## D.3 The 35 recorded jobs ★

Table D.1 lists every job that has a notebook of its own on Kaggle, in the order of the six record notebooks (D.6). The
wall time is the time the run itself reported, or, with a tilde, the time found in the project's audit; a blank time means
the run was not timed. "2×T4" means two Tesla T4 cards, "CPU" a processor only.

<!-- jobs-table -->
| Run | What it computed | Machine, wall time | Commit |
|---|---|---|---|
| cf1 | whole sheet 3840 × 2160, six nested zooms 1920 × 1080, the eye 3840 × 2160, watch 6.67 s and 26.67 s | 2×T4, 8,663 s | `df16bf76` |
| rs2 | ratio study: 41 maps 1280 × 720 (25 natural-unit shapes, 16 SI knobs) | 2×T4, 6,948 s | `b82516d0` |
| rs3 | ratio study: the 56 further maps of the 9 × 9 (mu, lam) grid | 2×T4, 8,886 s | `eb27b0b2` |
| A1 | t* at 0.01, 0.1, 1: sheet 3840 × 2160, six zooms, the eye; watch 100 units | 2×T4, 11,628 s | `0da7bb01` |
| A2 | t* and flip time; sheet 1920 × 1080, eye, six zooms | 2×T4, 9,876 s | `7f0d7014` |
| v3 | checks, E0 against the CPU run, A1 zoom 4 at 3840 × 2160, 300 units | 2×T4, 1,088 s | `65cd5c88` |
| v4 | THE EYE: centre (0, 0), 28.8 × 16.2 kg·m²/s, 3840 × 2160, 300 units | 2×T4, 2,897 s | `4c6c5560` |
| v5 | three nested windows on the border of the eye (widths 1, 1/8, 1/64) | 2×T4, 9,593 s | `d31ed5bb` |
| t1 | eye tail: unparted kicks of v4 with a parted kick within 8 pixels, to 3000 units | 2×T4, 2,376 s | `0aefb179` |
| t2 | border windows 3 and 2, every second unparted kick, to 3000 units | 2×T4, 5,176 s | `e0c0fcec` |
| s1 | THE LEAF: the section theta1 = 0 at E = 91.06 J, 3840 × 2160, 1000 units | 2×T4, 2,223 s | `fe597ef8` |
| f-eye1 | the eye: first half of the starts never followed past 300 units, to 3000 units | 2×T4, 9,526 s | `c1138052` |
| f-eye2 | the eye: second half of those starts | 2×T4, 9,560 s | `c1138052` |
| merge | merges v4, t1, f-eye1, f-eye2 into the full eye t* | CPU, not timed | `ee7e74aa` |
| eyetime1 | the straightened eye 1536 × 1536 to 600 J, watch 2000 s | 2×T4, 19,320 s | `e7844c6c` |
| r1 | rings 0..200 J every 0.1 J and 200.5..600 J every 0.5 J, × 2048 angles | 2×T4, 5,649 s | `17db60ba` |
| z1 | zoom 1: E 85..135 J × phi 38..58 deg, 1200 × 1920 | 2×T4, 2,320 s | `4b31e0d2` |
| z2 | zoom 2: E 101.67..111.67 J × phi 41.33..45.33 deg, 1920 × 3072 | 2×T4, 4,562 s | `b9fe83a3` |
| z3 | zoom 3: island edge E 25..36 J × phi 88.5..97.5 deg, every unparted start to 3000 units | 2×T4, 4,555 s | `c354d209` |
| z4 | zoom 4, ten times finer than z3: E 32.155..33.254 J × phi 94.35..95.25 deg | 2×T4, 5,762 s | `d89b5098` |
| w1 | right edge of the 60 degree trunk: E 100..150 J × phi 64.5..67.5 deg | 2×T4, 1,473 s | `48086452` |
| f-r200 | rings 0..200 J: the starts r1 never followed past 300 units, to 3000 units | 2×T4, 8,748 s | `c1138052` |
| lam48 | length ratio lam = 1/4..4, 48 frames, mu = 1 | 2×T4, 5,457 s | `53d7dbc8` |
| mu48 | mass ratio mu = 1/4..4, 48 frames, lam = 1 | 2×T4, 5,263 s | `53d7dbc8` |
| one | mu = lam = 1 exactly, the frame the films start from | 2×T4, 166 s | `78d28011` |
| cdiag48 | curve A: mu = lam = s, s = 1/4..4 | 2×T4, 3,484 s | `355fd6a6` |
| canti48 | curve B: mu = s, lam = 1/s | 2×T4, 3,464 s | `355fd6a6` |
| grid17 | 17 × 17 (mu, lam) grid, kick maps 480 × 270, end states saved | 2×T4, ~5,440 s | `816630b2` |
| kaggle1 | continues the eye watch from R2 checkpoint k0005040000 | CPU, ~39,600 s | `1eb90fad` |
| fill | fills the 1024 eye lattice | 1×T4, ~5 s (stopped) | `1b6fe7ac` |
| topology | Poincare section at 40 J, Lyapunov, Jacobi-metric curvature | CPU, not timed | `b76d7661` |
| control | transfer between islands at 40 J, step h = 0.05/60 s | CPU, not timed | `18328e71` |
| islands-film-data | algebra checks, Brioschi curvature, fans, Floquet multipliers | CPU, not timed | `17a97586` |
| film-combined-data | leaf mirror and islands analysis from the s1 sheet | CPU, not timed | `5e3487c1` |
| film-data-refresh | film data of the full eye (watch, strobe, wall, combined) | CPU, not timed | `8b73002b` |
<!-- /jobs-table -->

Table D.1 (anchor D:jobs). The 35 jobs behind the figures. "Commit" is the git commit that holds the run's exact code
(Appendix D, D.7). The stored results of each job are under the R2 prefix named in Data note D.3.

**The totals.** The wall times in the table add to 164 103 s on the graphics cards (45.6 hours) and 39 600 s on a processor
(the long eye watch, about 11 hours). The project's own audit of the Kaggle quota gives about 47 hours of GPU time in all;
the difference is runs that left no output or were cancelled, which have no row here (Inference: the two numbers come from
different sources and have not been reconciled run by run).

## D.4 What the eye run shows ★

The eye (run v4) is the run the chapters lean on most, so it is given in full.

- 3 840 × 2 160 kicks, a window 28.8 × 16.2 kg·m²/s centred on $(p_1, p_2) = (0, 0)$, each watched for 114 998 steps (300 units).
- Run time 2 820.1 s of computing, 2 896.7 s from start to end (3 December, 07:01:06 to 07:49:23 Berlin time). Worst case, every kick running to the end, 3 638.9 s.
- $1.3087\times10^{12}$ pendulum steps at $4.64\times10^{8}$ per second.
- Share not parted by 300 units: 0.5890. Median parting time 5.758 s.
- **Check on 1 024 kicks, GPU against processor:** identical sets of parted kicks for all three thresholds, largest difference in the step of parting 0, largest relative difference of the largest gap $8.2\times10^{-4}$. The graphics card took 6.06 s, the processor 28.6 s.

(Fact: `timing.json`, `progress.log` and `F_E5_eye4k.json` of run v4, Data note D.4.) The $8.2\times10^{-4}$ is the
floating-point difference between a card and a processor, which round the same sums in different orders; it is far smaller than the
$10^{-4}$ rad that separates the twins, and it does not move any kick across a threshold in the 1 024.

## D.5 Software and libraries

What the logs record (Fact): Python 3.13.16, numba 0.61.2, numpy 2.1.3, two Tesla T4 cards, in the Kaggle image
`gcr.io/kaggle-private-byod/python@sha256:fc720c15…` (reported by Kaggle for the latest versions of the notebooks).

What the code calls (Fact: read from the 14 pinned scripts with the `ast` module, nothing run): 178 distinct library functions
from 26 libraries. The core of the computation uses only a few:

| Library | What it does in the runs | Functions |
|---|---|---|
| numba | compiles the kernel for the card and the processor | `cuda.jit`, `cuda.grid`, `cuda.to_device`, `cuda.synchronize`, `cuda.select_device`, `njit`, `prange` |
| numpy | the arrays, storage and checks | `save`, `load`, `unpackbits`, `frombuffer`, `argsort`, `searchsorted` |
| zlib, base64, hashlib | packing and fingerprints of the stored files | `zlib.decompress`, `base64.b64decode`, `hashlib.sha256` |
| threading | one thread per card | `Thread`, `Lock` |
| scipy | the offline checks, not the maps | `integrate.solve_ivp`, `interpolate.CubicSpline`, `ndimage.label` |
| scikit-image, PIL | contours and pictures in the analysis runs | `measure.find_contours`, `Image.fromarray` |

The versions of scipy, sympy, matplotlib, scikit-image and Pillow are not recorded in any log (D.8). The complete list, library by library, is
Appendix A of the computation PDF.

## D.6 The six record notebooks

The 33 notebooks that grew during the work are reorganised into six, one per family. They are *record* notebooks: each holds
the code of its runs, a table of the runs (the same rows as Table D.1) and a setting `JOB`. With `JOB = None`, which is how they were saved, a
notebook prints its table and computes nothing. To repeat a run, set `JOB` to its name, check that the card is a T4 pair, and run it; the notebook fetches the
pinned script from the repository and runs it with the settings of the table.

| Notebook (Kaggle title) | Runs |
|---|---|
| Fig 13 · chaos map (mean twin gap) | cf1, rs2, rs3 |
| Fig 13 · parting time of the twins | A1, A2, v3, v4, v5, t1, t2, s1, f-eye1, f-eye2, merge, eyetime1 |
| Fig 13 · energy stack (the trees) | r1, z1, z2, z3, z4, w1, f-r200 |
| Fig 13 · other pendulum shapes (mu, lam) | lam48, mu48, one, cdiag48, canti48, grid17 |
| Fig 13 · the eye watched to 3900 s | kaggle1, fill |
| Fig 13 · islands at 40 J | topology, control, islands-film-data, film-combined-data, film-data-refresh |

The notebooks are private to the owner's Kaggle account. Saving them with Kaggle's "quick save" still ran each once for about
a minute on a processor; with `JOB = None` that run printed the table and nothing else (Fact: session status of 14 December 2026).

## D.7 Exact code, exact result

**Code.** Every run is pinned to the git commit that holds its script (`notes/fig13/kaggle/pins.md`). Three kinds of pin: *stamped*
(the run wrote its own commit into its `params.json`), *text match* (the settings it stored occur word for word only from one
commit on) and *line diff* (the script on Kaggle was compared line by line with the repository). A pinned copy of each script,
with its SHA-256, is in `tools/kaggle/pinned-code/`. Because the repository's main branch was squash-merged, the commits
themselves are not on main; the pinned copies are.

**Results.** Each run's output is in Cloudflare R2 under the prefix of Table D.1, once, with sizes and SHA-256 fingerprints in an
index file under `notes/fig13/runs/r2/`. Nothing is stored in git. The Kaggle interface keeps only the latest version of each
notebook's output, which is why the R2 copies are the record.

## D.8 What was not recorded

- **Versions** of scipy, sympy, matplotlib, scikit-image and Pillow: no log prints them. The versions of numba, numpy and Python are known only for runs whose
  `progress.log` names them.
- **Older notebook versions:** Kaggle serves only the latest version's source, log and output, so for earlier versions the
  pin is the commit that matches the stored settings (Inference), not a stamp.
- **A2:** its pin is the only commit of its script before its start (02:21 Berlin, 3 December), not a stamp.
- **v3:** two commits fit (65cd5c88 and b30b6ed1); they differ by an assert and one error message.
- **grid17:** the commit that adds the grid job was made 54 minutes after the run started, so the pin is an inference.
- **Runs without output:** one v5 run, z4 v9 (the same job as the z4 of Table D.1), rs1, fill1 and fill2 left no stored output. They are not in the table.

## Key result

Fig. 13 rests on 35 recorded jobs, 28 of them on two Tesla T4 cards (45.6 hours of recorded wall time; one of the 28 was stopped after 5 s), each pinned to the git commit of its code, each with its stored result in R2, and
six Kaggle notebooks that print the table of them and compute nothing until a reader sets `JOB`. The eye (run v4) is $1.31\times10^{12}$ pendulum steps in 47 minutes, and
a check on 1 024 kicks shows the card and the processor agree on every parting.

## Data and checks

**D.1** Quota and cards: `notes/fig13/gpu-audit.md`; Kaggle's weekly allowance was 30 hours at the time of the runs.

**D.2** Kernel and settings: `tools/kaggle/pinned-code/` (the 14 distinct scripts), `tools/fig13/kaggle_fractal_deep.py`
(parting time), `tools/fig13/kaggle_sweep.py` (shape sweeps), `tools/fig13/kaggle_ratio_study.py` (ratio study); constants `chunk_steps = 2000`,
`compact_below = 0.8`, step $0.05/120$ s.

**D.3** Rows of Table D.1 are read from the `JOBS` table of each record notebook in `tools/kaggle/figures/fig-13/`
(script `tools/fig13/kaggle_pdf/jobs.py`); R2 prefixes: `data/fig13/fractal-time/runs/kaggle/<run>/` for the parting-time,
energy-stack and shape runs, `data/fig13/ratios/2026-12-03/` for rs2 and rs3, `data/fig13/fractal-time/eye-live/v1/` for the long eye watch;
indexes `notes/fig13/runs/r2/*.json`.

**D.4** v4: `timing.json`, `progress.log`, `F_E5_eye4k.json` under `data/fig13/fractal-time/runs/kaggle/v4/`.

**D.5** Library survey: `notes/fig13/kaggle/survey.json` (script `tools/fig13/kaggle_pdf/survey.py`, which reads the scripts and runs none).

**D.6–D.8** `notes/fig13/kaggle/{pins.md, inventory.md, inventory.csv, state.md}`, `docs/kaggle-pipeline.md`.

## Sources used

- Kaggle, "Notebooks" and "Efficient GPU usage tips" documentation (weekly GPU quota, session limits): cited from the project's pipeline notes, not re-opened for this appendix.
- NVIDIA, Tesla T4 data sheet: 2 560 CUDA cores per card; cited from the same notes, not re-opened.
- Project code and notes, as in the Data notes above.
