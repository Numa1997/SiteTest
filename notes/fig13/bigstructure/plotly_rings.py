# Fig. 13, big-space plots session (5 December 2026): the energy stack of kicks as an interactive 3-D page (Plotly, WebGL), painted only
# from the arrays of rings_cpu.py. Height = energy (flipped: downward, the tree's head on top); across = spin X, fold Y (sqrt J).
# Colour = parting time t* on the fixed Fig. 13 scale (log time; black = not parted within the watch).   python3 plotly_rings.py RUNDIR OUT.html
import sys, os, json, math
import numpy as np, plotly.graph_objects as go
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tools', 'fig13')); import watch_scale as S
RUN, OUT = sys.argv[1], sys.argv[2]
E = np.load(os.path.join(RUN, 'E.npy')); phi = np.load(os.path.join(RUN, 'phi.npy'))
if os.path.exists(os.path.join(RUN, 'tstar_s.npy')): T = np.load(os.path.join(RUN, 'tstar_s.npy')).astype(float); WS = float(np.load(os.path.join(RUN, 'watch_s.npy')).max())
else:
    A = json.load(open(os.path.join(RUN, 'A.json'))); TS = np.load(os.path.join(RUN, 'A_tsteps.npy')); T = np.where(TS[..., 1] >= 0, TS[..., 1] * A['step_s'], -1.0); WS = A['watch_s']
WTXT = 'watched to 958 s (3000 units, tail method)' if WS > 900 else 'watched to 95.8 s (300 units) only'
lo, hi = math.log10(S.T_LO), math.log10(S.T_HI); cmin = lo - 0.05 * (hi - lo)
def val(t): return np.where((t < 0) | (t > WS * (1 + 1e-9)), cmin, np.log10(np.clip(t, S.T_LO, S.T_HI)))
x0 = (lo - cmin) / (hi - cmin); cs = [[0.0, 'rgb(0,0,0)'], [x0 * 0.999, 'rgb(0,0,0)']]
for s_, c in S.ANCHORS: cs.append([x0 + (1 - x0) * (math.log10(s_) - lo) / (hi - lo), f'rgb({int(c[0]*255)},{int(c[1]*255)},{int(c[2]*255)})'])
Pp = np.concatenate([phi, [2 * np.pi]]); PP, EE = np.meshgrid(Pp, E); X = np.sqrt(EE) * np.cos(PP); Y = np.sqrt(EE) * np.sin(PP)
V = val(np.concatenate([T, T[:, :1]], 1)); TT = np.concatenate([T, T[:, :1]], 1)
fig = go.Figure()
fig.add_surface(x=X, y=Y, z=-EE, surfacecolor=V, colorscale=cs, cmin=cmin, cmax=hi, customdata=np.stack([EE, np.degrees(PP), TT], -1),
                colorbar=dict(title='t* (s)', tickvals=[math.log10(v) for v in (0.3, 1, 3, 10, 30, 96, 300, 958)], ticktext=['0.3', '1', '3', '10', '30', '96', '300', '958'], len=0.7),
                hovertemplate='E %{customdata[0]:.1f} J, φ %{customdata[1]:.1f}°<br>t* %{customdata[2]:.2f} s (−1: not parted)<extra></extra>')
ph = np.linspace(0, 2 * np.pi, 200)
for r in (4.24, 9.8, 22.4, 29.4, 39.2, 100, 150, 200):
    fig.add_scatter3d(x=1.01 * math.sqrt(r) * np.cos(ph), y=1.01 * math.sqrt(r) * np.sin(ph), z=np.full(ph.size, -r), mode='lines', line=dict(color='white', width=3),
                      name=f'{r} J', showlegend=False, hoverinfo='name')
tz = list(range(0, int(E[-1]) + 1, 25))
fig.update_layout(title=dict(text=f'Kicks stacked by energy, flipped: 0 J on top (the tree\'s head), {E[-1]:g} J at the bottom. {len(E)} rings × {len(phi)} angles.<br>'
                                  f'Colour: parting time t* (twin θ₁ + 1e-4 rad, gap 0.1), {WTXT}; black = not parted. White rings: 4.24, 9.8, 22.4, 29.4, 39.2, 100, 150, 200 J.', font=dict(size=13)),
                  scene=dict(xaxis_title='spin X (√J)', yaxis_title='fold Y (√J)', zaxis=dict(title='energy E (J), downward', tickvals=[-z for z in tz], ticktext=[str(z) for z in tz],
                             color='white', backgroundcolor='#14141e', gridcolor='#333'), aspectmode='manual', aspectratio=dict(x=1, y=1, z=1.1), bgcolor='#0b0b12',
                             xaxis=dict(color='white', backgroundcolor='#14141e', gridcolor='#333'), yaxis=dict(color='white', backgroundcolor='#14141e', gridcolor='#333'),
                             camera=dict(eye=dict(x=1.6, y=-1.6, z=0.3))),
                  paper_bgcolor='#0b0b12', font=dict(color='white'), margin=dict(l=0, r=0, t=80, b=0))
fig.write_html(OUT, include_plotlyjs='cdn', full_html=True); print(OUT, os.path.getsize(OUT))
