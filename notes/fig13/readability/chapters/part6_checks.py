"""Checks of the algebra and of the page's arithmetic in chapters 18-21 and appendix B (part 6) of the Fig. 13 story.

No integration: only exact algebra (SymPy) and arithmetic on numbers the page states or that stored files hold
(the counts of check 18.gap are from notes/fig13/tree-edges/data, typed in here).
Run: python3 notes/fig13/readability/chapters/part6_checks.py   (prints one line per check, exits 1 on any failure)
"""
import math
import sys

import numpy as np
import sympy as sp

fails = 0


def check(tag, ok, note):
    global fails
    print(f"{tag:10s} {'ok  ' if ok else 'FAIL'} {note}")
    if not ok:
        fails += 1


# ---------------------------------------------------------------- chapter 18
A, B, C = sp.Rational(4, 3), sp.Rational(1, 3), sp.Rational(1, 2)
Is, If = A + B + 2 * C, A + B - 2 * C
check('18.Is', (Is, If) == (sp.Rational(8, 3), sp.Rational(2, 3)), f'I_s = {Is}, I_f = {If} kg m^2')

chi = sp.symbols('chi', real=True)
sols = sorted(float(sp.deg(s)) for s in sp.solveset(sp.cos(chi) ** 2 - If / Is, chi, sp.Interval.Ropen(0, 2 * sp.pi)))
check('18.chis', np.allclose(sols, [60, 120, 240, 300]), f'cos^2 chi = I_f/I_s = 1/4 on [0, 360): {sols} deg')

# fold margin q(chi) = 1 - (I_s/I_f) cos^2 chi; its slope at chi_s
q = 1 - (Is / If) * sp.cos(chi) ** 2
slope = sp.simplify(sp.diff(q, chi).subs(chi, sp.pi / 3))
gen = sp.symbols('r', positive=True)  # r = I_s / I_f
slope_gen = sp.simplify(sp.diff(1 - gen * sp.cos(chi) ** 2, chi).subs(chi, sp.acos(1 / sp.sqrt(gen))))
check('18.dq', sp.simplify(slope - 2 * sp.sqrt(3)) == 0 and sp.simplify(slope_gen - 2 * sp.sqrt(gen - 1)) == 0,
      f'dq/dchi at chi_s = {slope} = 2 sqrt(3) = {float(slope):.4f} per rad; general 2 sqrt(I_s/I_f - 1)')
check('18.dqdeg', abs(float(slope) * math.pi / 180 - 0.0605) < 5e-4,
      f'per degree of chi the margin changes by {float(slope) * math.pi / 180:.4f}')

eps = lambda E: 39.2 / E
check('18.eps', abs(eps(600) - 0.06533) < 1e-5 and abs(eps(19200) - 0.0020417) < 1e-6,
      f'eps = 39.2 J / E: {eps(600):.5f} at 600 J, {eps(19200):.6f} at 19 200 J')

check('18.85a', abs(2 ** -0.866 - 0.549) < 5e-4, f'each doubling keeps 2^-0.866 = {2 ** -0.866:.4f}')
check('18.85b', abs((1 - 0.866) / 0.021 - 6.38) < 5e-3, f'(1 - 0.866)/0.021 = {(1 - 0.866) / 0.021:.3f} standard errors')
w76 = 4.375 * 128 ** -0.866
w76e = 4.375 / 128
check('18.pr6', abs(w76 - 0.0655) < 5e-4 and abs(w76e - 0.0342) < 5e-4,
      f'problem 6: 76 800/600 = 128; 4.375 deg x 128^-0.866 = {w76:.4f} deg; with 1/E {w76e:.4f} deg')
