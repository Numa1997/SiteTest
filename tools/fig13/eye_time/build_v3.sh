#!/usr/bin/env bash
# Film "The eye, in time", version 3, on the endless eye watch (energy-corrected): fetch, build the data, check, render.
#   tools/fig13/eye_time/build_v3.sh WORK_DIR [CKPT_KEY [SETUP_KEY]]
# CKPT_KEY default: the watch's checkpoint at 3900 s (step 9 360 000 at 0.4167 ms). For the 1024 merge, pass its checkpoint and setup keys:
# the grid size is read from setup.npz, nothing else changes. SHEAR_BLUE=1 paints the watch's shear flag blue-grey (default 0: colour by time).
# PAGE=eye-in-time-v4.html picks the film page (v4: height = parting speed), FRAMES the stills, OUTNAME the mp4 name.
# CHECK_ONLY=1 stops after the checks and the contact sheet. Upload to R2 is a separate, deliberate step.
set -euo pipefail
WORK=$1; KEY=${2:-data/fig13/fractal-time/eye-live/v1/state/k0009360000.npz}; SKEY=${3:-data/fig13/fractal-time/eye-live/v1/setup/setup.npz}
REPO=$(cd "$(dirname "$0")/../../.." && pwd); cd "$REPO"; mkdir -p "$WORK"
SF="$WORK/in/$(basename "$(dirname "$SKEY")")__$(basename "$SKEY")"; CF="$WORK/in/$(basename "$(dirname "$KEY")")__$(basename "$KEY")"
[ -f "$SF" ] && [ -f "$CF" ] || tools/fig13/eye_time/fetch_r2.sh "$WORK/in" "$SKEY" "$KEY"
python3 tools/fig13/eye_time/eye_live_data.py "$SF" "$CF" "$WORK/fig13-scale-v2.json" "$WORK/data" "${SHEAR_BLUE:-0}" | tee "$WORK/data.log"
cp "$WORK/fig13-scale-v2.json" "$WORK/data/"
ln -sfn "$WORK/data" tools/fig13/gift/eyelive
PAGE=${PAGE:-eye-in-time-v3.html}; URL="http://127.0.0.1:8765/tools/fig13/gift/$PAGE?assets=eyelive/"
mkdir -p "$WORK/chk"; node .claude/skills/explainer-film/scripts/check_film.cjs "$URL" "$WORK/chk" ${FRAMES:-105 375 1740 2468 3915 4380 5130 6210 6900 7755 8445} | tee "$WORK/check.log"
if grep -q FAIL "$WORK/check.log"; then echo "checks failed: not rendering"; exit 1; fi
python3 .claude/skills/explainer-film/scripts/contact_sheet.py "$WORK/chk" "$WORK/sheet"
[ -n "${CHECK_ONLY:-}" ] && exit 0
rm -rf "$WORK/frames"; mkdir -p "$WORK/frames"; node tools/fig13/eye_time/render_par.cjs "$URL" "$WORK/frames" 4
ffmpeg -y -loglevel error -framerate 30 -i "$WORK/frames/f%05d.jpg" -c:v libx264 -crf 23 -preset medium -pix_fmt yuv420p -movflags +faststart "$WORK/${OUTNAME:-eye-in-time-v3}.mp4"
ffprobe -v error -show_entries format=duration,size:stream=width,height,nb_frames -of csv=p=0 "$WORK/${OUTNAME:-eye-in-time-v3}.mp4"
