# Fig. 13, big-space plots session (5 December 2026): pictures of the energy stack of kicks ("the Christmas trees"), painted only from the
# arrays that rings_cpu.py stored. Nothing is recomputed for display.
#   python3 paint_rings.py RUNDIR OUTDIR
# Geometry. A kick on ring E at spin/fold angle phi sits at X = sqrt(E) cos(phi), Y = sqrt(E) sin(phi) (units sqrt(J)); its height is its
# energy E (J). All rings together form the bowl K = X^2 + Y^2 = E. "Flipped" = energy downward: 0 J on top (the tree's head), the
# highest energy at the bottom (where a base would be).
# Colour: tools/fig13/watch_scale.py, the fixed Fig. 13 scale (red since 5 December 2026: dark red 0.3 s, red 3 s, bright red 20 s, salmon 96 s,
# green 300 s, yellow 958 s); black = not parted within the watch of that start.
import sys, os, json, math
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tools', 'fig13')); import watch_scale as S
RUN, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
E = np.load(os.path.join(RUN, 'E.npy')); phi = np.load(os.path.join(RUN, 'phi.npy')); A = json.load(open(os.path.join(RUN, 'A.json')))
STEP = A['step_s']
if os.path.exists(os.path.join(RUN, 'tstar_s.npy')):
    T = np.load(os.path.join(RUN, 'tstar_s.npy')).astype(float); WATCH = np.load(os.path.join(RUN, 'watch_s.npy')).astype(float)
    WS = float(WATCH.max()); WLAB = ('watched to 958 s (3000 units) by the tail method: every start to 95.8 s, then every start still together '
                                    'with a parted start within 8 grid points on to 958 s')
else:
    TS = np.load(os.path.join(RUN, 'A_tsteps.npy')); T = np.where(TS[..., 1] >= 0, TS[..., 1] * STEP, -1.0); WATCH = np.full(T.shape, A['watch_s'])
    WS = A['watch_s']; WLAB = 'watched to 95.8 s (300 units) only: no green or yellow possible yet'
nE, nphi = T.shape; REF = [4.24, 8.23, 9.8, 22.4, 29.4, 35.9, 38.8, 39.2]
RGB = S.colour(T, WS) / 255.0                                      # (nE, nphi, 3), the colour of every start
SUB = (f'Kicks on {nE} energy rings, {E[0]:.0f}…{E[-1]:.0f} J every {E[1] - E[0]:g} J, {nphi} spin/fold angles each. Twin θ₁ + 1e-4 rad, gap 0.1, '
       f'RK4 step {STEP * 1e3:.4f} ms, float64.\nColour: parting time t* on the fixed Fig. 13 scale; {WLAB}; black = not parted within the watch.')
BG = '#0b0b12'
def colourbar(fig, rect):
    ax = fig.add_axes(rect); tt = np.geomspace(S.T_LO, S.T_HI, 512); ax.imshow(S.colour(tt, S.T_HI)[None].astype(np.uint8), aspect='auto',
                                                                              extent=[math.log10(S.T_LO), math.log10(S.T_HI), 0, 1])
    ax.set_yticks([]); tv = [0.3, 1, 3, 10, 30, 96, 300, 958]; ax.set_xticks([math.log10(x) for x in tv]); ax.set_xticklabels([f'{x:g}' for x in tv], color='w', fontsize=11)
    ax.set_xlabel('t* (s)   [black: not parted]', color='w', fontsize=11); ax.tick_params(colors='w')
    if WS < 900: ax.axvspan(math.log10(WS), math.log10(S.T_HI), color='k', alpha=0.65); ax.text(math.log10(WS) + 0.05, 0.3, 'beyond this watch', color='w', fontsize=10)

# ---------- 1. the unrolled stack: angle phi across, energy down (flipped) or up; one row per ring, one column per angle
def unrolled(flip, path):
    fig = plt.figure(figsize=(20, 13), dpi=100, facecolor=BG); ax = fig.add_axes([0.06, 0.13, 0.84, 0.76]); ax.set_facecolor(BG)
    img = RGB if flip else RGB[::-1]; ext = [0, 360, E[-1] + 0.25, -0.25] if flip else [0, 360, -0.25, E[-1] + 0.25]
    ax.imshow(img, aspect='auto', extent=ext, interpolation='nearest')
    for k_, r in enumerate(REF):
        ax.axhline(r, color='w', lw=0.6, ls=':', alpha=0.8); ax.text(361 + 14 * (k_ % 2), r, f' {r}', color='w', fontsize=9, va='center')
    ax.set_xlabel('spin/fold angle φ (degrees): φ = 0 pure spin X > 0, φ = 90 pure fold Y > 0', color='w', fontsize=13)
    ax.set_ylabel('kick energy E (J)' + ('  — downward' if flip else ''), color='w', fontsize=13); ax.tick_params(colors='w', labelsize=11)
    ax.set_xticks(range(0, 361, 45)); ax.set_title(loc='right', label=('Flipped: ' if flip else 'Upright: ') + 'the kick bowl unrolled, every energy ring a row', color='w', fontsize=16)
    fig.text(0.06, 0.015, SUB, color='w', fontsize=10.5); colourbar(fig, [0.06, 0.935, 0.4, 0.022])
    fig.savefig(path, dpi=100, facecolor=BG);
    return fig, ax
