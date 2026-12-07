# Plot set C (Fig. 13, 5 December 2026): energy shells in 3-D. Part 1, the computation.
# Machine: two equal uniform rods, m = 1 kg, l = 1 m, g = 9.8 m/s^2; A = 4/3, B = 1/3, C = 1/2 kg m^2; U1 = 14.7 J, U2 = 4.9 J.
# Hamilton's equations, RK4 with a fixed step h = 1/2400 s (the step of notes/fig13/master/shell3d.py).
# For every motion this kernel stores, at the line that computes them:
#   - the path, every `rec` steps (angles unwrapped, momenta);
#   - the energy error |E(t) - E(0)|, every `rec` steps, and its maximum over every step;
#   - the strobe dots: each time the upper rod passes th1 = 0 (mod 2 pi) with omega1 < 0, the state there (crossing refined by three
#     Newton steps of the integrator itself, so the dot sits on th1 = 0 to about 1e-12 rad);
#   - the twin's parting time t*: a twin started with th1 + 1e-4 rad, t* = first time the 4-D gap reaches 0.1 (-1 = not within the run).
# Motions:
#   panel motions: for E = 5, 15, 25, 35 J one kick and one release, 300 s each (the pictures show the first 40 s);
#     kick    = (0, 0, p1, p2) with spin/fold angle phi = 40 deg:  X = sqrt(E) cos phi, Y = sqrt(E) sin phi, K = X^2 + Y^2 = E;
#     release = (th1, th2, 0, 0) on the rim U = E, along the ray at 35 deg from the th1 axis in the (th1, th2) plane.
#   strobe motions at E = 25 J, 300 s each: 8 kicks with phi = 22.5 + 45 k deg (k = 0..7);
#     8 releases on the rim branch th1 > 0 at th2 = 0, pi/7, ..., pi  (th1 = arccos(1 - (E - U2 (1 - cos th2)) / U1)).
#   portrait at E = 25 J, 300 s each: 16 x 7 = 112 starts on the strobe plane itself (th1 = 0, omega1 < 0), th2 = -pi + (k + 1/2) pi/8,
#     p2 = f * p2max(th2), f = -0.85 .. 0.85 in 7 steps, p2max(th2) = sqrt(2 B (E - U2 (1 - cos th2))); p1 from the energy, omega1 < 0 branch.
#   island: 6 kicks of 25 J with omega1 < 0 and p2 = 2.15 .. 2.70 kg m^2/s (they sit at th2 = 0 on the strobe plane), 300 s each,
#     because the portrait shows a regular island crossing the kick line there.
#   kickline: 161 kicks of 25 J with omega1 < 0, p2 evenly over (-sqrt(2 B E), sqrt(2 B E)), 300 s each. A kick with omega1 > 0 is the mirror
#     image (th, p) -> (-th, -p) of the kick (-p1, -p2), which has omega1 < 0 and moves the same way mirrored, so this line covers all 25 J kicks.
#   long: the 8 panel motions again for 3000 s (strobe dots only kept), to check the regular/chaotic call with about ten times more dots.
#   python3 shells_compute.py   -> scratchpad/plots/C-shells-3d/shells_data.npz and shells_runs.json
import os, json, math, time
import numpy as np
from numba import njit

SCR = '/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad'
OUT = os.path.join(SCR, 'plots', 'C-shells-3d'); os.makedirs(OUT, exist_ok=True)
A, B, C, U1, U2 = 4 / 3, 1 / 3, 1 / 2, 14.7, 4.9
H = 1 / 2400
AX, AY = math.sqrt(3) / 4, math.sqrt(3 / 7) / 4

@njit(cache=False)
def deriv(s):
    a, b, p, q = s[0], s[1], s[2], s[3]
    d = a - b; c = math.cos(d); sn = math.sin(d); det = A * B - C * C * c * c
    w1 = (B * p - C * c * q) / det; w2 = (A * q - C * c * p) / det; e = C * w1 * w2 * sn
    o = np.empty(4); o[0] = w1; o[1] = w2; o[2] = -e - U1 * math.sin(a); o[3] = e - U2 * math.sin(b)
    return o

