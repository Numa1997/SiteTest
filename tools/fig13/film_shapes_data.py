# Fig. 13, film "One pendulum, many shapes" (tools/fig13/gift/fractal-shapes.html): its pictures and numbers, all from stored runs.
#   python3 tools/fig13/film_shapes_data.py <lam48 dir> <mu48 dir> <shape1 dir> <out dir>
# Reads the sweeps lam48 and mu48 (tools/fig13/kaggle_sweep.py, Kaggle, 5 December 2026) and the exact equal-rods shape
# (tools/fig13/sweep_shape1.py, CPU). Writes, into <out dir>:
#   <sweep>_kick_NN.webp   960 x 540, lossless, one start per pixel, painted on the fixed scale of watch_scale.py (watch 31.9 s)
#   <sweep>_angle_NN.webp  360 x 360, lossless: the 720 x 720 release map, 2 x 2 starts averaged per pixel in linear light
#   one_kick.webp, one_angle.webp   the same for mu = lam = 1
#   data.json   the 49 shapes of each sweep in order (the equal-rods shape inserted between frames 24 and 25), their parted shares,
#               the example kick and the example release with the exact starting values and stored parting steps, the colour table.
# Read-back: every written picture is opened again and compared with the colours it was painted from (proof in data.json).
import sys, os, json, math
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import watch_scale as WS
LAM, MU, ONE, OUT = sys.argv[1:5]; os.makedirs(OUT, exist_ok=True)
src = open(os.path.join(HERE, 'kaggle_sweep.py')).read().replace("\nmain()", "\n")
os.environ['FIG13_SMOKE'] = '1'; os.environ['NUMBA_ENABLE_CUDASIM'] = '1'; os.environ['FIG13_OUT'] = OUT
g = {'__name__': 'sweep'}; exec(compile(src, 'kaggle_sweep.py', 'exec'), g); g['RUN'].update(px_kick=[960, 540], px_angle=[720, 720])
M = {'lam': json.load(open(os.path.join(LAM, 'S_lam48.json'))), 'mu': json.load(open(os.path.join(MU, 'S_mu48.json'))), 'one': json.load(open(os.path.join(ONE, 'S_one.json')))}
DIR = {'lam': LAM, 'mu': MU, 'one': ONE}; watch_s = M['lam']['RUN']['watch_units'] * math.sqrt(1 / M['lam']['g']); h = M['lam']['RUN']['h0'] * M['lam']['RUN']['step_mult']
lin = lambda c: np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
srgb = lambda l: np.where(l <= 0.0031308, 12.92 * l, 1.055 * np.clip(l, 0, None) ** (1 / 2.4) - 0.055)
proof = []
def paint(t, kind, name):
    rgb = np.round(WS.colour(t, watch_s)).astype(np.uint8)
    if kind == 'angle':                                                     # 2 x 2 starts per pixel, mean in linear light
        l = lin(rgb / 255.0); l = (l[0::2, 0::2] + l[1::2, 0::2] + l[0::2, 1::2] + l[1::2, 1::2]) / 4; rgb = np.round(255 * srgb(l)).astype(np.uint8)
    Image.fromarray(rgb, 'RGB').save(os.path.join(OUT, name), lossless=True, quality=100, method=4)
    back = np.asarray(Image.open(os.path.join(OUT, name)).convert('RGBA'))
    proof.append(bool((back[..., 3] == 255).all() and (back[..., :3] == rgb).all()))
