#!/usr/bin/env python3
"""Every vector figure and chapter emblem of the short Fig. 13 book, computed from the equations of the story (engine.py)
or drawn from the page's own stored pictures (public/images/fig13/). Usage: figs.py <out-dir> [name ...]
Vector output (PDF) has no resolution; the few raster plates are placed so that they print at 300 dpi or more."""
import sys, os, re, json, pathlib
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from style import *
import engine as en
from PIL import Image

OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
ONLY = set(sys.argv[2:])
REPO = pathlib.Path(__file__).resolve().parents[4]
IMG = REPO / 'public/images/fig13'
FIGS, EMBS = {}, {}
def figure(f): FIGS[f.__name__] = f; return f
def emblem(f): EMBS[f.__name__] = f; return f

Mi0 = np.linalg.inv(np.array([[en.A, en.C], [en.C, en.B]]))
Is = en.A + en.B + 2 * en.C                               # 8/3 kg m^2, moment of inertia of the straight pendulum
Q = 0.5 * Mi0                                             # K = p.Q.p at the strike (theta = 0)
a_ = np.array([1.0, 1.0]) / np.sqrt(2 * Is)               # spin X = (p1 + p2)/sqrt(2 I_s)
w_, v_ = np.linalg.eigh(Q - np.outer(a_, a_)); b_ = v_[:, -1] * np.sqrt(w_[-1])   # rank one: fold Y
if b_[1] < 0: b_ = -b_
T = np.vstack([a_, b_]); Ti = np.linalg.inv(T)             # (X, Y) = T p, K = X^2 + Y^2
assert abs(np.linalg.norm(T @ [3.557313, 12.211005]) ** 2 - 410.38) < 0.05
If_ = en.A + en.B - 2 * en.C
CHI = np.degrees(np.arccos(np.sqrt(If_ / Is)))        # 60 degrees


def ellipse(E, n=400):
    th = np.linspace(0, 2 * np.pi, n)
    return Ti @ (np.sqrt(E) * np.array([np.cos(th), np.sin(th)]))


def streak(R=80):
    out = []
    for s in (1, -1):
        d = np.array([np.cos(np.radians(CHI)), s * np.sin(np.radians(CHI))])
        out.append(Ti @ np.outer(d, [-R, R]))
    return out


def label(ax, x, y, s, **k):
    k.setdefault('fontsize', 7.5); k.setdefault('family', MONO)
    ax.text(x, y, s, **k)


def plate(name, width_mm, dpi=450):
    """One of the page's stored pictures, brought down (never up) to `dpi` at the width it is printed."""
    im = Image.open(IMG / name).convert('RGB'); w = int(round(width_mm / 25.4 * dpi))
    if w < im.width: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    return np.asarray(im)


def svgpdf(src, name):
    """A figure of the page drawn as SVG, set in the book's fonts at 104 mm wide."""
    import cairosvg
    t = (REPO / src).read_text(encoding='utf8')
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', t).group(1).split()]
    t = re.sub(r"'IBM Plex Mono'(,\s*monospace)?", "'Latin Modern Mono Prop Light'", t)
    t = re.sub(r"'IBM Plex S(?:ans|erif)'(,\s*(?:sans-)?serif)?", "'Latin Modern Roman'", t)
    t = re.sub(r'style="width:100%;max-width:\d+px;height:auto;', 'style="', t)
    t = t.replace('<svg ', '<svg width="104mm" height="%.2fmm" ' % (104 * vb[3] / vb[2]), 1)
    cairosvg.svg2pdf(bytestring=t.encode('utf8'), write_to=str(OUT / (name + '.pdf')))


# ---------------------------------------------------------------- chapter 1: the machine
@figure
def machine():
    f = fig(96, 78); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(-1.25, 2.35); ax.set_ylim(-2.45, 0.42); ax.set_aspect('equal'); ax.axis('off')
    t1, t2 = np.radians(28), np.radians(68)
    e = np.array([np.sin(t1), -np.cos(t1)]); u2 = np.array([np.sin(t2), -np.cos(t2)]); tp = e + u2
    ax.plot([0, 0], [0, -1.35], color=GREY, lw=0.5, ls=(0, (3, 3)))
    ax.plot([e[0], e[0]], [e[1], e[1] - 1.1], color=GREY, lw=0.5, ls=(0, (3, 3)))
    ax.plot([e[0], e[0] + 0.75 * e[0]], [e[1], e[1] + 0.75 * e[1]], color=INK, lw=0.5, ls=(0, (1, 2)))
    ax.plot([0, e[0]], [0, e[1]], color=INK, lw=5.5, solid_capstyle='round')
    ax.plot([e[0], tp[0]], [e[1], tp[1]], color=WINE, lw=5.5, solid_capstyle='round')
    ax.add_patch(plt.Circle((0, 0), 0.06, fc=PAPER, ec=INK, lw=1.2, zorder=5))
    ax.add_patch(plt.Circle(e, 0.06, fc=PAPER, ec=WINE, lw=1.2, zorder=5))
    ax.add_patch(plt.Rectangle((-0.35, 0.02), 0.7, 0.07, fc=INK, ec='none'))
    for k in range(8): ax.plot([-0.33 + k * 0.09, -0.27 + k * 0.09], [0.09, 0.16], color=INK, lw=0.6)
    for c in (e / 2, e + u2 / 2): ax.add_patch(plt.Circle(c, 0.045, fc=GOLD_D, ec='none', zorder=6))
    def arc(c, r, a0, a1, col, txt, rl):
        a = np.linspace(a0, a1, 60); ax.plot(c[0] + r * np.sin(a), c[1] - r * np.cos(a), color=col, lw=0.9)
        m = (a0 + a1) / 2; ax.text(c[0] + rl * np.sin(m), c[1] - rl * np.cos(m), txt, color=col, fontsize=11, ha='center', va='center')
    arc((0, 0), 0.62, 0, t1, INK, r'$\theta_1$', 0.8)
    arc(e, 0.42, 0, t2, WINE, r'$\theta_2$', 0.58)
    arc(e, 0.72, t1, t2, BLUE_D, r'$\Delta$', 0.9)
    ax.plot(*tp, 'o', ms=5, color=WINE, mec=PAPER, mew=0.8, zorder=7)
    label(ax, -0.62, 0.05, 'PIN', color=INK); label(ax, e[0] - 0.55, e[1] - 0.05, 'ELBOW', color=WINE)
    label(ax, tp[0] + 0.08, tp[1] - 0.1, 'TIP', color=WINE)
    ax.text(e[0] / 2 - 0.5, e[1] / 2 + 0.05, 'rod 1', color=INK, fontsize=8.5, ha='right')
    ax.text(e[0] + u2[0] / 2 + 0.05, e[1] + u2[1] / 2 + 0.22, 'rod 2', color=WINE, fontsize=8.5)
    ax.text(-1.2, -2.05, 'gold dots: centres of mass\n$\\Delta = \\theta_2 - \\theta_1$: bend of the elbow', fontsize=8, va='top')
    return f

