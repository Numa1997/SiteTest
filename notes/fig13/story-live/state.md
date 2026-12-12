# State: put the rewritten Fig. 13 story on the live page (thread "Put the rewritten story on the live page", 12 Dec 2026)

Reread this first after any compaction. Branch `claude/project-thread-flzp14`. Commits as Numa Koudsie only, no co-author or session lines.

## Aim (coordinator brief, Numa approved finishing without further questions; merge myself when checks pass)
Step 3 of 4: the chapters in notes/fig13/readability/chapters/ (00-21, A, B, C) replace the old prose of the Fig. 13 page
(public/simulations/momentum-spirographs.html, <article class="paper">). Chapter text is the source of truth; don't rewrite physics.
Lose nothing: every figure, film, station, subpage link and old anchor stays (before/after inventory must balance).
Also: Film 14 -> v2 film (watch-wall.html src 'a', part5.html video, new poster 14.webp); remove "unjudged" flags on v4 eye film
(Fig. 54.3); captions mentioning the window map frame (|p1|<=14.4, |p2|<=8.1); catch_note_body.html l.59-70 follow ch. 13.3/12.6;
list any picture still on the old colour scale (don't repaint). Every film: poster + plain link (step 4 makes a PDF).
Checks before and after merge: 0 KaTeX errors, 0 broken links/anchors, 0 failed requests, no sideways overflow at 390 px and
desktop, films answer Range requests, stations load. Converter kept as a script in the repo.

## Limits
No simulation/Kaggle/rendering (poster frame from existing film ok). No film files in git. Never Numa's computer. Web: skill
web-tool-ladder first, never Firecrawl. Don't message other threads. One-line reply at each milestone.

## Plan / decisions
- Converter: tools/fig13/story_build.py (Markdown chapters -> HTML article; anchors {N:key} -> equation numbers; figures from
  the old article placed by appendix B's register B.6; old ids kept as anchors at the chapter that took them over).
- Old article snapshot for the inventory: notes/fig13/story-live/inventory-before.json.
- Posters: a GitHub job on a film-transit-* branch reads the R2 films over the public URL and cuts frames (container can't reach R2).

## Progress
- (nothing merged yet)
