"""Fig. 9, Driven oscillator: the reference model behind `simulations/driven-oscillator.html`.

The setup. A block of mass m = 1 kg on a spring k with a damper c, pushed by F0 cos(W t), and a controller that adds
u = Kp (r - x) + Ki z - Kd v, with z = integral of (r - x). So

    m x'' + (c + Kd) x' + (k + Kp) x - Ki z = F0 cos(W t) + Kp r,        z' = r - x                    (1)

The equation is linear with constant coefficients. x(t) is the steady swing (closed form) plus a free motion h(t)
that starts from whatever the release state leaves over, and that free motion obeys

    h''' + (c + Kd) h'' + (k + Kp) h' + Ki h = 0                       (m = 1)                          (2)

In the time tau = sqrt(k + Kp) t this reads, with only two numbers left,

    G''' + alpha G'' + G' + kappa G = 0,    alpha = (c + Kd) / sqrt(k + Kp),    kappa = Ki / (k + Kp)^1.5   (3)

With G(0) = G'(0) = 0, G''(0) = 1, any free motion with initial values h0, h1, h2 (derivatives in tau) is

    h = h0 (G'' + alpha G' + G) + h1 (G' + alpha G) + h2 G                                              (4)

so the push, the target and the release state only weigh G, G' and G''. Those three are what is stored.

Grid. alpha nodes even in asinh(alpha / 0.02), 81 of them up to 11.7; rho = kappa / alpha nodes even in
asinh(rho / 0.001), 44 of them from 0 to 1, where rho = 1 is the edge between decaying and growing motion. The page
reads a 4 x 4 cubic blend of the nodes and a 4-point cubic in tau (step 0.125, up to 736, which is 60 s at the
stiffest setting).

Method: the exact one-step matrix exp(A dtau), by scaling and squaring of its series, in IEEE float64 (NumPy).

Files:
    g.pack      one block per node, number i_alpha * n_rho + j_rho: zlib of uint32 n, float64 scale[3], then int16
                G, G', G'' [n] (value = integer * scale). A node stops where it has settled (or at tau = 736); the
                page holds its last value.
    g.idx       40 bytes per block: uint32 offset, uint32 length, SHA-256. A browser fetches the 16 blocks of its
                setting by byte range and checks each against this list.
    driven_oscillator.json   every parameter, the layout and the checks

Checks written into the output: the stored table against mpmath-free exact solutions from the roots of (3) at
random nodes, and the blend error over random slider states.
Usage: python3 driven_oscillator.py [out_dir]"""
import hashlib, json, math, os, struct, sys, time, zlib
import numpy as np

A0, R0 = 0.02, 0.001
DU = 0.09
NA = int(math.ceil(math.asinh(11.7 / A0) / DU)) + 2
LOW, FINE = 0.4, 0.015                           # rho nodes: even in asinh below LOW, every FINE from there to 1
_n = int(math.ceil(math.asinh(LOW / R0) / 0.2))
RHO = np.concatenate([R0 * np.sinh(np.arange(_n) * math.asinh(LOW / R0) / _n), np.linspace(LOW, 1, int(round((1 - LOW) / FINE)) + 1)])
W = np.arcsinh(RHO / R0)                         # the coordinate in which the page's cubic runs along rho
NR = RHO.size
DTAU = 0.125
NTAU = int(round(736 / DTAU)) + 1
SETTLED = 3e-5                                   # a node ends where all three stay this close to their last value


def alpha_node(i):
    return A0 * np.sinh(i * DU)


def solve(al, ka, taus_n, dtau):
    """G, G', G'' [taus_n, 3, nodes] for arrays of (alpha, kappa), by the exact matrix step."""
    n = al.size
    A = np.zeros((n, 3, 3)); A[:, 0, 1] = 1; A[:, 1, 2] = 1; A[:, 2, 0] = -ka; A[:, 2, 1] = -1; A[:, 2, 2] = -al
    M = A * dtau
    s = max(0, int(math.ceil(math.log2(max(1e-9, np.abs(M).sum(2).max()) / 0.5))))
    M = M / 2 ** s
    E = np.broadcast_to(np.eye(3), (n, 3, 3)).copy(); T = E.copy()
    for q in range(1, 18):
        T = T @ M / q; E = E + T
    for _ in range(s):
        E = E @ E
    y = np.zeros((n, 3)); y[:, 2] = 1
    out = np.empty((taus_n, 3, n))
    for i in range(taus_n):
        out[i] = y.T
        y = np.einsum("nij,nj->ni", E, y)
    return out


def table_row(i):
    """Every rho node of alpha node i: list of (int16 [3, n], scale [3])."""
    al = np.full(NR, alpha_node(i))
    Y = solve(al, al * RHO, NTAU, DTAU)
    nodes = []
    for j in range(NR):
        y = Y[:, :, j].T
        live = np.nonzero((np.abs(y - y[:, -1:]) > SETTLED).any(0))[0]
        n = min(NTAU, int(live[-1]) + 3 if live.size else 4)
        y = y[:, :n]
        scale = np.maximum(np.abs(y).max(1), 1e-12) / 32767
        nodes.append((np.round(y / scale[:, None]).astype("<i2"), scale))
    return nodes


def node_block(q, scale):
    """One node as stored: zlib of uint32 n, three float64 scales, then int16 G, G', G'' [n]."""
    return zlib.compress(struct.pack("<I3d", q.shape[1], *scale) + q.tobytes(), 9)


