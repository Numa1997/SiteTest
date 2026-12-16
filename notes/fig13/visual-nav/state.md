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
- 16 Dec (before 19:00 Berlin): audit done (before shots en/de/ar at 390 and 1440 in the scratchpad, bracket scan main en 390: 158 failures).
  Built public/scripts/bracket-fit.js + tools/fig13/bracket_scan.cjs; sim.js rows never break inside a bracket. Seven-section menu,
  contents panel #f13toc (contents() in story_build.py), Data log #data-log (datalog()), calm frames CSS (page head style).
- 16 Dec evening: de/ar for the 44 new pieces (notes/fig13/visual-nav/tr_nav.py); i18n --check 0 untranslated.
  Found + fixed live flaws: 19 "% anchor" marks shown as text (story_build ANCHOR_MARK; 18 de/ar entries re-keyed); #anat button cut
  apart on de/ar (tools/i18n/build.py: two translated attributes in one tag = one edit); film list in a 33 px column
  (.f13start .films-index li); phone toolbar labels "Neusta…" (wrap on phones). Helper: waits for KaTeX fonts before measuring,
  shrinks equations that cover their number. Scanner: Expand all via button.fold-tool (any language), fonts retry, centred crops.
  Bracket scan: 0 failures en/de/ar at 390 and 1440 (6110 formulas). story_check ALL PASS 390 + 1280. Commit 0a0cf76 pushed.
- Docs: docs/scripts/bracket-fit.md (new), docs/scripts/sim.md "Long equations", docs/simulations/fig13-momentum-spirographs.md
  section "Seven sections … (16 December 2026)". Speed script: tools/fig13/speed_check.cjs.

- 16 Dec night: glue() keeps punctuation with its inline formula; contents-panel number clear of its marker. Speed: no regression
  (tools/fig13/speed_check.cjs; numbers in the Fig. 13 docs). PR 321 squash-merged (c95a9d5); Cloudflare Workers build success.
  Live check (TinyFish fetch, en + ar): menu, #data-log, #f13toc, data-bracket-fit, bracket-fit.js served; 0 "% anchor" marks;
  Arabic energy button whole. Before/after pictures (18 pairs) in R2: data/fig13/visual-nav/2026-12-16/NN-<place>-<width>.jpg
  (upload run https://github.com/Numa1997/SiteTest/actions/runs/49880118450, read back by SHA-256).

- 16-17 Dec night (coordinator relayed Numa's yes): Arabic punctuation glue (bracket-fit.js glue() rtl, puncts(), scanner kind
  punct): 22/14 -> 0. Walk of the whole page at 390/1440 en/de/ar (scrollshots + overflow scan): fixed English phrases inside
  de/ar formulas (i18n/<lang>/math-text.json, build.py math_text, fonts/arabic.css "Noto Naskh Arabic in maths" 82 %) and long
  phrases running out of phone equation rows (sim.js eqKeepBrackets breaks \text between words). Sum in §7 split at "=" (07-lean.md,
  de/ar re-keyed). Docs: bracket-fit.md, sim.md, i18n.md, assets.md, Fig. 13 docs section "(17 December 2026)".

## Left
- Nothing for this thread.
