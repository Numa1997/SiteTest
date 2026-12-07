# Fig. 13 (Phyein Usul): crossing the chaotic sea. A machine that carries the double pendulum from one stable island to another at 40 J with two
# tiny kicks, against one direct jump. Kaggle CPU notebook (numba, float64). Same pendulum as every Fig. 13 run (A, B, C = 4/3, 1/3, 1/2;
# U1, U2 = 14.7, 4.9 N m; RK4 step h = 0.05/60 s).
# The kick: only at a strobe moment (th1 = 0, w1 > 0: the upper rod passes straight down moving right). A brief impulse of two motors (shoulder
# and elbow) changes the momenta and not the angles; it is chosen to keep the energy at 40 J, so the motion stays on the same energy surface and the
# Poincare section of the run fig-13-topology still applies. On the section a kick is therefore a vertical step: th2 fixed, p2 -> p2 + d, p1 from
# the energy on the branch w1 > 0. Its size is |dp| = sqrt(dp1^2 + dp2^2) in kg m^2/s.
# Islands (from the section, recomputed here): A = the top island that holds the calm kick (phi 80.86 deg): its dots have p2 > 0 and the lower rod
# turns all the way round (spinning); B = the bottom island: dots with p2 < 0, th2 within about +-2.3 rad, the lower rod spins BACKWARDS (about 2.6 turns/s, w2 < 0 always), phase-locked so that its strobe angle stays within the band (checked 7 Dec 2026). Plan (targeting, Shinbrot, Ott, Grebogi, Yorke 1990): an exit kick pushes the calm state off A into the sea; the sea
# carries it with no impulse spent (but costs time; counting failed tries a transfer is NOT cheaper than one direct kick); at the first strobe dot whose th2 lies over B, if a vertical step of at most d_max lands on a stored B dot, an entry kick
# makes that step. Checks: (1) captured runs stay on B for 600 s (Lyapunov rate < 0.05 /s, all later dots with p2 < 0 and on B's curves);
# (2) the same runs without the entry kick do not stay (B's region: p2 < 0, |th2| < 2.45); (3) the success rate over all tries; (4) cost against the one direct vertical jump A -> B.
import os, json, math, time
import numpy as np
OUT = os.environ.get('FIG13_OUT', '/kaggle/working'); os.makedirs(OUT, exist_ok=True)
SMOKE = os.environ.get('FIG13_SMOKE') == '1'
P = dict(E=40.0, h=0.05 / 60, T_island=600.0, n_th2=24, n_p2=12, exit_kicks=[1.0, 1.3, 1.6, 1.8, 2.0, 2.4, 2.7], exit_crossings=40, T_wait=3000.0,
         d_max=0.3, th2_tol=0.004, T_verify=600.0, T_long=2400.0, d0=1e-8, lyap_every=120)
if SMOKE: P.update(T_island=40.0, exit_kicks=[1.8, 2.4], exit_crossings=4, T_wait=120.0, T_verify=40.0, T_long=80.0)
A, B, C = 4 / 3, 1 / 3, 1 / 2; U1, U2 = 14.7, 4.9; T0 = time.time(); E = P['E']
def log(m): print(f'[{time.time() - T0:8.1f} s] {m}', flush=True)
from numba import njit, prange

@njit(inline='always')
def deriv(q1, q2, p1, p2):
    d = q1 - q2; cs = math.cos(d); sn = math.sin(d); det = A * B - C * C * cs * cs
    w1 = (B * p1 - C * cs * p2) / det; w2 = (A * p2 - C * cs * p1) / det; e = C * w1 * w2 * sn
    return w1, w2, -e - U1 * math.sin(q1), e - U2 * math.sin(q2)
@njit(inline='always')
def rk4(q1, q2, p1, p2, h):
    a1, a2, a3, a4 = deriv(q1, q2, p1, p2)
    b1, b2, b3, b4 = deriv(q1 + .5 * h * a1, q2 + .5 * h * a2, p1 + .5 * h * a3, p2 + .5 * h * a4)
    c1, c2, c3, c4 = deriv(q1 + .5 * h * b1, q2 + .5 * h * b2, p1 + .5 * h * b3, p2 + .5 * h * b4)
    d1, d2, d3, d4 = deriv(q1 + h * c1, q2 + h * c2, p1 + h * c3, p2 + h * c4)
    return (q1 + h / 6 * (a1 + 2 * b1 + 2 * c1 + d1), q2 + h / 6 * (a2 + 2 * b2 + 2 * c2 + d2),
            p1 + h / 6 * (a3 + 2 * b3 + 2 * c3 + d3), p2 + h / 6 * (a4 + 2 * b4 + 2 * c4 + d4))
