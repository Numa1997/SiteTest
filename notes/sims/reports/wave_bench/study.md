# Fig. 6, wave interference bench: what is stored

Page: `public/simulations/wave-interference.html`. Model: `tools/sims/wave_bench.py`. Written before the page is changed.

## What the page computes

| Quantity | Kind | In the data |
|---|---|---|
| y_i(X, t), each wave (one sample per screen column) | physics | read from the sine table, times A_i |
| y(X, t), the sum | physics | added in the browser from the values read; in full for the three presets |
| spectrum: nu = f s, arrow sum of equal nu | physics | cos phi, sin phi per slider phase; lines in full for the presets |
| peak, peak / sum A, values at X = 400 px | physics, read off the curves | follow from the curves |
| beat length and period, envelope and carrier speed | physics, one-line quotients of two sliders | not stored (see below) |
| k, omega, lambda, v | slider value times a constant | not stored |
| ranges R, panel heights, pixel positions, colours, frame rate, clock | drawing | not stored |

## Choice

Per wave there are 41 x 59 x 126 x 41 = 12.5 million slider states, before X and t, and up to six waves. Storing them is
impossible and unnecessary: waves add, and each is A sin(2 pi u) with u = f X / 200 - f s t + phi / (2 pi). One sine table
serves all. The browser forms u, reads, multiplies by A and adds.

| File | Content | Size |
|---|---|---|
| tables.bin | sine over one turn, 16001 float32; slider values; cos phi, sin phi | 70 kB |
| unit.bin | sin(2 pi f X / 200) for the 59 slider frequencies, X = 0 ... 800 px (for look-up by f) | 190 kB |
| ref_one, ref_beats, ref_square .bin | every wave and the sum, 801 X, 60 instants a second over one period (1, 4, 2.5 s), spectrum lines | 0.39, 2.3, 2.4 MB |

Total 5.4 MB in R2. CPU, about 2 s of model time.

Error of a wave read from the table: at most 2.0e-6 px at A = 40 px (1.2e-5 px for six waves).

## What cannot be stored

The combinations of up to six waves, and continuous t. The sum is therefore made in the browser from stored values.
The two-wave quotients (beat length 200 / |f1 - f2| and the like) stay as divisions in the browser.