@emblem
def e_machine(ax):
    t1, t2 = np.radians(25), np.radians(75); e = np.array([np.sin(t1), -np.cos(t1)]); tp = e + [np.sin(t2), -np.cos(t2)]
    z = en.run(0.0, 1.6, 6, dt=1 / 500, every=2); x, h = en.tip(z)
    ax.plot(x[:, 0], h[:, 0], color=ROSE, lw=0.5, alpha=0.7)
    ax.plot([0, e[0], tp[0]], [0, e[1], tp[1]], color=PAPER, lw=2.4); ax.plot([0, e[0]], [0, e[1]], 'o', ms=3, color=GOLD)
    ax.set_xlim(-2.1, 2.1); ax.set_ylim(-2.1, 0.5)


# ---------------------------------------------------------------- chapter 2: the hall of a hundred pendulums
def cells(T=6.0):
    p1c = (np.arange(10) - 4.5) * 71.12 / 10; p2c = (np.arange(10) - 4.5) * 4.0
    P1, P2 = np.meshgrid(p1c, p2c)
    z = en.run(P1.ravel(), P2.ravel(), T, dt=1 / 3000, every=6)
    return p1c, p2c, z


@figure
def hall():
    p1c, p2c, z = cells()
    f = fig(138, 90); ax = f.add_axes([0.06, 0.08, 0.93, 0.9]); hx, hy = 35.56, 20.0
    im = plate('chaos-sheet-fine.webp', 0.93 * 138)
    ax.imshow(im, extent=[-hx, hx, -hy, hy], interpolation='none', zorder=0)
    x, h = en.tip(z); s = 0.4 * 4.0 / 2.0 / 2            # 2 m reach = 0.4 of the cell's shorter side (4 kg m^2/s)
    s = 0.4 * 4.0 / 2.0
    for k in range(100):
        i, j = divmod(k, 10)
        ax.plot(p1c[j] + s * x[:, k] / 2 * 1.0 * (71.12 / 10 / 4.0) * 0 + p1c[j] + 0 - p1c[j] + s * x[:, k] * (1), p2c[i] + s * h[:, k], color=PAPER, lw=0.22, alpha=0.9, zorder=3) if False else None
        ax.plot(p1c[j] + s * x[:, k], p2c[i] + s * h[:, k], color=PAPER, lw=0.2, alpha=0.88, zorder=3)
    for E, c in ((9.8, BLUE), (39.2, GOLD)):
        q = ellipse(E); ax.plot(q[0], q[1], color=c, lw=0.7, zorder=4)
    ax.plot(3.557, 12.211, 'o', ms=6, mfc='none', mec=ROSE, mew=0.9, zorder=5)
    ax.set_xlim(-hx, hx); ax.set_ylim(-hy, hy)
    ax.set_xticks(p1c); ax.set_xticklabels(['%.1f' % v for v in p1c], fontsize=6.5)
    ax.set_yticks(p2c); ax.set_yticklabels(['%g' % v for v in p2c], fontsize=6.5)
    ax.set_xlabel(r'$p_1$  (kg m$^2$/s): the strike on the upper rod', fontsize=8); ax.set_ylabel(r'$p_2$  (kg m$^2$/s)', fontsize=8)
    for s_ in ax.spines.values(): s_.set_visible(False)
    ax.tick_params(length=0)
    return f


@emblem
def e_hall(ax):
    p1c, p2c, z = cells(2.5); x, h = en.tip(z)
    for k, (i, j) in enumerate([(i, j) for i in range(10) for j in range(10)]):
        if 4 <= i <= 6 and 4 <= j <= 6:
            ax.plot(j + 0.22 * x[:, k], i + 0.22 * h[:, k], color=PAPER if (i + j) % 2 else ROSE, lw=0.4)
    ax.set_xlim(3.4, 6.6); ax.set_ylim(3.4, 6.6)


@figure
def sheet_energy():
    f = fig(104, 64); ax = f.add_axes([0.09, 0.13, 0.88, 0.84])
    for E, c, w in ((9.8, BLUE_D, 0.9), (29.4, GOLD_D, 0.9), (39.2, WINE, 1.1), (410.38, GREY, 0.6)):
        q = ellipse(E); ax.plot(q[0], q[1], color=c, lw=w)
        if E < 100:
            k = np.argmax(q[0]); y0 = {9.8: -4.0, 29.4: -8.0, 39.2: -12.0}[E]
            ax.annotate('%g J' % E, xy=q[:, k], xytext=(17, y0), fontsize=7.5, color=c, arrowprops=dict(arrowstyle='-', lw=0.4, color=c))
    ax.plot([-30, 30], [-20, 20], color=INK, lw=0.6, ls=(0, (4, 2)))
    ax.plot(3.557, 12.211, 'o', ms=4, color=WINE); ax.text(-1.0, 14.6, 'the butterfly, 410.38 J', fontsize=7.5, color=WINE, ha='center')
    ax.plot(3.03, 4.03, 'o', ms=3, color=INK); ax.text(-0.6, 6.0, '32.15 J', fontsize=7.5, ha='right')
    ax.text(22.0, 13.0, r'$\dot\theta_1 = 0$', fontsize=8)
    ax.text(-34, 17, 'upper rod starts\nbackwards', fontsize=7.5, color=GREY, va='top'); ax.text(34, -17.5, 'upper rod starts\nforwards', fontsize=7.5, color=GREY, ha='right')
    ax.set_xlim(-35.56, 35.56); ax.set_ylim(-20, 20); ax.set_aspect('equal')
    ax.set_xlabel(r'$p_1$ (kg m$^2$/s)'); ax.set_ylabel(r'$p_2$ (kg m$^2$/s)')
    ax.axhline(0, color=GREY, lw=0.3); ax.axvline(0, color=GREY, lw=0.3)
    return f

@emblem
def e_ellipse(ax):
    for E, c in ((9.8, BLUE), (29.4, GOLD), (39.2, ROSE)):
        q = ellipse(E); ax.plot(q[0], q[1], color=c, lw=1.0)
    ax.plot([-9, 9], [-6, 6], color=PAPER, lw=0.5, ls=(0, (3, 2))); ax.set_xlim(-10, 10); ax.set_ylim(-5.5, 5.5)


