# Plot set C (Fig. 13, 5 December 2026): energy shells in 3-D. Part 2, the pictures. Reads only what shells_compute.py stored
# (scratchpad/plots/C-shells-3d/shells_data.npz, shells_runs.json); nothing here integrates the motion.
#
# The 3-D picture of one energy shell. All states (th1, th2, p1, p2) of energy E form a 3-D shell inside 4-D. We draw it with the two angles
# across (th1, th2, wrapped to [-pi, pi]) and the lower rod's angular momentum p2 up; p1 is then fixed by the energy up to one choice of
# branch. At given angles the kinetic energy, minimised over p1, is p2^2 / (2B) (B = 1/3 kg m^2), reached where omega1 = 0. So the shell
# seen this way fills the dome |p2| <= sqrt(2 B (E - U(th1, th2))), and the dome's skin is where the upper rod is momentarily at rest.
#   kicks of energy E   (th1 = th2 = 0):  the vertical segment |p2| <= sqrt(2 B E) at the centre;
#   releases from rest  (p1 = p2 = 0):    the rim U(th1, th2) = E in the plane p2 = 0, where the dome meets that plane.
# Strobe (Poincare) plane: th1 = 0 (mod 2 pi) with omega1 < 0, dots (th2 wrapped, p2); its edge is |p2| = sqrt(2 B (E - U2 (1 - cos th2))).
#
# Regular or chaotic, from how far the strobe dots spread ("thickness"):
#   coordinates x = th2 / pi (periodic, period 2) and y = p2 / sqrt(2 B E); for every dot take it and its 8 nearest dots; thickness of that
#   group = sqrt(smallest / largest eigenvalue of its 2x2 covariance) (0 = the 9 dots lie on a line, 1 = round cloud);
#   the orbit's thickness = median over its dots. Calibrated here on the same plane: dots on an ellipse 0.03 to 0.07 (100 to 200 dots),
#   dots scattered uniformly over the 25 J plane 0.61 to 0.69 (20 draws of 150 dots, seed 1).
#   Call: thickness < 0.15 -> thin curve, the motion stays on a 2-D surface in the 3-D shell (regular);
#         thickness > 0.45 -> the dots fill an area, the motion fills a 3-D volume of the shell (chaotic); in between -> "thick band, unclear".
#   python3 shells_draw.py   -> PNGs and shells_results.json in scratchpad/plots/C-shells-3d
import os, sys, json, math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.lines import Line2D
from matplotlib.colors import hsv_to_rgb
import contourpy

REPO = '/home/user/SiteTest'
SCR = '/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad'
OUT = os.path.join(SCR, 'plots', 'C-shells-3d')
sys.path.insert(0, os.path.join(REPO, 'tools', 'fig13'))
import watch_scale as ws

FD = '/mnt/skills/examples/canvas-design/canvas-fonts'
for f in ('InstrumentSerif-Regular.ttf', 'IBMPlexMono-Regular.ttf', 'IBMPlexMono-Bold.ttf'):
    p = os.path.join(FD, f)
    if os.path.exists(p): fm.fontManager.addfont(p)
TITLE = dict(family=['Instrument Serif', 'DejaVu Serif'], fontsize=30, color='#f2f2f2')
SUB = dict(family=['Instrument Serif', 'DejaVu Serif'], fontsize=21, color='#f2f2f2')
plt.rcParams.update({'font.family': ['IBM Plex Mono', 'DejaVu Sans'], 'font.size': 14, 'axes.labelsize': 15, 'xtick.labelsize': 13, 'ytick.labelsize': 13,
                     'legend.fontsize': 13, 'figure.facecolor': '#0d0f14', 'axes.facecolor': '#14171f', 'savefig.facecolor': '#0d0f14',
                     'text.color': '#e6e6e6', 'axes.labelcolor': '#e6e6e6', 'xtick.color': '#cfcfcf', 'ytick.color': '#cfcfcf',
                     'axes.edgecolor': '#6b7080', 'grid.color': '#3a3f4c', 'grid.linewidth': 0.6, 'legend.facecolor': '#0d0f14',
                     'legend.edgecolor': '#4a4f5c', 'legend.labelcolor': '#e6e6e6'})
NOTE = dict(fontsize=12.5, color='#b8bcc8')
KICK_C, REL_C, RIM_C, DOME_C = '#4fc3f7', '#ffb347', '#ffb347', '#8a90a0'

A, B, C, U1, U2 = 4 / 3, 1 / 3, 1 / 2, 14.7, 4.9
ENERGIES = (5.0, 15.0, 25.0, 35.0)
PI = math.pi

D = np.load(os.path.join(OUT, 'shells_data.npz')); META = json.load(open(os.path.join(OUT, 'shells_runs.json')))
RUNS = META['runs']; H = META['h_s']; REC = META['rec_steps']
def wrapv(x): return x - 2 * np.pi * np.floor((x + np.pi) / (2 * np.pi))
def Uf(t1, t2): return U1 * (1 - np.cos(t1)) + U2 * (1 - np.cos(t2))
def p2top(E): return math.sqrt(2 * B * E)

# ---------- thickness of a strobe-dot set ----------
def thickness(th2, p2, E, k=8):
    x = np.asarray(th2) / np.pi; y = np.asarray(p2) / p2top(E); n = len(x)
    if n < k + 2: return float('nan')
    dx = x[:, None] - x[None, :]; dx -= 2 * np.round(dx / 2); dy = y[:, None] - y[None, :]
    idx = np.argsort(np.hypot(dx, dy), 1)[:, :k + 1]
    r = np.empty(n)
    for i in range(n):
        P = np.stack([dx[i, idx[i]], dy[i, idx[i]]], 1); P -= P.mean(0)
        w = np.linalg.eigvalsh(P.T @ P / len(P)); r[i] = math.sqrt(max(w[0], 0) / w[1])
    return float(np.median(r))
TH_THIN, TH_FULL = 0.15, 0.45
def call(t):
    if t < TH_THIN: return 'strobe dots on a thin curve: regular'
    if t > TH_FULL: return 'strobe dots fill an area: chaotic'
    return 'strobe dots in a thick band: unclear'

# calibration on the 25 J plane (measured, not assumed)
rng = np.random.default_rng(1); cal_u = []
for _ in range(20):
    pts = []
    while len(pts) < 150:
        a = rng.uniform(-PI, PI); b = rng.uniform(-1, 1) * p2top(25)
        if abs(b) <= math.sqrt(2 * B * (25 - U2 * (1 - math.cos(a)))): pts.append((a, b))
    pts = np.array(pts); cal_u.append(thickness(pts[:, 0], pts[:, 1], 25))
cal_e = []
for n in (100, 150, 200):
    ph = 2 * np.pi * ((np.arange(n) * 0.6180339887) % 1); cal_e.append(thickness(np.cos(ph), 2 * np.sin(ph), 25))
CAL = dict(uniform_150_dots_25J=[float(min(cal_u)), float(np.mean(cal_u)), float(max(cal_u))], ellipse_100_150_200_dots=[float(v) for v in cal_e])

for m in RUNS:
    c = D[f'cross{m["i"]}']; m['thickness'] = thickness(c[:, 2], c[:, 4], m['E_target']); m['call'] = call(m['thickness'])
