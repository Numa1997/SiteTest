# Part 5 writer: state (chapters 15, 16, 17, appendix A)

Thread "Rewrite the first long watches chapters", started 12 December 2026, 12:10 Berlin. Branch `claude/project-thread-e02lvd`.

- Aim: drafts of ch. 15 (parting-time map), 16 (wall and mirror), 17 (calm motions), A (how the page computes), per
  `../parts.md` §3 Part 5 and `../notation.md`. Notes only; live page untouched; no computing; free web tools only, no Firecrawl.
- Files (mine only): `15-parting-time-map.md`, `16-wall-and-mirror.md`, `17-calm-motions.md`, `A-computing.md`,
  `P5-check.py` (SymPy checks of my algebra), `P5-check.out.txt`, this file.
- Settled from code (read only): every parting-time map after the glow map ran at Δt = 1/1200 s (kernel h = 0.05/120 s,
  jobs step_mult = 2: `tools/fig13/kaggle_fractal_deep.py` lines 25, 39, 92, 96, 104, 278); glow map 1/2400 s
  (`chaos_map.py` line 24); disc map 1/2400 s + projection (`eye_live/phys.py` lines 13, 17); islands 1/1200 s
  (`kaggle_islands_film_data.py` line 21); live 1/4500 s; bench 1/9000 s; controller 1.108 ms with 4 sub-steps.
- Found: film 14 (and the old sec. 40 text) use `watch_scale.py` (dark red earliest, pale gold latest), opposite to
  scale v2. The v2 script (`tools/fig13/scale/fig13_scale_v2.py`) is not in git; F and G of the scale are described from
  the coordinator's formula plus the measured shares in `notes/fig13/runs/r2/fig13-scale-v2.json` (marked Inference).
- Rot₀ = Rot(−29.26°), derived from the constants of `kaggle_islands_film_data.py` lines 81–88 (checked in P5-check.py).
- Sources opened this session: Casetti–Pettini–Cohen arXiv:cond-mat/9912092 (§III.A.1 eqs. 4–14, eq. 27, text after
  eq. 58); Lamb–Roberts abstract (ma.imperial.ac.uk); Hairer–Wanner–Lubich ch. IV abstract (Springer); Wikipedia
  Minkowski–Bouligand dimension, Hill differential equation, KAM theorem, Runge–Kutta methods.
- Done: ch. 15, 16, 17 and appendix A drafted; P5-check.py run, 53 of 53 checks pass (P5-check.out.txt).
- Found while writing: the stored leaf is the branch θ̇₁ < 0 (notation.md's strobe says θ̇₁ > 0; ch. 16 shows they are one
  picture); page sec. 48's "measured directly" turn angles are arccos(tr/2) of the traces (code line 255), and the traces were
  taken at 1, 20, 40 s, not on successive turns; the window map ran at 2h although the kernel says "measurements use h".
- Left: PR (notes only), merge, final report in the thread, project memory line.
