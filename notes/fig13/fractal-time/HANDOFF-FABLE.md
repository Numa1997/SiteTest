# Handoff: Fig. 13 parting-time fractal, the deep computation (3 December 2026)

Repository `Numa1997/SiteTest`, branch `fig13-fractal-time`. This file is the go-ahead for all the work below. It names every
place where you stop and wait; carry on everywhere else.

## The aim, in one paragraph

Two earlier computations coloured every kick of the Fig. 13 momentum map by its **parting time t\***: how long until a twin
started 0.0001 rad apart is 0.1 away. They found a ragged border between kicks that part and kicks that never part within
31.94 s. The user wants **the fractal, done properly**. That means three things:

1. Pictures fine enough to show the structure at the border itself.
2. Measurements that do not depend on the pixel size or on the length of the watch.
3. One MP4 that explains it.

Every number must be traceable to a file and a definition, and all new data is added to the existing data, never replacing it.

## What exists (read in this order before anything else)

1. `CLAUDE.md` and `AGENTS.md`: how the user wants work done.
2. `notes/fig13/fractal-time/state.md`: Kaggle runs A1 and A2, with timings, results and deletions.
3. `notes/fig13/fractal-time/handoff-cowork.md`: where every A1/A2 file lives, the data layout (§3), and how colours are made now
   and why the user called them bad (§5).
4. `notes/fig13/fractal-time/cpu-run-2dec/README.md`: a second, independent run made on CPU cores, with its data, code, pictures,
   film and MP4. It has 480 × 270 kicks per window, which is too coarse, but it adds a window on the border (`edge1`) that A1/A2
   lack, and a fixed colour scale that made the border visible.
5. `notes/fig13/fractal-time/measurements.json`: A1's numbers. `cpu-run-2dec/data/measurements-cpu.json`: the CPU run's.
6. `notes/fig13/fractal-time/sources.md`: Heyl 2008; Bender et al. 2009; Parker et al. 2021; 2swap 2025, each read in full.
7. `tools/fig13/kaggle_fractal_time.py`: the GPU kernel (numba-CUDA, float64, RK4, a GPU-against-CPU check). Build on it.
8. `cpu-run-2dec/media/fig13-when-does-the-twin-part.mp4` (since 3 December in R2, see `cpu-run-2dec/r2-index.json`): the CPU run's film. The earlier Kaggle film (`fractal-time.mp4`,
   67.7 MB) was removed from the branch on 3 December 2026 at the user's request; its page `tools/fig13/gift/fractal-time.html`
   stays, and the file can be read back with `git show 457e167:notes/fig13/fractal-time/media/fractal-time.mp4`.
9. The arrays: the private Kaggle dataset `numakoudsie/fig13-divergence-time-fractal`, version 2 (files `A1_*`, `A2_*`).

**What is already established** (do not recompute it; cite the file):

- **Repeatability.** Eye never-parts 61.2 % (A1 at 3840 × 2160, and the CPU run at 480 × 270). A1 and A2 give identical t\* in
  every pixel of the eye and the six zooms.
- **The border in the zooms.** Box dimension 1.68–1.71 in zooms 3–6. Pixel-based uncertainty exponent α 0.175–0.186, steady over
  a factor of 512 in scale.
- **The deep zooms are slow.** On the published 6.67 s measure, zoom 2 has a chaotic share of 0.2 % and zooms 3–6 have none
  (`chaotic_share_v05` = 0). Yet most of their kicks part later, with medians of 17.2–22.5 s. So the deep "border" separates slow
  partings from kicks that had not parted by 31.94 s.
  - In `measurements.json` the zooms are keyed `zoom0` … `zoom5`; these are zooms 1–6 in the text, the state file and the film.
- **The deep zooms look striped.** In the earlier film, zoom 5 shows parallel diagonal stripes: layered, Cantor-like structure
  across one direction. Check zooms 4 and 6 in the arrays before relying on this.
- **The flip time is smooth.** Heyl's flip time on this plane mostly follows the kick's energy and shades smoothly; the parting
  time carries the fractal.

## The four questions the new work must answer

**Q1. Does the "never parts" region shrink to nothing if we watch longer, or does a part of it stay?** The eye's never-share
falls from 94.3 % (10 units) to 69.5 % (30) to 61.2 % (100). The two possibilities need different explanations:

- Kicks that stay in step for ever are regular motions, which do not part at any watch.
- Kicks that are only slow are chaotic kicks that cling for a long time near regular regions before they part.

