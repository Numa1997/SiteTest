# Fig. 13 colour scale of parting time, version 2 (8 Dec 2026, Numa via the coordinator), built from the stored data and frozen.
# Kept from v1: u = ln t; F = share of parted kicks (wide view, 600 J, watch 2000 s) with parting time <= t; the CIELAB ramp; black = never parted.
# Changed: (1) s = 0 stop #5a000c (was #2a0005). (2) An open tail after 2000 s instead of the 2000-10 000 s band:
#   s(t) = s2000 / (1 + log10(t / 2000 s)) for t > 2000 s: every factor of ten in time gets a shrinking slice; never 0, never black.
#   v1 gave s2000 = 0.047 < 0.06, so (as the brief allows) the part up to 2000 s is re-weighted into [S_TAIL, 1] with S_TAIL = 0.06,
#   keeping the 0.7 / 0.3 mix:  s(t) = S_TAIL + (1 - S_TAIL) (1 - 0.7 F(t) - 0.3 G(t)),  G(t) = ln(t / 0.3 s) / ln(2000 s / 0.3 s) clamped 0..1.
#   Frozen as 64 knots in ln t from 0.3 s to 2000 s (linear in ln t between), the tail as a formula.
# Usage: python3 fig13_scale_v2.py wide_t.bin OUT.json
import sys, json, math, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__file__))
from fig13_scale import hex2rgb, rgb2lab, lab2rgb, contrast, srgb2lin
STOPS = [(0.0, '#5a000c'), (0.2, '#6a0010'), (0.4, '#d01020'), (0.6, '#ff6b5e'), (0.8, '#ff9a2e'), (1.0, '#ffe94a')]
T0, T_END, NK, S_TAIL = 0.3, 2000.0, 64, 0.06
def colour_at(s):
    for (s0, h0), (s1, h1) in zip(STOPS[:-1], STOPS[1:]):
        if s <= s1 + 1e-12: u = (s - s0) / (s1 - s0); return lab2rgb(rgb2lab(hex2rgb(h0)) * (1 - u) + rgb2lab(hex2rgb(h1)) * u)
PY = '''def fig13_s(t, knots, s_tail=0.06, t_end=2000.0):
    import math
    if t is None or t != t or t < 0: return None              # never parted (or no data): black
    if t > t_end: return s_tail / (1 + math.log10(t / t_end))  # open tail
    x = math.log(max(t, knots[0][0]))
    for (t0, s0), (t1, s1) in zip(knots[:-1], knots[1:]):
        if x <= math.log(t1): u = (x - math.log(t0)) / (math.log(t1) - math.log(t0)); return s0 + (s1 - s0) * u
    return knots[-1][1]
def fig13_rgb(t, knots, lut):
    s = fig13_s(t, knots)
    return (0, 0, 0) if s is None else tuple(lut[min(len(lut) - 1, max(0, round(s * (len(lut) - 1))))])'''