panel = {(m['E_target'], m['family']): m for m in RUNS if m['group'] == 'panel'}
longr = {(m['E_target'], m['family']): m for m in RUNS if m['group'] == 'long'}
strobe = [m for m in RUNS if m['group'] == 'strobe']
portrait = [m for m in RUNS if m['group'] == 'portrait']
island = [m for m in RUNS if m['group'] == 'island']
kickline = [m for m in RUNS if m['group'] == 'kickline']
AXc, AYc = math.sqrt(3) / 4, math.sqrt(3 / 7) / 4
def phi_deg(p1, p2): return math.degrees(math.atan2(AYc * (11 * p2 - 5 * p1), AXc * (p1 + p2))) % 360

# ---------- geometry helpers ----------
def rim_lines(E, n=721):
    g = np.linspace(-PI, PI, n); T1, T2 = np.meshgrid(g, g)
    return contourpy.contour_generator(g, g, Uf(T1, T2)).lines(E)            # arrays of (th1, th2)
def dome_lines(E, nlines=13, n=241):
    out = []; g = np.linspace(-PI, PI, n)
    for v in np.linspace(-PI, PI, nlines):
        for along in (0, 1):
            t1, t2 = (np.full(n, v), g) if along == 0 else (g, np.full(n, v))
            r = 2 * B * (E - Uf(t1, t2)); z = np.where(r >= 0, np.sqrt(np.clip(r, 0, None)), np.nan)
            out.append((t1, t2, z)); out.append((t1, t2, -z))
    return out
def broken(path, n=None):
    p = np.asarray(path[:n], float); t1 = wrapv(p[:, 0]); t2 = wrapv(p[:, 1])
    jump = np.r_[False, (np.abs(np.diff(t1)) > PI) | (np.abs(np.diff(t2)) > PI)]
    k = np.flatnonzero(jump)
    cols = [np.insert(v, k, np.nan) for v in (t1, t2, p[:, 2], p[:, 3])]
    return cols
def section_edge(E, n=721):
    g = np.linspace(-PI, PI, n); r = 2 * B * (E - U2 * (1 - np.cos(g)))
    if E < 2 * U2:                                       # the plane ends where the lower rod cannot reach: close the edge there
        tm = math.acos(1 - E / U2); g = np.linspace(-tm, tm, n); r = 2 * B * (E - U2 * (1 - np.cos(g)))
    return g, np.sqrt(np.clip(r, 0, None))

N40 = int(round(40 / (H * REC))) + 1                                     # samples in the first 40 s

def style3d(ax, E):
    for a_ in (ax.xaxis, ax.yaxis, ax.zaxis):
        a_.pane.set_facecolor('#15151f'); a_.pane.set_edgecolor('#444'); a_._axinfo['grid']['color'] = '#2c303b'
    ax.set_xlim(-PI, PI); ax.set_ylim(-PI, PI); ax.set_zlim(-p2top(E) * 1.05, p2top(E) * 1.05)
    ax.set_xticks([-3, -2, -1, 0, 1, 2, 3]); ax.set_yticks([-3, -2, -1, 0, 1, 2, 3])
    ax.set_xlabel('upper rod angle θ₁ (rad)', labelpad=10); ax.set_ylabel('lower rod angle θ₂ (rad)', labelpad=10)
    ax.set_zlabel('lower rod momentum p₂ (kg m²/s)', labelpad=10)
    ax.tick_params(colors='#cfcfcf', labelsize=12)

def draw_shell(ax, E, n=N40, az=-55, el=22, show_paths=True):
    for t1, t2, z in dome_lines(E): ax.plot(t1, t2, z, color=DOME_C, lw=.6, alpha=.42)
    for L in rim_lines(E): ax.plot(L[:, 0], L[:, 1], 0 * L[:, 0], color=RIM_C, lw=3.2)
    ax.plot([0, 0], [0, 0], [-p2top(E), p2top(E)], color=KICK_C, lw=4.5)
    if show_paths:
        mk, mr = panel[(E, 'kick')], panel[(E, 'release')]
        t1, t2, _, q = broken(D[f'path{mr["i"]}'], n); ax.plot(t1, t2, q, color=REL_C, lw=.8, alpha=.85)
        t1, t2, _, q = broken(D[f'path{mk["i"]}'], n); ax.plot(t1, t2, q, color=KICK_C, lw=.8, alpha=.85)
        s = mr['start']; ax.scatter([s[0]], [s[1]], [0], color=REL_C, s=90, edgecolor='w', depthshade=False, zorder=10)
        s = mk['start']; ax.scatter([0], [0], [s[3]], color=KICK_C, s=90, edgecolor='w', depthshade=False, zorder=10)
    style3d(ax, E); ax.view_init(el, az)

LEG3D = [Line2D([], [], color=KICK_C, lw=4.5, label='all kicks of this energy (θ₁ = θ₂ = 0): the centre segment'),
         Line2D([], [], color=RIM_C, lw=3.2, label='all releases from rest (p₁ = p₂ = 0): the rim U(θ₁, θ₂) = E'),
         Line2D([], [], color=DOME_C, lw=1.2, alpha=.8, label='skin of the shell seen this way: upper rod at rest, ω₁ = 0'),
         Line2D([], [], color=KICK_C, lw=1.2, marker='o', mec='w', ms=9, label='one kicked motion, 40 s (dot = start)'),
         Line2D([], [], color=REL_C, lw=1.2, marker='o', mec='w', ms=9, label='one motion released from rest, 40 s (dot = start)')]

def fth(v): return f'{v:.3f}' if v >= 0.01 else f'{v:.4f}'
def short(m):
    l = longr[(m['E_target'], m['family'])]; t = m['t_star_s']; tl = l['t_star_s']
    ts = f'twin parts at {t:.1f} s' if t >= 0 else ('twin not parted in 3000 s' if tl < 0 else f'twin parts late, at {tl:.0f} s')
    return f"{l['call']}\n         thickness {fth(m['thickness'])} (300 s), {fth(l['thickness'])} (3000 s); {ts}"

files = []
def save(fig, name):
    p = os.path.join(OUT, name); fig.savefig(p, dpi=100); plt.close(fig); files.append(name); print('wrote', p)

# =============== C01: four shells in 3-D ===============
fig = plt.figure(figsize=(22, 21))
for k, E in enumerate(ENERGIES):
    ax = fig.add_subplot(2, 2, k + 1, projection='3d', facecolor='#0d0f14'); draw_shell(ax, E)
    ax.set_title(f'E = {E:g} J', pad=4, **SUB)
    mk, mr = panel[(E, 'kick')], panel[(E, 'release')]
    ax.text2D(0.02, -0.05, f'kick:    {short(mk)}\nrelease: {short(mr)}', transform=ax.transAxes, **NOTE)
fig.suptitle('One energy shell in 3-D at four energies: angles across, lower rod momentum up, 40 s of motion', y=.985, **TITLE)
fig.legend(handles=LEG3D, loc='lower center', ncol=2, frameon=True, fontsize=13.5, bbox_to_anchor=(.5, .005))
fig.text(.5, .955, 'Each panel holds every state of one energy E. Thresholds: lower rod can go over the top above 9.8 J, upper rod above 29.4 J, both above 39.2 J.',
         ha='center', **NOTE)
fig.subplots_adjust(left=.02, right=.98, top=.93, bottom=.1, wspace=.04, hspace=.17)
save(fig, 'C01_shells3d_four_energies.png')

