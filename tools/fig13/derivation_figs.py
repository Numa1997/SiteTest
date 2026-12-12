"""The figures of the Fig. 13 lecture notes on the eye (notes/fig13/derivation/straightening.md), as SVG files.

Run:  python3 tools/fig13/derivation_figs.py notes/fig13/derivation/figs      # the note's figures, in Latin Modern
      python3 tools/fig13/derivation_figs.py --page                            # the same drawings in the house fonts (IBM Plex Sans,
                                                                               # numbers in IBM Plex Mono), written inline into the Fig. 13
                                                                               # page between <!-- story:NAME --> and <!-- /story:NAME -->
Every coordinate is computed here from the model of the notes (two uniform rods, 1 kg and 1 m, g = 9.8 m/s^2); nothing is traced
by hand. The two map pictures are the page's own (public/images/fig13/eye-struck.webp, eye-spin-fold.webp, ranges from spin_fold.py);
this script only letters them. Text is set in Latin Modern, which the note's page loads.
"""
import math, os, sys

PAGE_MODE = '--page' in sys.argv
OUT = next((a for a in sys.argv[1:] if not a.startswith('--')), 'figs')
if not PAGE_MODE:
    os.makedirs(OUT, exist_ok=True)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image                                  # the map pictures as JPEG copies: Chromium embeds JPEG as it is, so the PDF stays small
for name, w in (() if PAGE_MODE else (('eye-struck', 1800), ('eye-spin-fold', 1300))):
    im = Image.open(os.path.join(ROOT, 'public/images/fig13', name + '.webp')).convert('RGB')
    im.thumbnail((w, w)); im.save(os.path.join(OUT, name + '.jpg'), quality=86)
INK, WINE, BLUE, GOLD, GREY, LIGHT = '#1c1518', '#7a1f2b', '#2a6a99', '#a8730c', '#8a8285', '#d9d3d0'
FONT = "font-family=\"'Latin Modern Roman', serif\""
SIZE = 1.0
if PAGE_MODE:                                          # the page's sections are set in IBM Plex Sans; Plex is wider than Latin Modern
    FONT, SIZE = "font-family=\"'IBM Plex Sans', system-ui, sans-serif\"", 0.86
PAGE_SVG = {}

# ---- the model (equal uniform rods, m = l = 1)
A, B, C = 4 / 3, 1 / 3, 1 / 2
DET = A * B - C * C                                    # 7/36
IS, IF = A + B + 2 * C, A + B - 2 * C                  # 8/3, 2/3
MU = DET / IS                                          # 7/96
MINV = [[B / DET, -C / DET], [-C / DET, A / DET]]
T = [[1 / math.sqrt(2 * IS), 1 / math.sqrt(2 * IS)],
     [-(B + C) / IS / math.sqrt(2 * MU), (A + C) / IS / math.sqrt(2 * MU)]]
DT = T[0][0] * T[1][1] - T[0][1] * T[1][0]
TINV = [[T[1][1] / DT, -T[0][1] / DT], [-T[1][0] / DT, T[0][0] / DT]]
K = lambda p1, p2: 0.5 * (MINV[0][0] * p1 * p1 + 2 * MINV[0][1] * p1 * p2 + MINV[1][1] * p2 * p2)
omega = lambda p1, p2: (MINV[0][0] * p1 + MINV[0][1] * p2, MINV[1][0] * p1 + MINV[1][1] * p2)
toXY = lambda p1, p2: (T[0][0] * p1 + T[0][1] * p2, T[1][0] * p1 + T[1][1] * p2)
toP = lambda X, Y: (TINV[0][0] * X + TINV[0][1] * Y, TINV[1][0] * X + TINV[1][1] * Y)
assert abs(K(3.03, 4.03) - sum(v * v for v in toXY(3.03, 4.03))) < 1e-12


def svg(name, w, h, body):
    if PAGE_MODE:                                      # unique marker ids on a page that holds several figures; size set by CSS
        body = body.replace('url(#ah)', f'url(#ah-{name})')
        PAGE_SVG[name] = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" {FONT} font-size="17" role="img">'
                          f'<defs><marker id="ah-{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                          f'<path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs>{body}</svg>')
        return
    s = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT} font-size="17">\n' \
        f'<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs>\n{body}\n</svg>\n'
    open(os.path.join(OUT, name + '.svg'), 'w').write(s)


def text(x, y, s, size=17, col=INK, anchor='start', italic=False, weight=None):
    size = round(size * SIZE, 1)
    st = ' font-style="italic"' if italic else ''
    wt = f' font-weight="{weight}"' if weight else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{col}" text-anchor="{anchor}"{st}{wt}>{s}</text>'


def line(x1, y1, x2, y2, col=INK, w=1.5, dash=None, arrow=False, cap='round'):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    a = ' marker-end="url(#ah)"' if arrow else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="{cap}"{d}{a}/>'


