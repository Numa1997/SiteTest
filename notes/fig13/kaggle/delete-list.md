---
name: fig13-kaggle-delete-list
description: R2 check of the 33 old Fig. 13 Kaggle notebooks and the list proposed for deletion (14 Dec 2026)
---
# Old Fig. 13 Kaggle notebooks: R2 check and proposed delete list (14 December 2026)

Nothing has been deleted. The Kaggle connector has no delete tool, so Numa would delete on kaggle.com
(notebook, three dots, Delete). Deleting a notebook removes all its versions.

**How it was checked (Fact, `notes/fig13/kaggle/verify-result.json`, script `tools/fig13/kaggle_archive/verify_r2.py`, read-only, run in
a transit workflow):** every file named in the archive manifests and in the R2 run indexes was fetched through
`https://phyeinusul.com/r2/<key>`. 70 groups, 3 227 files. Files up to 60 MB were read whole and compared by SHA-256; larger ones by size.

- 3 083 files are present with the right size; the 2 897 read whole all match their SHA-256. Zero mismatches.
- 144 files answered "404". **This is not proof that they are missing.** The R2 worker (`worker/r2.js`, `isAllowedKey`) refuses any key with
  more than 8 path parts, and all 144 keys have 9 or more. (Inference from the code and the key lengths; a read with the R2 keys
  would settle it, and needs Numa's yes.)
- Of the 144: 57 are copies of code that is also in git (pages in `tools/fig13/gift/`, scripts, fonts; all 57 found in the repository
  by name), 10 are pictures `r1/pictures/3d-0-200J/*.png`, 7+ are film stills of "what a trajectory is", 70 are checkpoints and logs of the
  eye watch to 7200 s (`eye-watch-to-7200/v1/output/run/ckpt/*`); the rest are in the same groups.

## The 33 old notebooks (latest version of each; the archive keeps `data/fig13/kaggle-archive/<name>/v<n>/`)

| Notebook | v | Files | Not reachable | Verdict |
|---|---|---|---|---|
| fig-13-chaos-fractal-fine-and-deep | 1 | 23 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-ratio-study-maps | 3 | 61 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-divergence-time-and-ratio-study | 1 | 24 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-fractal-time | 7 | 26 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-fractal-tail | 10 | 16 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-one | 1 | 8 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-trunk-edge | 1 | 16 | 0 | **delete candidate**: all files present, SHA-256 match |
| numakoudsie-fig-13-full-tails-eye1 | 1 | 10 | 0 | **delete candidate**: all files present, SHA-256 match |
| numakoudsie-fig-13-full-tails-eye2 | 1 | 10 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-full-tails-r200 | 1 | 10 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-curve | 1 | 54 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-curve-b | 1 | 54 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-eye-in-time | 1 | 9 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-shape-grid | 1 | 576 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-eye-fill-1024 | 2 | 5 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-eye-watch-to-7200 | 1 | 122 | 70 | **keep until the R2 read settles it** |
| fig-13-topology | 3 | 12 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-control | 4 | 5 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-islands-film-data | 4 | 5 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-film-combined-data | 1 | 5 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-full-tails-merge | 1 | 12 | 0 | **delete candidate**: all files present, SHA-256 match |
| fig-13-paint-sweeps | 2 | 103 | 2 | delete candidate: only code copies unreachable, all in git |
| fig-13-film-data-refresh | 1 | 34 | 5 | delete candidate: only code copies unreachable, all in git |
| fig-13-films-ruler | 1 | 52 | 4 | delete candidate: only code copies unreachable, all in git |
| fig-13-film-combined-final | 1 | 71 | 7 | delete candidate: only code copies unreachable, all in git |
| fig-13-film-combined | 4 | 70 | 7 | delete candidate: only code copies unreachable, all in git |
| fig-13-films-combined | 2 | 35 | 4 | delete candidate: only code copies unreachable, all in git |
| fig-13-films-islands | 4 | 31 | 4 | delete candidate: only code copies unreachable, all in git |
| fig-13-film-watch | 3 | 25 | 4 | delete candidate: only code copies unreachable, all in git |
| fig-13-films-trajectory | 2 | 24 | 12 | **keep until the R2 read settles it** |
| fig-13-films-dome | 2 | 19 | 5 | delete candidate: only code copies unreachable, all in git |
| fig-13-films-ellipse | 3 | 17 | 5 | delete candidate: only code copies unreachable, all in git |
| fig-13-films | 4 | 27 | 5 | delete candidate: only code copies unreachable, all in git |

Counts: 20 complete, 11 with only code copies unreachable (all of them in git), 2 to keep for now:

- `fig-13-eye-watch-to-7200` v1: 70 of 122 files unreachable, among them checkpoints of the long watch.
- `fig-13-films-trajectory` v2: 12 of 24 unreachable, 7 of them film stills (the film itself is made elsewhere).

Also unreachable for the same depth reason: 10 pictures of run r1 (`index:kaggle-r1-3d`), which is not a notebook of its own.

## What the check does not cover

- Older versions of a notebook: Kaggle serves only the latest version's output, so the archive holds the latest only; earlier versions'
  results are in the R2 run indexes (`notes/fig13/runs/r2/*.json`), which the check also read (groups `index:*`).
- The six new record notebooks are not on this list. They stay.
