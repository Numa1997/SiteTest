# Fig. 13, the eye told as one story: state of this session

Kept current by the session that turns Fig. 13's explanation of the eye into one story (started 1 December 2026). Reread after a
compaction before anything else. The older state of the figure is `notes/fig13/state.md`; every file of the figure is described
in `docs/simulations/fig13-momentum-spirographs.md`.

## Aim

The mathematics, pictures, three films and typeset derivation of the eye are correct but tell no story. Retell all of it as one
story driven by seven questions, in this order:

1. What exactly is one point of the map, and what are its axes, physically?
2. Where is gravity? The energy of a strike contains no gravity, yet the colours depend on it.
3. Why does the eye lean? What in the machine causes the tilt?
4. What exactly is the linear transformation, why is it invertible, and why this one?
5. The axes change. Does the system change? What is the unsheared picture physically, and is there a real machine whose own map
   is not sheared?
6. Why 60°?
7. What does "gravity off" mean physically (the pendulum lying flat on an air-hockey table), why is it allowed, and when is it used?

Each idea: everyday experience first, then the model, then the mathematics, no step skipped; after each formula one sentence on
what it means for the pendulum.

## What may change

- Page `public/simulations/momentum-spirographs.html`: sections `#eye`, `#straight`, `#families` (with the zoom), `#catalogue`;
  scripts `public/scripts/fig13-eye.js`, `fig13-straight.js`, `fig13-families.js`.
- The lecture note on that page (`#paper`, built by `tools/fig13/build_page.py` from `tools/fig13/fig13_note.html`).
- Films `tools/fig13/gift/eye.html` (live as film 10), `axes.html` and `derive.html` (off the site). Published only after the
  user has watched them (`publish_films.py`, `film_page.py`).
- Derivation `notes/fig13/derivation/straightening.md` and its PDF (to become 12 to 20 pages of lecture notes).
- Docs `docs/simulations/fig13-momentum-spirographs.md`, `tools/inventory.py`, skills in `.claude/skills/`.

## Live now (1 December 2026, before this session changed anything)

- `#eye`, `#straight`, `#families`, `#catalogue` as described in the figure's doc; film 10 "Why the map is an eye" in the films panel.
- Not on the site: films `axes.html` (116.5 s) and `derive.html` (444.5 s); the derivation PDF (8 pages).

## Done in this session

- 1 Dec: read CLAUDE.md, AGENTS.md, `notes/fig13/state.md`, the figure's doc, the derivation, the three films' scene lists,
  the skills `film-storyboard` and `double-pendulum-momentum-map`, the agents `physics-teacher`, `derivation-checker`, `referee`.