def arcpath(cx, cy, r, a0, a1, col=INK, w=1.6, arrow=False, dash=None):
    """Arc from angle a0 to a1 (radians, screen convention: 0 = right, positive = clockwise on screen)."""
    x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
    x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
    large = 1 if abs(a1 - a0) > math.pi else 0
    sweep = 1 if a1 > a0 else 0
    d = f' stroke-dasharray="{dash}"' if dash else ''
    a = ' marker-end="url(#ah)"' if arrow else ''
    return f'<path d="M{x0:.1f} {y0:.1f}A{r} {r} 0 {large} {sweep} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}"{d}{a}/>'


def rods(px, py, th1, th2, s, col1=INK, col2=WINE, w=9, alpha=1, ghost=False):
    """Two rods from the pin (px, py), angles from straight down, counterclockwise positive (x right, y up in the world)."""
    ex, ey = px + s * math.sin(th1), py + s * math.cos(th1)
    tx, ty = ex + s * math.sin(th2), ey + s * math.cos(th2)
    op = f' opacity="{alpha}"'
    if ghost:
        out = f'<g{op}>' + line(px, py, ex, ey, GREY, 2, '5 5') + line(ex, ey, tx, ty, GREY, 2, '5 5') + '</g>'
        return out, (ex, ey), (tx, ty)
    out = f'<g{op}>' + line(px, py, ex, ey, col1, w) + line(ex, ey, tx, ty, col2, w)
    out += f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="{w * 0.62:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    out += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{w * 0.75:.1f}" fill="#fff" stroke="{INK}" stroke-width="2.2"/></g>'
    return out, (ex, ey), (tx, ty)


def ceiling(px, py, half=60):
    o = line(px - half, py, px + half, py, INK, 2)
    for i in range(9):
        x = px - half + 8 + i * (2 * half - 10) / 8
        o += line(x, py, x - 9, py - 9, INK, 1.2)
    return o


def ellipse_path(Kv, sx, sy, cx, cy, n=240):
    """Curve K = Kv in the (p1, p2) plane, through the XY circle of radius sqrt(Kv)."""
    r = math.sqrt(Kv); pts = []
    for i in range(n + 1):
        a = 2 * math.pi * i / n
        p1, p2 = toP(r * math.cos(a), r * math.sin(a))
        pts.append((cx + sx * p1, cy - sy * p2))
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z'


# =================================================================================================== 1. the machine
def fig_machine():
    W, H = 700, 400
    px, py, s = 190, 60, 150
    th1, th2 = 0.55, 1.15
    b = ceiling(px, py)
    b += line(px, py, px, py + 330, GREY, 1.2, '5 5')
    r, e, t = rods(px, py, th1, th2, s)
    b += line(e[0], e[1], e[0], e[1] + 150, GREY, 1.2, '5 5')
    b += r
    b += arcpath(px, py, 70, math.pi / 2, math.pi / 2 - th1, INK, 1.6)
    b += text(px + 8, py + 92, 'θ', 20, INK, italic=True) + text(px + 20, py + 97, '1', 13, INK)
    b += arcpath(e[0], e[1], 80, math.pi / 2, math.pi / 2 - th2, WINE, 1.6)
    b += text(e[0] + 28, e[1] + 92, 'θ', 20, WINE, italic=True) + text(e[0] + 40, e[1] + 97, '2', 13, WINE)
    c1 = ((px + e[0]) / 2, (py + e[1]) / 2); c2 = ((e[0] + t[0]) / 2, (e[1] + t[1]) / 2)
    for (cx, cy), col, lab in ((c1, INK, '1'), (c2, WINE, '2')):
        b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5" fill="{GOLD}"/>'
    b += text(c1[0] - 44, c1[1] + 2, 'r', 19, GOLD, italic=True) + text(c1[0] - 35, c1[1] + 7, '1', 13, GOLD)
    b += text(c2[0] + 6, c2[1] - 14, 'r', 19, GOLD, italic=True) + text(c2[0] + 15, c2[1] - 9, '2', 13, GOLD)
    b += text(px - 70, py + 28, 'pin', 17, GREY) + text(e[0] - 64, e[1] + 4, 'elbow', 17, GREY) + text(t[0] - 4, t[1] + 26, 'tip', 17, GREY)
    # the legend on the right
    x0 = 470
    b += text(x0, 80, 'upper rod: mass m, length l,', 16) + text(x0, 102, 'turns about the fixed pin', 16)
    b += text(x0, 140, 'lower rod: mass m, length l,', 16, WINE) + text(x0, 162, 'turns about the elbow', 16, WINE)
    b += text(x0, 200, 'angles from straight down,', 16, GREY) + text(x0, 222, 'counterclockwise positive', 16, GREY)
    b += f'<circle cx="{x0 + 6}" cy="255" r="5" fill="{GOLD}"/>' + text(x0 + 18, 261, 'centre of each rod', 16, GOLD)
    b += text(x0, 300, 'two angles fix where', 16) + text(x0, 322, 'every bit of the rods is', 16)
    svg('machine', W, H, b)


