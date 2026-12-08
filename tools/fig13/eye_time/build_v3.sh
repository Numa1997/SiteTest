#!/usr/bin/env bash
# Film "The eye, in time", version 3, on the endless eye watch (energy-corrected) at 2000 s: fetch, build the data, check, render.
#   tools/fig13/eye_time/build_v3.sh WORK_DIR [CKPT_KEY]
# CKPT_KEY default: the watch's checkpoint at 2000 s (step 4 800 000 at 0.4167 ms). Upload to R2 is a separate, deliberate step.
set -euo pipefail
WORK=$1; KEY=${2:-data/fig13/fractal-time/eye-live/v1/state/k0004800000.npz}
REPO=$(cd "$(dirname "$0")/../../.." && pwd); cd "$REPO"; mkdir -p "$WORK"
[ -f "$WORK/in/setup__setup.npz" ] && [ -f "$WORK/in/state__$(basename "$KEY")" ] || \
  tools/fig13/eye_time/fetch_r2.sh "$WORK/in" data/fig13/fractal-time/eye-live/v1/setup/setup.npz "$KEY"
python3 tools/fig13/eye_time/eye_live_data.py "$WORK/in/setup__setup.npz" "$WORK/in/state__$(basename "$KEY")" "$WORK/fig13-scale-v2.json" "$WORK/data" | tee "$WORK/data.log"
cp "$WORK/fig13-scale-v2.json" "$WORK/data/"
ln -sfn "$WORK/data" tools/fig13/gift/eyelive
URL="http://127.0.0.1:8765/tools/fig13/gift/eye-in-time-v3.html?assets=eyelive/"
mkdir -p "$WORK/chk"; node .claude/skills/explainer-film/scripts/check_film.cjs "$URL" "$WORK/chk" 105 375 1740 2468 3915 4380 5130 6210 6900 7755 8445 | tee "$WORK/check.log"
if grep -q FAIL "$WORK/check.log"; then echo "checks failed: not rendering"; exit 1; fi
python3 .claude/skills/explainer-film/scripts/contact_sheet.py "$WORK/chk" "$WORK/sheet"
[ -n "${CHECK_ONLY:-}" ] && exit 0
mkdir -p "$WORK/frames"; node tools/fig13/eye_time/render_par.cjs "$URL" "$WORK/frames" 4
ffmpeg -y -loglevel error -framerate 30 -i "$WORK/frames/f%05d.jpg" -c:v libx264 -crf 23 -preset medium -pix_fmt yuv420p -movflags +faststart "$WORK/eye-in-time-v3.mp4"
ffprobe -v error -show_entries format=duration,size:stream=width,height,nb_frames -of csv=p=0 "$WORK/eye-in-time-v3.mp4"
