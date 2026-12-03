## Lesson of 3 December 2026 (Fig. 2 session)
- tools/sims/verify_live.py pushes the status file to main even when run by hand. Run by hand in a container without Python Playwright,
  it failed at the page step and wrote "failed" into five status files (commits a2e46456 ... 32168cb4); rerun with Playwright installed,
  all five passed and wrote live_ok. Before running it by hand: python3 -c "import playwright" (pip install playwright==<the Node
  version>, CHROMIUM=/opt/pw-browsers/chromium-1243/chrome-linux*/chrome).

## FIRST REAL RUN ON R2: PASSED (30 November 2026, recorded by the Fig. 2 session)
- Run workflow sims_smoke, GitHub run 46525621645, started 23:17 Berlin by the engine session, watched by the Fig. 2 session's monitor.
  Kaggle notebook version 19 (queued 101 s, ran 7 s), 100 041 bytes stored in R2 as sims/sims_smoke/2026-11-30-v19/, data commit
  c3411a1e, status file live_ok at 23:23 Berlin, dataset numakoudsie/phyein-usul-sims-smoke filed (no dataset_error).
- Checked independently: https://phyeinusul.com/r2/sims/sims_smoke/2026-11-30-v19/a.bin answers 200 with 100 000 bytes, SHA-256
  54b3f776...89569, equal to generations.json. So the R2 upload with read-back and the three repository secrets work.

## STATE AT 25 November 2026, 03:16 Berlin (session on branch `branch/engine-r2-n6`)
- N-6 is built by this session (no Neon): tools/sims/r2.py (upload with read-back, never overwrite, retries 2/8/30 s), run addresses
  <date>-v<version>, shards one Kaggle version each, collect mode (--collect/--shard; workflow mode collect), status file
  public/data/sims/status/<sim>.json (queued, running, saved, live_ok, failed), land.py in a reused git worktree of origin/main,
  verify_live.py for r2 runs (hash up to 100 MB, then 1 MiB ranges), registry sims_smoke ("manual", store r2), "free_disk" on the
  two release entries, workflow inputs mode collect and shard, boto3==1.40.70, R2 secrets passed to the compute step.
- Test: python3 tools/sims/test_engine_r2.py: 12 passed, 0 failed, 67.9 s (measured 03:15). py_compile of all seven files passes;
  tools/inventory.py --check passes (rules added for r2.py, sims_smoke.py, test_engine_r2.py, status/, bench/, <date>-v<N>/ runs).
