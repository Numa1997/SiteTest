# Stability of the two periodic families behind the X (5 December 2026): the monodromy matrix over one period, by finite differences.
# For a periodic motion of a 2-degree-of-freedom Hamiltonian system, two eigenvalues are 1; the other two are lambda, 1/lambda.
# stable (elliptic) if |tr M - 2| < 2, unstable (hyperbolic) otherwise. Stable periodic motions sit inside islands (black); unstable ones in the sea.
import sys, os, json, math
import numpy as np, numba as nb
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = '/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad/bigspace/X'
A, B, C, U1, U2 = 4/3, 1/3, 1/2, 14.7, 4.9
@nb.njit
def flow(s0, T, n):
    a, b, p, q = s0[0], s0[1], s0[2], s0[3]; h = T / n
    for _ in range(n):
        ka = np.empty(4); kb = np.empty(4); kp = np.empty(4); kq = np.empty(4)
        for st in range(4):
            if st == 0: x, y, u, v = a, b, p, q
            else:
                fr = 0.5 if st < 3 else 1.0
                x = a + fr*h*ka[st-1]; y = b + fr*h*kb[st-1]; u = p + fr*h*kp[st-1]; v = q + fr*h*kq[st-1]
            d = x - y; c = math.cos(d); sn = math.sin(d); det = A*B - C*C*c*c
            w1 = (B*u - C*c*v)/det; w2 = (A*v - C*c*u)/det; e = C*w1*w2*sn
            ka[st] = w1; kb[st] = w2; kp[st] = -e - U1*math.sin(x); kq[st] = e - U2*math.sin(y)
        a += h/6*(ka[0] + 2*ka[1] + 2*ka[2] + ka[3]); b += h/6*(kb[0] + 2*kb[1] + 2*kb[2] + kb[3])
        p += h/6*(kp[0] + 2*kp[1] + 2*kp[2] + kp[3]); q += h/6*(kq[0] + 2*kq[1] + 2*kq[2] + kq[3])
    return np.array([a, b, p, q])
J = json.load(open(os.path.join(OUT, 'xperiodic.json'))); out = []
for k, fam in enumerate(J['families']):
    rows = []
    for P in fam:
        s0 = np.array([P['th1'], P['th2'], 0.0, 0.0]); T = P['period']; n = max(4000, int(T * 6000)); eps = 1e-7
        base = flow(s0, T, n); M = np.zeros((4, 4))
        for j in range(4):
            d = np.zeros(4); d[j] = eps; M[:, j] = (flow(s0 + d, T, n) - flow(s0 - d, T, n)) / (2 * eps)
        tr = float(np.trace(M)); ev = np.linalg.eigvals(M); half = tr - 2.0          # tr = 2 + (lambda + 1/lambda)
        rows.append(dict(E=P['E'], th1=P['th1'], th2=P['th2'], trace=tr, index=half, stable=bool(abs(half) < 2), max_abs_eig=float(np.abs(ev).max()), kick=P['kick']))
    out.append(rows)
summ = []
for k, rows in enumerate(out):
    ch = [(rows[i]['E'], rows[i - 1]['stable'], rows[i]['stable']) for i in range(1, len(rows)) if rows[i]['stable'] != rows[i - 1]['stable']]
    summ.append(dict(family=['in-phase', 'anti-phase'][k], points=len(rows), stable_share=float(np.mean([r['stable'] for r in rows])),
                     changes=[dict(E=round(e, 3), to='stable' if b else 'unstable') for e, a, b in ch]))
json.dump(dict(summary=summ, families=out), open(os.path.join(OUT, 'xstability.json'), 'w'), indent=1); print(json.dumps(summ, indent=1))
fig, ax = plt.subplots(figsize=(18, 7)); cols = ['#d62728', '#17becf']
for k, rows in enumerate(out):
    E = [r['E'] for r in rows]; I = [r['index'] for r in rows]; ax.plot(E, I, 'o-', ms=3, color=cols[k], label=['in-phase family', 'anti-phase family'][k])
ax.axhspan(-2, 2, color='g', alpha=.08, label='stable band |λ + 1/λ| < 2 (inside an island)'); ax.set_yscale('symlog', linthresh=2)
for e in (9.8, 29.4, 39.2): ax.axvline(e, color='k', ls='--', lw=.8); ax.text(e + .2, 2.5, f'{e} J', fontsize=11)
ax.set_xlabel('energy of the periodic motion (J)', fontsize=13); ax.set_ylabel('stability index λ + 1/λ = tr(monodromy) − 2', fontsize=13)
ax.set_title('Stability of the periodic motions behind the X: inside the green band they are surrounded by calm motion, outside it they are saddles in the chaotic sea', fontsize=13)
ax.legend(fontsize=12); ax.grid(alpha=.3); fig.tight_layout(); fig.savefig(os.path.join(OUT, 'x_stability.png'), dpi=80)
