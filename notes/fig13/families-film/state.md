# Film: the family lines of closed orbits as the machine changes (state)

Aim (Numa, 14 Dec 2026, 09:27 Berlin): he saw the coloured pictures of closed-orbit families for the first time in the book,
finds them beautiful and does not understand them; wants them formalised, and an animation that shows the colours moving as
other parameters change.

Rules in force: explainer-film skill for the film; test stills shown before a final render; no Kaggle; R2 only, upload needs
Numa's own yes each time; commits as Numa Koudsie without attribution lines; website not touched until the film is judged.

## What exists
- `tools/fig13/families_film/sweep.py`: family-line arrays for a list of values of g, m2 or l2 (imports `closed_map.py`).
- `tools/fig13/families_film/paint.py`: paints an array by lobes |n1 - n2| with the page's hues; n1 = 0 white.
  Checked against `public/images/fig13/families-petals.webp`: same lines; the stored picture paints n1 = n2 red.
- Running in the thread's container since 14 Dec 09:40 Berlin: g = 0 ... 9.8 (48 values), then m2 = 0.25 ... 4 kg (49 values),
  1280 x 720 strikes, J = 4 passes, 3 s; arrays in the work directory `/tmp/claude-0/fam/sw/` (not in git, not in R2 yet).

## Left
- Storyboard, page from the explainer-film template, checks, contact sheet, render; stills to Numa; then R2 with his yes.
