# Data for the film "One line of a larger picture" (tools/fig13/gift/fractal-sheet.html). Computes every number and every example
# motion the film shows, from the same equations as the maps, and writes data.json plus the pictures into OUT (kept out of git; to R2).
#   python3 tools/fig13/film_sheet_data.py EYE_T.npy SHEET_RUN_DIR OUT
#   EYE_T.npy: t* (s) of the eye, 3840 x 2160, centre (0, 0), 28.8 x 16.2 (-1 = not parted); SHEET_RUN_DIR: Kaggle run s1 outputs.
import sys, os, json, math
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'notes', 'fig13', 'fractal-time', 'deep'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leaf, watch_scale as S
from PIL import Image

A, B, C, U1, U2 = leaf.A, leaf.B, leaf.C, leaf.U1, leaf.U2
E = 91.06026670154392                       # J: the energy of border window 2's centre kick (9.93078125, 7.695520833333333)
UNIT = leaf.UNIT; WATCH = 300 * UNIT        # both pictures watched 95.83 s, so their colours compare
HS = 1 / 2400                               # animation step (s); stored 30 times a second

def deriv(s):
    a, b, p, q = s; d = a - b; c = np.cos(d); sn = np.sin(d); det = A * B - C * C * c * c
    w1 = (B * p - C * c * q) / det; w2 = (A * q - C * c * p) / det; e = C * w1 * w2 * sn
    return np.array([w1, w2, -e - U1 * np.sin(a), e - U2 * np.sin(b)])
def step(s, h):
    k1 = deriv(s); k2 = deriv(s + h / 2 * k1); k3 = deriv(s + h / 2 * k2); k4 = deriv(s + h * k3); return s + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
def traj(s0, T, h=HS, fps=30):
    """States (4, n) for many pendulums at once; s0 (4, n). Returns (frames, 4, n) sampled fps times a second."""
    s = np.array(s0, float); per = int(round(1 / (fps * abs(h)))); out = [s.copy()]
    for _ in range(int(round(T * fps))):
        for _ in range(per): s = step(s, h)
        out.append(s.copy())
    return np.array(out)
def energy(s): return leaf.energy(s[0], s[1], s[2], s[3])
def section(s0, T, h=HS):
    """Strobe: every time the upper rod passes straight down (theta1 = 0 mod 2 pi) turning with omega1 < 0, the lower rod's (theta2, p2)."""
    s = np.array(s0, float).reshape(4, 1); dots = []; t = 0.0
    def w1(x): d = x[0] - x[1]; c = np.cos(d); return (B * x[2] - C * c * x[3]) / (A * B - C * C * c * c)
    while t < T:
        n = step(s, h); k0 = np.floor(s[0, 0] / (2 * np.pi) + .5); a0 = s[0, 0] - 2 * np.pi * k0; a1 = n[0, 0] - 2 * np.pi * k0
        if a0 > 0 >= a1 and w1(n)[0] < 0:
            f = a0 / (a0 - a1); x = s[:, 0] + f * (n[:, 0] - s[:, 0])
            dots.append([float((x[1] + np.pi) % (2 * np.pi) - np.pi), float(x[3]), round(t + f * h, 3)])
        s = n; t += h
    return dots
