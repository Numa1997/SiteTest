#!/bin/bash
# Lyapunov exponents on the same trunk windows as run_windows.sh: 60 and 120 deg, half-width 8 deg * 600/E, 768 starts, 600 ... 19200 J.
O=${1:-.}
for E in 600 1200 2400 4800 9600 19200; do for c in 60 120; do
  w=$(python3 -c "print(8*600/$E)")
  python3 lyap_cpu.py $E $(python3 -c "print($c-$w)") $(python3 -c "print($c+$w)") 768 $O/L${E}_$c.npz | tee -a $O/lyap.jsonl
done; done