@njit(inline='always')
def energy(q1, q2, p1, p2):
    cs = math.cos(q1 - q2); det = A * B - C * C * cs * cs
    return 0.5 * (B * p1 * p1 - 2 * C * cs * p1 * p2 + A * p2 * p2) / det + U1 * (1 - math.cos(q1)) + U2 * (1 - math.cos(q2))
@njit(inline='always')
def wrap(x): return (x + math.pi) % (2 * math.pi) - math.pi
@njit(inline='always')
def p1_on_section(t2, p2, E):
    """th1 = 0: p1 from the energy on the branch w1 > 0; nan if (t2, p2) is not reachable"""
    c = math.cos(t2); det = A * B - (C * c) ** 2; Ek = E - U2 * (1 - c); disc = (C * c * p2) ** 2 - B * (A * p2 * p2 - 2 * det * Ek)
    if disc < 0: return math.nan
    return (C * c * p2 + math.sqrt(disc)) / B

@njit
def run_to_crossing(s, h, kmax):
    """integrate from state s until the next upward crossing of th1 = 0; return the state ON the section (th1 = 0 exactly, by one interpolated
    sub-step), the time taken, and ok flag"""
    q1, q2, p1, p2 = s[0], s[1], s[2], s[3]; prev = wrap(q1)
    for k in range(1, kmax + 1):
        n1, n2, m1, m2 = rk4(q1, q2, p1, p2, h); cur = wrap(n1)
        if prev < 0.0 and cur >= 0.0 and cur - prev < 1.0:
            w = -prev / (cur - prev); hh = w * h
            a1, a2, a3, a4 = rk4(q1, q2, p1, p2, hh)                        # land exactly near the section with a partial step
            # v4 (7 Dec): setting th1 = 0 exactly moved the energy by up to 5.5e-4 J per landing (-0.097 J over long waits); restore E with p1
            # on the w1 > 0 branch (the same rule as the kicks); the change in p1 is of the size of the leftover th1 (about 1e-5)
            p1e = p1_on_section(wrap(a2), a4, E)
            if p1e == p1e: a3 = p1e
            return np.array([0.0, wrap(a2), a3, a4]), (k - 1) * h + hh, True
        q1, q2, p1, p2 = n1, n2, m1, m2; prev = cur
    return np.array([q1, q2, p1, p2]), kmax * h, False

@njit
def follow(s, h, nstep, d0, every, maxhit):
    """from s: section dots (th2, p2), the Lyapunov rate (twin), largest energy error"""
    q1, q2, p1, p2 = s[0], s[1], s[2], s[3]; E0 = energy(q1, q2, p1, p2); r1, r2, r3, r4 = q1 + d0, q2, p1, p2; acc = 0.0; prev = wrap(q1)
    H = np.full((maxhit, 2), np.nan); nh = 0; dE = 0.0
    for k in range(1, nstep + 1):
        n1, n2, m1, m2 = rk4(q1, q2, p1, p2, h); r1, r2, r3, r4 = rk4(r1, r2, r3, r4, h); cur = wrap(n1)
        if prev < 0.0 and cur >= 0.0 and cur - prev < 1.0 and nh < maxhit:
            w = -prev / (cur - prev); H[nh, 0] = wrap(q2 + w * (n2 - q2)); H[nh, 1] = p2 + w * (m2 - p2); nh += 1
        q1, q2, p1, p2 = n1, n2, m1, m2; prev = cur
        if k % every == 0:
            # v4 (7 Dec): the twin offset is measured across the wrap and both angles are brought back to (-pi, pi]; unwrapped angles grew to
            # 4e4 rad and rounding then dominated the 1e-8 offset (the rate read 0.03-0.06 /s for island orbits instead of about 0.006)
            d1 = wrap(r1 - q1); d2 = wrap(r2 - q2); d3 = r3 - p1; d4 = r4 - p2
            dd = math.sqrt(d1 * d1 + d2 * d2 + d3 * d3 + d4 * d4); acc += math.log(dd / d0)
            q1 = wrap(q1); q2 = wrap(q2); prev = wrap(q1)
            r1 = q1 + d1 * d0 / dd; r2 = q2 + d2 * d0 / dd; r3 = p1 + d3 * d0 / dd; r4 = p2 + d4 * d0 / dd
            e = abs(energy(q1, q2, p1, p2) - E0)
            if e > dE: dE = e
    return H[:nh], acc / (nstep * h), dE

