#!/bin/bash
# Starts the endless eye watch again after a container restart: engine.py resumes from its newest checkpoint (SHA-256 checked),
# live.py carries on with the stream. Does nothing for a process that is running, or if RUN/PAUSE exists (paused on purpose).
# Numa, 8 Dec 23:02 Berlin: the watch stops at 7200 s (--stop-s 7200).
RUN=/home/claude/work/eyelive/run1; T=/home/claude/work/tr/tools/fig13/eye_live
cd $T || exit 1
if ! pgrep -f "engine.py $RUN" >/dev/null && [ ! -e $RUN/PAUSE ]; then
  EYELIVE_BUILD=/home/claude/work/eyelive/build setsid nohup python3 engine.py $RUN --pictures --stop-s 7200 >> /home/claude/work/eyelive/run1.out 2>&1 < /dev/null & disown
  echo "$(date -u '+%F %T') engine started again" | tee -a /home/claude/work/eyelive/ensure.log
fi
if ! pgrep -f "live.py $RUN" >/dev/null; then
  setsid nohup python3 live.py $RUN >> /home/claude/work/eyelive/live.log 2>&1 < /dev/null & disown
  echo "$(date -u '+%F %T') live.py started again" | tee -a /home/claude/work/eyelive/ensure.log
fi
echo "uptime: $(uptime -p); last: $(tail -1 /home/claude/work/eyelive/run1.out | cut -c1-80)"