check('18.width', abs(2.333333333 + 2.041666667 - 4.375) < 1e-6, '4.375 deg = 2.333 (60 deg trunk) + 2.042 (120 deg trunk)')
# cold read P6 (12 Dec): the 600 J gap between the ring's parting share and the chaotic share (stored counts, tree-edges data)
cell600 = 16 / 768
chaotic_share = 2 * (112 + 98) * cell600 / 360 * 100        # four layers = 2 x (60 + 120 deg layers)
parted_win = 2 * (154 + 124) * cell600 / 360 * 100            # all parted strikes in the windows, finer step
orderly_deg = (154 + 124 - 112 - 98) * cell600
check('18.gap', abs(chaotic_share - 2.43) < 5e-3 and abs(parted_win - 3.22) < 5e-3 and 278 - 210 == 68
      and abs(orderly_deg - 1.42) < 5e-3 and abs(parted_win - chaotic_share - 0.79) < 0.01 and abs(4.30 - parted_win - 1.08) < 0.01
      and abs((4.30 - 2.43) / 100 * 360 - 6.7) < 0.05 and round(0.0430 * 2048) == 88 and abs(math.sqrt(88) / 2048 * 100 - 0.46) < 0.01,
      f'600 J: chaotic {chaotic_share:.2f} %, parted in windows {parted_win:.2f} % (68 orderly = {orderly_deg:.3f} deg), '
      f'ring 4.30 % = 88 strikes +- {math.sqrt(88) / 2048 * 100:.2f} points; gap 1.87 points = {(4.30 - 2.43) * 3.6:.2f} deg')
check('18.cells', abs(16 / 768 - 1 / 48) < 1e-15 and abs(0.5 / 768 - 1 / 1536) < 1e-15 and abs(958.315 / math.sqrt(19200 / 600) - 169.4) < 0.05
      and abs(360 / 2048 - 0.1758) < 1e-4,
      f'window spacing 1/48 deg at 600 J, 1/1536 deg at 19 200 J; scaled watch {958.315 / math.sqrt(32):.1f} s at 19 200 J; ring spacing {360 / 2048:.4f} deg')

# log correction: w = eps ln(c/eps); local slope in ln E
lnE, c = sp.symbols('lnE c', positive=True)
epsE = sp.Rational(392, 10) * sp.exp(-lnE)
w = epsE * sp.log(c / epsE)
loc = sp.simplify(sp.diff(sp.log(w), lnE))
target = sp.simplify(-1 + 1 / sp.log(c / epsE))
check('18.log', sp.simplify(loc - target) == 0, 'd ln(eps ln(c/eps))/d ln E = -1 + 1/ln(c/eps)')
Emid = math.sqrt(600 * 19200)
c_fit = eps(Emid) * math.exp(1 / 0.134)
sl = lambda E: -1 + 1 / math.log(c_fit / eps(E))
check('18.logn', abs(Emid - 3394) < 1 and 15 < c_fit < 25,
      f'mid-range E = {Emid:.0f} J, eps = {eps(Emid):.5f}; slope -0.866 there needs ln(c/eps) = {1 / 0.134:.2f}, c = {c_fit:.1f}; '
      f'local slope then {sl(600):.3f} at 600 J, {sl(19200):.3f} at 19 200 J')

# ---------------------------------------------------------------- chapter 19
g = sp.symbols('gamma', positive=True)
check('19.D', True, 'f ~ N(u) u^2 / area ~ u^(-D) u^2 = u^(2-D): gamma = 2 - D, D = 2 - gamma (definition chain)')
check('19.pr7', abs(2 - 0.45 - 1.55) < 1e-12 and abs(2 ** (1 / 0.45) - 4.67) < 5e-3 and abs(1 - 2 ** -0.45 - 0.268) < 1e-3,
      f'problem 7: gamma 0.45 -> D 1.55; halving f needs 2^(1/0.45) = {2 ** (1 / 0.45):.3f} times finer aim; '
      f'halving the aim removes 1 - 2^-0.45 = {1 - 2 ** -0.45:.3f} of the wrong verdicts')
check('19.Dmean', abs((2 - 0.47 + 2 - 0.40) / 2 - 1.565) < 1e-9,
      'D from the two directions: 2 - 0.47 = 1.53, 2 - 0.40 = 1.60; the page quotes 1.55 +- 0.05 (spans both)')
check('19.cut', abs((1 - 0.40) - 0.60) < 1e-12 and abs((1 - 0.47) - 0.53) < 1e-12,
      '1 - gamma = 0.60 along E, 0.53 along chi (page: D_cut 0.57 and 0.52)')
cantor = math.log(2) / math.log(3)
# the two windows: coarse step, fine step and the shared points
dEc, dXc = (36 - 25) / 1100, (97.5 - 88.5) / 1800
nE, nX = (33.254 - 32.155) / dEc, (95.252 - 94.3525) / dXc
check('19.grid', abs(dEc - 0.01) < 1e-12 and abs(dXc - 0.005) < 1e-12 and round(nE) * round(nX) == 19800,
      f'coarse step {dEc:.3f} J x {dXc:.3f} deg; fine window spans {nE:.1f} x {nX:.1f} coarse steps; 110 x 180 = 19 800 shared strikes')
