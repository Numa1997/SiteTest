#!/bin/bash
# Build the Fig. 13 book: tools/fig13/book/build.sh <work-dir> <media-spec.json> [a4]
# The work dir must hold img/ with the pictures the spec names. Needs lualatex (TeX Live 2023: texlive-luatex,
# texlive-latex-extra, texlive-science, lmodern) and pandoc.
set -e
HERE=$(cd "$(dirname "$0")" && pwd); W=$1; SPEC=$2; FMT=${3:-book}
python3 "$HERE/md2tex.py" "$W"
python3 "$HERE/media.py" "$SPEC" "$W"
cp "$HERE/book.tex" "$W/book.tex"
cd "$W"
printf '\\def\\bookformat{%s}\\input{book}\n' "$FMT" > main.tex
for i in 1 2 3; do lualatex -interaction=nonstopmode -halt-on-error main.tex > run.log 2>&1 || { tail -30 run.log; exit 1; }; done
python3 "$HERE/check_log.py" main.log
