# Fig. 13 big space (6 Dec 2026): do zoom 3 and zoom 4 give one power law? f(k) across the strands (along E) inside the z4 block, measured
# on z3's grid (k in z3 pixels) and on z4's ten-times-finer grid (k/10 z3 pixels), verdict 'parted within 958 s'. Stored arrays only.
#   python3 z3z4_join.py Z3DIR Z4DIR OUT.png OUT.json
import sys, json, math, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
z3, z4, outp, outj = sys.argv[1:5]; W = 3000 * math.sqrt(1 / 9.8) * (1 + 1e-9)
v3 = np.load(z3 + '/tstar_s.npy').astype(float); v3 = (v3 >= 0) & (v3 <= W)
v4 = np.load(z4 + '/tstar_s.npy').astype(float); v4 = (v4 >= 0) & (v4 <= W)
b3 = v3[715:825, 1170:1350]                                            # the z4 block on z3's grid (110 x 180)
def f(v, k, axis): return float((v[k:, :] != v[:-k, :]).mean()) if axis == 0 else float((v[:, k:] != v[:, :-k]).mean())
K3 = np.array([1, 2, 3, 4, 6, 8, 12, 16, 24, 32]); K4 = np.array([1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128])
res = {}
for ax, nm in ((0, 'E'), (1, 'phi')):
    f3 = np.array([f(b3, k, ax) for k in K3]); f4 = np.array([f(v4, k, ax) for k in K4])
    x = np.concatenate([np.log(K4 / 10), np.log(K3)]); y = np.log(np.concatenate([f4, f3])); m = np.exp(x) <= 4
    a = float(np.polyfit(x[m], y[m], 1)[0])
    res[nm] = dict(k3=K3.tolist(), f3=f3.tolist(), k4_in_z3_pixels=(K4 / 10).tolist(), f4=f4.tolist(), alpha_joint_fit_0p1_to_4=a,
                   local_z4=(np.diff(np.log(f4)) / np.diff(np.log(K4))).tolist(), local_z3=(np.diff(np.log(f3)) / np.diff(np.log(K3))).tolist())
    print(nm, 'z3 block f', np.round(f3, 4), '\n   z4 f', np.round(f4, 4), '\n   joint alpha (0.1 to 4 z3 px)', round(a, 3))
json.dump(res, open(outj, 'w'), indent=1)
fig, axs = plt.subplots(1, 2, figsize=(13, 5.5))
for i, nm in enumerate(('E', 'phi')):
    r = res[nm]; ax = axs[i]
    ax.loglog(r['k4_in_z3_pixels'], r['f4'], 'o-', color='#f25a1f', label='zoom 4 (10× finer grid)')
    ax.loglog(r['k3'], r['f3'], 's-', color='#6e000f', label='zoom 3, same block')
    kk = np.array([0.1, 4]); ax.loglog(kk, r['f3'][0] * kk ** r['alpha_joint_fit_0p1_to_4'], 'k--', lw=1, label=f'joint fit α = {r["alpha_joint_fit_0p1_to_4"]:.2f}')
    ax.loglog(kk, 0.03 * kk, 'k:', lw=1, label='smooth border: α = 1')
    ax.set_xlabel('shift (zoom 3 pixels; one z3 pixel = 0.01 J along E, 0.005° along φ)'); ax.set_ylabel('share of verdicts that flip, f')
    ax.set_title(f'shift along {"E" if nm == "E" else "φ"}, verdict "parted within 958 s"'); ax.grid(alpha=.3, which='both'); ax.legend(fontsize=9)
fig.suptitle('Zoom 3 and zoom 4 in the same block: one power law across two scales?', fontsize=13); fig.tight_layout(); fig.savefig(outp, dpi=90)
