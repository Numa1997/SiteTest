# Fig. 13 parting-time fractal, the deep computation: state

Branch `fig13-fractal-time`. Go-ahead and plan: `../HANDOFF-FABLE.md`. Reread this file first after a compaction.

## Aim
The fractal done properly: pictures fine enough to show the border, measures that do not depend on pixel size or watch length,
one MP4. All numbers traceable; data added, never replaced. Nothing on the site or `main`.

## What the user said on 3 December 2026 (after seeing the A1 arrays repainted in the CPU run's colours)
- The repaint is a repetition, not fine enough; more is needed.
- The colours are a terrible choice.
- The pictures show mistakes: black ("never") stands directly beside blue (parted at about 20 s), and black specks lie in the blue.

## Finding 1 (3 December 2026): the black gaps of the zooms are not "never"; the watch was too short
Test: `deep/cut.py`, on 4 CPU cores. One line of 3,072 kicks along row 500 of A1's zoom 4, pixels 826 to 837 (256 kicks inside
each pixel, spacing 3.2e-8 kg m^2/s), watched 300 units (95.83 s) instead of 100, at the step h and at h/2.
- A1 stored these 12 pixels as 24.50, 22.65, 22.68, 27.27, 27.30 s and then seven times "never".
- The line reproduces A1 at the pixel centres (24.50, 22.65, 22.69, 27.27, 27.30 s), and gives for the seven "never" pixels
  55.15, 41.68, 45.90, 35.74, 32.29, 34.71, 35.77 s. Every one of the 3,072 kicks parts: minimum 22.36 s, median 31.43 s, maximum
  84.20 s. 49.6 % part later than 31.94 s.
- So in the zooms black means "parts later than 31.94 s". The border measured there (box dimension 1.68 to 1.71, alpha 0.18) is the
  line where t* crosses the arbitrary watch, not a border between chaos and order. Those numbers must not be quoted as the
  dimension of a physical border.
- The integration itself is right: at h/2 no t* changes by more than one step (largest change 0.001 s) and no verdict changes.
- Inside one pixel t* is not one number: pixel 829 holds kicks from 27.24 s to 44.61 s. Between neighbouring kicks 3.2e-8 apart,
  3.7 % of the steps in t* exceed 1 s (largest 11.09 s). t* is a staircase with plateaus and narrow spikes, because the gap grows
  in bursts, not smoothly. One kick per pixel therefore shows specks.
- Picture of this: scratchpad `deep/png/cut-zoom4-row500.png` (sent to the user).

## Consequences for the plan
- Watch long enough that the colour scale is not cut inside the picture (E1 measures how long is enough), and call the rest
  "not yet parted within the watch", with an indicator (E2) deciding which of those are regular motion.
- Regular motion also parts in the end, by shear (the gap grows in proportion to time, not exponentially): with offset 1e-4 and
  threshold 0.1 this needs a growth of 1000. E1's "floor" must be read with E2 and with E6's smaller offsets.
- Several kicks per pixel for the pictures (the colour of a pixel from all kicks inside it).
- Colours: to be proposed to the user as options; the CPU run's scale is rejected.

## Facts for planning
- GPU quota on 3 December 2026, about 06:00 Berlin: 67,846 s used of 108,000 s; resets 5 December 01:00 Berlin.
- A2's 1920 x 1080 windows ran on one T4 only (one tile of 2^21 kicks holds the whole window): 2.76e8 pendulum steps a second
  is one T4's speed. Using both needs tiles of at most half a window.
- E0 without GPU: A1 zoom 6 never-share 0.14229504 (stored 14.2 %); CPU eye never-share 0.6119058641975309 (stored the same).
- Most mixed block of A1's eye (block = footprint of a window 1 wide; score = border share x (1 - |2 never - 1|)):
  centre (9.896, 7.249), score 0.328; its mirror (-9.896, -7.249) scores 0.327. On the CPU eye the same rule returns the CPU run's
  `edge1` (-12.09, -4.59; the README gives -4.56), score 0.481.

## Files
- `tools/fig13/measure_fractal_deep.py`: painter (`paint`) with the pixel read-back test (`readback`).
- `notes/fig13/fractal-time/deep/cut.py`: the line test of finding 1.

