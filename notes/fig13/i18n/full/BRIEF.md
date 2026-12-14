# Brief for one Fig. 13 translator (one batch, one language)

You translate one batch of the Fig. 13 page of Phyein Usul (phyeinusul.com, repo at /home/claude/SiteTest) from English into
German (`de`) or Arabic (`ar`). The page is a lecture-note story about a double pendulum struck once, for undergraduates and
school students. Quality bar: a careful physics professor who is a native speaker. Physics exact, everyday words where the English
uses everyday words.

## Read first (only these)
- `docs/glossary.md`: sections "Physics" and "Fig. 13: Strike a pendulum once" and "Writing conventions". Use these terms. A term
  that is not there: choose the standard textbook term (German: German university textbooks; Arabic: the Damascus Academy usage
  the glossary follows) and use it the same way every time in your batch; list it in your report.
- `docs/i18n.md`, section "Conventions".
- Style samples already on the site: `i18n/<lang>/simulations__momentum-spirographs.html.json` (chapter 1 of this page) and
  `i18n/<lang>/simulations__Double Pendulum.html.json` (field `tr`).

## Input and output
- Input: `<DIR>/bNN.json` = `{"words": …, "pages": {page: {key: English}}}`. Tags and maths are masked as tokens such as
  `⟪3 b⟫`, `⟪4 /b⟫`, `⟪5 m⟫` (m = a formula, otherwise the HTML tag name).
- Output: JSON files `<DIR>/out/<lang>_bNN_01.json`, `_02.json`, … each `{key: translation}` with at most 50 entries, in the
  batch order. Write the first file after the first 50 entries and keep going: you may be stopped at any time, and what is on
  disk counts. Never rewrite a finished part file except to fix a problem the checker reported.
- Check: `python3 /home/claude/SiteTest/notes/fig13/i18n/full/check.py <DIR> <lang> NN` lists every entry that is missing or
  breaks a rule. Run it after each part and at the end; finish with 0 problems.

## Rules the checker enforces
- Keep every token `⟪n …⟫` exactly, each once, **in the same order as the English**. If the natural word order would move a
  formula or a tag, rebuild the sentence so the order stays (this is always possible).
- Keep every number written outside the tokens, as digits, with the decimal point (never words, never a decimal comma, never
  Arabic-Indic digits). "two rods" may become a word; a digit stays a digit.
- Keep a leading or trailing space if the English has one; never add one.
- Keep `{placeholders}` and `⟦…⟧` markers as they are.

## Rules the checker cannot see
- Translate meaning, not words. Every claim, number, condition and hedge of the English stays; nothing is added.
- Code, file names, keys and identifiers inside `code` tokens stay as they are (they are masked anyway). Plain-text identifiers
  such as `islands_combined.json` outside tokens stay in Latin letters, unchanged.
- Units: SI, as in the English (s, m, kg, J, rad/s). In German, "s" stays "s"; in Arabic text, keep the Latin unit symbols after
  the number ("12 J"), as the site does; the build isolates them.
- Figure, equation, section and chapter numbers stay as in the English ("Figure 9.1" → "Abbildung 9.1" / "الشكل 9.1";
  "Eq. (2.3)" → "Gl. (2.3)" / "المعادلة (2.3)").
- Titles of books and papers stay in Latin letters as written. People's names: German unchanged; Arabic in running text in Arabic
  letters (تونغ، هايل، دولين، كونيغ), in reference lists unchanged.
- German: "Sie" for the reader; correct gender and case; normal German compounds; quotation marks „…“.
- Arabic: Modern Standard Arabic as in a good Syrian or Egyptian university textbook; the reader addressed as "أنت" where the
  English says "you"; Arabic comma، and semicolon؛ ; quotation marks «…»; no tatweel; full agreement of number and gender.
  A one-letter prefix written before a formula token (و، ب، ل، ف، ك) is fine: the build keeps it on the formula's line.
- Quotations from sources are translated and marked "(unsere Übersetzung)" / "(ترجمتنا)" after the closing mark, as chapter 1 does,
  unless the English quote is a title.
- Short UI words (button labels, "Play", "Read a start") translate plainly and consistently.

## Report (final message, under 150 words)
Entries done / total, checker problems left (must be 0), terms you chose that are not in the glossary (English → yours), and any
place where the English itself looks wrong (say where; do not change the meaning to fix it).

## Fixed choices (added 14 Dec 2026 after the first round; use them)
- German: The working → Die Rechnung; Fact / Inference / Open → Fakt / Folgerung / Offen; Data note → Datennotiz; Checks → Proben;
  lap → Runde; lobe → Schleife; pure spin / pure fold → reine Drehung / reine Faltung; strobe → Stroboskop; floor → Boden;
  return map → Rückkehrabbildung.
- Arabic: The working → خطوات الحساب; Fact / Inference → حقيقة / استنتاج; Data note → ملاحظة البيانات; leaf (of the book) →
  الصفحة; book → الكتاب; floor (energy surface) → الأرضيّة; strobe / flash → الوامض / ومضة; return map → تطبيق العودة;
  action → الفعل; spin / fold → الدوران / الطيّ.