# =============== C02: four top views ===============
def draw_top(ax, E, n=N40, legend=False):
    g = np.linspace(-PI, PI, 721); T1, T2 = np.meshgrid(g, g)
    ax.contourf(g, g, (Uf(T1, T2) > E).astype(float), levels=[.5, 1.5], colors=['#3a2f2a'])
    ax.contourf(g, g, (Uf(T1, T2) > E).astype(float), levels=[.5, 1.5], colors='none', hatches=['//'])
    for L in rim_lines(E): ax.plot(L[:, 0], L[:, 1], color=RIM_C, lw=3)
    mk, mr = panel[(E, 'kick')], panel[(E, 'release')]
    t1, t2, _, _ = broken(D[f'path{mr["i"]}'], n); ax.plot(t1, t2, color=REL_C, lw=.7, alpha=.8)
    t1, t2, _, _ = broken(D[f'path{mk["i"]}'], n); ax.plot(t1, t2, color=KICK_C, lw=.7, alpha=.8)
    ax.scatter([0], [0], s=160, color=KICK_C, edgecolor='w', zorder=10)
    ax.scatter([mr['start'][0]], [mr['start'][1]], s=110, color=REL_C, edgecolor='w', zorder=10)
    ax.set_xlim(-PI, PI); ax.set_ylim(-PI, PI); ax.set_aspect('equal')
    ax.set_xlabel('upper rod angle θ₁ (rad)'); ax.set_ylabel('lower rod angle θ₂ (rad)')
    for v in (-PI, PI): ax.axvline(v, color='#6b7080', lw=.8); ax.axhline(v, color='#6b7080', lw=.8)
LEGTOP = [Line2D([], [], color=RIM_C, lw=3, label='rim U(θ₁, θ₂) = E: where a release from rest of energy E starts'),
          plt.Rectangle((0, 0), 1, 1, facecolor='#3a2f2a', hatch='//', edgecolor='#a08060', label='U > E: angles this energy cannot reach'),
          Line2D([], [], color=KICK_C, marker='o', mec='w', ms=11, lw=1.2, label='kicked motion, 40 s (dot at the centre = every kick)'),
          Line2D([], [], color=REL_C, marker='o', mec='w', ms=10, lw=1.2, label='released motion, 40 s (dot = its start on the rim)')]
fig, axs = plt.subplots(2, 2, figsize=(20, 21))
for ax, E in zip(axs.ravel(), ENERGIES):
    draw_top(ax, E); ax.set_title(f'E = {E:g} J', **SUB)
fig.suptitle('The same four shells seen from above: the angles the two rods visit in 40 s', y=.985, **TITLE)
fig.text(.5, .962, 'A line jumping off one edge comes back on the opposite edge: the angles are drawn wrapped to [−π, π] rad, so a rod going over the top crosses the frame.\n'
         'At 35 J the four hatched corners are one forbidden region around (θ₁, θ₂) = (π, π) (both rods up), cut by the frame.',
         ha='center', va='top', **NOTE)
fig.legend(handles=LEGTOP, loc='lower center', ncol=2, fontsize=13.5, bbox_to_anchor=(.5, .005))
fig.subplots_adjust(left=.06, right=.98, top=.915, bottom=.1, wspace=.15, hspace=.16)
save(fig, 'C02_top_views_four_energies.png')

# =============== C03..C06: one energy in detail ===============
def draw_strobe_pair(ax, E, longrun=False):
    g, e = section_edge(E); ax.fill_between(g, -e, e, color='#1b1f29', zorder=0); ax.plot(g, e, color=DOME_C, lw=1.2); ax.plot(g, -e, color=DOME_C, lw=1.2)
    src = longr if longrun else panel
    for fam, col in (('release', REL_C), ('kick', KICK_C)):
        m = src[(E, fam)]; c = D[f'cross{m["i"]}']
        ax.scatter(c[:, 2], c[:, 4], s=6 if not longrun else 2.5, color=col, lw=0, alpha=.95, zorder=4,
                   label=f"{fam}: {len(c)} dots, thickness {m['thickness']:.2f}")
        if len(c) and np.ptp(c[:, 2]) < .2 * PI and np.ptp(c[:, 4]) < .2 * p2top(E):
            cx, cy = float(np.mean(c[:, 2])), float(np.mean(c[:, 4]))
            ax.annotate(f'all {len(c)} {fam} dots\nsit in this small spot', (cx, cy), (-3.0 if cx >= 0 else cx + 0.5, cy * 0.5), color=col, fontsize=11.5,
                        arrowprops=dict(arrowstyle='->', color=col))
    ax.plot([0, 0], [-p2top(E), p2top(E)], color=KICK_C, lw=1.0, ls=':', alpha=.8)
    ax.set_xlim(-PI, PI); ax.set_ylim(-p2top(E) * 1.08, p2top(E) * 1.08)
    ax.set_xlabel('lower rod angle θ₂ at the strobe (rad)'); ax.set_ylabel('p₂ at the strobe (kg m²/s)')
for k, E in enumerate(ENERGIES):
    fig = plt.figure(figsize=(24, 13.5))
    ax = fig.add_axes([0.0, 0.08, 0.53, 0.84], projection='3d', facecolor='#0d0f14'); draw_shell(ax, E)
    ax.legend(handles=LEG3D, loc='upper left', fontsize=11.5, bbox_to_anchor=(0.02, 1.0))
    a2 = fig.add_axes([0.56, 0.53, 0.19, 0.36]); draw_top(a2, E); a2.set_title('top view (θ₁, θ₂), 40 s', fontsize=15)
    a3 = fig.add_axes([0.79, 0.53, 0.19, 0.36]); draw_strobe_pair(a3, E)
    a3.set_title('strobe at θ₁ = 0, ω₁ < 0, 300 s', fontsize=15); a3.legend(loc='upper center', fontsize=11.5, bbox_to_anchor=(.5, -0.13), markerscale=3)
    mk, mr, lk, lr = panel[(E, 'kick')], panel[(E, 'release')], longr[(E, 'kick')], longr[(E, 'release')]
    def row(m, l, name):
        s = m['start']; t = m['t_star_s']; tl = l['t_star_s']
        return (f"{name}  {l['call'].upper()}\n"
                f"  start θ₁ = {s[0]:+.3f} rad, θ₂ = {s[1]:+.3f} rad, p₁ = {s[2]:+.3f}, p₂ = {s[3]:+.3f} kg m²/s\n"
                f"  energy at the start {m['E_start']:.6f} J; largest drift |E(t) − E(0)| {m['energy_drift_max_J']:.1e} J in 300 s\n"
                f"  twin (θ₁ + 1e-4 rad) parts at: {'not within 300 s' if t < 0 else f'{t:.2f} s'}" + (f" (3000 s run: {'never' if tl < 0 else f'{tl:.0f} s'})" if t < 0 else '') + "\n"
                f"  strobe thickness {fth(m['thickness'])} ({m['n_strobe']} dots, 300 s), {fth(l['thickness'])} ({l['n_strobe']} dots, 3000 s)")
    fig.text(0.555, 0.03, row(mk, lk, 'KICK:') + '\n\n' + row(mr, lr, 'RELEASE:'), fontsize=12.5, color='#d8dbe4', va='bottom', linespacing=1.4)
    fig.text(0.555, 0.385, 'Thickness: for each strobe dot, take it and its 8 nearest dots; divide their spread\n'
             'across the long direction by the spread along it; median over dots. Dots on a curve:\n'
             f'0.03 to 0.07; dots scattered at random: {CAL["uniform_150_dots_25J"][0]:.2f} to {CAL["uniform_150_dots_25J"][2]:.2f}. Call made on the 3000 s run:\n'
             f'below {TH_THIN} = regular (motion on a surface in the shell), above {TH_FULL} = chaotic (fills a volume).',
             fontsize=12, color='#b8bcc8', va='top', linespacing=1.4)
    fig.suptitle(f'The energy shell at E = {E:g} J: one kick and one release, side view, top view and strobe', y=.985, **TITLE)
    save(fig, f'C0{3 + k}_shell_E{int(E):02d}_detail.png')

