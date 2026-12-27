# Fig. 11: state of the move to stored Kaggle data

Update 27 December 2026 (relayed by the coordinator): the owner keeps all of Fig. 11's physics sliders with their full continuous range. The card for
the proposal below is withdrawn; the page stays as it is. The proposal is kept as a record only.

Aim: the page plays Fig. 11 from data computed on Kaggle and stored in R2, data panel in sync. Starting point: the size study,
`notes/sims/reports/sizes-figs-9-11.md` (branch `branch/project-thread-qwsqg6`). Nothing is live yet.
No model, no registry entry, no page change so far.

## Blending between stored releases (26 December 2026, local run of the page's own functions)

`node cell.cjs ../../../public/simulations/pendulum-control.html 0.05 3 0.03 150`: grid r 5 cm, angles 3 deg, cart 3 cm (the 4.4 GB grid),
150 random releases from rest at random places in a cell (not the cell's midpoint), Firm, ball 2 or cart distance over 12 s.

| rods from rest | method | median mm | 90% mm | worst mm | within 16 mm |
|---|---|---|---|---|---|
| 20 deg | linear (16 runs) | 2.2 | 4.9 | 29 | 97% |
| 20 deg | cubic on all axes (256 runs) | 0.4 | 2.4 | 52 | 99% |
| 60 deg | linear | 4.2 | 36 | 148 | 79% |
| 60 deg | cubic on all axes | 1.7 | 35 | 174 | 82% |

Axes measured from the rest at r did not help. The bad tail stays with any blending.

## Proposal put to the owner: no blending, the released pose moves to the nearest stored start

Grid r 5 cm, angles 5 deg, cart 5 cm: every run shown is a computed run; the start moves by at most 2.5 deg per rod (ball 2 at most 4.4 cm)
and 2.5 cm (cart). Store 50 Hz for 10 s, then 5 Hz to 30 s. Estimate, raw int16: Firm 0.95 GB, Gentle 0.95 GB, Off about 0.15 GB (no r axis),
plus the five built-in curves and rest-to-rest target moves (small).

Lost: the 10 machine sliders and 4 weight sliders, speed given by the hand at release, a target change while the chain is moving,
drawn target curves, the force readout while the chain is held, and the panel's in-browser re-solve check.
