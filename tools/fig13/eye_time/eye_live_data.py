# Fig. 13, film "The eye, in time", version 3: its data from the endless eye watch (thread "Watch the eye live beyond 2000 s",
# tools/fig13/eye_live/engine.py, R2 data/fig13/fractal-time/eye-live/v1/). Nothing is integrated here; every number is read from the
# watch's own files.
#   python3 tools/fig13/eye_time/eye_live_data.py SETUP.npz CKPT.npz fig13-scale-v2.json OUT_DIR [SHEAR_BLUE]
#   SHEAR_BLUE 1: shear partings painted blue-grey in the rgb files and sheared13.png; 0 (default): every parting by its time alone.
#   Any grid size N (512 now, 1024 when the merged run lands): everything is read from setup.npz.
# In:  setup.npz  the watch's definition: sel (kick -> pixel of the N x N straightened grid), X, Y, p1, p2, N, Kmax, h
#      k<step>.npz a checkpoint (2000 s = step 4 800 000, 3900 s = step 9 360 000 at h = 0.4167 ms): TS parting step (-1 = still together), cls (0 together,
#                  1 chaos, 2 shear, 3 between, 4 parted, growth law not measurable), k
#      fig13-scale-v2.json  the frozen colour scale (R2 data/fig13/scale-tests/2026-12-08/)
# Out (the same files the film page reads in versions 1 and 2, plus the classes):
#   wide_t.bin  N x N float32, t* = TS h in s; -1 = not parted by the checkpoint; NaN = no kick (outside the 600 J disc)
#   wide_cls.bin N x N uint8, the class above (0 also for "no kick")
#   inner_t.bin / inner_cls.bin  the central 2M x 2M cells of the same grid (the same kicks, cropped: no resampling); R = M cell widths
#   wide_rgb.bin / inner_rgb.bin  colour on scale v2, shear in the watch's blue-grey (92, 110, 138), black not parted
#   sheared13.png  the same kicks drawn where they were struck (p1 across +-14.4, p2 up +-8.1, 1920 x 1080): each pixel shows the grid kick
#                  whose straightened cell holds the pixel's straightened image (nearest kick, no blending); outside the 600 J disc: BG
#   stats.json  shares by time, milestones, classes, first partings, late partings (as eye_time_data.py), and checks
import sys, os, json, math
import numpy as np
from PIL import Image
SETUP, CKPT, SCF, OUT = sys.argv[1:5]; os.makedirs(OUT, exist_ok=True)
A, B, C = 4 / 3, 1 / 3, 1 / 2; Mi = np.linalg.inv(np.array([[A, C], [C, B]])); Is = A + B + 2 * C; mu = (A * B - C * C) / Is
TM = np.vstack([np.array([1, 1]) / np.sqrt(2 * Is), np.sqrt(mu / 2) * (Mi[1] - Mi[0])]); TI = np.linalg.inv(TM)
SHEAR = (92, 110, 138); BG = (13, 8, 9); INNER_R = 9.6
SHEAR_BLUE = len(sys.argv) > 5 and sys.argv[5] == '1'
G = np.load(SETUP); K_ = np.load(CKPT); SC = json.load(open(SCF))
# the middle milestone: the end of the colour scale's main part (2000 s); after it the reserved dark band
W958 = float(SC['t_end'])
N = int(G['N']); Kmax = float(G['Kmax']); h = float(G['h']); R = math.sqrt(Kmax); sel = G['sel'].astype(np.int64); n = sel.size
TS = K_['TS'].astype(np.int64); cls = K_['cls'].astype(np.uint8); kstep = int(K_['k']); WATCH = kstep * h
chk = dict(kicks=n, step=kstep, watch_s=WATCH)
assert TS.shape == (n,) and cls.shape == (n,)
assert ((TS >= 0) == (cls > 0)).all(), 'class and parting step disagree'
assert (TS <= kstep).all(), 'a parting step beyond the checkpoint'
# the grid is the watch's own: pixel centres of N x N in +-R, row 0 = largest Y; check sel, X, Y against it
# OFF: where in its cell a kick sits, in cell widths. 512 run: 0.5 (pixel centres). 1024 merge: 1.0, because the fill puts the 512 kicks at
# even (row, col) unchanged, so the 1024 lattice is the 512 one refined, shifted half a 1024 cell from pixel centres. Found by exact match.
for OFF in (.5, 1.0):
    xs = -R + (np.arange(N) + OFF) / N * 2 * R; GX, GY = [a.ravel() for a in np.meshgrid(xs, -xs)]
    if np.allclose(GX[sel], G['X'], rtol=0, atol=1e-12) and np.allclose(GY[sel], G['Y'], rtol=0, atol=1e-12): break
