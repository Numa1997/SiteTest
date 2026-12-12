# State: Film 14 colour check and repaint on scale v2 (thread "Check Film 14's colour scale", 12 Dec 2026)

Reread this first after any compaction. Branch `claude/project-thread-249f2s`. Commits as Numa Koudsie only, no co-author or session lines.

## Aim
Settle whether Film 14 ("One kick, one map, one book", R2 data/fig13/fractal-time/runs/film-combined/fig13-one-kick-one-map-one-book.mp4)
runs opposite to the approved colour scale v2; if so, repaint it on v2 from the stored data and code (Numa gave the start), upload beside
the old one under a new name. Do NOT change the live page (another thread swaps the film in). No new simulation data; render here.

## Verdict (done, 12 Dec ~22:15 Berlin): OPPOSITE
- Code: tools/fig13/watch_scale.py:24 (5 Dec OKLCH scale, dark red (110,0,15) at 0.3 s -> pale gold (255,242,191) at 958 s); painted by
  film_watch_data.py:25, film_strobe_data.py:28,33, wall_data.py:39,60.
- Pixels, MP4 SHA c978c6e6 frame 119.0 s: early spot t*=2.04 s -> (180,20,26) [old (177,24,30), v2 (255,187,57)]; late 189 s -> (248,184,126)
  [old (255,185,111), v2 (103,0,15)]; never -> black. On-screen bar 0.3 s (117,0,12), 958 s (255,236,187). Script: scratch px/read.py.
- Film agrees with its own bar; page text section 40 (tools/fig13/organiser/part5.html:12) describes the old direction too.

## Repaint plan
1. tools/fig13/film14_v2/paint.py: from stored t* (film-data-full-eye watch/*_t.bin, derived/full/eye_t_full.npy, derived/leaf/sheet_E91_4k_t.npy)
   recolour every picture with v2 (s(t) linear in ln t between knots; lut_1024[round(1023 s)]; black never). Proves first that the old
   colours = old scale of the same t*. Writes asset folders watch/ strobe/ wall/ combined/ (gitignored, beside tools/fig13/gift/).
2. Film pages: watch bar gets a legend line (from data.json scale.legend); combined page gets a 3-D legend (height = energy E in J, up = more,
   colour = parting time, not height) in scenes stand, floor, line, floors, fold.
3. Three stills, read back against v2 at the same spots; full render (4 browsers, segments -> MP4 60 fps); contact sheet; checks.
4. Upload via transit branch to data/fig13/fractal-time/runs/film-combined-v2/ (new name), index notes/fig13/runs/r2/film-combined-v2.json.

## Inputs fetched (transit branch film-transit-f14-210550, run 49026228357, deleted after)
Scratch only: /tmp/claude-0/.../scratchpad/in/ (container disk; refetch with the same keys if lost).

## Done (12 Dec 2026)
- paint.py: 16/16 proofs (old colours = old scale of the same stored t*; new pictures read back). Film checks 147/147.
- Stills checked against v2 at the step-1 spots (eye 2.04 s (255,188,57) vs v2 (255,187,57); 189 s (103,0,15) = v2; leaf 2.11 s, 89 s, never).
- Full render: 22,920 frames, 76.8 MB, SHA e89d1723…; MP4 readback at 119 s and 202 s on v2 within H.264 error.
- In R2: data/fig13/fractal-time/runs/film-combined-v2/ (film, 3 stills, contact sheet, paint-proof.json); index notes/fig13/runs/r2/film-combined-v2.json.
- Not done here (another thread): swap the film on the page (public/simulations/fig13/watch-wall.html and the films panel point at
  film-combined/fig13-one-kick-one-map-one-book.mp4; poster public/images/fig13/films/14.webp is also on the old scale) and flip the colour sentence of section 40 (tools/fig13/organiser/part5.html:12).
