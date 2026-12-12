# Part 6 (long watches II): chat state

Thread "Rewrite the last long watches chapters" (started 12 Dec 2026, 11:10 UTC). Branch `claude/project-thread-5fsn42`.

## Aim
Write chapters 18 to 21 and appendix B of the Fig. 13 story as Markdown drafts, exactly as `../parts.md` part 6 defines them,
with `../notation.md` symbols. Notes only; the live page is not touched. One PR (only my files), merged by me.

## Rules (from the coordinator's brief and CLAUDE.md)
- Drafts only, in this folder. No rendering, no integration runs, no Kaggle, nothing on Numa's computer. SymPy checks fine.
- Web: skill web-tool-ladder first; free tools only (WebSearch, TinyFish); never Firecrawl.
- Do not change notation.md or parts.md; report faults instead. Cite other parts by anchor only; never read their drafts.
- Numbers exactly as the live page and notes state them. Run names and paths only in "Data and checks" notes.
- No further compute may be proposed (no 7200 s eye watch, no denser shape grid, no longer shape watches).
- Fact / Inference / Opinion marks. Commits as Numa Koudsie, no attribution lines. One line per finished chapter in the thread.

## Files (mine)
- `18-four-trunks.md`, `19-fractal-border.md`, `20-hour-watch.md`, `21-limits.md`, `B-equation-to-screen.md`
- `part6_checks.py` (SymPy/NumPy checks of my algebra and of the page's arithmetic), `part6_checks.out.txt`
- this file

## Sources read (free tools)
- Soskin, Mannella, Yevtushenko arXiv:0711.4827: §1 and §4, eqs. (8)-(11) read (width ~ h, or h ln(1/h) for one class).
- Shevchenko arXiv:1312.7099: §3, eq. (8) and the "slowly pulsating separatrix" paragraph read (half-width proportional to eps).
- Wikipedia "Uncertainty exponent" read (f ~ eps^gamma, D0 = N - gamma; Grebogi et al. 1983 as its reference).
- Wikipedia "Runge-Kutta methods" read (RK4 local error O(h^5), global O(h^4)).
- Hairer, Lubich, Wanner, GNI 2nd ed.: table of contents read (UNIGE open extract): §IV.4 "Projection Methods", p. 109. Text not read.
- Daza et al., Basin entropy, arXiv:1605.02342 (Sci. Rep. 6, 31416): read in full; eq. (1) alpha = D - d, eqs. (5),(6),(9).
- McDonald, Grebogi, Ott, Yorke, Physica D 17, 125 (1985): abstract read (ireap.umd.edu/node/3586).
- Shiriaev, Freidovich, Gusev, ACC 2009, St. Louis, p. 3039: abstract read (transverse linearization, moving Poincare section).

## Progress
- [x] read README, parts, notation, outline, sample, audit, derivation check; page sections 12, 13, 24, 37, 38, 50, 51, 52, 54, 55
- [x] ch 18  [x] ch 19  [x] ch 20  [x] ch 21  [x] B  [x] checks  [x] PR #285 (https://github.com/Numa1997/SiteTest/pull/285) merged

## Faults found in shared ground (report, do not edit)
1. notation.md: chi_w(E) is called a "half-width"; the page's measured width is the full chaotic width at 60 deg plus that at
   120 deg (lyap_summary.json: 600_60 width_deg 2.333 + 600_120 width_deg 2.042 = 4.375 deg). Exponent unaffected.
2. notation.md: f(d0) reuses d0, which the same sheet fixes as the twins' starting gap 1e-4. The aim error of ch 19 is a shift
   of the strike on the map grid. Work-around: f(upsilon), upsilon added as a new letter (free list).
   parts.md part 6 'Must add' repeats it: 'f(d0) ∝ d0^gamma with d0 the twins' start'. Same fault, same work-around.
