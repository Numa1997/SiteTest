---
name: explainer-film
description: Make an explanatory animation (an "explainer film", as long as understanding needs, captioned, no sound) that teaches one idea in physics, mathematics or data, as a live HTML page that is also rendered to an MP4. Use this skill whenever the user asks for an animation, a film, a video, a clip, a "small cute video", an animated explanation, or says "animate this", "show how it is built", "make a film of this figure", "explain it in an animation", or wants a picture transformed, populated or zoomed step by step, even if they do not use the word film. Also use it to revise or extend an existing film made this way.
compatibility: Needs a browser that can be driven from a script (Node with Playwright and Chromium) to check and render, ffmpeg to encode, and Python with Pillow for contact sheets. Without them the film page still works when opened in a browser; say which steps could not be run.
---

# Explainer film

A film here is one HTML page that can draw any frame on request, plus an MP4 rendered from it. It teaches one idea to someone
who has not seen it before. The viewer watches on a phone and cannot pause to ask. Length and the number of scenes are free (Numa,
7 December 2026): what matters is that every scene is understood, so add scenes wherever a step would otherwise be skipped.

The films that were liked had three things in common, and everything below serves them:

1. **Every number on screen is true.** It is computed in the page or read from stored data, and a check proves it.
2. **One new thing per scene**, said in one sentence, with time to read it.
3. **Nothing jerks.** Every move starts slowly and ends slowly.

Start from the bundled template. It already runs, has the stage, captions, timeline, camera and checks, and it is much
cheaper to change a working film than to write one.

## The other skills of this family

If installed, read the one that matches the step you are on; each also works alone.

- `film-storyboard`: the order of scenes, captions, timing, two worked examples.
- `film-motion-and-layout`: stage, type, colours, easing, camera, drawing through a matrix, many marks.
- `film-check-and-render`: the checks, contact sheets, rendering, and the traps met so far.
- `linear-map-animation`: straightening a tilted picture with an exact, invertible shear, stretch and turn.
- `physics-in-films`: integrating the motion in the page, twins, gravity off and on, checks.
- `double-pendulum-momentum-map`: the subject of the model films, with every number checked.
- `skill-transfer-bundle`: handing skills and files over for another session to install.

## The order of work

Do these in order. Each step ends with something you can show.

### 1. Understand before drawing

Write down, in plain sentences, the answers to these. If you cannot, read the code, the data and the sources until you can.

- What is one point, one mark, one curve on the picture? What experiment or object does it stand for?
- What are the axes? What unit?
- What decides the colour or the position of a mark? Which formula, which stored value?
- What is the surprising shape, and what causes it?
- If a transformation is shown: its exact formula, its parameters, where each number comes from, and its inverse.

Then get the numbers. Compute them (in the page, in a script, or with a symbolic tool) or read them from the stored data.
Do not estimate a number by looking at a picture, and do not write a number from memory. A film states things flatly, with no
room for "about" or "probably", so a wrong number in a film is worse than a wrong number in a text.

### 2. Write the storyboard

A table, one row per scene: what is on screen, what moves, the caption (kicker, title, one sentence), the seconds, and the
number shown in the readout. Read `references/storyboard.md` for the teaching order, the caption grammar, the timing table and
a complete worked example. Show the storyboard to the user if they asked to approve it; otherwise go on.

### 3. Build from the template

Copy `assets/film-template.html`, and the folder `assets/fonts` next to it, to the film's place (in the Phyein Usul repository,
Numa1997/SiteTest: `tools/<figure>/gift/<name>.html`, where the site's fonts are used instead).
Keep the part marked KEEP. Replace the part marked REPLACE: the scene list, the data, and the drawing of each scene.
Read `references/motion-and-layout.md` before you draw: it has the stage geometry, the type sizes, the easing rules, the camera,
and the formulas for drawing a picture through a changing linear map.

Three rules of construction that make the rest possible:

- **A frame depends only on its number.** `renderFrame(f)` must draw frame f correctly whatever was drawn before, because
  the renderer and the player jump around. Precompute simulations at start and index them by time. If you accumulate
  something (dots piling up), be able to rebuild it from zero.
- **Every motion is `ramp(scene, f, start, duration)`**, an eased 0 to 1. No motion is written as raw frame arithmetic.
- **The film proves itself.** Fill `FILM.checks()` with one entry per claim: a matrix equals its closed form, energy is
  conserved by the integrator, two things that should part do part. The check script prints them.

### 4. Check before rendering

