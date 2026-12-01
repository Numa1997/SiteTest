---
name: film-check-and-render
description: Check, inspect and render an explanatory film or animation built as an HTML page - run its own numeric checks, catch script errors, save still frames, lay them out as contact sheets to look at every scene, render every frame with headless Chromium and encode an MP4 with ffmpeg. Use whenever a canvas or HTML animation must be tested, turned into a video, sent to someone, or published, or when a film shows a blank screen, will not start, or times out. Includes the scripts check_film.cjs, contact_sheet.py and render_film.cjs.
compatibility: Node with Playwright and Chromium, ffmpeg, Python with Pillow.
---

# Checking and rendering a film

A film is only sent after three things: its own checks pass, every scene has been looked at in a still, and the video exists
with the right length. Each step takes seconds or minutes; skipping one costs a round with the viewer.

## What a film page must provide

- `window.__ready = true` once pictures, fonts and precomputed data are loaded.
- `window.FILM.frames()`: the number of frames. `window.FILM.scenes`: `{ name: [firstFrame, endFrame] }`.
- `window.renderFrame(f)`: draw frame f correctly whatever was drawn before.
- `window.FILM.checks()`: `[{ name, pass, value }]`, one per claim the film makes: a matrix equals its closed form, energy is
  kept, two things that should part do part, every scene has time to be read.
- With `?film=1` it draws only on request; without it, it plays by itself.

## Commands

Serve the folder holding the film (and its fonts and data) over HTTP and leave it running:

```bash
nohup python3 -m http.server 8766 >/dev/null 2>&1 &
node scripts/check_film.cjs http://localhost:8766/NAME.html OUT/stills 60 250 450 ...    # checks, scene table, stills
python3 scripts/contact_sheet.py OUT/stills OUT/sheet 7                                  # sheet_1.jpg, sheet_2.jpg, ...
node scripts/render_film.cjs http://localhost:8766/NAME.html OUT/frames --mp4 OUT/NAME.mp4   # in the background
```

Choose one still near the middle of every scene (the check prints each scene's middle frame) and one at each busy moment.
Read every contact sheet as an image; then read two or three stills at full size where text is small. Render options:
`--size 1920x1080` for a landscape film, `--frames 0,30,60` for a few, `--scale 2` for crisp stills. The encoder is libx264,
quality 18, yuv420p, 30 fps, index at the front; about 20 MB a minute for a busy picture, 4 MB a minute for a sparse one.
A web page should not carry a video above 24 MB: publish the live page instead, which is also sharper.

## What to look for in the stills

Text over text; a label under a window; a caption cut off; an edge of a picture showing; a colour seam; anything unreadable at
phone size; arrows too small to read as arrows; a "first instant" that has already passed when the still is taken.

## Traps met so far

- A `//` comment pasted into the middle of a long line silently removed the rest of the line: the picture stopped loading,
  with no error. Comments go on their own line.
- A function named `top` stopped the film before its first frame ("Identifier 'top' has already been declared"). The browser
  owns `top`, `parent`, `name`, `status`, `length`, `origin`, `history`, `screen`. If a check times out waiting for `__ready`,
  load the page and print its first `pageerror`.
- A test clicked before the page had loaded: wait for `__ready`.
- Typeset formulas measured before every KaTeX font had loaded came out about 7 % too narrow, and wide ones were cut off.
  Measure each formula when it is shown (`offsetWidth`, which ignores transforms), put it in its own inline-block box, centre
  the box and shrink the box itself; then check every step at three moments that no formula leaves its panel.
- A label at a fixed place ended up under an inset window: attach labels to what they name.
- A caption claim came from looking at a picture; measured, it was different. Measure, then write.

## Delivering

Send the MP4 with a short list: what was checked (quote the checks), what was not (usually the pace, which stills cannot show),
and what the viewer may want changed. Put nothing on a public site until the viewer has judged the film.