Measure which, and how the share falls with the watch.

**Q2. Is the border a fractal, measured without pixels?** Both earlier exponents come from pixels. The CPU run nudges each pixel
k pixels in four directions and gives the eye α = 0.56 at 480 × 270. A1 counts the pixels within ε of the border and gives 0.48 at
3840 × 2160. Neither is free of the pixel size. Measure the uncertainty exponent by direct integration instead, as described in
E3, and the dimension across the stripes on 1-D cuts, as in E4.

**Q3. Is t\* just the Lyapunov time?** If the gap grows as e^(λt) from 1e-4 to 0.1, then t\* ≈ ln(1000)/λ = 6.91/λ. The twin's
offset does not start along the fastest-growing direction, so allow a delay: fit t\* = a + b·(6.91/λ) kick by kick, against an
independently measured finite-time Lyapunov exponent λ (E2). Report a and b with their uncertainties, and say where the relation
fails and why.

**Q4. What does the border look like where it really is?** Make pictures centred on the border, not inside the chaotic streams
(A1's zoom 1 centre came from the old brightness map), and nest them so that self-similarity can be judged by eye.

## The experiments (Kaggle only; plan the times first)

Use the measured speed, 2.5576 × 10⁸ pendulum steps per second on two T4s (A1, `measurements.json` → `timing`). The worst-case time
is kicks × 2 × steps ÷ 2.5576 × 10⁸, where 100 natural units = 76,666 steps of h = 0.05/120 s. The times below are worst cases
before early stopping. Check the GPU quota (`get_accelerator_quota`) before starting and fit the plan into what is left. Run the
experiments in the order given, so that if the quota runs out, the most important answers already exist. If it does run out,
tell the user which experiments remain and how long each needs, worked out from the same speed.

**The plan in total.** The worst cases are:

| Experiment | Worst case |
|---|---|
| E1 | 5,438 s |
| E2 | 1,707 s |
| E3 | 4,084 s |
| E4 | 1,887 s |
| E5 | 6,630 s |
| E6 | 622 s |
| **Total** | **20,368 s, about 5.7 h** |

The optional 8K eye of E5 comes on top. Split the runs into notebook versions that each stay inside Kaggle's session limit (check
the current limit), and save results at the end of every experiment, so that a stopped session loses only the experiment in
progress.

While runs go, send the user short progress messages: what started, when it should end in Berlin time, and what came out.

**E0. Reproduce before computing (the first two steps need no GPU).**

- Load A1's zoom 6 and reproduce "never parts 14.2 %".
- Load the CPU run's eye and reproduce 61.19 %.
- On the GPU's first minutes: integrate 4,096 kicks of the CPU eye grid (exact pixel centres from its README) with the Kaggle
  kernel and compare with the CPU t\*. Report the share that is identical, and the largest difference.
- Do not continue until both runs are shown to be consistent, or the difference is explained.

**E1. Longer watches (Q1), on the CPU run's grids**, so its data becomes the first 100 units of a longer record.

| Grid | Watch | Worst-case time |
|---|---|---|
| Eye 480 × 270 | 1000 units | 776 s |
| Eye 480 × 270 | 3000 units | 2,331 s |
| `edge1` 480 × 270 | 3000 units | 2,331 s |

Store t\* at thresholds 0.01, 0.1 and 1, as A1 did, and record the gap's maximum within the watch. From these, report the
never-share against the watch, at 10, 30, 100, 300, 1000 and 3000 units. Fit two forms:
- a power law plus a floor, N(T) = cT^(−γ) + N∞;
- an exponential plus a floor, N(T) = c·e^(−T/τ) + N∞.

Compare their residuals, and report N∞ with its uncertainty: it is the share that may never part. Read the literature on
"stickiness" in Hamiltonian chaos before interpreting γ, and cite only what you have read.

**E2. A chaos indicator that does not need a threshold (Q1, Q3).**

Method:
- Keep the twin, but rescale its offset back to 1e-8 every 0.05 s and add up the logarithms of the growth factors. This is the
  standard two-trajectory estimate of the largest Lyapunov exponent; read the original method paper before citing it.
- From the same series compute the MEGNO ⟨Y⟩ (Cincotta and Simó 2000, Astron. Astrophys. Suppl. Ser. 147, 205; read it before
  coding). For regular, quasi-periodic motion ⟨Y⟩ tends to 2. For chaotic motion it grows linearly in time.
