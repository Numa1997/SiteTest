# Fig. 13, endless eye watch: one picture of the watch at a clock time, for a phone (portrait).
# Panel 1: every kick of the straightened view coloured by its parting time on the Fig. 13 scale (phys.colour); black = not parted yet.
# Panel 2: the same kicks, three plain classes: parted before 2000 s (grey), parted after 2000 s (white), not parted (black). It exists
# because the Fig. 13 scale puts every time after 2000 s at s > 0.85, a red so dark it hardly shows on black.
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

BG = (14, 14, 18); INK = (236, 236, 236); DIM = (150, 150, 160); ZOOM = 2

def render(path, G, t, clock, step_now=None):
    N = int(G['N']); sel = G['sel']; R = math.sqrt(float(G['Kmax'])); n = sel.size
    W = N * ZOOM; M = 60; width = W + 2 * M
    F, Fs, Fm, Fb = font('sans', 30), font('sans', 22), font('mono', 20), font('sans', 40)
    # panel 1
    rgb = np.zeros((N * N, 3), np.uint8); rgb[:] = BG; rgb[sel] = phys.colour(t)
    p1 = Image.fromarray(rgb.reshape(N, N, 3)).resize((W, W), Image.NEAREST)
    # panel 2
    c2 = np.zeros((n, 3), np.uint8); fin = np.isfinite(t); late = fin & (t > 2000.0)
    c2[fin & ~late] = (90, 90, 96); c2[late] = (255, 255, 255)
    rgb2 = np.zeros((N * N, 3), np.uint8); rgb2[:] = BG; rgb2[sel] = c2
    p2 = Image.fromarray(rgb2.reshape(N, N, 3)).resize((W, W), Image.NEAREST)
    Hh = 150 + W + 110 + W + 520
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
    frame(p2, y2 + 36, f'Grey: parted by 2000 s ({int((fin & ~late).sum()):,})   White: parted after 2000 s ({int(late.sum()):,})')
    # scale bar
    yb = y2 + 36 + W + 70; bw = W - 120; bx = M + 120
    s = np.linspace(0, 1, bw); tt = phys.T_LO * (phys.T_HI / phys.T_LO) ** s
    bar = np.repeat(phys.colour(tt)[None], 40, 0); im.paste(Image.fromarray(bar), (bx, yb))
    d.rectangle((M, yb, M + 80, yb + 39), fill=(0, 0, 0), outline=(90, 90, 96)); d.text((M + 4, yb + 44), 'never', font=Fm, fill=DIM)
    for tk in (0.3, 1, 10, 100, 1000, 2000, 10000):
        x = bx + phys.s_of_t(tk) * (bw - 1); d.line((x, yb + 40, x, yb + 50), fill=INK, width=2)
        d.text((x - 20, yb + 52), (f'{tk:g}' if tk < 1000 else f'{tk/1000:g}k') + ' s', font=Fm, fill=INK)
    xc = bx + phys.s_of_t(max(clock, 1e-9)) * (bw - 1); d.polygon([(xc, yb - 2), (xc - 9, yb - 18), (xc + 9, yb - 18)], fill=(255, 255, 255))
    d.text((xc - 30, yb - 44), 'now', font=Fm, fill=INK)
    lines = ['s = ln(t / 0.3 s) / ln(10 000 s / 0.3 s), clipped to [0, 1]',
             'stops: s = 0 #ffe94a, s = 0.2 #e8101a, s = 1 #400006',
             'between stops: linear in s, in linear-light sRGB',
             f's(2000 s) = {phys.s_of_t(2000):.3f}   s(3600 s) = {phys.s_of_t(3600):.3f}   s(7200 s) = {phys.s_of_t(7200):.3f}',
             f'kicks: {n:,}, a {N} x {N} grid, energy up to {float(G["Kmax"]):g} J',
             f'not parted at t: {int((~fin).sum()):,}',
             'twin 1e-4 rad ahead in the upper angle; parted = 4-D gap 0.1; step 0.833 ms (RK4)']
    for i, ln in enumerate(lines): d.text((M, yb + 100 + 34 * i), ln, font=Fm, fill=INK if i < 4 else DIM)
    tmp = path + '.part.png'; im.save(tmp, optimize=True); os.replace(tmp, path)
    return path