- Docs: docs/kaggle-sims.md, new section "The data in Cloudflare R2" and the R2 keys.
- Not yet proven on the real line: `kaggle kernels output <notebook>/<version>` with kaggle 2.2.5, and the R2 upload with real keys.
  Next: merge to main; then Run workflow sims_smoke once the three R2 secrets exist (user's step), then build items B-L.
- The user asked (03:1x) for a new cloud session to kaggelize the next figure on the new engine; started after this merge.

## READ FIRST: hand-over of 25 November 2026
The user withdrew the Neon rule on 25 November 2026 ("fuck neon"): from now on the session working on this task WRITES THE CODE
ITSELF. The "YOU WRITE NO CODE" header of notes/sims/ENGINE-PROMPT.md no longer applies; every other rule of that prompt still does.
This session handed the work to a new cloud session, which continues from here. The next piece of work is the specification in
notes/sims/engine/neon/N-6.md (R2 store with read-back, run addresses, organised shards, collect mode, status file, sims_smoke, local
end-to-end test with 12 cases): implement it directly, test it, merge it, then continue with the rest of the prompt's build items.

# The engine "Simulations on Kaggle", rebuilt on R2: state of the work

Read this first after a compaction. Task: notes/sims/ENGINE-PROMPT.md (the user's prompt of 23-24 November 2026). Times are Berlin time.
Started 24 November 2026, 00:58, session branch `branch/zealous-shannon-dx4bmj`.

## The aim (the user's, not to be reopened)
One model file merged on main, and then, by itself: Kaggle computes (GPU only where a benchmark shows it is faster), every file is
checked by SHA-256 and stored in the R2 bucket `phyein-usul-runs`, the repository keeps only the small indexes, the site serves the
data under /r2/, the live page is checked, superseded data is removed, and every run's whole output is also filed in its figure's
private Kaggle dataset. All stored simulation data that exists today moves to R2 (item J). No page is converted from live computing.

## How this session works (the user's rules)
- **I write no code** (rule of 24 November 2026): every line of code (.py .js .mjs .html .css .yml .json .sh, notebook text) comes
  from Neon (a Gemini model the user runs) through the user, as answers to numbered requests N-<n>. I apply answers byte for byte,
  test exactly as announced, and on a failure write the next request; I never repair code myself. Prose (docs, notes, this file,
  commit and pull request texts) is mine.
- Commits: `git -c user.name="Numa Koudsie" -c user.email="numakoudsie@gmail.com"`, no co-author, no session link, no AI attribution,
  in commits and pull requests. Prose says "the user".
- Merge only by the pull request number the create call returned, with its head SHA; merge main into the branch first, keep every
  other session's lines, regenerate docs/files.md (`python3 tools/inventory.py`).
- Finished, tested work is merged and published without asking, then verified live.
- The prompt is the user's yes for every Kaggle run of this task through the engine, GPU included. Before a GPU run, read the weekly
  GPU hours left; if a run would take more than half of them, stop and ask with the numbers.
- Watch every run with a monitor (tools/sims/watch.sh once it exists), never a scheduled task or a blocking sleep loop.
- Clock times from a clock, in Berlin time; durations from measured runs with the calculation shown; measure, never estimate.
- Never delete old work before the new work is verified live. Never touch another session's branch, pull request or scheduled task.
- The user's memory files named in the prompt (/preferences.md, /areas/computational-physics.md, /areas/personal-website.md) are not
  on this machine (searched the whole file system, 24 November 00:58); the rules above come from the prompt, CLAUDE.md and the two
  skills phyein-usul-kaggle-pregenerate and kaggle-gpu-run, read at the start.

## What is live (measured 24 November 2026, 00:58)
- main at d53bb69. Engine as described in docs/kaggle-sims.md: one notebook `numakoudsie/phyein-usul-simulations` for every
  simulation, one concurrency group, data in public/data/sims/<sim>/<date>/, large files in GitHub releases served under /rel/.
- generations.json: barton 2026-11-21 v1; wave_interference2 2026-11-23 v4 (290 files); double_pendulum_smoke v5 (1 pack, release);
  double_pendulum_gpu v6 (25 packs, 7 053 765 604 bytes, release; data saved, but its live check failed on a /rel/ 404, run
  45261988429); coupled 2026-11-23 v10. double_pendulum is in the registry without data (fault 12).
- The R2 key of the Claude cloud environment "Default" works in this session: GET api.cloudflare.com/client/v4/accounts answered 200
  (24 November, 00:59). Usable for item J only.
- Fig. 15 filing (mode figure) run 45287689725: still in progress at 00:59; check its result before counting Fig. 15 as filed.
- No attached computer: this session has no browser on the user's machine, so the engine's own R2 token and the three repository
  secrets (item A) cannot be made from here yet.

## Plan, in the order of work (each code step is one or more Neon requests)
1. **Worker** (item A, serving): worker/r2.js serves `/r2/<key>` from RUNS for three key families, with byte ranges (206,
   content-range) and the immutable cache: `sims/<sim>/<date>-v<version>/<file>` (engine runs), `data/...` and
   `simulations/fig13/...` (files moved by item J keep their repository path under public/ as their key, so a page's address changes
   only by the prefix /r2/), and Fig. 15's existing `resonant-tunnelling/<date>/runs/<file>.bin`. /rel/ stays until nothing reads it.
   Test: `npx wrangler dev --local` with objects put into the local R2, curl for 200, 206 with Range, 404 outside the families, HEAD.
2. **simdata.js** (item F) and docs/scripts/simdata.md; tested in headless Chromium against a local server; no page converted.
3. **Move tool and mode move** (item J) and the per-figure moves, one figure at a time, in the order of the prompt's table, each with
   its screenshot comparison before and after, and the repository copy removed in a separate pull request.
4. **Engine on R2** (items A upload, B, C, E, G, H, I, K, L): one notebook per simulation, concurrency per simulation, reconcile,
   formats, run addresses `<date>-v<version>`, upload with read-back, status files, watch.sh, collect mode, clean-up.
5. **Bench mode** (item D) and the sims_smoke scenario tests, each recorded in docs/kaggle-sims.md.
6. Docs: docs/kaggle-sims.md rewritten, docs/usul.md, docs/files.md via tools/inventory.py, the skill text in notes/skills/.
Blocked until the user's machine is attached: the engine's own R2 token and secrets R2_ACCOUNT_ID, R2_ACCESS_KEY_ID,
R2_SECRET_ACCESS_KEY (item A); every engine upload step depends on them.

## Neon requests
| Request | What | State |
|---|---|---|
| N-1 | worker/r2.js: four /r2/ key families with byte ranges (notes/sims/engine/neon/N-1.md) | answer applied byte for byte (not committed). Local test (wrangler 4 dev --local, local R2): tests 1-4 and 6-8 pass (200 with whole file and equal SHA-256 for all four families; 206 with right content-range and bytes for bytes=1000-1999, 99000-, -500; 416 "bytes */100000" no-store; HEAD 200 length 100000 no body; POST 405; / 200 text/html; release() identical). Test 5: five of six paths 404, but /r2/data/fig12/../fig12/x/t.bin answered 200: the runtime resolves ".." before the Worker sees the URL (new URL() gives /r2/data/fig12/x/t.bin), so the request is for an allowed key. My test's expectation was impossible. Proven 25 November from the server's own log: '..', '%2e%2e' and '%2E%2E' all arrive as GET /r2/data/fig12/x/t.bin. Test 5 restated as what it is for (no dotted path reaches a key outside the families), with real objects data/other/t.bin and secret.bin in the local R2: /r2/data/fig12/../other/t.bin, its %2e%2e form, /r2/sims/x/../../secret.bin, /r2/data/fig12/../../secret.bin and /r2/data/../../wrangler.jsonc all 404. N-1 passes. Committed 5de799a; goes to main with N-2. |

| N-2 | tools/inventory.py: descriptions for notes/sims/engine/state.md and neon/N-<n>.md (whole file quoted) | Neon's answer applied 25 November (its two new lines inserted; rest of the file as before). Tests: inventory.py wrote 7155 files, --check exit 0, diff 2 insertions 0 deletions, docs/files.md lists state.md, N-1.md, N-2.md. Passes. |

Mistake of 24 November: I added those two descriptions to tools/inventory.py myself (commit 7ef34c6), misreading the user's "you
can handle this one" as leave to write code. It was a request to send Neon the whole 143 kB file. Undone (inventory.py back to its
original bytes, SHA-256 2d3c1983...) and sent as N-2. There is no exception: every line of code, inventory entries included, comes
from Neon. Until N-2 lands, `python3 tools/inventory.py --check` fails on this branch, so nothing merges to main.

Found 25 November: main already had a Neon version of N-1 (c4c47c2, 24 November 10:39 Berlin, by another session), one code line and comments different from mine. Kept main's version; the same eight tests on it: 20 checks passed, 0 failed (local wrangler dev).

## Done and live (25 November 2026)
- N-1 Worker /r2/ (four key families, byte ranges): on main (c4c47c2, kept from another session; 20 local checks passed).
- N-2 inventory lines for the notes: on main (PR 206).
- N-3/N-4/N-5 simdata.js, its test (14 passed, 0 failed), docs/scripts/simdata.md, inventory lines: merged PR 207, live at 02:50 Berlin,
  live SHA-256 of simdata.js equal to main's.
- Open: the engine's own R2 key (the user creates it in Cloudflare and puts R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY into
  GitHub; account id 369cf6416eb1dbb6f48eee530c99ebb5). Next request: the R2 upload step (download from Kaggle, check, upload, read
  back, remove from the runner's temporary disk only; Kaggle and R2 keep everything), with organised shards.

## Commits of this work
- (this file) first commit of the state.
