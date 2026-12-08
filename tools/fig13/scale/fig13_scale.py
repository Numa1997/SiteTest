# The Fig. 13 colour scale of parting time (8 Dec 2026, Numa via the coordinator), built once from the stored eyetime1 data and then frozen.
#   F(t): share of parted kicks (wide view, out to 600 J, watch 2000 s) with parting time <= t   (empirical, from wide_t.bin)
#   G(t): (ln t - ln 0.3) / (ln 10000 - ln 0.3), clamped to 0..1
#   s(t) = 1 - (0.7 F + 0.3 G): 1 for the earliest partings, 0 for the latest; tabulated at 64 knots in ln t from 0.3 s to 10 000 s,
#   linear in ln t between knots. Colour: stops at s = 0, 0.2, ..., 1, interpolated in CIELAB; never parted = black.
# Usage: python3 fig13_scale.py wide_t.bin OUT.json
import sys, json, math, numpy as np
STOPS = [(0.0, '#2a0005'), (0.2, '#6a0010'), (0.4, '#d01020'), (0.6, '#ff6b5e'), (0.8, '#ff9a2e'), (1.0, '#ffe94a')]
T0, T1, NK = 0.3, 10000.0, 64
def hex2rgb(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
def srgb2lin(c): c = c / 255; return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def lin2srgb(l): l = np.clip(l, 0, 1); return 255 * np.where(l <= 0.0031308, 12.92 * l, 1.055 * l ** (1 / 2.4) - 0.055)
M = np.array([[0.4124564, 0.3575761, 0.1804375], [0.2126729, 0.7151522, 0.0721750], [0.0193339, 0.1191920, 0.9503041]]); WP = np.array([0.95047, 1.0, 1.08883])
def f(x): return np.where(x > (6 / 29) ** 3, np.cbrt(x), x / (3 * (6 / 29) ** 2) + 4 / 29)
def finv(y): return np.where(y > 6 / 29, y ** 3, 3 * (6 / 29) ** 2 * (y - 4 / 29))
def rgb2lab(c):
    xyz = M @ srgb2lin(np.asarray(c, float)) / WP; fx, fy, fz = f(xyz); return np.array([116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)])
def lab2rgb(lab):
    L, a, b = lab; fy = (L + 16) / 116; xyz = np.array([finv(fy + a / 500), finv(fy), finv(fy - b / 200)]) * WP; return lin2srgb(np.linalg.solve(M, xyz))
def colour_at(s):
    for (s0, h0), (s1, h1) in zip(STOPS[:-1], STOPS[1:]):
        if s <= s1 + 1e-12: u = (s - s0) / (s1 - s0); return lab2rgb(rgb2lab(hex2rgb(h0)) * (1 - u) + rgb2lab(hex2rgb(h1)) * u)
def contrast(c):
    y = srgb2lin(np.asarray(c, float)) @ np.array([0.2126, 0.7152, 0.0722]); return (y + 0.05) / 0.05
if __name__ == '__main__':
    t = np.fromfile(sys.argv[1], np.float32).astype(np.float64); t = np.sort(t[t >= 0]); n = t.size
    tk = np.exp(np.linspace(math.log(T0), math.log(T1), NK)); F = np.searchsorted(t, tk, side='right') / n
    G = np.clip((np.log(tk) - math.log(T0)) / (math.log(T1) - math.log(T0)), 0, 1); s = 1 - (0.7 * F + 0.3 * G)
    assert np.all(np.diff(s) <= 0), 's must fall with t'
    lut = [[int(round(v)) for v in np.clip(colour_at(x), 0, 255)] for x in np.linspace(0, 1, 1024)]
    Ls = [float(rgb2lab(hex2rgb(h))[0]) for _, h in STOPS]; Llut = [float(rgb2lab(np.array(c, float))[0]) for c in lut]; Lraw = [float(rgb2lab(np.clip(colour_at(x), 0, 255))[0]) for x in np.linspace(0, 1, 1024)]
    sAt = lambda tt: float(np.interp(math.log(tt), np.log(tk), s))
    dark = lut[int(round(sAt(2000.0) * 1023))]
    dec = [(a, b) for a, b in [(0.3, 1), (1, 10), (10, 100), (100, 1000), (1000, 2000), (2000, 10000)]]
    out = dict(what='Fig. 13 colour scale of parting time t (8 Dec 2026). s = 1 - (0.7 F + 0.3 G), frozen at 64 knots in ln t; colour from stops interpolated in CIELAB; never parted = black #000000.',
        built_from=dict(data='wide view, eyetime1 + stored eye, out to 600 J, watch 2000 s (wide_t.bin)', parted_kicks=int(n), t_min=float(t[0]), t_max=float(t[-1])),
        rule=dict(F='share of parted kicks with parting time <= t', G='(ln t - ln 0.3) / (ln 10000 - ln 0.3), clamped 0..1', s='1 - (0.7 F + 0.3 G); interpolate linearly in ln t between knots; t < 0.3 s: s = 1, t > 10000 s: s = 0'),
        knots=[[float(a), float(b)] for a, b in zip(tk, s)], stops=[[a, h] for a, h in STOPS], never='#000000',
        lut_1024=lut, measured=dict(L_star_at_stops=[round(v, 2) for v in Ls], L_star_rising_unrounded=bool(np.all(np.diff(Lraw) > 0)), L_star_never_falls_in_8bit=bool(np.all(np.diff(Llut) >= 0)),
            colour_at_2000s=dark, s_at_2000s=round(sAt(2000.0), 4), contrast_vs_black_at_2000s=round(float(contrast(dark)), 2),
            contrast_vs_black_at_s0=round(float(contrast(lut[0])), 2), contrast_vs_black_at_958s=round(float(contrast(lut[int(round(sAt(958.0) * 1023))])), 2),
            share_of_colour_range=[dict(from_s=a, to_s=b, share=round(sAt(a) - sAt(b), 4)) for a, b in dec]))
    json.dump(out, open(sys.argv[2], 'w'), indent=1); print(json.dumps(out['measured'], indent=1)); print('F(10 s) =', float(np.searchsorted(t, 10, side='right') / n))
