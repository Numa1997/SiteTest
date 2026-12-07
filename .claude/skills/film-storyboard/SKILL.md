---
name: film-storyboard
description: Plan the story of a short explanatory film or animation before any drawing - the order of scenes, the captions, the timing and the one number each scene shows. Use whenever an animation, explainer film, video or animated figure is being planned, revised, judged as confusing, too fast or too slow, or when the user asks "what should the animation show", "storyboard this", "explain it step by step in a film", or complains they do not understand what a film shows. Works with the skill explainer-film when that is installed.
---

# Storyboarding an explanatory film

A viewer can hold one new thing at a time, cannot stop the film to ask, and reads on a phone. The storyboard is where a film
is made clear or confusing; drawing cannot repair a story told in the wrong order.

## First, prove you understand the subject

Before writing a scene, write one plain sentence for each of these. If a sentence will not come, read the code, the data or the
sources until it does; the film will expose every gap.

- What is one point, mark or curve of the picture? What experiment or object does it stand for?
- What are the axes, in which units?
- What decides a mark's colour or place? Name the formula or the stored value.
- What is the surprising shape, and what causes it, in physical words?
- If the film transforms the picture: the exact formula, each parameter and where its value comes from, and the inverse.

Then compute every number the film will state, or read it from stored data. Never estimate a number from a picture.

## The teaching order

Each scene may use only what earlier scenes gave. Drop steps a film does not need, never reorder them.

1. One object, at rest, large.
2. What we do to it: the one action, drawn on the object, with its numbers.
3. The picture's axes draw themselves; the object moves into a window; the action becomes one point.
4. What one mark means, by example: run it, and show the thing that decides the mark's colour happening.
5. The opposite example: same test, other outcome. Now the viewer owns the code.
6. The many: marks one by one (a dozen, about 0.45 s apart), then faster and faster while the camera moves out.
7. Why the shape: one feature per scene, each with the curve or line that explains it drawn on the picture.
8. The question the shape raises.
9. The answer in moves: one move per scene, its parameter growing on screen.
10. What the new view means, in plain words, and the fact only it shows.
11. Where the parameter comes from in the machine.
12. Back: undo it, end on the picture the viewer began with.

When the question is about physical meaning ("what does this axis look like in real life?"), show real objects doing it:
an example strike for each axis, side by side with the point it makes on the picture.

## Captions

Three lines, always:

- kicker: `7 · THE PUPIL` (scene number, middle dot, two or three words, capitals)
- title: at most six words, a statement or a question
- sentence: at most 28 words, everyday words, no symbol the film has not shown yet

The sentence is true of what is on screen now and says the cause, not the name. "No rod can go over the top, so there is
nothing for a hair to decide" teaches; "this is the regular region" does not.

## Timing

| Scene kind | Seconds |
|---|---|
| A still object with a caption | 4 to 5 |
| An action shown on the object | 6 to 7 |
| Axes drawing, object moving to its window | 7 |
| An example that runs (simulation) | 9 to 11 |
| Population, with the camera moving | 12 to 14 |
| A feature explained with a curve | 8 |
| One move of a transformation | 6 to 9 |
| A summary, or where a number comes from | 8 |
| The way back | 8 |

A scene lasts at least 0.24 s per word of its sentence plus 1.5 s, and its longest motion ends at least 1.5 s before it does.
There is no limit on the number of scenes or the length (Numa, 7 December 2026). The only test is whether the viewer understands every
scene: add as many scenes as the idea needs, each one new thing, each derived from the one before.

## The readout

One or two mono lines under the caption carry the live quantity of the scene: the time, a count, the matrix at this instant,
a distance. Choose the one number the scene is about, computed from the same state the picture is drawn from.

## Worked example 1: "Why the map is an eye" (129.5 s, 16 scenes)

| # | Kicker | Title | On screen | s |
|---|---|---|---|---|
| 1 | ONE EXPERIMENT | A pendulum, hanging still | the pendulum, large | 4.5 |
| 2 | THE STRIKE | One strike, two numbers | two curved arrows on the rods with p₁, p₂ | 6.5 |
| 3 | THE SHEET | Every strike is a point | pendulum into a window; axes grow; a ring marks the point | 7 |
| 4 | THE TEST | Give it a twin | pendulum and blue twin run, part; the point fills bright | 10.5 |
| 5 | ANOTHER STRIKE | Here the twins stay together | second point; twins never separate | 9 |
| 6 | EVERY STRIKE | Now do it for all of them | 12 dots one by one, then exponential growth while the view widens | 13 |
| 7 | THE PUPIL | Why the centre is black | camera in; the 9.8 J curve | 8 |
| 8 | THE IRIS | Where a hair decides | camera out; 39.2 J and 196 J curves | 8 |
| 9 | FAR OUT | Hit hard enough and it is calm again | the whole sheet; the two lines | 9 |
| 10 | THE LEAN | Why does the eye lean? | a grid fades in | 7 |
| 11 | THE SHEAR | Slide it straight | everything shears, s from 0 to 3/2 | 9 |
| 12 | THE STRETCH | Round it | ellipses become circles | 6 |
| 13 | THE TURN | Turn it by 62° | everything turns | 7 |
| 14 | SPIN AND FOLD | The eye, straightened | new axes named; the 60° arc | 9 |
| 15 | WHAT THE 3/2 IS | The shear measures the tie | readout `shear 3/2 = C/B` | 8 |
| 16 | AND BACK | Nothing was lost | the three moves in reverse | 8 |

## Worked example 2: "Spin and fold in a real pendulum" (116.5 s, 13 scenes)

Made because a viewer asked what the straightened axes look like in real life. Top half: real pendulums. Bottom: the picture
with the strike's point. Key decision: switch gravity off for the scenes that define the axes, so only the strike acts.

| # | Title | Shows |
|---|---|---|
| 1 | Straightening moves no pendulum | the same strike named two ways |
| 2 | Let the strike act alone | gravity off |
| 3 | Push only the lower rod | the upper rod moves backwards: the tie |
| 4 | Keep the upper rod still | push it 1.5 times as hard: the shear |
| 5 | Both rods turn together | spin |
| 6 | The rods turn against each other | fold |
| 7 | Every strike is some of each | energies add like a right triangle |
| 8 | Same energy, two splits | 55° swings back, 65° folds through |
| 9 | A folded stick turns four times easier | why 60° |
| 10 | Here a hair decides | gravity back on: twins part on the 60° line |
| 11 | A machine with nothing to shear | lower rod hung at its middle |
| 12 | Upright, and dark everywhere | its upright energy curves, no chaos |
| 13 | Same pendulum, better names | back to the first strike |
