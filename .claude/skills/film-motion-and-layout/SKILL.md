---
name: film-motion-and-layout
description: The visual rules for a short explanatory film or animation drawn in an HTML canvas - stage size, type, colours, slow-in slow-out easing, camera moves, drawing a picture through a changing 2x2 matrix, piling up thousands of dots, labels, an example window, and simulations played at the right speed. Use whenever an animation looks jerky, cluttered, unreadable on a phone or mechanical, or when building or revising any canvas animation, explainer film or animated figure. Works with explainer-film, film-storyboard and linear-map-animation when installed.
---

# Motion and layout for explanatory films

The films that were liked had one look: dark, calm, every move slow at both ends, text large enough for a phone, and nothing
drawn that the caption does not talk about.

## The stage

Portrait, 1080 by 1920 CSS pixels, scaled to the screen by one transform. 30 frames a second.

| Part | Place | Type |
|---|---|---|
| Film title | left 40, top 40 | Instrument Serif 62 px |
| Picture (canvas) | left 28, top 150, 1024 by 1024 | labels IBM Plex Mono 24 to 30 px on a dark plate |
| Caption kicker | left 42, top 1206 | IBM Plex Mono 22 px, letter-spacing 0.14 em, accent colour |
| Caption title | under the kicker | Instrument Serif 60 px |
| Caption sentence | under the title | IBM Plex Sans 33 px, line height 1.42 |
| Readout | left 42, top 1690 | IBM Plex Mono 27 px, at most two lines |

The fonts and their licences are in `assets/fonts/`. A landscape film (1920 by 1080) puts the picture left and the caption
column right, with the same sizes. A canvas may be split: real objects in the top 640 px, the abstract picture below, with
a thin rule between, so the viewer sees cause and point at once.

Colours (night): background `#140d10`, ink `#f5f1ea`, second ink `#d9cdc4`, muted `#b9a59b`, accent rose `#e2a2aa`, a second
voice (a twin, a special line) pale blue `#8ce6ff`, a third gold `#ffd27a`, reference curves white. Fill the canvas with the
darkest colour of any picture drawn on it, so no edge shows when that picture moves.

## Easing and the clock

```js
const ease = u => { u = Math.min(1, Math.max(0, u)); return u*u*u*(u*(6*u - 15) + 10); };   // smootherstep
const sec  = (scene, f) => (f - START[scene]) / 30;                                         // seconds into a scene
const ramp = (scene, f, t0, dur) => ease((sec(scene, f) - t0) / dur);                       // 0 -> 1
```

Everything that moves is `lerp(a, b, ramp(...))`. Appear and later leave: `ramp(A, f, ...) * (1 - ramp(B, f, ...))`.
Chain camera moves on one variable, each line starting from where the last ended:

```js
let h = 7.2;
h = lerp(h, 16, ramp('fill', f, 6.4, 6.2));
h = lerp(h, 9.5, ramp('pupil', f, 0.3, 2.2));
```

Start a scene's main motion 0.3 to 1.6 s after the scene begins (the caption rises first); end it 1.5 s before the scene ends.
A move takes 1.5 to 6 s. Captions rise in line after line (0.7 s each, 0.28 s apart, 22 px upwards) and fade out in the last
0.45 s of their scene.

## Drawing through a matrix

Keep one 2 by 2 matrix `M` and one scale `S` (px per unit) for the frame:

```js
const scr = (x, y) => [W/2 + S*(M[0][0]*x + M[0][1]*y),  W/2 - S*(M[1][0]*x + M[1][1]*y)];   // y up
```

Every curve, axis, grid line, point and label goes through `scr`. An image covering x in ±hx, y in ±hy:

```js
const kx = 2*hx/img.width, ky = 2*hy/img.height;
g.setTransform(S*M[0][0]*kx, -S*M[1][0]*kx, -S*M[0][1]*ky, S*M[1][1]*ky,
               W/2 + S*(-M[0][0]*hx + M[0][1]*hy),  W/2 - S*(-M[1][0]*hx + M[1][1]*hy));
g.drawImage(img, 0, 0);
```

A faint grid of the original axes makes any linear move visible; without it the eye sees only a picture changing. Labels of
axes ride on their axis (`scr` of a point on it) so a move carries them along. For how to split a transformation into moves,
see the skill linear-map-animation.

## Many marks

Read mark colours from the stored picture once (offscreen canvas, `getImageData`), choose positions with a seeded generator so
every render is identical, keep them in a typed array, draw them onto an offscreen canvas adding only new ones each frame, and
rebuild from zero if the frame number goes backwards. Grow the count as `n0 * exp(k t)`, the last mark about 2 s before the
scene ends, then crossfade to the whole picture over 2 s. Give dark marks a floor of brightness or half of them vanish.
First show a dozen one by one with a soft expanding ring each, so the viewer knows what one mark is.

## Example window, labels

The object appears large first, then moves into a window of at least 400 px in a free corner. Its recent path is a fading trail
(the last 1.4 s, 28 segments). A compared copy (a twin) is drawn first in the second voice colour so the main one lies on top.
Labels: mono text on `rgba(20,13,16,.78)`, attached to the point they name, clamped inside the canvas, fading with their object.

## Simulations

Integrate at start, store states 240 times a second, interpolate by time; a frame then never depends on the one before.
Play at real speed or a little slower (0.8 to 0.95); slower (0.2 to 0.5) only to show a first instant, with a faint ghost of the
starting position so the viewer can see what did not move. See the skill physics-in-films.
