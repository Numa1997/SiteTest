# State of the thread "Document the Kaggle computations behind Fig. 13"

Read this first after any compaction. Branch `claude/project-thread-7bax82`.

## Aim (from the coordinator's brief, 14 Dec 2026, on Numa's request of 10:34 Berlin)
Document with full rigour the Kaggle computations behind Fig. 13, so that every figure, film and number can be traced to
notebook and version, equations, integrator and step, precision, grid, stopping rule, checks, card and wall time, R2 path,
and how to reproduce it. Deliverables, each shown to Numa before the next:
(a) inventory + organising plan; (b) a page section "How it was computed on Kaggle"; (c) a chapter in `tools/fig13/book/short/`;
(d) a separate LaTeX computation PDF in the book's house style, test pages first; (e) German and Arabic, after the English is live.

## Rules for this thread
- Step 1 is read only. Change nothing on Kaggle until Numa says yes to the plan. Run no notebook, spend no GPU.
- Kaggle for data only; pictures and PDFs in our container; files to R2 only, once each, never in git; never Numa's computer.
- Kaggle connector read-only; if it fails, say so in one line and stop.
- Web: load `web-tool-ladder` first; never Firecrawl without Numa's yes.
- Commits authored by Numa Koudsie only, no attribution lines (CLAUDE.md). PR body starts with the two project lines.
- Never run the active-memory checkpoint or handoff commands. Never forward Numa's messages to other threads.
- Mark Fact / Inference / Opinion with a handle; metric units; plain sentences; one line per finished milestone.

## Done
- 14 Dec: inventory read through the connector (33 notebooks, logs of 14 runs read whole). Files:
  `notes/fig13/kaggle/inventory.md`, `inventory.csv` (50 rows), `plan.md`, this file.
- Key findings: z4 v9 ran (RUNS.md wrong); eye-fill v2 did start (audit wrong); f-eye1/f-eye2/r200 code = commit c1138052;
  trunk-edge code = 48086452 (stamped e1bfebe4 does not exist); no run commit is on main; 25-26 Nov chaos-map arrays in no R2 index.

## Decision of 14 Dec (Numa via coordinator, ~10:50 Berlin)
Reorganise Kaggle for real: a few clean notebooks per computation family, a setting picks the run, every past run must be
re-runnable, NEVER delete for good. Data safety first (copy Kaggle-only outputs to R2 with read-back), show the consolidation map,
wait for his yes before changing Kaggle; no GPU without his start; propose CPU smoke tests with cost.
Map: `consolidation-map.md` (33 to 6 notebooks; reuses the 14 Nov rule, build.py, pinned-code, notes/inventory method).

- Numa via coordinator, 10:57 Berlin: ZERO computation of any kind in this task (no check job, no smoke tests, no runs anywhere). New notebooks are records with JOB = None; save on Kaggle only by QuickSave if confirmed non-executing, else keep in repo. R2 copy (bytes only) may finish.

## Live / waiting
- PR with the step 1 files: see the thread reply. Waiting for Numa's yes to the plan (option A recommended).

## Left
- Now: data-safety workflow (transit branch, copy every notebook's latest source/log/output to R2 kaggle-archive/, only new bytes).
- After yes: consolidation map sections 5-6. (Old plan items 2-5 (tags, cf1 copy to R2, RUNS.md and audit fixes, unread logs), then deliverables (b) to (e).

## Update 14 December 2026, after Numa's yes to the consolidation map (10:59 Berlin)
- Rule in force: ZERO computation (no runs, checks or smoke tests anywhere). Organise and document by reading only.
- Done: every run pinned to its commit (pins.md, from params.json and logs read back from R2 via the deleted branch
  film-transit-records-100027); 21 scripts saved once in tools/kaggle/pinned-code/ (+ manifest); six record notebooks in
  tools/kaggle/figures/fig-13/<slug>/ (build.py; JOB = None computes nothing); docs/kaggle-pipeline.md and docs/method/rebuild.md updated.
- Not pushed to Kaggle: the connector describes save_notebook as "save and run"; QuickSave exists in its enum but is not confirmed
  to skip the run. Asked Numa (decision card). Default: keep in the repository.
- Live: GitHub run 49259014814 (branch film-transit-kaggle-archive-095327) copying the 33 notebooks' latest source/log/output to R2.
  When done: read transit/summary.json, report one line, push transit/delete-branch.
- Left: Collections instructions for Numa; fix RUNS.md (z4 v9), audit (eye-fill v2), inventory (eyetime1 checks);
  computation PDF (test pages first); page section; book chapter; de/ar.
- Archive copy DONE (run 49259014814, success): 33 notebooks, 1,571 files, 507 not found in any R2 index stored new
  (996.5 MB) under data/fig13/kaggle-archive/<slug>/v<N>/ with a manifest.json each, 0 errors; branch deleted.
  Summary: notes/fig13/kaggle/archive-summary.json. cf1 arrays now in R2.

## 14 Dec 10:20 UTC: Kaggle save test
- Numa tapped "Yes, QuickSave the six". QuickSave of fig-13-islands STARTED A SESSION anyway (RUNNING, then COMPLETE about 1 min later, CPU, JOB = None).
  Cancel refused (kernelSessions.cancel denied; the connector gives no session id). Kaggle builds the slug from the title (max 50 chars):
  https://www.kaggle.com/code/numakoudsie/fig-13-islands-at-40-j (v1). The other five NOT saved; card asks Numa (cmsg_01DEuBvzeA3PAgBEYTAwLVZCGwJ4P6jy56DizyWwDoJWeH).
- Next after his yes: save five with enableGpu false; then verify R2 copies, show delete list, delete only what he confirms (relayed permission).
- Computation PDF test pages in R2: data/fig13/kaggle-pdf/test-2026-12-14/ (pdf + p-01..16.png), transit branch deleted.

- 10:22 UTC: Numa tapped yes for the five; all six saved (QuickSave, GPU off, private), each ran ~1 min on CPU and completed. Slugs in docs/kaggle-pipeline.md. Next: collections instructions to Numa; R2-verified delete list (only after his confirmation).
