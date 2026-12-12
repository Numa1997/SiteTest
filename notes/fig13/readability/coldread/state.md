# Cold read of the Fig. 13 story: state (thread "Read the whole Fig. 13 story cold")

Started 12 December 2026, 21:18 UTC. Step 2 of 4 (seam repair done, PR 290 / 85a69ad; after this: live page, PDF — not ours).

## Aim
Read chapters 0–21 and appendices A, B, C cold, break them, fix them in the chapter files. Notes only: nothing outside
notes/fig13/readability/ changes. No simulation, Kaggle or rendering. Six SymPy scripts must stay at 0 failures. One PR, merge it myself.

## Rules from the brief
- Fixed fact 1: Film 14 is described on the approved scale v2 (black = never parted, dark red = latest, yellow #ffe94a = earliest,
  log time), no remark about an old or reversed scale. Places: ch. 15 l.15-16, 173-175, 178-190, 254-258; ch. 16 l.369.
- Fixed fact 2: Numa approved the v4 eye film (Fig. 54.3, height = parting speed 1/t*). Nothing may call it unjudged.
- Never invent a value. Unsettled items: text says honestly what is known.
- Web: skill web-tool-ladder first, free tools only, never Firecrawl. Commits authored as Numa Koudsie, no attribution lines.
- Reply one line per milestone (each part read; fixes merged).

## Method
Six fresh blind readers, one per part, read only the chapter files (findings in scratchpad reads/P1..P6.md, copied here as
coldread/reader-P*.md when done). Then my own read and the open items of seams/report.md §5.

## Progress
- [x] Baseline: all six check scripts 0 failures (check_part4 needs scipy).
- [x] Blind reads P1–P6 done (coldread/reader-P1..P6.md). Blockers/major/minor: P1 2/6/32, P2 0/6/38, P3 0/11/22, P4 1/10/21, P5 3/12/29, P6 1/8/31.
- [x] Film 14 scale text, ch. 15/16 (scale v2, no old-scale remark).
- [x] Seam open items settled by the lead: 1 pin force (907 N mean, 4303 N max, from stored orbit24.json); 2 share tables
      (coldread/recount_shares.py, exact); 3 lobes = turns, no conflict; 6 turn angles header; 7 Film 14; 8 2swap located
      (not watched); 9 appendix C merged; 10 strobe branch theta1-dot > 0. Honestly open: 4 scale v2 script not in git;
      11 layer width Inference; 5 step size (A, P5 fixer); 12 station texts (B); 13, 14 to fixers.
- [x] Fixes from the reads: six editors done (logs coldread/fixes-P*.md); lead applied chapter 0, notation.md, ch. 5, 6, 14, 15, A cross-part items.
- [x] Lead review of the logs, cross-chapter notes; spot checks (window-map frame in code, scale formula in picture.py, §13.3 gravity-off speeds).
- [x] Scripts rerun (all 0 failures), coldread/report.md written.
- [ ] PR, merge, final reply, project memory.
