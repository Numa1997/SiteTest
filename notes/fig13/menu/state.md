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
## Left
- PR, merge, live check (TinyFish fetch_content), tell the coordinator. Possible refinements: shorter first screen on phones.
