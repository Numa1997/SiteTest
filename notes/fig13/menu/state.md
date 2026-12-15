# State: Fig. 13 page map and menu (thread "Make Fig. 13 clear on phone and desktop", 15 Dec 2026)

Reread this first after any compaction. Branch `claude/project-thread-zg3hb4`. Commits as Numa Koudsie only (no Co-Authored-By, no Claude-Session line).

## Aim (Numa, via the coordinator)
Phone page was a mess: no clear sections, no navigation, strongest material buried. Film 14 (eye filling in, scale v2) first; a short sticky
menu (Watch, Explore, Understand, Derivations, Computing, Downloads); one plain line of purpose per section and chapter; math stays folded;
test at 390 and 1280 px; old anchors keep working; de/ar translated. No compute, no new renders, no colour changes, no Firecrawl.

## Done (15 Dec)
- Page structure, CSS and the small script: public/simulations/momentum-spirographs.html (outside #paper); hubs and chapter purposes: tools/fig13/story_build.py
  and tools/fig13/story/films.py (CH_PURPOSE). Docs: docs/simulations/fig13-momentum-spirographs.md, "The page map".
- Local checks: story_check at 390 and 1280 ALL PASS; de/ar built (tools/i18n/build.py --check: 0 not translated); screenshots in the thread.
- Translations: notes/fig13/menu/tr_menu.py.
## Speed (15 Dec, PR 317, squash 0c1cc0e)
- Cause by measurement: KaTeX set all 6 785 formulas at once, full layout of 14 000 elements, three station scripts fetched ~1 MB of images at load.
- Fix: runLazy() in public/scripts/sim.js (formulas nearest first, folds on open, window.typesetAll()), content-visibility on the article blocks,
  lazy images in fig13-families.js / fig13-straight.js, settle() re-scroll for far anchors. Numbers: docs/simulations/fig13-momentum-spirographs.md "Speed".
- Phone (390 px, CPU 4x, 1.6 Mbit/s): load 15.3 -> 7.5 s, bytes at load 1 988 -> 881 kB, longest block scrolling in 21.3 -> 1.0 s. Desktop load 1.8 -> 0.76 s.

## Live (15 Dec)
- PRs 316 (206116e) and 317 (0c1cc0e) merged; Cloudflare Workers Builds success for both.
- Live sim.js read with TinyFish (fresh query string) contains runLazy and typesetAll. TinyFish strips non-article parts of the page, so the menu itself
  was not read live; an earlier ?v=317 copy was a stale cache.
## Left
- Time to first film frame cannot be measured here (R2 not reachable locally). Possible refinements: shorter first screen on phones.
