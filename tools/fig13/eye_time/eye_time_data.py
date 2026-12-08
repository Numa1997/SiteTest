# Fig. 13, film "The eye, straight, in time" (tools/fig13/gift/eye-in-time.html): its data, all from one stored array; nothing is integrated here.
#   python3 tools/fig13/eye_time/eye_time_data.py <eye_t_full.npy> <out dir>
# In: eye_t_full.npy (R2 data/fig13/fractal-time/runs/derived/full/, index notes/fig13/runs/r2/derived-full.json): parting time t* in s of every
#     kick of the eye, 3840 x 2160 kicks, p1 in +-14.4, p2 in +-8.1 kg m^2/s, row 0 at p2 = +8.1; -1 = not parted within 958.315 s.
# The film lights a kick when its clock T passes t*. Out:
#   sheared.png        the eye as struck at the whole watch, every second kick (1920 x 1080), colours of tools/fig13/watch_scale.py
#   straight_t.bin     float32 1024 x 1024: t* of the stored kick under each pixel of the straightened view (spin X across, fold Y up,
#                      X, Y in +-R), row-major, rows top to bottom; NaN where the stored window has no kick
#   straight_rgb.bin   uint8 r, g, b of that kick on the fixed scale
#   stats.json         share parted by T and the lowest energy parted by T, counted on all 8,294,400 stored kicks; checks
# Straightening (tools/fig13/spin_fold.py, public/scripts/fig13-straight.js): X = (p1 + p2) / sqrt(2 Is), Y = sqrt(mu/2) (w2 - w1), w = M^-1 p,
# so that the kick's energy is K = X^2 + Y^2.
import sys, os, json, math
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); import watch_scale as WS
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
A, B, C = 4 / 3, 1 / 3, 1 / 2; M = np.array([[A, C], [C, B]]); Mi = np.linalg.inv(M); Is = A + B + 2 * C; mu = np.linalg.det(M) / Is
TM = np.vstack([np.array([1, 1]) / np.sqrt(2 * Is), np.sqrt(mu / 2) * (Mi[1] - Mi[0])]); TI = np.linalg.inv(TM)
WATCH, HX, HY, R, N = 958.315, 14.4, 8.1, 9.6, 1024
t = np.load(SRC); H, W = t.shape; assert (H, W) == (2160, 3840) and t.dtype == np.float32
p1 = -HX + (np.arange(W) + .5) / W * 2 * HX; p2 = HY - (np.arange(H) + .5) / H * 2 * HY; P1, P2 = np.meshgrid(p1, p2)
X = TM[0, 0] * P1 + TM[0, 1] * P2; Y = TM[1, 0] * P1 + TM[1, 1] * P2; K = X * X + Y * Y
Kp = 0.5 * (Mi[0, 0] * P1 * P1 + 2 * Mi[0, 1] * P1 * P2 + Mi[1, 1] * P2 * P2)
chk = dict(K_equals_X2_plus_Y2=float(np.abs(K - Kp).max()), T=TM.tolist())
# the eye as struck, every second kick
sh = t[::2, ::2]; Image.fromarray(np.round(WS.colour(sh, WATCH)).astype(np.uint8)).save(os.path.join(OUT, 'sheared.png'))
# the straightened view: the stored kick whose cell holds the pixel centre
Xs = -R + (np.arange(N) + .5) / N * 2 * R; Ys = R - (np.arange(N) + .5) / N * 2 * R; GX, GY = np.meshgrid(Xs, Ys)
q1 = TI[0, 0] * GX + TI[0, 1] * GY; q2 = TI[1, 0] * GX + TI[1, 1] * GY
col = np.floor((q1 + HX) / (2 * HX) * W).astype(int); row = np.floor((HY - q2) / (2 * HY) * H).astype(int)
ins = (col >= 0) & (col < W) & (row >= 0) & (row < H)
st = np.full((N, N), np.nan, np.float32); st[ins] = t[row[ins], col[ins]]
st.tofile(os.path.join(OUT, 'straight_t.bin'))
rgb = np.round(WS.colour(np.nan_to_num(st, nan=-1.0), WATCH)).astype(np.uint8); rgb[~ins] = 0; rgb.tofile(os.path.join(OUT, 'straight_rgb.bin'))
back = np.fromfile(os.path.join(OUT, 'straight_t.bin'), np.float32).reshape(N, N)
chk['straight_readback'] = bool(np.array_equal(back, st, equal_nan=True))
# the kick under a pixel is the one whose centre is nearest: its distance in X, Y is at most half a cell diagonal
cx = -HX + (col[ins] + .5) / W * 2 * HX; cy = HY - (row[ins] + .5) / H * 2 * HY
dX = TM[0, 0] * cx + TM[0, 1] * cy - GX[ins]; dY = TM[1, 0] * cx + TM[1, 1] * cy - GY[ins]; chk['pixel_to_kick_max_XY'] = float(np.hypot(dX, dY).max())
# shares and the lowest energy parted, by T, on every stored kick (64-bit comparisons)
td = t.astype(np.float64).ravel(); Kf = K.ravel(); par = td >= 0; order = np.argsort(td[par], kind='stable'); ts = td[par][order]
cumK = np.minimum.accumulate(Kf[par][order]); n = td.size
TG = np.exp(np.linspace(math.log(0.3), math.log(WATCH), 721)).tolist()
MIL = [0.3, 0.5, 1, 1.5, 2, 3, 5, 10, 20, 30, 50, 95.83166666666668, 300, 958.315]
def at(T): k = int(np.searchsorted(ts, T, side='right')); return k, (float(cumK[k - 1]) if k else None)
disc = Kf <= 77.76
def band(lo, hi, T): m = (Kf >= lo) & (Kf < hi); return float(((td[m] >= 0) & (td[m] <= T)).mean())
gpar = st[~np.isnan(st)].astype(np.float64)
S = dict(source='eye_t_full.npy sha256 94277f4fb48cfc48da5e3edb0bee0bea58ebd120fa3a2ae59cfcb865fd70276b', watch_s=WATCH, kicks=n, R=R, N=N,
         window=dict(p1=[-HX, HX], p2=[-HY, HY]), disc_K=77.76, checks=chk,
         grid=dict(T=TG, share=[at(T)[0] / n for T in TG], minK=[at(T)[1] for T in TG],
                   share_view=[float(((gpar >= 0) & (gpar <= T)).mean()) for T in TG]),
         milestones={f'{T:g}': dict(parted=at(T)[0], share=at(T)[0] / n, minK=at(T)[1], disc=float(((td[disc] >= 0) & (td[disc] <= T)).mean()),
                                   K0_9_8=band(0, 9.8, T), K9_8_20=band(9.8, 20, T), K20_39_2=band(20, 39.2, T), K39_2_77_76=band(39.2, 77.76, T)) for T in MIL},
         first=dict(t=float(ts[0]), K=float(Kf[par][order][0])))
ang = np.degrees(np.arctan2(Y, X)).ravel(); a = np.where(ang > 90, ang - 180, np.where(ang <= -90, ang + 180, ang))
m1 = par & (td <= 1.0); S['by_1s'] = dict(n=int(m1.sum()), abs_angle_p5_p50_p95=np.percentile(np.abs(a[m1]), [5, 50, 95]).tolist(), K_p5_p50_p95=np.percentile(Kf[m1], [5, 50, 95]).tolist())
pp = par & (Kf < 9.8); S['pupil'] = dict(kicks=int((Kf < 9.8).sum()), parted=int(pp.sum()), first_t=float(td[pp].min()), t_p5_p50_p95=np.percentile(td[pp], [5, 50, 95]).tolist())
json.dump(S, open(os.path.join(OUT, 'stats.json'), 'w'), indent=1)
print(json.dumps(dict(checks=chk, first=S['first'], by_1s=S['by_1s'], pupil=S['pupil'], ms={k: (v['parted'], round(100 * v['share'], 3), v['minK']) for k, v in S['milestones'].items()}), indent=0))