# =================================================================================================== 2. the strike and its point
def fig_strike():
    W, H = 760, 380
    px, py, s = 150, 50, 140
    b = ceiling(px, py)
    r, e, t = rods(px, py, 0, 0, s)
    b += r
    # angular momentum of the lower rod about the elbow, and of everything about the pin
    b += arcpath(e[0], e[1], 46, math.pi * 0.62, math.pi * 0.18, WINE, 2.4, arrow=True)
    b += text(e[0] + 34, e[1] - 30, 'p', 21, WINE, italic=True) + text(e[0] + 45, e[1] - 25, '2', 14, WINE)
    b += arcpath(px, py, 205, math.pi * 0.63, math.pi * 0.37, GOLD, 2.4, arrow=True)
    b += text(px + 70, py + 222, 'p', 21, GOLD, italic=True) + text(px + 81, py + 227, '1', 14, GOLD) + text(px + 90, py + 222, '+', 19, GOLD) \
        + text(px + 106, py + 222, 'p', 21, GOLD, italic=True) + text(px + 117, py + 227, '2', 14, GOLD)
    b += text(px - 128, py + 100, 'hanging still,', 15, GREY) + text(px - 128, py + 119, 'then struck', 15, GREY) + text(px - 128, py + 138, 'once', 15, GREY)
    # the sheet
    ox, oy, sc = 560, 190, 15
    b += line(ox - 165, oy, ox + 170, oy, INK, 1.3, arrow=True) + line(ox, oy + 150, ox, oy - 155, INK, 1.3, arrow=True)
    b += text(ox + 150, oy + 24, 'p₁', 19, INK, italic=True) + text(ox + 10, oy - 140, 'p₂', 19, INK, italic=True)
    for v in (-8, -4, 4, 8):
        b += line(ox + sc * v, oy - 4, ox + sc * v, oy + 4, INK, 1) + text(ox + sc * v, oy + 20, str(v), 12, GREY, 'middle')
        b += line(ox - 4, oy - sc * v, ox + 4, oy - sc * v, INK, 1) + text(ox - 8, oy - sc * v + 4, str(v), 12, GREY, 'end')
    q = (3.03, 4.03)
    b += line(ox + sc * q[0], oy, ox + sc * q[0], oy - sc * q[1], GREY, 1, '3 4') + line(ox, oy - sc * q[1], ox + sc * q[0], oy - sc * q[1], GREY, 1, '3 4')
    b += f'<circle cx="{ox + sc * q[0]:.1f}" cy="{oy - sc * q[1]:.1f}" r="7" fill="{WINE}"/>'
    b += text(ox + sc * q[0] + 12, oy - sc * q[1] - 10, '(3.03, 4.03)', 15, WINE)
    b += text(ox - 160, oy + 182, 'one point = one strike, in kg·m²/s', 15, GREY)
    b += line(300, 150, 380, 150, GREY, 1.4, '6 5', arrow=True)
    svg('strike', W, H, b)


# =================================================================================================== 3. the map, as struck, lettered
def map_frame(img, W0, H0, HX, HY, ticks_x, ticks_y, xlab, ylab, extra='', scale=0.32, unit=''):
    w, h = W0 * scale, H0 * scale
    ml, mb, mt, mr = 56, 50, 12, 14
    W, H = w + ml + mr, h + mt + mb
    b = f'<image x="{ml}" y="{mt}" width="{w:.1f}" height="{h:.1f}" xlink:href="{img}" href="{img}" preserveAspectRatio="none"/>'
    b += f'<rect x="{ml}" y="{mt}" width="{w:.1f}" height="{h:.1f}" fill="none" stroke="{INK}" stroke-width="1"/>'
    X = lambda v: ml + (v + HX) / (2 * HX) * w
    Y = lambda v: mt + (HY - v) / (2 * HY) * h
    for v in ticks_x:
        b += line(X(v), mt + h, X(v), mt + h + 6, INK, 1) + text(X(v), mt + h + 21, f'{v:g}', 13, INK, 'middle')
    for v in ticks_y:
        b += line(ml - 6, Y(v), ml, Y(v), INK, 1) + text(ml - 9, Y(v) + 4, f'{v:g}', 13, INK, 'end')
    b += text(ml + w / 2, H - 6, xlab, 16, INK, 'middle')
    b += f'<text x="16" y="{mt + h / 2:.1f}" font-size="16" fill="{INK}" text-anchor="middle" transform="rotate(-90 16 {mt + h / 2:.1f})">{ylab}</text>'
    return W, H, b, X, Y


def tag(x, y, s, col='#fff', size=22, anchor='middle'):
    a = f'x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}"'
    return f'<text {a} fill="none" stroke="#140d10" stroke-opacity="0.85" stroke-width="2.4" stroke-linejoin="round">{s}</text><text {a} fill="{col}">{s}</text>'


def fig_map():
    W, H, b, X, Y = map_frame('figs/eye-struck.jpg', 2560, 1440, 14.4, 8.1, range(-12, 13, 4), range(-8, 9, 4),
                              'p₁ (kg·m²/s)', 'p₂ (kg·m²/s)')
    b += tag(X(0.0), Y(0.0) + 5, 'pupil')
    b += tag(X(-6.8), Y(-4.4), 'iris') + tag(X(6.8), Y(4.4), 'iris')
    b += tag(X(6.3), Y(7.2), 'streak', '#cfe9ff', anchor='start') + tag(X(-12.3), Y(0.9), 'streak', '#cfe9ff')
    b += tag(X(10.0), Y(-5.5), 'far out: calm')
    svg('map', W, H, b)