# ---------- 2. 3-D: the bowl K = X^2 + Y^2 = E as a surface, energy up or down
def surface3d(flip, path, el, az, title):
    k = max(1, nphi // 256); kk = max(1, nE // 201)
    Pp = np.concatenate([phi[::k], [2 * np.pi]]); Ee = E[::kk]; RG = RGB[::kk, ::k]; RG = np.concatenate([RG, RG[:, :1]], 1)
    PP, EE = np.meshgrid(Pp, Ee); X = np.sqrt(EE) * np.cos(PP); Y = np.sqrt(EE) * np.sin(PP); Z = -EE if flip else EE
    fig = plt.figure(figsize=(16, 14), facecolor=BG); ax = fig.add_subplot(projection='3d'); ax.set_facecolor(BG)
    ax.plot_surface(X, Y, Z, facecolors=RG[:-1, :-1] if False else RG, rstride=1, cstride=1, linewidth=0, antialiased=False, shade=False)
    ph = np.linspace(0, 2 * np.pi, 361)
    for r in REF: ax.plot(math.sqrt(r) * np.cos(ph), math.sqrt(r) * np.sin(ph), (-r if flip else r), color='w', lw=0.7, alpha=0.7)
    for a_ in (ax.xaxis, ax.yaxis, ax.zaxis): a_.pane.set_facecolor('#14141e'); a_.pane.set_edgecolor('#444')
    ax.tick_params(colors='w'); ax.set_xlabel('spin X (√J)', color='w', fontsize=12); ax.set_ylabel('fold Y (√J)', color='w', fontsize=12)
    ax.set_zlabel('energy E (J)' + (', downward' if flip else ''), color='w', fontsize=12)
    if flip:
        zt = -np.arange(0, E[-1] + 1, 25); ax.set_zticks(zt); ax.set_zticklabels([f'{-z:g}' for z in zt]); ax.set_zlim(-E[-1], 0)
    ax.view_init(el, az); ax.set_title(title, color='w', fontsize=15)
    fig.text(0.03, 0.02, SUB + '\nWhite rings: ' + ', '.join(f'{r}' for r in REF) + ' J.', color='w', fontsize=10)
    fig.savefig(path, dpi=80, facecolor=BG); plt.close(fig)
# ---------- 3. from above: the disc of all kicks, radius sqrt(E)
def above(path):
    n = 1400; R = math.sqrt(E[-1]); xs = np.linspace(-R, R, n); GX, GY = np.meshgrid(xs, xs[::-1]); EE = GX ** 2 + GY ** 2; PH = np.mod(np.arctan2(GY, GX), 2 * np.pi)
    dE = E[1] - E[0]; ii = np.rint(EE / dE).astype(int); jj = np.rint(PH / (2 * np.pi / nphi)).astype(int) % nphi; ok = ii < nE
    img = np.zeros((n, n, 3)); img[ok] = RGB[ii[ok], jj[ok]]; img[~ok] = 0.16
    fig = plt.figure(figsize=(15, 16), facecolor=BG); ax = fig.add_axes([0.07, 0.12, 0.86, 0.8]); ax.imshow(img, extent=[-R, R, -R, R], interpolation='nearest')
    ph = np.linspace(0, 2 * np.pi, 361)
    for r in REF + [60, 100, 150, 200]: ax.plot(math.sqrt(r) * np.cos(ph), math.sqrt(r) * np.sin(ph), color='w', lw=0.5, alpha=0.6); ax.text(math.sqrt(r) * .71, math.sqrt(r) * .71, f'{r}', color='w', fontsize=8)
    ax.set_xlabel('spin X = (√3/4)(p₁ + p₂)  (√J)', color='w', fontsize=13); ax.set_ylabel('fold Y = (√(3/7)/4)(11p₂ − 5p₁)  (√J)', color='w', fontsize=13); ax.tick_params(colors='w')
    ax.set_title('The kick bowl seen from above: ring radius √E, every kick 0…%g J (nearest stored start)' % E[-1], color='w', fontsize=15)
    fig.text(0.04, 0.015, SUB, color='w', fontsize=9.5); colourbar(fig, [0.25, 0.94, 0.5, 0.02]); fig.savefig(path, dpi=90, facecolor=BG); plt.close(fig)
# ---------- 4. share parted against energy
def shares(path):
    p96 = ((T >= 0) & (T <= 300 * S.UNIT * (1 + 1e-9))).mean(1); pall = ((T >= 0) & (T <= WS * (1 + 1e-9))).mean(1)
    med = np.array([np.median(r[r >= 0]) if (r >= 0).any() else np.nan for r in T])
    fig, ax = plt.subplots(2, 1, figsize=(18, 12), sharex=True); c = E
    ax[0].plot(c, p96, '-', color='#2a6fbb', lw=1.6, label='parted within 95.8 s (300 units)')
    if WS > 900: ax[0].plot(c, pall, '-', color='#c9a400', lw=1.6, label='parted within 958 s (3000 units, tail method)')
    for r in REF: ax[0].axvline(r, color='k', lw=0.6, ls=':'); ax[1].axvline(r, color='k', lw=0.6, ls=':')
    ax[0].set_ylabel('share of the ring that parts', fontsize=13); ax[0].set_ylim(0, 1.02); ax[0].grid(alpha=0.3); ax[0].legend(fontsize=12)
    ax[0].set_title('What happens as the kick energy keeps rising: the share of each energy ring that parts', fontsize=15)
    ax[1].semilogy(c, med, '-', color='#444', lw=1.4); ax[1].set_ylabel('median t* of the parted starts (s)', fontsize=13); ax[1].grid(alpha=0.3, which='both')
    ax[1].set_xlabel('kick energy E (J); dotted: ' + ', '.join(f'{r}' for r in REF) + ' J', fontsize=13)
    fig.text(0.01, 0.005, SUB.replace('\n', ' '), fontsize=8.5); fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(path, dpi=80); plt.close(fig)
    return dict(E_J=E.tolist(), parted_by_95_8s=p96.tolist(), parted_by_watch=pall.tolist(), median_tstar_s=[None if np.isnan(x) else float(x) for x in med])

if __name__ == '__main__':
    f, ax = unrolled(True, os.path.join(OUT, 'stack_unrolled_flipped.png'))
    # read-back proof on the flipped unrolled picture: three starts; stored t*, colour recomputed from it, the pixel read back (alpha first)
    from PIL import Image
    im = np.asarray(Image.open(os.path.join(OUT, 'stack_unrolled_flipped.png')).convert('RGBA')); H = im.shape[0]; proof = []
    rng = np.random.default_rng(5); par = np.argwhere(T >= 0); nop = np.argwhere(T < 0)
    picks = [tuple(int(v) for v in par[k]) for k in rng.integers(0, len(par), 4)] + [tuple(int(v) for v in nop[rng.integers(0, len(nop))])]
    late = np.argwhere(T > 300 * S.UNIT); picks += [tuple(int(v) for v in late[len(late) // 2])] if len(late) else []   # one start of the green/yellow tail
    for i, j in picks:
        x, y = ax.transData.transform(((j + 0.5) * 360 / nphi, E[i])); px, py = int(round(x)), int(round(H - y)); pix = im[py, px]
        want = (S.colour(np.array([T[i, j]]), WS)[0]).round().astype(int)
        proof.append(dict(ring=i, angle=j, E_J=float(E[i]), phi_deg=float(np.degrees(phi[j])), stored_tstar_s=float(T[i, j]), watch_s=float(WATCH[i, j]),
                          colour_from_stored=want.tolist(), pixel=[int(v) for v in pix], alpha_ok=bool(pix[3] == 255), max_channel_diff=int(np.abs(pix[:3].astype(int) - want).max())))
    plt.close(f); unrolled(False, os.path.join(OUT, 'stack_unrolled_upright.png')); plt.close('all')
    surface3d(True, os.path.join(OUT, 'tree_3d_flipped.png'), 12, -60, 'Flipped: the kick bowl with energy downward — the tree, head (0 J) on top')
    surface3d(True, os.path.join(OUT, 'tree_3d_flipped_below.png'), -35, -60, 'Flipped, seen from below: the high-energy end (is there a base?)')
    surface3d(False, os.path.join(OUT, 'tree_3d_upright.png'), 25, -60, 'Upright: the kick bowl K = X² + Y² = E, energy up')
    above(os.path.join(OUT, 'bowl_from_above.png')); sh = shares(os.path.join(OUT, 'share_vs_energy_200J.png'))
    json.dump(dict(watch=WLAB, watch_s=WS, readback=proof, share=sh), open(os.path.join(OUT, 'paint.json'), 'w'), indent=1)
    print(json.dumps(proof, indent=1))
