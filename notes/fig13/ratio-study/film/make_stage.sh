#!/bin/sh
# Usage: sh notes/fig13/ratio-study/film/make_stage.sh STAGE_DIR   (run from the repository root)
# Copies the film, the eight stored chaos pictures and the three house fonts into STAGE_DIR, ready to serve over HTTP.
set -e
D=$1; mkdir -p "$D/img" "$D/fonts"
cp notes/fig13/ratio-study/film/fractal-dive.html "$D/"
cp public/images/fig13/chaos-sheet-fine.webp public/images/fig13/chaos-eye-fine.webp public/images/fig13/chaos-zoom[0-5].webp "$D/img/"
cp public/fonts/instrument-serif/instrument-serif-400-latin.woff2 public/fonts/ibm-plex-sans/ibm-plex-sans-400-latin.woff2 public/fonts/ibm-plex-mono/ibm-plex-mono-400-latin.woff2 "$D/fonts/"
