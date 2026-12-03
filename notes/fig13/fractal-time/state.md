# Fig. 13, the divergence-time fractal (prompt A): state of this chat

Branch `fig13-fractal-time` (from `main` at 33e3a8b, 2 December 2026). Reread this file first after a compaction.

## Aim
Colour every kick (p₁, p₂) of the Fig. 13 momentum map by the time t* its twin (θ₁ + 1e-4 rad) takes to part from it
(first time the uncapped 4-D gap d(t) ≥ 0.1, watched to T_max = 100 √(l/g) = 31.944 s; "never" otherwise), computed on Kaggle.
Deliver: PNGs (whole map, eye, six zooms; log t*, colour bar in seconds, house night palette and fonts) and one MP4 film
(explainer-film, 1920 × 1080, about 2 min; storyboard first, built only after the user's yes). Measure the border before calling
it a fractal: box-counting dimension, uncertainty exponent, Heyl's fat-fractal fit μ(ε) = Aε^β + μ(0); T_max at 10, 30, 100 units.
Also record Heyl's flip time (first |θ| ≥ π).

## Live / running
- Nothing on the site, nothing on `main`.
- Kaggle run A1 (notebook `numakoudsie/fig-13-divergence-time-and-ratio-study`, v1, script `tools/fig13/kaggle_ratio_study.py`
  of the withdrawn handoff, branch fig13-ratio-study), started 2 December 2026 23:09 Berlin: t* at gap 0.01, 0.1, 1 with the same
  twin, step and T_max; whole map 3840 × 2160, six zooms 1920 × 1080, eye 3840 × 2160. No flip time. Prompt A uses its t* (gap 0.1).
- Kaggle run A2: notebook `numakoudsie/fig-13-fractal-time` v2 (v1 at 01:51 ran an empty script: launched without code text) (`tools/fig13/kaggle_fractal_time.py`, t* and flip time; map
  1920 x 1080, six zooms, eye 3840 x 2160), started 3 December 2026 about 02:22 Berlin (v2) after refusals at 23:12, 00:19, 00:50, 01:20
  (both GPU slots full). Worst case 13,556 s, so it ends by about 06:10 Berlin.

## Files (this branch)
- `tools/fig13/kaggle_fractal_time.py`: t* and flip time per kick, numba-CUDA float64, GPU/CPU check (identical on the simulator).
- `tools/fig13/render_fractal_time.py`: `paint` (PNGs) and `measure` (box dimension, uncertainty exponent, fat fit).
- `notes/fig13/fractal-time/handoff-cowork.md`: handoff for a new (Cowork) session: where everything is, colours, a prompt.
- `notes/fig13/fractal-time/storyboard.md`: the film's storyboard (the user said yes, 2 December 2026).
- `notes/fig13/fractal-time/sources.md`: the four sources, read in full.
- `tools/fig13/gift/fractal-time.html`: the film on the real arrays; 48 checks pass.

## Measured so far
- Run-time plan at 2.58e8 steps/s, 76,666 steps: map 1920 × 1080 1,232 s; six zooms 7,394 s; eye 3840 × 2160 4,930 s; total 13,556 s.
- CPU sample (40 × 23 kicks, gap 0.1, T_max 31.94 s): never parts 89.5 % (map), 52.1 % (zoom 1), 13.5 % (zoom 4);
  parted by 6.67 s 7.6 / 33.4 / 0 %; by 13.34 s 9.3 / 43.3 / 2.6 %.
- CPU sample 320 × 180 of zoom 1: t* percentiles 1 % 1.49 s, 50 % 4.91 s, 99 % 28.5 s; never 51.6 %.

## Results of run A1 (finished 3 December 2026, 02:20:45 Berlin; 11,628 s; 2.5576e8 pendulum steps/s on two T4)
- GPU against CPU on 1,024 kicks: t* identical at every gap (largest step difference 0).
- Run time and the saving from stopping finished pairs (worst case = pixels x 2 x 76,666 / 2.5576e8):
  map 3840 x 2160: 2,386 s of 4,973 s (52 % saved); eye 3840 x 2160: 2,142 s of 4,973 s (57 %);
  zoom 1: 914 s of 1,243 s (26 %); zooms 2-6: 1,164-1,215 s each (2-6 %): along the border almost no warp finishes early.
- Never parts within 31.94 s: map 90.6 %, eye 61.2 %, zooms 1-6: 51.6, 32.9, 21.5, 14.8, 15.0, 14.2 %.
  Median t* of kicks that part: map 4.86 s, eye 5.51 s, zooms 4.92, 17.18, 21.04, 21.97, 22.26, 22.50 s.
- Eye never-share by watch: 10 units 94.3 %, 30 units 69.5 %, 100 units 61.2 %.
- Border between "parts" and "never" (T_max = 100 units), `render_fractal_time.py measure`, in `measurements.json`:
  box dimension zooms 3-6: 1.714, 1.689, 1.693, 1.679; uncertainty exponent alpha: 0.178, 0.175, 0.184, 0.186
  (2 - alpha = 1.82). Stable over a factor 512 in scale: a fractal border.
  Eye: box dimension 1.274, alpha 0.482; Heyl's fit mu(eps) = A eps^beta + mu(0): mu(0) = 0.89 % +- 0.16 % of the eye's area,
  beta = 0.596 +- 0.016. In the zooms mu(0) is consistent with 0 (errors larger than the value).
  Note: mu(eps) here is the share of kicks within eps of the border (eps = 1 ... 32 pixels), not Heyl's exact boundary count.
- Pictures: `fractal-time-*.png` (scratchpad, sent to the user 3 December 2026); each zoom's colour bar starts at its fastest 1 %.

## Delivered (3 December 2026)
- Eight PNGs (map, eye, zooms 1-6) and the MP4 "How long until the twins part?" (141.0 s, 4,230 frames, 1920 x 1080, 67.7 MB,
  rendered in 224 s) sent to the user. Report sent.
- Private Kaggle dataset `numakoudsie/fig13-divergence-time-fractal` (created about 04:25 Berlin through api.kaggle.com, isPrivate true,
  status READY): run A1's raw t* arrays (gap 0.01 / 0.1 / 1 on the last axis), params, progress log, results, timing, measures,
  all prefixed `A1_`. The gap-0.1 slices in the scratchpad (`ft1/`) are derived from these and not uploaded.
- Deleted from the scratchpad after delivery: render frames (999 MB), stand-in data (fake, fake8), simulator test outputs
  (smoke, smoke2), test stills. Kept: A1 arrays, ft1, PNGs, MP4s, the film stage. Old Kaggle notebooks kept.

## Results of run A2 (finished 3 December 2026, 05:05:40 Berlin; 9,876 s)
- t* identical to run A1 (gap 0.1) in every pixel of the eye and all six zooms (largest difference 0 s): two runs, one answer.
  Map 1920 x 1080: never parts 90.56 % (A1 at 3840 x 2160: 90.6 %).
- Never flips (|theta| >= pi within 31.94 s): map 1.18 %, eye 7.19 %, zooms 1-6: 15.06, 51.62, 29.35, 9.19, 3.69, 1.58 %.
- Eye: median flip time 0.176 s; 54.6 % of kicks flip but never part (they go over the top at once and keep turning in step);
  0.59 % part but never flip; where both happen, the flip comes first for 96.5 %.
  Reading: on the plane of kicks, Heyl's flip time mostly measures the kick's energy (smooth shading outside the central island,
  where too little energy to send a rod over); the parting time shows the chaos inside the flipping region as well.
- Throughput: 3.18e11 pendulum steps on the map in 1,152 s = 2.76e8 steps/s, the speed of one T4. timing.json's "saving"
  figures are negative because they compare with a two-GPU speed (5.25e8) the run never reached; they are not savings.
- Pictures (scratchpad `png2/`): `fractal-time-eye-flip.png` (colour bar from the fastest 1 % of flips, 0.052 s) and
  `fractal-time-eye-part-vs-flip.png`, sent to the user. Read-back below the title box: never-flip share stored 8.3468 %,
  night pixels 8.3469 % (one pixel of 7.1 million differs).
- Dataset version 2: A1 files and A2 files (`A2_` prefix), 33 files, 531 MB, private, READY.

## Left
- The user judges pictures and film. Nothing goes on the site or `main` before that.

## Rules
- Nothing on the site or `main` until the user has seen pictures and film. Push only code and notes to this branch.
- Files that may change: tools/fig13/kaggle_fractal_time.py, tools/fig13/render_fractal_time.py, tools/fig13/gift/fractal-time.html,
  notes/fig13/fractal-time/*. Arrays never in the repository (private Kaggle dataset).
- Measure numbers, metric units, Berlin time. Never write "without gravity"; for very hard kicks give gravity's share (at most 39.2 J).
- Credit Heyl (2008), Bender–Feinberg–Hook–Weir (arXiv:0809.1975), Parker–Goluskin–Vasil (arXiv:2106.13518), 2swap; read each in full first.
- One notebook per purpose, new versions not new notebooks; delete test notebooks and scratch only after results are stored.

## 3 December 2026, later: the MP4 leaves the branch
- `notes/fig13/fractal-time/media/fractal-time.mp4` (67.7 MB, added in 457e167) removed at the user's request. Nothing depended on
  it: the only reference was `HANDOFF-FABLE.md` item 8, now corrected. The film page `tools/fig13/gift/fractal-time.html` is
  unchanged and renders the film again. The file stays readable in history (`git show 457e167:<path>`).
- Correction: 457e167 was announced as "the pictures and the MP4", but `notes/.gitignore` ignores `*.png`, so no picture was ever
  committed. The pictures of runs A1 and A2 were never in the repository.
- The deep computation that follows is logged in `notes/fig13/fractal-time/deep/state.md`.
