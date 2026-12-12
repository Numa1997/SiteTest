# State: check every visual on the Fig. 13 page (thread "Check every visual on the Fig. 13 page", 12 Dec 2026)

Reread this first after any compaction. Branch `claude/project-thread-jm6e2d`, based on main d2c6625. Commits as Numa Koudsie only.

## Aim (coordinator brief; Numa approved finishing without questions, merge myself when checks pass)
Check every figure, film, station and image of public/simulations/momentum-spirographs.html (27 figures, 4 films, 5 stations,
20 images) by looking at the picture itself: caption says axes+units, colours, markers, energy, what to notice; caption matches
picture; symbols match notation.md; 3-D rule (third axis, units, up, colour vs height) and 2-D plot beside evolution; colour
scale v2 (black never, dark red latest, yellow #ffe94a earliest) checked by code AND pixels; introduced and cited by number;
films have "what you will see" + running time; stations say what controls do; readable at 390 px and on paper.
Fix captions in notes/fig13/readability/chapters/*.md and rebuild with tools/fig13/story_build.py (never hand-edit #paper).
Repaint only parting-time pictures on the old scale, from stored data, like Film 14 (PR 291). Figure 10.2 (curve B film,
canti48-kick-smooth.mp4) is suspected old scale. No new simulation/Kaggle. Files in repo/R2 only, no films in git, never Numa's
computer, web via web-tool-ladder, never Firecrawl. One-line reply at each milestone.

## Progress
- (start) branch made, inventory read from notes/fig13/story-live/inventory-after.json.
- Figure 10.2 verdict: old 5 Dec scale (reversed). Repainted on v2 (tools/fig13/curveb_v2/), stored R2 runs/sweeps-films-canti48-v2/
  (run 49035618572, SHA read back), index notes/fig13/runs/r2/sweeps-films-canti48-v2.json; old film kept.
- Live screenshots of stations (run 49034762528); Figure 20.3 checked against eye_t_full.npy (run 49036068383, which also deleted
  the three earlier transit branches). All runs green.
- Captions, labels, station texts fixed; report: notes/fig13/visuals-check/report.md. story_build --check, story_inventory
  --compare (0 missing, swap registered) and story_check.cjs at 390 and 1280 px pass.
- DONE: PR 295 merged (squash cb4bda5). Live check (run 49037867051): page deployed, v2 film served (HTTP 200, 83 491 737 B),
  story_check content all as expected; its FAIL came only from requests aborted when the page closed (Cloudflare RUM beacon,
  shape-grid previews still loading): notes, not defects. 27 figures, no sideways overflow at 390 or 1280 px. All transit branches
  deleted (run 49039326997). Every GitHub run of this thread ended green.
