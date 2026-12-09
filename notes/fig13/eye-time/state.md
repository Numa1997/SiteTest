# The eye, straight, in time: state (thread "Animate the eye evolving in time", 8 Dec 2026)

Aim (Numa, 8 Dec 02:40 and 02:45 Berlin): one last computation and one last film: the eye graph evolving in watch time, in the
straightened (spin/fold) coordinates, with the watch clock; watch at least 2000 s; include higher energies; use all stored data.
Rules: R2 only, each file once; nothing on Numa's computer; Kaggle for data only, film rendered in the container; report to the
coordinator only (no other session); fig13-fractal-time to main by squash; no Firecrawl; poll external jobs every 10 min.

## Data
- Stored: eye_t_full.npy (R2 derived/full, 3840 x 2160, t* to 958.315 s, sha 94277f4f...), fetched via transit branch.
  Checked: 15 kicks re-integrated in JS part at exactly the stored step.
- New run: Kaggle numakoudsie/fig-13-eye-in-time v1 (launched 02:59 Berlin, two T4, budget 6.6 h), script
  tools/fig13/eye_time/kaggle_eyetime.py, built by eyetime_launch.py; inputs R2 data/fig13/fractal-time/runs/kaggle/eyetime1/eyetime_inputs.npz
  (sha 64a853e7...). Kicks: 571,253 eye kicks not parted by 958 s (rerun 0-2000 s) + 1,335,994 fresh kicks of the 1536 x 1536 straightened
  view (R = sqrt(600), K <= 600 J) outside the stored window. Watch 2,400,000 steps of 8.333e-4 s = 2000 s.
- Quota at launch: 76,041 s of 108,000 s used (8.9 h left; reset 12 Dec 01:00 Berlin). Estimate 4.2-5.1 h.

## Film
- Data for the 958 s version: tools/fig13/eye_time/eye_time_data.py -> straight_t.bin etc. (scratch, to R2 with the film).
- Page: tools/fig13/gift/eye-in-time.html (in progress).

## Left
1. Collect the run (transit workflow: kaggle output -> R2 -> branch), merge, check (rerun eye kicks part > 958 s; r1 rings agree).
2. Film with the 2000 s / 600 J data; checks; render; R2; report R2 paths to the coordinator.

## 8 Dec, 03:20 Berlin
- Film page tools/fig13/gift/eye-in-time.html built on the 958 s data (13 scenes, 128.5 s, 25 checks pass, no script errors). Data at
  tools/fig13/gift/eyetime/ (symlink to scratch, git-excluded); the final run drops in by rerunning eye_time_data.py with the run dir.
- Numa: no 10-minute polling. Checks only at 03:25 (startup tests), 08:05 (expected finish 07:10-08:05) and 09:40 Berlin (6.6 h cap).
- No resume from saved tiles yet: a crash means relaunch from zero (add a resume step first).

