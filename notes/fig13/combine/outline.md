# Fig. 13 as one story: the outline (thread "Make the Fig. 13 page simple and shareable", 13 Dec 2026)

Proposal first, then built on branch `claude/project-thread-8eqhmb`. Brief (coordinator, Numa's decisions): page and subpages become one
story to scroll; every film shown in place with what it shows and what to watch for; every station with bars explained and settings to
try; undergraduate level; English only here, but text in HTML (a German/Arabic thread follows); no site-wide restyle; old URLs keep working.

## What is there now (Fact, `public/simulations/momentum-spirographs.html` at 0b3fbff)
Two stories one after the other, which repeat each other:
1. A dashboard on top: the live sheet, a panel of all 15 films (they play up there, far from their topic), Acts I-III (the eye, the eye
   straightened, the 60° lashes), the repeating motions and the fractal zoom, the catalogue, other proportions with the shape station
   `#shapes`, and "Inside Fig. 13" with three stations (`#butterfly`, `#hunt`, `#catch`).
2. Below it, closed, "All the theory": chapters 0-21 and appendices A-C (built from `notes/fig13/readability/chapters/` by
   `tools/fig13/story_build.py`), every chapter a closed fold card. 4 recorded films and the station `#eye-live` sit in it.
Subpages: `butterfly-dashboard.html`, `flower-hunt.html`, `butterfly-catch.html` (each with its own lecture note) and 19 film/station
pages in `fig13/` (players, almost no text).

## The new order (one scroll)
| # | Section | Films in place | Stations in place |
|---|---|---|---|
| 0 | Title, one paragraph, **Start here** | 15 A swing you can't predict (9:04) | |
| 1 | **The instrument**: the live sheet, its handles, the six "Try this" settings each with what to look at | | the sheet itself |
| 2 | Contents: six parts, the appendices, and a list of all 15 films that jumps to each film's place | | |
| I | Foundations: ch 0 What you are looking at, 1 The machine, 2 The strike and the sheet, 3 Small swings, 4 Phase space | 4 The dive (ch 2); 5, 6 One motion, six pictures (ch 4) | |
| II | Twins and the eye. Opener = old Act I (one strike, one point; where gravity is; the air-hockey table) with its live eye-building animation and energy graph. Ch 5 Twins, 6 Pupil and iris, 7 Why the eye leans, 8 Spin and fold. Old Act II (the tie, other angles, three moves) moves into ch 7-8 | 10 Why the map is an eye (ch 6); 11 Spin and fold (ch 8) | |
| III | Hard strikes, other rods, the tip. Opener = old Act III (the elbow's valley, sixty degrees, gravity back on, what others found). Ch 9 Gravity off, 10 Other rods (+ the two "what shapes the map" figures), 11 What the tip draws | 12 The eye derived step by step (end of ch 9, with the 17-page PDF); 7 a wheel, 8 the butterfly, 9 the bell (ch 11) | `#shapes` bars μ and λ (ch 10); `#butterfly` the wave and the circle (ch 11) |
| IV | Closed orbits, the butterfly, the catch. Ch 12 (+ "where the repeating motions live" and the catalogue of 228), 13 The butterfly, 14 The catch | 2 Built by hand, 1 For Reem (ch 13); 3 The catch (ch 14) | `#hunt` (ch 12); `#catch` (ch 14) |
| V | The parting time. Ch 15, 16, 17 | 14 One kick, one map, one book (ch 15); 13 A ruler for the pendulum (ch 17) | |
| VI | High energy, the border, the long watch. Ch 18, 19 (+ the 7-step zoom), 20, 21 | eye in time (ch 20, as now) | `#eye-live` (ch 20, as now) |
| End | Appendices A How the page computes, B Equation to screen, C Sources | | |

## How a chapter reads
- Open by default and read top to bottom: its opening, "the picture" part, the films and stations of that chapter, its key result.
  These are the parts the short book (`tools/fig13/book/short/short.py`, SPEC) put in front: about 17 500 of 85 000 words.
- Everything else stays on the page, every word, as closed folds titled "The working · n.m ...": derivations, worked examples, Problems,
  Data and checks, Sources used. One tap opens one. (Opinion: this is what makes the scroll simple without losing thoroughness.)
- Each film: poster with a Play button that plays it right there (the film player loads only on the tap, so a phone stays light),
  then two short paragraphs: "What it shows" and "What to watch for", and its length. Same for each station: "Open here", then
  "The bars" (what each bar changes, in units) and "Try this" (two to four settings and what to see).

## What each subpage becomes
- `butterfly-dashboard.html`, `flower-hunt.html`, `butterfly-catch.html`: their live parts open in place in ch 11, 12 and 14 (as now,
  through `?embed=1` or `fig13/live-catch.html`). Their lecture notes were taken over by chapters 11-14 (P4 rewrite, PR 284). A visit to the
  old address (not embedded) is sent on to the story at `#butterfly`, `#hunt` and `#catch`, where the station opens. A JavaScript
  `location.replace`, not a `_redirects` rule, because the embed uses the same path.
- `fig13/*.html` film and station pages: stay as they are; they are the players the story loads in place, and their own addresses still
  play full screen, so links already shared keep working. `gallery.html?part=N` keeps working.
- Old anchors of the dashboard (`#films`, `#eye`, `#straight`, `#sixty`, `#families`, `#catalogue`, `#ratios`, `#inside`, ...) stay as
  ids where their content now sits.

## Not in this job
No site-wide font change, no restyle of other pages, no new compute or renders, no repainting of data pictures, no translation.