# ---------------------------------------------------------------- chapter 3: two rhythms
@figure
def modes():
    f = fig(104, 56)
    U = np.array([[en.U1, 0], [0, en.U2]]); M0 = np.array([[en.A, en.C], [en.C, en.B]])
    w2, V = np.linalg.eig(np.linalg.solve(M0, U)); o = np.argsort(w2); w2, V = w2[o].real, V[:, o].real
    per = 2 * np.pi / np.sqrt(w2)
    names = ['slow sway', 'fast flutter']
    for k in range(2):
        ax = f.add_axes([0.0 + 0.24 * k, 0.04, 0.22, 0.92]); ax.set_aspect('equal'); ax.axis('off')
        v = V[:, k] / V[0, k] * 0.32
        for sgn, a in ((1, 1.0), (-1, 0.3)):
            t1, t2 = sgn * v; e = np.array([np.sin(t1), -np.cos(t1)]); tp = e + [np.sin(t2), -np.cos(t2)]
            ax.plot([0, e[0], tp[0]], [0, e[1], tp[1]], color=[INK, WINE][k], lw=3, alpha=a, solid_capstyle='round')
        ax.plot([0, 0], [0, -2.1], color=GREY, lw=0.4, ls=':')
        ax.set_xlim(-1.1, 1.1); ax.set_ylim(-2.6, 0.1)
        ax.text(0, -2.3, names[k], ha='center', va='top', fontsize=7.5, family=MONO)
        ax.text(0, -2.62, 'period %.2f s' % per[k], ha='center', va='top', fontsize=8)
    ax = f.add_axes([0.53, 0.2, 0.46, 0.76])
    t = np.linspace(0, 5, 900); w = np.sqrt(w2); s1 = np.sin(w[0] * t); s2 = 0.45 * np.sin(w[1] * t)
    ax.plot(t, s1 + 3.0, color=INK, lw=0.7); ax.plot(t, s2 + 1.4, color=WINE, lw=0.7); ax.plot(t, s1 + s2 - 1.0, color=BLUE_D, lw=0.8)
    for y, txt, c in ((4.15, 'slow sway', INK), (2.0, 'fast flutter', WINE), (0.55, 'any small swing: the sum', BLUE_D)):
        ax.text(0.05, y, txt, fontsize=7, family=MONO, color=c)
    ax.set_yticks([]); ax.spines['left'].set_visible(False); ax.set_xlabel('time (s)'); ax.set_xlim(0, 5); ax.set_ylim(-2.6, 4.6)
    return f

@emblem
def e_modes(ax):
    t = np.linspace(0, 4, 600)
    ax.plot(t, np.sin(2.679 * t), color=PAPER, lw=0.9); ax.plot(t, 0.5 * np.sin(7.185 * t) - 0.1, color=ROSE, lw=0.9)
    ax.plot(t, np.sin(2.679 * t) + 0.5 * np.sin(7.185 * t) - 2.6, color=GOLD, lw=0.9); ax.set_xlim(0, 4); ax.set_ylim(-4.3, 1.4)


# ---------------------------------------------------------------- chapter 4 / 16 / 17: the strobe leaf at 40 J
def leaf(E=40.0, n=110, Tw=200.0, seed=1):
    rng = np.random.default_rng(seed)
    # starts on the strobe theta1 = 0: theta2 spread, p2 spread, p1 from the energy, forward root (4.6)
    t2 = rng.uniform(-np.pi, np.pi, n); p2 = rng.uniform(-3.5, 3.5, n)
    Ek = E - en.U2 * (1 - np.cos(t2)); c = np.cos(t2); det = en.A * en.B - en.C ** 2 * c ** 2
    disc = det * (2 * en.B * Ek - p2 ** 2); ok = disc > 0
    t2, p2, c, disc = t2[ok], p2[ok], c[ok], disc[ok]
    p1 = (en.C * c * p2 + np.sqrt(disc)) / en.B
    t2 = np.concatenate([t2, np.zeros(10)]); p2 = np.concatenate([p2, np.linspace(-2.6, 2.6, 10)])
    p1 = np.concatenate([p1, (en.C * p2[-10:] + np.sqrt((en.A * en.B - en.C ** 2) * (2 * en.B * E - p2[-10:] ** 2))) / en.B])
    dt = 1 / 600; z = np.array([np.zeros_like(t2), t2, p1, p2]); pts = []
    for k in range(int(Tw / dt)):
        k1 = en.rhs(z); k2 = en.rhs(z + dt / 2 * k1); k3 = en.rhs(z + dt / 2 * k2); k4 = en.rhs(z + dt * k3)
        zn = z + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        a, b = np.mod(z[0] + np.pi, 2 * np.pi) - np.pi, np.mod(zn[0] + np.pi, 2 * np.pi) - np.pi
        hit = (a < 0) & (b >= 0) & (np.abs(a - b) < 1)
        if hit.any():
            w = -a[hit] / (b[hit] - a[hit]); s = z[:, hit] * (1 - w) + zn[:, hit] * w
            pts.append(np.vstack([np.mod(s[1] + np.pi, 2 * np.pi) - np.pi, s[3], np.nonzero(hit)[0]]))
        z = zn
    return np.hstack(pts)


_leaf = {}
def get_leaf():
    if 'v' not in _leaf:
        cache = OUT / 'leaf40.npy'
        if cache.exists(): _leaf['v'] = np.load(cache)
        else: _leaf['v'] = leaf(); np.save(cache, _leaf['v'])
    return _leaf['v']


@figure
def strobe():
    P = get_leaf(); f = fig(104, 66); ax = f.add_axes([0.1, 0.14, 0.87, 0.83])
    ids = P[2].astype(int); n = ids.max() + 1
    # a motion counts as calm (an island) if its dots stay on a thin loop: few distinct cells on a coarse grid
    calm = np.zeros(n, bool)
    for i in range(n):
        q = P[:2, ids == i]
        if q.shape[1] < 40: continue
        cells_ = set(zip((q[0] * 12).astype(int), (q[1] * 12).astype(int)))
        calm[i] = len(cells_) < 0.55 * q.shape[1] and len(cells_) < 160
    sea = ~calm[ids]
    ax.scatter(P[0, sea], P[1, sea], s=0.25, color=GREY, lw=0, alpha=0.75)
    ax.scatter(P[0, ~sea], P[1, ~sea], s=0.35, c=ids[~sea] % 7, cmap=matplotlib.colors.ListedColormap([WINE, INK, GOLD_D, BLUE_D, '#6a0010', '#8a4a00', '#3a5a20']), lw=0)
    ax.axvline(0, color=WINE, lw=0.5, ls=(0, (4, 2)))
    ax.set_xlim(-np.pi, np.pi); ax.set_ylim(-4.2, 4.2)
    ax.set_xticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi]); ax.set_xticklabels([r'$-\pi$', r'$-\pi/2$', '0', r'$\pi/2$', r'$\pi$'])
    ax.set_xlabel(r'$\theta_2$ at the flash (rad)'); ax.set_ylabel(r'$p_2$ at the flash (kg m$^2$/s)')
    ax.text(0.06, 3.85, 'mirror line\n$\\theta_2 = 0$', fontsize=7, color=WINE, va='top')
    return f


@emblem
def e_strobe(ax):
    P = get_leaf(); ax.scatter(P[0], P[1], s=0.08, color=ROSE, lw=0, alpha=0.8); ax.set_xlim(-np.pi, np.pi); ax.set_ylim(-4.2, 4.2)


