#!/bin/bash
# Trunk windows at 60 and 120 deg, half-width 8 deg * 600/E, 768 starts each, E = 600 ... 19200 J; then the 84 deg finger at 1200 J.
O=${1:-.}
for E in 600 1200 2400 4800 9600 19200; do for c in 60 120; do
  w=$(python3 -c "print(8*600/$E)")
  python3 window_cpu.py $E $(python3 -c "print($c-$w)") $(python3 -c "print($c+$w)") 768 $O/w${E}_$c.npz | tee -a $O/windows.jsonl
done; done
python3 window_cpu.py 1200 80 90 1024 $O/finger1200_84.npz | tee -a $O/windows.jsonl
