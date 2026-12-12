# Part 4 (chapters 12 to 14) · thread state

Thread "Rewrite the closed orbits and butterfly chapters", started 12 December 2026 by the coordinator.

- Aim: drafts `chapters/12-closed-orbits.md`, `13-butterfly.md`, `14-catch.md` per `parts.md` Part 4, symbols per `notation.md`,
  style per `sample-machine.md`. Notes only; live page untouched. No integration, no rendering; SymPy algebra checks only.
- Web: skill `web-tool-ladder`, free tools only, never Firecrawl.
- Branch `claude/project-thread-sarb0v`; one PR, notes only, merged by this thread. Commits as Numa Koudsie, no attribution lines.
- Report one line per finished chapter in the thread; final report with PR, links, fixes, sources, faults found, unjustified claims.

## Facts gathered (handles)
- Page text: `public/simulations/momentum-spirographs.html` lines 1291–1511 (sec. 15–34).
- Controller weights: same vector (1, 1, 0.05, 0.05) in distance (61) and cost (64): `public/simulations/fig13/pendulum.js:72,113,154`,
  `tools/fig13/butterfly_control.py:29,142`. Energy-memory factor 1/20 = `kI * 0.05 * zE` (`pendulum.js:239`, `butterfly_control.py:280`),
  no reason given in code: a tuning choice.
- Pin force 0.9 kN / 4.3 kN: no script handle found in `tools/fig13`; not checked here.

## Progress
- [ ] sources read  - [ ] ch. 12  - [ ] ch. 13  - [ ] ch. 14  - [ ] SymPy checks  - [ ] PR merged
