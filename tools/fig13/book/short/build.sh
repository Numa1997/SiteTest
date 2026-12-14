#!/bin/bash
# Build the short Fig. 13 book.   tools/fig13/book/short/build.sh <work-dir>
# Needs lualatex (texlive-luatex, -latex-extra, -science, lmodern), pandoc, python3 with numpy, matplotlib, pillow, cairosvg,
# the film stills from stills.cjs in <work-dir>/films and the living-scene stills from scenes.cjs in <work-dir>/scenes (see README.md).
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); W=${1:?work dir}; mkdir -p "$W/fig" "$W/tex"
[ -n "${SKIP_FIGS:-}" ] || python3 "$HERE/figs.py" "$W/fig"
python3 "$HERE/art.py" "$W/scenes" "$W/fig" "$W/maps" > "$W/art.log"   # living scenes (scenes.cjs) and plates
python3 "$HERE/short.py" "$W/tex"
cp "$HERE"/tex/*.tex "$W/tex/"
python3 "$HERE/films.py" "$W/films" "$W/tex" "$W/fig"
cp "$HERE/short.tex" "$W/"
cd "$W" && export TEXINPUTS=".:./tex:"
for i in 1 2 3; do lualatex -interaction=nonstopmode -halt-on-error short.tex > build.log 2>&1 || { tail -40 build.log; exit 1; }; done
echo "built $W/short.pdf: $(pdfinfo short.pdf | grep Pages)"