## Rules (from the handoff)
- Files that may change: tools/fig13/kaggle_fractal_deep.py, tools/fig13/measure_fractal_deep.py, tools/fig13/gift/fractal-deep.html,
  notes/fig13/fractal-time/deep/*; state.md of the parent folder append-only.
- Kaggle only for the experiments; one notebook `numakoudsie/fig-13-fractal-time`, new versions; Berlin time; monitor every run.
- Dataset versions must carry every earlier file. Arrays never in the repository. No Firecrawl.
- Commits authored as the user, no Claude lines. Storyboard before the film; stop there and at the end.

## Run v3 (notebook `numakoudsie/fig-13-fractal-time` version 3, 3 December 2026, 06:40:07 to 06:58:14 Berlin, 1,088 s)
- Check, GPU against processor on 1,024 kicks of the whole map, thresholds 0.01 / 0.1 / 1, 100 units: identical steps for all.
- Speed, both T4 together, nothing stopping: 5.2443e8 pendulum steps a second (each T4 2.62e8 to 2.64e8).
- E0: the 4,096 stored CPU-run kicks of the eye, integrated again on the GPU: 4,096 identical (largest step difference 0).
- `F_E5_zoom4long`: A1's zoom 4 window (centre 5.404650052, 2.027496781, width 1/64) at 3840 x 2160, step 2h, watch 300 units
  (95.83 s), thresholds 0.01 and 0.1. Run 1,013 s of a worst case of 3,638 s. Not parted within 95.83 s: 0.010 % (A1 at 31.94 s:
  14.8 %). Median t* 23.28 s; percentiles 1 / 10 / 50 / 90 / 99 / 99.9 %: 11.66, 15.52, 23.28, 34.59, 50.31, 67.14 s.
- Consistency with A1: parted within 31.94 s 85.17 % (new, 4 kicks per old pixel) against 85.19 % (A1). Of A1's "never" pixels,
  99.77 % have all four new kicks parting within 95.83 s. So the black stripes of zoom 4 were the watch, as finding 1 said.
- Pictures (scratchpad `deep/png/`): `zoom4-old-vs-new.png`, `zoom4-old-vs-new-crop.png`, colour scheme C (ice), log t* from the
  fastest 1 % (11.66 s) to the watch. Sent to the user. Colour scheme still to be chosen by the user (`deep/col/choices.png`).
- Run v4 (the eye at 3840 x 2160, 300 units) started 07:00:59 Berlin.

## Run v4 (version 4, 3 December 2026, 07:01 to 07:49:23 Berlin, 2,897 s): the eye
- `F_E5_eye4k`: centre (0, 0), width 28.8, 3840 x 2160 (A1's eye grid), step 2h, watch 300 units. Window 2,820 s of a worst case
  of 3,639 s. Check again identical on 1,024 kicks; speed 5.2425e8 steps a second.
- Not parted within 95.83 s: 58.90 % (A1 at 31.94 s: 61.19 %). Parted within 10 / 30 / 100 units: 5.70 / 30.51 / 38.81 %.
  t* percentiles 1 / 50 / 90 / 99 / 99.9 %: 1.55, 5.76, 21.22, 69.74, 92.27 s.
- Against A1 on the same grid: the verdict "parted within 31.94 s" agrees for 99.9966 % of kicks (step 2h against h).
- Unlike zoom 4, most of the eye's black stays black: the calm centre and the regular islands. The indicator note
  (`indicator.md`) shows why: these twins start along the torus, so a regular kick's gap stays bounded (largest growth 4.3 over
  1000 units) and never reaches 0.1. Not parted at a long watch therefore means regular, up to slow chaotic kicks (3.3 % of a
  2,048-kick sample called "never" at 100 units were chaotic).
- Pictures: `deep/png/eye-v4.png` (1920 x 1080, 2 x 2 kicks per pixel, linear light, scheme C, rank scale) and
  `eye-v4-border-crop.png` (6x, right border). Sent.

## Run v5 (version 5), started 10:00:18 Berlin
- Three nested windows, widths 1, 1/8, 1/64, 3840 x 2160 each, 300 units, first centre (10.28625, 7.48875) = most mixed block of the
  v4 eye (score 0.199, border share 0.199, not parted 0.500). Worst case about 3,640 s each.

## Note on the gap 07:49 to 10:00
The session hit its usage limit (five parallel agents of the groundwork run used about 0.96 million tokens); nothing could be done
until it reset. Only `indicator.md` finished; `longwatch.md` is a partial draft; the uncertainty and colour notes were never written.

## Colour chosen by the user (3 December 2026, about 10:50 Berlin): green-blue-yellow (viridis)
- Rule: log t* from the fastest 0.5 % of the picture to the end of the watch, violet to yellow; black = not parted; 2 x 2 kicks per
  pixel averaged in linear light. Painter: `tools/fig13/paint_fractal_deep.py`.
- "Compute until we get to yellow": the scale's yellow end must be real data. At 300 units the eye's slow tail is still cut
  (0.22 % part between 79.9 s and 95.8 s; 2.29 % between 31.9 s and 95.8 s). So:

## Run t1 (new notebook `numakoudsie/fig-13-fractal-tail` v1, started 10:54 Berlin)
- Separate notebook on purpose: a new version of `fig-13-fractal-time` might have disturbed run v5, which was still running.
- The 523,947 kicks of the v4 eye (6.32 %) not parted at 300 units that have a parted kick within 8 pixels, watched to 3000 units
  (958 s), step 2h, checkpoints 300 and 1000 units. Worst case about 2,300 s. Kicks deeper inside the black are not recomputed:
  their twins stay within a factor of a few of the start (indicator.md), so they are regular.

## Run t1 (notebook `fig-13-fractal-tail` v1, 10:54:15 to 11:33:50 Berlin, 2,376 s): the eye's border kicks to 3000 units
- 523,947 kicks, watch 958.3 s, step 2h. Check identical again. Deterministic: none of them parts within 300 units (they had not
  in v4, same grid and step), as it must be.
- Parted within 1000 units: 11.90 %; within 3000 units: 15.75 % (82,534 kicks). Of the whole eye: 0.729 % part between 95.8 s
  and 300 s, 0.266 % between 300 s and 958 s; not parted at 958 s: 57.91 % (kicks off the border counted as not parted, not
  recomputed). Slowest parting 958.12 s, at the end of the watch: the tail is still not finished.
- Merged t* (seconds, -1 = not parted within 958 s, float32, 3840 x 2160): scratchpad `deep/eye_t_3000.npy`.
- Fixed elapsed-time scale (`tools/fig13/watch_scale.py`): 0.3 s navy, 3 s blue, 20 s mid blue, 96 s light blue, 300 s green,
  958 s yellow. Viewer `tools/fig13/watch_viewer.py`, method from the ratio study (parent session's answer, 3 December 11:29):
  precomputed per position, fixed bar, read-only threshold of stored t*, words at most 4 a second; tested 1440 and 390 px,
  no errors, no overflow. Eye viewer and `eye-slow-border-4x.png` sent to the user.
- Green and yellow are 1 % of the eye and lie only on the border, in thin filaments and specks: the late partings are the kicks
  that brush past the regular islands.

## Run v5 (version 5, 10:00:18 to 12:40:20 Berlin, 9,593 s): three nested border windows, 300 units
- border1: centre (10.28625, 7.48875), width 1; 2,879 s. Not parted 49.75 %, median t* 42.4 s.
- border2: centre (9.93078125, 7.69552083), width 1/8 (most mixed block of border1, score 0.241); 3,258 s. Not parted 49.95 %,
  median t* 68.6 s.
- border3: centre (9.98546875, 7.68347656), width 1/64 (score 0.147); 3,377 s. Not parted 49.93 %, median t* 78.9 s.
- All three look like stripes: black bands between light-blue bands, thinner bands appearing at each level.
- The stored largest gap says most of that black is NOT regular. Among kicks not parted by 95.8 s, the median largest gap and
  its growth from 9.6 s to 95.8 s: eye 6.3e-4, x1.10 (regular: bounded); border1 2.7e-3, x2.06; border2 1.0e-2, x6.6;
  border3 2.5e-2, x16 (70 % grew more than 3 times). So deep on the border the black is mostly slow chaos still on its way to 0.1.
- Pictures `deep/png/border1-3.png` (fixed scale, 2 x 2 kicks per pixel) sent.

## Run t2 (notebook `fig-13-fractal-tail` v2, started 12:47:46 Berlin)
- Every second kick in each direction (1920 x 1080 sub-grid) of border3 and border2 that had not parted at 300 units:
  1,035,096 and 1,035,819 kicks, watched to 3000 units (958 s). Worst case about 4,500 s each; budget 2.6 h; border3 first.
- GPU quota at 12:45 Berlin: 89,468 s of 108,000 s used; resets 5 December 01:00 Berlin.

## Run t2 did not start (checked 14:49 to 14:55 Berlin, 3 December)
- Kaggle saved notebook `fig-13-fractal-tail` version 2 at 12:47:46, but never ran it. The status call answers `{}` (not RUNNING),
  the session output log is empty, the notebook's last run time is still 10:54 Berlin (t1), and the GPU quota is unchanged:
  89,468 s used, 0 reserved.
- Relaunch at 14:50:44 was refused: "Maximum batch GPU session count of 2 reached." The two slots are held by t2 v2 and by the
  ratio-study session's run 3 (`fig-13-ratio-study-maps` v3, saved 11:36 Berlin). That run also answers `{}`, and its notebook also shows no run after 05:43 Berlin.
  Inference: both runs sit in Kaggle's queue without a GPU and use no quota. They can be cancelled only on kaggle.com, because the API gives no session id.
- A watch (every 5 min) runs until either run starts or ends.

## Who holds the GPU slots (checked 16:44 to 16:55 Berlin, 3 December)
- Slot 1: the mother session ("Spirographs in momentum space") runs the ratio study, `fig-13-ratio-study-maps` version 3. It was saved at 11:36, waited in Kaggle's queue, and has been RUNNING since 15:20 Berlin (lastRunTime 14:20:02Z). Expected end about 17:50-18:00.
- Slot 2: t2 (`fig-13-fractal-tail` v2), queued since 12:47 (status `{}`, lastRunTime 09:54Z). No other notebook of the 20 latest is open.
- Quota is billed when a session ends; time_used stays frozen at 89,468 s while runs go. Ratio run 3 about 8,900 s plus t2 at most
  about 9,400 s (budget 2.6 h) is about 18,300 s, against 18,532 s left. It fits with little margin. No other GPU run is possible before the 5 December 01:00 refresh.
- Each t2 job (border3, then border2) writes its own files when it finishes, so if the run is cut short, the first window survives.
- 16:5x Berlin: messaged the mother session with these facts. I asked it to launch nothing on the GPU until t2 has finished, and to tell me before any launch.

## t2 running; the post-run toolkit is ready (3 December, 17:30 Berlin)
- t2 (`fig-13-fractal-tail` v2) left Kaggle's queue between 17:18 and 17:24 Berlin: status RUNNING at 17:24. The ratio study's run 3 also
  RUNNING. Expected t2 end at most 2.6 h after start, so by about 20:00 Berlin. A watch every 5 min runs until it ends.
- New `tools/fig13/fractal_deep_post.py`, written before the data and tested on stand-in data:
  - merge: tail into window on the 2x2 sub-grid, with checks (all tail kicks were unparted, on the sub-grid, cover every unparted
    sub-grid kick, none parts before 300 units);
  - shares: parted share against the watch;
  - unshear: the window on spin and fold axes. Each pixel takes the nearest stored kick's t*, with no blending, and there is a read-back test;
  - viewer: the slider page, built through watch_viewer.py;
  - filmdata: frames and data.json for the film, to be used only after the storyboard's yes.
- Self-test on the real border3 window (12.5 s; the stand-in tail times are random):
  - merge checks all true: 1,035,096 kicks;
  - unshear read-back: opaque, every inside pixel equals its stored colour (1.0), black share = never share = 0.2498.
- Fact: border3's parted kicks of v5 part only between 50.28 s and 95.7 s (none within 100 units = 31.9 s).

## More GPU: Kaggle, Colab (looked up 3 December, about 18:10 Berlin)
- GPU time left this week after ratio run 3 (8,886 s) and t2 (at most about 9,400 s): about 250 s. Kaggle renews 30 h on 5 December, 01:00 Berlin.
- Kaggle sells no GPU hours. Its own blog says that linking a Colab Pro or Pro+ subscription adds 15 or 30 GPU hours a week on Kaggle
  (kaggle.com/blog/level-up-your-compute-more-gpu-hours-on-kaggle-wit; called an experimental promotion; still to be confirmed on Kaggle's current pages).
- Google's colab-mcp (github.com/googlecolab/colab-mcp, README read): "bridging your local agent to a Colab session in the browser". The client
  must run locally on the user's device. It cannot work from this cloud session alone. It needs Claude Code on Numa's computer, with
  Colab open in his browser and the runtime set to T4 by hand.
- The kernel is portable: it writes to FIG13_OUT (default /kaggle/working) and counts the GPUs. A Colab T4 is one GPU, half the speed of
  Kaggle's two.

## Handover from the mother session (3 December, 18:25 Berlin)
- The mother session (ratio study) has finished. It is on main through PR #226 (11ca5dc2). It needs no GPU now or later, so the GPU agreement has ended.
- Numa's decision, as passed on by the mother: this work becomes its own subpage of Fig. 13, which clearly extends it and is linked from the Fig. 13 page.
  New files only; on the main page, only the link changes.
- A layout session (session_01DGmqipomDeAB6DKu4FipMC, branch fig13-page-layout) reorganises momentum-spirographs.html. It owns that file,
  including the link and a pointer paragraph at #zoom-title. Agreed path: public/simulations/fig13/fractal-time.html, with assets in
  public/simulations/fig13/fractal-time/. I do not edit momentum-spirographs.html. Nothing goes to main before Numa judges the pictures (handoff rule).
- Publishing, when Numa says yes: merge with the latest main, npm run build, test in a browser at 390 and 1440 px, open a PR and merge it by gh api REST,
  verify live, update docs/simulations/fig13-momentum-spirographs.md and tools/inventory.py. No file over 24 MB under public/.
- 18:43 Berlin, the layout session's reply: it merges first (after Numa's yes) and leaves the link out. In my own merge I add, in
  public/simulations/momentum-spirographs.html:
  - at the HTML comment "fractal-time subpage" after the "On this page" list: <li><a href="fig13/fractal-time.html">...</a></li>, placed after "The fractal" (#zoom-title);
  - a pointer paragraph at the end of the #zoom-title block.
  - My docs paragraph goes after the layout session's paragraph, at the end of docs/simulations/fig13-momentum-spirographs.md.
  - The layout session's own edits in that file: the .onpage list, .rat__* CSS and knob markup in #ratios, .station__films in #butterfly/#catch.
- Title: "When does the twin part?" may break the house rule "no question-and-answer format". Proposed instead: "The parting-time fractal". Numa decides.
- 19:14 Berlin, two of Numa's rules, as passed on by the mother session (both checked on main):
  (1) Subpage data and media go to Cloudflare R2 (bucket phyein-usul-runs, served under /r2/ by worker/r2.js, which allows data/fig13/...),
      never into the repository. The repository keeps only an index with each file's size and SHA-256, and the page checks every file
      against it (docs/kaggle-sims.md "The data in Cloudflare R2", docs/usul.md "The run store"; worked example
      notes/fig13/ratio-study/r2_store.py and public/scripts/fig13-ratios.js, PR #230).
  (2) Commits carry Numa's name only: no co-author line, no session link. Checked: all commits on this branch already follow this.

## Run t2 (notebook `fig-13-fractal-tail` v2): ran 17:22 to 18:49 Berlin (5,176 s), COMPLETE
- Check: 1,024 kicks, GPU = CPU, identical at all 3 thresholds (max step difference 0). Speed 5.254e8 pendulum steps a second on 2 T4.
- border3_tail3000: 1,035,096 kicks, 2,430 s. border2_tail3000: 1,035,819 kicks, 2,676 s. Downloaded to scratchpad kT2/.
- Merge (fractal_deep_post.py merge): every check true for both windows. No tail kick parts before 300 units.
  The 1920 x 1080 sub-grid of each window, parted share within each watch:

  | window | 100 units (31.9 s) | 300 (95.8 s) | 1000 (319 s) | 3000 (958 s) | not parted at 958 s |
  |---|---|---|---|---|---|
  | border3 | 0 % | 50.08 % | 87.26 % | 90.74 % | 9.26 % |
  | border2 | 0.55 % | 50.05 % | 79.12 % | 82.44 % | 17.56 % |

  Of the kicks not parted at 300 units: border3 74.5 % part by 1000 units, 7.0 % more by 3000, and 18.5 % still not.
  border2: 58.2 %, 6.6 % and 35.2 %. The slowest are 954.4 s and 958.26 s.
- Viewers watch-border3.html and watch-border2.html (scratchpad deep/): one kick per pixel, 1920 x 1080, lossless WebP, 6 watches.
  Read-back of all 12 frames: opaque, every pixel identical to the colour of its stored t* (max difference 0 of 255), and the black share
  equals the not-parted share at every watch (scratchpad deep/readback_borders.json). Chromium at 1440 and 390 px: no errors, no horizontal scroll.
- watch_viewer.py: frames are now lossless WebP, and build() takes k (kicks per pixel side).
- What the pictures show: at 958 s the black that is left is a few smooth bands. The latest partings (green, then yellow) sit right at their edges,
  so t* rises steeply towards the bands. Inside the earlier black stripes, almost every kick parts between 96 and 319 s (light blue to green).


## Moved out of CLAUDE.md (3 December 2026, 22:00 Berlin)
Numa asked for this judgement to be written "into memory". It was put into CLAUDE.md on this branch. The mother session, with Numa's yes, asked to keep it out of CLAUDE.md, because CLAUDE.md binds every session. It goes there only if Numa approves it. Text as it stood:

### Subagents and workflows: what they cost here (judged 3 December 2026, Fig. 13 fractal session)
- Verdict: mostly waste. Two fan-outs while the user waited for pictures:
  - Kernel review, 3 agents, about 0.2 million tokens, 7 minutes: no blocking bug; two small guards and one real-compiler check.
    A 2-minute simulator smoke test plus one reviewer would have given the same.
  - Groundwork, 5 agents, about 0.96 million tokens, 31 minutes: 1 of 4 notes finished (useful: the map's twin of a regular kick
    never parts). The other 3 died on the usage limit, and the limit then stopped the whole session for over 2 hours.
    The colour agent produced nothing; the colour fix was done in the main thread in 2 minutes.
- Rules from this: the picture the user waits for comes first, in the main thread. At most one background agent, only for reading
  or a side question, never several in parallel. No multi-agent workflow unless the user asks for one in those words. Before any
  fan-out, estimate its tokens against what is left.

## Run s1, the leaf at 91.06 J (fig-13-fractal-tail v3, 21:49 to 22:26 Berlin): COMPLETE, see leaf.md Result 3
- Downloaded to scratchpad kS1/. GPU time used about 2,230 s, so about 2,200 s are left until the 5 December 01:00 refresh.

## 4 December 2026, after midnight (Berlin)
- Numa asked for three things: (1) a shared GitHub channel and the findings sent to the ratio-study (mother) session, (2) a renewed
  explanation of how the kick map sits inside the sheet, and why "leaf", (3) an explainer film (MP4), storyboard first, as a director.
  The organising (layout) session is not to be messaged for now.
- (1) Done: branch `fig13-channel`, folder notes/fig13/channel/ (README with rules, 2026-12-04-fractal-time-findings.md), commit 90d58c39;
  one message to the mother pointing there.
- (3) The storyboard is notes/fig13/fractal-time/deep/film-sheet-storyboard.md (16 scenes, about 147 s). Waiting for Numa's yes before
  building (handoff rule).
- GPU: about 2,200 s left until 5 December 01:00 Berlin; the film needs none (the sheet exists; the examples run on the CPU).

## The film "One line of a larger picture" (4 December 2026, built after Numa's yes)
- Page tools/fig13/gift/fractal-sheet.html (16 scenes, 148 s), data from tools/fig13/film_sheet_data.py, which reads the eye t* and Kaggle
  run s1. Its assets (data.json, map.webp, sheet.webp, spine.webp) are in tools/fig13/gift/fractal-sheet/, a git-ignored link to the
  scratchpad; they go to R2 with an index, like the MP4.
- Computed facts the film states:
  - E = 91.06 J; twelve kicks on the half of the ellipse inside the eye picture (p₂ from −2.94 to 7.77), with energies equal to 1e-9.
  - Example kick (−11.589, −0.901): t* = 3.00 s; the stored map pixel gives 2.96 s.
  - Energy drift 3.7e-7 J in 10 s.
  - Mirror: the backward run, flipped, equals the forward run exactly (0 rad). The RK4 step itself keeps the symmetry bit for bit.
  - Line against map: same verdict for 99.7 % of 1,614 kicks. Black regions of the leaf mirror-matched 99.2 %; t* itself is mirror-identical
    at only 4.0 % of points (t* is a forward-time quantity).
  - The island on the line is up to 0.17 rad wide.
  - Calm strobe example (0, 0, p₁, −6.2) never parts within 958 s, and its 460 dots form a closed loop. The restless example (θ₂ = 1.6, p₂ = 0)
    parts at 11.9 s, and its 464 dots spread over the sea.
- Bugs met and fixed: a backward step count came out negative, so the run never moved; and on the full ellipse some kicks lay outside the eye
  picture (p₁ down to −15.6).

- 22:10 Berlin: the ratio session stored the old 141 s Kaggle film in R2 (data/fig13/fractal-time/2026-12-03/kaggle-run/fractal-time.mp4, 67,706,177 B). I checked it again (SHA-256 matches) and indexed it in notes/fig13/fractal-time/kaggle-run-r2-index.json. Rule: this branch goes to main by squash merge only, because its history carries about 87 MB of MP4.
- 22:20 Berlin: film rendered: 148.0 s, 1080 x 1920, 4,440 frames, 17.9 MB, no script errors, every film check passing. Stored in R2 with its
  four assets under data/fig13/fractal-time/2026-12-04/film-sheet/; index notes/fig13/fractal-time/deep/media/film-sheet-r2-index.json.
  R2 sends no CORS header, so ?assets=<R2 URL> works only when the page is served from phyeinusul.com; locally it reads the linked folder.

## Rule from Numa (5 December 2026)
- Before any workflow or multi-agent fan-out: show Numa the whole plan (each agent's task, how many agents, what they write, rough cost)
  and wait for his yes. A second workflow ("fig13-big-space", 10 agents) was refused by the session's auto-mode permission check
  ("Destructive or Unwanted Actions") while the first plot workflow (wf_840a7216-291, 12 agents) was still running.

## Live browser computation of the parting-time map (5 December 2026, Numa: "in-live browser computation ... hybrid ... shall not be rolled out")
- Aim: a local prototype page (not on the site, not on main) that shows the stored 64-bit pictures and computes finer windows live on the
  reader's GPU (WebGPU), progressively, with an on-page proof against the stored values. File: tools/fig13/gift/fractal-live.html (planned).
- Problem: WebGPU has only 32-bit floats. Tests in notes/fig13/live/ (numba on the CPU, 2,000 random pixels each, results in the .json beside):
  - plain 32-bit RK4: 51 % same verdict on the eye at 100 units (88 % parted against 40 %). Useless.
  - 64-bit state, 32-bit forces: 71 %. Useless.
  - "delta" method: the twin carried as delta = twin - main, its forces f(s+delta) - f(s) written without subtracting nearly equal numbers
    (sin(x+d) - sin x = 2 cos(x+d/2) sin(d/2), telescoped quotients and products). Eye at 100 units: 100 % same verdict, 87.6 % identical step.
    Border window 3 (1/64 wide) at 300 units: main forces 32-bit 96.1 %; main forces 64-bit and delta 32-bit 99.65 %; both 64-bit 100 %
    identical (the delta form itself is exact).
  - Decision: main motion in double-single (float32 pairs, about 14 digits, own sine and cosine), delta in plain float32.
- WebGPU works in headless Chromium here with --enable-unsafe-webgpu on a localhost page (adapter swiftshader).
- Built (5 December): tools/fig13/gift/fractal-live.html and tools/fig13/live_data.py (stored layer: eye, border1-3 at 300 units, every
  second kick of the 4K grids, int32 steps, in tools/fig13/gift/fractal-live/, a git-ignored link to scratchpad/live/).
  - WGSL: main motion in double-single with its own sine and cosine (reduction by pi/2 in three parts, series), twin as a 32-bit offset with
    the cancellation-free difference forces; trig of the main motion is passed to the offset's forces.
  - Proof on the page: self-test of the arithmetic (sin, cos 2e-15; product, quotient 4e-15 against JavaScript 64-bit); a "prove" button
    runs 256 stored kicks of the view on the GPU and in 64-bit JavaScript (same operations as the CUDA kernel, constants A = 4/3,
    B = 1/3, C = 1/2, U1 = 14.700000000000001, U2 = 4.9, threshold 0.1**2); the probe reads its pixel back (alpha first).
  - Measured in headless Chromium (software GPU SwiftShader), border window 3, watch 300 units, 256 kicks: GPU vs stored same verdict
    256/256, identical step 240/256, largest gap 3 steps; JavaScript vs stored 256/256 identical. Speed on SwiftShader about 1 million
    pendulum steps a second (a real GPU is far faster; not measurable here).
  - Test server: python3 -m http.server 8791 from the repository root; tests in scratchpad/livetest/*.cjs.
- 02:45 Berlin check (waker): both sweeps RUNNING (lam48 in fig-13-fractal-tail, mu48 in fig-13-fractal-time); Kaggle shows no log until a run ends. Next checks 04:00 and 05:30 Berlin.

## Organised and handed on (5 December 2026, 02:30–03:30 Berlin)
- Everything that lived only in the scratchpad is in R2: 23 groups, every file read back by SHA-256. Indexes are in notes/fig13/runs/r2/.
  - The groups: Kaggle runs A1, A2, ft1, v3, v4, v5, s1, t1, t2; the derived arrays, including eye_t_3000 and border2/3_t3000; the
    pictures, including 157 that were missing (pictures-misc).
  - Inventory: notes/fig13/RUNS.md. Gallery: notes/fig13/PLOTS.md (325 items, written by notes/fig13/runs/gallery.py).
- Live page: the watch now runs to 3000 units (958 s) by default.
  - The stored layer merges the tail runs; live computation runs in two stages, the second continuing the undecided pixels next to
    parted ones, by the t1/t2 rule.
  - At 958 s on 32 stored border3 kicks: GPU vs stored same verdict 32/32, at most 2 steps apart; JavaScript 32/32 identical.
- Sweep processing tools/fig13/sweep_post.py, tested on real low-resolution frames (paint read-back identical).
- New session for the big-space plots: session_01DGmqiqQw4gA9VCdrUa4Zv5, "Fig. 13 big-space plots: the Christmas trees in 3-D", brief
  notes/fig13/bigstructure/BRIEF.md. First job: the 3-D energy stack on whole rings to 200 J and beyond, at 958 s, flipped, CPU preview
  first.
- 04:00–04:45 Berlin: sweeps lam48 (03:42) and mu48 (03:39) COMPLETE, 96/96 frames each, GPU = CPU identical on 256 starts per kind;
  stored (runs/r2/kaggle-lam48.json, kaggle-mu48.json), 192 frames painted with read-back all identical, MP4s and 3-D stacks
  (runs/r2/sweeps-pictures.json). Smooth film tools/fig13/sweep_film.py (60 fps, smootherstep as manimlib's "smooth", cross-fade
  between computed shapes, red variant of the scale at Numa's request): runs/r2/sweeps-films.json.
- Live page at 958 s, tested in headless Chromium (SwiftShader): zoom x128 on border3 computed live, pinned kick step 94758 = 64-bit
  Python step 94758; second stage tested where late and early partings mix (576 kicks, 130 s): green kicks appear where stage 1 left
  black. Screenshots runs/r2/live-tests-958.json. This session's work is finished; the big-space plots continue in
  session_01DGmqiqQw4gA9VCdrUa4Zv5.
- 05:45 Berlin, Numa's reporting order (passed on by the daughter session): everything runs on Kaggle and is saved; when all is done the
  daughter reports to this session, and this session reports everything to the organiser session "Fig. 13 page: organise and present
  everything, lose nothing" (session_01DGmqipomDeAB6DKu4FipMC). This replaces the earlier "do not message the organiser" for that final report.
  Daughter's finding: the four trunks of the ring stack sit at phi = 60, 120, 240, 300 deg, the separatrix of the gravity-free pendulum.

## 5 December, evening: run 'one' (fig-13-fractal-tail v5)
- Fact: its output cannot be downloaded any more. The plots session reused `fig-13-fractal-tail` for z1, z2, z3 (v6–v8); Kaggle's
  ListKernelSessionOutput returns only the latest version's files (z3); passing a version number is ignored (tried two field names).
- Lesson: download and store a run's outputs before anyone pushes a new version of the same notebook; give each run family its own slug.
- The CPU copy (same kernel's cpu_frame, same grids) is in R2 (`notes/fig13/runs/r2/one-cpu.json`). Rerun proposed on a new slug
  `fig-13-one`, waiting for Numa's yes. GPU used this week at 18:50 Berlin: 28,023 s of 108,000 s (resets 12 Dec 01:00 Berlin).
- New skills read (chaos-computation, fractal-measurement, fractal-plots, fractal-geometry-theory); the plots session already measured the
  uncertainty exponent on z3: alpha 0.44-0.64, D = 2 - alpha about 1.5 (`RUNS.md` row z3).
- 6 Dec 01:05-01:08 Berlin: 'one' rerun on its own notebook `fig-13-one` v1 (166 s, two T4). Same as the CPU copy on 1,036,799 of
  1,036,800 starts; one kick start parts one step earlier (rounding at the 0.1 crossing). Stored: `runs/r2/kaggle-one.json`,
  comparison `runs/one/kaggle-vs-cpu.json` (tools/fig13/one_compare.py). Open item closed.
