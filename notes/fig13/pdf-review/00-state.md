# State: review of the Fig. 13 PDF (thread "Find every cut-off page in the PDF", 13 December 2026)

Reread this first after any compaction. Branch `claude/project-thread-rsm8v4`. Commits as Numa Koudsie only.

## Aim (coordinator brief)
Read-only review of `data/fig13/pdf/2026-12-12/fig13-story.pdf` (493 A4 pages, 29 040 648 bytes; chat copy
/mnt/project-files/pdf/fig13-story-2026-12-13.pdf). Numa rejected it: cut-off pages, too long, poor typography; wants a small book.
1. Every page looked at as an image; list each cut-off/broken page: page, what, likely cause in the build (element / CSS rule).
2. Page budget per block; where pages are wasted; estimate of the smallest book without losing story content.
3. Report in notes/fig13/pdf-review/, summary on top, own PR, merge when checks green.

## Rules
Do not change the PDF or the page. Fact/Inference/Opinion marks. Metric units. R2 only, no binaries in git. Never Numa's computer.
Web: web-tool-ladder first, never Firecrawl. No Kaggle. No red runs. Don't message the sibling "Redesign the PDF as a small book".
One-line reply at each milestone.

## Progress
- Done: all 493 pages rendered and looked at; defects in pages.csv (84 rows); report README.md (summary, defects by cause,
  page budget, size estimate, typography, method, not checked).
- Next: PR from this branch, merge when checks green, final reply to coordinator with paths.