- 1 Dec: checked in SymPy (for the outline's answer to questions 4 and 5): describing the pendulum by the angles
  φ = (11θ₁ + 5θ₂)/16 and Δ = θ₂ − θ₁ makes the mass matrix at the hanging position diag(8/3, 7/96); their momenta are
  p_φ = p₁ + p₂ and p_Δ = (11p₂ − 5p₁)/16; dividing by √(2·8/3) and √(2·7/96) gives exactly T. An elbow-motor kick
  (−J, +J) has X = 0 (pure fold); a horizontal blow on the straight hanging pendulum is pure spin when struck 16/11 m below the pin.
- 1 Dec: outline sent; the user's go-ahead (03:50) settled: story order 1, 2, 7, 3, 4, 5, 6; the change of angles is the centre of
  Act II (T first as "the same pendulum by other angles", shear/stretch/turn after); striking machine + the C = 0 machine as the
  two answers to question 5; films option 1 (three act films of 90-130 s, each opening with a 10 s recap, plus the derivation film
  in the same acts; they replace films 10, 11, 12 once watched; renumber the panel and cards); repository agents run as general
  agents with their file word for word; renders and tests here, no Kaggle; commits authored as now; edit ALL previous Fig. 13 work
  anew (page sections and scripts, pictures, note, films, panel, posters, derivation and its site copy, tools, skills, docs).
- 1 Dec: merged origin/main (films 11, 12 and the derivation PDF had gone live there).
- 1 Dec, step 1 done: `notes/fig13/derivation/straightening.md` rewritten as lecture notes in three acts + summary page (15 pages,
  16 sections, 42 numbered equations, 12 figures). New tools: `tools/fig13/derivation_numbers.py` (every number, SymPy, asserts),
  `tools/fig13/derivation_figs.py` (the 12 SVG figures, drawn from the formulas; JPEG copies of the two map pictures).
  `notes/fig13/derivation/build.cjs` rewritten (numbered sections/equations/figures with @{key} references, acts, boxes, site fonts
  and KaTeX; run with NODE_PATH pointing at katex + playwright). PDF 1.2 MB, copied to `public/simulations/fig13/straightening-derivation.pdf`.
  Error caught on the contact sheet: tip speed after a strike is l(w1 + w2), not l(2w1 + w2) (fixed before the PDF).

- 1 Dec, step 2 (page) live on main (commit 1144213, verified on phyeinusul.com at 390 and 1440 px, no overflow, no errors of ours):
  `#eye` = Act I, `#straight` = Act II, new `#sixty` = Act III (literature list moved there), lead-in/out lines in `#families` and
  `#catalogue`, eight inline figures written by `derivation_figs.py --page`, phone plates scroll (600 px drawings), "flower/petals"
  → "rotating orbit/lobes" in families and catalogue scripts. Film cards 10, 11, 12 stay until the new films are judged.
- 1 Dec: derivation-checker (`notes/fig13/check.md`, 94 rows: 88 verified, 4 wrong, 2 unverifiable) and referee
  (`notes/fig13/referee.md`) ran on the lecture notes; all their faults corrected; PDF now 17 pages (17 sections, 42 equations,
  12 figures), copied to the site. The matrix is written 𝒯 in the notes (T is the kinetic energy), the angle-change matrix Λ.
- 1 Dec: storyboards of films A (Act I, 127 s), B (Act II, 130 s), C (Act III, 107 s) and D (derivation, 7 chapters) in
  `notes/fig13/storyboards.md`, sent to the user.
- 1 Dec (04:39, user): "use the writing skills, loop twice, take every complicated step apart (فصفص), more depth". Done on the
  lecture notes with the skills phyein-usul-physics-content, unslop, feynman-technique: pass 1 rebuilt eight dense passages in small
  steps (the blow, what p1 and p2 are, the tilt by turning the axes, the chain rule, the square at any bend, the two lines) and added
  depth (why the table pendulum cannot be chaotic: elbow speed fixed by E and L; why the separatrix takes for ever; the point 3l/8 the
  struck lower rod turns about); pass 2 derived the moments of inertia, explained Koenig's cross term, replaced the inner product by
  three energies and the law of cosines, multiplied out mu, explained the hammer's and motor's impulses, added the iris strike as a
  close case (57.4 degrees from spin, turns back at 153 degrees), removed one false sentence (a long gentle push is not a strike).
  The same two passes are still to be applied to the page text, the note section and the film captions.
- 1 Dec: the physics-teacher agent finished: Part I of the page's note (`tools/fig13/fig13_note.html`) has two new sections,
  `#n-straight` (7, "Why the eye leans, and how to read it straight", equations (10)-(28)) and `#n-sixty` (8, "The streaks at 60
  degrees from pure spin", (29)-(33), Figure 8.1), with `#n-eye` and `#n-x` reworked; equations (1)-(9) kept their numbers; Delta is
  now theta2 - theta1 in equation (3). Plan in `notes/fig13/plan.md`. Shifted references fixed by this session (butterfly_note.html
  "section 27", doc "section 11"). Page rebuilt (38 sections, 61 equations), tested at 390/1440 (0 KaTeX errors, no overflow).
  Not yet done on the note: derivation-checker and referee; Dullin is not in its sources (the agent could not fetch the PDF).
- Commits: author identity is set in this clone's git config from the previous commit (a privacy plugin refuses commands that spell
  out the address).

- 1 Dec (05:22, user: "please do"): two writing passes applied to the page text of Acts I to III (live). Checker and referee ran on
  the note's sections 5 to 8 (`notes/fig13/check-note.md`: 92 of 95 rows verified; `referee-note.md`). Corrected: eq. (33) inequality,
  the 38 ring cells (six fold through with gravity on), Example 5.1, question heading, and everywhere "push on the lower rod alone"
  became "twist" (p = (0, 1) is a couple on the lower rod; a single blow there also acts on theta1). Still open from the referee on the
  note: symbols with two meanings in section 7 (a, Q, I), star marks, figures for sections 5 to 7, skipped algebra before (9),
  equation breaks at 760 px, the fold band's equation count.
- 1 Dec: four films built in `tools/fig13/gift/`, each with its own checks passing and stills looked at: `act1.html` "What the map is"
  (130.5 s, 15 scenes, from eye.html's engine), `act2.html` "Why it leans" (133 s, 15 scenes, from axes.html), `act3.html` "Why 60
  degrees" (111 s, 12 scenes, from axes.html), `derive2.html` "The eye, derived" (558 s, 61 steps in 7 chapters, from derive.html).
  Rendered with `.claude/skills/explainer-film/scripts/render_film.cjs` (server at the repository root on port 8766); MP4s sent in
  chat. NOT on the site: eye.html, axes.html, derive.html stay films 10, 11, 12 until the user's verdict.

## Left

3b. After the user's verdict on the four films: publish (`publish_films.py`, `film_page.py`: replace films 10, 11, 12 by A, B, C, D,
    renumber, new posters `public/images/fig13/films/`), replace the film cards in `#eye`, `#straight`, `#sixty`, remove the replaced
    published pages, update docs.
4. The referee's open points on the note (above). Remaining previous-session pieces: `spin_fold_check.wl` (add phi, Delta and the
   striking machine), `families_ground.py`, pictures of `spin_fold.py`; skills (film-storyboard with the three-act example,
   double-pendulum-momentum-map with the new facts; hand over as .skill files via skill-transfer-bundle); `notes/fig13/state.md`;
   final live check.

