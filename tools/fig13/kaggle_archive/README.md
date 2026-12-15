# Fig. 13 Kaggle archive to R2 (14 December 2026)

Before the Fig. 13 Kaggle notebooks are reorganised (`notes/fig13/kaggle/consolidation-map.md`), everything Kaggle still holds for
each of the 33 notebooks is copied to R2. Kaggle serves only a notebook's latest version, and any new version (even a retitle)
hides the previous output, so this copy comes first.

- `request.json`: the 33 notebooks and the version each one is at.
- `act.py`: runs inside a temporary GitHub workflow on an orphan branch `film-transit-kaggle-archive-*` (the container reaches
  neither Kaggle nor R2). For each notebook it pulls the latest source and metadata (`kaggle kernels pull -m`) and the latest
  output and log (`kaggle kernels output`), hashes every file, and uploads only files whose SHA-256 no R2 index in
  `notes/fig13/runs/r2/` already lists (those keep their existing key), to `data/fig13/kaggle-archive/<slug>/v<version>/<path>`
  through `tools/sims/r2.py` (never overwrites, reads back, compares SHA-256). It stores one `manifest.json` per notebook there
  (every file, size, SHA-256, R2 key, new or already stored) and commits `transit/summary.json` back to the branch.
- `archive.yml`: the temporary workflow (copied from `tools/fig13/grid17/land.yml`), with the secrets `KAGGLE_API_TOKEN`, `R2_*`.
  It runs nothing on Kaggle and changes nothing there. A second commit holding `transit/delete-branch` deletes the branch.