# ---------------------------------------------------------------- chapter 5: twins
@figure
def twins():
    f = fig(104, 58); ax = f.add_axes([0.1, 0.17, 0.86, 0.8])
    strikes = [((3.03, 4.03), WINE, 'chaotic strike (3.03, 4.03): 32.15 J'), ((1.0, 0.5), INK, 'calm strike (1.0, 0.5): 0.67 J')]
    for (p1, p2), c, name in strikes:
        a = en.run([p1], [p2], 30, dt=1 / 2000, every=20, th=(0, 0))
        b = en.run([p1], [p2], 30, dt=1 / 2000, every=20, th=(1e-4, 0))
        d = np.sqrt(((a[:, :, 0] - b[:, :, 0]) ** 2).sum(1)); t = np.arange(len(d)) / 100
        ax.semilogy(t, d, color=c, lw=0.7, label=name)
        k = np.argmax(d >= 0.1)
        if d.max() >= 0.1: ax.plot(t[k], 0.1, 'o', ms=3.5, color=c); ax.text(t[k] + 0.5, 0.035, r'parted at $t^* = %.1f$ s' % t[k], fontsize=7.5, color=c)
    ax.axhline(0.1, color=GREY, lw=0.5, ls=(0, (4, 2))); ax.text(29.8, 0.13, 'gap 0.1: parted', fontsize=7, ha='right', color=GREY)
    ax.set_xlim(0, 30); ax.set_ylim(3e-5, 300); ax.set_xlabel('time (s)'); ax.set_ylabel('gap $d$ between the twins')
    ax.legend(frameon=False, fontsize=7, loc='center right', bbox_to_anchor=(1, 0.33))
    return f

@emblem
def e_twins(ax):
    p = (3.03, 4.03); a = en.run([p[0]], [p[1]], 9, dt=1 / 1500, every=3); b = en.run([p[0]], [p[1]], 9, dt=1 / 1500, every=3, th=(0.02, 0))
    for z, c in ((a, PAPER), (b, ROSE)):
        x, h = en.tip(z); ax.plot(x[:, 0], h[:, 0], color=c, lw=0.45, alpha=0.9)
    ax.set_xlim(-2.1, 2.1); ax.set_ylim(-2.1, 2.1)


# ---------------------------------------------------------------- chapter 6: the eye on the sheet
@figure
def eye_sheet():
    f = fig(138, 84); ax = f.add_axes([0.06, 0.1, 0.93, 0.88]); hx, hy = 35.56, 20.0
    im = plate('chaos-sheet-fine.webp', 0.93 * 138)
    ax.imshow(im, extent=[-hx, hx, -hy, hy], interpolation='none')
    for E, c in ((9.8, BLUE), (29.4, GOLD), (39.2, ROSE), (196, PAPER)):
        q = ellipse(E); ax.plot(q[0], q[1], color=c, lw=0.7, ls='-' if E < 100 else (0, (4, 3)))
    for q in streak(): ax.plot(q[0], q[1], color=BLUE, lw=0.5, ls=(0, (6, 3)))
    for txt, x, y, c in (('pupil < 9.8 J', -1.2, -0.6, BLUE), ('iris 9.8 to 39.2 J', 9.5, 6.8, GOLD), ('196 J', 22.0, 10.5, PAPER),
                         ('streak', -31.5, -12.2, BLUE)):
        ax.text(x, y, txt, color=c, fontsize=7, family=MONO, ha='center')
    ax.set_xlim(-hx, hx); ax.set_ylim(-hy, hy); ax.set_xlabel(r'$p_1$ (kg m$^2$/s)'); ax.set_ylabel(r'$p_2$ (kg m$^2$/s)')
    return f


@emblem
def e_eye(ax):
    for E, c in ((9.8, BLUE), (29.4, GOLD), (39.2, ROSE)):
        q = ellipse(E); ax.plot(q[0], q[1], color=c, lw=1.0)
    for q in streak(): ax.plot(q[0], q[1], color=PAPER, lw=0.5, ls=(0, (4, 2)))
    ax.set_xlim(-16, 16); ax.set_ylim(-8, 8)


# ---------------------------------------------------------------- chapter 7: the lean
@figure
def lean():
    f = fig(104, 60); ax = f.add_axes([0.02, 0.02, 0.5, 0.96]); ax.set_aspect('equal'); ax.axis('off')
    q = ellipse(9.8); ax.plot(q[0], q[1], color=WINE, lw=1.1)
    w, v = np.linalg.eigh(Q); L1, L2 = np.sqrt(9.8 / w[0]), np.sqrt(9.8 / w[1]); th = np.arctan2(v[1, 0], v[0, 0]) % np.pi
    ax.plot([-L1 * np.cos(th), L1 * np.cos(th)], [-L1 * np.sin(th), L1 * np.sin(th)], color=INK, lw=0.6)
    ax.plot([L2 * np.sin(th), -L2 * np.sin(th)], [-L2 * np.cos(th), L2 * np.cos(th)], color=INK, lw=0.6)
    ax.plot([-6.2, 6.2], [0, 0], color=GREY, lw=0.4); ax.plot([0, 0], [-3.2, 3.2], color=GREY, lw=0.4)
    a = np.linspace(0, th, 30); ax.plot(3.4 * np.cos(a), 3.4 * np.sin(a), color=WINE, lw=0.6); ax.text(3.6, 0.55, r'$%.1f^\circ$' % np.degrees(th), fontsize=8, color=WINE)
    ax.text(L1 * np.cos(th) + 0.1, L1 * np.sin(th) + 0.15, '%.2f' % L1, fontsize=7.5); ax.text(-L2 * np.sin(th) - 0.9, L2 * np.cos(th) + 0.1, '%.2f' % L2, fontsize=7.5)
    ax.text(5.9, -0.55, '$p_1$', fontsize=9); ax.text(0.15, 3.0, '$p_2$', fontsize=9)
    ax.text(-6.0, -3.6, r'$K = 9.8$ J: the pupil edge (kg m$^2$/s)', fontsize=7.5, color=WINE)
    ax = f.add_axes([0.57, 0.08, 0.41, 0.86]); ax.set_aspect('equal'); ax.axis('off')
    eta = np.degrees(np.arccos(-3 / 4))
    for ang, txt, c in ((0, r'$p_1$', INK), (eta, r'$p_2$', WINE)):
        ax.annotate('', xy=(np.cos(np.radians(ang)), np.sin(np.radians(ang))), xytext=(0, 0), arrowprops=dict(arrowstyle='-|>', lw=0.9, color=c, mutation_scale=8))
        ax.text(1.12 * np.cos(np.radians(ang)), 1.12 * np.sin(np.radians(ang)), txt, color=c, fontsize=10, ha='center', va='center')
    a = np.linspace(0, np.radians(eta), 60); ax.plot(0.38 * np.cos(a), 0.38 * np.sin(a), color=BLUE_D, lw=0.7)
    ax.text(0.05, 0.5, r'$\eta = 138.6^\circ$', fontsize=8.5, color=BLUE_D)
    ax.text(-0.95, -0.42, 'the two pushes measured\nby energy: $\\cos\\eta = -3/4$', fontsize=7.5)
    ax.set_xlim(-1.05, 1.3); ax.set_ylim(-0.6, 1.1)
    return f