def fig_straight():
    W, H, b, X, Y = map_frame('figs/eye-spin-fold.jpg', 2000, 2000, 8.8, 8.8, range(-8, 9, 4), range(-8, 9, 4),
                              'spin X (√J)', 'fold Y (√J)', scale=0.2)
    for kv, lab in ((9.8, '9.8 J'), (29.4, '29.4 J'), (39.2, '39.2 J')):
        r = math.sqrt(kv); a = math.radians(-35 if kv != 29.4 else -25)
        b += tag(X(r * math.cos(a)) + 4, Y(r * math.sin(a)) + 4, lab, '#fff', 17, 'start')
    a60 = math.radians(60)
    b += arcpath(X(0), Y(0), 46, 0, -a60, '#cfe9ff', 2.2)
    b += tag(X(0) + 52, Y(0) - 26, '60°', '#cfe9ff', 20, 'start')
    svg('straight', W, H, b)


# =================================================================================================== 4. the air-hockey table
def fig_table():
    W, H = 840, 330
    ox, oy = 150, 250                     # oblique view of the table: u to the right, v into the picture
    P = lambda u, v, z=0: (ox + u + 0.6 * v, oy - 0.38 * v - z)
    top = [P(-120, -60), P(420, -60), P(420, 280), P(-120, 280)]
    b = '<path d="M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in top) + f'Z" fill="#f4f1ee" stroke="{INK}" stroke-width="1.6"/>'
    front = [P(-120, -60), P(420, -60), P(420, -60, -24), P(-120, -60, -24)]
    b += '<path d="M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in front) + f'Z" fill="#e6e0dc" stroke="{INK}" stroke-width="1.4"/>'
    for i in range(15):
        for j in range(9):
            x, y = P(-100 + i * 36, -40 + j * 36)
            b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.5" fill="{GREY}"/>'
    pin = (20, 120); th1, th2 = math.radians(10), math.radians(-25)      # directions in the table's plane
    e = (pin[0] + 140 * math.cos(th1), pin[1] + 140 * math.sin(th1))
    t = (e[0] + 140 * math.cos(th2), e[1] + 140 * math.sin(th2))
    pp, pe, pt = P(*pin), P(*e), P(*t)
    ax_top, ax_bot = P(pin[0], pin[1], 80), P(pin[0], pin[1], -30)
    b += line(ax_top[0], ax_top[1], pp[0], pp[1], INK, 4) + line(pp[0], pp[1], ax_bot[0], ax_bot[1], INK, 4, '3 4')
    b += line(pp[0], pp[1], pe[0], pe[1], INK, 9) + line(pe[0], pe[1], pt[0], pt[1], WINE, 9)
    b += f'<circle cx="{pe[0]:.1f}" cy="{pe[1]:.1f}" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    b += f'<circle cx="{pp[0]:.1f}" cy="{pp[1]:.1f}" r="7" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'
    c1 = P((pin[0] + e[0]) / 2, (pin[1] + e[1]) / 2); c2 = P((e[0] + t[0]) / 2, (e[1] + t[1]) / 2)
    for (x, y) in (c1, c2):               # weight down into the table, air cushion up: both vertical
        b += line(x - 7, y + 4, x - 7, y + 46, BLUE, 2.2, arrow=True) + line(x + 7, y - 4, x + 7, y - 46, GOLD, 2.2, arrow=True)
    b += text(c2[0] - 14, c2[1] + 46, 'mg', 16, BLUE, 'end', italic=True) + text(c2[0] + 14, c2[1] - 40, 'air cushion', 15, GOLD)
    nx, ny = -math.sin(th2), math.cos(th2)                                # in-plane blow, square to the lower rod
    hb = P(e[0] + 105 * math.cos(th2) + 70 * nx, e[1] + 105 * math.sin(th2) + 70 * ny)
    he = P(e[0] + 105 * math.cos(th2) + 8 * nx, e[1] + 105 * math.sin(th2) + 8 * ny)
    b += line(hb[0], hb[1], he[0], he[1], WINE, 3, arrow=True) + text(hb[0] + 6, hb[1] - 6, 'a blow in the plane', 15, WINE)
    b += text(ax_top[0] + 10, ax_top[1] + 4, 'vertical axle = the pin', 15, INK)
    sx, sy = 770, 60
    b += ceiling(sx, sy, 40)
    rr, _, _ = rods(sx, sy, 0, 0, 80, w=7)
    b += rr + line(sx + 48, sy + 40, sx + 48, sy + 105, BLUE, 2.2, arrow=True) + text(sx + 56, sy + 92, 'g', 17, BLUE, italic=True)
    b += text(sx, sy + 200, 'hanging, gravity', 14, GREY, 'middle') + text(sx, sy + 218, 'can turn the rods;', 14, GREY, 'middle')
    b += text(sx, sy + 236, 'lying flat, it cannot', 14, GREY, 'middle')
    svg('table', W, H, b)


