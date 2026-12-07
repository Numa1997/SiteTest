# Fig. 13 big space (6 Dec 2026): are the late partings at high energy chaos or shear? Stored r1 data only.
# Each parted start has t1 = first time the twin gap reached 0.01 and t2 = first time it reached 0.1 (A_tsteps, thresholds [0.01, 0.1]).
# Shear (regular motion, twins drift apart at slightly different frequencies): gap ~ c t, so t2/t1 ~ 10.
# Chaos (exponential growth from 1e-4): gap ~ 1e-4 e^(lambda t), so t2 - t1 = ln(10)/lambda and t2/t1 -> 1 for late partings.
#   python3 shear_test.py R1DIR OUT.json
import sys, json, numpy as np
D, out = sys.argv[1:3]; res = {}
for run in ('rings200', 'rings600'):
    E = np.load(f'{D}/F_R1_{run}_E.npy'); TS = np.load(f'{D}/F_R1_{run}_A_tsteps.npy'); idx = np.load(f'{D}/F_R1_{run}_B_index.npy'); TB = np.load(f'{D}/F_R1_{run}_B_tsteps.npy')
    t1 = TS[..., 0].reshape(-1).astype(float); t2 = TS[..., 1].reshape(-1).astype(float)
    t1[idx] = np.where(TB[:, 0] >= 0, TB[:, 0], t1[idx]); t2[idx] = TB[:, 1]               # tail starts: times from pass B (same step)
    EE = np.repeat(E, TS.shape[1])
    for lo, hi in ((15, 30), (60, 100), (150, 200), (200, 300), (300, 400), (400, 500), (500, 600)):
        m = (EE >= lo) & (EE < hi) & (t2 > 0) & (t1 > 0)
        if m.sum() < 50: continue
        r = t2[m] / t1[m]; h = 2 * 0.05 / 120 * 1.0                                      # step 2h
        late = m & (t2 * h > 31.9)                                                        # parted after 100 units
        rl = t2[late] / t1[late] if late.sum() else np.array([np.nan])
        res[f'{lo}-{hi} J'] = dict(parted=int(m.sum()), ratio_median=float(np.median(r)), share_ratio_above_5=float((r > 5).mean()),
                                   late_parted=int(late.sum()), late_ratio_median=float(np.nanmedian(rl)), late_share_ratio_above_5=float(np.nanmean(rl > 5)) if late.sum() else None,
                                   median_t2_s=float(np.median(t2[m]) * h))
        print(f'{lo:>3}-{hi:<3} J  parted {m.sum():>7}  t2/t1 median {np.median(r):6.2f}  share >5: {(r > 5).mean():.3f} | parted after 31.9 s: {late.sum():>6}  median ratio {np.nanmedian(rl):6.2f}  share >5: {np.nanmean(rl > 5):.3f} | median t* {np.median(t2[m]) * h:6.1f} s')
json.dump(res, open(out, 'w'), indent=1)