@emblem
def e_lean(ax):
    q = ellipse(9.8); ax.plot(q[0], q[1], color=ROSE, lw=1.1); th = np.radians(22.5)
    ax.plot([-6 * np.cos(th), 6 * np.cos(th)], [-6 * np.sin(th), 6 * np.sin(th)], color=PAPER, lw=0.6)
    ax.plot([-6.5, 6.5], [0, 0], color=MUTED, lw=0.4); ax.set_xlim(-6.6, 6.6); ax.set_ylim(-3, 3)


# ---------------------------------------------------------------- chapter 8: straightened
@figure
def straight():
    f = fig(138, 62)
    a = plate('eye-struck.webp', 0.53 * 138); b = plate('eye-spin-fold.webp', 0.37 * 138)
    ax = f.add_axes([0.05, 0.14, 0.53, 0.84]); ax.imshow(a, extent=[-14.4, 14.4, -8.1, 8.1], interpolation='none')
    ax.set_xlabel(r'$p_1$ (kg m$^2$/s)'); ax.set_ylabel(r'$p_2$'); ax.set_title('as struck', fontsize=8, family=MONO, loc='left', pad=2)
    ax = f.add_axes([0.62, 0.14, 0.37, 0.84]); ax.imshow(b, extent=[-8.8, 8.8, -8.8, 8.8], interpolation='none')
    ax.set_xlabel(r'spin $X$ ($\sqrt{\rm J}$)'); ax.set_ylabel(r'fold $Y$ ($\sqrt{\rm J}$)'); ax.set_title('straightened: $K = X^2 + Y^2$', fontsize=8, loc='left', pad=2)
    ax.text(5.0, 7.5, r'$60^\circ$', color=BLUE, fontsize=8)
    return f


@emblem
def e_circle(ax):
    th = np.linspace(0, 2 * np.pi, 300)
    for E, c in ((9.8, BLUE), (29.4, GOLD), (39.2, ROSE)): ax.plot(np.sqrt(E) * np.cos(th), np.sqrt(E) * np.sin(th), color=c, lw=1.0)
    for s in (1, -1): ax.plot([-8 * np.cos(np.radians(60)), 8 * np.cos(np.radians(60))], [-8 * s * np.sin(np.radians(60)), 8 * s * np.sin(np.radians(60))], color=PAPER, lw=0.5, ls=(0, (4, 2)))
    ax.set_xlim(-12, 12); ax.set_ylim(-7, 7)


# ---------------------------------------------------------------- chapter 9: the valley
@figure
def valley():
    f = fig(104, 56); ax = f.add_axes([0.1, 0.18, 0.86, 0.79])
    D = np.linspace(-np.pi, 3 * np.pi, 800); ratio = (8 / 3) / (5 / 3 + np.cos(D))
    ax.plot(np.degrees(D), ratio, color=INK, lw=0.9)
    for E, c, txt in ((3.04, BLUE_D, r'$55^\circ$ from pure spin: $E = 3.04\,X^2$, rocks'), (5.60, WINE, r'$65^\circ$: $E = 5.60\,X^2$, folds through')):
        ax.axhline(E, color=c, lw=0.7, ls=(0, (4, 2))); ax.text(-170, E + 0.12, txt, fontsize=7.5, color=c)
    ax.fill_between(np.degrees(D), ratio, 3.04, where=ratio < 3.04, color=BLUE_D, alpha=0.12, lw=0)
    ax.set_xlim(-180, 540); ax.set_ylim(0, 6.2); ax.set_xticks([-180, 0, 180, 360, 540])
    ax.set_xlabel(r'bend of the elbow $\Delta$ (degrees)'); ax.set_ylabel(r'floor $L^2/2I(\Delta)$ in units of $X^2$')
    ax.text(180, 4.15, 'folded: 4', fontsize=7.5, ha='center'); ax.text(0, 0.55, 'straight: 1', fontsize=7.5, ha='center')
    return f


@emblem
def e_valley(ax):
    D = np.linspace(-np.pi, 3 * np.pi, 400); ax.plot(D, (8 / 3) / (5 / 3 + np.cos(D)), color=PAPER, lw=1.0)
    ax.axhline(3.04, color=BLUE, lw=0.6, ls=(0, (3, 2))); ax.axhline(5.6, color=ROSE, lw=0.6, ls=(0, (3, 2))); ax.set_ylim(0, 6.5)


# ---------------------------------------------------------------- chapter 10: other rods (curve B from the page's own SVG)
@figure
def curveb():
    svgpdf('tools/fig13/organiser/fig-curveb.svg', 'curveb')
    return None


@emblem
def e_rods(ax):
    for mu, c in ((0.25, ROSE), (1, PAPER), (4, GOLD)):
        lam = 1 / mu; t1, t2 = np.radians(30), np.radians(80); e = np.array([np.sin(t1), -np.cos(t1)])
        tp = e + lam * np.array([np.sin(t2), -np.cos(t2)]) * 0.6
        ax.plot([0, e[0], tp[0]], [0, e[1], tp[1]], color=c, lw=0.6 + 1.2 * np.sqrt(mu))
    ax.set_xlim(-1, 4); ax.set_ylim(-2.6, 0.3)


# ---------------------------------------------------------------- chapter 11: rosettes on the table
@figure
def rosettes():
    f = fig(138, 34); chis = [30, 55, 65, 75, 89]
    for k, chi in enumerate(chis):
        X, Y = 6 * np.cos(np.radians(chi)), 6 * np.sin(np.radians(chi)); p = Ti @ np.array([X, Y])
        z = en.run([p[0]], [p[1]], 14, dt=1 / 2000, every=4, g=0.0); x, h = en.tip(z)
        ax = f.add_axes([k / 5 + 0.005, 0.16, 0.19, 0.82]); ax.set_aspect('equal'); ax.axis('off')
        ax.plot(x[:, 0], h[:, 0], color=WINE if chi > CHI else INK, lw=0.35)
        ax.plot(0, 0, 'o', ms=2, color=GOLD_D); ax.set_xlim(-2.05, 2.05); ax.set_ylim(-2.05, 2.05)
        ax.text(0, -2.6, r'$\chi = %d^\circ$' % chi + (' rocks' if chi < CHI else ' folds through'), ha='center', fontsize=7.5)
    return f


@emblem
def e_rosette(ax):
    p = Ti @ np.array([6 * np.cos(np.radians(70)), 6 * np.sin(np.radians(70))])
    z = en.run([p[0]], [p[1]], 9, dt=1 / 1500, every=2, g=0.0); x, h = en.tip(z); ax.plot(x[:, 0], h[:, 0], color=GOLD, lw=0.45)
    ax.set_xlim(-2.1, 2.1); ax.set_ylim(-2.1, 2.1)


# ---------------------------------------------------------------- chapters 12-14: closed orbits, the butterfly
_lap = {}
def lap(p=(3.557313, 12.211005), T=2.659405, key='B'):
    if key not in _lap:
        _lap[key] = en.run([p[0]], [p[1]], T, dt=T / 40000, every=4)
    return _lap[key]


