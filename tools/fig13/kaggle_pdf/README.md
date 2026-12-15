# How Fig. 13 was computed on Kaggle: the LaTeX computation document

Built in our own container; nothing in it is recomputed. Sources: the pinned scripts (tools/kaggle/pinned-code/), the run records
read back from R2, notes/fig13/kaggle/{pins.md, survey.json}.

- `preamble.tex`: the house preamble of tools/fig13/book/book.tex (Latin Modern, KOMA scrbook, 17 x 24 cm), copied by hand.
- `comp.tex`: the document (15 December 2026: full, 37 pages): physics, kernel, the v4 run in full, the register and one card per job (`runs.tex`), how to repeat a job, checks, what was not recorded, software versions, every library function (`libtable.tex`).
- `gen_runs.py`, `jobs.py`: read the JOBS tables of the six record notebooks and write `runs.tex`; `page_d.py` fills Table D.1 of page Appendix D.
- `survey.py`: reads every pinned script with Python's ast module (never imports or runs it) and writes notes/fig13/kaggle/survey.json.
- `gen_tables.py`: turns survey.json into `libtable.tex`, one row per library function with the scripts that call it.

Build: `python3 gen_runs.py`, `python3 gen_tables.py`, then `lualatex comp.tex` twice, then `python3 ../book/check_log.py comp.log`.
Upload: transit branch film-transit-book-* with tools/fig13/book/land.yml, as for the book.

In R2: `data/fig13/kaggle-pdf/2026-12-14/fig13-kaggle-computations.pdf` and `p-01.png` to `p-37.png` (index `notes/fig13/runs/r2/fig13-kaggle-pdf.json`).
