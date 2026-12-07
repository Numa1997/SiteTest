# Experiment 6 (5 December 2026): one energy, drawn in 3-D. All states of energy E form a 3-D shell; here it is drawn with the two angles
# across and the lower rod's spin p2 up (the upper rod's spin p1 then follows from the energy, up to a sign).
# On it: the kicks of that energy (both angles 0: they sit on the vertical axis), the releases from rest of that energy (both spins 0: a
# closed curve on the floor, the rim of the region the angles can reach), and one motion started from each.
#   python3 shell3d.py OUT_DIR E_J
import sys, os, math, json
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
A, B, C, U1, U2 = 4/3, 1/3, 1/2, 14.7, 4.9; H = 1 / 2400
out, E = sys.argv[1], float(sys.argv[2]); os.makedirs(out, exist_ok=True)
def deriv(s):
    a, b, p, q = s; d = a - b; c = math.cos(d); sn = math.sin(d); det = A*B - C*C*c*c
    w1 = (B*p - C*c*q)/det; w2 = (A*q - C*c*p)/det; e = C*w1*w2*sn
    return np.array([w1, w2, -e - U1*math.sin(a), e - U2*math.sin(b)])
def traj(s, T, every=20):
    s = np.array(s, float); o = [s.copy()]
    for k in range(int(T / H)):
        k1 = deriv(s); k2 = deriv(s + H/2*k1); k3 = deriv(s + H/2*k2); k4 = deriv(s + H*k3); s = s + H/6*(k1 + 2*k2 + 2*k3 + k4)
        if (k + 1) % every == 0: o.append(s.copy())
    return np.array(o)
def energy(s):
    a, b, p, q = s.T if s.ndim > 1 else s; c = np.cos(a - b); det = A*B - (C*c)**2
    return 0.5*(B*p*p - 2*C*c*p*q + A*q*q)/det + U1*(1 - np.cos(a)) + U2*(1 - np.cos(b))
# the releases of energy E: U1(1 - cos t1) + U2(1 - cos t2) = E
ph = np.linspace(0, 2*np.pi, 721); rim = []
for f in ph:                                           # along each direction from the centre, the distance at which U = E
    lo, hi = 0.0, 3.2
    for _ in range(60):
        m = (lo + hi)/2; u = U1*(1 - math.cos(m*math.cos(f))) + U2*(1 - math.cos(m*math.sin(f)))
        lo, hi = (m, hi) if u < E else (lo, m)
    rim.append([lo*math.cos(f), lo*math.sin(f)])
rim = np.array(rim)
# the kicks of energy E: (6/7)p1^2 - (18/7)p1 p2 + (24/7)p2^2 = E
p2max = math.sqrt(E * A / (A*B - C*C) / 2 * 2 * (A*B - C*C) / A * A / (2 * (A*B - C*C)) * 2) if False else math.sqrt(2 * E * A)   # from disc = 0: p2^2 <= 2 E A
q = np.linspace(-p2max, p2max, 400); disc = np.maximum((C*q)**2 - B*(A*q*q - 2*(A*B - C*C)*E), 0)
ell = np.concatenate([np.stack([(C*q + np.sqrt(disc))/B, q], 1), np.stack([(C*q - np.sqrt(disc))/B, q], 1)[::-1]])
# one kick and one release of this energy
kq = 0.45 * p2max; kp = (C*kq + math.sqrt((C*kq)**2 - B*(A*kq*kq - 2*(A*B - C*C)*E)))/B; kick = [0, 0, kp, kq]
i = 95; rel = [rim[i, 0], rim[i, 1], 0, 0]
TK = traj(kick, 40); TR = traj(rel, 40)
near = lambda T: float(np.min(np.hypot(T[:, 0], T[:, 1])))             # how close a motion comes to both rods hanging straight
rest = lambda T: float(np.min(np.hypot(T[:, 2], T[:, 3])))             # how close it comes to standing still
res = dict(E=E, kick=kick, release=rel, energy_kick=float(energy(np.array(kick))), energy_release=float(energy(np.array(rel))),
           energy_drift=[float(np.abs(energy(TK) - E).max()), float(np.abs(energy(TR) - E).max())],
           released_motion_closest_to_hanging_straight_rad=float(np.min(np.hypot(TR[1:, 0], TR[1:, 1]))),
           kicked_motion_smallest_spin=float(np.min(np.hypot(TK[1:, 2], TK[1:, 3]))), p2max=p2max, rim_theta1_max=float(np.abs(rim[:, 0]).max()), rim_theta2_max=float(np.abs(rim[:, 1]).max()))
json.dump(res, open(os.path.join(out, 'shell3d.json'), 'w'), indent=1); print(json.dumps(res, indent=1))
def draw(az, el, name, n=None):
    fig = plt.figure(figsize=(10, 10), facecolor='#0b0b12'); ax = fig.add_subplot(projection='3d', facecolor='#0b0b12')
    k = len(TK) if n is None else n
    ax.plot(rim[:, 0], rim[:, 1], 0*rim[:, 0], color='#fde84a', lw=3, label='releases from rest of this energy (spins 0)')
    ax.plot(0*ell[:, 1], 0*ell[:, 1], ell[:, 1], color='#8ce6ff', lw=5, label='kicks of this energy (angles 0)')
    ax.plot(TR[:k, 0], TR[:k, 1], TR[:k, 3], color='#fde84a', lw=.7, alpha=.8, label='a motion let go from the rim')
    ax.plot(TK[:k, 0], TK[:k, 1], TK[:k, 3], color='#8ce6ff', lw=.7, alpha=.8, label='a motion started by a kick')
    ax.scatter([rel[0]], [rel[1]], [0], color='#fde84a', s=60); ax.scatter([0], [0], [kq], color='#8ce6ff', s=60)
    ax.set_xlabel('upper rod angle θ₁ (rad)', color='w'); ax.set_ylabel('lower rod angle θ₂ (rad)', color='w'); ax.set_zlabel('lower rod spin p₂ (kg m²/s)', color='w')
    ax.tick_params(colors='w'); ax.view_init(el, az)
    for a_ in (ax.xaxis, ax.yaxis, ax.zaxis): a_.pane.set_facecolor('#15151f'); a_.pane.set_edgecolor('#444')
    ax.set_title(f'All states of energy {E:g} J: kicks and releases are two different curves', color='w', fontsize=15)
    leg = ax.legend(loc='lower left', facecolor='#0b0b12', edgecolor='#444', fontsize=11)
    for t in leg.get_texts(): t.set_color('w')
    fig.savefig(os.path.join(out, name), dpi=80); plt.close(fig)
draw(-55, 22, 'shell3d.png'); draw(-90, 90, 'shell3d_top.png')
if len(sys.argv) > 3:
    N = 180
    for f in range(N): draw(-55 + 360*f/N, 22 + 10*math.sin(2*math.pi*f/N), f'f{f:03d}.png', n=max(2, int(len(TK) * min(1, (f + 1) / (N * 0.6)))))
