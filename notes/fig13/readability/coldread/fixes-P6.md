# Fixes for cold read P6 (chapters 18, 19, 20, 21, B), 12 December 2026

Editor's files: 18-four-trunks.md, 19-fractal-border.md, 20-hour-watch.md, 21-limits.md, B-equation-to-screen.md,
part6_checks.py (new checks, one corrected). Chapter 0 is not mine: its items are marked open and proposed below.
No run, no integration: every new number is from stored repo data or arithmetic on it.

1. **fixed.** Problem 19.3 now asks for f ≈ 4rυ/L² (two crescents of about 2rυ each), with the 4r-against-2πr question; new check `19.pr3` (SymPy: 2(πr² − lens) = 4rυ + O(υ³)).
2. **fixed.** §18.4 "What follows for whole rings" now splits the 1.9-point gap at 600 J. 0.8 points are measured: 68 of the 278 parted window strikes are not chaotic, 1.42° (windows' parted share 3.22 %, stored counts). 1.1 points are marked Open. Candidates are the ring's 1/1200 s step and its 0.18° spacing. Fact for this chapter: 14 parted ring strikes have a non-parted window strike within 0.011°, all late; one pair differs the other way. The 0.29° drift band is now stated as the high-energy value (2400 to 19 200 J; 1.1° at 600 J), for the two layers together. Check `18.gap`.
3. **fixed.** §18.2 states the ring step (1/1200 s, no energy correction, {A:steps}) and the two-pass watch. The 600 J rerun at the same step (every strike to 958 s; energy drift at most 1.3 %; 90 against 88 parted) is cited. §18.4 states the window step (1/2400 s × √(600/E)), the watch (169 s at 19 200 J) and the energy drift (≤ 0.024 %). The window map's step is left to chapter 15 / appendix A.
4. **fixed** (open in substance). §18.3 says the soft edge was measured with the parting test only, at the ring step. Drift or late-entered chaos could both push it out; which one does was not tested. Listed in §21.6 item 10.
5. **fixed.** Log constant c → ε_c in (18.5), its text, Problem 18.3 and §21.6 item 1. Drift rate c → ḋ in §21.3. The c of {11:scaling} is kept.
6. **fixed.** "chi-square 2.4 for 4 degrees of freedom", with one sentence on what it measures.
7. **fixed.** The text had an error: the 0.71 control is *six* smooth stripes plus 0.5 % noise, not the sixty (fractal_tests.py `SYN`). Both controls are now explained by their local slopes: 60 stripes start near 1 and then drop at saturation; noise starts near 0.5 and rises. Six smooth stripes alone give 0.9 to 1 (bigstructure/state.md, 6 Dec).
8. **fixed.** §19.4 says that a box dimension does not depend on the direction of the shift. The two values therefore measure one D, and 0.07 is a measure of the error (Inference).
9. **fixed.** §18.2 rewritten: the first pass is 95.8 s, then 958 s near parted strikes; the r200 follow-up below 200 J; the quoted shares are r1's and could rise by at most 0.4 points on one ring. "Holds to the digits given" is dropped. The per-ring r200 counts are in R2, so the change at 200 J is marked Open. Above 200 J there was no follow-up (the 600 J rerun is cited).
10. **fixed.** "Six widths". The neighbour slopes (−0.88 … −0.83, each ±0.11 to 0.14; derivation.md §9.3) are given: a 0.07 drift is below any one error, so the widths can neither show it nor exclude it.
11. **fixed.** χ_w is defined as the sum of the two layers. The mirror (θ, p) → (−θ, −p) explains why 240° and 300° are not counted. Problem 18.1 now says "the 60° and 120° layers together". I did not adopt the reader's claim that the widths differ "because nothing relates them": 112 against 98 strikes are equal within counting error, so the text only says they are not mirror images.
12. **fixed.** "not the parting test used elsewhere in this chapter and in chapters 15 to 20".
13. **fixed.** The fold margin q → m_f (chapter-local; recorded in the header).
14. **fixed.** Window spacing per energy (1/48° at 600 J to 1/1536° at 19 200 J; 222 and 117 chaotic strikes at 19 200 J) and the scaled watch are stated. Check `18.cells`. The reader's cell size of 1/24° (56 and 49 cells) is wrong: it is 1/48° (112 and 98). The point of the finding stood.
15. **fixed.** 18.1, the end of §18.4 and the key result now say "to 19 200 J, as far as measured". "Never end" is marked as an Inference from (18.3) and (18.5).
16. **fixed.** Added "whether the shake here is slow in his sense has not been checked", and that treating the turning as Shevchenko's outside clock is an Inference.
17. **fixed.** The display tags now read (9.3) and (9.12), chapter 9's numbers.
18. **fixed** in all five files. Check tags were moved from the prose into the Data notes, which list each check by what it covers. Page talk was removed from the prose: "the page calls it", "the page says 6.3", "the page's 1.55", "the page names the island", and in chapter 21 "named on the page" and "the page says". Page handles ("page sec. 38", "page Figure 50.1") stay. B's page path and code names moved to Data note B.1.
19. **fixed** (extent still open). The meta-Inference is gone. The text says the island's full extent was not mapped: the windows lie across its right-hand edge (larger χ), the calm side is towards smaller χ, and 57 % of the coarse window parts within 958 s (bigstructure/state.md). The island's χ range is not in the repo, so no numbers were invented.
20. **fixed.** Problem 19.1 and register row 13 call 0.45 a rounded value between the measured 0.40 and 0.47. Header Open (3) of B is closed.
21. **fixed**, in words rather than with a weight matrix W (W is the controllability Gramian of chapter 14). The projection now says up front that the components are taken as plain SI numbers, as the code does, and that any consistent weighing lands to second order.
22. **fixed.** "Choose f so that the first-order change −f|∇H|² cancels the error H(z) − E₀, that is f = …".
23. **fixed.** "Largest relative energy error |H − E₀|/E₀ … 3.8×10⁻¹¹ at 2000 s". The runs stop above 10⁻⁸ and ran to 3900 s (engine.py, kaggle_fill.py, fill_shard.py). The key result no longer claims the value at 3900 s.
24. **fixed.** About 3 900 to 4 400 points, 0.47 to 0.53 % per further hour, in chapter 20 and §21.6 item 7. **Check corrected:** `20.extra` had encoded 3000 to 4000 points (0.40 to 0.49 %). It now encodes 1.07 and 1.22 per s × 3600 s = 3 869 to 4 403 points.
25. **fixed.** "four in five" (1818/2266 = 0.80). New check `20.top`.
26. **fixed.** "by 79 and 42 points". New check `20.diff`.
27. **fixed.** §20.4 now says that the window map and the rings used the same old step and were not re-examined, and points to chapter 18's 600 J comparison. §21.3 row updated.
28. **fixed.** The friction row now says that a slowly losing pendulum drifts down through the maps and may enter the chaotic iris.
29. **fixed.** The motor equation is in words (resistance, inductance, rate of change of current, k_t θ̇₁), so neither Λ nor I is reused. B's coil current is "the size of the current, |τ|/k_t".
30. **fixed.** "Four lines of 48 shapes (B.4)". The 9.7 % and 23.2 % belong to the length-only line with equal masses: kaggle-lam48.json says so; the reader guessed the μλ = 1 line. Leaves: "only two leaves were computed in full: 91.06 J (the stored leaf of the book, chapter 16) and 40 J".
31. **open**, not my file (00-reading-guide.md lines 20–22). Proposed fix: the reader's sentence, with 29.4 J = 2U₁ named.
32. **fixed** on chapter 18's side: "below about 5 J almost nothing parts even in 958 s; this lies inside the pupil (below 9.8 J); between about 5 and 9.8 J a few strikes part on this long watch". Chapter 0 needs no change if it keeps "pupil = below 9.8 J".
33. **open**, not my file (00:23). The reader is right: the streak is where the elbow only just reaches the fold, with strikes on both sides. Proposed: "Two streaks hold strikes whose elbow only just reaches the folded position."
34. **open**, not my file (00:123). The reader is right: (θ, p, t) → (−θ, p, −t) is the usual reversal (θ, −p, −t) followed by the mirror of B.2.4. Proposed wording as the reader gives it.
35. **open**, shared notation. In LaTeX, υ (aim error, chapter 19) and v (glow value) look alike. Renaming υ touches notation.md, chapter 0 and chapter 19, so it is the lead's call. Chapter 19 is unchanged.
36. **open**, not my file (00:151). Proposed t_w row: "6.67 s for the glow map; 31.9, 95.8, 319, 958 s = 100, 300, 1000, 3000 t₀; 3900 s for the disc map; others named where used".
37. **fixed.** Δt_frame is "the model time advanced between two frames" in B.3 and the B.5 table. Code evidence is in Data note B.1 (the fade uses Math.exp(−sec/τ), where sec is the model time advanced).
38. **fixed.** Phase 2 leaves when |L_reach − L_reach,B| < 3 kg·m²/s, with L_reach,B = 15.77 kg·m²/s (chapter 14).
39. **fixed.** "The design step" and "the phase machine". `PEND.design()`, `Run.prototype.ctrl` and the page path with its commit moved to Data note B.1.
40. **fixed.** §IV.4 is cited "for the name only". The §X.3 citation was dropped from the prose; Sources says it belongs to the symplectic-methods chapter (by its place in the table of contents) and is no longer cited.

Counts: 35 fixed, 0 rejected, 5 open (31, 33, 34, 35, 36: all chapter 0 or shared notation).

Check scripts: `python3 part6_checks.py` → **0 failures** (new: 18.gap, 18.cells, 19.pr3, 20.top, 20.diff; corrected: 20.extra). Output in part6_checks.out.txt.

For the lead editor:
1. 00-reading-guide.md: items 31 (l. 20–22), 33 (l. 23), 34 (l. 123) and 36 (l. 151) as proposed above. Item 35 (υ against v) needs a notation decision.
2. notation.md: add m_f (fold margin, ch. 18), ε_c (constant of the log law, ch. 18) and ḋ (steady rate of a linear gap, ch. 21). Change the Δt_frame row to "model time between two frames". The c row (time-scale factor) is unchanged.
3. A-computing.md Table A.1 and chapter 15: add a row for the tree-edge windows (1/2400 s × √(600/E), no projection, energy drift ≤ 0.024 %, tools/fig13/tree_edges/lyap_cpu.py l. 37). Chapter 15 should say that the window map's 41.10 → 42.13 % late partings were computed at 1/1200 s without projection and were never re-examined against a finer step (chapter 20 §20.4 now says so).