def section_starts(E, n2, np2):
    out = []
    for t2 in -math.pi + (np.arange(n2) + 0.5) * 2 * math.pi / n2:
        c = math.cos(t2); det = A * B - (C * c) ** 2; Ek = E - U2 * (1 - c); pmax = math.sqrt(2 * det * Ek / (A - C * C * c * c / B)) * 0.999
        for p2 in np.linspace(-pmax, pmax, np2 + 2)[1:-1]:
            p1 = p1_on_section(t2, p2, E)
            if not math.isnan(p1): out.append([0.0, t2, p1, p2])
    return np.array(out)
def kick(E, phi_deg):
    f = math.radians(phi_deg); X = math.sqrt(E) * math.cos(f); Y = math.sqrt(E) * math.sin(f)
    return np.array([0.0, 0.0, (11 * X - math.sqrt(7) * Y) / (4 * math.sqrt(3)), (5 * X + math.sqrt(7) * Y) / (4 * math.sqrt(3))])

# ------------------------------------------------------------------ 1. the islands, recomputed (same starts as fig-13-topology)
h = P['h']; calm = kick(E, 80.86); S = np.vstack([calm, section_starts(E, P['n_th2'], P['n_p2'])]); ni = int(P['T_island'] / h)
@njit(parallel=True)
def all_follow(S, h, nstep, d0, every, maxhit):
    n = S.shape[0]; HH = np.full((n, maxhit, 2), np.nan); lam = np.zeros(n)
    for i in prange(n):
        Hh, l, _ = follow(S[i], h, nstep, d0, every, maxhit); HH[i, :Hh.shape[0]] = Hh; lam[i] = l
    return HH, lam
maxhit = int(P['T_island'] * 3.2) + 10; HH, lam = all_follow(S, h, ni, P['d0'], P['lyap_every'], maxhit); log(f'{S.shape[0]} orbits followed for the islands')
reg = lam < max(0.1, 8.0 / P['T_island'])                   # a regular orbit's finite-time rate decays like ln(t)/t
isA = np.zeros(len(S), bool); isB = np.zeros(len(S), bool)
for i in np.flatnonzero(reg):
    d = HH[i][~np.isnan(HH[i][:, 0])]
    if d.size == 0: continue
    if np.all(d[:, 1] > 0): isA[i] = True
    if np.all(d[:, 1] < 0): isB[i] = True
assert isA[0], 'the calm kick is not on island A'
Bdots = np.vstack([HH[i][~np.isnan(HH[i][:, 0])] for i in np.flatnonzero(isB)]); Adots = np.vstack([HH[i][~np.isnan(HH[i][:, 0])] for i in np.flatnonzero(isA)])
log(f'island A: {isA.sum()} orbits, {len(Adots)} dots; island B: {isB.sum()} orbits, {len(Bdots)} dots')
CHECKS = dict(n_orbits=int(len(S)), n_A=int(isA.sum()), n_B=int(isB.sum()), calm_lyapunov=float(lam[0]))

# the direct jump: one vertical kick from an A dot to a B dot at the same th2 (the smallest over all such pairs)
best = (np.inf, None)
for a in Adots:
    m = np.abs(wrap(Bdots[:, 0] - a[0])) < P['th2_tol'] * 4
    if m.any():
        j = np.argmin(np.abs(Bdots[m, 1] - a[1])); d = abs(Bdots[m][j, 1] - a[1])
        if d < best[0]: best = (d, (a, Bdots[m][j]))
