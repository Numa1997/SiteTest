# Fig. 13 in German and Arabic: state of the work (thread "Translate Fig. 13 into German and Arabic")

Read this first after a compaction. Kept current at every step that changes what is live or what is left.

## Aim
German and Arabic versions of the Fig. 13 page and its subpages (`public/simulations/momentum-spirographs.html`, `flower-hunt`,
`butterfly-dashboard`, `butterfly-catch`, `public/simulations/fig13/*.html`) at the site's standard: exact physics, metric units,
formulas and figure numbers unchanged, Arabic right to left with maths, numbers and units left to right.
Numa's decision, 13 Dec 2026 (via the coordinator): start the translations; this lifts his 8 Nov "English only, publish now".

## Timing
A sibling thread, "Make the Fig. 13 page simple and shareable", is merging the page and its subpages into one simpler scrolling
story. Do NOT translate the current text in full. Now: system, glossary, RTL, plan, one sample. Full translation after the
coordinator says the merged page is live.

## Done (13 Dec 2026)
- `tools/i18n/build.py` (line-neutral edits of lines 25, 32, 121): Fig. 13 pages are a set `FIG13` (top-level four plus every
  `fig13/*.html`); the build now walks `public/simulations/fig13/` as well. Fig. 13 stays English-only by default, so the live
  site and `--check` are unchanged; `--fig13` (or env `I18N_FIG13=1`, needed by `fill.py`) builds it as a preview.
  Preview build: 2822 pieces on the main page, 44-155 on the three top-level subpages, 1-22 on each fig13/ page.
- Glossary: `docs/glossary.md`, section "Fig. 13: Strike a pendulum once", with sources (Damascus Academy physics 2015 and
  maths 2018 dictionaries via arabterm; German/Arabic Wikipedia via the API).
- Sample: chapter 1, sections 1.1-1.4 (23 pieces, 777 English words) in both languages. Templates with the English maths put
  back by script: `notes/fig13/i18n/sample/ch1_templates.py`, `make_tr.py`; stored in
  `i18n/{de,ar}/simulations__momentum-spirographs.html.json`. 46 entries pass apply_review's checks (tags, maths in order, numbers).

## Found while checking the sample (preview only, nothing live)
- The English Fig. 13 page does not load `styles/i18n.css`, so on the Arabic page KaTeX ran right to left. With the link added
  (preview worktree) every formula is left to right. Final pass: add the link (and the language switch markers) in the page
  generator `tools/fig13/story_build.py` / `build_page.py`, not by hand.
- fold.js meta line in Arabic reads "2 إطاران" (numeral plus dual): a plural entry in strings.json, site-wide, pre-existing.

## Site-wide Arabic fixes made while checking the sample (go live with this PR)
- `isolate_ar()` in build.py: word joiner after a one-letter prefix before a formula (و stayed at a line end apart from its
  formula on the phone), right-to-left mark after each Arabic comma (a citation "تونغ، Classical Dynamics، §3.2" showed §3.2
  first), `§3.2` isolated as one left-to-right unit. All public/ar pages rebuilt; `--check` exit 0 (this also regenerated the
  stale Circular Wave Interference de/ar pages). Documented in docs/i18n.md "Right to left".
- Checked in headless Chromium at 390 and 1100 px: en/de/ar sample (sections 1.1-1.4) 0 pending, 0 katex errors, 0 page errors,
  0 overflow, KaTeX left to right.

## Plan for the full pass (after the merged page is live)
1. Rerun `build.py --fig13 --todo de|ar` on the merged page; translate chapter by chapter (Opus reviewers per chapter, both
   languages, glossary in the brief, output through apply_review checks).
2. Page generator: link `styles/i18n.css`, add `<!--I18N-SWITCH-->` and `<!--I18N-ALTERNATES-->` markers.
3. Stations (canvas text): wrap the English literals of `fillText` in `_t()` (line-neutral) in `scripts/fig13-*.js` and the
   fig13/ pages; add those files to `SCRIPTS` in build.py so `wanted()` asks for them; labels with numbers become one string
   with `{placeholders}`. Pages without sim.js need the one-line `_t` fallback.
4. Films: the MP4s have English burned in and no subtitle tracks. Plan: WebVTT tracks per language (`<track kind="subtitles"
   srclang="de|ar">`), text files in the repo next to the page (small text, not binaries), and translated captions/titles on the
   page. Re-rendering films per language would need renders (compute): only if Numa asks.
5. Remove Fig. 13 from the English-only default (drop `FIG13` from ENGLISH_ONLY), run `build.py`, `--check` green (also regenerate
   the stale Circular Wave Interference pages), screenshots en/de/ar at 1100 and 390 px, docs, PR, merge, verify live.
