# Organising plan for the Fig. 13 Kaggle notebooks (proposal, nothing done yet)

14 December 2026. Goes with [`inventory.md`](inventory.md) and [`inventory.csv`](inventory.csv).
Nothing in this plan has been carried out. Items marked **Kaggle** change the account and wait for Numa's yes;
items marked **repo** change only this repository.

## What I propose

### 1. Kaggle: change no notebook (recommended)

Keep all 33 notebooks as they are: no renames, no deletions, no new versions.

- Why: a new version of a notebook replaces the only output Kaggle still serves (that is how `one` v5 and z4 v9 were lost).
  The slugs are written into `RUNS.md`, the R2 indexes, the launchers and the run outputs; a rename could break those links
  (I have not tested whether Kaggle keeps the old slug, so I treat it as a risk). The connector has no delete tool, so any
  deletion would be done by hand on kaggle.com and cannot be undone.
- The catalogue lives in the repository instead: one run id per run (the `RUNS.md` ids, plus `cf1`, `rs1`–`rs3`, `w1`,
  `f-eye1`, `f-eye2`, `r200`, `cdiag48`, `canti48`, `eyetime1`, `grid17`, `fill1`, `fill2`), each with notebook, version,
  commit, R2 folder and consumer.

### 2. repo: pin the code of every run with a git tag

`main` takes squash merges, so none of the ten commits the runs used is on `main` (inventory, finding 5). A tag keeps a
commit alive even when its branches are deleted. Tags to push (each can be deleted again):

| Tag | Commit | Runs |
|---|---|---|
| `kaggle/rs2` | `b82516d0` | ratio study v2 |
| `kaggle/rs3` | `eb27b0b2` | ratio study v3 |
| `kaggle/r1` | `17db60ba` | the tree |
| `kaggle/z1` | `4b31e0d` | zoom 1 (z2, z3 commits still to be found from their logs' R2 copies) |
| `kaggle/z4` | `d89b5098` | zoom 4 |
| `kaggle/w1` | `48086452` | trunk edge (its stamp `e1bfebe4` does not exist) |
| `kaggle/full-tails` | `c1138052` | f-eye1, f-eye2, r200 |
| `kaggle/canti48` | `d839e765` | curve B |
| `kaggle/fill` | `1b6fe7ac` | eye fill (never computed) |
| `kaggle/eye-watch` | `1eb90fad` | eye watch to 3900 s (CPU) |

### 3. R2: save the one output that exists only on Kaggle

The 25–26 Nov chaos-map arrays (`fig-13-chaos-fractal-fine-and-deep` v1, about 113 MB) are in no R2 index. Copy that
notebook's output once to `data/fig13/chaos-fractal/2026-11-26/` through the usual transit branch, read back SHA-256, write
an index `notes/fig13/runs/r2/kaggle-cf1.json`. This reads Kaggle and runs nothing.

### 4. repo: correct the run records

- `RUNS.md` row z4: "v9 never ran" becomes "v9 ran about 6 Dec 03:10 as a duplicate, billed about 5,772 s, output overwritten".
- `RUNS.md`: add the rows cf1, rs1–rs3, w1, f-eye1, f-eye2, r200, cdiag48, canti48, eyetime1, grid17, fill1, fill2.
- Audit report: eye-fill v2 did start (18:24 Berlin, T4, stopped itself).
- A note in each R2 index of the window, trunk-edge and full-tail runs: the `notebook` field inside their `params.json` is
  wrong (always `fig-13-fractal-time`); the index is right.

### 5. Read the logs still unread (step 2, read only)

`fig-13-eye-in-time` v1, `fig-13-shape-grid` v1 and the eight CPU data notebooks, so that their rows carry in-run checks and
wall times from their own logs, not second hand.

### 6. Superseded notebooks: label, do not delete

The ten film-render notebooks, `fig-13-paint-sweeps` (painting on Kaggle) and `fig-13-eye-fill-1024` (no data) are marked
"superseded" or "no data" in the catalogue. Deleting them frees nothing that limits the work (no storage quota is near) and
would lose their run records.

## Options Numa can choose between

| Option | What happens | Main cost | Main risk |
|---|---|---|---|
| **A (my pick)** | items 1–6: nothing changes on Kaggle; tags, R2 copy of cf1, record fixes | about 1 h of my work; no GPU | none on Kaggle; tags are one more thing to keep |
| B | A, plus rename the Kaggle titles to one scheme, e.g. "Fig 13 · tree · r1" | a new title per notebook | the slug might change and break the indexes and the launchers; test on one notebook first |
| C | A, plus Numa deletes the 12 superseded or empty notebooks on kaggle.com | his clicks | cannot be undone; their logs and sources are gone |

- O: I recommend A, because the documentation needs stable names and complete records, and A gives both without touching
  the only copies Kaggle holds.
- The case against A: the Kaggle list stays cluttered (33 notebooks with inconsistent names, two with a doubled
  `numakoudsie-` prefix), so anyone browsing Kaggle rather than the repository still sees the mess.

## What I take as given

- The connector stays read-only for this work and Kaggle keeps serving each notebook's latest output.
- The R2 indexes in `notes/fig13/runs/r2/` describe what is in the bucket (checked when each was written, not re-read today).
- If Kaggle ever drops old outputs, item 3 becomes urgent; if Kaggle keeps slugs on rename, option B loses its risk.