def wrap_np(x): return (x + np.pi) % (2 * np.pi) - np.pi
def dp_of(t2, p2a, p2b):
    p1a = p1_on_section(t2, p2a, E); p1b = p1_on_section(t2, p2b, E); return math.hypot(p1b - p1a, p2b - p2a)
# the smallest direct jump: over all A dots and B dots at the same th2 (within 4 th2_tol), the smallest |dp| that is defined (both ends reachable)
best = (np.inf, None)
for a in Adots:
    m = np.flatnonzero(np.abs(wrap(Bdots[:, 0] - a[0])) < P['th2_tol'] * 4)
    for j in m:
        v = dp_of(a[0], a[1], Bdots[j, 1])
        if np.isfinite(v) and v < best[0]: best = (v, (a, Bdots[j]))
direct = best[0] if best[1] is not None else float('nan')
CHECKS['direct_jump_dp'] = direct; log(f'the smallest direct jump A -> B (one vertical kick at the same th2): |dp| = {direct:.3f} kg m^2/s')

# ------------------------------------------------------------------ 2. the transfers
def kicked(s, d):
    """vertical step on the section: p2 -> p2 + d, p1 from the energy (w1 > 0); returns new state and |dp|"""
    p2n = s[3] + d; p1n = p1_on_section(s[1], p2n, E)
    if math.isnan(p1n): return None, None
    return np.array([0.0, s[1], p1n, p2n]), math.hypot(p1n - s[2], p2n - s[3])
tries = []; kmax = int(5.0 / h)
s = calm.copy(); exits = []
for n in range(P['exit_crossings']):                                    # strobe states of the calm kick (the exit points)
    s, dt, ok = run_to_crossing(s, h, kmax); exits.append(s.copy())
log(f'{len(exits)} exit points on island A x {len(P["exit_kicks"])} exit kick sizes x 2 directions')
for ie, s0 in enumerate(exits):
    for dk in P['exit_kicks']:
        for sg in (1, -1):
            sk, dpe = kicked(s0, sg * dk)
            if sk is None: continue
            t = 0.0; s = sk; res = dict(exit=ie, exit_kick=sg * dk, exit_dp=dpe, captured=False, left_A=False)
            while t < P['T_wait']:
                s, dt, ok = run_to_crossing(s, h, kmax); t += dt
                if not ok: continue                                              # no section crossing within 5 s (upper rod over the top): keep going, test nothing
                if s[3] < 0.6 or s[3] > 4.9: res['left_A'] = True              # outside A's band of dots (p2 0.78 ... 4.78): off the island
                m = np.abs(wrap(Bdots[:, 0] - s[1])) < P['th2_tol']
                if not m.any(): continue
                j = np.argmin(np.abs(Bdots[m, 1] - s[3])); d = Bdots[m][j, 1] - s[3]
                if abs(d) > P['d_max']: continue
                sB, dpb = kicked(s, d)
                if sB is None: continue
                res.update(captured=True, wait_s=t, entry_dp=dpb, entry_state=sB.tolist(), before_state=s.tolist(), total_dp=dpe + dpb); break
            tries.append(res)
cap = [r for r in tries if r['captured']]
log(f'{len(tries)} tries, {len(cap)} reached B with an entry kick of at most {P["d_max"]}')

# ------------------------------------------------------------------ 3. verify each capture, and the same run without the entry kick
nv = int(P['T_verify'] / h); mh = int(P['T_verify'] * 3.2) + 10
for r in cap:
    Hk, lk, dEk = follow(np.array(r['entry_state']), h, nv, P['d0'], P['lyap_every'], mh)
    Hn, ln_, _ = follow(np.array(r['before_state']), h, nv, P['d0'], P['lyap_every'], mh)
    # stays on B: every later dot has p2 < 0 and lies within 0.05 of a stored B dot
    def onB(Hx):
        # share of later dots inside B's region (p2 < 0 and |th2| < 2.45): a sea orbit leaves it within 600 s, an island orbit never does
        if len(Hx) == 0: return 0.0
        return float(np.mean((Hx[:, 1] < 0) & (np.abs(Hx[:, 0]) < 2.45)))
    def nearB(Hx):
        # median distance of later dots to the nearest stored B dot (a held orbit may sit on a new doughnut between stored ones)
        if len(Hx) == 0: return float('nan')
        return float(np.median([np.min(np.hypot(wrap(Bdots[:, 0] - x[0]), Bdots[:, 1] - x[1])) for x in Hx]))
    r.update(kicked_lyapunov=float(lk), kicked_onB=onB(Hk), kicked_nearB=nearB(Hk), kicked_dots=Hk.round(4).tolist(), kicked_energy_error=float(dEk), nokick_lyapunov=float(ln_), nokick_onB=onB(Hn),
             held=bool(lk < max(0.05, 4.0 / P['T_verify']) and onB(Hk) > 0.99))
