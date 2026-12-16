# State: Fig. 13 visual flaws and navigation (thread "Fix visual flaws and navigation on Fig. 13", 16 Dec 2026)

Reread this first after any compaction. Branch `claude/project-thread-66seyg` (from main ececc84). Commits as Numa Koudsie only.

## Aim (Numa, via the coordinator)
1. Formula pieces and words stick out of their brackets: one helper that measures content and delimiter and makes the content fit
   (fit, resize or wrap), applied everywhere; plus a scanner that checks every formula and bracketed label and fails loudly.
2. Borders and frames look ugly while scrolling: audit every border/box/card/rule, one calm style.
3. Navigation: visible section hierarchy, grouped categories (Watch, Explore, Understand, Derivations, Computing, Data log, Downloads),
   table of contents for desktop and phone, where-am-I while scrolling. Desktop and phone equally good.
4. Data log (computations, data sets, Kaggle appendix) gets its own labelled section reachable from the menu.
5. First thing stays the eye-in-time film (Film 14) with colour scale v2. No colour changes to scientific pictures.

## Rules
Nothing removed (films, chapters, derivations, notes); old anchors keep working. de/ar rebuilt via tools/i18n/build.py. Never hand-edit
#paper: edit tools/fig13/story/, story_build.py, blocks, films.py. Keep lazy-typesetting speed (measure before/after, 390 and 1440).
Screenshots before/after at 390 and 1440 for en/de/ar, into R2, browser links. No Kaggle, no renders, no compute. Web: web-tool-ladder,
free only, never Firecrawl. Never amcheckpoint/amhandoff. Merge when built + browser-tested at both widths; then check live.

## Log
- 16 Dec 15:55 Berlin: started; read notes/fig13/menu/state.md (PR 316/317 added sticky menu with six sections and lazy formulas).
