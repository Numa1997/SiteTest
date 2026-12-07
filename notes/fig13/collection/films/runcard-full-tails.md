# Run card: follow EVERY unparted start to 958 s (written 7 December 2026, waiting for Numa's yes)

## Why
The stored maps label black as "not parted within 958 s" (3000 units). That is false for most black starts. Runs t1, r1, z1, z2 and t2 watched
every start to 95.8 s (300 units), then followed on to 958 s only the starts within 8 grid points of a parted start (t2: every second one).
The rest were never watched past 95.8 s but are shown black under a 958 s label. A test of 1,200 such eye pixels found 1 parting at 238.9 s
(`audit/AUDIT.md`, item 1). Run z2's own note says 85 % of its followed starts parted later, so the unfollowed ones cannot be assumed black.
Fix: follow every one of them, from the start, to 3000 units, with the same kernel (`tools/fig13/kaggle_fractal_deep.py`, job kind `mask`,
mask = all starts not parted at 300 units and not already followed), and merge into the stored arrays as new files (no key is overwritten).

## Starts never followed past 95.8 s (counted from the stored arrays and indexes)
| Run | Map | Unfollowed starts | Kick-steps (× 1.15 M each) | GPU time, two T4 |
|---|---|---|---|---|
| t1 | the eye (both films) | 4,361,866 | 5.02 × 10¹² | 5.8 h |
| r1 rings200 | the wall, 0–200 J (both films) | 1,994,237 | 2.29 × 10¹² | 2.7 h |
| r1 rings600 | the stack, 200–600 J | ≈ 1,425,135 | 1.64 × 10¹² | 1.9 h |
| z2 | zoom 2 | ≈ 3,337,987 | 3.84 × 10¹² | 4.4 h |
| z1, t2 | zoom 1, border windows 2 and 3 | to be counted from their arrays before their run | | ≤ about 3 h (estimate) |

Rate used: run t1, 523,947 starts (84 % ran the full 1,149,978 steps) in 2,306 s on two T4, about 2.4 × 10⁸ kick-steps per second
(measured, `kaggle_t1_F_E1_eye4k_tail3000.json`). Every unfollowed start is charged the full watch (most stay black).
Not counted, honest already: s1 (the leaf, every point to 1000 units), z3, z4, w1 (every unparted start followed).

## Quota (Kaggle, read 7 December 2026, 15:0x Berlin)
Used 41,220 s of 108,000 s this week; 66,780 s = 18.5 h left until 12 December 2026, 01:00 Berlin.

## Plan
- Run family `fig-13-full-tails`, a new notebook name per part, each version at most 3.5 h (the kernel's budget rule), outputs downloaded
  and stored in R2 before the next version is pushed.
- Part 1: the eye, in 2 versions (about 2.9 h each). Part 2: rings200, 1 version (2.7 h). Total 8.5 h of the 18.5 h left.
- Parts 3+ (rings600, z1, z2, t2: about 9 to 10 h) after the quota refreshes on 12 December, unless Numa wants them first.
- Checks in each run: GPU against processor on 1,024 starts; every start of the mask present once; none parts before 95.8 s (it was
  already watched that far). After: new merged arrays with the watch true for every pixel; every share in the films recounted; the
  films' readouts and the audit updated.

## Until it runs
No picture, film or page states "958 s" for a black start that was not followed to 958 s.
