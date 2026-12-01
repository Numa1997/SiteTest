Update on your energy fix, and a new request. Everything you need is here.

SAME SYSTEM AS BEFORE: JAX particle-grid (APIC) solver, MAC grid, incompressible stout (rho 1007 kg/m^3) with a foam layer
(rho_foam 271.89 kg/m^3, EVP: G 166.44 Pa, tau_y 5.415 Pa, s = tau_y + A1 gp^0.47 + A2 gp^0.70). Step: P2G (face mass M_f, F_dev)
-> viscosity, wall friction -> F_dev kick -> gravity -> pressure projection -> extrapolate -> G2P -> return map.

WHAT WE DID: your grad_projected (C from the post-projection velocity before extrapolation, 2-layer Neumann extension, post-G2P
positions) plus the Hughes-Winget increment, behind flags, tested on a 3 mm free slosh (push 3.4 m/s^2 for 0.15 s, window 0.2-1.0 s).

RESULTS (mJ; old C from the final extrapolated field in brackets):
- Rotation check (pure spin 30 rad/s, 1000 steps): stress 1.4e-7 Pa, no plastic work (was 7.48 Pa). WORKED.
- Default path with flags off: bit-for-bit identical to the old code. WORKED.
- Mechanical loss -d(KE+PE) 1.299 (1.299). Plastic work 0.885 (0.871). Foam wall friction 0.512 (0.510). Stout wall 0.087 (0.087).
  Logged sinks 1.485 (1.468). sinks / mechanical loss = 1.143 (1.130). Mark: <= 1.02. DID NOT WORK.
- Elastic store change 0.015. Kick-only grid work 0.281; W_constit / W_kick 3.09 (unchanged).
- Grid kinetic-energy ledger over the window (sums to the mechanical change within 1e-16 J):
  P2G +2.508, viscosity -0.009, wall friction -0.599, F_dev kick -0.281, gravity+pressure +0.093, G2P+collisions -3.010.
- At 1.5 mm (old code) the same ratio is 1.514, not 1.130.

KEY FINDING: plastic work is the same within 2-5 % for every velocity we tried for C (final extrapolated field, symmetric
cell-centred strain of it, your projected field). So the foam really dissipates ~0.87 mJ on this motion; the C choice is not the cause.
The excess 0.185 mJ must come from energy the solver ADDS: the gravity+pressure step adds +0.093 mJ (half of it), and the
P2G / G2P transfers swing +2.51 / -3.01 mJ.

