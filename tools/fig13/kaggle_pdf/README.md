# How Fig. 13 was computed on Kaggle: the LaTeX computation document

Built in our own container; nothing in it is recomputed. Sources: the pinned scripts (tools/kaggle/pinned-code/), the run records
read back from R2, notes/fig13/kaggle/{pins.md, survey.json}.

- `preamble.tex`: the house preamble of tools/fig13/book/book.tex (Latin Modern, KOMA scrbook, 17 x 24 cm), copied by hand.
- `comp.tex`: the document. 14 December 2026: test pages only (cover, contents, physics, kernel, one run card v4, library appendix).
- `survey.py`: reads every pinned script with Python's ast module (never imports or runs it) and writes notes/fig13/kaggle/survey.json.
- `gen_tables.py`: turns survey.json into `libtable.tex`, one row per library function with the scripts that call it.

Build: `python3 gen_tables.py`, then `lualatex comp.tex` twice, then `python3 ../book/check_log.py comp.log`.
Upload: transit branch film-transit-book-* with tools/fig13/book/land.yml, as for the book.
