#!/bin/bash
# Scaled rings: step 2h*sqrt(600/E), watch 3000*sqrt(600/E) units (same number of turns as 958 s at 600 J), gap pscale sqrt(E/600).
# Last line: the 4800 J ring again at half the step.
O=${1:-.}
for E in 1200 2400 4800; do
  f=$(python3 -c "import math;print(math.sqrt(600/$E))")
  python3 ring_cpu.py $E 2048 $(python3 -c "print(3000*$f)") $(python3 -c "print(2*$f)") $O/s$E.npz 1 $(python3 -c "print(1/$f)") | tee $O/s$E.json
done
f=$(python3 -c "import math;print(math.sqrt(600/4800))")
python3 ring_cpu.py 4800 2048 $(python3 -c "print(3000*$f)") $(python3 -c "print($f)") $O/s4800_half.npz 1 $(python3 -c "print(1/$f)") | tee $O/s4800_half.json
