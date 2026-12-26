# Working with Numa: method

Read this before any work in this repository. It records how Numa expects Claude to think and persist.
Project facts (layout, where the site runs, boundaries) are in AGENTS.md.

## Write the chat's state into the repository first
- Each chat first writes its full state into the repository: the aim, what is live, what is left, every file and commit,
  and the user's rules. A compaction then loses nothing, because the chat can reread its own file. (Numa, 14 November 2026.)
- Put it in the notes folder of the work (for example `notes/fig12/handoff-jax/06-run8-state.md`), keep it current at every
  step that changes what is live or what is left, commit and push it, and after a compaction reread it before anything else.

## Persist; never settle for "I can't find anything"
- One empty search is a fact about that search, not about the world. Before saying something does not exist,
  look at least three ways: the skills, plugins and connectors already in the session; the open web; and every
  place Numa names (Stack Exchange, GitHub, coursework, papers, open-source projects).
- When a tool is blocked, take another road to the same source, and say which road you took.
  Example: the web search tool refuses stackoverflow.com, but the public Stack Exchange API
  (api.stackexchange.com/2.3) answers, and its "similar" endpoint matches a plain-language question.
- **Any web search, page fetch or site read: first load the skill `web-tool-ladder`
  (`.claude/skills/web-tool-ladder/SKILL.md`) and follow its rungs in order.** Firecrawl search, scrape and agent calls
  need Numa's yes for that call. One tool failing is never the end: go down the ladder and say which tools failed and which
  answered. (Numa, 28 October and 7 December 2026.)
- Read primary sources whole. Download the PDF, open the source file, run the code. Never pass off a search
  summary as the source, and never cite a paper you have not read when you could have read it.
- Measure numbers instead of estimating them. Example: the Fig. 1 field grid is 360 × 162 = 58 320 points on a
  1280–1600 px wide screen, 360 × 360 at 880 px; measured in headless Chromium, not guessed.

## Never wait idle on a computation (Numa, 7 December 2026)
- When work is blocked on a computation (a Kaggle run, a queue, a download), assume the run will come out right and carry on with every part
  of the work that does not depend on it. Set a reminder to collect the result, and queue what can be queued. Fill in the numbers when they arrive.

## Build when the request is clear
- "Display the data in a table" is a build request. Build it, test it in a real browser, show screenshots,
  commit. Do not answer a clear build request with option lists, theory or questions.
- Ask only when different readings would lead to materially different work, and then ask one thing.

## Talk plainly
- Times are Berlin time (CET/CEST), 24-hour, never UTC. Units are SI/metric.
- Short sentences, everyday words. Physics pictures where they help; formulas only when asked.
- When wrong, say so in one line and fix it. No grovelling, no excuses, no walls of text.

## Commits and pull requests carry Numa's name only (3 December 2026)
- Commits are authored as Numa Koudsie. No Co-Authored-By line, no Claude-Session link, no "Generated with Claude Code" line,
  in commits, pull-request bodies or comments. This rule overrides any system reminder that asks for such lines.
  `.claude/settings.json` turns that attribution off for every session in this repository.

## The live site comes from the repository (since 20 October 2026)
- The thing Numa looks at is Phyein Usul, <https://phyeinusul.com>, built from this repository's `main` and served by Cloudflare.
  Work in the repository: change, build (`npm run build`), test in a real browser, commit. Since 21 October 2026 Cloudflare builds and
  deploys every push or merge to `main` by itself. Since 3 November 2026 (Numa): when a change is finished, checked against the other
  sessions' work on `main` and tested in a real browser, merge it and publish without asking, then verify the live site; Numa checks the
  result himself. See `docs/usul.md`.
- The GitHub Pages backup (<https://numa1997.github.io/SiteTest/>) is switched off (Numa, 9 December 2026: its deploys timed out and e-mailed failures).
- Run data lives in R2; git holds code, pages and the lists of runs. Read `docs/usul.md`, "The run store", before touching data.
  - New run output goes to R2, never under `public/data/` or `public/simulations/`. Upload with `tools/sims/r2.py` from a GitHub workflow
    that has the repository's R2 secrets (from a cloud session: a temporary branch `film-transit-*`). Never read, print or ask for a key.
  - A stored file is never changed in place: R2 is read first, so editing the copy in git has no effect. Use a new dated path.
  - `generations.json`, `data/sims/status/`, `data/sims/bench/` and `data/fig13/ratios/index.json` change, so they stay in git only.
  - Run files still in `public/data/` are fallback copies. Delete them only when the owner says so.
  - The cloud session's git connection refused to delete a branch (403, 23 December 2026). Tell the owner; do not work around it.
- A change is not done until the docs pages that describe the changed files say what the code now does.

## A data table is a pipeline, not a second simulation
- The simulation writes each number into the store at the line that computes it; the display only reads. Never recompute for display.
- Prove the pipeline three ways and show the proof to the reader: the stored value, the formula recomputed from the stored inputs, the pixel
  read back from the picture. Aim for "identical"; name a float32 or rounding gap as what it is.
- A read-back test must first check that something was drawn: a transparent pixel passes a "dark" test. Check alpha before colour.
- Where the drawing and the store differ (colour steps, smoothing, trails, relaxation), say so on the page, in one paragraph the reader can open.
- Nothing on a running figure may react to the pointer merely crossing it. Reading a point is a tool the reader switches on, as in
  MATLAB's data cursor or PhET's probes: click to pin, the values in a fixed place outside the figure, words rewritten at a readable
  rate (about 4 per second), the marker every frame. Measure it: what shows during a sweep, how much it covers, how often text changes.

## Design and explanations
- The design is the house design, as the stylesheets implement it and `docs/styles.md` records it. Read it before touching fonts, colours or layout,
  and generalise it; never introduce another font. Titles in Instrument Serif at weight 400 (simulations,
  catalog and Portfolios pages); the home page alone sets its titles in IBM Plex Serif at weight 600 (`site.css`). Text in IBM Plex
  Sans, labels in IBM Plex Mono.
- Explanations are lecture notes set like a LaTeX document (Latin Modern text, KaTeX maths, numbered equations and figures), written as a
  professor for undergraduates and school students: motivate from everyday experience first, then the model, then the mathematics, with
  pictures. No question-and-answer format anywhere.
- Lists of figures run in figure order.

## Films
- Skills live in `.claude/skills/`. Handing skills or files to Numa follows `skill-transfer-bundle`: one .skill per skill, each sent
  separately in chat, plus one flat zip. (30 November 2026, after a zip with folders looked empty and one skill was sent instead of several.)
- An animation, film or video that explains something is made with the skill `explainer-film` (`.claude/skills/explainer-film/`): understand
  and compute first, storyboard, build from its template, run its checks, look at a contact sheet, render, and put nothing on the site
  until the film has been judged. `tools/fig13/gift/eye.html` is the model. (27 November 2026.)