# =================================================================================================== 5. the tie
def fig_tie():
    W, H = 800, 360
    b = ''
    cases = (((0, 1), 'twist of the lower rod only', 'p = (0, 1)'), ((1, 0), 'push on the upper rod only', 'p = (1, 0)'),
             ((1.5, 1), 'upper rod pushed 1.5 times as hard', 'p = (1.5, 1)'))
    for k, ((a1, a2), title, plab) in enumerate(cases):
        px, py, s = 120 + 270 * k, 60, 105
        b += ceiling(px, py, 45)
        r, e, t = rods(px, py, 0, 0, s, w=8)
        b += r
        w1, w2 = omega(a1, a2)
        ve, vt = w1, w1 + w2                         # horizontal velocities of elbow (l w1) and tip (l w1 + l w2), l = 1 m, m/s
        sc = 24
        for (x, y), v, nm in ((e, ve, 'elbow'), (t, vt, 'tip')):
            if abs(v) > 1e-9:
                b += line(x, y, x + sc * v, y, BLUE, 3, arrow=True)
            else:
                b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="none" stroke="{BLUE}" stroke-width="1.6" stroke-dasharray="3 3"/>'
            lab = f'{v:+.2f} m/s'.replace('+0.00', '0.00').replace('-', '−')
            b += text(x + 10 if v >= 0 else x - 10, y - 14, lab, 14, BLUE, 'start' if v >= 0 else 'end')
        b += text(px, 305, title, 15, INK, 'middle') + text(px, 326, plab + ' kg·m²/s', 14, GREY, 'middle')
        b += text(px, 347, f'ω = ({w1:.2f}, {w2:.2f}) rad/s'.replace('-', '−'), 14, GREY, 'middle')
    svg('tie', W, H, b)


# =================================================================================================== 6. the tilted ellipses, and the axes measured by energy
def fig_ellipses():
    W, H = 760, 360
    cx, cy, sc = 250, 180, 15.5
    b = f'<rect x="{cx - 16 * sc}" y="{cy - 10.5 * sc}" width="{32 * sc}" height="{21 * sc}" fill="#fff" stroke="{LIGHT}"/>'
    b += line(cx - 15.5 * sc, cy, cx + 15.5 * sc, cy, INK, 1.2, arrow=True) + line(cx, cy + 10.2 * sc, cx, cy - 10.2 * sc, INK, 1.2, arrow=True)
    b += text(cx + 15 * sc, cy + 20, 'p₁', 18, INK, 'end', italic=True) + text(cx + 8, cy - 9.4 * sc, 'p₂', 18, INK, italic=True)
    for kv, col in ((9.8, INK), (29.4, WINE), (39.2, WINE)):
        b += f'<path d="{ellipse_path(kv, sc, sc, cx, cy)}" fill="none" stroke="{col}" stroke-width="1.6"/>'
    b += text(cx - 3.0 * sc, cy + 3.6 * sc, '9.8 J', 13, INK) + text(cx - 7.0 * sc, cy + 6.9 * sc, '39.2 J', 13, WINE)
    a = math.radians(22.5)
    b += line(cx - 15 * sc * math.cos(a), cy + 15 * sc * math.sin(a), cx + 15 * sc * math.cos(a), cy - 15 * sc * math.sin(a), GREY, 1, '6 5')
    b += arcpath(cx, cy, 150, 0, -a, GREY, 1.3) + text(cx + 154, cy - 22, '22.5°', 14, GREY)
    # spin and fold axes drawn in the old plane
    for (dx, dy), col, nm in (((11 / 6, 5 / 6), GOLD, 'spin axis'), ((-1, 1), BLUE, 'fold axis')):
        n = math.hypot(dx, dy); ux, uy = dx / n, dy / n; Lh = 9.5 * sc
        b += line(cx - Lh * ux, cy + Lh * uy, cx + Lh * ux, cy - Lh * uy, col, 1.4, '2 4')
        b += text(cx - Lh * ux + (6 if ux < 0 else -6), cy + Lh * uy + 16, nm, 14, col, 'start' if ux < 0 else 'end')
    # right panel: the unit pushes measured by energy
    rx, ry = 600, 230
    al = math.radians(138.59)
    R1, R2 = 75 * math.sqrt(K(1, 0)), 75 * math.sqrt(K(0, 1))    # length proportional to sqrt(energy): 0.93 and 1.85
    b += line(rx, ry, rx + R1, ry, INK, 2.4, arrow=True) + line(rx, ry, rx + R2 * math.cos(al), ry - R2 * math.sin(al), INK, 2.4, arrow=True)
    b += arcpath(rx, ry, 36, 0, -al, WINE, 1.6) + text(rx + 6, ry - 44, '138.6°', 15, WINE)
    b += text(rx + R1 - 6, ry + 22, '(1, 0)', 15, INK) + text(rx + R2 * math.cos(al) - 10, ry - R2 * math.sin(al) - 10, '(0, 1)', 15, INK)
    b += text(rx - 10, 300, 'unit pushes on each rod, drawn with', 14, GREY, 'middle') + text(rx - 10, 318, 'length² ∝ the energy they carry', 14, GREY, 'middle')
    svg('ellipses', W, H, b)