@figure
def butterfly():
    z = lap(); x, h = en.tip(z); f = fig(138, 76)
    ax = f.add_axes([0.0, 0.0, 0.5, 1.0]); ax.set_aspect('equal'); ax.axis('off')
    ax.plot(x[:, 0], h[:, 0], color=WINE, lw=0.45); ax.plot(0, 0, 'o', ms=2.5, color=GOLD_D)
    ax.set_xlim(-2.08, 2.08); ax.set_ylim(-2.08, 2.08)
    ax.text(-2.0, 1.92, 'one lap, 2.659 s: 24 lobes', fontsize=7.5, family=MONO, va='top')
    t = np.linspace(0, 2.659405, z.shape[0])
    ax = f.add_axes([0.58, 0.58, 0.4, 0.38]); ax.plot(t, np.degrees(z[:, 0, 0]), color=INK, lw=0.5)
    ax.set_ylabel(r'$\theta_1$ (deg)'); ax.set_xlim(0, 2.66); ax.set_yticks([-157, -90, 0, 90, 157]); ax.set_xticklabels([])
    ax.axhline(135, color=GREY, lw=0.3, ls=':'); ax.axhline(-135, color=GREY, lw=0.3, ls=':')
    ax = f.add_axes([0.58, 0.12, 0.4, 0.38])
    cd = np.cos(z[:, 1, 0] - z[:, 0, 0]); det = en.A * en.B - en.C ** 2 * cd ** 2
    w2 = (en.A * z[:, 3, 0] - en.C * cd * z[:, 2, 0]) / det
    ax.plot(t, w2, color=WINE, lw=0.5); ax.set_ylabel(r'$\dot\theta_2$ (rad/s)'); ax.set_xlabel('time (s)'); ax.set_xlim(0, 2.66)
    return f


@emblem
def e_butterfly(ax):
    z = lap(); x, h = en.tip(z); ax.plot(x[:, 0], h[:, 0], color=GOLD, lw=0.35); ax.set_xlim(-2.1, 2.1); ax.set_ylim(-2.1, 2.1)


@figure
def closed():
    """The stable 3-lobe rosette of the garden, (24.42, 0.00), and its neighbours."""
    f = fig(104, 40)
    for k, dp in enumerate([0.0, 0.6, 1.5]):
        z = en.run([24.42], [dp], 6, dt=1 / 4000, every=4); x, h = en.tip(z)
        ax = f.add_axes([k / 3, 0.15, 0.32, 0.83]); ax.set_aspect('equal'); ax.axis('off')
        ax.plot(x[:, 0], h[:, 0], color=[WINE, INK, GREY][k], lw=0.35); ax.set_xlim(-2.05, 2.05); ax.set_ylim(-2.05, 2.05)
        ax.text(0, -2.55, r'$\mathbf{p} = (24.42,\ %.1f)$' % dp, ha='center', fontsize=7.5)
    return f


@emblem
def e_closed(ax):
    z = en.run([24.42], [0.0], 2.2, dt=1 / 3000, every=2); x, h = en.tip(z); ax.plot(x[:, 0], h[:, 0], color=ROSE, lw=0.6)
    ax.set_xlim(-2.1, 2.1); ax.set_ylim(-2.1, 2.1)


@figure
def catch_phases():
    svgpdf('tools/fig13/story/fig-catch-phases.svg', 'catch_phases')
    return None


@emblem
def e_catch(ax):
    z = lap(); x, h = en.tip(z); ax.plot(x[:, 0], h[:, 0], color=PAPER, lw=0.3, alpha=0.6)
    a = np.linspace(np.radians(200), np.radians(340), 50); ax.plot(0.45 * np.cos(a), 0.45 * np.sin(a) + 0.0, color=GOLD, lw=1.2)
    ax.annotate('', xy=(0.45 * np.cos(a[-1]), 0.45 * np.sin(a[-1])), xytext=(0.45 * np.cos(a[-4]), 0.45 * np.sin(a[-4])), arrowprops=dict(arrowstyle='-|>', color=GOLD, lw=1.0))
    ax.set_xlim(-2.1, 2.1); ax.set_ylim(-2.1, 2.1)


# ---------------------------------------------------------------- chapter 15: how much has parted (numbers of the story, sec. 15.3 / 20.5)
@figure
def watch():
    svgpdf('tools/fig13/organiser/fig-watch.svg', 'watch')
    return None


@figure
def v2bar():
    f = fig(104, 13); ax = f.add_axes([0.02, 0.45, 0.96, 0.4])
    from matplotlib.colors import LinearSegmentedColormap
    cm = LinearSegmentedColormap.from_list('v2', V2)
    ax.imshow(np.linspace(0, 1, 2400)[None, :], aspect='auto', interpolation='none', cmap=cm, extent=[0, 0.9, 0, 1])
    ax.add_patch(plt.Rectangle((0.92, 0), 0.08, 1, color='black'))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    for x, s, ha in ((0, 'parted earliest', 'left'), (0.9, 'parted latest', 'right'), (0.96, 'never', 'center')):
        ax.text(x, -0.35, s, fontsize=7, family=MONO, ha=ha, va='top')
    return f


@emblem
def e_watch(ax):
    t = np.array([0.3, 3, 10, 95.8, 958]); s = np.array([0, 4.68, 31.04, 41.10, 42.13])
    ax.plot(np.log10(t), s, color=GOLD, lw=1.1); ax.plot(np.log10(t[1:]), s[1:], 'o', ms=2.5, color=ROSE); ax.set_xlim(-0.6, 3.1); ax.set_ylim(-3, 46)


@emblem
def e_bar(ax):
    from matplotlib.colors import LinearSegmentedColormap
    cm = LinearSegmentedColormap.from_list('v2', V2)
    for k in range(7):
        ax.add_patch(plt.Rectangle((k * 0.14, 0), 0.12, 1, color=cm(k / 6) if k < 6 else '#000000', ec=MUTED, lw=0.3))
    ax.set_xlim(-0.05, 1.0); ax.set_ylim(-0.6, 1.6)


