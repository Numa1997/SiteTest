# Fig. 13, big-space session (6 December 2026): is the border in zoom 3 fractal? Three tests on the stored verdict map (no new integration),
# each first run on synthetic maps with a known answer at the same size (skill fractal-measurement, rule 2: validate before measuring).
#   verdict v = "parted within the watch W". Zoom 3 followed every start not parted at 95.8 s to 958 s, so v(W) is exact for any W <= 958 s.
# Test 1 (Grebogi, McDonald, Ott, Yorke 1983): f(k) = share of starts whose verdict differs from the start k pixels away along a direction.
#   Smooth border: f ~ k (alpha = 1). Fractal border: f ~ k^alpha, alpha < 1, box dimension D = 2 - alpha. Done along and across the strands.
# Test 2: cut straight across the strands; on each cut the switch points form a set on a line; its box-counting dimension D_cut comes from
#   N(eps) ~ eps^-D_cut. A finite number of smooth stripes gives D_cut -> 0 at small eps; a Cantor-like stack gives 0 < D_cut < 1.
# Test 3: test 1 at watches 31.9, 95.8, 319 and 958 s: a border made by the watch would change with it.
#   python3 fractal_tests.py Z3DIR OUTDIR
import sys, os, json, math
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
Z, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
T = np.load(os.path.join(Z, 'tstar_s.npy')).astype(float); nE, nP = T.shape
KS = np.array([1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128])

def flip_fraction(v, di, dj):
    """share of pixel pairs (x, x + (di, dj)) with different verdict, over the overlap; di, dj >= 0 (shift_pairs mirrors the map otherwise)"""
    assert di >= 0 and dj >= 0, (di, dj)
    H, Wd = v.shape; a = v[:H - di, :Wd - dj]; b = v[di:, dj:]
    assert a.shape == b.shape
    return float((a != b).mean())

def shift_pairs(v, ang, k):
    """f along the direction ang (radians, in pixel space: x = column, y = row down), integer offsets"""
    di, dj = int(round(k * math.sin(ang))), int(round(k * math.cos(ang)))
    if di < 0: di, dj = -di, -dj                     # same pairs, read the other way
    if dj >= 0: return flip_fraction(v, di, dj)
    return flip_fraction(v[:, ::-1], di, -dj)

def alpha_fit(f, ks=KS):
    ok = f > 0
    if ok.sum() < 2: return float('nan'), []                 # no flips at all (a block that is all one verdict): no exponent
    x, y = np.log(ks[ok]), np.log(f[ok]); a, b = np.polyfit(x, y, 1)
    return float(a), (np.diff(y) / np.diff(x)).tolist()

def strand_angle(v):
    """direction of the strands: the angle along which the flip fraction at k = 8 is smallest"""
    angs = np.radians(np.arange(0, 180, 1.0)); f = np.array([shift_pairs(v, a, 8) for a in angs]); return float(angs[np.argmin(f)]), f

