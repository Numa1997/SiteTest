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

## Full pass (started 13 Dec 2026 23:00 Berlin+1, after the coordinator said the one-story page is live, PR 304/306)
- Pieces still missing: main page 2657 (92 000 words), subpages 403 (9 000 words), 10 script strings. Split into 12 batches
  (`notes/fig13/i18n/full/batches.py`), tags and maths masked as ⟪n tag⟫; translators follow `notes/fig13/i18n/full/BRIEF.md`;
  `check.py` unmasks and runs apply_review's checks; `check.py <dir> <lang> --assemble` writes fill.py input per page.
- Work copy (batches, masks, translators' output): /mnt/project-files/i18n-fig13/work/batches/ (project files, not git).
- 24 translators (one per batch and language) started 23:00 UTC; all but one stopped at 23:05 UTC on the account's 5-hour usage
  limit (resets 00:20 UTC). Done when stopped: about 1 900 of 5 700 entries pass the checker; ar b03 complete.
- Arabic terms that differ between batches, to unify before joining: "The working" (التفصيل / خطوات الحساب / الحساب / الاشتقاق /
  التفاصيل), "leaf" (الصحيفة / الصفحة), "floor" (الأرضيّة / الطابق).
- Stations: `_t()` wrapping (line-neutral) done in scripts/fig13-catalogue.js, fig13-eye.js, fig13-families.js, fig13-ratios.js
  (rest: ratios notes lines 165-198, fig13-straight.js); then add these scripts to SCRIPTS in build.py and translate strings.json.
- Still to do: page head markers (i18n.css link, I18N-ALTERNATES after fold.css line 13, I18N-SWITCH after </nav> line 403),
  drop FIG13 from ENGLISH_ONLY, build, --check, screenshots, film subtitle plan, docs, PR, merge, live check.
- Done in full before the pause: de b05, de b07, ar b03. German terms to unify: "The working" (Die Rechnung / Die Ausarbeitung /
  Der Rechenweg) and "pure spin" (reine Drehung / reines Drehen). English slips noticed by translators (report to Numa, do not fix
  silently): entry 3e9b0e4c1fd6 "the table on the air-hockey table" (probably "the pendulum"); c78b8d8bb269 "chapter 13.4" (section).

### 14 Dec 00:30 UTC, resumed
- Station strings wrapped in `_t` (fig13-straight.js done too); the 5 fig13 scripts added to SCRIPTS in build.py.
- Head (i18n.css, flip.js, ALTERNATES) and SWITCH markers added to momentum-spirographs, flower-hunt, butterfly-catch, butterfly-dashboard (line-neutral). fig13/*.html subpages have no top bar: no switch.
- All 20 unfinished batch agents resumed. de b12 done (458/458). Sweep later: de "dashboard → Armaturenbrett" (prefer "Dashboard"/"Übersicht"), de "apparatus → Darstellung".
- ar b12 done (458/458). Sweep: ar "Energy-limit ellipses" قطوع حدّ الطاقة → قطوع ناقصة لحدّ الطاقة; ar "cold read" القراءة الباردة (check against other batches).
- de b02 done (482/482). Sweep: de "cold read" (b02 unvoreingenommene Prüfung vs b12 unvoreingenommenes Lesen), de "pin" → Markierung.
- de b06 done (248/248). Sweep: de b06 left chart/subpage titles in English in quotes; subpages are translated too, so quote their German titles. bars: Regler (b06) vs Schieberegler (b12). English slip: 0c4ae2ddd6e6 cites (13.1) twice in a row.
- de b10 done (173/173). Sweep: ruler Maßstab (b02) vs Lineal (b10); de "291,000" → "291 000" (also check ar); English slip: "291,000" uses comma separator unlike elsewhere.
- ar b05 done (216/216). Sweep: ar cold read القراءة بعينٍ جديدة (b05) vs القراءة الباردة (b12): pick b05; ar thread سلسلة vs خيط.
- de b08 done (194/194). Sweep: de cold read kalte Lektüre (b08) → unify to "unvoreingenommenes Lesen"; loop vs lobe both Schleife in b08 (orbit loop → Bahnschleife?).
- de b01, ar b01 done (284/284 each). Sweep: de bench Prüfstand (b01) vs Werkbank (b06); de plate Platte (b01,b12) vs Tafel (b02); de phase-locked loop Phasenregelschleife (b01) vs Phasenregelkreis (b08); ar dashboard لوحة متابعة (b01) vs لوحة العدّادات (b12). English slip: flower-hunt 1be72346f775 "Hunting the rotating orbit pendulum" (find-replace leftover?).
- ar b10 done (173/173). Sweep: ar lap لفّة vs turn لفّة (b10) clash; ar beat نبضة. Check later: "section 50" references in note 18.1 (one-story page may have renumbered sections).
- ar b07 done (149/149). Sweep: ar lap لفّة (b01) vs دورة (b07); ar 7c457cd134a4 uses feminine فَرَاشَتُكِ (fix to neutral, drop full vowels).
- ar b06 done (248/248). Sweep: ar bench منضدة التجربة (b06) vs طاولة العمل (b01).
- de b04 done (213/213). Sweep: de fold through durchknicken (b06) vs durchklappen (b04); cold read kaltes Lesen (b04) 4th variant; "page sec. N" forms.
- ar b02 done (482/482). Kept existing site title رسوم السبيروغراف في فضاء الزخم. Remaining at 00:50: de b03 b09 b11, ar b04 b08 b11.
- ar b11 done (261/261). Sweep: ar bench منضدة الاختبار (b11), 3rd variant.
- de b09 done (187/187). Sweep: de leaf Blatt (b09) vs Buchblatt (b02); beat Takt (b09) vs Schlag (b10); swing Schaukel (b09) vs Auslenkung (b10).
- de b11, de b03 done: ALL GERMAN DONE. Sweep: de leaf Seite (b11) vs Buchblatt (b02,b03) vs Blatt (b09) → Buchblatt.
- 01:10 UTC: German sweep done (Dashboard, Prüfstand, unvoreingenommenes Lesen, Nachtplatte, Phasenregelkreis, Jacobi-Lineal, durchklappen, Blatt des Buchs, 291 000); all 12 de batches 0 problems; filled into i18n/de (23 pages, 0 untranslated). Arabic sweep done (لوحة القياس, المنضدة, القراءة بعينٍ جديدة, التحقّقات headings, فراشتك, 291 000); ar b04 still running. Station strings (161, 2801 words) sent to two agents; checker scratchpad/strings/check.py.
- 01:20 UTC: ar b04 done; ALL ARABIC PAGE TEXT stored in i18n/ar (23 pages, 0 untranslated).

## 14 Dec, SVG labels, gift film, sources (after compaction)
- build.py `cut(src, svg)`: on FIG13 pages inline SVG `<text>`/`<tspan>` words are pieces (100 labels: main page 83, butterfly-catch 17),
  translated by hand, Arabic mixed labels wrapped in U+2067…U+2069 (SVG stays LTR). Checked in screenshots, reading order right.
- live-gift.html: 8 captions through `_t`, `#stage` gets `left:0; top:0` (ar at 390 px overflowed to 1080 px). Stored in strings.json.
- The film pages bell/turning/together/dive/live-* are generated by tools/fig13/gift/publish_films.py from tools/fig13/gift/*.html:
  the i18n edits were ported to the sources (dive, together, morph, reem, catch); republishing gives identical files except
  live-catch.html and pendulum.js, where public already had the 12 Dec energy-zero and stability fixes that the sources lack
  (pre-existing drift, not mine; public copies kept).
- --check exit 0; net test clean except /r2 (local only). Next: commit, PR, merge, live check.

## 14 Dec 01:15 UTC, English slips fixed (coordinator: Numa said correct what is wrong without asking)
- ch. 09: "the table on the air-hockey table" → "the air-hockey table"; films.py: "chapter 13.4" → "§13.4"; story_build.py: (17.4) linked;
  ch. 11: duplicated (13.1) removed; ch. 14: "about seven minutes" → "about 400 s (almost seven minutes)", matching §12.6;
  ch. 15: "on two Kaggle T4 cards" → "run on Kaggle with two T4 graphics cards"; act-2 block: "it must be pushed as well" →
  "both rods must be pushed, the upper one 1.5 times as hard"; zoom block and fig13-families.js: 291,000 → 291 000;
  eye_long.py/fig-eyelong.svg and eye-live.html: 823,471 → 823 471 (eye-live fmt() now groups digits with spaces);
  flower-hunt title "Hunting the rotating orbit pendulum" → "Hunting the rotating orbits of the pendulum".
- Not changed: "page sec. N" references (they point at the old page, linked at its archived commit).
- German and Arabic pieces updated with the same fixes; --check exit 0.

## 14 Dec 01:30 UTC, Arabic film captions (Numa via coordinator: Arabic only, from the film pages' own text, stills first)
- Captions live in the film pages: tables SC [name, seconds, kicker, title, sentence] (eye, axes, derive, ruler), CAPS (reem/live-gift,
  construction, catch, dive, together), static h1/h2 (translated by build), canvas labels via label()/fillText, readouts (#read).
- Route: wrap them in _t() in tools/fig13/gift/<film>.html, publish_films.py, build.py; render frames from the ar/ copy
  (window.renderFrame, window.FILM.frames()) -> Arabic film. Fonts: @import ../../../public/fonts/arabic.css + 'Amiri' / 'Noto Naskh Arabic'
  in the stacks; canvas label direction per string; #read: direction ltr + unicode-bidi plaintext, Arabic lines right-aligned, LRI around
  number+unit and formulas in the Arabic strings, LRM on lines without letters.
- Done as the test: film 10 (eye.html), 72 ar strings. de strings for it missing (check red) -> branch not merged.
- Drift fixed: tools/fig13/gift/catch.html and pendulum.js now match the published copies (publish_films.py reproduces public exactly).
- transit.py PREFIX overridable by TRANSIT_PREFIX. Stills in R2: data/fig13/films-ar/stills-2026-12-14/ (run 49191721011).
- Speed: 0.045 s/frame (tall eye), 0.09 s/frame (wide turning), one browser; 4 cores.

### 14 Dec: full Arabic render of films 1 to 13 (Numa approved the stills; coordinator relay 01:29 UTC)
- Scope: wrap every remaining word of films 1 to 13 in `_t`, translate (ar 615 strings by this thread, de 687 by an agent so the
  build stays green), render the 13 Arabic films in this container, store each once in R2 (`data/fig13/films-ar/2026-12-14/`).
  Film 14 is not part of it. No Kaggle, no Numa computer.
- Bugs found by the probe (scratchpad probe_en.cjs: Latin strings drawn on an /ar/ film page) and fixed: axes/derive/ruler had
  `<script><script>` (fallback inserted twice: pages never got ready); KaTeX `\\text` words and ternary keys were not seen by
  `wanted()` (now `TX(_t('…'))` and two `_t` calls); KaTeX ran right to left on Arabic pages; canvas labels with default
  `textAlign = start` moved left off the canvas once drawn right to left (AR_JS now maps start/end to left/right).
- After the fixes the probe finds only formulas and units in Latin letters on all 13 films; stills of every film looked at.
- Render done 14 Dec 02:15 UTC (51 984 frames, 4 browsers, 20 min, no script errors), encoded at 30 fps (libx264 crf 18), stored
  once in R2 by transit run 49198276121 (each read back, SHA-256 matches): `data/fig13/films-ar/2026-12-14/fig13-film-NN-<name>-ar.mp4`,
  NN 01 gift, 02 construction, 03 catch, 04 dive, 05 together-phone, 06 together-wide, 07 turning-wheel, 08 turning-butterfly,
  09 bell, 10 eye, 11 axes, 12 derive, 13 ruler (249 MB together). Strings and fixes: PR 310 (squash 5e75f30). Not placed on any page.
