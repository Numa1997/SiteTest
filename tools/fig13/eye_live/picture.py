# Fig. 13, endless eye watch: one picture of the watch at a clock time, for a phone (portrait).
# Panel 1: every kick of the straightened view coloured by its parting time on the frozen Fig. 13 scale v2 (R2
# data/fig13/scale-tests/2026-12-08/fig13-scale-v2.json, its own python function and 1024-entry table, used as they are); black = not parted
# yet. Partings whose twin gap grew linearly (growth ratio >= 5, "shear": two regular orbits drifting apart in phase, not chaos) are never
# painted on the chaos scale: they get the muted blue-grey SHEAR.
# Panel 2: the same kicks in plain classes: parted by 2000 s (grey), parted after 2000 s by chaos (white), after 2000 s by shear
# (blue-grey), not parted (black). It exists because the scale's tail after 2000 s is a dark red close to black (contrast 1.49:1).
# Below: the scale bar with its formula, the clock and the run's numbers. Every pixel colour is the stored parting time put through
# phys.colour; nothing is smoothed (each kick fills a 2 x 2 pixel block).
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import phys

ROOT = os.path.abspath(os.path.join(phys.HERE, '..', '..', '..'))
def font(kind, size):
    f = {'sans': 'ibm-plex-sans/ibm-plex-sans-400-latin.woff2', 'mono': 'ibm-plex-mono/ibm-plex-mono-400-latin.woff2'}[kind]
    return ImageFont.truetype(os.path.join(ROOT, 'public/fonts', f), size)

BG = (14, 14, 18); INK = (236, 236, 236); DIM = (150, 150, 160); ZOOM = 2; SHEAR = (92, 110, 138)
_SC = {}
def scale(path=os.environ.get('EYELIVE_SCALE', '/home/claude/work/eyelive/in/fig13-scale-v2.json')):
    if not _SC:
        import json; J = json.load(open(path)); ns = {}; exec(J['functions']['python'], ns)
        _SC.update(J=J, s=lambda t: ns['fig13_s'](t, J['knots']), rgb=lambda t: ns['fig13_rgb'](t, J['knots'], J['lut_1024']))
    return _SC
def colour_v2(t):
    S = scale(); out = np.zeros((t.size, 3), np.uint8)
    for i, x in enumerate(t):
        if np.isfinite(x): out[i] = S['rgb'](float(x))
    return out

