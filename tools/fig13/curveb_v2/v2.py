"""The Fig. 13 colour scale v2 (approved 8 December 2026), exactly as stored in R2 data/fig13/scale-tests/2026-12-08/fig13-scale-v2.json:
s(t) linear in ln t between the knots (clamped), after t_end the open tail s_tail / (1 + log10(t / t_end)); colour = lut_1024[round(1023 s)];
black where t* < 0 (not parted) or t* > the watch. Same rule as tools/fig13/film14_v2/paint.py, checked against the file's own python function."""
import json
import numpy as np
J = None
def load(path):
    global J, KN, LUT, T_END, S_TAIL
    J = json.load(open(path)); KN = np.array(J['knots'], float); LUT = np.array(J['lut_1024'], np.uint8); T_END, S_TAIL = J['t_end'], J['s_tail']
    ns = {}; exec(J['functions']['python'], ns)
    for tt in [0.2, 0.3, 1, 2.036, 5.4, 15.5, 31.9, 189.3, 319.4, 958, 2000, 2e4]:
        assert tuple(ns['fig13_rgb'](tt, J['knots'], J['lut_1024'])) == tuple(int(v) for v in LUT[int(np.round(s_of(tt) * 1023))]), tt
    return J
def s_of(t):
    t = np.asarray(t, float); s = np.interp(np.log(np.clip(t, 1e-12, None)), np.log(KN[:, 0]), KN[:, 1])
    return np.where(t > T_END, S_TAIL / (1 + np.log10(np.maximum(t, T_END) / T_END)), s)
def colour(t, watch):
    """uint8 sRGB of each parting time t (s); black where not parted (t < 0 or NaN) or later than the watch"""
    t = np.asarray(t, float); never = ~(t >= 0) | (t > watch * (1 + 1e-9))
    rgb = LUT[np.round(s_of(np.where(never, 1.0, t)) * 1023).astype(int)].copy(); rgb[never] = 0; return rgb
