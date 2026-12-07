# Fig. 13 big space (6 Dec 2026): the box dimension of the border on a straight cut, measured the right way: how the NUMBER OF SWITCHES on a
# fixed stretch grows as the grid gets finer. Every start is computed independently, so keeping every m-th start of z4 IS the same run on an
# m-times coarser grid (point sampling, no averaging). N(delta) ~ delta^-D_cut.  The earlier estimator (boxes of size eps around the switches
# found on ONE grid) is biased low near the grid: stripes thinner than the grid are sampled at random and look like scattered points (D = 0).
# Validated first on a 1-D Cantor set (D = 0.631) and on smooth stripes (D = 0), sampled the same way.
#   python3 cut_resolution.py Z3DIR Z4DIR OUT.json OUT.png
import sys, json, math, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
z3, z4, outj, outp = sys.argv[1:5]; W = 3000 * math.sqrt(1 / 9.8) * (1 + 1e-9)
def verdict(d): T = np.load(d + '/tstar_s.npy').astype(float); return (T >= 0) & (T <= W)
v4 = verdict(z4); b3 = verdict(z3)[715:825, 1170:1350]                 # z3's grid inside the z4 block: z4[10 i, 10 j] = z3 block[i, j]
M = [1, 2, 3, 4, 5, 6, 8, 10, 20, 30, 40]                              # grid step in z4 pixels (0.001 J, 0.0005 deg)
def switches(v, m, axis, offsets=True):
    """mean number of switches per cut across the WHOLE block, grid step m z4 pixels, averaged over the m possible offsets"""
    out = []
    for o in (range(m) if offsets else [0]):
        s = v[o::m, :] if axis == 0 else v[:, o::m]
        d = (s[1:, :] != s[:-1, :]) if axis == 0 else (s[:, 1:] != s[:, :-1])
        out.append(d.sum(axis) .mean())
    return float(np.mean(out))
res = {}
for ax, nm in ((0, 'E'), (1, 'phi')):
    n4 = np.array([switches(v4, m, ax) for m in M])
    n3 = [switches(b3, m, ax) for m in (1, 2, 3, 4)]                    # z3 itself at steps 10, 20, 30, 40 z4 pixels
    D = -np.polyfit(np.log(M), np.log(n4), 1)[0]
    loc = (-np.diff(np.log(n4)) / np.diff(np.log(M))).tolist()
    res[nm] = dict(step_z4_px=M, switches_per_cut_z4=n4.tolist(), z3_steps_z4_px=[10, 20, 30, 40], switches_per_cut_z3=n3, D_cut_fit=float(D), local=loc)
    print(nm, 'switches per cut:', np.round(n4, 1).tolist(), '| z3 at 10,20,30,40:', np.round(n3, 1).tolist(), '| D_cut', round(D, 3), 'local', np.round(loc, 2).tolist())
# controls, sampled exactly the same way (1-D, 1100 points, same steps)
def cantor(x, lev=14):
    """1-D Cantor verdict: a point in a gap removed at level n gets colour n mod 2 (points never removed: colour 0). The switch points are the
    gap ends; the number of gaps longer than the grid step d grows as d^-0.631, so D_cut = ln2/ln3 = 0.631."""
    col = np.zeros(x.shape, bool); done = np.zeros(x.shape, bool); y = x.copy()
    for n in range(lev):
        gap = (~done) & (y > 1/3) & (y < 2/3); col[gap] = n % 2 == 1; done |= gap; y = np.where(y <= 1/3, 3 * y, 3 * y - 2)
    return col
rng = np.random.default_rng(3); ctl = {}
for nm, gen in (('Cantor (0.631)', lambda x: cantor(x)), ('smooth 30 stripes (0)', lambda x, e=np.sort(rng.uniform(0, 1, 60)): (np.searchsorted(e, x) % 2).astype(bool))):
    ns = []
    for m in M:
        tot = []
        for o in range(m):
            x = (np.arange(1100)[o::m] + 0.5) / 1100 * 0.999 + 3e-4 * rng.random()   # a hair off the exact triadic points
            s = gen(x); tot.append((s[1:] != s[:-1]).sum())
        ns.append(np.mean(tot))
    ns = np.array(ns); loc = (-np.diff(np.log(ns)) / np.diff(np.log(M))).tolist()
    ctl[nm] = dict(switches=ns.tolist(), D_fit=float(-np.polyfit(np.log(M), np.log(ns), 1)[0]), local=loc)
    print('control', nm, np.round(ns, 1).tolist(), 'D', round(ctl[nm]['D_fit'], 3), 'local', np.round(loc, 2).tolist())
res['controls'] = ctl
json.dump(res, open(outj, 'w'), indent=1)
fig, ax = plt.subplots(figsize=(8, 6))
for nm, c in (('E', '#bd211f'), ('phi', '#f25a1f')):
    r = res[nm]; ax.loglog(np.array(M) / 10, r['switches_per_cut_z4'], 'o-', color=c, label=f'z4, cuts along {nm}: D_cut = {r["D_cut_fit"]:.2f}')
    ax.loglog(np.array(r['z3_steps_z4_px']) / 10, r['switches_per_cut_z3'], 's', ms=9, mfc='none', color=c, label=f'z3 itself, along {nm}')
for nm, ls in zip(ctl, ('--', ':')): ax.loglog(np.array(M) / 10, ctl[nm]['switches'], 'k' + ls, label=f'control {nm}: {ctl[nm]["D_fit"]:.2f}')
ax.set_xlabel('grid step (zoom 3 pixels)'); ax.set_ylabel('switches on one cut across the block'); ax.grid(alpha=.3, which='both'); ax.legend(fontsize=9)
ax.set_title('Finer grid, more switches: N ~ step^(-D_cut)'); fig.tight_layout(); fig.savefig(outp, dpi=90)