Run `scripts/check_film.cjs` (see `references/checks-and-render.md`). It loads the film, prints the checks and the scene table,
reports script errors, and saves the still frames you name. Then make a contact sheet with `scripts/contact_sheet.py` and
look at it: one frame near the middle of every scene, plus the busiest moments.

Look for: text over text, a label under a window, a caption cut off, a picture edge showing, a colour seam, something
unreadably small on a phone. Fix and repeat. This costs seconds; a full render costs minutes.

### 5. Render and deliver

Run `scripts/render_film.cjs ... --mp4 NAME.mp4`. Send the MP4. Say plainly what you checked and what you did not: if you
looked only at still frames, say that the pace is the user's to judge. List what they may want changed (length, the slowest
scenes, anything simplified).

### 6. Only after the user says it is good

Add it where the user keeps their films (in the Phyein Usul repository: the list in `tools/fig13/gift/film_page.py`, then
`publish_films.py`), write what the page now shows into the docs of that page, and update the notes. A film the user has not judged stays off the site.

## Rules of motion, text and honesty

These are short because the references explain them; they are here so you never have to open a file to remember them.

- Ease every move with smootherstep, `u*u*u*(u*(6u-15)+10)`. Linear motion reads as mechanical and sudden motion as a mistake.
- A camera move, a transformation or a fade takes 1.5 to 6 seconds. A caption gets 0.7 s to rise in and is fully readable for
  at least 4 seconds. A scene lasts at least a quarter of a second per word of its sentence, plus 1.5 s (the film that set this
  standard reads at that pace); the template's checks test it.
- Captions: a mono kicker with the scene number, a serif title of at most six words, one sentence in plain words.
  The sentence says what the viewer is looking at now, never what is coming.
- One readout line or two under the caption carries the live number: the matrix at this instant, the time, the count.
  It changes smoothly with the picture, so the viewer sees the formula move.
- Show an example before the many. One strike with its pendulum, then twelve dots one by one, then thousands.
  The viewer must know what one dot is before the dots multiply.
- When a picture is transformed, transform everything drawn on it with the same matrix: grid, curves, axes, labels.
  A grid makes a shear visible; without it the eye sees only a picture changing.
- A transformation that can be undone is shown undone at the end. It proves nothing was lost, and it returns the viewer to
  the picture they know.
- Use the house design: titles Instrument Serif, text IBM Plex Sans, labels IBM Plex Mono, the night palette of the template.
  Do not introduce a font or a colour that the template does not have without a reason you can state.
- No sound unless asked. No invented data. No "approximately" for a number you could compute.

## What went wrong before, so you can skip it

- A `//` comment added in the middle of a long line silently removed the rest of the line (the picture stopped loading, no
  error). Put comments on their own line.
- A label was drawn at a fixed place and ended up under an inset window. Let labels ride on the thing they name
  (`scr()` of a point on the axis), and clamp them to the stage.
- The panel behind a picture had a slightly different dark than the picture's own dark, so the picture's edge showed when it
  turned. Fill the stage with the picture's darkest colour.
- An inset that shows the example was too small to read on a phone. An example window is at least 400 px of the 1080.
- A test clicked before the picture had loaded. Wait for `window.__ready`.
- A function named `top` stopped the whole film before its first frame ("Identifier 'top' has already been declared"): the
  browser already owns `top`, `parent`, `name`, `status`, `length`, `origin`, `history`, `screen`. Give drawing functions
  names like `drawTop`. If a check times out waiting for `__ready`, open the page and read its first script error.
- A claim in a caption came from looking at a picture ("starts at roughly 20 J"). Measured, it was 12 to 16 J. Measure first.

## Files

- `assets/film-template.html`: the working starting point. Read its comments.
- `references/storyboard.md`: how to plan the story; the worked example "Why the map is an eye".
- `references/motion-and-layout.md`: stage, type, colour, easing, camera, drawing through a matrix, dots, labels.
- `references/checks-and-render.md`: the commands, what to check, the encoder settings, sizes.
- `scripts/check_film.cjs`, `scripts/contact_sheet.py`, `scripts/render_film.cjs`.
- `assets/example-eye/eye.html` with `chaos-sheet-fine.webp`: the finished film "Why the map is an eye" (129.5 s, 16 scenes, 22 checks).
  Read it as the model for a real film: simulations precomputed and indexed by time, dots read from a stored picture, a linear map
  animated in three moves, its own checks. It runs from inside the skill folder.
- `assets/fonts/`: the three house fonts (Instrument Serif, IBM Plex Sans, IBM Plex Mono) with their SIL Open Font Licences.