# =============== C07: strobe at 25 J, 16 starts on one plane ===============
def fam_colours(fam, n=8):
    hs = np.linspace(.47, .70, n) if fam == 'kick' else np.linspace(.0, .14, n)
    return [hsv_to_rgb((h, .75 if fam == 'kick' else .8, 1.0)) for h in hs]
KC, RC = fam_colours('kick'), fam_colours('release')
fig, ax = plt.subplots(figsize=(22, 12.5))
g, e = section_edge(25); ax.fill_between(g, -e, e, color='#1b1f29', zorder=0); ax.plot(g, e, color=DOME_C, lw=1.5); ax.plot(g, -e, color=DOME_C, lw=1.5)
hs = []
for fam, cols in (('kick', KC), ('release', RC)):
    for m, col in zip([m for m in strobe if m['family'] == fam], cols):
        c = D[f'cross{m["i"]}']
        ax.scatter(c[:, 2], c[:, 4], s=9, color=col, lw=0, alpha=.9)
        hs.append(Line2D([], [], ls='', marker='o', ms=8, color=col, label=f"{m['label'].replace('th2', 'θ₂').replace('phi', 'φ')}: {len(c)} dots, thickness {m['thickness']:.2f}"))
ax.plot([0, 0], [-p2top(25), p2top(25)], color=KICK_C, lw=1.2, ls=':')
ax.annotate('θ₂ = 0, |p₂| ≤ 4.08 kg m²/s: every 25 J kick with ω₁ < 0 lies on this line', (0.02, 3.4), (-2.9, 4.6), color=KICK_C, fontsize=12.5,
            arrowprops=dict(arrowstyle='->', color=KICK_C))
ax.annotate('edge of the strobe plane: |p₂| = √(2B(E − U₂(1 − cos θ₂))), the upper rod at rest there', (2.2, -math.sqrt(2 * B * (25 - U2 * (1 - math.cos(2.2))))),
            (-2.9, -4.75), color='#c8ccd6', fontsize=12.5, arrowprops=dict(arrowstyle='->', color='#c8ccd6'))
ax.set_xlim(-PI, PI); ax.set_ylim(-5.0, 5.0)
ax.set_xlabel('lower rod angle θ₂ when the upper rod passes θ₁ = 0 going backward (rad)'); ax.set_ylabel('lower rod momentum p₂ at that moment (kg m²/s)')
ax.legend(handles=hs, loc='upper left', bbox_to_anchor=(1.01, 1.0), fontsize=12, title='blue = 8 kicks (θ₁ = θ₂ = 0, K = 25 J, spin/fold angle φ)\nwarm = 8 releases from rest on the rim, θ₁ > 0',
          title_fontsize=12.5)
fig.suptitle('Strobe of the 25 J shell: 16 motions, 300 s each, one dot per backward pass of the upper rod through the vertical', y=.975, **TITLE)
fig.text(.04, .89, 'Every one of the 16 spreads its dots over the same large area: all fill the chaotic sea of the 25 J shell (thickness 0.58 to 0.71; random dots 0.61 to 0.69).\n'
         'None of the 8 kick angles falls in the regular window φ = 77° to 88° (and 257° to 268°) found in C16.', **NOTE)
fig.subplots_adjust(left=.06, right=.66, top=.88, bottom=.08)
save(fig, 'C07_strobe_E25_16_starts.png')

# =============== C08: small multiples of the 16 ===============
fig, axs = plt.subplots(4, 4, figsize=(24, 20), sharex=True, sharey=True)
for ax, m in zip(axs.ravel(), [m for m in strobe if m['family'] == 'kick'] + [m for m in strobe if m['family'] == 'release']):
    col = (KC if m['family'] == 'kick' else RC)[[x['i'] for x in strobe if x['family'] == m['family']].index(m['i'])]
    ax.fill_between(g, -e, e, color='#1b1f29', zorder=0); ax.plot(g, e, color=DOME_C, lw=1); ax.plot(g, -e, color=DOME_C, lw=1)
    c = D[f'cross{m["i"]}']; ax.scatter(c[:, 2], c[:, 4], s=10, color=col, lw=0)
    ax.scatter([c[0, 2]], [c[0, 4]], s=150, marker='*', color='w', edgecolor='k', lw=.8, zorder=10)
    ax.set_title(m['label'].replace('th2', 'θ₂').replace('phi', 'φ'), fontsize=13.5)
    ax.text(.03, .04, f"{len(c)} dots  thickness {m['thickness']:.2f}\ntwin parts at {m['t_star_s']:.1f} s", transform=ax.transAxes, fontsize=12, color='#e6e6e6',
            bbox=dict(facecolor='#0d0f14', edgecolor='none', alpha=.8), zorder=8)
    ax.set_xlim(-PI, PI); ax.set_ylim(-4.6, 4.6)
for ax in axs[-1]: ax.set_xlabel('θ₂ at the strobe (rad)')
for ax in axs[:, 0]: ax.set_ylabel('p₂ at the strobe (kg m²/s)')
fig.suptitle('The 16 strobe portraits of 25 J one by one: top two rows kicks, bottom two rows releases from rest (300 s each)', y=.993, **TITLE)
fig.text(.5, .948, 'White star = first strobe dot. Grey edge = edge of the strobe plane at 25 J. None of the 16 stays on a curve.', ha='center', **NOTE)
fig.subplots_adjust(left=.06, right=.98, top=.93, bottom=.05, wspace=.06, hspace=.22)
save(fig, 'C08_strobe_E25_one_by_one.png')

# =============== C09: the whole 25 J plane: 112 starts on it, by thickness and by parting time ===============
fig, (a1, a2) = plt.subplots(1, 2, figsize=(26, 13))
reg = [m for m in portrait if m['thickness'] < TH_THIN]; cha = [m for m in portrait if m['thickness'] > TH_FULL]
mid = [m for m in portrait if TH_THIN <= m['thickness'] <= TH_FULL]
for ax in (a1, a2):
    ax.plot(g, e, color=DOME_C, lw=1.4); ax.plot(g, -e, color=DOME_C, lw=1.4)
    ax.set_xlim(-PI, PI); ax.set_ylim(-4.6, 4.6)
    ax.set_xlabel('lower rod angle θ₂ at the strobe (rad)'); ax.set_ylabel('p₂ at the strobe (kg m²/s)')
a1.fill_between(g, -e, e, color='#1b1f29', zorder=0)
for m in cha:
    c = D[f'cross{m["i"]}']; a1.scatter(c[:, 2], c[:, 4], s=2, color='#8a90a0', lw=0, alpha=.6)
