# Fig. 13 films (big-space plots session): where they are

No film is kept in git. Every MP4 is in Cloudflare R2 (bucket `phyein-usul-runs`) once, with its size and SHA-256 in the index named;
public links are served by the site at `https://phyeinusul.com/r2/<key>`. Until 8 Dec films 1–8 were also committed here (commit 5ca8f45);
they were removed as duplicates of R2. Their old blobs remain in the branch history, because other sessions' commits sit on top of them.

**The finished film is 9, A ruler for the pendulum** (8 Dec; 9:03, 40 scenes, 1080 × 1920, 53 MB; also live on the site as film 13:
<https://phyeinusul.com/simulations/fig13/ruler.html>).

| # | Film | Size | R2 link | Index |
|---|---|---|---|---|
| 10 | **A swing you can't predict** (Film C, for a viewer with no physics; `tools/fig13/gift/swing.html`; 9:04, 50 scenes, 1080 × 1920) | 191.1 MB | <https://phyeinusul.com/r2/data/fig13/fractal-time/2026-12-07/film-c/fig13-a-swing-you-cant-predict.mp4> | `notes/fig13/runs/r2/film-c.json` |
| 9 | **A ruler for the pendulum** (`tools/fig13/gift/ruler.html`) | 53.1 MB | <https://phyeinusul.com/r2/data/fig13/fractal-time/2026-12-08/films-ruler/09-a-ruler-for-the-pendulum.mp4> | `notes/fig13/runs/r2/films-ruler.json` |
| 1 | Two crowds at one energy. | 20.6 MB | <https://phyeinusul.com/r2/data/fig13/fractal-time/runs/films/two-crowds/fig13-two-crowds.mp4> | `notes/fig13/runs/r2/films-crowds-ellipse.json` |
| 2 | The breathing ellipse (v3). Known errors in this render (corrected in film 9). | 5.2 MB | <https://phyeinusul.com/r2/data/fig13/fractal-time/2026-12-06/films-fixed/breathing-ellipse/fig13-breathing-ellipse.mp4> | `notes/fig13/runs/r2/films-dome-ellipse-fixed.json` |
| 3 | The fixed dome (v2). Known errors in this render (corrected in film 9). | 10.2 MB | <https://phyeinusul.com/r2/data/fig13/fractal-time/2026-12-06/films-fixed/fixed-dome/fig13-fixed-dome.mp4> | `notes/fig13/runs/r2/films-dome-ellipse-fixed.json` |
| 4 | What a trajectory is (v2). "Black means a groove" in its last scene is overstated. | 32.3 MB | <https://phyeinusul.com/r2/data/fig13/fractal-time/2026-12-06/films-what-a-trajectory-is-v2/fig13-what-a-trajectory-is.mp4> | `notes/fig13/runs/r2/films-what-a-trajectory-is-v2.json` |
| 5 | Islands in a sea (v4). Known errors V1–V7 in `notes/fig13/collection/islands-film/VERIFICATION.md` (corrected in film 9). | 16.2 MB | <https://phyeinusul.com/r2/data/fig13/fractal-time/2026-12-06/films-islands/fig13-islands-in-a-sea.mp4> | `notes/fig13/runs/r2/films-islands.json` |
| 6 | One pendulum, one ruler (v2, the rejected combination). Judged a failure by Numa on 7 Dec. | 40.7 MB | <https://phyeinusul.com/r2/data/fig13/fractal-time/2026-12-07/films-combined-v2/fig13-one-pendulum-one-ruler.mp4> | `notes/fig13/runs/r2/films-combined-v2.json` |
| 7 | Christmas tree turntable, run r1. Stored, but its key is 9 segments deep and the site worker serves at most 8, so the public link answers 404; the object is in the bucket (checked 8 Dec by downloading it through the Cloudflare API: identical). | 16.5 MB | <https://phyeinusul.com/r2/data/fig13/fractal-time/runs/kaggle/r1/pictures/3d-0-200J/tree_flipped_turntable_r1.mp4> | `notes/fig13/runs/r2/kaggle-r1-3d.json` |
| 8 | Christmas tree turntable, CPU preview. | 12.1 MB | <https://phyeinusul.com/r2/data/fig13/fractal-time/2026-12-08/films-tree-cpu-preview/fig13-christmas-tree-turntable-cpu-preview.mp4> | `notes/fig13/runs/r2/films-tree-cpu-preview.json` |
