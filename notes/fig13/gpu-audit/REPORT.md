# Kaggle GPU quota audit, week Sat 5 Dec 01:00 → Sat 12 Dec 01:00 Berlin

Written 9 December 2026. Quota read 9 Dec 14:42 Berlin: **100,809 s used of 108,000 s (28.0 h of 30 h)**; refresh 12 Dec 01:00 Berlin.
Kaggle bills a GPU session by its wall time, once, when it ends. All GPU runs here used 2 × Tesla T4.

**Bottom line.** Every second is accounted for. The runs below add up to 100,763 s; the eight quota readings the threads wrote down
agree with them window by window to within 46 s in total (a few seconds of Kaggle start-up per session). **No film render used the GPU**:
the windows leave no room for one, and every film launcher sets `enableGpu=False`.

Marks: **M** = measured (Kaggle's own run log, `time` of its last line, or a ledger row with start and end); **I** = inferred from the
quota readings; **L** = from a thread's ledger, start and end only.

## 1. Every GPU run, in time order (Berlin)

| # | Start | Notebook, version | What it computed | Thread | GPU s | GPU h | Mark | Used? |
|---|---|---|---|---|---:|---:|---|---|
| 1 | 5 Dec 02:11 | fig-13-fractal-tail v4 (lam48) | 48 length-ratio maps, 100 units | mother (fractal time) | 5,457 | 1.52 | L | used (shape slider) |
| 2 | 5 Dec 02:11 | fig-13-fractal-time v6 (mu48) | 48 mass-ratio maps, 100 units | mother | 5,263 | 1.46 | L | used (shape slider) |
| 3 | 5 Dec 05:02 | fig-13-fractal-time v7 (r1) | rings 0–600 J, the big tree | big space | 5,655 | 1.57 | M | used |
| 4 | 5 Dec 05:30 | fig-13-fractal-tail v5 (one) | one map μ = λ = 1 | mother | ~171 | 0.05 | I | **wasted: output lost** (overwritten), redone as #8 |
| 5 | 5 Dec 12:17 | fig-13-fractal-tail v6 (z1) | zoom 1 with tail | big space | 2,320 | 0.64 | L | used |
| 6 | 5 Dec 14:23 | fig-13-fractal-tail v7 (z2) | zoom 2 | big space | 4,562 | 1.27 | L | used |
| 7 | 5 Dec 16:08 | fig-13-fractal-tail v8 (z3) | zoom 3 | big space | 4,555 | 1.27 | L | used |
| 8 | 6 Dec 01:05 | fig-13-one v1 | rerun of #4 | mother | 174 | 0.05 | M | used (repeat of #4) |
| 9 | 6 Dec ~03:10 | fig-13-fractal-tail **v9** (z4) | zoom 4 | big space | ~5,772 | 1.60 | I | **wasted: duplicate of #10** |
| 10 | 6 Dec 04:13 | fig-13-fractal-tail v10 (z4) | zoom 4, same request as v9 | big space | 5,770 | 1.60 | M | used |
| 11 | 6 Dec 22:57 | fig-13-trunk-edge v1 | trunk edge 100–150 J, to 3000 units | big space (mother's ask) | 1,479 | 0.41 | M | **paid, never collected** (thread wrote "never started") |
| 12 | 7 Dec 16:09 | fig-13-full-tails-eye1 v1 | the eye to 3000 units, half 1 | films (combined film) | 9,533 | 2.65 | M | used (merge, film data) |
| 13 | 7 Dec 16:09 | fig-13-full-tails-eye2 v1 | the eye, half 2 | films | 9,566 | 2.66 | M | used |
| 14 | 7 Dec 22:06 | fig-13-curve v1 (cdiag48) | curve A, 48 maps | films (task C) | 3,491 | 0.97 | M | used (slider page) |
| 15 | 7 Dec 23:54 | fig-13-full-tails-r200 v1 | rings 0–200 J tails ("the wall") | films | 8,755 | 2.43 | M | **wasted: Numa said cancel at ~22:00; it ran anyway, never collected** |
| 16 | 8 Dec 00:45 | fig-13-curve-b v1 (canti48) | curve B, 48 maps | films (task C) | 3,472 | 0.96 | M | used (slider page, section 53) |
| 17 | 8 Dec 02:59 | fig-13-eye-in-time v1 | eye 1536², 600 J, to 2000 s | Animate the eye evolving in time | 19,326 | 5.37 | M | used (films v1, v2; v3 redrawn from other data) |
| 18 | 8 Dec 04:03 | fig-13-shape-grid v1 (grid17) | 289 shape maps | Fix the shape slider | ~5,437 | 1.51 | I + L (04:03–05:34) | used (shape station) |
| 19 | 9 Dec 11:07 | fig-13-eye-fill-1024 v1 | fill; got a T4, stopped itself | Watch the eye live beyond 2000 s | ~5 | 0.00 | L | nothing computed |
| 20 | 9 Dec ~14:4x | fig-13-eye-fill-1024 (A100 shape) | never started | same | 0 | 0 | M | — |
| | | | | | **100,763** | **27.99** | | |

## 2. Reconciliation against the quota readings

| Reading (Berlin) | Used s | Rise | Runs billed in the window | Their sum | Gap |
|---|---:|---:|---|---:|---:|
| 5 Dec 01:00 (refresh) | 0 | | | | |
| 5 Dec 05:02 | 10,738 | 10,738 | #1, #2 | 10,720 | +18 |
| 5 Dec 12:17 | 16,564 | 5,826 | #3, #4 | 5,655 + #4 | #4 = 171 (I) |
| 6 Dec 03:08 | 28,198 | 11,634 | #5, #6, #7, #8 | 11,611 | +23 |
| 6 Dec 16:38 | 39,740 | 11,542 | #10 + one unseen run | 5,770 + 5,772 | #9 (I) |
| 7 Dec ~15:05 | 41,220 | 1,480 | #11 | 1,479 | +1 |
| 7 Dec ~22:15 | 60,320 | 19,100 | #12, #13 | 19,099 | +1 |
| 8 Dec 02:59 | 76,041 | 15,721 | #14, #15, #16 | 15,718 | +3 |
| 9 Dec 14:42 | 100,809 | 24,768 | #17, #18, #19 | 19,326 + #18 + 5 | #18 = 5,437 (I; ledger says 04:03–05:34 ≈ 5,460) |

Why #9 is z4 v9 (inference): the big-space thread queued z4 twice (v9 01:19, v10 ~02:05, same request); Kaggle allows two GPU sessions,
so both were queued. The thread saw v10's output and wrote "v9 never ran", but a Kaggle notebook keeps only its latest version's
output. The unexplained rise is 5,772 s; z4 v10 took 5,770 s. A different job matching to 2 s is unlikely.

## 3. Totals

Per day (by start, Berlin): 5 Dec 27,983 s = 7.77 h · 6 Dec 13,195 s = 3.67 h · 7 Dec 31,345 s = 8.71 h · 8 Dec 28,235 s = 7.84 h · 9 Dec 5 s.

Per purpose:

| Purpose | GPU h |
|---|---:|
| The eye: full tails (eye1, eye2) and eye in time | 10.67 |
| Zooms z1–z4 (incl. duplicate v9) | 6.38 |
| Shape maps: lam48, mu48, one, curves A/B, grid17 | 6.52 |
| Rings: r1 tree, r200 wall tails | 4.00 |
| Trunk edge | 0.41 |
| Fill 1024 | 0.00 |

## 4. Waste

| Run | GPU h | Why |
|---|---:|---|
| r200 (#15) | 2.43 | Numa ordered the cancel at ~22:00; the films thread could not cancel (403) and wrote it "almost certainly never ran". It ran 23:54–02:20. Output still on Kaggle, never collected. |
| z4 v9 (#9) | 1.60 | Duplicate queued while the first was waiting. |
| trunk edge (#11) | 0.41 | Ran at 22:57 after the thread wrote "never started"; output still on Kaggle, never collected. |
| one v5 (#4) | 0.05 | Output lost, rerun. |
| **Total** | **4.49** | 16 % of the week. |

GPU on CPU-able work: only the two "one" runs (0.10 h). Every other GPU run integrated 0.5–4.4 million kicks for up to 1.15 million steps:
real GPU work. All film renders, merges, topology, control and the 7200 s watch ran on Kaggle CPU (no GPU quota).

Root cause of all three big items: **Kaggle queues a GPU run silently, and the threads read "no log yet" as "never ran"**, then either
queued it again (z4) or stopped watching it (r200, trunk edge).

## 5. Private notebooks
The two "[Private Notebook]" rows in the search list carry the placeholder date 2010-04-01 and no slug; the API does not reveal them.
What they are is unknown. The readings leave no GPU time for any run beyond the 20 rows above (§2), so whatever they are, they cost no GPU quota this week beyond what is counted.

## 6. Recovery (9 Dec 2026, after the audit)
- r200 (#15): output was still on Kaggle (it is the notebook's latest version). Stored in R2, read back: index `notes/fig13/runs/r2/kaggle-full-tails-r200.json`, 8 files, 48 MB.
- trunk edge (#11): same; index `notes/fig13/runs/r2/kaggle-trunk-edge-w1.json`, 14 files, 20 MB.
- z4 v9 (#9): truly lost. Kaggle keeps only the latest version's output, and v10 (same request, already in R2 as `kaggle-z4.json`) replaced it. Nothing of value was lost: v9 computed the same thing.
