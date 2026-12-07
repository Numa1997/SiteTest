# Fig. 13 films (big-space plots session)

**The finished film is number 9, `09-a-ruler-for-the-pendulum.mp4` (53 MB). It is NOT in git (over GitHub's 50 MB limit); it lives in R2 only: <https://phyeinusul.com/r2/data/fig13/fractal-time/2026-12-08/films-ruler/09-a-ruler-for-the-pendulum.mp4>, index `notes/fig13/runs/r2/films-ruler.json` (size and SHA-256).** It is the combined film Numa asked for on 7 December 2026 (the breathing ellipse, the fixed dome and islands in a sea in one film, holes filled, algebra computed on screen, the Jacobi metric derived). It is also on the site as film 13: <https://phyeinusul.com/simulations/fig13/ruler.html>. Films 1–8 below are older renders kept for the record; 2, 3, 5 and 6 contain the errors that film 9 corrects.

Films of the Fig. 13 big-space plots session (Phyein Usul), 5–8 December 2026. Films 1–8 are not on the site; each film's page is in `tools/fig13/gift/` on branch `fig13-fractal-time`, and its data index in `notes/fig13/runs/r2/`.

1. **Two crowds at one energy** (`crowds.html`): a calm crowd and a wild crowd of kicks at 40 J.
2. **The breathing ellipse** (`ellipse.html`, v3): the momentum ellipse moves with the pendulum. Known errors in this render, corrected in the page on 7 Dec, not yet re-rendered: "shrinks and turns" (it shrinks and rocks by up to ±22.5°, and can grow), "only one thing is kept".
3. **The fixed dome** (`dome.html`, v2): round momenta plus height make one fixed dome. Known errors in this render, corrected in the page on 7 Dec, not yet re-rendered: "spin/fold" labels hold only with the rods in line; coverage shown before the minute ends.
4. **What a trajectory is** (`trajectory.html`, v2). Note: "black means a groove" in its last scene is overstated.
5. **Islands in a sea** (`islands.html`, v4). Known errors listed in `notes/fig13/collection/islands-film/VERIFICATION.md` (V1–V7).
6. **One pendulum, one ruler** (`islands-combined.html`, v2): the combination; judged a failure by Numa on 7 Dec.
7. **Christmas tree turntable, run r1**: the flipped energy stack 0–200 J.
8. **Christmas tree turntable, CPU preview**.
9. **A ruler for the pendulum** (`ruler.html`, 8 Dec): the combined film. 1080 × 1920, 30 frames a second, 16 290 frames, 9 min 3 s, 40 scenes in six acts (the machine and its algebra; the momentum ellipse; the dome; the strobe islands; the Jacobi ruler, with the real path shown shortest of 380 bends; curvature and the island beat). Every number is read from the Kaggle run `fig-13-islands-film-data` v4 (`notes/fig13/runs/r2/islands-film-data-v4.json`) or recomputed in the page from it; 57 checks pass. Rendered locally in headless Chromium (not on Kaggle), encoded with libx264, crf 18. Storyboard: `notes/fig13/collection/islands-film/STORYBOARD-2-as-built.md`; verification of every corrected claim: `notes/fig13/collection/islands-film/VERIFICATION.md`.

Every file matches the SHA-256 in its R2 index. Films 1–8 are also in this folder; film 9 is in R2 only, and `SHA256SUMS` lists files 1–8.
