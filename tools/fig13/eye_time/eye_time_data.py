# Fig. 13, film "The eye, straight, in time" (tools/fig13/gift/eye-in-time.html): its data, all from stored arrays; nothing is integrated here.
#   python3 tools/fig13/eye_time/eye_time_data.py <eye_t_full.npy> <run dir or -> <out dir>
# In: eye_t_full.npy (R2 data/fig13/fractal-time/runs/derived/full/, index notes/fig13/runs/r2/derived-full.json): t* in s of every kick of
#     the 4K eye (3840 x 2160, p1 in +-14.4, p2 in +-8.1, row 0 at p2 = +8.1), -1 = not parted within 958.315 s.
#     run dir: the output of Kaggle run fig-13-eye-in-time (tools/fig13/eye_time/kaggle_eyetime.py): ET.json, ET_{eye,wide}_{index,tsteps}.npy.
#     The eye kicks it reran replace their -1 by their t* within 2000 s; its fresh kicks fill the wide view outside the stored window.
#     With "-" the film is built on the 958 s data alone (the wide view then holds only the stored window).
# Out (one start per pixel, row-major, rows top to bottom; spin X across, fold Y up; the kick's energy is K = X^2 + Y^2):
#   inner_t.bin / inner_rgb.bin  1024 x 1024, X, Y in +-9.6: the stored eye kick under each pixel (its cell holds the pixel centre)
#   wide_t.bin  / wide_rgb.bin   1536 x 1536, X, Y in +-sqrt(600), only K <= 600 J: the stored eye kick under the pixel, else the fresh kick
#                                at the pixel centre (the same grid as the run)
#   float32 t* in s, -1 = not parted within the watch, NaN = no kick (outside the window or the disc, or not computed);
#   rgb: the fixed scale of tools/fig13/watch_scale.py up to 958 s; partings after 958.315 s in one colour of their own (LATE).
#   sheared.png  the eye as struck (every second kick, 1920 x 1080) on the 958 s data, for the opening scenes
#   stats.json   shares lit by T on the shown pixels, the lowest energy lit by T, per-band shares, checks
import sys, os, json, math
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); import watch_scale as WS
SRC, RUN, OUT = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True)
A, B, C = 4 / 3, 1 / 3, 1 / 2; Mi = np.linalg.inv(np.array([[A, C], [C, B]])); Is = A + B + 2 * C; mu = (A * B - C * C) / Is
TM = np.vstack([np.array([1, 1]) / np.sqrt(2 * Is), np.sqrt(mu / 2) * (Mi[1] - Mi[0])]); TI = np.linalg.inv(TM)
W958, HX, HY = 958.315, 14.4, 8.1; LATE = (255, 250, 236)
t = np.load(SRC).astype(np.float64); H, W = t.shape; assert (H, W) == (2160, 3840)
flat = t.ravel().copy(); WATCH = W958; chk = {}
if RUN != '-':
    M = json.load(open(os.path.join(RUN, 'ET.json'))); h = M['step_s']; WATCH = M['watch_s']
    ei = np.load(os.path.join(RUN, 'ET_eye_index.npy')).astype(np.int64); es = np.load(os.path.join(RUN, 'ET_eye_tsteps.npy')).astype(np.int64)
    assert (es != -2).all(), 'eye kicks not all computed'
    assert (flat[ei] < 0).all(), 'a rerun eye kick had parted in the stored data'
    et = np.where(es >= 0, es * h, -1.0); assert not ((et >= 0) & (et <= W958 * (1 + 1e-12))).any(), 'a rerun eye kick parted within 958 s'
    flat[ei] = et; chk['eye_rerun'] = dict(kicks=int(ei.size), parted_958_2000=int((et >= 0).sum()))
    chk['run'] = M['checks']; chk['run_finished'] = M.get('finished'); chk['run_total_s'] = M.get('total_s')
    rerun = np.zeros(flat.size, bool); rerun[ei] = True
else:
    rerun = None
def view(N, R, Kmax=None):
    xs = -R + (np.arange(N) + .5) / N * 2 * R; GX, GY = np.meshgrid(xs, -xs)
    q1 = TI[0, 0] * GX + TI[0, 1] * GY; q2 = TI[1, 0] * GX + TI[1, 1] * GY
    col = np.floor((q1 + HX) / (2 * HX) * W).astype(np.int64); row = np.floor((HY - q2) / (2 * HY) * H).astype(np.int64)
    ins = (col >= 0) & (col < W) & (row >= 0) & (row < H); K = GX ** 2 + GY ** 2
    disc = np.ones_like(ins) if Kmax is None else K <= Kmax; v = np.full((N, N), np.nan); f = (row * W + col)[ins & disc]
    v[ins & disc] = flat[f]
    if rerun is not None:            # a stored kick that never parted and was not rerun is known only to 958 s: it cannot be shown to 2000 s
        unk = (flat[f] < 0) & ~rerun[f]; vv = v[ins & disc]; vv[unk] = np.nan; v[ins & disc] = vv; chk[f'unknown_{N}'] = int(unk.sum())
    return v, ins, disc, K
