You are an expert in particle-grid (APIC/MPM) solvers and finite-strain plasticity. You have no other context; everything you need is here.

SYSTEM. JAX solver, staggered MAC grid (dx = 1.5 mm; tests at 3 mm). An incompressible liquid (rho 1007 kg/m^3, pressure projection on
cut cells, free surface p = 0) carries a foam layer on the same particles. Foam: isochoric elastic tensor be (det 1), Kirchhoff stress
tau = G dev(be), von Mises s = sqrt(tau:tau / 2), yield tau_y, flow s = tau_y + A1 gp^0.47 + A2 gp^0.70. Backward-Euler return map
with trial increment f = I + dt C. G = 166.44 Pa, tau_y = 5.415 Pa, A1 = 2.5317, A2 = 0.84793, rho_foam = 271.89 kg/m^3,
m_floor = 0.05 rho_foam dx^3. Plastic work logged as E_plastic += V_p s gp dt.

ONE STEP, in this order:
1. P2G: momentum, face mass M_f, and F_dev,f = -sum_p V_p tau_p . grad w_fp (tau from the step's start).
2. Liquid viscosity, wall friction.
3. Kick, on open faces with weight > 1e-6 only: u_f += dt F_dev,f / max(M_f, m_floor).
4. Gravity, pressure projection, extrapolate the velocity 3 layers into unknown faces.
5. G2P: new v_p and C_p = sum_f u_f grad w_fp (trilinear MAC weights), from the FINAL extrapolated velocity.
6. Return map of be_p with that C_p.

MEASURED (free slosh after a 0.15 s push, window 0.2-1.0 s, 3 mm grid):
- W_constit = dU_el + E_plastic = 0.856 mJ, but the kinetic energy the kick removes from the grid, W_grid = sum 0.5 M_f (u_before^2 -
  u_after^2), is only 0.277 mJ: ratio 3.09.
- Mechanical energy (KE + PE) falls 1.30 mJ; logged sinks (plastic + wall friction) total 1.47 mJ: 13 % too much. At 1.5 mm: 51 % too much.
- E_plastic: 62 % in interior foam, 27 % near the wall, 11 % on particles touching faces where M_f < m_floor.
- Driving the return map with the symmetric cell-centred strain rate of the same final velocity (no rotation) changes E_plastic by 5 % only.
- The gravity + pressure step adds +0.088 mJ (7 % of the loss).
- Already ruled out: a factor error (steady plug-flow slab: E_plastic = gravity's work within 0.2 %); missing stored elastic energy
  (only 0.015 mJ). Pure rotation 30 rad/s with f = I + dt C makes stress that reaches yield in 108 steps.

CANDIDATE FIX (already coded, flags off by default):
(a) Drive the return map with C_k = sum_f u_k,f grad w_fp at the P2G positions (step start), where
    u_k,f = (M_f / max(M_f, m_floor)) x 0.5 (u_f before kick + u_f after kick) on kicked faces, 0 on all other faces.
    Claim: sum_p V_p tau_p : C_k,p dt equals W_grid exactly, so the books close.
(b) Hughes-Winget increment f = (I - dt C / 2)^-1 (I + dt C / 2): orthogonal for pure spin, so rotation makes no stress.

QUESTIONS (short answers, mark each Fact / Inference / Opinion):
1. Is (a) correct as a discrete adjoint of step 1+3? Prove or refute the claim in one derivation.
2. What does (a) break physically? In particular: foam beside the wall now shears against u_k = 0 on closed faces, and the pressure
   and gravity no longer deform the foam at all. Is that acceptable, or should C come from another velocity (which, and why)?
3. Why would the overshoot grow from 13 % at 3 mm to 51 % at 1.5 mm?
4. Does the +0.088 mJ from gravity + pressure need a fix now?
5. If (a) or (b) is wrong: give the corrected Python (JAX) code as complete functions only, each headed by the function it replaces,
   new behaviour behind a flag defaulting off. No diffs, no "...".
6. One sentence: the physical picture of why the right fix works.
