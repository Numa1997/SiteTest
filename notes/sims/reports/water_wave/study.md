# Fig. 5 · Circular water waves: study for the move to stored data

Source read: `public/simulations/water-wave.html` (script) and `docs/simulations/fig05-water-wave.md`. 25 December 2026.

## What the page computes

| Quantity | Formula in the page | Becomes |
|---|---|---|
| k, k_m | 2π/λ | stored per λ |
| f, ω, T, c, c_g (dispersion on) | ω² = g k_m; c = fλ/100; c_g = c/2 | stored per λ |
| orbit decay e^{kz}, z = −56 j px, j = 0…4 | layer radius r = a e^{kz} | stored per λ and layer; the page multiplies by a |
| amplitude cap 0.9/k | a = min(A, 0.9/k) | cap stored per λ; the page takes the minimum (exact between slider nodes too) |
| a, ak, u_S = ω k a², u_surf = aω, crest fraction ½ − ak/π | readouts and data panel | stored per λ and A, for look-up |
| frequency slider (dispersion off) ω, T, c = fλ/100 | | stored per f, and c per λ and f |
| θ = kX₀ − ωt; ξ, ζ, u, w; surface trochoid | sine and cosine of the running phase | not stored: t is unbounded, the page forms them from stored k, ω, a, e^{kz} (as Fig. 3 takes cos² of a stored ratio) |
| X₀ = 30 + i(W − 60)/(N − 1), screen mapping, colours, labels | layout | drawing only |

## The two frequency modes

- Switch on (default): `f()` returns √(g k·100)/2π. The dispersion relation is obeyed exactly; the slider is disabled and only shows f.
- Switch off: `f()` returns the slider value. λ and f are then independent, so the wave is not a water wave unless the two happen to satisfy
  ω² = gk. c = fλ is still what the picture does. c_g = c/2 and u_S = ω k a² are deep-water results and no longer apply; the page
  still computes them from the overriding f.
- A parameter curve on the f knob turns the switch off by itself.

## RK4

The page integrates nothing. RK4 appears only in the lecture note's Figure 4 (parcel path for ak = 0.2, a static drawing). The model
checks its numbers again with DOP853.

## Grid and size

λ: 120 … 400 px in 0.1 px (2801). A: 5 … 50 px in 1 px (46). f: 0.10 … 1.50 Hz in 0.01 Hz (141). Layers: 5. float64.
`common.bin` about 0.3 MB, `amp.bin` about 5 MB, `free.bin` about 3 MB; under 10 MB in all. CPU only.
The parameter curves move λ, A and f between slider steps, so the player interpolates linearly in λ and f; the model measures that error.
N (particles per layer) changes only the layout; layers only which rows of the decay table are used.
