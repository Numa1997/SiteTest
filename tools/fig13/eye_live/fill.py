# Fig. 13, eye watch, the 1024 fill (Numa, 9 Dec 2026: "Only the points that were not made"; the GPU output must slot exactly into the
# 512 data). Two things live here, shared by the Kaggle GPU job (kaggle_fill.py), its rehearsal and the merge (fill_merge.py):
#
# 1. The shared 1024 lattice. Coordinates x_k = -R + (k + 1)/1024 * 2R, k = 0..1023, R = sqrt(600); column k has spin X = x_k, row k has
#    fold Y = -x_k (row 0 = largest Y, as phys.grid). The 512 run's pixel centres are x_j = -R + (j + 1/2)/512 * 2R = x_(2j): so the 512
#    point (row i, column j) is the lattice point (2i, 2j), bit for bit ((2j + 1)/1024 and (j + 1/2)/512 are the same dyadic number). The
#    old points sit at even (row, column); the fill computes every disc point (X^2 + Y^2 <= 600 J) with an odd row or an odd column.
#    The lattice is the 512 grid refined by 2; its frame sits half a 1024 pixel off the plain 1024 grid of phys.grid(1024).
#
# 2. The integrator of dp_kernel.c, written once in Python and compiled twice by numba: for the GPU (cuda.jit device functions) and for
#    the processor (njit, the rehearsal). Same equations, constants, step, energy projection, gap marks and stop at parting:
#    RK4 at h = 0.417 ms; after every step each of pendulum and twin is moved back onto its own starting energy along grad H (one Newton
#    step); 4-D gap |(q1, q2, p1, p2) - twin|; T1, T2, TS = first steps at gap 1e-3, 1e-2, 1e-1; a parted point stops and keeps the state of
#    its parting step. All float64.
import math
import numpy as np
from phys import A, B, C, U1, U2, TI

N2 = 1024

def lattice(N=N2, Kmax=600.0):
    """Every disc point of the lattice: idx = row * N + col, row, col, X, Y, p1, p2, old (both even = a point of the 512 run)."""
    R = math.sqrt(Kmax); xs = -R + (np.arange(N) + 1.0) / N * 2 * R
    GX, GY = [a.ravel() for a in np.meshgrid(xs, -xs)]
    idx = np.flatnonzero(GX ** 2 + GY ** 2 <= Kmax)
    X, Y = GX[idx], GY[idx]; row, col = idx // N, idx % N
    p1 = TI[0, 0] * X + TI[0, 1] * Y; p2 = TI[1, 0] * X + TI[1, 1] * Y
    return dict(idx=idx, row=row, col=col, X=X, Y=Y, p1=p1, p2=p2, old=(row % 2 == 0) & (col % 2 == 0))

def rest_fix(S, p1, p2):
    """The lattice centre (X = Y = 0, row = col = 511) starts at rest. There grad H = 0 and the energy projection of dp_kernel.c divides 0 by 0,
    so the kernel turns that pendulum's state into NaN, in its own lane only (its twin, 1e-4 rad off, is unaffected and never parts). The
    exact solution is rest, so the state is set to 0 before it is checked or stored. The kernels stay untouched: a guard inside them would
    change the fast-math code and with it the last bits of every other point. Returns the mask of resting points; their energy error is
    measured against the twin's energy E0t (the engine's scale E0 is 0 there), every other point keeps the engine's scale E0."""
    r = (p1 == 0) & (p2 == 0); S[:4, r] = 0.0; return r

