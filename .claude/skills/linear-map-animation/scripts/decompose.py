"""Split the straightening of a 2 x 2 quadratic form into shear, stretch and turn.
Usage: decompose.py a b c [--target "t11 t12 t21 t22"]
K = a x^2 + 2 b x y + c y^2 with a > 0 and a c > b^2. Numbers may be fractions such as 6/7.
Prints T = Q D S with K = |T (x, y)|^2: the shear S = [[1, b/a], [0, 1]] (x -> x + (b/a) y), the stretch D, the rotation Q
(chosen to match --target when given, else none), T, its inverse and determinant, the tilt of the ellipses, and the angle
between the x and y axes measured by K. Checks T^T T = G to 1e-12."""
import sys
from fractions import Fraction
import numpy as np

args = sys.argv[1:]; target = None
if '--target' in args:
    i = args.index('--target'); target = np.array([float(v) for v in args[i + 1].split()]).reshape(2, 2); del args[i:i + 2]
a, b, c = (float(Fraction(v)) for v in args[:3])
assert a > 0 and a * c > b * b, 'the form must be positive: a > 0 and a c > b^2'
G = np.array([[a, b], [b, c]])
S = np.array([[1, b / a], [0, 1]])                         # completing the square: K = a (x + (b/a) y)^2 + (det/a) y^2
D = np.diag([np.sqrt(a), np.sqrt((a * c - b * b) / a)])
R = D @ S                                                  # upper triangular, R^T R = G
if target is not None:
    Q = target @ np.linalg.inv(R); U, _, Vt = np.linalg.svd(Q); Q = U @ Vt   # nearest rotation
    if np.linalg.det(Q) < 0: raise SystemExit('the target includes a reflection; it is not a rotation of this form')
else:
    Q = np.eye(2)
T = Q @ R
assert np.allclose(T.T @ T, G, atol=1e-12), 'T^T T differs from G'
deg = np.degrees
print('form K = %.6g x^2 + %.6g xy + %.6g y^2' % (a, 2 * b, c))
print('shear    x -> x + (%.6g) y      (amount s = %.6g)' % (b / a, -b / a))
print('stretch  across x %.6g, up x %.6g' % (D[0, 0], D[1, 1]))
print('turn     %.6f degrees' % deg(np.arctan2(Q[1, 0], Q[0, 0])))
print('T        [[%.6f, %.6f], [%.6f, %.6f]]' % tuple(T.ravel()))
print('inverse  [[%.6f, %.6f], [%.6f, %.6f]]' % tuple(np.linalg.inv(T).ravel()))
print('det T    %.6f (never zero: the map can be undone)' % np.linalg.det(T))
w, V = np.linalg.eigh(G); ax = V[:, 0]; tilt = deg(np.arctan2(ax[1], ax[0])); tilt = (tilt + 90) % 180 - 90
print('long axis of the ellipses at %.6f degrees from x; length ratio %.6f; the x and y axes stand at %.6f degrees measured by K' % (tilt, np.sqrt(w[1] / w[0]), deg(np.arccos(b / np.sqrt(a * c)))))
if target is not None: print('largest difference from the target: %.2e' % np.abs(T - target).max())