rcol = ['#ff5c8a', '#ffd34d', '#7dff8a', '#4fc3f7', '#c38cff', '#ff9e4f']
for m, col in zip(sorted(reg, key=lambda m: m['start'][1]), rcol):
    c = D[f'cross{m["i"]}']; a1.scatter(c[:, 2], c[:, 4], s=5, color=col, lw=0)
    a1.scatter([m['start'][1]], [m['start'][3]], s=120, marker='*', color=col, edgecolor='w', zorder=6)
a1.plot([0, 0], [-p2top(25), p2top(25)], color=KICK_C, lw=1.2, ls=':')
a1.legend(handles=[Line2D([], [], ls='', marker='o', ms=6, color='#8a90a0', label=f'{len(cha)} starts whose dots fill an area (thickness > {TH_FULL}): chaotic'),
                   Line2D([], [], ls='', marker='o', ms=8, color='#ff5c8a', label=f'{len(reg)} starts whose dots stay on a curve (< {TH_THIN}): regular, one colour each'),
                   Line2D([], [], ls='', marker='*', ms=14, color='w', label='star = where a regular start sits'),
                   Line2D([], [], color=KICK_C, ls=':', label='the 25 J kicks with ω₁ < 0 (θ₂ = 0)')], loc='upper center', bbox_to_anchor=(.5, -.1), fontsize=12.5)
a1.set_title('112 starts spread over the plane, 300 s each: sorted by how far their dots spread', fontsize=16)
a2.set_facecolor('#d4d7de'); a2.fill_between(g, e, 4.6, color='#14171f'); a2.fill_between(g, -4.6, -e, color='#14171f')
order = sorted(portrait, key=lambda m: -m['t_star_s'] if m['t_star_s'] >= 0 else -1e9)
for m in order:
    c = D[f'cross{m["i"]}']; rgb = ws.colour(np.array([m['t_star_s']]), 300.0)[0] / 255
    a2.scatter(c[:, 2], c[:, 4], s=2.2, color=rgb, lw=0)
for m in reg: a2.scatter([m['start'][1]], [m['start'][3]], s=120, marker='*', color='#ff3060', edgecolor='k', zorder=6)
# the fixed t* colour bar
cb = fig.add_axes([0.925, 0.25, 0.012, 0.64]); tt = np.geomspace(ws.T_LO, ws.T_HI, 400)
cb.imshow(ws.colour(tt, ws.T_HI)[::-1, None, :].astype(np.uint8), aspect='auto', extent=[0, 1, 0, 1])
cb.set_xticks([]); cb.yaxis.tick_right(); yt = [0.3, 1, 3, 10, 30, 96, 300, 958]
cb.set_yticks([ws.pos(v) for v in yt]); cb.set_yticklabels([f'{v:g}' for v in yt]); cb.set_ylabel('twin parting time t* (s)', fontsize=14)
cb.yaxis.set_label_position('right')
a2.set_title('the same 112 orbits coloured by when their twin (θ₁ + 1e-4 rad) parts', fontsize=16)
a2.text(0, -.11, 'Fixed Fig. 13 colour scale (tools/fig13/watch_scale.py), watch 300 s, black = not parted. Light panel so that the\n'
        'dark end of the scale stays visible. Red stars = the 6 regular starts. All 112 twins part within 300 s; the 6 regular\n'
        'ones last (47 to 157 s). Interpretation: on a regular curve the gap between twins grows about linearly, not exponentially.\n'
        'The regular curves near θ₂ = ±π are one island cut by the frame: θ₂ = −π and +π are the same angle.',
        transform=a2.transAxes, fontsize=12.5, color='#b8bcc8', va='top')
fig.suptitle('The whole strobe plane of 25 J: a chaotic sea with a few thin regular curves', y=.985, **TITLE)
fig.subplots_adjust(left=.05, right=.9, top=.89, bottom=.25, wspace=.14)
save(fig, 'C09_strobe_E25_whole_plane.png')

# =============== C10: where the strobe plane sits in the 3-D shell ===============
fig = plt.figure(figsize=(20, 15)); ax = fig.add_subplot(projection='3d', facecolor='#0d0f14')
for t1, t2, z in dome_lines(25): ax.plot(t1, t2, z, color=DOME_C, lw=.5, alpha=.28)
for L in rim_lines(25): ax.plot(L[:, 0], L[:, 1], 0 * L[:, 0], color=RIM_C, lw=2.5)
ax.plot(0 * g, g, e, color='#e6e6e6', lw=2); ax.plot(0 * g, g, -e, color='#e6e6e6', lw=2)
regm = sorted(reg, key=lambda m: (abs(m['start'][1]), m['start'][1]))[0]; cham = panel[(25.0, 'kick')]
cr = D[f'cross{regm["i"]}']; ax.scatter(0 * cr[:, 2], cr[:, 2], cr[:, 4], s=10, color='#ff5c8a', depthshade=False)
cc = D[f'cross{cham["i"]}']; ax.scatter(0 * cc[:, 2], cc[:, 2], cc[:, 4], s=10, color=KICK_C, depthshade=False)
t1, t2, _, q = broken(D[f'path{cham["i"]}'], int(round(12 / (H * REC)))); ax.plot(t1, t2, q, color=KICK_C, lw=.9, alpha=.75)
ax.plot([0, 0], [0, 0], [-p2top(25), p2top(25)], color=KICK_C, lw=4)
style3d(ax, 25); ax.view_init(18, -35)
ax.legend(handles=[Line2D([], [], color='#e6e6e6', lw=2, label='edge of the strobe plane θ₁ = 0 inside the 25 J shell'),
                   Line2D([], [], ls='', marker='o', color='#ff5c8a', label=f"strobe dots of a regular start (θ₂ = {regm['start'][1]:+.3f} rad, p₂ = {regm['start'][3]:.2f} kg m²/s on the plane): one closed curve"),
                   Line2D([], [], ls='', marker='o', color=KICK_C, label='strobe dots of the 25 J kick of C01 (300 s): scattered over the plane'),
                   Line2D([], [], color=KICK_C, lw=1, label='first 12 s of that kicked motion, piercing the plane'),
                   Line2D([], [], color=RIM_C, lw=2.5, label='rim U = 25 J (releases from rest)'),
                   Line2D([], [], color=DOME_C, lw=1, label='skin of the shell (ω₁ = 0)')], loc='upper left', fontsize=12.5)
fig.suptitle('Where the strobe plane sits: the slice θ₁ = 0 through the 25 J shell, with the dots it collects', y=.96, **TITLE)
fig.subplots_adjust(left=0, right=1, top=.93, bottom=.02)
save(fig, 'C10_strobe_plane_inside_shell_E25.png')

# =============== C11: energy drift ===============
fig, ax = plt.subplots(figsize=(20, 10))
ecol = {5.0: '#7dff8a', 15.0: '#4fc3f7', 25.0: '#ffb347', 35.0: '#ff5c8a'}
tt = np.arange(len(D['err0'])) * H * REC
for E in ENERGIES:
    for fam, ls in (('kick', '-'), ('release', '--')):
        m = panel[(E, fam)]; err = D[f'err{m["i"]}'].astype(float); t = np.arange(len(err)) * H * REC
        ax.plot(t[1:], np.maximum(err[1:], 1e-16), color=ecol[E], ls=ls, lw=1.1, label=f"E = {E:g} J {fam}: largest {m['energy_drift_max_J']:.1e} J")