# ---------------------------------------------------------------- chapter 16: the book and the wall (drawn)
@figure
def book():
    f = fig(104, 60); ax = f.add_axes([0, 0, 1, 1]); ax.set_aspect('equal'); ax.axis('off')
    def P(t, p, E): return np.array([t * 1.0 + p * 0.55, E * 0.9 + p * 0.32])
    for k, E in enumerate(np.linspace(0, 3.2, 7)):
        c = [P(-1.8, -1, E), P(1.8, -1, E), P(1.8, 1, E), P(-1.8, 1, E), P(-1.8, -1, E)]
        c = np.array(c).T; ax.fill(c[0], c[1], color=PAPER, ec=GREY, lw=0.5, zorder=k)
        th = np.linspace(0, 2 * np.pi, 80); r = 0.35 + 0.05 * k
        q = np.array([P(r * np.cos(a) * 1.6, r * np.sin(a) * 1.2, E) for a in th]).T; ax.plot(q[0], q[1], color=GOLD_D, lw=0.5, zorder=k)
    w = np.array([P(0, -1, 0), P(0, 1, 0), P(0, 1, 3.2), P(0, -1, 3.2), P(0, -1, 0)]).T
    ax.fill(w[0], w[1], color=WINE, alpha=0.25, ec=WINE, lw=0.8, zorder=20)
    ax.annotate('', xy=P(2.3, -1, 3.0), xytext=P(2.3, -1, 0), arrowprops=dict(arrowstyle='->', lw=0.6))
    ax.text(*P(2.45, -1, 1.5), 'energy $E$', fontsize=8, rotation=90, va='center')
    ax.text(*(P(1.9, -1, 0) + [0, -0.2]), r'$\theta_2$', fontsize=9); ax.text(*(P(-2.2, 0.3, 0) + [0, -0.1]), r'$p_2$', fontsize=9)
    ax.text(*(P(0.1, 1, 3.25) + [0, 0.1]), 'the wall $\\theta_2 = 0$: the strikes', fontsize=7.5, color=WINE)
    ax.text(*(P(-1.8, -1, 0.0) + [-0.05, -0.32]), 'one leaf = one energy; islands (gold) sit on the wall', fontsize=7.5)
    ax.set_xlim(-2.6, 3.3); ax.set_ylim(-1.1, 4.2)
    return f


@emblem
def e_book(ax):
    for k in range(6):
        y = k * 0.5; ax.plot([0, 3, 3.8, 0.8, 0], [y, y, y + 0.6, y + 0.6, y], color=MUTED, lw=0.5)
    ax.fill([1.5, 2.3, 2.3, 1.5], [0.3, 0.3 + 0.0, 2.8 + 0.6, 2.5 + 0.6], color=ROSE, alpha=0.5)
    ax.set_xlim(-0.3, 4.1); ax.set_ylim(-0.3, 3.5)


# ---------------------------------------------------------------- chapter 17: the dome and the breathing ellipse
@figure
def dome():
    f = fig(104, 52); E = 40.0
    ax = f.add_axes([0.02, 0.1, 0.46, 0.88]); ax.set_aspect('equal')
    for k, (t1, t2) in enumerate([(0, 0), (0.6, 1.5), (1.2, -0.6), (2.4, 2.9)]):
        V = en.U1 * (1 - np.cos(t1)) + en.U2 * (1 - np.cos(t2)); cd = np.cos(t2 - t1)
        M = np.array([[en.A, en.C * cd], [en.C * cd, en.B]]); L = np.linalg.cholesky(M)
        th = np.linspace(0, 2 * np.pi, 200); u = np.sqrt(2 * (E - V)) * np.array([np.cos(th), np.sin(th)])
        q = L @ u; ax.plot(q[0], q[1], color=[WINE, INK, BLUE_D, GOLD_D][k], lw=0.8)
    ax.set_xlabel('$p_1$'); ax.set_ylabel('$p_2$'); ax.text(-9, 4.6, 'momenta allowed at four poses, 40 J', fontsize=7, family=MONO)
    ax = f.add_axes([0.54, 0.02, 0.45, 0.96], projection='3d'); ax.set_axis_off()
    u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 48), np.linspace(0, np.pi / 2, 16)); R = np.sqrt(E)
    ax.plot_wireframe(R * np.cos(u) * np.sin(v), R * np.sin(u) * np.sin(v), R * np.cos(v), color=GREY, lw=0.25)
    ax.plot(R * np.cos(u[0]), R * np.sin(u[0]), 0 * u[0], color=WINE, lw=0.8)
    ax.text(0, 0, R * 1.18, r'up: $Z = \sqrt{V}$ ($\sqrt{\rm J}$)', fontsize=7, ha='center')
    ax.text(R * 1.1, 0, -0.5, r'$\tilde X$', fontsize=8); ax.text(0, R * 1.25, -0.5, r'$\tilde Y$', fontsize=8)
    ax.view_init(22, 35); ax.set_box_aspect((1, 1, 0.55))
    return f


@emblem
def e_dome(ax):
    th = np.linspace(0, np.pi, 100)
    for r, c in ((1, PAPER), (0.8, MUTED), (0.6, MUTED)): ax.plot(np.cos(th), r * np.sin(th) * 0.9, color=c, lw=0.6)
    ax.plot([-1.1, 1.1], [0, 0], color=ROSE, lw=0.9); ax.set_xlim(-1.4, 1.4); ax.set_ylim(-0.3, 1.1)


# ---------------------------------------------------------------- chapter 18: four trunks
@figure
def trunks():
    f = fig(104, 52); ax = f.add_axes([0.02, 0.02, 0.44, 0.96]); ax.set_aspect('equal'); ax.axis('off')
    th = np.linspace(0, 2 * np.pi, 400)
    for r in (1, 1.6, 2.2): ax.plot(r * np.cos(th), r * np.sin(th), color=GREY, lw=0.4)
    for a in (60, 120, 240, 300):
        for r, w in ((1, 9), (1.6, 6), (2.2, 4)):
            s = np.radians(np.linspace(a - w / 2, a + w / 2, 20)); ax.plot(r * np.cos(s), r * np.sin(s), color=WINE, lw=2.2)
        ax.text(2.55 * np.cos(np.radians(a)), 2.55 * np.sin(np.radians(a)), r'$%d^\circ$' % a, ha='center', va='center', fontsize=8)
    ax.plot([-2.4, 2.4], [0, 0], color=GREY, lw=0.4); ax.text(2.45, 0.08, 'spin', fontsize=7)
    ax.set_xlim(-2.9, 2.9); ax.set_ylim(-2.9, 2.9)
    ax = f.add_axes([0.6, 0.2, 0.38, 0.75])
    E = np.array([600, 1200, 2400, 4800, 9600, 19200])
    ax.loglog(E, (E / 600.) ** -0.866, color=WINE, lw=0.9, label=r'measured $E^{-0.866}$')
    ax.loglog(E, (E / 600.) ** -1.0, color=GREY, lw=0.7, ls=(0, (4, 2)), label=r'first order $1/E$')
    ax.set_xlabel('energy $E$ (J)'); ax.set_ylabel('trunk width (rel.)'); ax.legend(frameon=False, fontsize=6.5)
    return f


@emblem
def e_trunks(ax):
    for a in (60, 120, 240, 300):
        ax.plot([0, np.cos(np.radians(a))], [0, np.sin(np.radians(a))], color=ROSE, lw=1.6)
    th = np.linspace(0, 2 * np.pi, 200); ax.plot(np.cos(th), np.sin(th), color=MUTED, lw=0.4); ax.set_xlim(-1.2, 1.2); ax.set_ylim(-1.2, 1.2)


