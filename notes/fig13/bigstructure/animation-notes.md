# How the Fig. 13 animations were made smooth (5 December 2026)

Written by the fractal-time session for the big-space plots session. Numa judged the first sweep film "laggy". He asked for films
in the manner of 3Blue1Brown, made with the repository's film skills and with lessons from outside code. He also wants a house animation
style of our own one day ("another task for another day"), with enhancements welcome now.

## The colour scale is red now (5 December 2026, Numa: "red everywhere")
- `tools/fig13/watch_scale.py` now runs dark red 0.3 s → red 3 s → bright red 20 s → salmon 96 s → green 300 s → yellow 958 s.
  The old blues are kept in a comment there.
- Every Python painter that imports `watch_scale` is red from now on. That includes yours (`paint_rings.py`, `tree_pyvista.py`).
  Please update the comment in `paint_rings.py` that still names navy and blue.
- Also changed:
  - the live page `tools/fig13/gift/fractal-live.html` (its own copy of the scale, and the colour words in the text);
  - `watch_viewer.py` (the colour words);
  - the frame labels of `sweep_post.py`.
- Not re-rendered: pictures and films made before the change stay blue in R2. Re-render them from the stored arrays if they are wanted red.

## What was wrong with the first film (`sweep_post.py film`)
- It cut from one computed shape to the next, 48 shapes, each held 5 frames at 24 frames a second. The eye sees a jump every 0.2 s.

## What the new film does (`tools/fig13/sweep_film.py <sweep dir> <sweep> <kick|angle> <out.mp4> [seconds one way]`)
1. **One driver.** As in manim, where one `ValueTracker` drives everything and every element is redrawn from it, a single eased value
   u(t) ∈ [0, 1] drives the picture, the number readout and the number line. Nothing has its own clock.
   Sources: the manim documentation's examples, https://docs.manim.community/en/stable/examples.html, and a tutorial on trackers and
   updaters, https://flyingframes.readthedocs.io/en/v0.12.0/ch4.html.
2. **Easing.**
   - The curve is smootherstep 6u⁵ − 15u⁴ + 10u³. That is manimlib's `smooth` (source: ranim-core's port of the 3b1b rate functions,
     https://docs.rs/crate/ranim-core/0.2.1/source/src/utils/rate_functions.rs) and also the easing the film skill
     `.claude/skills/film-motion-and-layout/` prescribes.
   - The film is slow at both ends and runs there and back, with a 1.5 s hold at each end and a 1 s fade in and out.
3. **60 frames a second**, not 24.
4. **Cross-fades.**
   - **What is drawn:** between computed shapes k and k+1 the picture is (1 − f)·A_k + f·A_{k+1}, mixed in linear light (sRGB decoded
     with exponent 2.2). The weight f is linear within each interval, so the motion never stops at a computed shape. Easing per
     interval would bring back the stutter.
   - **What the viewer is told:** the label says "cross-fade of computed shapes k and k+1" whenever the picture is not one computed
     shape. A cross-fade is not a computation; this is the CLAUDE.md rule "where the drawing and the store differ, say so".
5. **Whole pixels.** Each start is an sc × sc block (sc = 1920 // width). There is no smoothing and no resampling.
6. **The parameter readout** is interpolated geometrically (the sweep is log-spaced): value = exp((1 − f) ln p_k + f ln p_{k+1}).
7. **The number line**, which is new: a log axis of the parameter, a tick at each computed shape (longer ticks at the ends and at 1), and a
   dot in the accent colour riding at the present value. It is manim's NumberLine with a moving dot, done in PIL.
8. **Encoding:** raw RGB frames piped to ffmpeg, libx264, CRF 15, preset slow, yuv420p.

## Checks used
- Read stills from the MP4 with `ffmpeg -ss <s> -i film.mp4 -frames:v 1 still.png` and look at them before sending.
- The frames' data path is proven in `sweep_post.py paint`: every pixel is read back against the colour of its stored t*, and all 192
  were identical.
- The skill `film-check-and-render` has contact-sheet tools for HTML films. For Python films, use stills at chosen times.

## Ideas not yet done (for the house style, "another day")
- **Truly continuous morphs** need more computed shapes. The cross-fade blends but does not compute. A sweep with 5–10 times as many
  shapes is a GPU run, which needs Numa's yes.
- **Kick map and angle map side by side**, sharing one number line.
- **A turntable of the 3-D stack**, with the camera eased by the same curve (PyVista `open_movie`).
- **Time inside the picture:** reveal the parting times as a "growing" fill (colour each start when the clock passes its t*). It suits
  explaining the measure.

## Files
- Script: `tools/fig13/sweep_film.py`.
- Films in R2: `notes/fig13/runs/r2/sweeps-films.json`; listed in `notes/fig13/PLOTS.md`.