ax.set_yscale('log'); ax.set_xlim(0, 300); ax.set_ylim(1e-15, 1e-5)
ax.set_xlabel('time t (s)'); ax.set_ylabel('energy error |E(t) − E(0)| (J), sampled every 1/120 s')
ax.axhline(1e-6, color='#c8ccd6', lw=.8, ls=':'); ax.text(3, 1.3e-6, '1e-6 J', color='#c8ccd6', fontsize=12)
ax.legend(loc='lower right', ncol=2, fontsize=12.5)
ax.grid(True, which='major')
fig.suptitle('Energy drift of the 8 panel motions: fourth-order Runge-Kutta, step 1/2400 s, 300 s', y=.985, **TITLE)
fig.text(.06, .912, 'Downward spikes: the error changes sign and passes through zero. The chaotic motions (15 J kick, 25 and 35 J) drift more than the regular ones;\n'
         'every one stays below 1.5e-7 J in 300 s, under 5e-9 of its energy E. Solid = kick, dashed = release.', va='top', **NOTE)
fig.subplots_adjust(left=.07, right=.98, top=.835, bottom=.09)
save(fig, 'C11_energy_drift.png')

# =============== C12: the classification, every orbit ===============
fig, ax = plt.subplots(figsize=(20, 11))
def tplot(m, cap): return m['t_star_s'] if m['t_star_s'] >= 0 else cap
grp = [('portrait', [m for m in portrait], '#8a90a0', 'o', 40, 300, '112 starts on the 25 J strobe plane (300 s)'),
       ('strobe-k', [m for m in strobe if m['family'] == 'kick'], KICK_C, 'o', 90, 300, '8 kicks at 25 J (300 s)'),
       ('strobe-r', [m for m in strobe if m['family'] == 'release'], REL_C, 'o', 90, 300, '8 releases at 25 J (300 s)'),
       ('panel', [m for m in RUNS if m['group'] == 'panel'], '#ffffff', 'D', 110, 300, '8 panel motions, 5 to 35 J (300 s)'),
       ('long', [m for m in RUNS if m['group'] == 'long'], '#ff5c8a', 's', 110, 3000, 'the same 8, run 3000 s')]
for _, ms, col, mk, sz, cap, lab in grp:
    x = [tplot(m, cap * 1.25) for m in ms]; y = [m['thickness'] for m in ms]
    ax.scatter(x, y, s=sz, color=col, marker=mk, edgecolor='k' if col != '#8a90a0' else 'none', lw=.6, alpha=.9, label=lab, zorder=3 if mk != 'o' else 2)
for E in ENERGIES:
    for fam in ('kick', 'release'):
        m, l = panel[(E, fam)], longr[(E, fam)]
        x0, x1 = tplot(m, 375), tplot(l, 3750)
        ax.annotate('', (x1, l['thickness']), (x0, m['thickness']), arrowprops=dict(arrowstyle='->', color='#ff9ab4', lw=.9, alpha=.7))
        if E < 20: ax.text(x0 * 1.06, m['thickness'] + (.012 if (E, fam) != (5.0, 'kick') else -.035), f'{E:g} J {fam}', fontsize=11.5, color='#e6e6e6')
ax.annotate('the 6 regular starts of the 25 J plane (pairs overlap)', (80, .012), (20, .1), fontsize=12, color='#c8ccd6', arrowprops=dict(arrowstyle='->', color='#c8ccd6'))
ax.annotate('the four panel motions at 25 and 35 J', (4.2, .675), (14, .76), fontsize=12, color='#e6e6e6', arrowprops=dict(arrowstyle='->', color='#e6e6e6'))
ax.axhspan(CAL['uniform_150_dots_25J'][0], CAL['uniform_150_dots_25J'][2], color='#5a6070', alpha=.35, zorder=0)
ax.text(1.05, CAL['uniform_150_dots_25J'][2] + .01, 'dots scattered at random over the plane', fontsize=12, color='#c8ccd6')
ax.axhspan(min(CAL['ellipse_100_150_200_dots']), max(CAL['ellipse_100_150_200_dots']), color='#5a6070', alpha=.35, zorder=0)
ax.text(1.05, max(CAL['ellipse_100_150_200_dots']) + .01, 'dots on a smooth closed curve', fontsize=12, color='#c8ccd6')
for v, s in ((TH_THIN, f'{TH_THIN}: below = thin curve, regular'), (TH_FULL, f'{TH_FULL}: above = fills an area, chaotic')):
    ax.axhline(v, color='#e6e6e6', ls='--', lw=1); ax.text(1.05, v + .01, s, fontsize=12, color='#e6e6e6')
ax.axvline(300, color='#c8ccd6', lw=.8, ls=':'); ax.axvline(3000, color='#c8ccd6', lw=.8, ls=':')
ax.text(300 * 1.25, -.075, 'not parted\nin 300 s', ha='center', fontsize=11.5, color='#c8ccd6'); ax.text(3000 * 1.25, -.075, 'not parted\nin 3000 s', ha='center', fontsize=11.5, color='#c8ccd6')
ax.set_xscale('log'); ax.set_xlim(1, 6000); ax.set_ylim(-.1, .8)
ax.set_xlabel('twin parting time t* (s): first time the 4-D gap of a twin started 1e-4 rad apart reaches 0.1; log scale')
ax.set_ylabel('strobe-dot thickness (dimensionless, 0 = curve, ~0.65 = random cloud)')
ax.legend(loc='center left', bbox_to_anchor=(.01, .42), fontsize=12.5)
fig.suptitle('Two tests of chaos side by side: how far the strobe dots spread, and when a near twin parts', y=.975, **TITLE)
fig.text(.06, .905, 'Pink arrows join each panel motion at 300 s to the same motion at 3000 s. Regular orbits part late (linear drift); chaotic ones part within about 30 s.', **NOTE)
fig.subplots_adjust(left=.07, right=.98, top=.88, bottom=.09)
save(fig, 'C12_thickness_vs_parting_time.png')