def render(path, G, t, clock, step_now=None, cls=None):
    N = int(G['N']); sel = G['sel']; R = math.sqrt(float(G['Kmax'])); n = sel.size
    W = N * ZOOM; M = 60; width = W + 2 * M
    F, Fs, Fm, Fb = font('sans', 30), font('sans', 22), font('mono', 20), font('sans', 40)
    # panel 1
    rgb = np.zeros((N * N, 3), np.uint8); rgb[:] = BG; shear = (cls == 2) if cls is not None else np.zeros(n, bool)
    cc = colour_v2(t); cc[shear] = SHEAR; rgb[sel] = cc
    p1 = Image.fromarray(rgb.reshape(N, N, 3)).resize((W, W), Image.NEAREST)
    # panel 2
    c2 = np.zeros((n, 3), np.uint8); fin = np.isfinite(t); late = fin & (t > 2000.0)
    c2[fin & ~late] = (90, 90, 96); c2[late & ~shear] = (255, 255, 255); c2[late & shear] = SHEAR
    rgb2 = np.zeros((N * N, 3), np.uint8); rgb2[:] = BG; rgb2[sel] = c2
    p2 = Image.fromarray(rgb2.reshape(N, N, 3)).resize((W, W), Image.NEAREST)
    Hh = 150 + W + 110 + W + 560
    im = Image.new('RGB', (width, Hh), BG); d = ImageDraw.Draw(im)
    d.text((M, 30), 'Fig. 13, the eye watched without end', font=Fb, fill=INK)
    d.text((M, 88), f'watch clock t = {clock:,.1f} s' + (f'   (step {step_now:,})' if step_now is not None else ''), font=F, fill=(255, 233, 74))
    y1 = 150
    def frame(img, y, title):
        im.paste(img, (M, y)); d.text((M, y - 2 - 34), title, font=Fs, fill=DIM)
        cx, cy = M + W / 2, y + W / 2
        for K, lab in ((100, '100 J'), (300, '300 J'), (600, '600 J')):
            r = math.sqrt(K) / R * W / 2; d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(70, 70, 80), width=1)
            d.text((cx + r * 0.71 + 4, cy - r * 0.71 - 22), lab, font=Fm, fill=DIM)
        d.text((M + W - 250, y + W + 6), 'spin X (sqrt J) ->', font=Fm, fill=DIM); d.text((M, y + W + 6), 'up: fold Y (sqrt J)', font=Fm, fill=DIM)
    frame(p1, y1 + 36, 'Parting time on the Fig. 13 scale (black: not parted yet)')
    y2 = y1 + 36 + W + 74
    frame(p2, y2 + 36, f'After 2000 s: white chaos ({int((late & ~shear).sum()):,}), blue-grey shear ({int((late & shear).sum()):,}); grey by 2000 s')
    # scale bar
    yb = y2 + 36 + W + 70; bw = W - 120; bx = M + 120
    tt = 0.3 * (2e5 / 0.3) ** np.linspace(0, 1, bw)                     # bar runs 0.3 s ... 200 000 s, even in ln t
    bar = np.repeat(colour_v2(tt)[None], 40, 0); im.paste(Image.fromarray(bar), (bx, yb))
    xof = lambda tk: bx + math.log(tk / 0.3) / math.log(2e5 / 0.3) * (bw - 1)
    d.rectangle((M, yb, M + 80, yb + 39), fill=(0, 0, 0), outline=(90, 90, 96)); d.text((M + 4, yb + 44), 'never', font=Fm, fill=DIM)
    for tk in (0.3, 10, 100, 1000, 2000, 20000, 200000):
        x = xof(tk); d.line((x, yb + 40, x, yb + 50), fill=INK, width=2)
        d.text((x - 20, yb + (74 if tk == 2000 else 52)), (f'{tk:g}' if tk < 1000 else f'{tk/1000:g}k') + ' s', font=Fm, fill=INK)   # 2k one row lower: it sits next to 1k
    xc = xof(min(max(clock, 0.3), 2e5)); d.polygon([(xc, yb - 2), (xc - 9, yb - 18), (xc + 9, yb - 18)], fill=(255, 255, 255))
    d.text((xc - 30, yb - 44), 'now', font=Fm, fill=INK)
    S = scale(); sa = S['J']['measured']['s_at']
    lines = ['Fig. 13 scale v2 (frozen 8 Dec 2026), bar even in ln t:',
             'to 2000 s: s = 0.06 + 0.94 (1 - 0.7 F - 0.3 G), 64 knots in ln t',
             '  F = share of stored partings by t;  G = ln(t/0.3 s)/ln(2000 s/0.3 s)',
             'after 2000 s: s = 0.06 / (1 + log10(t / 2000 s))   (never reaches black)',
             'colour = table[round(1023 s)], stops interpolated in CIELAB; black = not parted',
             f"s(958 s) = {sa['958 s']}  s(2000 s) = {sa['2000 s']}  s(20 000 s) = {sa['20 000 s']}",
             'blue-grey = shear: twin gap grew linearly ((t3-t2)/(t2-t1) >= 5 for gaps 1e-3, 1e-2, 1e-1)',
             f'kicks: {n:,} on a {N} x {N} grid, energy up to {float(G["Kmax"]):g} J; not parted at t: {int((~fin).sum()):,}',
             'RK4 0.417 ms + energy projection; twin 1e-4 rad ahead; parted: gap 0.1']
    for i, ln in enumerate(lines): d.text((M, yb + 100 + 34 * i), ln, font=Fm, fill=INK if i < 6 else DIM)
    tmp = path + '.part.png'; im.save(tmp, optimize=True); os.replace(tmp, path)
    return path
