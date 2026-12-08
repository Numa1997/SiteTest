# Fig. 13 deep: one fixed colour scale of elapsed time, the same on every picture and at every watch length (user, 3 December 2026):
# dark red (0.3 s) -> red -> orange-red (20 s) -> orange (96 s) -> amber (300 s) -> pale gold (958 s). (Blue until 5 December 2026.)
# A picture at watch T shows a kick in its colour if t* <= T, else black. The bar never changes; only how much of it is used.
# Same pattern as the ratio study's sliders (notes/fig13/ratio-study/state-prompt-b.md): every slider position is drawn from stored
# data, the colour bar is fixed, nothing is recomputed for display.
import math, numpy as np
UNIT = math.sqrt(1 / 9.8)
# The scale (5 December 2026, Numa: "red everywhere", "colour could be way better"): one warm family in OKLCH, built and measured with the
# dataviz skill's rule for magnitude (one hue family, lightness rising evenly, never a rainbow). Lightness rises from 0.34 to 0.96
# evenly with log t*, the hue stays red through the bulk of partings and turns orange then gold for late ones, chroma is the most sRGB
# allows (at most 0.20). Measured: lightness strictly rising; perceived step size (OKLab) uniform within a factor 1.27; the fastest
# colour is far from black (dE 37), so "not parted" is never confused with "parted at once".
# Earlier scales: until 5 December 2026 navy (0.06, 0.07, 0.18), blue (0.12, 0.22, 0.50), mid blue (0.20, 0.50, 0.78), light blue
# (0.45, 0.75, 0.92), green (0.40, 0.85, 0.45), yellow (0.99, 0.91, 0.15) at 0.3, 3, 20, 96, 300, 958 s; for a few hours the same with reds.
def oklab_to_srgb(L, a, b):
    l_ = L + 0.3963377774*a + 0.2158037573*b; m_ = L - 0.1055613458*a - 0.0638541728*b; s_ = L - 0.0894841775*a - 1.2914855480*b
    l, m, s = l_**3, m_**3, s_**3
    r = 4.0767416621*l - 3.3077115913*m + 0.2309699292*s; g = -1.2684380046*l + 2.6097574011*m - 0.3413193965*s; bb = -0.0041960863*l - 0.7034186147*m + 1.7076147010*s
    lin = np.stack([r, g, bb], -1)
    return np.where(lin <= 0.0031308, 12.92*lin, 1.055*np.clip(lin, 0, None)**(1/2.4) - 0.055)
def scale(x):
    """x in [0, 1] (log position of t* from 0.3 s to 958 s) -> sRGB 0..1. Lightness 0.34 -> 0.96 evenly; hue 24 deg (red) held through the bulk, turning to 96 deg (gold) for late partings;
    chroma as high as sRGB allows, capped at 0.20, eased off near both ends."""
    x = np.asarray(x, float); L = 0.34 + 0.62 * x; h = np.deg2rad(24 + 72 * x ** 2.4); Cmax = 0.20 * (0.55 + 0.45 * np.sin(np.pi * np.clip(x * 0.9 + 0.1, 0, 1)))
    out = np.zeros(x.shape + (3,)); lo = np.zeros_like(x); hi = Cmax.copy()
    for _ in range(40):                                                     # largest chroma inside sRGB, by bisection
        C = (lo + hi) / 2; c = oklab_to_srgb(L, C*np.cos(h), C*np.sin(h)); ok = ((c >= -1e-6) & (c <= 1 + 1e-6)).all(-1)
        lo = np.where(ok, C, lo); hi = np.where(ok, hi, C)
    return np.clip(oklab_to_srgb(L, lo*np.cos(h), lo*np.sin(h)), 0, 1)
LUT = np.round(255 * scale(np.linspace(0, 1, 256))).astype(np.uint8)   # 256 steps along log t*, the table every painter uses
ANCHORS = [(t, tuple(float(v) for v in scale(np.array(math.log(t / 0.3) / math.log(958 / 0.3))))) for t in (0.3, 3.0, 20.0, 96.0, 300.0, 958.0)]
T_LO, T_HI = ANCHORS[0][0], ANCHORS[-1][0]
WATCHES_UNITS = [10, 30, 100, 300, 1000, 3000]
def pos(t): return np.clip(np.log(np.clip(t, T_LO, T_HI) / T_LO) / math.log(T_HI / T_LO), 0, 1)
XS = np.array([pos(a) for a, _ in ANCHORS]); RGB = np.array([c for _, c in ANCHORS]) * 255
def colour(t, watch_s):
    """sRGB 0..255 (float) of each t* (seconds) on the fixed scale; black where t < 0 (not parted) or t > watch_s."""
    t = np.asarray(t, float); u = pos(t) * 255; i = np.clip(np.floor(u).astype(int), 0, 254); f = (u - i)[..., None]
    rgb = (1 - f) * LUT[i] + f * LUT[i + 1]
    rgb[(t < 0) | (t > watch_s * (1 + 1e-9))] = 0; return rgb

# ---------------------------------------------------------------------------------------------------------------------------------
# Scale "yr" (Numa, 8 December 2026: "no orange"; stops fixed by Numa the same afternoon as one continuous ramp
# black, dark red, red, light red, yellow; relayed by the coordinator, the same in every Fig. 13 thread).
# For ALL Fig. 13 parting-time pictures from 8 December 2026 on. The scale above stays unchanged: earlier maps and films were painted with it.
#   never parted within the watch: pure black #000000;
#   parted: position s = ln(t / 0.3 s) / ln(10000 s / 0.3 s), clamped to 0..1 (domain fixed at 0.3 s .. 10 000 s, whatever the watch);
#   colour interpolated linearly in sRGB (0..255) between the stops  s = 0 (0.3 s) yellow #ffe94a,  s = 0.15 (1.43 s) light red #ff6b5e,
#   s = 0.40 (19.2 s) red #e00f1a,  s = 1 (10 000 s) dark red #6a0010.  Earliest partings yellow, latest dark red, never parted black.
# A watch of 100 units = 31.94 s ends at s = 0.448. Change a stop only together with the other threads (coordinator).
YR_T_LO, YR_T_HI = 0.3, 10000.0
YR_STOPS = [(0.0, (0xff, 0xe9, 0x4a)), (0.15, (0xff, 0x6b, 0x5e)), (0.40, (0xe0, 0x0f, 0x1a)), (1.0, (0x6a, 0x00, 0x10))]
def yr_pos(t):
    """position s on scale yr of parting times t (s): ln(t/0.3)/ln(10000/0.3), clamped to 0..1"""
    t = np.asarray(t, float); return np.clip(np.log(np.clip(t, 1e-12, None) / YR_T_LO) / math.log(YR_T_HI / YR_T_LO), 0, 1)
def yr_of_pos(s):
    """sRGB 0..255 (float) at positions s, linear between the stops"""
    s = np.asarray(s, float); xs = np.array([a for a, _ in YR_STOPS]); C = np.array([c for _, c in YR_STOPS], float)
    return np.stack([np.interp(s, xs, C[:, k]) for k in range(3)], -1)
def colour_yr(t, watch_s):
    """sRGB 0..255 (float) of each t* (s) on scale yr; black where t < 0 (not parted) or t > watch_s"""
    t = np.asarray(t, float); rgb = yr_of_pos(yr_pos(t)); rgb[(t < 0) | (t > watch_s * (1 + 1e-9))] = 0; return rgb
YR_LUT = np.round(yr_of_pos(np.linspace(0, 1, 256))).astype(np.uint8)   # 256 steps along s, for colour bars and viewers
