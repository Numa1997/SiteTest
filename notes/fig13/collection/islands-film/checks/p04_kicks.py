"""Point 4: are the islands film's kicks the same motions as the earlier films' kicks?
Earlier films start from crowd member 0 of tools/fig13/gift/crowds.json; the islands film from kick(40 J, phi) of tools/fig13/kaggle_control.py
(the same function as in kaggle_topology.py). Integrates both with the shared RK4 for 60 s and reports when the angles differ by > 0.1 rad.
Run from the repository root: python3 notes/fig13/collection/islands-film/checks/p04_kicks.py"""
import os, json, math
import numpy as np
os.environ['FIG13_SMOKE'] = '1'; os.environ['FIG13_OUT'] = '/tmp/fig13_p04'
src = open('tools/fig13/kaggle_control.py').read(); exec(src[:src.index('# ------------------------------------------------------------------ 1. the islands')])
cj = json.load(open('tools/fig13/gift/crowds.json'))
for name, key, phi in (('calm', 'calm', 80.86), ('wild', 'chaos', 21.09)):
    cr = cj['crowds'][key]; a = np.array([0, 0, cr['p1'][0], cr['p2'][0]]); b = kick(40.0, phi)
    print(name, 'earlier films:', a[2:].round(5), ' islands film:', b[2:].round(5), ' |dp| %.2e' % np.hypot(*(a - b)[2:]))
    qa, qb, hh, tpart = a.copy(), b.copy(), 0.05 / 120, None
    for n in range(int(60 / hh)):
        qa = np.array(rk4(*qa, hh)); qb = np.array(rk4(*qb, hh))
        if n % 120 == 0 and math.hypot(wrap(qa[0] - qb[0]), wrap(qa[1] - qb[1])) > 0.1: tpart = n * hh; break
    print('   angles differ by more than 0.1 rad from t =', None if tpart is None else round(tpart, 2), 's (None: not within 60 s)')