def lin(c): c = c / 255.0; return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def srgb(l): return np.clip(np.where(l <= 0.0031308, 12.92 * l, 1.055 * l ** (1 / 2.4) - 0.055) * 255 + 0.5, 0, 255).astype(np.uint8)
def shrink(rgb, k):
    H, W, _ = rgb.shape; return srgb(lin(rgb.astype(float)).reshape(H // k, k, W // k, k, 3).mean((1, 3)))

def main():
    eye_path, run_dir, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True); D = {}
    # ---- the eye map, watched 95.8 s, shrunk in linear light
    eye = np.load(eye_path).astype(np.float32); He, We = eye.shape
    rgb = S.colour(eye, WATCH).astype(np.uint8)
    Image.fromarray(shrink(rgb, 2)).save(os.path.join(out, 'map.webp'), 'WEBP', lossless=True)        # 1920 x 1080
    D['map'] = dict(file='map.webp', p1=[-14.4, 14.4], p2=[-8.1, 8.1], watch_s=WATCH, kicks=[We, He])
    # ---- the sheet at 91.06 J (Kaggle run s1), watched 95.8 s
    t, rep = leaf.paint_sheet(run_dir, 'F_L1_sheet_E91_4k', os.path.join(out, 'sheet_full.png'), watch_units=300)
    m = json.load(open(os.path.join(run_dir, 'F_L1_sheet_E91_4k.json'))); lo, hi = m['p2_range']
    full = np.asarray(Image.open(os.path.join(out, 'sheet_full.png')).convert('RGB'))
    Image.fromarray(shrink(full, 2)).save(os.path.join(out, 'sheet.webp'), 'WEBP', lossless=True)    # 1920 x 1080
    Hs, Ws = t.shape
    # the spine close-up: theta2 within +-0.3 rad, p2 the upper island (full resolution)
    j0, j1 = int(Hs * 0.05), int(Hs * 0.55); i0, i1 = int(Ws / 2 - Ws * 0.3 / (2 * np.pi)), int(Ws / 2 + Ws * 0.3 / (2 * np.pi))
    Image.fromarray(full[j0:j1, i0:i1]).save(os.path.join(out, 'spine.webp'), 'WEBP', lossless=True)
    th = lambda i: -np.pi + i / Ws * 2 * np.pi; pp = lambda j: hi - j / Hs * (hi - lo)
    D['sheet'] = dict(file='sheet.webp', theta2=[-np.pi, np.pi], p2=[lo, hi], watch_s=WATCH, points=[Ws, Hs], readback=rep,
                      reachable=int(np.isfinite(t).sum()), parted_319=float(((t >= 0) & (t <= 1000 * UNIT))[np.isfinite(t)].mean()),
                      spine=dict(file='spine.webp', theta2=[th(i0), th(i1)], p2=[pp(j1), pp(j0)]))
    # mirror: a point and its mirror (theta2 -> -theta2) both regular (black) or both not; on the 4k grid column i <-> Ws-1-i
    reach = np.isfinite(t); blk = reach & ((t < 0) | (t > WATCH)); both = reach & reach[:, ::-1]
    D['sheet']['mirror_black_agree'] = float((blk[both] == blk[:, ::-1][both]).mean())
    D['sheet']['t_mirror_identical'] = float((t[both] == t[:, ::-1][both]).mean())
    # island on the line: widest black run touching the centre in the upper half
    c = Ws // 2; widths = []
    for j in range(int(Hs * 0.05), int(Hs * 0.5)):
        if blk[j, c]:
            l = c
            while l > 0 and blk[j, l - 1]: l -= 1
            r = c
            while r < Ws - 1 and blk[j, r + 1]: r += 1
            widths.append((r - l + 1) * 2 * np.pi / Ws)
    D['sheet']['spine_island_max_width_rad'] = float(max(widths)) if widths else 0.0
    # ---- the ellipse K = E on the map, and the half of it that lands on this sheet (omega1 < 0)
    p2s = np.linspace(lo + 1e-9, hi - 1e-9, 721); arcm = leaf.p1_on_section(E, 0.0, p2s, -1.0); arcp = leaf.p1_on_section(E, 0.0, p2s, 1.0)
    D['ellipse'] = dict(minus=[[float(a), float(b)] for a, b in zip(arcm, p2s) if np.isfinite(a)],
                        plus=[[float(a), float(b)] for a, b in zip(arcp, p2s) if np.isfinite(a)])
    # the line theta2 = 0 of the sheet against the eye map along the same kicks (verdict at 95.8 s)
    jj = np.arange(Hs); p2c = hi - (jj + .5) / Hs * (hi - lo); p1c = leaf.p1_on_section(E, 0.0, p2c, -1.0)
    ie = np.floor((p1c + 14.4) / 28.8 * We).astype(int); je = np.floor((8.1 - p2c) / 16.2 * He).astype(int)
    ok = np.isfinite(p1c) & (ie >= 0) & (ie < We) & (je >= 0) & (je < He) & reach[:, c] & reach[:, c - 1]
    te = eye[np.clip(je, 0, He - 1), np.clip(ie, 0, We - 1)]; pe = (te >= 0) & (te <= WATCH)
    ps = lambda col: (t[:, col] >= 0) & (t[:, col] <= WATCH)
    D['line_vs_map'] = dict(kicks=int(ok.sum()), same_verdict_col_left=float((ps(c - 1)[ok] == pe[ok]).mean()),
                            same_verdict_col_right=float((ps(c)[ok] == pe[ok]).mean()), columns_theta2=[th(c - .5), th(c + .5)])
    # ---- twelve kicks of energy E on the omega1 < 0 half, p2 evenly spaced
    vis = np.isfinite(arcm) & (arcm > -14.4 * 0.97) & (arcm < 14.4 * 0.97) & (np.abs(p2s) < 8.1 * 0.97)   # the part of the half-ellipse inside the eye picture
    runs = np.split(np.flatnonzero(vis), np.flatnonzero(np.diff(np.flatnonzero(vis)) > 1) + 1); run = max(runs, key=len)   # longest piece
    D['ellipse']['visible_p2'] = [float(p2s[run[0]]), float(p2s[run[-1]])]
    k2 = np.linspace(p2s[run[0]] + 0.15, p2s[run[-1]] - 0.15, 12); k1 = leaf.p1_on_section(E, 0.0, k2, -1.0)
    ts = leaf.run(np.zeros(12), k1, k2, 2 * leaf.H0, int(math.ceil(300 * UNIT / (2 * leaf.H0))), 0.1)
    tstar = np.where(ts >= 0, ts * 2 * leaf.H0, -1.0)
    ie = np.floor((k1 + 14.4) / 28.8 * We).astype(int); je = np.floor((8.1 - k2) / 16.2 * He).astype(int)
    assert ((ie >= 0) & (ie < We) & (je >= 0) & (je < He)).all(), 'an example kick lies outside the eye picture'
    D['twelve'] = [dict(p1=float(a), p2=float(b), E=float(leaf.energy(0, 0, a, b)), tstar=float(x), map_pixel_tstar=float(eye[j, i]))
                   for a, b, x, i, j in zip(k1, k2, tstar, ie, je)]
    s0 = np.vstack([np.zeros(12), np.zeros(12), k1, k2]); tr = traj(s0, 10.0)
    D['twelve_traj'] = np.round(tr[:, :2, :], 4).transpose(2, 0, 1).tolist()          # [pendulum][frame][theta1, theta2]
    # ---- the example kick: the one of the twelve whose twin parts between 3 and 6 s; its twin; 10 s
    cand = [i for i in range(12) if 3 < tstar[i] < 6] or [int(np.argmin(np.abs(tstar - 4.5)))]
    ex = cand[0]; s0 = np.array([[0, 1e-4], [0, 0], [k1[ex]] * 2, [k2[ex]] * 2], float); tr = traj(s0, 10.0)
    gap = np.sqrt(((tr[:, :, 0] - tr[:, :, 1]) ** 2).sum(1))
    en = np.array([energy(tr[i, :, 0]) for i in range(tr.shape[0])])
    D['example'] = dict(index=ex, p1=float(k1[ex]), p2=float(k2[ex]), tstar=float(tstar[ex]), map_pixel_tstar=D['twelve'][ex]['map_pixel_tstar'],
                        frames=np.round(tr[:, :, 0], 5).tolist(), twin=np.round(tr[:, :2, 1], 5).tolist(), gap=np.round(gap, 6).tolist(),
                        energy_drift=float(np.abs(en - en[0]).max()), colour=[int(v) for v in S.colour(np.array([tstar[ex]]), WATCH)[0]])
    # ---- a crowd of 30 states of energy E in every pose (6 of them hanging straight), 9 s each
    rng = np.random.default_rng(11); n = 30; t1 = rng.uniform(-np.pi, np.pi, n); t2 = rng.uniform(-np.pi, np.pi, n)
    straight = np.arange(n) % 5 == 2; t1[straight] = 0; t2[straight] = 0; phi = rng.uniform(0, 2 * np.pi, n)
    U = U1 * (1 - np.cos(t1)) + U2 * (1 - np.cos(t2)); dirs = np.vstack([np.cos(phi), np.sin(phi)])
    Kunit = leaf.energy(t1, t2, dirs[0], dirs[1]) - U; sc = np.sqrt((E - U) / Kunit); P = dirs * sc
    s0 = np.vstack([t1, t2, P[0], P[1]]); tr = traj(s0, 9.0)
    D['crowd'] = dict(straight=straight.tolist(), E=[float(v) for v in leaf.energy(t1, t2, P[0], P[1])], traj=np.round(tr[:, :2, :], 4).transpose(2, 0, 1).tolist())
    # ---- strobe examples: a calm start inside the big island, a restless start in the sea (both on this sheet, theta1 = 0, omega1 < 0)
    def start(th2, p2): return np.array([0.0, th2, float(leaf.p1_on_section(E, th2, p2, -1.0)), p2])
    reg = start(0.0, -6.2); cha = start(1.6, 0.0)
    r_ts = leaf.run(np.array([reg[1], cha[1]]), np.array([reg[2], cha[2]]), np.array([reg[3], cha[3]]), 2 * leaf.H0, int(math.ceil(3000 * UNIT / (2 * leaf.H0))), 0.1)
    D['strobe'] = {}
    for name, s, tsx in (('calm', reg, r_ts[0]), ('restless', cha, r_ts[1])):
        dots = section(s, 400.0); tr = traj(s.reshape(4, 1), 12.0)
        D['strobe'][name] = dict(start=s.tolist(), E=float(energy(s)), tstar=float(tsx * 2 * leaf.H0) if tsx >= 0 else -1.0, dots=dots,
                                 frames=np.round(tr[:, :2, 0], 4).tolist())
    # ---- the mirror: forward 5 s and backward 5 s from the example kick; backward, flipped, must equal forward
    s0 = np.array([0, 0, k1[ex], k2[ex]], float).reshape(4, 1); fw = traj(s0, 5.0); bw = traj(s0, 5.0, h=-HS)
    D['mirror'] = dict(max_error_rad=float(np.abs(fw[:, :2, 0] + bw[:, :2, 0]).max()), max_error_p=float(np.abs(fw[:, 2:, 0] - bw[:, 2:, 0]).max()),
                       forward=np.round(fw[:, :2, 0], 4).tolist())
    D['scale'] = dict(anchors=S.ANCHORS, t_lo=S.T_LO, t_hi=S.T_HI)
    D['E'] = E
    json.dump(D, open(os.path.join(out, 'data.json'), 'w'))
    summary = {k: D[k] for k in ('E', 'line_vs_map', 'mirror')}
    summary['mirror'] = {k: v for k, v in D['mirror'].items() if k != 'forward'}
    summary['sheet'] = {k: v for k, v in D['sheet'].items()}
    summary['twelve'] = D['twelve']; summary['example'] = {k: v for k, v in D['example'].items() if k not in ('frames', 'twin', 'gap')}
    summary['strobe'] = {k: dict(start=v['start'], E=v['E'], tstar=v['tstar'], ndots=len(v['dots'])) for k, v in D['strobe'].items()}
    summary['crowd_E_range'] = [min(D['crowd']['E']), max(D['crowd']['E'])]
    print(json.dumps(summary, indent=1))

if __name__ == '__main__': main()