def old_to_512(row, col, N512=512):
    """Index into the 512 run's grid (phys.grid ravel index i * 512 + j) of the old lattice points (row, col) = (2i, 2j)."""
    return (row // 2) * N512 + col // 2

def build(jit):
    """The integrator compiled with `jit` (numba.cuda.jit(device=True) or numba.njit). Returns advance_one(S, TS, T1, T2, E0, E0t, i, k0,
    nsteps, h, thr2, thrA2, thrB2): advances point i (state S[:, i], 8 float64: pendulum q1 q2 p1 p2, twin q1 q2 p1 p2) from step k0 by
    nsteps steps, in place, unless it has parted (TS[i] >= 0)."""
    @jit
    def deriv(q1, q2, p1, p2):
        d = q1 - q2; cs = math.cos(d); sn = math.sin(d); det = A * B - C * C * cs * cs
        w1 = (B * p1 - C * cs * p2) / det; w2 = (A * p2 - C * cs * p1) / det; e = C * w1 * w2 * sn
        return w1, w2, -e - U1 * math.sin(q1), e - U2 * math.sin(q2)

    @jit
    def rk4(q1, q2, p1, p2, h):
        a1, a2, a3, a4 = deriv(q1, q2, p1, p2)
        b1, b2, b3, b4 = deriv(q1 + 0.5 * h * a1, q2 + 0.5 * h * a2, p1 + 0.5 * h * a3, p2 + 0.5 * h * a4)
        c1, c2, c3, c4 = deriv(q1 + 0.5 * h * b1, q2 + 0.5 * h * b2, p1 + 0.5 * h * b3, p2 + 0.5 * h * b4)
        d1, d2, d3, d4 = deriv(q1 + h * c1, q2 + h * c2, p1 + h * c3, p2 + h * c4)
        return (q1 + h / 6 * (a1 + 2 * b1 + 2 * c1 + d1), q2 + h / 6 * (a2 + 2 * b2 + 2 * c2 + d2),
                p1 + h / 6 * (a3 + 2 * b3 + 2 * c3 + d3), p2 + h / 6 * (a4 + 2 * b4 + 2 * c4 + d4))

    @jit
    def project(q1, q2, p1, p2, e0):
        d = q1 - q2; cs = math.cos(d); sn = math.sin(d); det = A * B - C * C * cs * cs
        w1 = (B * p1 - C * cs * p2) / det; w2 = (A * p2 - C * cs * p1) / det; e = C * w1 * w2 * sn
        Hn = 0.5 * (w1 * p1 + w2 * p2) + U1 * (1 - math.cos(q1)) + U2 * (1 - math.cos(q2))
        g1 = e + U1 * math.sin(q1); g2 = -e + U2 * math.sin(q2); g3 = w1; g4 = w2; gg = g1 * g1 + g2 * g2 + g3 * g3 + g4 * g4
        f = (Hn - e0) / gg
        return q1 - f * g1, q2 - f * g2, p1 - f * g3, p2 - f * g4

    @jit
    def advance_one(S, TS, T1, T2, E0, E0t, i, k0, nsteps, h, thr2, thrA2, thrB2):
        if TS[i] >= 0: return
        q1 = S[0, i]; q2 = S[1, i]; p1 = S[2, i]; p2 = S[3, i]; r1 = S[4, i]; r2 = S[5, i]; s1 = S[6, i]; s2 = S[7, i]
        e0 = E0[i]; e1 = E0t[i]; t1 = T1[i]; t2 = T2[i]; ts = -1; k = k0
        for _ in range(nsteps):
            k += 1
            q1, q2, p1, p2 = rk4(q1, q2, p1, p2, h); r1, r2, s1, s2 = rk4(r1, r2, s1, s2, h)
            q1, q2, p1, p2 = project(q1, q2, p1, p2, e0); r1, r2, s1, s2 = project(r1, r2, s1, s2, e1)
            gap = (q1 - r1) * (q1 - r1) + (q2 - r2) * (q2 - r2) + (p1 - s1) * (p1 - s1) + (p2 - s2) * (p2 - s2)
            if t1 < 0 and gap >= thrA2: t1 = k
            if t2 < 0 and gap >= thrB2: t2 = k
            if gap >= thr2:
                ts = k; break
        S[0, i] = q1; S[1, i] = q2; S[2, i] = p1; S[3, i] = p2; S[4, i] = r1; S[5, i] = r2; S[6, i] = s1; S[7, i] = s2
        TS[i] = ts; T1[i] = t1; T2[i] = t2
    return advance_one

def cpu_advance():
    """Processor version (numba njit, parallel over points), for the rehearsal: advance(S, TS, T1, T2, E0, E0t, act, k0, nsteps, h, thr2,
    thrA2, thrB2) advances the points listed in act."""
    from numba import njit, prange
    one = build(njit)
    @njit(parallel=True)
    def advance(S, TS, T1, T2, E0, E0t, act, k0, nsteps, h, thr2, thrA2, thrB2):
        for j in prange(act.size):
            one(S, TS, T1, T2, E0, E0t, act[j], k0, nsteps, h, thr2, thrA2, thrB2)
    return advance

def gpu_advance():
    """GPU version: advance(dS, dTS, dT1, dT2, dE0, dE0t, dact, k0, nsteps, h, thr2, thrA2, thrB2), one thread per listed point."""
    global cuda
    from numba import cuda      # a module global, as numba's CUDA compiler (and its simulator) expect inside a kernel
    one = build(cuda.jit(device=True, inline=True))
    @cuda.jit
    def kern(S, TS, T1, T2, E0, E0t, act, k0, nsteps, h, thr2, thrA2, thrB2):
        j = cuda.grid(1)
        if j < act.size: one(S, TS, T1, T2, E0, E0t, act[j], k0, nsteps, h, thr2, thrA2, thrB2)
    def advance(dS, dTS, dT1, dT2, dE0, dE0t, dact, k0, nsteps, h, thr2, thrA2, thrB2):
        n = dact.size
        if n: kern[(n + 127) // 128, 128](dS, dTS, dT1, dT2, dE0, dE0t, dact, k0, nsteps, h, thr2, thrA2, thrB2); cuda.synchronize()
    return advance
