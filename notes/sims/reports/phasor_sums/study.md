# Fig. 7 Phasor sums: study (25 December 2026)

Page: `public/simulations/phasor-sums.html`. Everything it computes is kinematics: z(t) = Σ A′ₖ e^{i(ωₖt + φₖ)}.

| Quantity | Class | Where it comes from after conversion |
|---|---|---|
| cos θ, sin θ of each arm | stored physics | `unit.bin`: one table over θ, serves every arm (A, ω, φ) at every time |
| z, joints, arm vectors, pen speed ż | sum of stored values | the browser multiplies by Aₖ and adds; not stored |
| final closed path of the ten presets | stored physics | `presets.bin`: 12 001 points per preset over one closing period |
| G, g, T, M, q, Σ A², mean and largest radius of the presets | stored physics | `presets.bin` header |
| the same for a reader's own list | live | integer gcds and sums over the slider values |
| phasor time t (frame clock × Speed) | live by nature | the visitor's clock |
| audio bands, beats, tempo, burst, dance multiplier | live by nature | the visitor's own sound file; cannot be computed in advance |
| the Random button (the only `Math.random` calls, two lines: the arm count, and each arm's A, ω, φ) | live by nature | the browser picks parameters; the arms themselves are read from the unit table |
| trail, morph of the final path, view fit, record and replay | drawing and history | stays in the page |

Sizes: `unit.bin` float32 [65 536, 2], about 0.5 MB; `presets.bin` float32 [10, 12 001, 2], about 1 MB. CPU only, no GPU.

No table over (ω, t) is stored: θ = ωt + φ reduced to one turn is the only thing cos and sin depend on, so a larger table
would repeat the same numbers. 12 000 is 8 × 1500, the page's own sample count, so the page's final-path points of every
preset are every 8th stored point.

**Auto Dance (checked again, 25 December 2026, headless Chromium, repository page served locally): it still does nothing.**
The page's Content-Security-Policy has no `media-src`, so `default-src 'self'` blocks the `blob:` address of the chosen
audio file; the bands stay 0 and every multiplier stays 1. Not fixed here.
