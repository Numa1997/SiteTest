# Film: the family lines of closed orbits as the machine changes (state)

Aim (Numa, 14 Dec 2026, 09:27 Berlin): he saw the coloured pictures of closed-orbit families for the first time in the book,
finds them beautiful and does not understand them; wants them formalised, and an animation that shows the colours moving as
other parameters change.

Rules in force: explainer-film skill for the film; test stills shown before a final render; no Kaggle; R2 only, upload needs
Numa's own yes each time; commits as Numa Koudsie without attribution lines; website not touched until the film is judged.

## What exists
- `tools/fig13/families_film/sweep.py`: family-line arrays for a list of values of g, m2 or l2 (imports `closed_map.py`).
- `tools/fig13/families_film/paint.py`: paints an array by lobes |n1 - n2| with the page's hues; n1 = 0 white; n1 = n2 (no lobes)
  house gold; more than ten lobes dim grey. `STEP` = largest |s| beside a sign change that counts (0.3 in the film: fewer
  moire dots where families crowd closer than the grid).
  Checked against `public/images/fig13/families-petals.webp`: same lines; the stored picture paints n1 = n2 red.
- `tools/fig13/families_film/frames.py SWEEP_DIR OUT_DIR`: one 1024 x 576 picture per array, `g-NN.webp`, `m-NN.webp`, `index.json`.
- `tools/fig13/gift/family-lines.html`: the film "What the coloured lines are" (17 scenes, 209 s). Reads the pictures from
  `tools/fig13/gift/families-frames/` (git-ignored; made by frames.py). All motions are integrated in the page (RK4, 1/2400 s).
- Sweep running in the thread's container since 14 Dec 09:40 Berlin: g = 0 ... 9.8 (48 values, linear), then m2 = 0.25 ... 4 kg
  (49 values, equal ratios), 1280 x 720 strikes, J = 4 passes, 3 s, about 90 s each; arrays in `/tmp/claude-0/fam/sw/`
  (not in git, not in R2). Value lists `/tmp/claude-0/fam/g.txt`, `m.txt`. Rerun the same command if it stops: files are skipped.

## Storyboard (as built)
| # | scene | s | what is shown | number on screen |
|---|---|---|---|---|
| 1 | machine | 9 | two rods hang, are struck, turn (6 times slower) | rods 1 kg, 1 m |
| 2 | sheet | 11 | the sheet of strikes, axes with units, the strike as one dot | (5.11, 9.31) kg m2/s |
| 3 | straight | 11 | the motion runs until both rods are straight together and stops | t* = 0.416 s |
| 4 | mirror | 13 | second half of the lap; tip path, first half white, second rose | lap 0.833 s |
| 5 | lobes | 11 | the closed tip path with its lobes numbered; dot turns green | 5 - 1 = 4 lobes |
| 6 | miss | 11 | strike with p1 + 0.06 stops with the lower rod off straight | miss 0.402 rad |
| 7 | sign | 13 | strike slides along a row; graph of the miss through zero | p1, s |
| 8 | heart | 10 | (1, 2): one lobe, red | lap 1.321 s |
| 9 | fly | 11 | (0, 2): butterfly, white | lap 2.505 s |
| 10 | lines | 11 | the painted lines fade in under the three dots | 921 600 strikes |
| 11 | legend | 12 | legend of the colours | colour = lobes |
| 12 | g0 | 10 | gravity to zero: straight spokes | g |
| 13 | spoke | 13 | strike and twice the strike on one spoke, gravity off | laps 1.192 s and 0.596 s |
| 14 | rise | 22 | gravity 0 to 9.8 | g |
| 15 | eye | 9 | hold at 9.8 | |
| 16 | mass | 24 | lower rod 1 to 0.25 to 4 to 1 kg | mass |
| 17 | end | 8 | summary | |

Examples (strikes from `public/scripts/fig13-catalogue-data.js`, tested again by the page): clover (1, 5) at
(5.1088768899, 9.3148148148); heart (1, 2) at (10.4214135163, 1.9074074074); butterfly (0, 2) at (7.8189491140, 2.5740740741);
gravity off (1, 5) at (2.9724652954, 6), root of the same test, found 14 Dec.
Catalogue column 3 is the lap T = 2 t* (checked by integration).

Honest limits: between two computed pictures the film cross-fades (it says so in the readout); the lines are found on a
1280 x 720 grid watched 3 s with the first 4 passes of the upper rod, so families that need longer are absent.

## Status 14 Dec 15:30 Berlin
- The mass sweep was stopped by the 2 h background limit at 38 of 49 arrays (0.25 ... 2.1189 kg). Not restarted: the film's mass scene
  now runs 1 -> 0.25 -> 2 -> 1 kg with the 37 pictures up to exactly 2.0 kg (m-00 ... m-36). The page filters values > 2.0001.
- Full render done: 6270 frames, 209 s, `/mnt/project-files/films/family-lines-full-209s.mp4` (25 MB). Not on the site, not in R2.

## Left
- Finish the sweep, paint, run `check_film.cjs` (the two picture checks fail until all pictures exist), contact sheet.
- Test stills to Numa before the render (his rule of 8 Dec); render the MP4; R2 only with his yes; site only after his verdict.
