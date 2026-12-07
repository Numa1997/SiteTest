# State: Film C, "A swing you can't predict" (thread started 7 December 2026, 22:05 UTC)

Reread this first after any compaction.

## Aim
A third Fig. 13 film for a viewer with no physics degree and no context: about 9 to 10 minutes, five parts
(1 a swing you can't predict, 2 some swings are calm, 3 a map of every kick and zooming in, 4 why calm swings stay calm,
5 why it matters and catching chaos). Approved by Numa 7 Dec 2026 ("Produce a third film"). Built from existing films and stored
data only; no new compute. Source list: `/mnt/project-files/film-audit/2026-12-07-fig13-film-audit.md` (project files).
Later, when Numa says it is done, the organiser thread places it on the Fig. 13 page; this thread does not touch the site.

## Rules in force
- Commits authored as Numa Koudsie, no co-author or session lines (CLAUDE.md). Branch `fig13-film-c` off `fig13-fractal-time`;
  fig13-fractal-time reaches main by squash merge only. No MP4 in git: the MP4 goes to R2 with an index in `notes/fig13/runs/r2/`.
- Black means "not parted within the watch of N s", never "never" (audit/AUDIT.md, last section).
- Web: skill web-tool-ladder, free tools first, never Firecrawl. Do not message other sessions, not even the Fig. 13 page session:
  the coordinator passes Film C on (Numa, 7 Dec 23:24 Berlin).
- Every output in R2 exactly once; nothing duplicated in git, project files or elsewhere (Numa, 7 Dec 23:24 Berlin).
- Never use Numa's computer for files (coordinator, 7 Dec 23:22 Berlin). The copy left in C:\Users\ASUS\colab\filmC-data before that
  rule is a duplicate of R2 objects; Numa may delete it.

## Network (this container)
- R2 route used: a temporary branch `film-transit-c` holding the MP4 (two parts under 100 MB) and the workflow `film-to-r2.yml`;
  on push it runs tools/sims/r2.py (from main) with the repository's R2 secrets, reads the object back, checks the SHA-256, then
  deletes the branch. GitHub releases are refused for this session type.
- phyeinusul.com, api.cloudflare.com, kaggle: blocked (proxy 403). Numa's computer (DESKTOP-4TJD6U7, Desktop Commander) reaches
  phyeinusul.com; data downloaded there into C:\Users\ASUS\colab\filmC-data and staged here; SHA-256 equal to the R2 indexes
  (`film-data-full-eye.json` watch/*, `islands-film-data-v4.json` islands_combined.json).

## The film
- Page: `tools/fig13/gift/swing.html` (composite like `fractal-watch-wall.html`: source films in iframes, own captions and overlays).
- Sources: catch.html (auto), fractal-watch.html (watch/ data, fully watched eye), crowds.html, divestage/fractal-dive.html
  (made by notes/fig13/ratio-study/film/make_stage.sh), ruler.html (islands_combined.json), trajectory.html.

## Facts measured for this film (from watch/eye_t.bin, the fully watched map, 518,400 kicks shown)
- Parted within 958 s by kick energy: below 4 J 0.01 %; 4 to 9.8 J 22 % (none within 6.67 s; median about a minute);
  9.8 to 40 J about 89 %; 200 to 300 J 0.5 %; above 300 J 0.07 %.
- So eye.html scene 7 ("below 9.8 J nothing for a hair to decide") is true only for its own short watch (6.67 s). Film C says the
  measured version. Fractal border: D = 2 - alpha = 1.55 +/- 0.05 (run z4, notes/fig13/collection/daughter/INDEX.md).

## Where things stand
- 7 Dec ~23:00 Berlin: sources read, data fetched, storyboard in the page's scene list. Building.
- 7 Dec 23:30 Berlin: page committed (815f60f), checks pass; rendered 16,320 frames (no script errors); MP4 544.0 s, 191,096,215 bytes,
  SHA-256 f42b6be3…223cdc; contact sheet looked at. R2 key `data/fig13/fractal-time/2026-12-07/film-c/fig13-a-swing-you-cant-predict.mp4`,
  index `notes/fig13/runs/r2/film-c.json`, row 10 in `media/fig13-films/README.md`.
- Left: confirm the R2 run, PR into fig13-fractal-time, Numa judges the film. Nothing on the site until judged.
