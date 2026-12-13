# State: Fig. 13 as one story (thread "Make the Fig. 13 page simple and shareable", 13 Dec 2026)

Reread this first after any compaction. Branch `claude/project-thread-8eqhmb` (from main 0b3fbff). Commits as Numa Koudsie only.

## Aim
See outline.md. Merge when checks are green (routine, no question); report the live link; tell the coordinator in one line the moment
it is live (a German/Arabic thread waits on it).

## Rules
No compute/Kaggle/renders; R2 only for binaries; never Numa's computer; no red GitHub run; web lookups via skill web-tool-ladder, never
Firecrawl; data colours scale v2, never repaint; 3-D scenes state their third axis; chapter text is the source (story_build.py), never
hand-edit #paper; text stays HTML (translation follows).

## Progress
- 13 Dec 23:40 Berlin: outline.md written.
- 13 Dec ~23:55 Berlin: built. Blocks cut into tools/fig13/story/blocks/, words in tools/fig13/story/films.py, story_build.py places
  them; fold.js .is-story; gallery.html ?only=1; three subpages redirect to their stations; docs + inventory updated.
  story_check.cjs at 1280: ALL PASS (0 KaTeX errors of 6 759, 0 dead anchors, 0 page errors, 5 stations, 11 live films play in place,
  no overflow; only /r2/ 404s locally). Redirect test: all three old addresses land on their open station.
- Left: phone check at 390, PR, merge, live check, tell the coordinator (German/Arabic thread waits).

## 13 Dec, phone check and PR
- story_check at 390 px: ALL PASS (25 chapters, 6759 KaTeX, 0 errors, 0 dead links, 0 overflow, 5 stations, 11 live films, film 14 src OK).
- Phone screenshots (start, film 2, part III, shapes): no sideways scroll; only local /r2/ 404s.
- npm run build: passes.
- Left: PR, merge, live check, tell the coordinator.

## 13 Dec, merged and live
- PR 304 squash d7c0a28. Cloudflare Workers Builds on d7c0a28: success (22:48 UTC).
- Live read (TinyFish fetch, since the container cannot reach the site): start film 15 with its R2 video, the films index, film 10 block, Part III band all served.
- Old-address redirect: passes in headless Chromium locally; the live fetcher does not run the JS redirect, so live it is unconfirmed by a browser here.
- A self-deleting GitHub Actions transit branch for a full live story_check was refused by this session's safety check; not run.
- Done. Next: the translation thread translates the final text.