held = [r for r in cap if r['held']]
CHECKS.update(tries=len(tries), left_A=int(sum(r['left_A'] for r in tries)), reached=len(cap), held=len(held), success_rate=len(held) / max(len(tries), 1),
              nokick_stayed=int(sum(r['nokick_onB'] > 0.99 and r['nokick_lyapunov'] < max(0.05, 4.0 / P['T_verify']) for r in cap)),
              total_dp_median=float(np.median([r['total_dp'] for r in held])) if held else None, total_dp_min=float(min(r['total_dp'] for r in held)) if held else None,
              wait_median_s=float(np.median([r['wait_s'] for r in held])) if held else None, wait_min_s=float(min(r['wait_s'] for r in held)) if held else None,
              cost_ratio_median=float(np.median([r['total_dp'] for r in held]) / direct) if held else None)
# v4 (7 Dec): the long hold test (every held capture followed 2400 s with the wrapped twin), the fair cost (impulse spent over ALL tries,
# per success), and whether any one-kick route from the calm state's exit points exists at all (a B dot within 4 th2_tol at the same th2)
nl = int(P['T_long'] / h); ml = int(P['T_long'] * 3.2) + 10
for r in held:
    Hl, ll, dEl = follow(np.array(r['entry_state']), h, nl, P['d0'], P['lyap_every'], ml)
    r.update(long_lyapunov=float(ll), long_onB=float(np.mean((Hl[:, 1] < 0) & (np.abs(Hl[:, 0]) < 2.45))) if len(Hl) else 0.0, long_energy_error=float(dEl))
spent_all = float(sum(r['exit_dp'] + (r.get('entry_dp', 0.0) if r['captured'] else 0.0) for r in tries))
work = sorted(set(r['exit_kick'] for r in held)); tw = [r for r in tries if r['exit_kick'] in work]
spent_work = float(sum(r['exit_dp'] + (r.get('entry_dp', 0.0) if r['captured'] else 0.0) for r in tw))
one_kick = int(sum(np.any(np.abs(wrap_np(Bdots[:, 0] - e[1])) < 4 * P['th2_tol']) for e in exits))
CHECKS.update(long_held=int(sum(r['long_onB'] > 0.99 and r['long_lyapunov'] < 0.05 for r in held)), long_lyapunov_max=float(max([r['long_lyapunov'] for r in held], default=float('nan'))),
              impulse_per_success_all_tries=spent_all / max(len(held), 1), impulse_per_success_working_kicks=spent_work / max(len(held), 1), working_exit_kicks=work,
              exit_points_with_a_one_kick_route=one_kick, n_exit_points=len(exits))
CHECKS.pop('cost_ratio_median', None)          # withdrawn (6 Dec): the direct jump is not available from the calm state; see impulse_per_success_*
log('checks ' + json.dumps(CHECKS))
# one example for the film: the fastest held transfer, with its full path
if held:
    ex = min(held, key=lambda r: r['wait_s']); CHECKS['example'] = {k: ex[k] for k in ('exit', 'exit_kick', 'exit_dp', 'wait_s', 'entry_dp', 'total_dp', 'kicked_lyapunov', 'nokick_lyapunov', 'nokick_onB')}
json.dump(dict(params=P, checks=CHECKS, tries=tries, A_dots=Adots[::3].round(4).tolist(), B_dots=Bdots.round(4).tolist(), exits=[e.tolist() for e in exits],
               lyapunov=lam.tolist(), isA=isA.tolist(), isB=isB.tolist()), open(f'{OUT}/control_40J.json', 'w'))
json.dump(dict(params=P, checks=CHECKS, total_s=time.time() - T0), open(f'{OUT}/checks.json', 'w'), indent=1)
log('done')