# =============== C13: strobe of each panel motion, 3000 s ===============
fig, axs = plt.subplots(2, 4, figsize=(26, 13))
for j, E in enumerate(ENERGIES):
    for i, fam in enumerate(('kick', 'release')):
        ax = axs[i, j]; m, l = panel[(E, fam)], longr[(E, fam)]; ge, ee = section_edge(E)
        ax.fill_between(ge, -ee, ee, color='#1b1f29', zorder=0); ax.plot(ge, ee, color=DOME_C, lw=1); ax.plot(ge, -ee, color=DOME_C, lw=1)
        cl = D[f'cross{l["i"]}']; ax.scatter(cl[:, 2], cl[:, 4], s=1.5, color='#8a90a0', lw=0, label='3000 s')
        c = D[f'cross{m["i"]}']; ax.scatter(c[:, 2], c[:, 4], s=6, color=KICK_C if fam == 'kick' else REL_C, lw=0, label='first 300 s')
        ax.set_xlim(-PI, PI); ax.set_ylim(-p2top(E) * 1.08, p2top(E) * 1.08)
        ax.set_title(f'E = {E:g} J, {fam}', fontsize=16)
        ax.text(.03, .03, f"thickness {fth(m['thickness'])} (300 s), {fth(l['thickness'])} (3000 s)\n{l['call']}", transform=ax.transAxes, fontsize=12, color='#e6e6e6',
                bbox=dict(facecolor='#0d0f14', edgecolor='none', alpha=.8), zorder=8)
        if l['thickness'] < TH_THIN:                     # zoom on the patch of dots around the first dot: is it a curve?
            if np.ptp(cl[:, 2]) < 1.0 and np.ptp(cl[:, 4]) < .2 * p2top(E): sel = cl          # one small patch: zoom on all of it
            else: sel = cl[(np.abs(cl[:, 2] - cl[0, 2]) < .3) & (np.abs(cl[:, 4] - cl[0, 4]) < .12 * p2top(E))]   # several spots: the one of the first dot
            x0, x1, y0, y1 = sel[:, 2].min(), sel[:, 2].max(), sel[:, 4].min(), sel[:, 4].max()
            mx, my = .15 * (x1 - x0) + 1e-3, .15 * (y1 - y0) + 1e-3
            ax.add_patch(plt.Rectangle((x0 - mx, y0 - my), x1 - x0 + 2 * mx, y1 - y0 + 2 * my, fill=False, edgecolor='#e6e6e6', lw=1.2, zorder=6))
            ins = ax.inset_axes([.55, .40, .42, .42]); ins.set_facecolor('#1b1f29')
            ins.scatter(sel[:, 2], sel[:, 4], s=3, color=KICK_C if fam == 'kick' else REL_C, lw=0)
            ins.set_xlim(x0 - mx, x1 + mx); ins.set_ylim(y0 - my, y1 + my); ins.tick_params(labelsize=10.5)
            ins.set_xlabel('θ₂ (rad)', fontsize=11, labelpad=1); ins.set_ylabel('p₂ (kg m²/s)', fontsize=11, labelpad=1)
            ins.set_title(f'zoom on the white box: {len(sel)} of {len(cl)} dots\nspan {x1 - x0:.3f} rad × {y1 - y0:.4f} kg m²/s', fontsize=10.5, color='#e6e6e6', pad=3)
        if i == 1: ax.set_xlabel('θ₂ at the strobe (rad)')
        if j == 0: ax.set_ylabel('p₂ at the strobe (kg m²/s)')
fig.legend(handles=axs[0, 0].get_legend_handles_labels()[0], labels=['continued to 3000 s', 'first 300 s'], loc='upper right', fontsize=12, markerscale=4, bbox_to_anchor=(.985, .985))
fig.suptitle('Strobe of the 8 panel motions (θ₁ = 0, ω₁ < 0): coloured = first 300 s, grey = continued to 3000 s', y=.993, **TITLE)
fig.text(.5, .937, 'At 5 J both lie on closed curves; at 15 J the kick spreads and the release stays on a curve; at 25 and 35 J both fill the plane. Each panel has its own p₂ range (the plane grows with E).',
         ha='center', **NOTE)
fig.subplots_adjust(left=.05, right=.98, top=.885, bottom=.07, wspace=.16, hspace=.22)
save(fig, 'C13_strobe_panel_motions_3000s.png')

# =============== C14: the angles in time ===============
fig, axs = plt.subplots(4, 2, figsize=(24, 18), sharex=True)
for j, E in enumerate(ENERGIES):
    for i, fam in enumerate(('kick', 'release')):
        ax = axs[j, i]; m = panel[(E, fam)]; p = D[f'path{m["i"]}'][:N40].astype(float); t = np.arange(len(p)) * H * REC
        ax.plot(t, p[:, 0], color='#ff5c8a', lw=1.2, label='θ₁ upper rod'); ax.plot(t, p[:, 1], color='#7dff8a', lw=1.2, label='θ₂ lower rod')
        for v in (-PI, PI): ax.axhline(v, color='#c8ccd6', lw=.7, ls=':')
        ax.set_title(f'E = {E:g} J, {fam}: {longr[(E, fam)]["call"]} (3000 s run)', fontsize=15)
        if i == 0: ax.set_ylabel('angle, not wrapped (rad)')
        ax.grid(True)
for ax in axs[-1]: ax.set_xlabel('time t (s)')
axs[0, 0].legend(loc='upper right', fontsize=12.5)
fig.suptitle('The two angles over the first 40 s of the 8 panel motions (dotted lines: ±π rad, straight up)', y=.993, **TITLE)
fig.text(.5, .948, 'An angle that runs past ±π and keeps climbing is a rod going over the top; each full turn adds 2π = 6.28 rad.', ha='center', **NOTE)
fig.subplots_adjust(left=.06, right=.98, top=.92, bottom=.05, hspace=.3, wspace=.1)
save(fig, 'C14_angles_in_time.png')

# =============== C15: the regular island on the kick line at 25 J ===============
fig = plt.figure(figsize=(24, 12))
a0 = fig.add_axes([0.05, 0.42, 0.3, 0.45]); a1 = fig.add_axes([0.5, 0.19, 0.45, 0.68])
BOX = (-1.0, 1.0, 1.9, 3.3)
for ax in (a0, a1):
    ax.fill_between(g, -e, e, color='#1b1f29', zorder=0); ax.plot(g, e, color=DOME_C, lw=1.2); ax.plot(g, -e, color=DOME_C, lw=1.2)
    for m in cha:
        c = D[f'cross{m["i"]}']; ax.scatter(c[:, 2], c[:, 4], s=1.5 if ax is a0 else 4, color='#8a90a0', lw=0, alpha=.45)
    ax.plot([0, 0], [-p2top(25), p2top(25)], color=KICK_C, lw=1.2, ls=':')
icol = [hsv_to_rgb((h, .7, 1.0)) for h in np.linspace(.0, .8, len(island))]
hs = []
for m, col in zip(island, icol):
    c = D[f'cross{m["i"]}']; ph = phi_deg(m['start'][2], m['start'][3])
    for ax in (a0, a1): ax.scatter(c[:, 2], c[:, 4], s=2 if ax is a0 else 7, color=col, lw=0, zorder=4)
    a1.scatter([0], [m['start'][3]], s=160, marker='*', color=col, edgecolor='w', zorder=6)
    tt_ = 'twin not parted in 300 s' if m['t_star_s'] < 0 else f"twin parts at {m['t_star_s']:.1f} s"
    hs.append(Line2D([], [], ls='', marker='o', ms=9, color=col, label=f"p₁ = {m['start'][2]:+.3f}, p₂ = {m['start'][3]:.2f} kg m²/s (φ = {ph:.1f}°): "
                     f"{len(c)} dots, thickness {m['thickness']:.3f}, {tt_}"))
a0.add_patch(plt.Rectangle((BOX[0], BOX[2]), BOX[1] - BOX[0], BOX[3] - BOX[2], fill=False, edgecolor='w', lw=1.5, zorder=8))
a0.set_xlim(-PI, PI); a0.set_ylim(-4.6, 4.6); a0.set_title('whole strobe plane, 25 J (white box = zoom)', fontsize=15)
a0.set_xlabel('θ₂ at the strobe (rad)'); a0.set_ylabel('p₂ at the strobe (kg m²/s)')
a1.set_xlim(BOX[0], BOX[1]); a1.set_ylim(BOX[2], BOX[3]); a1.set_title('zoom: six 25 J kicks started on the kick line (stars), 300 s each', fontsize=15)
a1.set_xlabel('lower rod angle θ₂ at the strobe (rad)'); a1.set_ylabel('lower rod momentum p₂ at the strobe (kg m²/s)')
fig.legend(handles=hs + [Line2D([], [], ls='', marker='o', ms=6, color='#8a90a0', label='grey: the chaotic starts of C09'),
                         Line2D([], [], color=KICK_C, ls=':', label='kick line θ₂ = 0: every 25 J kick with ω₁ < 0')],
           loc='lower left', bbox_to_anchor=(0.01, 0.02), fontsize=11.5, ncol=1, title='kicks of 25 J (θ₁ = θ₂ = 0) with spin/fold angle φ', title_fontsize=12.5)
