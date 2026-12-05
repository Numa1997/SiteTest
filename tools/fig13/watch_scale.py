# Fig. 13 deep: one fixed colour scale of elapsed time, the same on every picture and at every watch length (user, 3 December 2026):
# dark red -> red -> salmon for kicks that part by 96 s, then green to 300 s, then yellow to 958 s (3000 units). (Blue until 5 December 2026.)
# A picture at watch T shows a kick in its colour if t* <= T, else black. The bar never changes; only how much of it is used.
# Same pattern as the ratio study's sliders (notes/fig13/ratio-study/state-prompt-b.md): every slider position is drawn from stored
# data, the colour bar is fixed, nothing is recomputed for display.
import math, numpy as np
UNIT = math.sqrt(1 / 9.8)
ANCHORS = [(0.3, (0.16, 0.04, 0.05)), (3.0, (0.48, 0.08, 0.09)), (20.0, (0.80, 0.18, 0.14)), (96.0, (0.98, 0.56, 0.46)),
           (300.0, (0.40, 0.85, 0.45)), (958.0, (0.99, 0.91, 0.15))]          # (seconds, sRGB 0..1)
# 5 December 2026 (Numa: "red everywhere"): the blues became reds; dark red 0.3 s, red 3 s, bright red 20 s, salmon 96 s; green 300 s
# and yellow 958 s unchanged. Until then: navy (0.06, 0.07, 0.18), blue (0.12, 0.22, 0.50), mid blue (0.20, 0.50, 0.78), light blue (0.45, 0.75, 0.92).
T_LO, T_HI = ANCHORS[0][0], ANCHORS[-1][0]
WATCHES_UNITS = [10, 30, 100, 300, 1000, 3000]
def pos(t): return np.clip(np.log(np.clip(t, T_LO, T_HI) / T_LO) / math.log(T_HI / T_LO), 0, 1)
XS = np.array([pos(a) for a, _ in ANCHORS]); RGB = np.array([c for _, c in ANCHORS]) * 255
def colour(t, watch_s):
    t = np.asarray(t, float); u = pos(t); rgb = np.stack([np.interp(u, XS, RGB[:, k]) for k in range(3)], -1)
    rgb[(t < 0) | (t > watch_s * (1 + 1e-9))] = 0; return rgb