JS = '''function fig13S(t, knots, sTail = 0.06, tEnd = 2000) {
    if (!(t >= 0)) return null;                                   // never parted (or no data): black
    if (t > tEnd) return sTail / (1 + Math.log10(t / tEnd));      // open tail
    const x = Math.log(Math.max(t, knots[0][0]));
    for (let i = 0; i < knots.length - 1; i++) { const [t0, s0] = knots[i], [t1, s1] = knots[i + 1];
        if (x <= Math.log(t1)) { const u = (x - Math.log(t0)) / (Math.log(t1) - Math.log(t0)); return s0 + (s1 - s0) * u; } }
    return knots[knots.length - 1][1];
}
function fig13RGB(t, knots, lut) { const s = fig13S(t, knots); return s === null ? [0, 0, 0] : lut[Math.min(lut.length - 1, Math.max(0, Math.round(s * (lut.length - 1))))]; }'''
if __name__ == '__main__':
    t = np.fromfile(sys.argv[1], np.float32).astype(np.float64); t = np.sort(t[t >= 0]); n = t.size
    tk = np.exp(np.linspace(math.log(T0), math.log(T_END), NK)); F = np.searchsorted(t, tk, side='right') / n
    G = np.clip((np.log(tk) - math.log(T0)) / (math.log(T_END) - math.log(T0)), 0, 1); s = S_TAIL + (1 - S_TAIL) * (1 - 0.7 * F - 0.3 * G)
    assert np.all(np.diff(s) < 0) and abs(s[-1] - S_TAIL) < 1e-12
    knots = [[float(a), float(b)] for a, b in zip(tk, s)]
    lut = [[int(round(v)) for v in np.clip(colour_at(x), 0, 255)] for x in np.linspace(0, 1, 1024)]
    ns = {}; exec(PY, ns); sOf = lambda tt: ns['fig13_s'](tt, knots); rgb = lambda tt: ns['fig13_rgb'](tt, knots, lut)
    Lraw = [float(rgb2lab(np.clip(colour_at(x), 0, 255))[0]) for x in np.linspace(0, 1, 4096)]
    dec = [(0.3, 1), (1, 10), (10, 100), (100, 1000), (1000, 2000), (2000, 2e4), (2e4, 2e5), (2e5, 2e6)]
    cr = lambda tt: round(float(contrast(np.array(rgb(tt), float))), 3)
    out = dict(what='Fig. 13 colour scale of parting time, version 2 (8 Dec 2026). Up to 2000 s: s = 0.06 + 0.94 (1 - 0.7 F - 0.3 G), frozen at 64 knots in ln t; after 2000 s: s = 0.06 / (1 + log10(t / 2000 s)); colour from stops interpolated in CIELAB (1024-entry table, index round(s * 1023)); never parted = black #000000.',
        built_from=dict(data='wide view, eyetime1 + stored eye, out to 600 J, watch 2000 s (R2 data/fig13/fractal-time/2026-12-08/eye-in-time/wide_t.bin)', parted_kicks=int(n), t_min=float(t[0]), t_max=float(t[-1])),
        rule=dict(F='share of parted kicks with parting time <= t', G='ln(t / 0.3 s) / ln(2000 s / 0.3 s), clamped 0..1',
                  s_to_2000='0.06 + 0.94 (1 - 0.7 F - 0.3 G), linear in ln t between knots; t < 0.3 s: the first knot', tail='t > 2000 s: s = 0.06 / (1 + log10(t / 2000 s))',
                  why_reweighted='v1 weights put s(2000 s) at 0.047, below the 0.06 the brief asks the tail to start from; the part up to 2000 s is scaled into [0.06, 1], keeping 0.7 F + 0.3 G'),
        s_tail=S_TAIL, t_end=T_END, knots=knots, stops=[[a, h] for a, h in STOPS], never='#000000', lut_1024=lut,
        functions=dict(python=PY, javascript=JS),
        check_colours=[[tt, list(rgb(tt))] for tt in [0.3, 1, 3, 10, 30, 100, 300, 958, 2000, 2e4, 2e5]],
        measured=dict(L_star_at_stops=[round(float(rgb2lab(hex2rgb(h))[0]), 2) for _, h in STOPS], L_star_rising_strictly=bool(np.all(np.diff(Lraw) > 0)),
            contrast_vs_black={'958 s': cr(958), '2000 s': cr(2000), '20 000 s': cr(2e4), '200 000 s': cr(2e5), 's = 0 limit': round(float(contrast(hex2rgb(STOPS[0][1]))), 3)},
            colour_at={'958 s': list(rgb(958)), '2000 s': list(rgb(2000)), '20 000 s': list(rgb(2e4))},
            s_at={'958 s': round(sOf(958), 4), '2000 s': round(sOf(2000), 4), '20 000 s': round(sOf(2e4), 4), '200 000 s': round(sOf(2e5), 4)},
            share_of_colour_range=[dict(from_s=a, to_s=b, share=round(sOf(a) - sOf(b), 4)) for a, b in dec]))
    json.dump(out, open(sys.argv[2], 'w'), indent=1); print(json.dumps(out['measured'], indent=1))
