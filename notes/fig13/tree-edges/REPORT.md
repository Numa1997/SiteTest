# Fig. 13: the edges of the Christmas tree — report (7 December 2026)

Session "Fig. 13: the edges of the Christmas tree", branch `fig13-fractal-time`. Brief: `notes/fig13/handoff/2026-12-07-tree-edges-prompt.md`.
Everything ran on the session's 4 CPU cores (Numa: "this is a test, no GPU"). No Kaggle time spent. Nothing on `main` or the site.

![four panels](tree-edges.png)

## The answer in five lines
1. **The black is not bounded and does not stop growing.** Stable (regular) motion takes over as the kick energy rises; up to 19 200 J
   there is no floor. The old "3.6 % floor" fit of r1 is rejected.
2. **The chaos lives only on four thin trunks**, at exactly 60, 120, 240 and 300 degrees of the kick angle, at every energy measured.
   This is the knife-edge of the gravity-free double rod: inside 60 degrees the stick spins straight as one body, beyond it the elbow
   whips through the fold (derivation, sections 3-5; computer algebra, 16 steps, all pass).
3. **The trunks never end; they thin.** Chaotic width = const x E^(-0.866 +- 0.021), measured with the Lyapunov exponent on 9216
   starts from 600 to 19 200 J (chi2 2.4 for 4 dof). Chaotic share of a ring: 2.43 % at 600 J, 0.37 % at 4800 J, 0.12 % at 19 200 J.
4. **Pure 1/E (the first-order theory) is excluded at 6.4 sigma.** Per doubling of the energy the chaotic layer keeps 0.55 of its width,
   not 0.50. Probable cause (not tested): a logarithmic correction near the separatrix; the chaos itself also slows, E^(-0.135) per turn.
5. **Part of what "parts" in the old test is not chaos.** A 0.29 degree band of regular motion right beside the edge parts by slow
   linear drift and does not thin. It inflated r1's high-energy counts and made a floor look plausible.

## Files
| what | where |
|---|---|
| step-by-step explanation (words, machine, eps = 39.2 J / E, why 60 degrees, literature, all measurements, what was wrong) | `derivation.md` |
| running state of the session | `state.md` |
| four-panel figure | `tree-edges.png` (script `tools/fig13/tree_edges/plot_tree_edges.py`) |
| algebra check (sympy) | `tools/fig13/tree_edges/check_algebra.py` |
| whole rings, every start to the end of the watch | `tools/fig13/tree_edges/ring_cpu.py`, `run_scaled.sh`, `analyze.py`; data `data/r600_full`, `data/s*` |
| trunk windows, parting test | `window_cpu.py`, `run_windows.sh`, `analyze_windows.py`; data `data/w*`, `windows_summary.json` |
| trunk windows, Lyapunov exponent | `lyap_cpu.py`, `run_lyap.sh`, `analyze_lyap.py`; data `data/L*`, `lyap_summary.json`, `lyap_report.txt` |

All data are small (`.npz`, < 0.1 MB each) and in git; no R2 upload was needed.

## Checks made
- 600 J ring against r1, start by start: 85 of 87 common parted starts have identical t* (< 1 ms); share 4.39 % vs r1's 4.30 %.
- Step: halved at high energy; energy drift below 0.03 % in every window (was up to 1.5 % at r1's step scaled up).
- Lyapunov method: a numerical trap (angles of 20 000 rad eating the digits of a 1e-8 offset) found and fixed; after the fix the two
  kinds of motion are 1000 times apart, with an empty gap between them. Threshold moved by a factor 3 either way: same exponent.
- Literature read in full: Dullin 1994 (Z. Phys. B 93, 521); Cabrera, Leonel, Marti arXiv:2312.13436; Jimenez-Lopez, Garcia-Garrido
  arXiv:2403.07000; Shevchenko arXiv:1312.7099. None gives a law for the high-energy fall; the last two fit exponentials and say the
  asymptote is unknown. Our power law with exponent -0.87 is, as far as these searches go, new.

## What I got wrong on the way (and corrected)
- Said "share = 27.5 J / E = 0.70 eps" from four coarse rings: withdrawn (assumed 1/E, counted drift as chaos).
- Said "a fall with no floor gives 0.1 % at 2000 J": wrong; the stored power-law fit gives 2.5 % at 1000 J and 0.70 % at 5000 J.
- The "finger" at 84.9 degrees (1200 J) was an artefact of the coarse step; a 1024-start zoom shows no chaos there.

## Open
- Why -0.866 and not -1 (log correction? test far above 19 200 J: about 3 min of CPU per window at any energy).
- Kicks from rest are one 2-D slice of the 3-D energy surface; the papers sample other slices.
- Nothing has been put on the Fig. 13 page. Panels A-D could become a section "Where the black goes" if Numa wants it.
