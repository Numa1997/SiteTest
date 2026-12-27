# Fig. 15, Resonant Tunnelling: independent audit, 27 December 2026

Audited: `main` at 98abb6e. Report only; no page, script or data file was changed.

## Verdict
The stored numbers are sound and the page plays only stored data. The faults are in what the page says about them and in how
it behaves when a file is bad.

## What was checked
| Check | Result |
|---|---|
| All 3,697 run files the page plays (Kaggle dataset copy): size, SHA-256 | all match the index |
| Each file: header spec against index, payload length, region curves, `T_far`, border frame | no mismatch |
| 918 rebuilt and 1,582 recomputed files: `T_ref` in header, parent SHA-256 | all match |
| 915 kept files: identical to generation 2026-11-14 and inside the gate | yes |
| Lifetime fit (3,358 runs) and diode current (40 voltages), recomputed from the index and curves | identical |
| All 1,088 wall `T_ref` against an independent transfer-matrix average | largest difference 0.0014 (gate 0.005) |
| 8 wall runs recomputed with an independent 1D split-step | rebuilt: frames differ by 1.1 to 1.4 % of peak (the 8-bit storage step), profile under 0.0014. Kept: frames 3.5 to 4.5 %, profile up to 0.041 |
| Disc and shell runs recomputed with a different radial method (Crank-Nicolson, not the Hankel transform) | see the last table |
| Every structure and energy reachable through the controls | all 99 structures, all runs |
| Browser: 245 random control settings, 226 distinct runs; selection, SHA-256, readouts, read-values pixel check | no mismatch, no page error |
| Requests made by the page | index files and stored runs only; no solver runs in the browser |
| 390 px width | no horizontal overflow |

The live site and R2 could not be reached from the audit session. R2 was checked on 26 December by
`public/data/sims/verify_stored/2026-12-26-v36/report.json`; the browser tests here served the repository and the Kaggle copy.

## Findings, most important first

1. **The exact reference line of Fig. 15d is wrong at high energy.** `file_rt3d2.py` (about line 140) builds wave numbers only
   up to `sqrt(2*3.2)`, which cuts off the upper side of the packet's spread near the top of the plot. 38 of 610 wall points
   differ from the line by more than 0.005, the worst by 0.034 (2 walls, s = 3.5, E = 2.6: line 0.403, correct 0.437; the
   stored run gives 0.4373). The caption says the points should sit on the line. The runs are right and the line is wrong.
2. **A file that fails its SHA-256 check is played anyway.** The only sign is one sentence in the source box and `sha_ok`
   false in the data panel. Tested with altered numbers in a valid file: the page drew noise with the index's `T` beside it.
3. **After a failed load the old run stays under the new settings.** The slider reads E = 0.800 while picture, charts and
   readouts are still E = 0.750; only a small line over the picture says "could not load". The same mix shows while a slow
   file is loading. If `generations.json`, the index or the exact file is missing, the page shows "loading…" for ever.
4. **ψ values in the data panel are not ψ.** The header stores each frame's peak relative to the first frame (`peak0` holds
   the absolute value, about 0.048). The page ignores `peak0`, so "Re ψ", "Im ψ", "|ψ|²" under Read values are about 21
   times (and 427 times) the wave function, and "the run's largest |ψ|" reads 1.41. The picture is unaffected.
5. **For the 918 rebuilt walls the "exact 1D twin" is a copy of the run.** The two profiles are identical byte for byte, yet
   the caption says "walls separate: the two must agree", which presents it as a check.
6. **Stale text.** The lede says every frame is a full 3D solution; 918 files are exact wall formulas and 1,864 are (x, ρ)
   runs. The catalog entry says 115 runs, two barriers, a 192 × 128 × 128 grid. The panel's "about" text still describes glass
   barriers; the `gain` row says "start peak" while the panel beside the figure says the run's largest. The doc
   (`docs/simulations/fig15-resonant-tunnelling.md`) lists only the 115-run data, radii 2, 4, 6, and `T_far` in Fig. 15d
   (the page draws `T_ref`). The worker's comment on the peaks is wrong (finding 4).
7. **Kept and new runs have different absorbing borders.** The kept 3D runs absorb beyond |x| = 38.4; the recomputed ones
   beyond 76.8 and the rebuilt walls not at all. Fig. 15b shades |x| > 38.4 as border for all of them, and "Taken by the
   border" means something else from one run to the next (at E = 2.5, same barriers and time, about 0.06 left in the box for a
   kept run against about 0.40 recomputed).
8. **Kept runs match the reference in `T`, less so frame by frame.** The gate tests `T` only. Frames of the two kept disc runs
   tried differ from the recomputation by 8 to 10 % of peak; part of this may be the different borders (finding 7).
9. **No test of this page in CI.**
10. Small: the data panel's round label read "0 frames to t = —" after the run had loaded; the energy label wraps into a
    narrow column at 1600 px with the panel open.

## Disc and shell reruns

`axi_indep.py`: own potential and absorbers, radial step 0.1, x step 0.125, rho out to 70. "Frames" is the largest difference
of ψ on the stored plane, "profile" of p(x, t), both over every 20th frame; percentages are of the run's peak.

| Run | Status | Frames | Profile | T: rerun / stored `T_ref` |
|---|---|---|---|---|
| 1 disc R 4, E 2.4 | recomputed | 1.7 % | 0.3 % | 0.807 / 0.805 |
| 2 discs R 4, E 2.5 | recomputed | 1.7 % | 0.3 % | 0.819 / 0.817 |
| 2 discs R 6, voltage 1, E 1.25 | recomputed | 1.2 % | 0.1 % | 0.358 / 0.356 |
| 2 discs R 2, E 2.5 | kept | 9.7 % | 44 % | 0.950 / 0.949 |
| 2 discs R 6, V0 3, E 2.5 | kept | 8.2 % | 15 % | 0.354 / 0.353 |
| 1 disc R 12, E 0.95 | kept | 3.9 % | 11 % | 0.208 / 0.207 |
| 1 shell R 3, E 2.6 | recomputed | 1.9 % | 1.6 % | not compared |
| 2 shells R 3, E 2.4 | recomputed | 4.7 % | 3.1 % | not compared |

The large profile differences of the kept runs include their nearer absorbing border (finding 7). The two-shell rerun has a
smaller radial range than the stored run (70 against 160), which may account for part of its difference. A full 3D run
(`rt3d2.py`) was not repeated.