def frames(sw, kind): return sorted([f for f in M[sw]['frames'] if f['kind'] == kind], key=lambda r: r['k'])
one = {f['kind']: f for f in M['one']['frames']}; D = dict(watch_s=watch_s, h=h, nstep=int(math.ceil(M['lam']['RUN']['watch_units'] * math.sqrt(1 / M['lam']['g']) / h)), G=M['lam']['g'], shapes={})
T = {}                                                                      # t* arrays by (sweep, kind, list index)
for sw, key in (('lam', 'lam'), ('mu', 'mu')):
    rec = dict(param=[], kick=[], angle=[], parted_kick=[], parted_angle=[], label=[])
    fk, fa = frames(sw, 'kick'), frames(sw, 'angle'); order = list(range(24)) + ['one'] + list(range(24, 48))
    for n, k in enumerate(order):
        for kind, fl in (('kick', fk), ('angle', fa)):
            if k == 'one': t = np.load(os.path.join(ONE, one[kind]['file'])); name = f'one_{kind}.webp'; par = 1.0; p = one[kind]['parted']
            else: t = np.load(os.path.join(DIR[sw], fl[k]['file'])); name = f'{sw}_{kind}_{k:02d}.webp'; par = fl[k][key]; p = fl[k]['parted']
            if not os.path.exists(os.path.join(OUT, name)) or k != 'one' or sw == 'lam': paint(t, kind, name)
            rec[kind].append(name); rec['parted_' + kind].append(p); T[(sw, kind, n)] = t
        rec['param'].append(par); rec['label'].append('the 1 m, 1 kg machine' if k == 'one' else f'computed shape {k + 1} of 48')
    D['shapes'][sw] = rec
# The example kick: the pixel of the equal-rods kick map nearest to (62 %, 40 %) of the picture whose twins part between 4.5 and 6.5 s.
tk = T[('lam', 'kick', 24)]; Hk, Wk = tk.shape; jj, ii = np.nonzero((tk >= 4.5) & (tk <= 6.5)); d2 = (ii - 0.62 * Wk) ** 2 + (jj - 0.40 * Hk) ** 2; n = int(np.argmin(d2)); ei, ej = int(ii[n]), int(jj[n])
def kick_at(mu, lam, i, j):
    P = g['machine'](mu, lam); T1, T2, P1, P2, gm = g['grid']('kick', P); k = j * Wk + i; return dict(mu=mu, lam=lam, p1=float(P1[k]), p2=float(P2[k]), R=gm['R'])
ex = dict(i=ei, j=ej, shapes={})
for nm, sw, n, mu, lam in (('one', 'lam', 24, 1.0, 1.0), ('short', 'lam', 0, 1.0, D['shapes']['lam']['param'][0]), ('long', 'lam', 48, 1.0, D['shapes']['lam']['param'][48])):
    t = float(T[(sw, 'kick', n)][ej, ei]); ex['shapes'][nm] = dict(**kick_at(mu, lam, ei, ej), tstar_s=t, step=int(round(t / h)) if t >= 0 else -1, list_index=n)
D['example'] = ex
# The example release: the pixel of the equal-rods release map nearest to (78 %, 30 %) whose twins part between 3 and 5 s.
ta = T[('lam', 'angle', 24)]; Ha, Wa = ta.shape; jj, ii = np.nonzero((ta >= 3.0) & (ta <= 5.0)); d2 = (ii - 0.78 * Wa) ** 2 + (jj - 0.30 * Ha) ** 2; n = int(np.argmin(d2)); ri, rj = int(ii[n]), int(jj[n])
P = g['machine'](1.0, 1.0); T1, T2, P1, P2, gm = g['grid']('angle', P); k = rj * Wa + ri
D['release'] = dict(i=ri, j=rj, th1=float(T1[k]), th2=float(T2[k]), tstar_s=float(ta[rj, ri]), step=int(round(float(ta[rj, ri]) / h)))
D['lut'] = [[int(v) for v in c] for c in WS.LUT]; D['proof'] = dict(pictures=len(proof), all_identical=all(proof))
D['range'] = {sw: {kind: [float(min(D['shapes'][sw]['parted_' + kind])), float(max(D['shapes'][sw]['parted_' + kind]))] for kind in ('kick', 'angle')} for sw in ('lam', 'mu')}
json.dump(D, open(os.path.join(OUT, 'data.json'), 'w'), indent=1)
print('pictures', len(proof), 'all identical', all(proof)); print('example kick', ex); print('release', D['release']); print('ranges', D['range'])
print('parted: one', one['kick']['parted'], one['angle']['parted'], '| lam ends', D['shapes']['lam']['parted_kick'][0], D['shapes']['lam']['parted_kick'][48], '| mu ends', D['shapes']['mu']['parted_kick'][0], D['shapes']['mu']['parted_kick'][48])