## Rules

- Build when the request is clear; talk plainly; SI units; no question-and-answer format on the site.
- House design only: Instrument Serif titles, IBM Plex Sans text, IBM Plex Mono labels; notes in Latin Modern and KaTeX.
- Read primary sources whole; measure, never estimate; use the checked numbers of `double-pendulum-momentum-map`.
- A display only reads stored values. Nothing on a figure reacts to the pointer merely crossing it.
- Test in a real browser at 390 px and 1440 px. When finished and tested, merge to `main` and verify the live site.
  Films go on the site only after the user has watched them.
- A change is not done until the docs describe it; run `python3 tools/inventory.py`, `npm run build`.
- Never merge `fig13-study-bundle`. No file over 24 MB under `public/`. No keys or secrets in the repository.
  No description of the user as a person in any file.
- Writing: the user asked for the skills phyein-usul-physics-content, unslop and feynman-technique, two passes over everything,
  every complicated step taken apart, more depth.
- Keep this file current, commit and push it at every step.

## 2 December 2026, evening: films rebuilt one at a time (local only, nothing pushed)
- The user rejected films A–D and their captions. New rule: one film at a time, sent as MP4, the user judges, then the next.
  1920 x 1080 with text in the side columns; full sentences in a teaching voice; the mechanism, not "the eye" or "acts"; no air-hockey table.
- Film 1, "One point of the map": tools/fig13/gift/film1.html (240 s, 10 scenes). Three strikes (gentle 3,0; middle 3.03,4.03; hard 20,0),
  each with a twin 1e-4 rad off; the gap measured as the map does. Reason: gravity's torque difference −mg(l/2)cosθ·δ pulls back below the
  horizontal, pushes apart above (τ = 0.26 s); the middle strike's lower rod lingers near upright 0.85 s and 0.57 s (gap ×4.5, ×29);
  the hard strike passes the top 25 times, 0.07 s each, final gap 2.6e-4. Measurements: /home/claude/work/f1/*.py. All 11 page checks pass.
- Work stays in the workspace; push only once the user approves the films and everything is verified.
