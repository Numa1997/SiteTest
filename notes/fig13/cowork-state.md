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

## Left

2. Page: #eye, #straight, #families + zoom, #catalogue, lecture-note section; test 390/1440; merge; check live.
3. Storyboards of the three act films and the derivation film (send them), build, render, send MP4s; on the site only after verdict.
4. Docs, skills (.skill files), final live check. Run derivation-checker and referee on the derivation and the note.

## Rules

- Build when the request is clear; talk plainly; SI units; no question-and-answer format on the site.
- House design only: Instrument Serif titles, IBM Plex Sans text, IBM Plex Mono labels; notes in Latin Modern and KaTeX
  (Instrument Sans in the films, as before).
- Read primary sources whole; measure, never estimate; use the checked numbers of `double-pendulum-momentum-map`.
- A display only reads stored values. Nothing on a figure reacts to the pointer merely crossing it.
- Test in a real browser at 390 px and 1440 px. When finished and tested, merge to `main` and verify the live site.
  Films go on the site only after the user has watched them.
- A change is not done until the docs describe it; run `python3 tools/inventory.py`, `tools/i18n/build.py` if needed,
  `npm run build`.
- Never merge `fig13-study-bundle`. No file over 24 MB under `public/`. No keys or secrets in the repository.
  No description of the user as a person in any file.
- Keep this file current, commit and push it at every step.