chk['grid_offset_cells'] = OFF; chk['grid_X_Y_maxdiff'] = float(max(np.abs(GX[sel] - G['X']).max(), np.abs(GY[sel] - G['Y']).max()))
chk['grid_X_Y_identical'] = chk['grid_X_Y_maxdiff'] < 1e-12
chk['grid_p_from_TI_maxdiff'] = float(max(np.abs(TI[0, 0] * G['X'] + TI[0, 1] * G['Y'] - G['p1']).max(), np.abs(TI[1, 0] * G['X'] + TI[1, 1] * G['Y'] - G['p2']).max()))
assert chk['grid_X_Y_identical'] and chk['grid_p_from_TI_maxdiff'] < 1e-9
t = np.where(TS >= 0, TS * h, -1.0)
wide = np.full(N * N, np.nan); wide[sel] = t; wide = wide.reshape(N, N)
wcls = np.zeros(N * N, np.uint8); wcls[sel] = cls; wcls = wcls.reshape(N, N)
# the inner view: the central 2M cells, M = the whole cells inside +-9.6 (N even: the grid is symmetric about 0)
cw = 2 * R / N; M = int(INNER_R // cw); a0 = N // 2 - M; RI = M * cw
inner = wide[a0:a0 + 2 * M, a0:a0 + 2 * M].copy(); icls = wcls[a0:a0 + 2 * M, a0:a0 + 2 * M].copy()
assert not np.isnan(inner).any(), 'inner view reaches outside the disc'
# colours: the scale's own python function and table, as stored; shear blue-grey; not parted black
ns = {}; exec(SC['functions']['python'], ns); lut = np.array(SC['lut_1024'], np.uint8); kn = np.array(SC['knots'])
def rgb_of(v, c):
    v = np.asarray(v, float); out = np.zeros(v.shape + (3,), np.uint8); p = v >= 0
    s = np.interp(np.log(np.maximum(v[p], kn[0, 0])), np.log(kn[:, 0]), kn[:, 1]); tl = v[p] > SC['t_end']; s[tl] = SC['s_tail'] / (1 + np.log10(v[p][tl] / SC['t_end']))
    out[p] = lut[np.clip(np.round(s * 1023), 0, 1023).astype(int)]
    if SHEAR_BLUE: out[p & (c == 2)] = SHEAR
    return out
# the vectorised colour equals the scale's own function on a sample
smp = np.flatnonzero(t >= 0)[::97]; vec = rgb_of(t[smp], np.ones(smp.size, np.uint8))
chk['colour_vectorised_equals_json_function'] = bool(all(tuple(vec[i]) == tuple(ns['fig13_rgb'](float(t[j]), SC['knots'], SC['lut_1024'])) for i, j in enumerate(smp)))
assert chk['colour_vectorised_equals_json_function']
def save(name, v, c):
    v32 = v.astype(np.float32); v32.tofile(os.path.join(OUT, name + '_t.bin')); c.tofile(os.path.join(OUT, name + '_cls.bin'))
    rgb_of(np.nan_to_num(v, nan=-1.0), c).tofile(os.path.join(OUT, name + '_rgb.bin'))
    back = np.fromfile(os.path.join(OUT, name + '_t.bin'), np.float32).reshape(v.shape); chk[name + '_readback'] = bool(np.array_equal(back, v32, equal_nan=True))
save('wide', wide, wcls); save('inner', inner, icls)
# the struck picture: pixel (p1, p2) -> straightened (X, Y) = TM p -> the grid cell holding it
PW, PH, HX, HY = 1920, 1080, 14.4, 8.1
P1, P2 = np.meshgrid(-HX + (np.arange(PW) + .5) / PW * 2 * HX, HY - (np.arange(PH) + .5) / PH * 2 * HY)
SX = TM[0, 0] * P1 + TM[0, 1] * P2; SY = TM[1, 0] * P1 + TM[1, 1] * P2
ci = np.floor((SX + R) / cw - (OFF - .5)).astype(int); cj = np.floor((R - SY) / cw - (OFF - .5)).astype(int); ok = (ci >= 0) & (ci < N) & (cj >= 0) & (cj < N)
pix = np.full((PH, PW, 3), BG, np.uint8); vv = np.full((PH, PW), np.nan); cc = np.zeros((PH, PW), np.uint8)
vv[ok] = wide[cj[ok], ci[ok]]; cc[ok] = wcls[cj[ok], ci[ok]]; has = ~np.isnan(vv)
pix[has] = rgb_of(vv[has], cc[has]); Image.fromarray(pix).save(os.path.join(OUT, 'sheared13.png'))
chk['sheared_pixels_with_kick'] = float(has.mean())
# statistics on the shown kicks, as eye_time_data.py
TG = np.exp(np.linspace(math.log(0.3), math.log(WATCH), 721))
def stats(v, c, K):
    m = ~np.isnan(v); x = v[m].astype(np.float64); k = K[m]; cl = c[m]; par = x >= 0; o = np.argsort(x[par], kind='stable'); ts = x[par][o]
    cumK = np.minimum.accumulate(k[par][o]); nn = x.size; idx = np.searchsorted(ts, TG, side='right')
    sh = np.cumsum(cl[par][o] == 2); shares = [int(sh[i - 1]) if i else 0 for i in idx]
    return dict(kicks=int(nn), share=(idx / nn).tolist(), minK=[float(cumK[i - 1]) if i else None for i in idx], shear_n=shares, _x=x, _k=k, _c=cl)
def Kgrid(NN, RR):
    x = -RR + (np.arange(NN) + .5) / NN * 2 * RR; a, b = np.meshgrid(x, -x); return a ** 2 + b ** 2
Sw, Si = stats(wide, wcls, Kgrid(N, R)), stats(inner, icls, Kgrid(2 * M, RI))
MIL = sorted(set([0.5, 1, 2, 3, 5, 10, 20, 30, 50, 100, 300, 958.315, 1500, W958, 3000, WATCH]))
def at(S, T, lo=0, hi=1e9):
    m = (S['_k'] >= lo) & (S['_k'] < hi); x = S['_x'][m]; c = S['_c'][m]; lit = (x >= 0) & (x <= T)
    return dict(n=int(m.sum()), lit=int(lit.sum()), share=float(lit.mean()) if m.any() else None, shear=int((lit & (c == 2)).sum()), chaos=int((lit & (c == 1)).sum()))
bands = [(0, 9.8), (9.8, 39.2), (39.2, 77.76), (77.76, 200), (200, 400), (400, 600.0001)]
CLS = {name: int((cls == i).sum()) for i, name in enumerate(['together', 'chaos', 'shear', 'between', 'unmeasured'])}
lutq = [lut[int(round(i / 255 * 1023))].tolist() for i in range(256)]
out = dict(source=dict(run=False, live=True, label='endless eye watch (RK4 0.417 ms + energy projection)', setup=os.path.basename(SETUP), ckpt=os.path.basename(CKPT), grid_off=OFF),
           watch_s=WATCH, mid_s=W958, shear_blue=SHEAR_BLUE, step_s=h, projection=True, shear_rgb=SHEAR, lut=lutq, T=TM.tolist(),
           inner=dict(N=2 * M, R=RI, kicks=Si['kicks']), wide=dict(N=N, R=R, Kmax=Kmax, kicks=Sw['kicks']), classes=CLS, checks=chk,
           grid=dict(T=TG.tolist(), wide_share=Sw['share'], wide_minK=Sw['minK'], wide_shear=Sw['shear_n'], inner_share=Si['share'], inner_minK=Si['minK']),
           milestones={f'{T:g}': dict(wide=at(Sw, T), inner=at(Si, T), bands={f'{a:g}-{b:g}': at(Sw, T, a, b) for a, b in bands}) for T in MIL})
XX = np.meshgrid(xs, -xs); ang = np.degrees(np.arctan2(XX[1], XX[0])); ang = np.where(ang > 90, ang - 180, np.where(ang <= -90, ang + 180, ang))[~np.isnan(wide)]
x = Sw['_x']; m1 = (x >= 0) & (x <= 1)
out['first_second'] = dict(n=int(m1.sum()), abs_angle_p5_p50_p95=np.percentile(np.abs(ang[m1]), [5, 50, 95]).tolist() if m1.any() else None)
late = x > W958 * (1 + 1e-12)
out['late'] = dict(n=int(late.sum()), shear=int((late & (Sw['_c'] == 2)).sum()), chaos=int((late & (Sw['_c'] == 1)).sum()),
                   K_p5_p50_p95=np.percentile(Sw['_k'][late], [5, 50, 95]).tolist() if late.any() else None)
# the watch's Lyapunov sample (LYAP_N kicks, twin renormalised to 1e-8 every second, whole watch): exponent per class, 1/s
if 'lam' in K_.files:
    L = G['lyap'].astype(np.int64); lam = K_['lam'].astype(float); cL = cls[L]; tL = t[L]; out['lyapunov'] = {}
    for i, name in enumerate(['together', 'chaos', 'shear', 'between']):
        m = cL == i; out['lyapunov'][name] = dict(n=int(m.sum()), p10_p50_p90=np.percentile(lam[m], [10, 50, 90]).tolist() if m.any() else None)
    m = cL == 2; out['lyapunov']['shear_rows'] = [[float(lam[k]), float(tL[k])] for k in np.flatnonzero(m)]
json.dump(out, open(os.path.join(OUT, 'stats.json'), 'w'), indent=1)
print(json.dumps(dict(lyap=out.get('lyapunov'), checks=chk, classes=CLS, inner=out['inner'], wide=out['wide'], first=out['first_second'], late=out['late'],
                      ms={k: (round(100 * v['wide']['share'], 3), v['wide']['shear']) for k, v in out['milestones'].items()}), indent=0))
