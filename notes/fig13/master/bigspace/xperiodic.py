# The X of the angle map (5 December 2026): releases from rest that pass exactly through hanging straight. Such a motion is symmetric
# under both time reversals (R0: p -> -p, fixed set = releases; R1: th -> -th, fixed set = kicks), so it is periodic with period 4 t1,
# t1 = the time from release to hanging straight. Here: the two linear normal modes; the two families of periodic motions followed from
# small to large energy by shooting (find the release on a ray from the centre at which both angles vanish at the same instant);
# their periods; their kicks marked on the kick map.
import sys, os, json, math
import numpy as np
from scipy.optimize import brentq
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, '/home/user/SiteTest/tools/fig13'); import watch_scale as S
OUT = '/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad/bigspace/X'; os.makedirs(OUT, exist_ok=True)
D = '/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad/'
A, B, C, U1, U2 = 4/3, 1/3, 1/2, 14.7, 4.9; H = 1 / 4800
def f(s):
    a, b, p, q = s; d = a - b; c = math.cos(d); sn = math.sin(d); det = A*B - C*C*c*c
    w1 = (B*p - C*c*q)/det; w2 = (A*q - C*c*p)/det; e = C*w1*w2*sn
    return np.array([w1, w2, -e - U1*math.sin(a), e - U2*math.sin(b)])
def step(s, h=H):
    k1 = f(s); k2 = f(s + h/2*k1); k3 = f(s + h/2*k2); k4 = f(s + h*k3); return s + h/6*(k1 + 2*k2 + 2*k3 + k4)
def energy(s):
    a, b, p, q = s; c = math.cos(a - b); det = A*B - (C*c)**2
    return 0.5*(B*p*p - 2*C*c*p*q + A*q*q)/det + U1*(1 - math.cos(a)) + U2*(1 - math.cos(b))
# (1) linear normal modes: K v = w^2 M0 v
M0 = np.array([[A, C], [C, B]]); K = np.diag([U1, U2]); w2, V = np.linalg.eig(np.linalg.solve(M0, K)); o = np.argsort(w2); w2, V = w2[o], V[:, o]
modes = [dict(omega=float(math.sqrt(w2[k])), period=float(2*math.pi/math.sqrt(w2[k])), slope=float(V[1, k]/V[0, k])) for k in range(2)]
# (2) shooting along each family: release at (a cos phi, a sin phi)-like point on the line th2 = r th1 bent as needed:
# for a given upper-rod angle a, find th2 such that, at the first zero of th1 after release, th2 is also zero.
def miss(a, b, Tmax=6.0):
    s = np.array([a, b, 0.0, 0.0]); t = 0.0
    while t < Tmax:
        n = step(s); t += H
        if s[0] * n[0] <= 0 and s[0] != 0:                  # upper rod passes straight down
            fr = s[0] / (s[0] - n[0]); x = s + fr*(n - s); return x[1], t - H + fr*H, x
        s = n
    return np.nan, np.nan, None
fam = []
for k, m in enumerate(modes):
    pts = []; b_prev = None
    for a in np.linspace(0.02, 3.0, 150):
        guess = m['slope'] * a if b_prev is None else b_prev * a / a_prev
        g = lambda b: miss(a, b)[0]
        lo, hi = guess - 0.25*abs(guess) - 0.02, guess + 0.25*abs(guess) + 0.02
        try:
            if g(lo) * g(hi) > 0: break
            b = brentq(g, lo, hi, xtol=1e-12)
        except Exception: break
        _, t1, x = miss(a, b); s0 = np.array([a, b, 0.0, 0.0]); E = energy(s0)
        # periodicity check: integrate 4 t1 and compare with the start
        s = s0.copy(); n = int(round(4*t1/H)); hh = 4*t1/n
        for _ in range(n): s = step(s, hh)
        err = float(np.abs(s - s0).max())
        if abs(b) > math.pi or err > 1e-3: break
        pts.append(dict(th1=float(a), th2=float(b), E=float(E), t1=float(t1), period=float(4*t1), return_error=err, kick=[float(x[2]), float(x[3])], kick_th2=float(x[1])))
        b_prev, a_prev = b, a
    fam.append(pts)
res = dict(modes=modes, families=[dict(n=len(p), E_range=[p[0]['E'], p[-1]['E']] if p else None, max_return_error=max(q['return_error'] for q in p) if p else None,
           ended_at=dict(th1=p[-1]['th1'], th2=p[-1]['th2'], E=p[-1]['E']) if p else None) for p in fam])