def read(nodes, j, tau):
    """4-point cubic in tau from one row's node j: [3, tau.size]."""
    q, scale = nodes[j]
    y = q * scale[:, None]
    n = y.shape[1]
    f = tau / DTAU
    i = np.clip(f.astype(int) - 1, 0, NTAU - 4)
    t = f - i
    w = [-(t - 1) * (t - 2) * (t - 3) / 6, t * (t - 2) * (t - 3) / 2, -t * (t - 1) * (t - 3) / 2, t * (t - 1) * (t - 2) / 6]
    return sum(w[m][None, :] * y[:, np.minimum(i + m, n - 1)] for m in range(4))


def stencil(u, n):
    """The four nodes and weights of a cubic at position u (in node units) on n nodes."""
    i = min(max(int(u) - 1, 0), n - 4)
    t = u - i
    return i, [-(t - 1) * (t - 2) * (t - 3) / 6, t * (t - 2) * (t - 3) / 2, -t * (t - 1) * (t - 3) / 2, t * (t - 1) * (t - 2) / 6]


def stencil_rho(w):
    """The same along rho, whose nodes are not evenly spaced: Lagrange weights on the nodes' own w."""
    j = min(max(int(np.searchsorted(W, w, "right")) - 2, 0), NR - 4)
    x = W[j:j + 4]
    return j, [float(np.prod([(w - x[m]) / (x[c] - x[m]) for m in range(4) if m != c])) for c in range(4)]


def blend(rows, al, ka, tau):
    """G, G', G'' at (alpha, kappa) from the stored rows, as the page reads them."""
    iu, wu = stencil(math.asinh(al / A0) / DU, NA)
    iw, ww = stencil_rho(math.asinh(ka / al / R0))
    out = 0
    for a in range(4):
        for b in range(4):
            out = out + wu[a] * ww[b] * read(rows[iu + a], iw + b, tau)
    return out


def exact(al, ka, tau):
    """G, G', G'' from the three roots of s^3 + alpha s^2 + s + kappa = 0 (distinct roots)."""
    s = np.roots([1, al, 1, ka]).astype(complex)
    out = np.zeros((3, tau.size), complex)
    for i in range(3):
        d = np.prod([s[i] - s[j] for j in range(3) if j != i])
        e = np.exp(s[i] * tau) / d
        out += np.stack([e, s[i] * e, s[i] ** 2 * e])
    return out.real


def checks(rows, seed=1):
    rng = np.random.default_rng(seed)
    tau = np.arange(0, 700, 0.37)
    node_err = 0.0
    for _ in range(300):
        i, j = int(rng.integers(1, NA)), int(rng.integers(1, NR - 1))
        al, ka = float(alpha_node(i)), float(alpha_node(i) * RHO[j])
        tt = np.arange(0, 2000) * DTAU * 2
        node_err = max(node_err, float(np.max(np.abs(read(rows[i], j, tt) - exact(al, ka, tt)))))
    errs = []
    while len(errs) < 400:
        k, z, Kp, Kd = rng.uniform(1.5, 90), rng.uniform(0.01, 0.9), rng.uniform(0, 60), rng.uniform(0, 12)
        Ki = rng.uniform(0.5, 60)
        b = k + Kp; al = (2 * z * math.sqrt(k) + Kd) / math.sqrt(b); ka = Ki / b ** 1.5
        if ka > al:
            continue
        tt = tau[tau <= math.sqrt(b) * 60]
        errs.append(float(np.max(np.abs(blend(rows, al, ka, tt) - exact(al, ka, tt)))))
    errs = np.array(errs)
    return dict(node_worst_error=node_err, blend_states=int(errs.size), blend_median=float(np.median(errs)),
                blend_99=float(np.quantile(errs, 0.99)), blend_worst=float(errs.max()))


def run(out_dir="."):
    t0 = time.time()
    os.makedirs(out_dir, exist_ok=True)
    rows, off = [], 0
    with open(os.path.join(out_dir, "g.pack"), "wb") as fp, open(os.path.join(out_dir, "g.idx"), "wb") as fi:
        for i in range(NA):
            rows.append(table_row(i))
            for q, scale in rows[-1]:                       # block number i * NR + j
                data = node_block(q, scale)
                fp.write(data)
                fi.write(struct.pack("<II", off, len(data)) + hashlib.sha256(data).digest())
                off += len(data)
    c = checks(rows)
    total = sum(os.path.getsize(os.path.join(out_dir, f)) for f in os.listdir(out_dir) if f.endswith((".pack", ".idx")))
    passed = c["node_worst_error"] < 3e-4 and c["blend_99"] < 1e-3 and c["blend_worst"] < 0.01
    hdr = dict(model="driven_oscillator", version=1,
               params=dict(m=1, A0=A0, R0=R0, du=DU, rho=[float(v) for v in RHO], n_alpha=NA, n_rho=NR, dtau=DTAU, n_tau=NTAU, settled=SETTLED),
               layout="g.pack: block i_alpha * n_rho + j_rho = zlib of <I3d (n, scales) and int16 G, G', G'' [n]; g.idx: <II + SHA-256 per block",
               checks=c, checks_passed=bool(passed), bytes=total, wall_s=round(time.time() - t0, 1))
    json.dump(hdr, open(os.path.join(out_dir, "driven_oscillator.json"), "w"), indent=1)
    print(json.dumps(hdr, indent=1))
    return hdr


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else ".")