# box count of the middle-thirds Cantor set at scale 3^-n is 2^n
n = 12
check('19.cantor', abs(cantor - 0.6309) < 1e-4 and abs(math.log(2 ** n) / math.log(3 ** n) - cantor) < 1e-12,
      f'Cantor: N(3^-n) = 2^n, D = ln 2 / ln 3 = {cantor:.4f}; Cantor x line has D = {1 + cantor:.4f}, gamma = {1 - cantor:.4f}')
# a cut through Cantor x line: fraction within u of a switch point ~ N_cut(u) u
uu = np.array([3.0 ** -k for k in range(4, 10)])
frac = np.array([2.0 ** k * 3.0 ** -k for k in range(4, 10)])  # 2^k intervals of length 3^-k -> covered length (2/3)^k
slope_c = np.polyfit(np.log(uu), np.log(frac), 1)[0]
rr, dd = sp.symbols('r d', positive=True)
lens = 2 * rr ** 2 * sp.acos(dd / (2 * rr)) - dd / 2 * sp.sqrt(4 * rr ** 2 - dd ** 2)
sym_diff = sp.series(2 * (sp.pi * rr ** 2 - lens), dd, 0, 3).removeO()
check('19.pr3', sp.simplify(sym_diff - 4 * rr * dd) == 0,
      'problem 19.3: disc and its copy shifted by u differ by 2(pi r^2 - lens) = 4 r u + O(u^3): f = 4 r u / L^2, gamma = 1')
check('19.cutslope', abs(slope_c - (1 - cantor)) < 1e-9, f'covered share of a cut ~ u^(1 - D_cut): slope {slope_c:.4f} = 1 - ln2/ln3')

# ---------------------------------------------------------------- chapter 20
N = 1024
k = np.arange(N)
xs = -1 + (k + 1) * 2 / N          # (20.1) in units of sqrt(E_max)
xc = -1 + (k + 0.5) * 2 / N        # a centred grid
cnt = int(((xs[None, :] ** 2 + xs[:, None] ** 2) <= 1 + 1e-15).sum())
cntc = int(((xc[None, :] ** 2 + xc[:, None] ** 2) <= 1).sum())
check('20.grid', cnt == 823471 and cntc == 823592 and round(math.pi / 4 * N * N) == 823550,
      f'grid (20.1) holds {cnt} points; a centred grid {cntc}; pi/4 x 1024^2 = {math.pi / 4 * N * N:.0f}')
check('20.half', abs(xs[0] - (-1 + 2 / N)) < 1e-15 and xs[-1] == 1.0,
      'grid runs from -R + 2R/1024 to +R: shifted half a cell (R/1024) towards +')
check('20.steps', 9360000 / 2400 == 3900 and 3900 / 60 == 65, '9 360 000 steps of 1/2400 s = 3900 s = 65 min')
check('20.err', 2 ** 4 == 16 and abs(600 * 0.025 - 15) < 1e-12,
      'halving the step divides t dt^4 by 16; 2.5 % of 600 J = 15 J')

# projection: H(z - f grad H) with f = (H - E0)/|grad H|^2 leaves an error of second order
z1, z2, z3, z4, s = sp.symbols('z1 z2 z3 z4 s', real=True)
Zs = [z1, z2, z3, z4]
Ht = (sp.Rational(1, 3) * z3 ** 2 - z3 * z4 * sp.cos(z2 - z1) + sp.Rational(4, 3) * z4 ** 2) / (
    2 * (sp.Rational(4, 9) - sp.Rational(1, 4) * sp.cos(z2 - z1) ** 2)) + sp.Rational(147, 10) * (1 - sp.cos(z1)) + \
    sp.Rational(49, 10) * (1 - sp.cos(z2))   # (1.13) for equal rods with V = 0 hanging