THE PRESSURE STEP (verbatim, class Stout; th[ax] open face fraction; beta[ax] = rho / rho_f with rho_f = clip(M_f / V_f, rho_foam,
rho); the grid KE in our ledger is sum_f 0.5 M_f u_f^2 with M_f the P2G particle mass on the face; mu is None in this test):
```python
    def pressure(self, vel, ph, liq, p_prev, ps, mu=None, w_old=None, geff_dt=0.0, src=None, pst=None, beta=None):
        """ps: the pressure on the free surface (the weight of the head), in the solver's units (Pa x dt / rho), one value per
        column, set on the air side of the surface. Ghost fluid: p = ps at the surface, so the air neighbour of a liquid cell
        reads p_ghost = p_liq (1 - 1/theta) + ps / theta: the diagonal gets th / theta and the right side th ps / theta.
        mu (run 8): the head's mass per area over rho, m_s/rho = rho_f h_f/rho (m), one value per column. The head moves up and
        down with the surface, so under it p_s = m_s (g_eff + dw/dt): in the solver's units P_s = mu (g_eff dt + w' - w_old),
        with w' the new vertical velocity of the face the surface crosses (liquid below, air above). Put into the ghost-fluid
        rule this is a Robin condition: the face takes theta + mu/dx in place of theta, and the load mu (g_eff dt + w* - w_old),
        w* the face's velocity before the pressure step. At rest it gives the hydrostatic pressure with the head's weight; in
        motion the stout carries the head's inertia, implicitly (an explicit, lagged load would be unstable for short waves:
        mu k = 5.1 mm x 2094 1/m = 10.7 at the grid's shortest wave)."""
        dx = self.dx; diag = jnp.zeros(self.dims, F32); div = jnp.zeros(self.dims, F32); rhs = jnp.zeros(self.dims, F32)
        cp, cm, faces, loads = [], [], [], []
        ps3 = jnp.broadcast_to(ps[:, :, None], self.dims).astype(F32)
        if pst is not None: ps3 = (ps3 + pst).astype(F32)               # surface tension (continuous model): gamma kappa, solver units
        for ax in range(3):
            thv = self.th[ax]; liqL, liqR, tLR, tRL = self._faces(ph, liq, ax)
            th = thv if beta is None else thv * beta[ax]   # Step 4: variable density in the coefficients only (rho / rho_f); the divergence stays volume-based
            surf = None
            if ax == 2 and mu is not None:                                   # the head's mass on the faces the surface crosses
                surf = liqL & ~liqR & (th > 0); muF = jnp.broadcast_to(mu[:, :, None], tLR.shape)
                tLR = jnp.where(surf, tLR + muF / dx, tLR)
            faces.append((liqL, liqR, tLR, tRL))
            open_ = th > 0
            dL = jnp.where(open_, jnp.where(liqR, th, th / tLR), 0.0)
            dR = jnp.where(open_, jnp.where(liqL, th, th / tRL), 0.0)
            diag = diag + cut_hi(dL, ax) + cut_lo(dR, ax)
            psL, psR = lo(ps3, ax, 0.0), hi(ps3, ax, 0.0)
            if surf is not None:
                psR = jnp.where(surf, muF * (geff_dt + vel[2] - w_old), psR).astype(F32)
            loads.append((psL, psR))
            sL = jnp.where(open_ & liqL & ~liqR, th * psR / tLR, 0.0)      # liquid L, air R: the surface load seen by L
            sR = jnp.where(open_ & liqR & ~liqL, th * psL / tRL, 0.0)
            rhs = rhs + cut_hi(sL, ax) + cut_lo(sR, ax)
            cp.append(cut_hi(th * liqR, ax)); cm.append(cut_lo(th * liqL, ax))
            flux = thv * vel[ax]; div = div + cut_hi(flux, ax) - cut_lo(flux, ax)
        if src is not None: div = div - src                              # the volume correction's target outflow (m/s), see __init__
        A = liq & (diag > 0)
        diag = jnp.where(A, diag, 0.0); cp = [jnp.where(A, c, 0.0) for c in cp]; cm = [jnp.where(A, c, 0.0) for c in cm]
        b = jnp.where(A, -div * dx + rhs, 0.0)
        inv = jnp.where(A, 1.0 / jnp.where(A, diag, 1.0), 0.0)

        def mv(x):
            y = diag * x
            for ax in range(3): y = y - cp[ax] * sh(x, 1, ax, 0.0) - cm[ax] * sh(x, -1, ax, 0.0)
            return y

        dot = lambda a, c: jnp.sum((a * c).astype(F64))
        bn = jnp.max(jnp.abs(b))
        p = jnp.where(A, p_prev, 0.0)
        r = b - mv(p); z = r * inv; d = z; rz = dot(r, z)

        def cond(c):
            p, r, d, rz, it, rn, ok = c
            return (it < self.maxit) & (rn >= self.tol * bn) & (rn >= self.atol) & ok & (bn > 0)

        def body(c):
            p, r, d, rz, it, rn, ok = c
            q = mv(d); dq = dot(d, q); good = dq > 0
            alpha = jnp.where(good, rz / jnp.where(good, dq, 1.0), 0.0).astype(F32)
            p = p + alpha * d; r = r - alpha * q; z = r * inv; rz2 = dot(r, z)
            d = z + (rz2 / jnp.where(rz != 0, rz, 1.0)).astype(F32) * d
            return p, r, d, rz2, it + 1, jnp.max(jnp.abs(r)), good

        p, r, d, rz, it, rn, ok = lax.while_loop(cond, body, (p, r, d, rz, jnp.zeros((), I32), jnp.max(jnp.abs(r)), jnp.ones((), bool)))
        # projection with p = 0 on the surface (ghost fluid), and the faces known afterwards
        out, known = [], []
        for ax in range(3):
            liqL, liqR, tLR, tRL = faces[ax]
            pL, pR = lo(p, ax, 0.0), hi(p, ax, 0.0)
            qL, qR = loads[ax]                                         # the head's load on the surface, as in the matrix
            psR = jnp.where(liqR, pR, jnp.where(liqL, pL * (1.0 - 1.0 / tLR) + qR / tLR, 0.0))
            psL = jnp.where(liqL, pL, jnp.where(liqR, pR * (1.0 - 1.0 / tRL) + qL / tRL, 0.0))
            upd = (self.th[ax] > 0) & (liqL | liqR)
            bta = 1.0 if beta is None else beta[ax]
            f = jnp.where(upd, vel[ax] - bta * (psR - psL) / dx, vel[ax]); k = upd
            if ax == 2:
                f = jnp.where(self.floor_w, 0.0, f); k = k | self.floor_w
            out.append(f.astype(F32)); known.append(k)
        return out, known, p, it, rn / jnp.maximum(bn, 1e-30), rn, bn

```

QUESTIONS (short; mark Fact / Inference / Opinion):
1. Is this projection energy-non-increasing in the norm our ledger uses (sum_f 0.5 M_f u_f^2)? It is an orthogonal projection only in
   the norm whose weights match its coefficients (th x beta) and divergence (thv). Derive which norm it is orthogonal in, and how far
   from M_f that norm is on cut faces, free-surface faces (ghost fluid, theta < 1) and stout/foam mixed faces.
2. Which change makes it energy-non-increasing in the M_f norm (e.g. coefficients th / rho_f built from M_f / (V_cell th), or a
   mass-weighted Poisson matrix), keeping incompressibility (volume divergence) exact?
3. Can the P2G / G2P swing (+2.51 / -3.01 mJ) add net energy anywhere in APIC with cut cells and a mass floor? If so, where.
4. Code: a complete replacement of Stout.pressure with the SAME signature and return values
   (out, known, p, it, rel_res, abs_res, bnorm), new behaviour behind a flag read as getattr(self, "proj_mass", False), default off,
   default path bit-for-bit unchanged. Helpers it calls (self._faces, cut_hi, cut_lo, lo, hi, sh, lax, F32, F64, I32) exist as used.
   Complete function only, exact indentation (4 spaces for "def", inside class Stout), no diffs, no "...".
5. One sentence: the physical picture of why the change stops the solver adding energy.