def colour(v):
    rgb = np.round(WS.colour(np.nan_to_num(v, nan=-1.0), W958)).astype(np.uint8); late = v > W958 * (1 + 1e-12); rgb[late] = LATE; rgb[np.isnan(v)] = 0; return rgb
def save(name, v):
    v = v.astype(np.float32); v.tofile(os.path.join(OUT, name + '_t.bin')); colour(v.astype(np.float64)).tofile(os.path.join(OUT, name + '_rgb.bin'))
    back = np.fromfile(os.path.join(OUT, name + '_t.bin'), np.float32).reshape(v.shape); chk[name + '_readback'] = bool(np.array_equal(back, v, equal_nan=True))
inner, _, _, Ki = view(1024, 9.6); save('inner', inner)
RW = math.sqrt(600.0); wide, wins, wdisc, Kw = view(1536, RW, 600.0)
if RUN != '-':
    wi = np.load(os.path.join(RUN, 'ET_wide_index.npy')).astype(np.int64); ws = np.load(os.path.join(RUN, 'ET_wide_tsteps.npy')).astype(np.int64)
    fresh = (~wins & wdisc).ravel(); assert np.array_equal(np.flatnonzero(fresh), np.sort(wi)), 'the run grid differs from this grid'
    wv = wide.ravel(); wv[wi] = np.where(ws >= 0, ws * h, np.where(ws == -1, -1.0, np.nan)); wide = wv.reshape(wide.shape)
    chk['wide_fresh'] = dict(kicks=int(wi.size), computed=int((ws != -2).sum()), parted=int((ws >= 0).sum()))
save('wide', wide)
Image.fromarray(colour(np.where(t[::2, ::2] > W958, -1.0, t[::2, ::2]))).save(os.path.join(OUT, 'sheared.png'))
# stats on the shown pixels
TG = np.exp(np.linspace(math.log(0.3), math.log(WATCH), 721))
def stats(v, K):
    m = ~np.isnan(v); x = v[m].astype(np.float64); k = K[m]; par = x >= 0; o = np.argsort(x[par], kind='stable'); ts = x[par][o]; cumK = np.minimum.accumulate(k[par][o])
    n = x.size; idx = np.searchsorted(ts, TG, side='right')
    return dict(kicks=int(n), share=(idx / n).tolist(), minK=[float(cumK[i - 1]) if i else None for i in idx], _x=x, _k=k)
Si, Sw = stats(inner, Ki), stats(wide, Kw)
MIL = [0.5, 1, 2, 3, 5, 10, 20, 30, 50, 100, 300, W958, 1500, WATCH]
def at(S, T, lo=0, hi=1e9):
    m = (S['_k'] >= lo) & (S['_k'] < hi); x = S['_x'][m]; return dict(n=int(m.sum()), lit=int(((x >= 0) & (x <= T)).sum()), share=float(((x >= 0) & (x <= T)).mean()) if m.any() else None)
bands = [(0, 9.8), (9.8, 39.2), (39.2, 77.76), (77.76, 200), (200, 400), (400, 600.0001)]
out = dict(source=dict(eye='eye_t_full.npy sha256 94277f4fb48cfc48da5e3edb0bee0bea58ebd120fa3a2ae59cfcb865fd70276b', run=RUN != '-'), watch_s=WATCH, stored_watch_s=W958,
           late_rgb=LATE, lut=WS.LUT.tolist(), T=TM.tolist(), inner=dict(N=1024, R=9.6, kicks=Si['kicks']), wide=dict(N=1536, R=RW, Kmax=600.0, kicks=Sw['kicks']), checks=chk,
           grid=dict(T=TG.tolist(), wide_share=Sw['share'], wide_minK=Sw['minK'], inner_share=Si['share'], inner_minK=Si['minK']),
           milestones={f'{T:g}': dict(wide=at(Sw, T), inner=at(Si, T), bands={f'{a:g}-{b:g}': at(Sw, T, a, b) for a, b in bands}) for T in MIL})
# where the first partings lie (shown pixels of the wide view)
X = np.meshgrid(-RW + (np.arange(1536) + .5) / 1536 * 2 * RW, -(-RW + (np.arange(1536) + .5) / 1536 * 2 * RW))
ang = np.degrees(np.arctan2(X[1], X[0])); a = np.where(ang > 90, ang - 180, np.where(ang <= -90, ang + 180, ang))[~np.isnan(wide)]
x = Sw['_x']; m1 = (x >= 0) & (x <= 1)
out['first_second'] = dict(n=int(m1.sum()), abs_angle_p5_p50_p95=np.percentile(np.abs(a[m1]), [5, 50, 95]).tolist() if m1.any() else None)
late = x > W958 * (1 + 1e-12); out['late'] = dict(n=int(late.sum()), K_p5_p50_p95=np.percentile(Sw['_k'][late], [5, 50, 95]).tolist() if late.any() else None)
json.dump(out, open(os.path.join(OUT, 'stats.json'), 'w'), indent=1)
print(json.dumps(dict(checks=chk, inner=out['inner'], wide=out['wide'], first=out['first_second'], late=out['late'],
                      ms={k: (round(100 * v['wide']['share'], 3), round(100 * v['inner']['share'], 3)) for k, v in out['milestones'].items()}), indent=0))