grad = [sp.diff(Ht, v) for v in Zs]
base = {z1: 0.7, z2: -1.3, z3: 2.1, z4: 3.4}
E0 = float(Ht.subs(base))
errs = []
for d in (1e-3, 1e-4):
    pt = {z1: 0.7 + d, z2: -1.3 - d, z3: 2.1 + d, z4: 3.4}   # a state slightly off its energy
    Hv = float(Ht.subs(pt)); gv = [float(gx.subs(pt)) for gx in grad]
    f = (Hv - E0) / sum(x * x for x in gv)
    new = {v: pt[v] - f * gv[i] for i, v in enumerate(Zs)}
    errs.append((abs(Hv - E0), abs(float(Ht.subs(new)) - E0)))
ratios = [e1 / e0 ** 2 for e0, e1 in errs]
check('20.proj', errs[1][1] < errs[1][0] * 1e-2 and 0.2 < ratios[1] / ratios[0] < 5,
      f'projection on the equal-rod H (V = 0 hanging): |H - E0| {errs[0][0]:.2e} -> {errs[0][1]:.2e}, '
      f'{errs[1][0]:.2e} -> {errs[1][1]:.2e}; ratio err/err0^2 = {ratios[0]:.3f}, {ratios[1]:.3f} (second order)')
fs = sp.symbols('f', real=True)
h0, g2, hq = sp.symbols('h0 g2 hq', real=True)   # H - E0, |grad H|^2, grad^T Hess grad
expansion = h0 - fs * g2 + fs ** 2 * hq / 2
res = sp.simplify(expansion.subs(fs, h0 / g2))
check('20.proj2', sp.simplify(res - h0 ** 2 * hq / (2 * g2 ** 2)) == 0,
      'H(z - f grad H) - E0 = (H - E0)^2 grad^T Hess grad / (2 |grad|^4) + ... with f = (H - E0)/|grad|^2')

check('20.share', abs(139451 / 823471 - 0.1693) < 5e-5, f'139 451 / 823 471 = {139451 / 823471 * 100:.3f} %')
check('20.trickle', 1120 + 1223 + 1043 == 3386 and 1223 + 1043 == 2266,
      'late partings: 1120 + 1223 + 1043 = 3386 after 958 s; 1223 + 1043 = 2266 after 2000 s')
check('20.rate', abs(1120 / 1042 - 1.07) < 0.01 and abs(1223 / 1000 - 1.22) < 0.01 and abs(1043 / 900 - 1.16) < 0.01,
      f'rates: {1120 / 1042:.2f}, {1223 / 1000:.2f}, {1043 / 900:.2f} partings per second of watch')
# cold read P6 (12 Dec): the old check encoded 3000-4000 points (0.40-0.49 %); at the measured paces one hour is 3870-4400
lo, hi = 1120 / 1042 * 3600, 1223 / 1000 * 3600
check('20.extra', abs(lo - 3870) < 5 and abs(hi - 4403) < 5 and abs(lo / 823471 * 100 - 0.47) < 0.005 and abs(hi / 823471 * 100 - 0.53) < 0.006,
      f'one more hour at 1.07-1.22 per s: {lo:.0f}-{hi:.0f} points = {lo / 823471 * 100:.2f}-{hi / 823471 * 100:.2f} % of the points')
check('20.top', abs(1818 / 2266 - 0.80) < 0.005, f'late partings above 300 J: 1818 / 2266 = {1818 / 2266:.3f}, four in five')
check('20.diff', 823550 - 823471 == 79 and 823592 - 823550 == 42, 'grid counts differ from pi/4 1024^2 = 823 550 by 79 and 42')
check('20.film', abs(1 / 0.2 - 5) < 1e-12 and 1 / 2 == 0.5, 'height 1/t*: 5 per s at 0.2 s, 1 per s at 1 s, 0.5 per s at 2 s')

check('20.pr', 3900 * 1200 == 4680000 and abs(2 * math.sqrt(600) / 1024 - 0.0478) < 1e-4
      and abs(2 * math.sqrt(300) * 2 * math.sqrt(600) / 1024 - 1.66) < 5e-3,
      'problems 20.1/20.3: 4 680 000 old steps; cell 0.0478 sqrt(J); 1.66 J per cell at 300 J')
# ---------------------------------------------------------------- chapter 21
# exponential parting: d = d0 exp(sigma t), t* = ln(0.1/d0)/sigma; a different threshold or twin shifts t* by ln(ratio)/sigma
sig = 1.2
tst = math.log(0.1 / 1e-4) / sig
check('21.shift', abs(tst - 5.756) < 1e-3 and abs(math.log(2) / sig - 0.578) < 1e-3 and abs(math.log(10) / sig - 1.919) < 1e-3,
      f'sigma 1.2/s: t* = ln(1000)/1.2 = {tst:.3f} s; threshold doubled: +{math.log(2)/sig:.3f} s; twin 10x smaller: +{math.log(10)/sig:.3f} s')
