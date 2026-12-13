# The Fig. 13 page as one PDF

One A4 file of https://phyeinusul.com/simulations/momentum-spirographs.html and everything it opens: the figures above the lecture
note, the films, the five interactive stations, the lecture note (chapters 0-21, appendices A-C), the three subpages with their own
notes, and the derivation PDF. Built from the live site, so it shows what a reader sees.

- **Equations** stay KaTeX text: Chromium prints them as vector glyphs, and equation numbers and cross-references stay links.
- **Films** cannot be trusted to play inside a PDF (phone readers and most desktop readers ignore embedded video). Each film is
  shown by stills taken from the film itself, the time under each, with title, running time, what you will see (`films.json`) and
  the https link that plays it. Films 1-13 of the panel are drawn live in the browser: their stills are the frames the film draws
  when asked for that frame (`window.renderFrame`, as the films panel does when one scrubs). The recordings (Film 14 v2, Film 15,
  Figure 10.2 v2, Film 13, Figure 20.4 v4) are cut by ffmpeg from the MP4 in R2.
- **Stations** are captured in several states (for the shape station, five shapes; for the eye-live recording, five clock times),
  with the live link.

## Steps (all in `tools/fig13/pdf/`)

| Step | File | Writes |
|---|---|---|
| 1 | `capture.cjs <base> <out>` | `live/*.jpg`, `stations/*.jpg`, `subpages/*.pdf`, `capture.json` |
| 2 | `stills.py <base> <out>` | `mp4/*.jpg`, `stills.json` |
| 2b | `shrink.py <out>` | the stills and captures at about 200 dpi of their printed size |
| 3 | `book.cjs <base> <out>` | `main.pdf` (cover, contents, page, films, stations, closing part), `book.json` |
| 4 | `assemble.py <out> <pdf> [--attach MB]` | the PDF: subpages and derivation appended, bookmarks, page numbers |
| 5 | `check.py <out> <pdf> <review>` | `check.json` and page pictures |
| 6 | `upload.py <transit>` | R2 `data/fig13/pdf/<date>/`, `r2-index.json` |
| 7 | `live_check.py <transit>` | size and SHA-256 of the file as the site serves it |

The contents' page numbers are where Chromium put each target: `book.cjs` prints the page, reads the named destinations
(`names.py`), fills the numbers in and prints again until they no longer change.

The container that writes the site cannot reach phyeinusul.com or R2, so the steps run in GitHub Actions: copy `land.yml` to
`.github/workflows/` on a branch `film-transit-pdf-<time>` (never on main) and push. The job commits its results to the branch
(`transit/`); every step has continue-on-error and writes to `transit/result.txt`, so the run never ends red. A second push with a file
`transit/upload` builds nothing and stores the PDF the first run committed (the one that was looked at). Delete the branch after.

The GitHub runner must be ubuntu-24.04 (Playwright 1.57 has no Chromium for 26.04). The container's proxy refuses branch deletion:
push a commit with both `transit/upload` and `transit/delete-branch`, and the workflow deletes its own branch.