def cut_dimension(v, ang_across, n_cuts=64):
    """box-counting dimension of the switch points on straight cuts across the strands (pixel units), averaged over cuts"""
    H, Wd = v.shape; ca, sa = math.cos(ang_across), math.sin(ang_across); L = int(min(H, Wd) * 0.9); pts_all = []
    rng = np.random.default_rng(1); Ns = []
    eps = 2.0 ** np.arange(0, int(math.log2(L)) - 1)
    for _ in range(n_cuts):
        c0 = (rng.uniform(0.3, 0.7) * H, rng.uniform(0.3, 0.7) * Wd); s = np.arange(-L // 2, L // 2)
        r = np.clip(np.round(c0[0] + s * sa).astype(int), 0, H - 1); c = np.clip(np.round(c0[1] + s * ca).astype(int), 0, Wd - 1)
        line = v[r, c]; sw = np.flatnonzero(line[1:] != line[:-1]) + 0.5
        if sw.size < 2: continue
        Ns.append([np.unique(np.floor((sw - sw.min()) / e)).size for e in eps])
    if not Ns: return None
    N = np.mean(Ns, 0); x, y = np.log(1 / eps), np.log(N)
    loc = (np.diff(y) / np.diff(x)).tolist(); mid = slice(1, max(2, len(eps) - 2))
    D = float(np.polyfit(x[mid], y[mid], 1)[0]); return dict(D=D, eps=eps.tolist(), N=N.tolist(), local=loc, cuts=len(Ns))

def _u(H, Wd, ang):
    yy, xx = np.mgrid[0:H, 0:Wd]; u = (-xx * math.sin(ang) + yy * math.cos(ang)); return (u - u.min()) / (u.max() - u.min()), xx
def cantor_strips(H, Wd, ang, levels=5):
    """stripes along ang whose cross-section is the middle-thirds Cantor set, 5 levels so the finest gap (about 2 px) is resolved: D_cut = 0.631, alpha_across = 0.369"""
    u, _ = _u(H, Wd, ang); keep = np.ones(u.shape, bool); x = u.copy()
    for _ in range(levels):
        keep &= ~((x > 1 / 3) & (x < 2 / 3)); x = np.where(x <= 1 / 3, 3 * x, 3 * x - 2)
    return keep
def smooth_stripes(H, Wd, ang, n, seed=0):
    """n smooth wavy stripes of random widths: NOT fractal, alpha -> 1 and D_cut -> 0 once eps is below the narrowest stripe"""
    u, xx = _u(H, Wd, ang); rng = np.random.default_rng(seed); edges = np.sort(rng.uniform(0, 1, 2 * n)); w = u + 0.01 * np.sin(xx / 97.0)
    return (np.searchsorted(edges, w) % 2).astype(bool)
def with_noise(v, p, seed=0):
    """flip a share p of the pixels at random (a stand-in for verdicts that are noise at the pixel scale): alpha looks < 1 without any fractal"""
    rng = np.random.default_rng(seed); return v ^ (rng.random(v.shape) < p)
SYN = lambda H, Wd: {'smooth: 6 stripes': smooth_stripes(H, Wd, 0.35, 6), 'smooth: 60 random stripes': smooth_stripes(H, Wd, 0.35, 60),
                     'smooth 6 stripes + 0.5 % random pixels': with_noise(smooth_stripes(H, Wd, 0.35, 6), 0.005), 'Cantor strips (D_cut 0.631, alpha 0.369)': cantor_strips(H, Wd, 0.35)}

res = {}
# ---------- round 1: validate on known cases (same size as zoom 3)
for nm, v in SYN(nE, nP).items():
    ang, _ = strand_angle(v); fa = np.array([shift_pairs(v, ang, k) for k in KS]); fc = np.array([shift_pairs(v, ang + math.pi / 2, k) for k in KS])
    c = cut_dimension(v, ang + math.pi / 2); ac, lc = alpha_fit(fc)
    res[nm] = dict(strand_angle_deg=math.degrees(ang), alpha_along=alpha_fit(fa)[0], alpha_across=ac, local_across=lc, f_across=fc.tolist(), cut=c)
    print('SYN', nm, '| strands', round(math.degrees(ang)), 'deg | alpha across', round(ac, 3), 'local', [round(x, 2) for x in lc], '| D_cut', round(c['D'], 3) if c else None, 'local', [round(x, 2) for x in c['local']] if c else None)
# ---------- round 1: zoom 3, at four watches
W958 = 3000 * math.sqrt(1 / 9.8) * (1 + 1e-9)
watches = {'31.9 s': 100, '95.8 s': 300, '319 s': 1000, '958 s': 3000}
for wl, units in watches.items():
    W = units * math.sqrt(1 / 9.8) * (1 + 1e-9); v = (T >= 0) & (T <= W)
    ang, fang = strand_angle(v); fa = np.array([shift_pairs(v, ang, k) for k in KS]); fc = np.array([shift_pairs(v, ang + math.pi / 2, k) for k in KS])
    fp = np.array([shift_pairs(v, 0.0, k) for k in KS]); fe = np.array([shift_pairs(v, math.pi / 2, k) for k in KS])
    aa, la = alpha_fit(fa); ac, lc = alpha_fit(fc)
    res['zoom3 ' + wl] = dict(parted_share=float(v.mean()), strand_angle_deg=math.degrees(ang), alpha_along=aa, alpha_across=ac, local_along=la, local_across=lc,
                              alpha_phi=alpha_fit(fp)[0], alpha_E=alpha_fit(fe)[0], f_along=fa.tolist(), f_across=fc.tolist(), cut=cut_dimension(v, ang + math.pi / 2))
    subs = [v[i:i + nE // 2, j:j + nP // 2] for i in (0, nE // 2) for j in (0, nP // 2)]
    sa_ = [alpha_fit(np.array([shift_pairs(q, ang + math.pi / 2, k) for k in KS[:-2]]), KS[:-2])[0] for q in subs]; sd_ = [(cut_dimension(q, ang + math.pi / 2) or {'D': np.nan})['D'] for q in subs]
    res['zoom3 ' + wl].update(alpha_across_quarters=sa_, D_cut_quarters=sd_)
    print('   f across', [round(x, 4) for x in fc], '\n   local across', [round(x, 2) for x in lc], '\n   f along', [round(x, 4) for x in fa], '\n   quarters alpha', [round(x, 2) for x in sa_], 'D_cut', [round(x, 2) for x in sd_])
    r = res['zoom3 ' + wl]; print('zoom3', wl, 'parted', round(r['parted_share'], 3), 'strands at', round(r['strand_angle_deg'], 1), 'deg; alpha along', round(aa, 3), 'across', round(ac, 3),
                                  '| phi', round(r['alpha_phi'], 3), 'E', round(r['alpha_E'], 3), '| D_cut', round(r['cut']['D'], 3), 'local', [round(x, 2) for x in r['cut']['local']])
json.dump(res, open(os.path.join(OUT, 'fractal_tests.json'), 'w'), indent=1)
# ---------- pictures: f(k) along and across at each watch; cut dimension local slopes; three nested cross-sections at 958 s
fig, ax = plt.subplots(1, 3, figsize=(21, 6.5))
cols = {'31.9 s': '#6e000f', '95.8 s': '#bd211f', '319 s': '#f25a1f', '958 s': '#ff9d51'}
for wl in watches:
    r = res['zoom3 ' + wl]; ax[0].loglog(KS, r['f_across'], 'o-', color=cols[wl], label=f'across, watch {wl}: α = {r["alpha_across"]:.2f}'); ax[0].loglog(KS, r['f_along'], 's--', color=cols[wl], alpha=.6, label=f'along: α = {r["alpha_along"]:.2f}')
    c = r['cut']; ax[1].semilogx(np.sqrt(np.array(c['eps'][1:]) * np.array(c['eps'][:-1])), c['local'], 'o-', color=cols[wl], label=f'watch {wl}: D_cut = {c["D"]:.2f}')
for nm, ls in zip(SYN(4, 4).keys(), (':', '--', '-.', (0, (1, 3)))):
    c = res[nm]['cut']
    if c is None: continue
    ax[1].semilogx(np.sqrt(np.array(c['eps'][1:]) * np.array(c['eps'][:-1])), c['local'], linestyle=ls, color='k', label=f'{nm}: {c["D"]:.2f}')
ax[0].loglog(KS, 0.01 * KS, 'k:', label='smooth border: α = 1'); ax[0].set_xlabel('shift k (pixels)'); ax[0].set_ylabel('share of verdicts that flip, f(k)'); ax[0].legend(fontsize=8); ax[0].grid(alpha=.3, which='both')
ax[1].set_xlabel('box size ε on the cut (pixels)'); ax[1].set_ylabel('local slope of ln N against ln 1/ε'); ax[1].set_ylim(-0.1, 1.2); ax[1].legend(fontsize=8); ax[1].grid(alpha=.3, which='both')
v = (T >= 0) & (T <= W958); ang = math.radians(res['zoom3 958 s']['strand_angle_deg']) + math.pi / 2; ca, sa = math.cos(ang), math.sin(ang)
c0 = (nE * 0.55, nP * 0.55); L = int(min(nE, nP) * 0.9); s = np.arange(-L // 2, L // 2)
line = v[np.clip(np.round(c0[0] + s * sa).astype(int), 0, nE - 1), np.clip(np.round(c0[1] + s * ca).astype(int), 0, nP - 1)].astype(float)
for lev, (a0, a1) in enumerate(((0, L), (L // 2 - L // 8, L // 2 + L // 8), (L // 2 - L // 32, L // 2 + L // 32))):
    seg = line[a0:a1]; ax[2].imshow(seg[None, :], extent=[0, 1, 2 - lev + 0.1, 3 - lev - 0.1], aspect='auto', cmap='Oranges', vmin=0, vmax=1, interpolation='nearest')
    ax[2].text(1.01, 2.5 - lev, f'{a1 - a0} px', va='center', fontsize=10)
ax[2].set_xlim(0, 1.12); ax[2].set_ylim(0, 3); ax[2].set_yticks([0.5, 1.5, 2.5]); ax[2].set_yticklabels(['×16 deeper', '×4 deeper', 'whole cut']); ax[2].set_xlabel('position along the cut, each row stretched to full width')
ax[2].set_title('one cut across the strands at three scales (dark = parted within 958 s, pale = not)')
fig.suptitle('Zoom 3: is the island border fractal? Flip share along/across the strands, cut dimension, at four watches; synthetic checks in black', fontsize=14)
fig.tight_layout(rect=(0, 0, 1, 0.94)); fig.savefig(os.path.join(OUT, 'z3_fractal_tests.png'), dpi=85)
print('wrote', os.path.join(OUT, 'z3_fractal_tests.png'))
