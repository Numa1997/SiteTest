# Fig. 13, big-space plots session (5 December 2026): the energy stack of kicks in 3-D with PyVista (VTK, off-screen OSMesa/EGL), painted
# only from the arrays of rings_cpu.py (or the GPU rings job, same layout). Each start is a vertex (X, Y, height) with
# X = sqrt(E) cos(phi), Y = sqrt(E) sin(phi); the height is E (upright) or -E (flipped: 0 J on top, the tree's head). The vertex colour is
# its parting time on the fixed Fig. 13 scale (tools/fig13/watch_scale.py); black = not parted within its watch.
#   python3 tree_pyvista.py RUNDIR OUTDIR [film]
import sys, os, json, math
import numpy as np, pyvista as pv
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tools', 'fig13')); import watch_scale as S
RUN, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True); FILM = len(sys.argv) > 3
E = np.load(os.path.join(RUN, 'E.npy')); phi = np.load(os.path.join(RUN, 'phi.npy'))
if os.path.exists(os.path.join(RUN, 'tstar_s.npy')): T = np.load(os.path.join(RUN, 'tstar_s.npy')).astype(float); WS = float(np.load(os.path.join(RUN, 'watch_s.npy')).max())
else:
    A = json.load(open(os.path.join(RUN, 'A.json'))); TS = np.load(os.path.join(RUN, 'A_tsteps.npy')); T = np.where(TS[..., 1] >= 0, TS[..., 1] * A['step_s'], -1.0); WS = A['watch_s']
WTXT = 'watched to 958 s (3000 units, tail method)' if WS > 900 else 'watched to 95.8 s (300 units) only'
REF = [4.24, 8.23, 9.8, 22.4, 29.4, 35.9, 38.8, 39.2]
nE, nphi = T.shape; RGB = (S.colour(T, WS)).astype(np.uint8)
ZS = 0.12 * 200 / max(200.0, float(E[-1]))                        # vertical scale: the stack is always 24 sqrt(J) tall (0.12 per J for 200 J)
def mesh(flip):
    Pp = np.concatenate([phi, [2 * np.pi]]); PP, EE = np.meshgrid(Pp, E); X = np.sqrt(EE) * np.cos(PP); Y = np.sqrt(EE) * np.sin(PP); Z = (-EE if flip else EE) * ZS
    g = pv.StructuredGrid(X, Y, Z); col = np.concatenate([RGB, RGB[:, :1]], 1)
    g.point_data['rgb'] = col.transpose(1, 0, 2).reshape(-1, 3)        # StructuredGrid points run with the first axis fastest (Fortran order)
    return g
def rings(p, flip, labels=True):
    ph = np.linspace(0, 2 * np.pi, 361)
    for r in REF + [r_ for r_ in (100, 150, 200, 300, 400, 500, 600) if r_ <= E[-1]]:
        pts = np.c_[1.006 * math.sqrt(r) * np.cos(ph), 1.006 * math.sqrt(r) * np.sin(ph), np.full(ph.size, (-r if flip else r) * ZS)]
        p.add_mesh(pv.lines_from_points(pts), color='white', line_width=1.5, opacity=0.8)
        if labels and r >= 9.8 and r not in (35.9, 38.8, 39.2, 8.23):           # labels in one column beside the stack, at the ring's height (no overlap)
            p.add_point_labels([[-1.18 * math.sqrt(E[-1]), 0.0, pts[0, 2]]], [f'{r:g} J'], font_size=13, text_color='white', shape=None, show_points=False, always_visible=True)
def scene(flip, size=(1600, 1400), labels=True):
    p = pv.Plotter(off_screen=True, window_size=size); p.set_background('#0b0b12'); p.add_mesh(mesh(flip), scalars='rgb', rgb=True, lighting=False)
    rings(p, flip, labels)
    p.add_text(('Flipped (energy downward): head at 0 J on top' if flip else 'Upright: the kick bowl K = X² + Y² = E') +
               f'\nKicks on {nE} rings 0…{E[-1]:g} J × {nphi} angles; colour = parting time t*, {WTXT}; black = not parted\n'
               f'Height: energy E (1 J drawn as {ZS} √J); across: spin X, fold Y (√J). Rings: ' + ', '.join(f'{r:g}' for r in REF) + ' J and every 100 J',
               position='upper_left', font_size=11, color='white')
    return p
if __name__ == '__main__':
    views = dict(flipped_side=(True, 8), flipped_low=(True, -30), flipped_high=(True, 45), upright_side=(False, 20))
    for nm, (flip, el) in views.items():
        p = scene(flip, labels=(nm.endswith('side'))); p.camera_position = 'xz'; p.camera.azimuth = -35; p.camera.elevation = el; p.camera.zoom(1.25)
        p.screenshot(os.path.join(OUT, f'tree_pv_{nm}.png')); p.close(); print('wrote', nm, flush=True)
    if FILM:
        p = scene(True, (1280, 1100), labels=False); p.camera_position = 'xz'; p.camera.elevation = 10; p.camera.zoom(1.2)
        p.open_movie(os.path.join(OUT, 'tree_flipped_turntable.mp4'), framerate=30, quality=9)
        sm = lambda u: u * u * u * (u * (6 * u - 15) + 10)               # smootherstep: slow in, slow out
        NF = 30 * 24; az0 = p.camera.azimuth; el0 = p.camera.elevation
        for i in range(NF):
            u = sm(i / (NF - 1)); p.camera.azimuth = az0 + 360 * u; p.camera.elevation = el0 + 30 * math.sin(math.pi * u); p.write_frame()
        p.close(); print('wrote film', flush=True)
