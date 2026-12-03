# Fig. 13 rework, 2–3 December 2026: measurements behind the films (step 0 of `../handoff-film-rework.md`)

These Python scripts were run in a chat workspace (numpy, float64). They use the map's own equations
(`public/scripts/fig13-sheet-worker.js`), RK4 at h = 0.05/120 s, a twin with θ₁ + 1e-4, and m = l = 1, g = 9.8. They measured the
numbers the episode films quote.

| Script | What it measured |
|---|---|
| `m.py` | From the published map `public/images/fig13/chaos-map-rods-P20.png`: bright share by energy band. Results: below 9.8 J 0 %; 9.8–19.6 J 23 %; 19.6–39.2 J 62–64 %; 39.2–78 J 32 %; 78–196 J 8.6 %; 196–500 J 3.8 %; above 500 J 1.5 %. Red (0.2 ≤ v < 0.6) is 2.3 % of the map. |
| `d.py` | 36 kick directions at 25 J and 150 J: v, and time with a rod within 45° of upright. The time near upright does **not** predict the colour, which refutes the old film 1 explanation. |
| `g.py` | Gap against time for calm and wild kicks. Also: above 196 J, 94.7 % of bright pixels lie within 3° of the two fold lines, which cover 6.6 % of the area. |
| `r.py` | Gap against time for red (slow) kicks. |
| `conv.py` | 600 random kicks of 10–80 J. Repeated runs are identical, and halving h changes no v. Doubling the twin offset changes the verdict (v > 0.5) for 31 of 600. Doubling the watch moves bright 207 → 337. |
| `rate.py` | The wild kick's gap: a fit of ln(gap) from 0.2 s until it first reaches 0.1 (2.62 s) gives a rate of 2.56 per second, ×12.9 per second, not ×50. |
| `spin_fold_and_scaling_check.wl` | Wolfram Language. M(0) = [[4/3, 1/2], [1/2, 1/3]] ml². φ = (11θ₁ + 5θ₂)/16 and Δ = θ₂ − θ₁ diagonalise it to diag(8/3, 7/96); 11/16 is the unique weight. p_φ = p₁ + p₂ (the angular momentum about the pin) and p_Δ = (11p₂ − 5p₁)/16, with the energy exactly equal. In natural units, H/(m₁gl₁) depends only on μ = m₂/m₁ and λ = l₂/l₁. Thresholds: μλ (lower rod over the top), 1 + 2μ (upper rod over the top), 1 + 2μ + μλ (both upright). |

Media in `../media/`:

- `fig13-episode1-one-kick-one-colour.mp4`: episode 1, built from `tools/fig13/gift/episode1.html`. All 16 in-page checks pass;
  it is waiting for the user's verdict.
- `fig13-film1-colour-draft-rejected.mp4`: the first draft (`tools/fig13/gift/film1-colour.html`), whose storyboard the user
  rejected. It is kept only as a record.