## 8 Dec, 3-D film (Numa via coordinator: "beautiful, 3-D, zooms that make sense", every skill)
- tools/fig13/gift/eye-in-time-3d.html: WebGL2 surface, one vertex per stored strike, height = how quickly the twins parted
  (H (0.12 + 0.88 s), s = log(T_end/t*)/log(T_end/0.3)), rising when the clock passes t*; colours from the nearest strike, exact from above
  (read-back check). 15 scenes, 161 s: pendulum + twin (integrated in page with the run's step; parts at the stored step 3331), map, colour,
  rise, clock, first second (fly to the 60° lashes), ten s, pupil, out to 600 J, beyond 958 s, calm, curve, top-down end. Locator inset.
- Render: tools/fig13/eye_time/render_par.cjs URL OUT 4 --mp4 X (4 browsers, about 0.6 s a frame; resumes).
- Skills loaded: explainer-film, film-storyboard, film-motion-and-layout, film-check-and-render, physics-in-films, how-to-video-animation,
  fractal-plots, fig13-project-rules.
- The run does NOT save final states at 2000 s (only parting steps). A later run could add 8 float64 per unparted kick (<= 122 MB).

## 8 Dec, final film (2000 s, 600 J)
- Run eyetime1 done (5.37 h, 1,907,247 kicks); index notes/fig13/runs/r2/kaggle-eyetime1.json. Film data rebuilt with eye_time_data.py.
- Page tools/fig13/gift/eye-in-time-3d.html: 16 scenes, 172.5 s, 33 checks pass. Rendered 5175 frames in this container (737 s, 4 browsers).
- Stored in R2 (index notes/fig13/runs/r2/eye-in-time-film.json): the MP4 (libx264 crf 23, 66.6 MB) and the film data
  (stats.json, inner_t/rgb.bin, wide_t/rgb.bin, sheared.png) under data/fig13/fractal-time/2026-12-08/eye-in-time/.
- Waiting on Numa's judgement. Not on the site. If he likes it: film_page.py list, publish, docs.

## 8 Dec afternoon, revised film (Numa: "show me the 2-D plot evolving in time", "say what the third dimension is", "careful with the shading")
- Page tools/fig13/gift/eye-in-time-v2.html (from eye-in-time-3d.html): 20 scenes, 230 s, 40 checks pass. Old film in R2 untouched.
- New 2-D act (scenes 6-12): flat straightened eye to 600 J, unlit (colours exact), clock on screen 0 -> 2000 s; first second (60° lines),
  10 s, 100 s (pupil), 958 s (zoom out), 958-2000 s with earlier points dimmed and late ones haloed; then one stretch of the bar at a time.
- Colour: house scale (watch_scale.py) to 958 s unchanged; after 958 s a blue OKLab scale (light ice -> sky blue), min OKLab distance
  0.157 from the last gold. Same colours in 2-D and 3-D (texture built in the page; read-back checks against it).
- 3-D: scene "A third axis" states height = how soon the twins parted (sooner = taller), with a ruler standing on the floor marked
  0.3 s ... 1000 s and "never", each mark in its colour; relief 0.36 of the view half-width; light weakened (0.80 + 0.32 n.L).
- Height kept as soonness, not time: with height = time the never-parted strikes would need infinite height.

## 8 Dec 14:30 Berlin: corrected brief (Numa via coordinator), one film in three parts
- Stopped at 14:25 on Numa's order (render at 1,591 frames), resumed 14:28 with the corrected brief. No GPU; all from stored data.
- eye-in-time-v2.html now: part 1 flat 2-D eye in time (scenes 6-12), part 2 3-D taller = sooner (13-18, oblique only; no
  top-down end, no dive), part 3 3-D reversed (19-21): height = log parting time (0.3 s low, 2000 s at 0.90), unparted points ride the
  clock, never parted = grey plateau at 1.00 (gap 0.10 above 2000 s), own ruler; morph between the two (scene 23 flips back). 23 scenes,
  272 s, 44 checks. Frames 0-1590 of the stopped render verified identical and reused.
- 14:38 Berlin: Numa rejected the orange. New Fig. 13 scale (same spec as the slider thread; watch_scale.py NOT edited here):
  never parted #000000; s = ln(t/0.3 s)/ln(10000 s/0.3 s) clamped; sRGB stops s0 #ffe94a, s0.2 #e8101a, s1 #400006; 2000 s at s 0.845.
  In the page: fig13RGB(); colours built from t (stored rgb not used); bar 0.3 s..10^4 s with black swatch, beyond 2000 s shaded;
  legend scene 6 with the formula and why log (12.2 % part within 10 s). Lighting off (colours exact in 3-D). Plateau black.
  Map/straightening picture: tools/fig13/eye_time/sheared13.py -> sheared13.png (stored eye + rerun eye kicks to 2000 s).
  Measured contrast vs black: 958 s 1.70:1, 2000 s 1.51:1 (reported to the coordinator, not changed here). 24 scenes, 288 s.
- 14:45 Berlin: Numa fixed the ramp: black, dark red, red, light red, yellow. Stops s0 #ffe94a, s0.15 #ff6b5e, s0.40 #e00f1a, s1 #6a0010.
  Bar now runs black (left) to yellow (right), time running right to left. Contrast vs black: 958 s 2.33:1, 2000 s 2.07:1, 10 s 4.74:1.
- 14:48 Berlin: Numa halted everything (render stopped at 1,765 frames of the ramp version). 15:02: approved test stills only.
  New scale (I own it): tools/fig13/scale/fig13_scale.py -> R2 data/fig13/scale-tests/2026-12-08/fig13-scale.json (index
  notes/fig13/runs/r2/fig13-scale-test.json); stills via tools/fig13/scale/stills.html. Film NOT re-rendered; waiting for Numa on the stills.

## 8 Dec 15:11-15:30 Berlin: scale v2 and the film on it (brief 14:11Z; no further approval needed for the film)
- Scale v2: tools/fig13/scale/fig13_scale_v2.py -> R2 data/fig13/scale-tests/2026-12-08/fig13-scale-v2.json (+ bar-v2.png,
  eye-2000s-600J-phone-v2.png; index notes/fig13/runs/r2/fig13-scale-v2.json; stills from tools/fig13/scale/stills_v2.html).
  s = 0.06 + 0.94 (1 - 0.7 F - 0.3 G) to 2000 s (re-weighted: v1 gave s2000 = 0.047 < 0.06), tail 0.06/(1+log10(t/2000 s)).
  Contrast vs black 958 s 1.526, 2000 s 1.492, 20 000 s 1.461 (below the asked 1.5); coordinator 15:17: keep v2 frozen, no #62000e.
- Film eye-in-time-v2.html now reads fig13-scale-v2.json from ASSETS (copied into eyet/data2); bar dark (left) -> yellow (right);
  legend scene 6 rewritten in plain words with a magnified dark-end bar to 10^5 s; checks: recorded colours, independent CIELAB
  evaluation of every strike (largest gap 0.92/255), contrast record. sheared13.py takes the scale JSON. 42 checks pass.
- Rendered 15:18-15:36 Berlin (8640 frames), encoded crf 23 (84.5 MB). R2: data/fig13/fractal-time/2026-12-08/eye-in-time/eye-in-time-2d-3d.mp4 + sheared13-v2.png (run 48084533842, read back). Awaiting Numa.
  Old films untouched. Not on the site until Numa judges it.

## 8 Dec 16:15 Berlin: film v3 prepared on the endless eye watch (coordinator brief 15:55 Berlin)
- Aim: redraw the film from the energy-corrected watch (thread "Watch the eye live beyond 2000 s", R2 data/fig13/fractal-time/eye-live/v1/)
  the moment its 2000 s checkpoint exists (state/k0004800000.npz, due ~18:00 Berlin); shear partings in blue-grey (92, 110, 138) with the
  legend "regular orbit, separated by shear, not chaos" in all parts; scale v2 unchanged; every caption number from the new data.
- Resolution: 512 x 512 throughout (the old 1536 data has no shear flags). Inner view = crop of the same grid (no seam; only wide drawn).
- Files: tools/fig13/eye_time/eye_live_data.py (loader), fetch_r2.sh (R2 -> container, branch deletes itself), build_v3.sh (fetch, data,
  checks, render, crf 23), tools/fig13/gift/eye-in-time-v3.html (v3 page; v2 page untouched). Tested on stand-in data and the real setup.npz.
- The page integrates its examples at the watch's step 0.4167 ms with the same energy projection: first strike parts at step 4138 in the
  page and in the watch's own kernel (exact build), checked 16:12 Berlin.
- When 2000 s lands: tools/fig13/eye_time/build_v3.sh <work>; then store as data/fig13/fractal-time/2026-12-08/eye-in-time/eye-in-time-v3.mp4
  (+ sheared13-v3.png) via a film-transit branch; index in notes/fig13/runs/r2/eye-in-time-film.json; reply with link and time.

## 8 Dec 18:35 Berlin: v3 test stills on the real 2000 s checkpoint (no render yet)
- CHECK_ONLY build on state/k0004800000.npz: all checks pass (first strike page step 4138 = stored 1.72417 s; watch classes match).
- Classes of 205,892 strikes at 2000 s: chaos 26,188; shear 2,324; between 5,822; unmeasured 0; parted 34,334 (16.68 %).
  After 958 s: 301 part (238 shear, 41 chaos). Shear by 1 s: 103; by 10 s: 1,422; by 958 s: 2,086. First second: 531 strikes, at 60.3 deg.
- Open: "between" (class 3) is painted on the chaos scale; shear also parts early, not only late.
- Test sheets in R2 (run 48119574734, read back): data/fig13/fractal-time/2026-12-08/eye-in-time/v3-test-sheet-1.jpg (e5be4134...),
  v3-test-sheet-2.jpg (a5e53468...). Full render waits for Numa's go-ahead (standing rule: test stills first).

- 8 Dec 23:04 Berlin: Numa chose "Hold" on the render card. Nothing renders; stills stay in R2 for review. Wait for his word.

## 9 Dec: v3 redrawn to 3900 s after a critical review (coordinator brief, Numa's go-ahead 13:46Z)
- Data: eye-live v1 state/k0009360000.npz (3900 s), 512 grid. build_v3.sh takes CKPT_KEY and SETUP_KEY: the 1024 merge drops in by key.
- Middle milestone is now 2000 s (scale v2's t_end) instead of 958 s; late = after 2000 s: 508 strikes (476 shear-flagged, 17 chaos).
- Classes at 3900 s: chaos 26,205; shear 2,800; between 5,837; parted 34,842 (16.9 %).
- Lyapunov sample of the watch (1024 kicks, whole 3900 s, 1/s, median): together 0.039 (848), chaos 1.23 (122), between 1.20 (35),
  shear 0.98 (19). Between = chaos by its exponent. 12 of 19 shear-flagged samples parted before 35 s with exponent 0.6-2.4: chaotic.
  The 6 late ones (after 1000 s) have 0.15-0.31. So blue-grey "not chaos" is not supported; default build colours every parting by time
  (SHEAR_BLUE=0), the legend says "colour tells when a strike parted, not why". SHEAR_BLUE=1 restores blue-grey.
- Review fixes: bigger type (ruler 23 px, bar ticks 21, ring labels 23, notes 24); every 3-D frame states height = parting time, seconds,
  log scale, up = sooner/later, colour = same time; rim drawn on the black top; scene 18 shows the whole eye (no clipped zoom);
  late rings larger; map readout gave a wrong "3840 x 2160" (now the real grid); relic 77.8 J ring and "earlier films" marks removed.
- Stills (run 48317149829, read back): data/fig13/fractal-time/2026-12-08/eye-in-time/v3b-3900s-test-sheet-1.jpg, -2.jpg. 46 checks pass.

- 9 Dec 15:45 Berlin: v3 film rendered (512, 3900 s, colour by time; Numa go via coordinator) and stored: data/fig13/fractal-time/2026-12-08/eye-in-time/eye-in-time-v3-512.mp4 (sha 32af60cf..., 51,862,853 B, 288 s) + sheared13-v3-512.png (807c7ac2...), run 48327723001. Next: re-render at 1024 without asking when the eye-live thread sends merged setup + checkpoint keys: tools/fig13/eye_time/build_v3.sh WORK CKPT_KEY SETUP_KEY.

## 9 Dec 16:35 Berlin: Numa rejected v3 (storyboard, rendering, resolution, height = waiting time). v4 = height is parting SPEED.
- New page tools/fig13/gift/eye-in-time-v4.html: height = 1/t*, linear, fastest parting (0.20 s) at full height; soft light on the relief;
  17 scenes, 195.5 s (reversed landscape, plateau, curve, read-the-bar scenes dropped; simpler colour legend); speed ruler 5/s, 2/s, 1/s, 0.5/s.
- build_v3.sh: PAGE=eye-in-time-v4.html FRAMES="..." OUTNAME=... ; frames dir cleared before render.
- Numa: wait for the data (1024 fill, eye-live thread, expected ~16:45 Berlin+), then render v4 at 1024 and send the R2 link.

## 9 Dec 18:05 Berlin: 1024 data in, v4 rendering at 1024
- Merged eye (R2 data/fig13/fractal-time/eye-live/v1/fill1024/eye1024/eye1024-k0009360000.npz, 143 MB) is over GitHub's 100 MB file limit,
  so tools/fig13/eye_time/fetch_eye1024.sh + act_eye1024.py slim it in the workflow to setup1024.npz + k0009360000.npz (sel = idx, X, Y, p1, p2, TS, cls).
- The 1024 lattice is the 512 one refined: kicks sit at -R + (col + 1) cw, half a cell off pixel centres. eye_live_data.py finds the offset
  (grid_off in stats.json source); the v4 page uses it in the shader, texelOf, kickAt and the read-back check. All checks pass, no script errors.
- Build: PAGE=eye-in-time-v4.html OUTNAME=eye-in-time-v4-1024 build_v3.sh WORK x/eye1024/k0009360000.npz x/eye1024/setup1024.npz (inputs pre-placed in WORK/in).
- 9 Dec 18:19 Berlin: v4 film at 1024 STORED in R2: data/fig13/fractal-time/2026-12-08/eye-in-time/eye-in-time-v4-1024.mp4
  (40,910,507 B, sha 2dc2caae648bc24e2d27925ee1b2fabca41e9bbec46651d0c273092c99f2e312, 195.5 s, 1920x1080, 5865 frames) and sheared13-v4-1024.png
  (sha 3a739e63...); workflow run 48359985545 read both back. 823,471 strikes, 16.9 % parted by 3900 s. Awaiting Numa's judgement; not on the site.