- Derive the discrete form of ⟨Y⟩ for rescaled twins from the paper's integral definition. Before any map, test it on one
  regular kick and on the wild 25 J kick at 70° (t\* = 2.6208 s), and show both curves. For the regular kick, use a 2 J kick at
  0°, after checking in the CPU eye array that its pixel never parts (about 4 % of kicks below 9.8 J do part).

Runs:

| Grid | Watch | Worst-case time |
|---|---|---|
| Eye 960 × 540 | 300 units | 931 s |
| `edge1` 480 × 270 | 1000 units | 776 s |

Report:
- the share with ⟨Y⟩ near 2 (regular) against the never-parts share of E1;
- the kick-by-kick test t\* ≈ 6.91/λ (Q3), as a scatter with the fitted slope.

**E3. The uncertainty exponent by direct integration (Q2)** (Grebogi, McDonald, Ott, Yorke, Phys. Lett. A 99, 415 (1983)).

Method:
- In each window, draw 131,072 random kicks.
- For each kick and for each ε in a geometric ladder of 12 values from 10⁻²·w to 10⁻⁹·w (w is the window width), integrate the
  kick moved by ε in a random direction, each with its own twin.
- A kick is uncertain at ε if the moved kick's verdict differs from its own. The verdict is "parts within 100 units or not", with
  twin offset 1e-4 and threshold 0.1, as in A1.
- The exponent α is the slope of log(uncertain share) against log ε, and the dimension is 2 − α.
- Also fit μ(ε) = Aε^β + μ(0) (Umberger and Farmer, Phys. Rev. Lett. 55, 661 (1985), on fat fractals; Grebogi et al., Phys.
  Lett. A 110, 1 (1985), on how the uncertainty exponent relates to fat fractals).

Windows: the eye, `edge1`, A1 zoom 3 and A1 zoom 6. Each window costs 1,020 s worst case.

Compare with the pixel values, and say which numbers replace which.

**E4. Cuts across the stripes (Q2).**

- In A1's zoom 6, measure the stripe direction from the stored array (a structure tensor or a 2-D FFT).
- Integrate 2²⁰ kicks along a line perpendicular to the stripes across the full window (628 s).
- Then integrate two more lines, each 64 times shorter, centred on a border point of the previous line.
- On each line, measure the box dimension D₁ of the set of points where parts/never changes. Test D₂ ≈ 1 + D₁ against E3 and A1.
- Check float64. Zoom 6 is 2.44 × 10⁻⁴ wide, so neighbouring kicks on the three lines are 2.3 × 10⁻¹⁰, 3.6 × 10⁻¹² and
  5.7 × 10⁻¹⁴ kg·m²/s apart. The last is about 1 × 10⁻¹⁴ relative to p ≈ 5.4, some 50 times the float64 spacing
  (2.2 × 10⁻¹⁶ relative).
  - Show that the start values are distinct.
  - Repeat a sample with the line shifted by half a spacing, and show that the verdict pattern shifts with it rather than being
    set by rounding.
  - The same check applies to E3's smallest ε in zoom 6 (2.4 × 10⁻¹³).

**E5. Pictures on the border (Q4).**

- In A1's eye array, find the most mixed block: the most border pixels with a never-share nearest 50 %. Use the CPU run's rule,
  from its README.
- Centre three nested windows of width 1, 1/8 and 1/64 kg·m²/s on it, re-centring each one on the most mixed block of the
  one before. Each is 2560 × 1440, 100 units, 2,210 s worst case; border windows barely stop early.