@njit(cache=False)
def rk4(s, h):
    k1 = deriv(s); k2 = deriv(s + h / 2 * k1); k3 = deriv(s + h / 2 * k2); k4 = deriv(s + h * k3)
    return s + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)

@njit(cache=False)
def energy(s):
    a, b, p, q = s[0], s[1], s[2], s[3]
    c = math.cos(a - b); det = A * B - (C * c) ** 2
    return 0.5 * (B * p * p - 2 * C * c * p * q + A * q * q) / det + U1 * (1 - math.cos(a)) + U2 * (1 - math.cos(b))

@njit(cache=False)
def wrap(x):
    return x - 2 * math.pi * math.floor((x + math.pi) / (2 * math.pi))

@njit(cache=False)
def run(s0, T, h, rec, eps, thr, maxc):
    n = int(round(T / h)); nrec = n // rec + 1
    path = np.empty((nrec, 4)); err = np.empty(nrec)
    cross = np.empty((maxc, 5)); nc = 0                   # t, th1 (wrapped, ~0), th2 (wrapped), p1, p2
    s = s0.copy(); z = s0.copy(); z[0] += eps
    E0 = energy(s0); emax = 0.0; tstar = -1.0
    path[0] = s; err[0] = 0.0; j = 1
    for k in range(n):
        prev0 = s[0]
        s = rk4(s, h)
        de = abs(energy(s) - E0)
        if de > emax: emax = de
        if tstar < 0:
            z = rk4(z, h)
            g = math.sqrt((z[0] - s[0]) ** 2 + (z[1] - s[1]) ** 2 + (z[2] - s[2]) ** 2 + (z[3] - s[3]) ** 2)
            if g >= thr: tstar = (k + 1) * h
        wp = wrap(prev0); wn = wrap(s[0])
        if wp > 0 and wn <= 0 and wp - wn < 1.0 and nc < maxc:
            q = s.copy(); tq = (k + 1) * h
            for it in range(3):                            # Newton on th1 = 0 using the integrator itself
                w1 = deriv(q)[0]; dt = -wrap(q[0]) / w1; q = rk4(q, dt); tq += dt
            if deriv(q)[0] < 0:
                cross[nc, 0] = tq; cross[nc, 1] = wrap(q[0]); cross[nc, 2] = wrap(q[1]); cross[nc, 3] = q[2]; cross[nc, 4] = q[3]; nc += 1
        if (k + 1) % rec == 0 and j < nrec:
            path[j] = s; err[j] = de; j += 1
    return path[:j], err[:j], cross[:nc], emax, tstar

def kick(E, phi_deg):
    X = math.sqrt(E) * math.cos(math.radians(phi_deg)); Y = math.sqrt(E) * math.sin(math.radians(phi_deg))
    p1 = (11 * X / AX - Y / AY) / 16; p2 = (5 * X / AX + Y / AY) / 16
    return np.array([0.0, 0.0, p1, p2])

def U(t1, t2): return U1 * (1 - np.cos(t1)) + U2 * (1 - np.cos(t2))

def release_ray(E, ang_deg):                               # first point along the ray from (0, 0) where U = E
    ca, sa = math.cos(math.radians(ang_deg)), math.sin(math.radians(ang_deg))
    mmax = math.pi / max(abs(ca), abs(sa)); lo, hi = 0.0, mmax
    assert U(hi * ca, hi * sa) > E
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if U(m * ca, m * sa) < E else (lo, m)
    return np.array([lo * ca, lo * sa, 0.0, 0.0])

def section_start(E, th2, p2):                             # a state on th1 = 0 with omega1 < 0 (the strobe plane) of energy E
    c = math.cos(th2); det = A * B - (C * c) ** 2; Uv = U2 * (1 - c)
    disc = (C * c * p2) ** 2 - B * (A * p2 * p2 - 2 * det * (E - Uv)); assert disc >= 0
    return np.array([0.0, th2, (C * c * p2 - math.sqrt(disc)) / B, p2])

def release_th2(E, th2):
    return np.array([math.acos(1 - (E - U2 * (1 - math.cos(th2))) / U1), th2, 0.0, 0.0])

