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
- [ ] Blind reads P1–P6
- [ ] Film 14 scale text, ch. 15/16
- [ ] Open items 1–14
- [ ] Fixes from the reads
- [ ] Scripts rerun, PR, merge