- **Optional, only if the quota allows after everything else:** the eye at 7680 × 4320 (about 19,900 s worst case, about 8,600 s
  if it saves 57 % as A1's eye did).

**E6. Controls (small).**

- **Step size.** 4,096 kicks at h/2 and h/4: report the share whose t\* changes by more than one step.
- **Twin offset.** The eye at 960 × 540 with offsets 1e-6 and 1e-8, 100 units, 311 s each. Test whether t\* shifts by
  ln(offset ratio)/λ, using E2's λ.

## The data: added, never replaced

**The Kaggle dataset** `numakoudsie/fig13-divergence-time-fractal`:
- Add every new array as a new version, and never delete or overwrite an `A1_*`, `A2_*` or older file. A Kaggle dataset version
  holds only the files uploaded with it, so each new version must carry all existing files as well. Check the file list after
  every version against the one before.
- Name new files `F_<experiment>_<window>_<quantity>.npy`, for example `F_E1_eye480_tstar_T3000.npy`.
- Next to each, put a `.json` file with the grid (centre, width, height, pixels), every parameter, the code commit, the
  notebook version, and the start and end times in Berlin time.
- Upload the CPU run's three arrays as `CPU2dec_<window>_tstar_s.npy` (float32, −1 = never, taken from the `.npz` files), each
  with its sidecar `.json` built from the `.npz` fields, so that all the data lives in one place.

**`DATA.md`**, in the dataset and at `notes/fig13/fractal-time/deep/DATA.md`: one row per file, giving the file, quantity,
units, shape, dtype, sentinel values, window, parameters, experiment and its meaning in one plain sentence. It covers A1, A2,
CPU2dec and F_.

**`notes/fig13/fractal-time/deep/results.json`**: one record per number, with the fields

```
{ "id", "question" (Q1–Q4), "experiment", "quantity", "definition", "window", "grid", "params", "value", "uncertainty",
  "method", "source_file", "date" }
```

Numbers already in `measurements.json` and `measurements-cpu.json` stay where they are; refer to them by file and key.

**The code** goes to the repository; the arrays never do. The finished PNGs and the MP4 go to both
`notes/fig13/fractal-time/deep/media/` (as the earlier session did with its MP4) and the dataset, so that nothing exists only in
a chat.

## The deliverables to the user

1. **A short results report in plain prose**, answering Q1–Q4 one by one. Every number comes with its record id in
   `results.json`. Say plainly what is measured, what is a fit, and what is still open.
2. **Pictures:**
   - E5's three nested border windows;
   - the eye's never-share against the watch (E1);
   - the ⟨Y⟩ map (E2);
   - the t\* against 6.91/λ scatter (E2);
   - the uncertainty curves (E3);
   - the cut profiles (E4).

   For colour, first look under `notes/fig13/fractal-time/` for a file in which the Cowork session records the scheme the user
   chose (its handoff asks it to propose schemes and wait for his choice). If there is none when you paint, use the CPU run's
   fixed scale (its README, "The colour scale"), the same on every picture, with "never" in its
   own colour. Every picture of t\* gets the read-back test from `handoff-cowork.md` §5.
3. **One MP4** made with the skill `explainer-film`, as a new page `tools/fig13/gift/fractal-deep.html`. **Stop and wait here:**
   write the storyboard, with the full text the viewer reads, and send it to the user. Build only after his yes. Keep computing
   while you wait. The film must:
   - use full sentences in a teaching voice, for a viewer who knows some physics and nothing of this work;
   - compute every number on screen, or read it from the stored files with a check;
   - never say "without gravity" (for very hard kicks, give gravity's share of the energy, at most 39.2 J);
   - credit Heyl, Bender et al., Parker et al., 2swap, and the papers of the methods used.

**When the report, the pictures and the MP4 are delivered, stop and wait for the user.**

## Rules

- **Nothing on the site and nothing on `main`.** Work on this branch. The user judges first.
- **Files you may change:**
  - new: `tools/fig13/kaggle_fractal_deep.py`, `tools/fig13/measure_fractal_deep.py`, `tools/fig13/gift/fractal-deep.html`,
    `notes/fig13/fractal-time/deep/*`;
  - append-only: `notes/fig13/fractal-time/state.md`.

  Leave every other file alone, in particular the Cowork session's colour work and the existing films.
- **Your state file.** Write `notes/fig13/fractal-time/deep/state.md` first (aim, runs, results, files, rules) and keep it
  current.
- **Kaggle runs.**
  - Start runs without asking.
  - Set up a monitor the moment each run starts: a plain wait loop in the session.
  - Give every time in Berlin time.
  - Use one notebook for this purpose, `numakoudsie/fig-13-fractal-time`, as new versions.
  - Estimate any run time the user asks about from the measured speed, never as a round figure.
- **Code.** Write it vectorised. Keep every parameter (m, l, g, h, offset, threshold, watch, windows) named and tunable. Compare
  the GPU with the CPU on a sample in every new kernel.
- **Clean up.** Once results are stored, delete test notebooks and scratch files, and report what was deleted and what kept.
  Never delete old work before what replaces it is verified, and never delete scheduled tasks.
- **Sources.** Read every source in full before citing it. Never use Firecrawl or other paid crawlers; use free search and fetch.
- **Commits.** Author them as `Numa Koudsie <numakoudsie@gmail.com>`, with no Claude author or co-author lines. Never write a
  description of the user as a person into a file.