json.dump(dict(summary=res, families=fam), open(os.path.join(OUT, 'xperiodic.json'), 'w'), indent=1); print(json.dumps(res, indent=1))
# plots
z = np.load(D + 'ratio/angle_map.npz'); hit = z['closest_to_hanging']; th = z['theta']; Em = z['E']
cols = ['#ff5050', '#40e0ff']; names = [f'in-phase family (small-angle slope {modes[0]["slope"]:.3f}, period {modes[0]["period"]:.3f} s)', f'anti-phase family (slope {modes[1]["slope"]:.3f}, period {modes[1]["period"]:.3f} s)']
fig, ax = plt.subplots(1, 2, figsize=(22, 10))
im = ax[0].imshow(np.log10(np.maximum(hit, 1e-4)), extent=[-math.pi, math.pi, -math.pi, math.pi], cmap='viridis', vmin=-4, vmax=.5)
fig.colorbar(im, ax=ax[0], label='log10 closest approach to hanging straight (rad), 96 s')
xx = np.linspace(-math.pi, math.pi, 50)
for k in range(2):
    ax[0].plot(xx, modes[k]['slope']*xx, '--', color=cols[k], lw=1, alpha=.7)
    P = fam[k]
    if P:
        a = np.array([q['th1'] for q in P]); b = np.array([q['th2'] for q in P])
        for sg in (1, -1): ax[0].plot(sg*a, sg*b, '-', color=cols[k], lw=2.5, label=names[k] if sg == 1 else None)
ax[0].contour(th, th[::-1], Em, levels=[9.8, 29.4, 39.2], colors='w', linewidths=1)
ax[0].set_xlim(-math.pi, math.pi); ax[0].set_ylim(-math.pi, math.pi); ax[0].set_xlabel('θ₁ upper rod at release (rad)'); ax[0].set_ylabel('θ₂ lower rod at release (rad)')
ax[0].set_title('The X: releases that pass exactly through hanging straight (lines = computed periodic motions, dashed = linear normal modes)'); ax[0].legend(loc='lower right', fontsize=11)
for k in range(2):
    P = fam[k]
    if P: ax[1].plot([q['E'] for q in P], [q['period'] for q in P], 'o-', color=cols[k], ms=3, label=names[k]); ax[1].axhline(modes[k]['period'], color=cols[k], ls=':', lw=1)
for e in (9.8, 29.4, 39.2): ax[1].axvline(e, color='k', ls='--', lw=.8); ax[1].text(e, ax[1].get_ylim()[1] if False else 0, f' {e} J', rotation=90, va='bottom')
ax[1].set_xlabel('energy of the periodic motion (J)'); ax[1].set_ylabel('period 4 t₁ (s)'); ax[1].set_title('Period against energy (dotted: small-swing period 2π/ω)'); ax[1].legend(); ax[1].grid(alpha=.3)
fig.tight_layout(); fig.savefig(os.path.join(OUT, 'x_families.png'), dpi=80); plt.close(fig)
eye = np.load(D + 'deep/eye_t_3000.npy'); ws = 300 * S.UNIT
fig, ax = plt.subplots(figsize=(20, 11.5)); ax.imshow(S.colour(eye, ws).astype(np.uint8)[::2, ::2], extent=[-14.4, 14.4, -8.1, 8.1])
for k in range(2):
    P = fam[k]
    if P:
        kp = np.array([q['kick'] for q in P])
        for sg in (1, -1): ax.plot(sg*kp[:, 0], sg*kp[:, 1], '-', color=cols[k], lw=2.5, label=names[k] if sg == 1 else None)
ax.set_xlim(-14.4, 14.4); ax.set_ylim(-8.1, 8.1); ax.set_xlabel('p₁ (kg m²/s)'); ax.set_ylabel('p₂ (kg m²/s)'); ax.legend(loc='lower right')
ax.set_title('The same periodic motions seen on the kick map: their momenta at the moment they hang straight (blue eye: t*, watched 95.8 s)')
fig.tight_layout(); fig.savefig(os.path.join(OUT, 'x_on_kick_map.png'), dpi=80); plt.close(fig)
# poses over one period, one motion per family at mid energy
fig, ax = plt.subplots(2, 12, figsize=(26, 5.5))
for k in range(2):
    P = fam[k]
    if not P: continue
    q = P[len(P)//2]; s = np.array([q['th1'], q['th2'], 0, 0]); T = q['period']; n = int(round(T/H)); hh = T/n; snaps = []
    for i in range(n + 1):
        if i % max(1, n // 12) == 0 and len(snaps) < 12: snaps.append(s.copy())
        s = step(s, hh)
    for j, sn in enumerate(snaps):
        x1, y1 = math.sin(sn[0]), -math.cos(sn[0]); x2, y2 = x1 + math.sin(sn[1]), y1 - math.cos(sn[1]); a_ = ax[k, j]
        a_.plot([0, x1, x2], [0, y1, y2], '-o', color=cols[k], lw=3, ms=4); a_.set_xlim(-2.1, 2.1); a_.set_ylim(-2.1, 2.1); a_.set_aspect('equal'); a_.axis('off')
        a_.set_title(f't = {j*T/12:.2f} s', fontsize=9)
    ax[k, 0].text(-2.0, 2.3, f'{"in-phase" if k == 0 else "anti-phase"} periodic motion, E = {q["E"]:.1f} J, period {T:.3f} s', fontsize=12)
fig.tight_layout(); fig.savefig(os.path.join(OUT, 'x_poses.png'), dpi=80); plt.close(fig)