# =================================================================================================== 7. the other angles
def fig_angles():
    W, H = 780, 360
    px, py, s = 170, 55, 125
    th1, th2 = 0.35, 1.25
    b = ceiling(px, py)
    b += line(px, py, px, py + 290, GREY, 1.2, '5 5')
    r, e, t = rods(px, py, th1, th2, s)
    b += r
    # the elbow angle: between the upper rod produced and the lower rod
    ux, uy = math.sin(th1), math.cos(th1)
    b += line(e[0], e[1], e[0] + 120 * ux, e[1] + 120 * uy, GREY, 1.2, '5 5')
    b += arcpath(e[0], e[1], 62, math.pi / 2 - th1, math.pi / 2 - th2, WINE, 2)
    b += text(e[0] + 54, e[1] + 66, 'Δ', 20, WINE, italic=True)
    phi = (11 * th1 + 5 * th2) / 16
    b += line(px, py, px + 270 * math.sin(phi), py + 270 * math.cos(phi), GOLD, 2, '8 5')
    b += arcpath(px, py, 205, math.pi / 2, math.pi / 2 - phi, GOLD, 1.6)
    b += text(px + 48, py + 232, 'φ', 21, GOLD, italic=True)
    b += text(px - 150, 330, 'φ = (11θ₁ + 5θ₂)/16,  Δ = θ₂ − θ₁', 16, INK)
    # the two patterns of motion, on the hanging pendulum
    for k, (w1, w2, col, nm, sub) in enumerate(((1, 1, GOLD, 'spin', 'φ turns, Δ stays 0'), (-5 / 16, 11 / 16, BLUE, 'fold', 'Δ grows, L stays 0'))):
        qx, qy, q = 470 + 170 * k, 60, 90
        b += ceiling(qx, qy, 36)
        rr, ee, tt = rods(qx, qy, 0, 0, q, w=7)
        b += rr
        ve, vt = w1, w1 + w2                # horizontal speeds of elbow and tip (l = 1)
        sc = 52
        b += line(ee[0], ee[1], ee[0] + sc * ve, ee[1], col, 3, arrow=True)
        b += line(tt[0], tt[1], tt[0] + sc * vt, tt[1], col, 3, arrow=True)
        b += text(qx, 290, nm, 18, col, 'middle', weight='bold') + text(qx, 310, sub, 14, GREY, 'middle')
        b += text(qx, 330, 'rates of θ₁, θ₂: (1, 1)' if k == 0 else 'rates of θ₁, θ₂: (−5, 11)/16', 14, GREY, 'middle')
    svg('angles', W, H, b)


# =================================================================================================== 8. twelve strikes, two labellings
def fig_twelve():
    W, H = 780, 340
    Kv = 20.0; r = math.sqrt(Kv)
    lx, ly, ls = 215, 165, 12.5
    rx, ry, rs = 600, 165, 30
    b = line(lx - 190, ly, lx + 190, ly, INK, 1.1, arrow=True) + line(lx, ly + 130, lx, ly - 140, INK, 1.1, arrow=True)
    b += text(lx + 185, ly + 20, 'p₁', 17, INK, 'end', italic=True) + text(lx + 8, ly - 126, 'p₂', 17, INK, italic=True)
    b += f'<path d="{ellipse_path(Kv, ls, ls, lx, ly)}" fill="none" stroke="{GREY}" stroke-width="1.4"/>'
    b += line(rx - 160, ry, rx + 160, ry, INK, 1.1, arrow=True) + line(rx, ry + 140, rx, ry - 145, INK, 1.1, arrow=True)
    b += text(rx + 160, ry + 24, 'X (spin)', 15, GOLD, 'end') + text(rx + 12, ry - 150, 'Y (fold)', 15, BLUE)
    b += f'<circle cx="{rx}" cy="{ry}" r="{r * rs:.1f}" fill="none" stroke="{GREY}" stroke-width="1.4"/>'
    for i in range(12):
        a = 2 * math.pi * i / 12
        X, Y = r * math.cos(a), r * math.sin(a)
        p1, p2 = toP(X, Y)
        col = GOLD if i in (0, 6) else BLUE if i in (3, 9) else WINE
        b += f'<circle cx="{lx + ls * p1:.1f}" cy="{ly - ls * p2:.1f}" r="5.5" fill="{col}"/>'
        b += f'<circle cx="{rx + rs * X:.1f}" cy="{ry - rs * Y:.1f}" r="5.5" fill="{col}"/>'
        if i in (0, 3):
            b += text(lx + ls * p1 + (9 if i == 0 else -9), ly - ls * p2 - 9,  f'({p1:.2f}, {p2:.2f})'.replace('-', '−'), 13, col, 'start' if i == 0 else 'end')
    b += text(lx, 318, 'the same 12 strikes of 20 J: a tilted, squashed ring', 14, GREY, 'middle')
    b += text(rx, 318, 'named by spin and fold: a round ring', 14, GREY, 'middle')
    svg('twelve', W, H, b)