fig.suptitle('A regular island crosses the kick line at 25 J: kicks inside it trace nested closed curves', y=.975, **TITLE)
fig.text(.43, .012, 'The yellow and blue curves coincide (blue dots lie a median 0.006 from the yellow ones): one closed curve\n'
         'crosses the kick line twice, so two kicks lie on it. The red curve (p₂ = 2.15) is the outermost; it crosses the\n'
         'kick line again at p₂ = 2.65 and runs past the zoom box. The magenta kick (p₂ = 2.70) lies outside the island and its dots scatter.', fontsize=12.5, color='#b8bcc8')
save(fig, 'C15_island_on_kick_line_E25.png')

# =============== C16: every 25 J kick, by its spin/fold angle ===============
fig, (b1, b2) = plt.subplots(2, 1, figsize=(22, 13), sharex=True)
PH, TK_, TS_ = [], [], []
for m in kickline:
    ph = phi_deg(m['start'][2], m['start'][3])
    for q in (ph, (ph + 180) % 360):
        PH.append(q); TK_.append(m['thickness']); TS_.append(m['t_star_s'])
PH, TK_, TS_ = map(np.array, (PH, TK_, TS_)); o = np.argsort(PH); PH, TK_, TS_ = PH[o], TK_[o], TS_[o]
regm_ = TK_ < TH_THIN
b1.scatter(PH[~regm_], TK_[~regm_], s=28, color='#8a90a0', label='strobe dots fill an area: chaotic')
b1.scatter(PH[regm_], TK_[regm_], s=40, color='#ff5c8a', label='strobe dots on a thin curve: regular')
b1.axhline(TH_THIN, color='#e6e6e6', ls='--', lw=1); b1.axhline(TH_FULL, color='#e6e6e6', ls='--', lw=1)
b1.text(2, TH_THIN + .015, f'{TH_THIN}: below = regular', fontsize=12); b1.text(2, TH_FULL + .015, f'{TH_FULL}: above = chaotic', fontsize=12)
b1.set_ylabel('strobe-dot thickness (dimensionless)'); b1.set_ylim(-.05, .8); b1.legend(loc='center right', fontsize=12.5)
TSp = np.where(TS_ < 0, 400, TS_)
b2.scatter(PH[~regm_], TSp[~regm_], s=28, color='#8a90a0'); b2.scatter(PH[regm_], TSp[regm_], s=40, color='#ff5c8a')
b2.axhline(300, color='#c8ccd6', ls=':', lw=1); b2.text(2, 440, 'twin not parted within the 300 s run (drawn at 400 s)', fontsize=12, color='#c8ccd6')
b2.set_yscale('log'); b2.set_ylim(1, 900); b2.set_ylabel('twin parting time t* (s), log scale'); b2.set_xlabel('spin/fold angle φ of the kick = atan2(Y, X) (deg); K = X² + Y² = 25 J')
for ax in (b1, b2):
    for v, lab in ((0, 'spin axis'), (90, 'fold axis'), (180, 'spin axis'), (270, 'fold axis'), (60, 'α = 60°'), (120, '180° − α'), (240, '180° + α'), (300, '360° − α')):
        ax.axvline(v, color='#ffb347' if 'α' in lab else '#4fc3f7', lw=1, ls='-' if 'α' in lab else '--', alpha=.8)
        if ax is b1: ax.text(v + 1.5, .76, lab, fontsize=11.5, color='#ffb347' if 'α' in lab else '#4fc3f7')
    ax.set_xlim(0, 360); ax.set_xticks(range(0, 361, 30)); ax.grid(True, alpha=.5)
fig.suptitle('Every kick of 25 J, around the circle K = 25 J: which ones move regularly', y=.975, **TITLE)
fig.text(.06, .895, '161 kicks with ω₁ < 0 (300 s each) and their mirror images (θ, p) → (−θ, −p), which move the same way mirrored, at φ + 180°. '
         'Orange lines: the streak angle α = 60° from the spin axis.\n'
         'The kicks are spaced evenly in p₂, so φ is sampled unevenly: the gaps near 20° to 37° and 200° to 217° are angles not sampled.', **NOTE)
fig.subplots_adjust(left=.07, right=.98, top=.86, bottom=.08, hspace=.08)
save(fig, 'C16_all_kicks_E25_by_angle.png')
KL = dict(n=len(kickline), regular=int(sum(m['thickness'] < TH_THIN for m in kickline)), chaotic=int(sum(m['thickness'] > TH_FULL for m in kickline)),
          regular_phi_deg=sorted(round(phi_deg(m['start'][2], m['start'][3]), 2) for m in kickline if m['thickness'] < TH_THIN),
          regular_p2=sorted(round(m['start'][3], 3) for m in kickline if m['thickness'] < TH_THIN))

# ---------- results ----------
res = dict(kickline_E25=KL, island=[dict(start=m['start'], thickness=m['thickness'], t_star=m['t_star_s'], drift_J=m['energy_drift_max_J'], phi_deg=phi_deg(m['start'][2], m['start'][3])) for m in island], calibration=CAL, thresholds=dict(thin=TH_THIN, full=TH_FULL), files=files,
           panel=[dict(E=E, family=f, start=panel[(E, f)]['start'], E_start=panel[(E, f)]['E_start'],
                       thickness_300s=panel[(E, f)]['thickness'], dots_300s=panel[(E, f)]['n_strobe'],
                       thickness_3000s=longr[(E, f)]['thickness'], dots_3000s=longr[(E, f)]['n_strobe'], call=longr[(E, f)]['call'],
                       t_star_300s_run=panel[(E, f)]['t_star_s'], t_star_3000s_run=longr[(E, f)]['t_star_s'],
                       drift_300s_J=panel[(E, f)]['energy_drift_max_J'], drift_3000s_J=longr[(E, f)]['energy_drift_max_J'])
                  for E in ENERGIES for f in ('kick', 'release')],
           strobe_E25=[dict(label=m['label'], start=m['start'], dots=m['n_strobe'], thickness=m['thickness'], call=m['call'], t_star=m['t_star_s'],
                            drift_J=m['energy_drift_max_J']) for m in strobe],
           portrait_E25=dict(n=len(portrait), regular=len(reg), chaotic=len(cha), unclear=len(mid),
                             regular_starts=[dict(start=m['start'], thickness=m['thickness'], t_star=m['t_star_s']) for m in reg],
                             thickness_range_chaotic=[min(m['thickness'] for m in cha), max(m['thickness'] for m in cha)],
                             drift_max_J=max(m['energy_drift_max_J'] for m in portrait)))
json.dump(res, open(os.path.join(OUT, 'shells_results.json'), 'w'), indent=1)
print(json.dumps(res['kickline_E25'])); print(json.dumps(res['island'])); print(json.dumps(res['portrait_E25'], indent=1)); print(CAL)
