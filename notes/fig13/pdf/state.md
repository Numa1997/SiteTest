# State: one PDF of the whole Fig. 13 page (thread "Build one PDF of the Fig. 13 story", 12-13 December 2026)

Reread this first after any compaction. Branch `claude/project-thread-i7vbdw`. Commits as Numa Koudsie only, no co-author or session lines.

## Aim (coordinator brief; Numa approved finishing without questions)
One A4 PDF of the live page https://phyeinusul.com/simulations/momentum-spirographs.html and all its subpages: cover, contents with
page numbers and links, bookmarks; KaTeX as vector text; figures with captions; each film as stills from the film itself with
times, title, running time, "what you will see" and its https link; each station as captures in several states with its live link.
Current films only: Film 14 v2, Figure 10.2 v2, eye film v4. Phone-openable (well under 100 MB). Optional variant with MP4s attached
if small enough. R2 only, under data/fig13/pdf/2026-12-12/, index JSON in notes/fig13/runs/r2/. Build script stays in the repo.

## Limits
No simulation/Kaggle/film rendering. Never Numa's computer. Web: skill web-tool-ladder first, never Firecrawl. No red Actions runs
(continue-on-error, results file). Don't message other threads. One-line reply at each milestone. Change nothing else on the site.

## Done
- Film 1 note (390.8 J from the pin vs 410.4 J from hanging still, 19.6 J): sentence in the films panel (`.films__sub`) and in
  appendix B "The films panel"; story_build.py --check passes; PR 297 merged (squash ca16c3c).
- Inventory checked against the page: 5 stations (#shapes, #butterfly, #hunt, #catch, #eye-live = Figure 20.2), 4 article videos
  (Fig 10.2 v2, Film 14 v2, Film 13 recording, Fig 20.4 v4), films panel 1-15 (1-13 live HTML films with window.renderFrame, 14-15
  MP4 via watch-wall.html), subpages butterfly-dashboard, flower-hunt, butterfly-catch (with fig13/live-catch.html), the derivation
  PDF fig13/straightening-derivation.pdf, and older film pages film.html, construction.html, catch.html linked from the dashboard.

## Build (tools/fig13/pdf/, run in a GitHub job: the container cannot reach phyeinusul.com)
capture.cjs (live-film stills, station captures, subpages printed) -> stills.py (ffmpeg stills from the R2 MP4s) -> book.cjs (main
page printed by Chromium, transformed: cover, contents, film entries, station captures; 2-3 passes until contents page numbers
are where the targets landed) -> assemble.py (append subpages + derivation PDF, bookmarks, footer page numbers, stills pre-shrunk by shrink.py; MuPDF rewrite_images removed because it broke Chromium patterns)
-> check.py (targets, figure labels, raw TeX, links, off-page text, page pictures) -> upload.py (R2 put + read back).
Workflow template land.yml on a branch film-transit-pdf-*; with transit/upload it only uploads the PDF committed by the earlier run.

## Runs (all green)
- Build 3, branch film-transit-pdf-234953, run 49042297579 (16 min): 465 pages, 30.5 MB, 65 bookmarks, 6 736 KaTeX, 0 errors,
  0 raw TeX, 1 858 internal links ok, 0 site links bad, 6 outside links unreachable from the runner. Defects seen on the pages:
  contents showed "ch-0" for chapters; appendix C sources table cut at the right; dashboard subpage page black (canvas).
  Attachment variant not made (the MP4s are 445 MB).
- Fixes committed (book.cjs: section.psec ids, table CSS, overflow report; capture.cjs: canvases photographed; check.py reports both).
- Build 4, branch film-transit-pdf-000935, run 49044096293 (started 00:09 UTC 13 Dec). 234953 cleaned by a delete-branch push.
- Runner must be ubuntu-24.04. The proxy refuses branch deletion from here: push transit/upload + transit/delete-branch instead.

- Builds 4-5 (000935, 002824) fixed cover overflow, table words, dashboard photo size; build 6 (004618, run 49047459870):
  each chapter on a new page. 493 pages, 29 040 648 bytes, SHA-256 2730b4df28a304580cebd6bbe46e8728066858eb75886c5f0a9b6c8aff393e15.
- Stored in R2 data/fig13/pdf/2026-12-12/fig13-story.pdf, read back by r2.py and through the site (live_check.py): matches.
  Served as application/octet-stream. Index notes/fig13/runs/r2/fig13-pdf.json. Copy for the chat:
  /mnt/project-files/pdf/fig13-story-2026-12-13.pdf (same SHA-256). All transit branches deleted by delete-branch pushes.

## Left
- PR with tools/fig13/pdf, notes, docs, inventory; merge; final report.