# =================================================================================================== 9. three moves
def fig_moves():
    W, H = 820, 260
    S = [[1, -1.5], [0, 1]]
    D = [[math.sqrt(6 / 7), 0], [0, math.sqrt(1.5)]]
    a = math.radians(-62.114433163906284)
    Q = [[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]
    mm = lambda P_, R_: [[sum(P_[i][k] * R_[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    I2 = [[1, 0], [0, 1]]
    stages = ((I2, 'as struck', 8.5), (S, 'shear: p₁ → p₁ − 1.5 p₂', 8.5), (mm(D, S), 'stretch: × √(6/7), × √(3/2)', 13),
              (mm(Q, mm(D, S)), 'turn by −62.1°', 13))
    b = ''
    for k, (Mx, nm, sc) in enumerate(stages):
        cx, cy = 102 + 205 * k, 112
        f = lambda p1, p2: (cx + sc * (Mx[0][0] * p1 + Mx[0][1] * p2), cy - sc * (Mx[1][0] * p1 + Mx[1][1] * p2))
        g = f'<clipPath id="mv{k}"><rect x="{cx - 98}" y="{cy - 104}" width="196" height="208"/></clipPath><g clip-path="url(#mv{k})">'
        g += f'<rect x="{cx - 98}" y="{cy - 104}" width="196" height="208" fill="#fff" stroke="{LIGHT}"/>'
        for v in range(-20, 21, 4):          # the grid of the old axes, carried along
            for (q1, q2, r1, r2) in ((v, -20, v, 20), (-20, v, 20, v)):
                x1, y1 = f(q1, q2); x2, y2 = f(r1, r2)
                g += line(x1, y1, x2, y2, LIGHT, 1)
        x1, y1 = f(-20, 0); x2, y2 = f(20, 0); g += line(x1, y1, x2, y2, INK, 1.2)
        x1, y1 = f(0, -20); x2, y2 = f(0, 20); g += line(x1, y1, x2, y2, INK, 1.2)
        for (d1, d2), col in (((11 / 6, 5 / 6), GOLD), ((-1, 1), BLUE)):   # spin and fold directions
            x1, y1 = f(-12 * d1, -12 * d2); x2, y2 = f(12 * d1, 12 * d2); g += line(x1, y1, x2, y2, col, 2, '6 4')
        for kv in (9.8, 39.2):
            pts = []
            for i in range(181):
                t = 2 * math.pi * i / 180; p1, p2 = toP(math.sqrt(kv) * math.cos(t), math.sqrt(kv) * math.sin(t)); pts.append(f(p1, p2))
            g += '<path d="M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + f'Z" fill="none" stroke="{WINE}" stroke-width="1.8"/>'
        b += g + '</g>' + text(cx, 240, nm, 14, INK, 'middle')
        if k < 3:
            b += line(cx + 92, 228, cx + 113, 228, GREY, 1.2, arrow=True)
    b += text(W - 6, 256, 'gold: spin direction · blue: fold direction · black: the old p₁, p₂ axes', 12, GREY, 'end')
    svg('moves', W, H + 6, b)


# =================================================================================================== 10. the striking machine, and the machine with no tie
def fig_strikers():
    W, H = 780, 390
    px, py, s = 170, 50, 120
    b = ceiling(px, py)
    r, e, t = rods(px, py, 0, 0, s)
    b += r
    hy = py + s * 16 / 11
    b += f'<rect x="{px - 150}" y="{hy - 12:.1f}" width="80" height="24" rx="4" fill="{GOLD}"/>' + line(px - 70, hy, px - 9, hy, GOLD, 4, arrow=True)
    b += text(px - 150, hy - 20, 'hammer', 15, GOLD)
    b += line(px + 70, py, px + 70, hy, GREY, 1, arrow=True) + line(px + 60, hy, px + 80, hy, GREY, 1) + text(px + 78, (py + hy) / 2 + 30, '16l/11', 14, GREY) + text(px + 78, (py + hy) / 2 + 48, '= 1.45 m', 14, GREY)
    b += f'<circle cx="{e[0]:.1f}" cy="{e[1]:.1f}" r="20" fill="none" stroke="{BLUE}" stroke-width="3"/>'
    b += arcpath(e[0], e[1], 30, math.pi * 1.1, math.pi * 1.45, BLUE, 2, arrow=True) + arcpath(e[0], e[1], 30, -0.1 * math.pi, 0.25 * math.pi, BLUE, 2, arrow=True)
    b += text(e[0] - 30, e[1] - 26, 'elbow motor', 15, BLUE, 'end')
    b += text(20, 335, 'hammer blow of impulse Ĵ: p = Ĵ·(l, 5l/11): pure spin', 14, GOLD)
    b += text(20, 357, 'elbow-motor kick of angular impulse ℓ̂: p = (−ℓ̂, ℓ̂): pure fold', 14, BLUE)
    # the machine with no tie
    qx, qy, q = 560, 50, 140
    b += ceiling(qx, qy)
    ex, ey = qx, qy + q
    a2 = 1.1
    b += line(qx, qy, ex, ey, INK, 9) + line(ex - 70 * math.sin(a2), ey - 70 * math.cos(a2), ex + 70 * math.sin(a2), ey + 70 * math.cos(a2), WINE, 9)
    b += f'<circle cx="{ex}" cy="{ey}" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/><circle cx="{qx}" cy="{qy}" r="7" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'
    b += text(ex + 30, ey - 70, 'lower rod hung', 15, WINE) + text(ex + 30, ey - 51, 'at its middle', 15, WINE)
    b += text(qx - 120, 300, 'B = ml²/12, C = 0, U₂ = 0', 15, INK)
    b += text(qx - 120, 322, 'no tie: K = p₁²/2A + p₂²/2B', 15, INK)
    b += text(qx - 120, 344, 'a different machine, never chaotic', 14, GREY)
    svg('strikers', W, H, b)


# =================================================================================================== 11. the barrier of the elbow, gravity off
def fig_barrier():
    W, H = 760, 330
    ml, mb, w, h = 70, 50, 640, 240
    x0, y0 = ml, 20 + h
    Xd = lambda d: x0 + (d + 180) / 360 * w
    Yv = lambda v: y0 - v / 7 * h
    b = f'<rect x="{x0}" y="{y0 - h}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="1"/>'
    for d in range(-180, 181, 60):
        b += line(Xd(d), y0, Xd(d), y0 + 6, INK, 1) + text(Xd(d), y0 + 22, f'{d}°'.replace('-', '−'), 13, INK, 'middle')
    for v in range(0, 8):
        b += line(x0 - 6, Yv(v), x0, Yv(v), INK, 1) + text(x0 - 9, Yv(v) + 4, str(v), 13, INK, 'end')
    b += text(x0 + w / 2, H - 6, 'elbow angle Δ', 16, INK, 'middle')
    b += f'<text x="18" y="{y0 - h / 2:.1f}" font-size="15" fill="{INK}" text-anchor="middle" transform="rotate(-90 18 {y0 - h / 2:.1f})">energy ÷ spin energy X²</text>'
    pts = [(Xd(d), Yv(IS / (A + B + 2 * C * math.cos(math.radians(d))))) for d in range(-180, 181)]
    b += '<path d="M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + f'" fill="none" stroke="{INK}" stroke-width="2.4"/>'
    b += text(Xd(-30), Yv(1.3), 'barrier L²/2I(Δ)', 15, INK, 'middle')
    b += line(x0, Yv(4), x0 + w, Yv(4), GREY, 1, '4 4') + text(Xd(95), Yv(4) - 8, 'at the fold: 4 = I<tspan font-size="10" dy="3">s</tspan><tspan dy="-3">/I</tspan><tspan font-size="10" dy="3">f</tspan>', 13, GREY, 'middle')
    for ang, col in ((55, BLUE), (65, WINE)):
        Ev = 1 / math.cos(math.radians(ang))**2
        b += line(x0, Yv(Ev), x0 + w, Yv(Ev), col, 2)
        b += text(Xd(0), Yv(Ev) - 7, f'strike {ang}° from spin: E = {Ev:.2f} X²', 14, col, 'middle')
        if Ev < 4:                          # turning points: where the energy line meets the barrier
            dt = math.degrees(math.acos((IS / Ev - A - B) / (2 * C)))
            for d in (-dt, dt):
                b += f'<circle cx="{Xd(d):.1f}" cy="{Yv(Ev):.1f}" r="5" fill="{col}"/>'
            b += text(Xd(0), Yv(Ev) + 20, f'turns back at Δ = ±{dt:.0f}°', 13, col, 'middle')
    b += text(Xd(0), Yv(0.45), 'stretched', 13, GREY, 'middle') + text(Xd(150), Yv(0.45), 'folded', 13, GREY, 'middle')
    svg('barrier', W, H, b)


if not PAGE_MODE:
    for fn in (fig_machine, fig_strike, fig_map, fig_straight, fig_table, fig_tie, fig_ellipses, fig_angles, fig_twelve, fig_moves, fig_strikers, fig_barrier):
        fn()
    print('figures written to', OUT)
else:
    import re
    for fn in (fig_strike, fig_table, fig_tie, fig_angles, fig_twelve, fig_moves, fig_strikers, fig_barrier):
        fn()
    page_path = os.path.join(ROOT, 'public/simulations/momentum-spirographs.html')
    page = open(page_path, encoding='utf8').read()
    done = []
    for name, s in PAGE_SVG.items():
        pat = re.compile(r'(<!-- story:%s -->).*?(<!-- /story:%s -->)' % (name, name), re.S)
        if pat.search(page):
            page = pat.sub(lambda m: m.group(1) + s + m.group(2), page); done.append(name)
    open(page_path, 'w', encoding='utf8').write(page)
    print('inline figures written into the page:', ', '.join(done) or 'none (no markers)')
