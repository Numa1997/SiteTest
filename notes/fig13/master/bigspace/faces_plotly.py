# Interactive 3-D (Plotly, WebGL): the two faces of one energy, rotatable in the browser. Height = energy (J); colour = parting time t*
# on the fixed Fig. 13 scale (log time; black = not parted within 95.8 s). Left surface: releases from rest, V(theta1, theta2).
# Right surface: kicks on spin/fold axes, K = X^2 + Y^2, shifted aside. Lines: the two periodic families (the X), on both faces.
import sys, json, math, os
import numpy as np, plotly.graph_objects as go
sys.path.insert(0, '/home/user/SiteTest/tools/fig13'); import watch_scale as S
D = '/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad/'; OUT = D + 'bigspace/bowls/two-faces-interactive.html'
WS = 300 * S.UNIT; U1, U2 = 14.7, 4.9
lo, hi = math.log10(S.T_LO), math.log10(WS); a = S.ANCHORS
def val(t): return np.where((t < 0) | (t > WS), lo - 0.05 * (hi - lo), np.log10(np.clip(t, S.T_LO, WS)))
cs = [[0.0, 'rgb(0,0,0)'], [0.0476, 'rgb(0,0,0)']]                                 # below the scale: not parted
for s_, c in a:
    if s_ <= WS * 1.0001:
        x = 0.0476 + 0.9524 * (math.log10(max(s_, S.T_LO)) - lo) / (hi - lo); cs.append([min(1, x), f'rgb({int(c[0]*255)},{int(c[1]*255)},{int(c[2]*255)})'])
cs[-1][0] = 1.0; cmin = lo - 0.05 * (hi - lo)
z = np.load(D + 'ratio/angle_map.npz'); ta = z['tstar_s'][::2, ::2]; th = z['theta'][::2]; T1, T2 = np.meshgrid(th, th[::-1])
V = U1 * (1 - np.cos(T1)) + U2 * (1 - np.cos(T2))
eye = np.load(D + 'deep/eye_t_3000.npy'); s = 12; tk = eye[s // 2::s, s // 2::s]; H, W = tk.shape
p1 = -14.4 + (np.arange(W) * s + s / 2 + .5) / 3840 * 28.8; p2 = 8.1 - (np.arange(H) * s + s / 2 + .5) / 2160 * 16.2; P1, P2 = np.meshgrid(p1, p2)
KX = np.sqrt(3) / 4 * (P1 + P2); KY = np.sqrt(3 / 7) / 4 * (11 * P2 - 5 * P1); KE = KX ** 2 + KY ** 2; cap = KE > 60
KE = np.where(cap, np.nan, KE); DX = 10.0
fam = json.load(open(D + 'bigspace/X/xperiodic.json'))['families']; FC = ['#ff3030', '#20e0ff']; NM = ['in-phase periodic motions', 'anti-phase periodic motions']
fig = go.Figure()
fig.add_surface(x=T1, y=T2, z=V, surfacecolor=val(ta), colorscale=cs, cmin=cmin, cmax=hi, showscale=True, name='releases (spins 0)',
                colorbar=dict(title='t* (s)', tickvals=[math.log10(x) for x in (0.3, 1, 3, 10, 30, 96)], ticktext=['0.3', '1', '3', '10', '30', '96'], len=0.6),
                hovertemplate='release θ₁ %{x:.2f} rad, θ₂ %{y:.2f} rad<br>energy %{z:.1f} J<extra></extra>')
fig.add_surface(x=KX + DX, y=KY, z=KE, surfacecolor=val(tk), colorscale=cs, cmin=cmin, cmax=hi, showscale=False, name='kicks (angles 0)',
                hovertemplate='kick: spin X %{customdata[0]:.2f}, fold Y %{customdata[1]:.2f} √J<br>energy %{z:.1f} J<extra></extra>', customdata=np.stack([KX, KY], -1))
for f, c, nm in zip(fam, FC, NM):
    A_ = np.array([[q['th1'], q['th2'], q['E']] for q in f]); K_ = np.array([[np.sqrt(3) / 4 * (q['kick'][0] + q['kick'][1]), np.sqrt(3 / 7) / 4 * (11 * q['kick'][1] - 5 * q['kick'][0]), q['E']] for q in f])
    for sg, show in ((1, True), (-1, False)):
        fig.add_scatter3d(x=sg * A_[:, 0], y=sg * A_[:, 1], z=A_[:, 2] + 0.5, mode='lines', line=dict(color=c, width=8), name=nm, legendgroup=nm, showlegend=show)
        fig.add_scatter3d(x=sg * K_[:, 0] + DX, y=sg * K_[:, 1], z=K_[:, 2] + 0.5, mode='lines', line=dict(color=c, width=8), name=nm, legendgroup=nm, showlegend=False)
ph = np.linspace(0, 2 * np.pi, 200)
for lv in (9.8, 29.4, 39.2):
    r = math.sqrt(lv); fig.add_scatter3d(x=r * np.cos(ph) + DX, y=r * np.sin(ph), z=np.full(ph.size, lv + 0.3), mode='lines', line=dict(color='white', width=3), showlegend=False, hoverinfo='skip')
fig.update_layout(title=dict(text='The two faces of one energy. Left: releases from rest, height = potential energy V(θ₁, θ₂). Right: kicks, height = kinetic energy K = X² + Y² on spin/fold axes.<br>'
                                  'Colour: parting time t* (twin 0.0001 rad apart, gap 0.1, watched 95.8 s; black = not parted). Lines: the periodic motions behind the X. White rings: 9.8, 29.4, 39.2 J.', font=dict(size=13)),
                  scene=dict(xaxis_title='θ₁ (rad)  |  right: spin X + 10 (√J)', yaxis_title='θ₂ (rad)  |  right: fold Y (√J)', zaxis_title='energy (J)', aspectmode='manual', aspectratio=dict(x=2.2, y=1, z=0.9),
                             bgcolor='#0b0b12', camera=dict(eye=dict(x=0.25, y=-2.3, z=1.15), center=dict(x=0, y=0, z=-0.15)),
                             xaxis=dict(color='white', backgroundcolor='#14141e', gridcolor='#333'), yaxis=dict(color='white', backgroundcolor='#14141e', gridcolor='#333'), zaxis=dict(color='white', range=[0, 60], backgroundcolor='#14141e', gridcolor='#333')),
                  paper_bgcolor='#0b0b12', font=dict(color='white'), legend=dict(x=0.01, y=0.9), margin=dict(l=0, r=0, t=90, b=0))
fig.write_html(OUT, include_plotlyjs='cdn', full_html=True); print(OUT, os.path.getsize(OUT))