# ---------------------------------------------------------------- chapter 19: zoom strip from the page's own stored zooms
@figure
def zooms():
    f = fig(138, 52)
    for k in range(6):
        im = plate('chaos-zoom%d.webp' % k, 0.325 * 138)
        ax = f.add_axes([(k % 3) / 3 + 0.004, 0.51 - 0.5 * (k // 3) + 0.005, 0.325, 0.48]); ax.imshow(im, interpolation='none'); ax.axis('off')
        ax.text(0.03, 0.92, 'zoom %d' % k, transform=ax.transAxes, color=PAPER, fontsize=7, family=MONO, va='top')
    return f


@emblem
def e_zoom(ax):
    for k in range(5):
        s = 0.5 ** k; ax.add_patch(plt.Rectangle((1 - s, 1 - s), 2 * s * 0.9, 2 * s * 0.55, fill=False, ec=[PAPER, ROSE, GOLD, BLUE, ROSE][k], lw=0.8))
    ax.set_xlim(-0.1, 2.0); ax.set_ylim(-0.1, 1.3)


# ---------------------------------------------------------------- chapter 20: the hour (numbers of sec. 20.5) / 21, A, B, C
@emblem
def e_clock(ax):
    th = np.linspace(0, 2 * np.pi, 200); ax.plot(np.cos(th), np.sin(th), color=PAPER, lw=0.8)
    for k in range(12): a = k * np.pi / 6; ax.plot([0.85 * np.cos(a), np.cos(a)], [0.85 * np.sin(a), np.sin(a)], color=MUTED, lw=0.6)
    ax.plot([0, 0.6 * np.cos(1.2)], [0, 0.6 * np.sin(1.2)], color=GOLD, lw=1.2); ax.plot([0, 0.8 * np.cos(-0.3)], [0, 0.8 * np.sin(-0.3)], color=ROSE, lw=0.8)
    ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.1, 1.1)


@emblem
def e_limits(ax):
    for k in range(5): ax.plot([0, 3], [k * 0.3, k * 0.3], color=MUTED, lw=0.5, ls=(0, (2, 2)))
    ax.plot([0, 3], [1.5, 1.5], color=ROSE, lw=1.0); ax.set_xlim(-0.2, 3.2); ax.set_ylim(-0.3, 1.8)


@emblem
def e_rk4(ax):
    t = np.linspace(0, 3, 200); ax.plot(t, np.sin(t * 1.3), color=PAPER, lw=0.8)
    for k in range(7):
        x = k * 0.45; ax.plot([x, x + 0.4], [np.sin(1.3 * x), np.sin(1.3 * x) + 0.4 * 1.3 * np.cos(1.3 * x)], color=GOLD, lw=0.9)
    ax.set_xlim(-0.1, 3.2); ax.set_ylim(-1.4, 1.4)


@emblem
def e_ruler(ax):
    ax.plot([0, 3], [0, 0], color=PAPER, lw=1.0)
    for k in range(31): ax.plot([k * 0.1, k * 0.1], [0, 0.12 if k % 5 else 0.25], color=PAPER if k % 10 else GOLD, lw=0.6)
    ax.set_xlim(-0.2, 3.2); ax.set_ylim(-0.4, 0.6)


@emblem
def e_sources(ax):
    for k in range(5): ax.add_patch(plt.Rectangle((k * 0.28, 0), 0.22, 1 - 0.08 * (k % 3), fc='none', ec=[ROSE, PAPER, GOLD, MUTED, ROSE][k], lw=0.8))
    ax.set_xlim(-0.2, 1.6); ax.set_ylim(-0.2, 1.2)


# ---------------------------------------------------------------- the cover and the part openers
@figure
def cover():
    z = lap(); x, h = en.tip(z); f = fig(160, 240); f.patch.set_facecolor(NIGHT); f.patch.set_alpha(1)
    ax = f.add_axes([0, 0, 1, 1]); ax.set_facecolor(NIGHT); ax.axis('off'); ax.set_xlim(-2.9, 2.9); ax.set_ylim(-5.6, 3.1)
    from matplotlib.collections import LineCollection
    from matplotlib.colors import LinearSegmentedColormap
    cm = LinearSegmentedColormap.from_list('c', ['#5a000c', '#d01020', '#ff6b5e', '#ffd27a', '#fbf8f3'])
    pts = np.stack([x[:, 0], h[:, 0] - 1.15], 1); seg = np.stack([pts[:-1], pts[1:]], 1)
    sp = np.hypot(*np.diff(pts, axis=0).T); c = (sp - sp.min()) / (sp.max() - sp.min())
    ax.add_collection(LineCollection(seg, colors=cm(0.25 + 0.75 * c), lw=0.32, alpha=0.95))
    ax.plot(0, -1.15, 'o', ms=3, color=GOLD)
    f.savefig(OUT / 'cover.pdf', facecolor=NIGHT); plt.close(f)
    return None


def part_art(name, p, T, g=1.0, color=(ROSE, GOLD)):
    z = en.run([p[0]], [p[1]], T, dt=1 / 2000, every=2, g=g); x, h = en.tip(z)
    f = fig(120, 120); ax = f.add_axes([0, 0, 1, 1]); ax.axis('off'); ax.set_aspect('equal')
    from matplotlib.collections import LineCollection
    from matplotlib.colors import LinearSegmentedColormap
    cm = LinearSegmentedColormap.from_list('c', list(color))
    pts = np.stack([x[:, 0], h[:, 0]], 1); seg = np.stack([pts[:-1], pts[1:]], 1)
    ax.add_collection(LineCollection(seg, colors=cm(np.linspace(0, 1, len(seg))), lw=0.3, alpha=0.9))
    ax.set_xlim(-2.05, 2.05); ax.set_ylim(-2.05, 2.05)
    f.savefig(OUT / ('part-%s.pdf' % name)); plt.close(f)


@figure
def parts():
    part_art('1', (1.2, 2.2), 30, color=(BLUE, PAPER))
    part_art('2', (3.03, 4.03), 25, color=(ROSE, GOLD))
    part_art('3', tuple(Ti @ np.array([6 * np.cos(np.radians(67)), 6 * np.sin(np.radians(67))])), 20, g=0.0, color=(GOLD, PAPER))
    part_art('4', (3.556, 10.0), 8, color=(ROSE, PAPER))
    part_art('5', (6.0, 2.0), 40, color=(GOLD, ROSE))
    part_art('6', (24.42, 0.6), 12, color=(BLUE, ROSE))
    part_art('7', (3.557313, 12.211005), 2.66, color=(GOLD, ROSE))
    return None


def main():
    for name, fn in FIGS.items():
        if ONLY and name not in ONLY: continue
        f = fn()
        if f is not None: save(f, OUT / (name + '.pdf'))
        print('figure', name, flush=True)
    for name, fn in EMBS.items():
        if ONLY and name not in ONLY: continue
        f = fig(46, 30); ax = f.add_axes([0, 0, 1, 1]); ax.axis('off'); fn(ax); ax.set_aspect('equal', adjustable='datalim')
        save(f, OUT / (name + '.pdf')); print('emblem', name, flush=True)


if __name__ == '__main__':
    main()
