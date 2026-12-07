# The two faces of one energy (5 December 2026). H = T + V. The kick plane (angles 0) carries only T, the kinetic energy K(p);
# the release plane (spins 0) carries only V(theta), the potential energy. Drawing each plane with height = its energy stacks all
# energies continuously: the kick map becomes a bowl, the angle map an egg-crate landscape. Both are painted by the same parting time t*
# (fixed scale, watched 95.8 s). The periodic families of the X (bigspace/xperiodic.py) are drawn on both: they are the seams.
#   python3 bowls3d.py [film]
import sys, os, json, math
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, '/home/user/SiteTest/tools/fig13'); import watch_scale as S
D = '/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad/'; OUT = D + 'bigspace/bowls'; os.makedirs(OUT, exist_ok=True)
U1, U2 = 14.7, 4.9; WS = 300 * S.UNIT; LV = [9.8, 29.4, 39.2]
X3 = lambda p1, p2: math.sqrt(3) / 4 * (p1 + p2); Y3 = lambda p1, p2: math.sqrt(3 / 7) / 4 * (11 * p2 - 5 * p1)
# ---- release plane: V over the angle torus, painted by the angle map
z = np.load(D + 'ratio/angle_map.npz'); ta = z['tstar_s']; th = z['theta']; k = 2
T1, T2 = np.meshgrid(th[::k], th[::-1][::k]); V = U1 * (1 - np.cos(T1)) + U2 * (1 - np.cos(T2)); colA = S.colour(ta[::k, ::k], WS) / 255
# ---- kick plane: K over spin/fold axes, painted by the kick map (eye window, every 16th kick)
eye = np.load(D + 'deep/eye_t_3000.npy'); s = 16; tk = eye[s // 2::s, s // 2::s]; Hh, Ww = tk.shape
p1 = -14.4 + (np.arange(Ww) * s + s / 2 + .5) / 3840 * 28.8; p2 = 8.1 - (np.arange(Hh) * s + s / 2 + .5) / 2160 * 16.2; P1, P2 = np.meshgrid(p1, p2)
KX = np.sqrt(3) / 4 * (P1 + P2); KY = np.sqrt(3 / 7) / 4 * (11 * P2 - 5 * P1); KE = KX ** 2 + KY ** 2; colK = S.colour(tk, WS) / 255
CAP = 60.0; colK = np.where((KE > CAP)[..., None], np.nan, colK); KE = np.where(KE > CAP, np.nan, KE)   # stack energies up to 60 J
fam = json.load(open(D + 'bigspace/X/xperiodic.json'))['families']; FC = ['#ff3030', '#20e0ff']
def paint(ax, which):
    if which in ('V', 'both'):
        off = 0 if which == 'V' else 0
        ax.plot_surface(T1 + (0 if which == 'V' else -5.2), T2, V, facecolors=colA, rstride=1, cstride=1, linewidth=0, antialiased=False, shade=False)
        for lv, c in zip(LV, ['w', '#ffd0d0', '#ff8080']):
            cs = plt.figure().add_subplot().contour(T1, T2, V, levels=[lv]); plt.close()
            for seg in cs.allsegs[0]:
                ax.plot(seg[:, 0] + (0 if which == 'V' else -5.2), seg[:, 1], lv + 0.3, color=c, lw=1.5)
        for f, c in zip(fam, FC):
            a = np.array([[q['th1'], q['th2'], q['E']] for q in f])
            for sg in (1, -1): ax.plot(sg * a[:, 0] + (0 if which == 'V' else -5.2), sg * a[:, 1], a[:, 2] + 0.4, color=c, lw=3)
    if which in ('K', 'both'):
        sc = 1.0 if which == 'K' else 0.55; dx = 0 if which == 'K' else 5.2
        ax.plot_surface(KX * sc + dx, KY * sc, KE, facecolors=colK, rstride=1, cstride=1, linewidth=0, antialiased=False, shade=False)
        ph = np.linspace(0, 2 * np.pi, 361)
        for lv, c in zip(LV, ['w', '#ffd0d0', '#ff8080']):
            r = math.sqrt(lv); ax.plot(r * np.cos(ph) * sc + dx, r * np.sin(ph) * sc, lv + 0.3, color=c, lw=1.5)
        for f, c in zip(fam, FC):
            kq = np.array([[X3(*q['kick']), Y3(*q['kick']), q['E']] for q in f])
            for sg in (1, -1): ax.plot(sg * kq[:, 0] * sc + dx, sg * kq[:, 1] * sc, kq[:, 2] + 0.4, color=c, lw=3)
def style(ax, which, title):
    ax.set_facecolor('#0b0b12'); ax.set_zlabel('energy (J)', color='w', fontsize=12); ax.tick_params(colors='w')
    for a_ in (ax.xaxis, ax.yaxis, ax.zaxis): a_.pane.set_facecolor('#14141e'); a_.pane.set_edgecolor('#444')
    if which == 'V': ax.set_xlabel('θ₁ upper rod (rad)', color='w', fontsize=12); ax.set_ylabel('θ₂ lower rod (rad)', color='w', fontsize=12)
    elif which == 'K': ax.set_xlabel('spin X (√J)', color='w', fontsize=12); ax.set_ylabel('fold Y (√J)', color='w', fontsize=12)
    else: ax.set_xlabel('left: angles θ₁ (rad)  |  right: spin X (√J, ×0.55)', color='w', fontsize=11); ax.set_ylabel('θ₂ (rad)  |  fold Y (√J, ×0.55)', color='w', fontsize=11)
    ax.set_title(title, color='w', fontsize=14)
def figure(which, title, az, el, path, zmax=None):
    fig = plt.figure(figsize=(16, 12), facecolor='#0b0b12'); ax = fig.add_subplot(projection='3d'); paint(ax, which); style(ax, which, title); ax.view_init(el, az)
    if zmax: ax.set_zlim(0, zmax)
    fig.text(0.02, 0.02, 'colour: parting time t* of the start (twin 0.0001 rad, gap 0.1, watched 95.8 s; black = not parted) — red/cyan lines: in-phase / anti-phase periodic motions — white/pink/red rings: 9.8, 29.4, 39.2 J',
             color='w', fontsize=11); fig.savefig(path, dpi=70, facecolor='#0b0b12'); plt.close(fig)
figure('V', 'Releases from rest, stacked by energy: the potential landscape V(θ₁, θ₂) painted by t*', -60, 35, os.path.join(OUT, 'release_landscape.png'))
figure('K', 'Kicks, stacked by energy: the kinetic bowl K = X² + Y² painted by t* (up to 60 J)', -60, 30, os.path.join(OUT, 'kick_bowl.png'))
figure('both', 'The two faces of one energy: releases (left, V) and kicks (right, K), same heights, same seams', -70, 25, os.path.join(OUT, 'both_faces.png'), zmax=60)
# ---- stacking as a curve: share parted on each energy level, kicks against releases
eyeall = eye; H0, W0 = eyeall.shape
q1 = -14.4 + (np.arange(W0) + .5) / W0 * 28.8; q2 = 8.1 - (np.arange(H0) + .5) / H0 * 16.2
Kfull = (6 / 7) * q1[None, :] ** 2 - (18 / 7) * q1[None, :] * q2[:, None] + (24 / 7) * q2[:, None] ** 2
parted_k = (eyeall >= 0) & (eyeall <= WS); Va = U1 * (1 - np.cos(np.meshgrid(th, th[::-1])[0])) + U2 * (1 - np.cos(np.meshgrid(th, th[::-1])[1])); parted_a = (ta >= 0) & (ta <= WS)
bins = np.arange(0, 61, 1.0); mk = []; ma = []
# a kick's energy ellipse is only whole inside the eye window up to the largest K on the window's inscribed boundary
kwhole = min(((6/7)*14.4**2 - (18/7)*14.4*y + (24/7)*y**2) for y in np.linspace(-8.1, 8.1, 2001)); kwhole = min(kwhole, min((6/7)*x**2 - (18/7)*x*8.1 + (24/7)*8.1**2 for x in np.linspace(-14.4, 14.4, 2001)))
for lo in bins[:-1]:
    m = (Kfull >= lo) & (Kfull < lo + 1); mk.append(parted_k[m].mean() if m.any() and lo + 1 <= kwhole else np.nan)
    m = (Va >= lo) & (Va < lo + 1); ma.append(parted_a[m].mean() if m.any() else np.nan)
fig, ax = plt.subplots(figsize=(16, 7)); c = bins[:-1] + .5
ax.plot(c, mk, 'o-', color='#1f77b4', label='kicks (angles 0): share of the ellipse K = E that parts'); ax.plot(c, ma, 's-', color='#d62728', label='releases (spins 0): share of the contour V = E that parts')
for lv in LV: ax.axvline(lv, color='k', ls='--', lw=.8); ax.text(lv + .3, 1.02, f'{lv} J', fontsize=11)
ax.set_xlabel('energy E (J), 1 J bins', fontsize=13); ax.set_ylabel('share parted within 95.8 s', fontsize=13); ax.set_ylim(0, 1.08); ax.grid(alpha=.3); ax.legend(fontsize=12)
ax.set_title(f'Stacking energies as one curve per face (kick ellipses whole inside the stored window only up to {kwhole:.1f} J)', fontsize=13)
fig.tight_layout(); fig.savefig(os.path.join(OUT, 'share_vs_energy.png'), dpi=80); plt.close(fig)
json.dump(dict(kick_window_whole_up_to_J=kwhole, share_kicks=dict(zip([f'{x:.1f}' for x in c], [None if np.isnan(v) else float(v) for v in mk])),
               share_releases=dict(zip([f'{x:.1f}' for x in c], [None if np.isnan(v) else float(v) for v in ma]))), open(os.path.join(OUT, 'share_vs_energy.json'), 'w'), indent=1)
print('kick window whole up to', round(kwhole, 2), 'J')
if len(sys.argv) > 1:
    N = 150
    for i in range(N):
        fig = plt.figure(figsize=(12, 9), facecolor='#0b0b12'); ax = fig.add_subplot(projection='3d'); paint(ax, 'both'); style(ax, 'both', 'The two faces of one energy: releases (left) and kicks (right)')
        ax.set_zlim(0, 60); ax.view_init(22 + 8 * math.sin(2 * math.pi * i / N), -70 + 360 * i / N); fig.savefig(os.path.join(OUT, f'f{i:03d}.png'), dpi=80, facecolor='#0b0b12'); plt.close(fig)

# ---- the same two faces seen from straight above, where every ring and seam is visible
fig, ax = plt.subplots(1, 2, figsize=(24, 11), facecolor='#0b0b12')
for a_ in ax: a_.set_facecolor('#0b0b12'); a_.tick_params(colors='w')
ax[0].imshow(S.colour(ta, WS).astype(np.uint8), extent=[-np.pi, np.pi, -np.pi, np.pi])
Tf1, Tf2 = np.meshgrid(th, th[::-1]); Vf = U1 * (1 - np.cos(Tf1)) + U2 * (1 - np.cos(Tf2))
cs = ax[0].contour(Tf1, Tf2, Vf, levels=LV, colors=['w', '#ffd0d0', '#ff8080'], linewidths=1.5); ax[0].clabel(cs, fmt='%.1f J', colors='w', fontsize=12)
for f, c in zip(fam, FC):
    a = np.array([[q['th1'], q['th2']] for q in f])
    for sg in (1, -1): ax[0].plot(sg * a[:, 0], sg * a[:, 1], color=c, lw=3)
ax[0].set_xlim(-np.pi, np.pi); ax[0].set_ylim(-np.pi, np.pi)
ax[0].set_title('Release face, from above: V(θ₁, θ₂) = energy, painted by t*', color='w', fontsize=15); ax[0].set_xlabel('θ₁ upper rod (rad)', color='w', fontsize=13); ax[0].set_ylabel('θ₂ lower rod (rad)', color='w', fontsize=13)
# kick face on spin/fold axes: resample the eye onto an X, Y grid (nearest kick)
R = 8.0; n = 900; xs = np.linspace(-R * 16 / 9, R * 16 / 9, int(n * 16 / 9)); ys = np.linspace(R, -R, n); GX, GY = np.meshgrid(xs, ys)
# inverse of X = (sqrt3/4)(p1+p2), Y = (sqrt(3/7)/4)(11 p2 - 5 p1):  p1 = (11X - sqrt7 Y)/(4 sqrt3), p2 = (5X + sqrt7 Y)/(4 sqrt3)
GP1 = (11 * GX - np.sqrt(7) * GY) / (4 * np.sqrt(3)); GP2 = (5 * GX + np.sqrt(7) * GY) / (4 * np.sqrt(3))
ii = np.floor((GP1 + 14.4) / 28.8 * 3840).astype(int); jj = np.floor((8.1 - GP2) / 16.2 * 2160).astype(int); ok = (ii >= 0) & (ii < 3840) & (jj >= 0) & (jj < 2160)
img = np.full(GX.shape + (3,), 40, np.uint8); img[ok] = S.colour(eye[jj[ok], ii[ok]], WS).astype(np.uint8)
ax[1].imshow(img, extent=[xs[0], xs[-1], ys[-1], ys[0]]); ph = np.linspace(0, 2 * np.pi, 361)
for lv, c in zip(LV, ['w', '#ffd0d0', '#ff8080']):
    r = math.sqrt(lv); ax[1].plot(r * np.cos(ph), r * np.sin(ph), color=c, lw=1.5); ax[1].text(r * 0.72, r * 0.72, f'{lv} J', color=c, fontsize=12)
for f, c in zip(fam, FC):
    kq = np.array([[X3(*q['kick']), Y3(*q['kick'])] for q in f])
    for sg in (1, -1): ax[1].plot(sg * kq[:, 0], sg * kq[:, 1], color=c, lw=3)
ax[1].set_xlim(xs[0], xs[-1]); ax[1].set_ylim(-R, R); ax[1].set_aspect('equal')
ax[1].set_title('Kick face, from above: K = X² + Y² = energy (rings), painted by t* (grey: outside the stored window)', color='w', fontsize=15)
ax[1].set_xlabel('spin X = (√3/4)(p₁ + p₂)  (√J)', color='w', fontsize=13); ax[1].set_ylabel('fold Y = (√(3/7)/4)(11p₂ − 5p₁)  (√J)', color='w', fontsize=13)
fig.text(0.02, 0.02, 'Red: in-phase periodic motions; cyan: anti-phase periodic motions (the X). The same motion appears once on each face: at its release (left) and at the moment it hangs straight (right).',
         color='w', fontsize=13)
fig.tight_layout(rect=(0, 0.04, 1, 1)); fig.savefig(os.path.join(OUT, 'both_faces_from_above.png'), dpi=75, facecolor='#0b0b12'); plt.close(fig)
