#!/bin/bash
# Long watches, 10 000 s each (20 chunks of 500 s), 2048 starts per ring, state saved after every chunk.
# Order: 600 J, 200 J, 80 J, 2400 J. Re-running this script continues every ring from its last saved chunk.
cd "$(dirname "$0")"; O=${1:-../../../notes/fig13/tree-edges/long}
for E in 600 200 80 2400; do python3 ring_long.py $E 2048 500 20 $O/E$E >> $O/run.log 2>&1; done
echo "ALL DONE $(TZ=Europe/Berlin date)" >> $O/run.log
