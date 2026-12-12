#!/usr/bin/env bash
# Film 14 on scale v2: whole render in N parallel browsers, then one MP4.
#   bash tools/fig13/film14_v2/run.sh WORKDIR [N]
# Needs: the v2 asset folders in tools/fig13/gift/{watch,strobe,wall,combined} (paint.py), and `python3 -m http.server 8766` in the repo root.
set -euo pipefail
claude-progress() { [ -n "${CLAUDE_PROGRESS_SH:-}" ] && bash "$CLAUDE_PROGRESS_SH" "$@"; return 0; }
W=$1; N=${2:-4}; HERE=$(cd "$(dirname "$0")" && pwd); URL=http://localhost:8766/tools/fig13/gift/fractal-watch-wall.html
mkdir -p "$W"; TOTAL=22920; STEP=$(( (TOTAL + N - 1) / N )); pids=()
for k in $(seq 0 $((N - 1))); do a=$((k * STEP)); b=$(( a + STEP < TOTAL ? a + STEP : TOTAL )); echo 0 > "$W/c$k"
  node "$HERE/render.cjs" "$URL" $a $b "$W/seg$k.mp4" "$W/c$k" > "$W/log$k" 2>&1 & pids+=($!); done
while :; do n=0; for k in $(seq 0 $((N - 1))); do c=$(cat "$W/c$k" 2>/dev/null); n=$((n + ${c:-0})); done; claude-progress -n film14-v2 "$n/$TOTAL" frames
  alive=0; for p in "${pids[@]}"; do kill -0 $p 2>/dev/null && alive=1; done; [ $alive = 0 ] && break; sleep 5; done
for p in "${pids[@]}"; do wait $p || { claude-progress -n film14-v2 fail "a worker failed: see $W/log*"; exit 1; }; done
: > "$W/list.txt"; for k in $(seq 0 $((N - 1))); do echo "file 'seg$k.mp4'" >> "$W/list.txt"; done
ffmpeg -y -loglevel error -f concat -safe 0 -i "$W/list.txt" -c copy -movflags +faststart "$W/film.mp4"
claude-progress -n film14-v2 done "$(du -h "$W/film.mp4" | cut -f1)"
ffprobe -v error -count_frames -show_entries stream=nb_read_frames,width,height,r_frame_rate -of csv "$W/film.mp4"