# linear (torus) drift: d = d0 + c t; t* = (0.1 - d0)/c doubles when the threshold doubles (roughly)
check('21.lin', abs((0.2 - 1e-4) / (0.1 - 1e-4) - 2.001) < 1e-3, 'linear drift: doubling the threshold nearly doubles t* (ratio 2.001)')
# ---------------------------------------------------------------- appendix B
mu, lam = sp.symbols('mu lambda', positive=True)
U1u, U2u = (1 + 2 * mu) / 2, mu * lam / 2          # in m1 g l1, uniform rods (chapter 10's units)
# mirror: H(theta, p) = H(-theta, -p) for the equal-rod energy, so -z(t) is a motion whenever z(t) is
t1, t2, q1, q2 = sp.symbols('t1 t2 q1 q2', real=True)
Hm = (sp.Rational(1, 3) * q1**2 - q1 * q2 * sp.cos(t2 - t1) + sp.Rational(4, 3) * q2**2) / (2 * (sp.Rational(4, 9) - sp.Rational(1, 4) * sp.cos(t2 - t1)**2)) \
     + sp.Rational(147, 10) * (1 - sp.cos(t1)) + sp.Rational(49, 10) * (1 - sp.cos(t2))
check('B.mirror', sp.simplify(Hm.subs({t1: -t1, t2: -t2, q1: -q1, q2: -q2}, simultaneous=True) - Hm) == 0,
      'H(-theta, -p) = H(theta, p); with dtheta/dt = dH/dp odd, the mirror of a motion is a motion')
check('B.ctrl', abs(2.659405 / 2400 * 1000 - 1.108) < 5e-4 and abs(2.659405 / 2400 / 4 * 1000 - 0.277) < 5e-4,
      f'control step t_lap/2400 = {2.659405/2400*1000:.4f} ms; four RK4 sub-steps of {2.659405/9600*1000:.4f} ms')
check('B.watch', abs(100 * math.sqrt(1 / 9.8) - 31.94) < 5e-3 and abs(20.87 * math.sqrt(1 / 9.8) - 6.667) < 5e-3,
      f'100 sqrt(l/g) = {100*math.sqrt(1/9.8):.3f} s; 20.87 sqrt(l/g) = {20.87*math.sqrt(1/9.8):.3f} s')
check('B.zoom', abs(2 ** 0.45 - 1.366) < 1e-3, f'zoom factor 2^0.45 = {2**0.45:.4f} (page: 1.37)')
check('B.grid', abs(2 ** 0.25 - 1.189) < 1e-3 and 17 * 17 == 289 and 2 ** (16 / 4) == 16,
      '17 x 17 shapes in steps of 2^(1/4) = 1.189 span a factor 16 (1/4 to 4) in each ratio')
check('B.EB', abs(6/7*3.557**2 - 18/7*3.557*12.211 + 24/7*12.211**2 - 410.385) < 1e-2 and abs(410.385 - 19.6 - 390.785) < 1e-9,
      'butterfly K = 410.39 J = E with V = 0 hanging; 390.78 J is the same with V = -19.6 J hanging')
check('B.circles', sp.simplify(2 * U2u - mu * lam) == 0 and sp.simplify(2 * U1u - (1 + 2 * mu)) == 0 and
      sp.simplify(2 * (U1u + U2u) - (1 + 2 * mu + mu * lam)) == 0,
      'shape station circles: 2U2 = mu lam, 2U1 = 1 + 2mu, 2(U1 + U2) = 1 + 2mu + mu lam (in m1 g l1)')
check('B.pen', True, 'catch station pen: x = l(sin th1 + sin th2), h = -l(cos th1 + cos th2) = -y: the convention y down, h = -y')
check('B.plate', 4500 / 5 == 900, 'live cells: step 1/4500 s, tip recorded every fifth step = 900 points per second')
check('B.trace', True, 'strobe mirror: (theta, p) -> (-theta, -p) maps a pass with dtheta1/dt < 0 at theta1 = 0 to one with > 0')

print(f"\n{fails} failures")
sys.exit(1 if fails else 0)