if __name__ == '__main__':
    T_RUN, REC, EPS, THR, MAXC = 300.0, 20, 1e-4, 0.1, 4000
    runs = []
    for E in (5.0, 15.0, 25.0, 35.0):
        runs.append(dict(group='panel', family='kick', E=E, s0=kick(E, 40.0), label=f'kick, phi = 40 deg'))
        runs.append(dict(group='panel', family='release', E=E, s0=release_ray(E, 35.0), label='release, ray at 35 deg'))
    for k in range(8):
        ph = 22.5 + 45 * k
        runs.append(dict(group='strobe', family='kick', E=25.0, s0=kick(25.0, ph), label=f'kick, phi = {ph:g} deg'))
    for k in range(8):
        t2 = math.pi * k / 7
        runs.append(dict(group='strobe', family='release', E=25.0, s0=release_th2(25.0, t2), label=f'release, th2 = {t2:.3f} rad'))
    for k in range(16):                                    # portrait of the whole 25 J strobe plane: 16 x 7 starts spread over it
        t2 = -math.pi + (k + 0.5) * 2 * math.pi / 16; pm = math.sqrt(2 * B * (25.0 - U2 * (1 - math.cos(t2))))
        for f in np.linspace(-0.85, 0.85, 7):
            runs.append(dict(group='portrait', family='section', E=25.0, s0=section_start(25.0, t2, f * pm), label=f'section start th2 = {t2:.3f} rad, p2 = {f:+.2f} of max'))
    for E in (5.0, 15.0, 25.0, 35.0):                      # the panel motions again, 3000 s, only to check the classification with ~10x more dots
        runs.append(dict(group='long', family='kick', E=E, s0=kick(E, 40.0), label='kick, phi = 40 deg, 3000 s'))
        runs.append(dict(group='long', family='release', E=E, s0=release_ray(E, 35.0), label='release, ray at 35 deg, 3000 s'))
    for p2 in np.linspace(2.15, 2.70, 6):                # 25 J kicks on the kick line where it crosses the regular island seen in the portrait
        runs.append(dict(group='island', family='kick', E=25.0, s0=section_start(25.0, 0.0, float(p2)), label=f'kick, p2 = {p2:.2f} kg m2/s'))
    pm = math.sqrt(2 * B * 25.0)                           # every 25 J kick, up to its mirror image (th, p) -> (-th, -p): the line th2 = 0 of the plane
    for f in np.linspace(-1, 1, 163)[1:-1]:
        runs.append(dict(group='kickline', family='kick', E=25.0, s0=section_start(25.0, 0.0, float(f * pm)), label=f'kick on the strobe line, p2 = {f * pm:+.3f}'))
    t0 = time.time(); run(runs[0]['s0'], 1.0, H, REC, EPS, THR, MAXC); print('compiled', round(time.time() - t0, 1), 's')
    data = {}; meta = []
    for i, r in enumerate(runs):
        t0 = time.time()
        path, err, cross, emax, tstar = run(r['s0'], T_RUN * (10 if r['group'] == 'long' else 1), H,
                                          REC if r['group'] in ('panel', 'strobe', 'island') else 2400, EPS, THR, MAXC)
        E_start = energy(r['s0'])
        data[f'path{i}'] = path.astype(np.float32); data[f'err{i}'] = err.astype(np.float32); data[f'cross{i}'] = cross
        m = dict(i=i, group=r['group'], family=r['family'], E_target=r['E'], E_start=E_start, start=[float(v) for v in r['s0']], label=r['label'],
                 n_strobe=int(len(cross)), energy_drift_max_J=emax, energy_drift_rel=emax / r['E'], t_star_s=tstar, cpu_s=round(time.time() - t0, 2))
        meta.append(m); print(json.dumps(m))
    np.savez_compressed(os.path.join(OUT, 'shells_data.npz'), **data)
    json.dump(dict(h_s=H, T_run_s=T_RUN, rec_steps=REC, twin_eps_rad=EPS, gap_threshold=THR, runs=meta), open(os.path.join(OUT, 'shells_runs.json'), 'w'), indent=1)
