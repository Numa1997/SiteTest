# Fig. 3, double slit: study and state

## Aim and rules (26 December 2026)
Fig. 3's numbers are computed once on Kaggle, stored in R2 and only played by the page, with a data finder (look up and
download stored values by parameter ranges). Pilot: Figs. 4 to 11 copy the pattern. Model and data go in one pull request
(merged once tested); the page change goes in a second pull request that the owner judges before it is merged. Lecture note
and walkthrough wording are not touched. Over 100 MB or any GPU time: ask first.

## Inventory of what the page computes (before the change)
| Quantity | Depends on | Decision |
|---|---|---|
| L1, L2, exact path difference δs | d, α, b | stored (`geom_bNN.bin`) |
| δs along the 301 directions of Fig. 3b | d, b, θ | stored (`curve_bNN.bin`) |
| tan α, sin α, sin θ; bright directions θ_m, tan θ_m, θ₁ | α; θ; b, λ | stored (`common.bin`) |
| δs/λ, fraction, phase, cos² intensities, b sin α, δs − b sin α, λ/b, λd/b, verdict | stored numbers and λ | one multiplication, division or cos² in the page; named "derived" in the finder |
| P = (X₀ − d tan α, Y₀ − d), unit vector, Q, L₂ − L₁, \|S₂Q\| | stored numbers | arithmetic in the page, for the drawing and the construction |
| positions to pixels, arc radii r = (phase + q) λ, colours, animation phase | drawing | page |

State space: d 201 × α 61 × b 61 = 747 921 geometries; × λ 65 = 48 614 865 slider states. λ needs no table.

## Model checks (tools/sims/double_slit.py, run locally, 26 December 2026; computations, not measurements)
2012 grid points against mpmath at 50 digits: paths within 3.9e-14 px, δs within 9.3e-15 px. L2 − L1 against δs over the
grid: 6.8e-14 px. α = 0 gives δs = 0 exactly. 1 505 088 points of known dark and bright fringes: 1.4e-14 px. Far field at
d = 1e8 px: 1.8e-12 px. Size 47.9 MB (123 files).

Stored values against the page's old formulas (`tools/sims/test_double_slit.cjs`, all 747 921 geometries and 3 690 561
curve points): largest difference 1.1e-13 px (L2), δs 2.1e-14 px, intensity 7.2e-15.

## State
Model and data merged (pull request 327); Kaggle run 51857492266, notebook version 26, run `2026-12-25-v26`, live check passed.
The page is wired by the shared player from `tools/sims/double_slit.play.json`; engine in pull request 334, page in its own pull request.

## Left
The owner judges both pull requests; neither is merged before. The engine (334) goes first, then the page.
