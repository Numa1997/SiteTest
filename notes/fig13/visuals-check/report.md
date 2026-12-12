# Report: every visual on the Fig. 13 page (12 December 2026)

Page: `public/simulations/momentum-spirographs.html` (live: https://phyeinusul.com/simulations/momentum-spirographs.html).
Method: each picture looked at in a real browser (local Chromium at 390 and 1280 px; live page shot from GitHub Actions run
49034762528), film frames cut from the stored MP4s (run 49034312746), parting-time colours checked by code and by pixels against
scale v2 (`data/fig13/scale-tests/2026-12-08/fig13-scale-v2.json`). Marks: **Fact** (checked, handle given), **Inference**, **Opinion**.

## Figures above the lecture note (16)

| # | Where | What | Result |
|---|---|---|---|
| 0 | head | Fig. 13, the sheet of 921 600 pendulums | fixed: caption now gives both axis ranges in kg·m²/s, the 921 600 strikes and the 6.67 s watch |
| 1 | #eye | a strike on the hanging pendulum (SVG) | pass |
| 2 | #eye | two chaos pictures of the sheet | pass |
| 3 | #eye | gravity off, the air-hockey table (SVG) | pass |
| 4 | #straight | the tie after three strikes (SVG) | pass |
| 5 | #straight | the bend Δ and the direction φ (SVG) | pass |
| 6 | #straight | twelve strikes as a ring, two ways (SVG) | pass |
| 7 | #straight | as struck / spin and fold / unrolled maps | fixed: I → I_s, μ → I_b (notation.md), units √J and K = X² + Y² stated |
| 8 | #straight | the transformation in three moves (SVG) | pass |
| 9 | #straight | the striking machine (SVG) | fixed: impulse F → Ĵ, angular impulse J → ℓ̂ (in `derivation_figs.py` too) |
| 10 | #sixty | the elbow's valley (SVG) | pass |
| 11 | #families | the family map (glow, zoomable) | pass (not a parting-time picture) |
| 12 | #families | the Kaggle fine chaos maps | pass (not a parting-time picture) |
| 13 | #catalogue | catalogue of 228 closed orbits | fixed: energies shown counted from hanging still (+19.6 J), as the lecture note counts |
| 14 | #ratios | maps on spin and fold for other rods | fixed: μ_f → I_b, α → χ_s, watch τ → t_w in t₀ |
| 15 | #ratios | the same on p₁, p₂ | pass |

## Figures and films in the lecture note (11)

| # | Chapter | Kind | Result |
|---|---|---|---|
| Fig. 9.1 | 9 | SVG, the elbow's valley | pass |
| Fig. 10.1 | 10 | SVG, share parted along curve B | fixed: window, watch and per cent stated |
| Fig. 10.2 | 10 | film 43 s, curve B | **repainted**: it ran on the 5 Dec scale, dark red soonest, the opposite of v2 (Fact: mean error 0.78 and 0.28 levels against the old scale, 12.21 and 6.87 against v2, on hold frames of maps 0 and 47). New film on v2 (0.89 and 0.36 against v2 painted from the stored t*). Caption rewritten: what you will see, axes in √J, window ±16R/9 × ±R with R² = 4·E_top, colours, blends |
| Fig. 15.1 | 15 | SVG, share parted against watch | fixed: "nearly stopped rising after 10 s" was wrong (31.04 % at 10 s, 41.10 % at 95.8 s); now gives the four points, the straight joins and the window |
| Film 14 | 15 | film 6:22 | pass (already v2, PR 291) |
| Film 13 | 17 | film 9:03 | fixed caption: the dome scenes do state the height Z = √V on screen (Fact: frame near 3:03); caption adds the unit √J and that colour there names the two motions, not height |
| Fig. 18.1 | 18 | SVG, chaotic width against energy | fixed: labels "strike energy E", "χ_w, degrees of χ"; caption says the two layers are added, error bars at most ±7 % |
| Fig. 20.1 | 20 | SVG, disc map share against time | pass |
| Fig. 20.3 | 20 | PNG | fixed caption: it is **not** the disc map at 3900 s, as the caption said, but the window map as struck (p₁, p₂), the eye's strikes from the 2000 s rerun, the rest from the 958 s watch (Fact: 97.6 % of pixels agree on parted or not with the stored map painted on v2; `fig20-3-readback.json`); alt text fixed |
| Fig. 20.4 | 20 | film 3:15, eye v4 | pass, caption sharpened: on-screen height statement, ruler 5.3/s to 0.5/s, floor with rings 9.8 to 600 J, only v4 shown (Fact: bar pixels match v2 within 2 levels) |
| Fig. B.1 | B | SVG, phases of the catch | fixed: (59) → (14.3), (65) → (14.9), K δs → Γ δz, d → d_B, E, P → E, L, drain to 79.6 J (story zero); paths in captions now wrap at 390 px |

## Stations (5)

| Station | Result |
|---|---|
| #shapes | fixed: text beside it said 192 shapes and a gap factor of 1.7; now 477 shapes, the 17 × 17 grid, blend while moving, stored map at rest |
| #butterfly | pass (controls named; its φ is the paper's turn, local to the station) |
| #hunt | pass |
| #catch | fixed: energy readout and texts counted from hanging still (butterfly 410.4 J, was 390.8 J) |
| #eye-live (Fig. 20.2) | pass: v2 bar 0.3 s to 3900 s, axes stated |

## Images (20)

Fifteen film posters of the films panel, the film 13/14 posters, two title SVGs, the site mark, and the Figure 20.3 PNG: pass,
except as listed below. New poster `images/fig13/films/canti48-v2.webp` for Figure 10.2; the old poster is kept.

## Defects left (a caption cannot repair them; not redrawn, by the rule)

1. Film 1 of the films panel ("For رِيمْ", `fig13/live-gift.html`) and its poster write "energy 390.8 J": counted from the pin, not
   from hanging still as the lecture note counts (410.4 J). Fix: change the line in `live-gift.html` and re-cut its poster.
2. Figure 20.3 carries no axes in the picture; its caption now gives them. It mixes two watches (958 s and 2000 s).
3. Figure B.1 labels are about 6 px tall at 390 px; the SVG can be swiped, but on a phone it needs zooming.
4. `sheared13.py`, the script that painted Figure 20.3, is only on a branch (commit 410f8dfc), not on `main`.
5. Film 13's on-screen letters are the earlier page's (its caption maps them); its √J unit is shown only through sums in joules.

## Opinion: verdict

The page's visuals are now documented honestly: every caption I checked says what is drawn, in which units, and with which
colours, and two captions that described the wrong picture (Figure 20.3) or the wrong trend (Figure 15.1) were corrected. The
one real picture defect, Figure 10.2's reversed colours, is repainted from stored data. What still costs a reader effort is
small text in a few SVGs on a phone and the gift film's old energy zero.
