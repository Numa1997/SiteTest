You are an expert in particle-grid (APIC/MPM) solvers and finite-strain plasticity. You have no other context; everything you
need is here. Mark every statement Fact (derived or quoted), Inference or Opinion.

WHAT WE ASK (three items, nothing else):
1. Derive the exact discrete work identity for ONE step of the scheme below: the plastic work the return map books,
   sum_p V_p s_p gp_p dt, plus the change of stored elastic energy, written as a sum over grid faces of (foam stress force) x
   (a velocity), and compared with the kinetic energy the momentum equation actually gives up on each face. Show where the two sides
   differ, term by term, for this step order and these face rules.
2. List every class of grid face on which the identity breaks (for example: closed wall faces, faces whose mass is below m_floor,
   faces whose velocity the extrapolation writes, faces of the side-visibility copies, anything else you find), with the sign of the
   error on each class (does it make booked heat larger or smaller than the work paid by momentum?), and predict how each class's
   contribution scales from dx = 3 mm to dx = 1.5 mm at a fixed physical motion. Give the scaling as a formula in dx (and dt if it
   enters), with the reasoning, and a number for the ratio (1.5 mm / 3 mm) where you can.
3. Optional: a small standalone 1-D or 2-D test (a foam layer sheared on a MAC grid beside a wall, this step order) ONLY if you have
   actually executed it yourself; then give the script and its printed output numbers. If you have not run it, give no code: theory and
   scaling predictions only. Do not write patches for our solver.

THE SYSTEM. JAX solver, staggered MAC grid, float32 fields, float64 sums. Incompressible liquid (stout, rho 1007 kg/m^3) with a foam
layer on top (rho_foam 271.89 kg/m^3), both carried by the same APIC particles (affine matrix C_p). A glass with a 2.5 mm wall cuts
the grid (open face fractions th in [0, 1]). Free surface by a level set, ghost-fluid p = 0. Gravity only (no surface tension).
Foam: isochoric elastic tensor be (det 1), Kirchhoff stress tau = G dev(be), von Mises s = sqrt(tau:tau / 2); yield tau_y; flow
s = tau_y + A1 gp^0.47 + A2 gp^0.70. G 166.44 Pa, tau_y 5.415 Pa, A1 2.5317, A2 0.84793. m_floor = 0.05 rho_foam dx^3.
Time step dt = min(2e-3 s, 0.8 dx / vmax, 0.40 dx / sqrt(G / rho_foam)) (the last one binds: 1.53e-3 s at 3 mm, 7.67e-4 s at 1.5 mm).

ONE STEP, in the code's order (Fact, from the code):
1. P2G with trilinear MAC weights w_fp (8 faces per particle per component): face mass M_f = sum_p m_p w_fp, momentum with the APIC
   affine term, face velocity u_f = momentum / M_f; weight sum W_f = sum_p w_fp; foam stress force F_f = -sum_p V_p tau_p . grad w_fp
   (tau from the step's start). F_f is accumulated on every face the particle's 8 corners reach, open or closed.
   u_f is set to 0 on faces with W_f <= 1e-6 or th = 0.
2. Liquid viscosity (explicit, small), then wall friction on faces beside the glass, implicit: u <- u / (1 + dt lambda_f),
   lambda_f = A_wall / max(M_f, m_floor) x (stress per unit speed).
3. Stress kick, only on faces with th > 0 and W_f > 1e-6: u_f += dt F_f / max(M_f, m_floor). F_f on all other faces is dropped.
4. Gravity on the same faces. Pressure projection (ghost fluid, variable-density coefficients th rho / rho_f, divergence th u).
   A face is "known" after it if th > 0 and a liquid cell is on either side; vertical faces with th = 0 are held at 0 and known.
5. Extrapolation: 3 layers, each unknown face takes the mean of its known neighbours. Below the glass rim this is done twice, once
   per side of the wall (inside copy, outside copy); each particle later reads its own side's copy. Horizontal and lateral closed faces
   (th = 0) are unknown, so they receive extrapolated values.
6. G2P from the extrapolated field (the particle's side copy): v_p = sum_f w_fp u_f, C_p = sum_f u_f grad w_fp (all 8 corners).
   Positions advance; a particle that enters the glass is pushed back and loses its velocity into the wall.
7. Return map for each foam particle with that C_p: trial f = I + dt C, be_trial = f be f^T / det^(2/3), backward Euler on s,
   plastic work booked as V_p s_new gp dt.

ENERGY LEDGER WE LOG (definitions; Fact): KE_grid = sum over faces with th > 0 and W_f > 1e-6 of 0.5 M_f u_f^2. Per step:
dE_P2G = KE_grid(after P2G) - KE_particles(start); then the change across viscosity, friction, kick, (gravity + pressure, with the
potential energy of the moved positions), extrapolation (KE_grid of the extrapolated field minus before), and G2P + collisions. The
six terms add to the change of KE_particles + PE to 1e-16 J.

TEST CASE. A pint (about 0.43 kg of stout, 0.024 kg of foam 19 mm thick, glass radius about 39 mm at the surface) at rest, pushed
sideways by a half-sine acceleration 3.4 m/s^2 for 0.15 s from t = 0.05 s, then free. Its first slosh mode is 2.8 Hz. Energies
over the free window t = 0.2 s to 1.0 s, in mJ (Fact, our logs; "loss" = -change of KE + PE; "heat" = booked plastic work + wall
friction):

| run | loss | plastic | wall | heat / loss | kick dKE | grav+pressure | extrapolation | P2G | G2P + collisions |
| 3 mm, dt as above | 1.299 | 0.871 | 0.597 | 1.131 | -0.277 | +0.088 | -0.230 | +2.51 | -3.01 |
| 3 mm, half dt | 1.099 | 0.838 | 0.423 | 1.148 | -0.614 | +0.285 | -0.130 | +3.02 | -3.36 |
| 1.5 mm, dt as above | 1.260 | 1.580 | 0.328 | 1.514 | not logged | not logged | not logged | not logged | not logged |

(The extrapolation term is part of the "G2P + collisions" column, shown separately.) At 3 mm: change of stored elastic energy over
the window -0.015 mJ; the plastic work driven by the symmetric cell-centred strain rate of the same field instead of C_p differs by
+5.5 %; plastic work of particles touching a face with M_f < m_floor is 0.096 mJ of the 0.871. A rotation-objective increment
(Hughes-Winget) changes the totals by less than 0.2 %. In 0.1 s windows at 3 mm, the kick's dKE is negative until 0.5 s and
positive after it (+0.143 mJ over 0.5-1.0 s), while plastic work is still booked there (0.147 mJ).
The mechanical loss agrees between the two grids within 3 %; the booked plastic work is 1.8 times larger at 1.5 mm.

Answer items 1-3 only, in that order, as short as correctness allows.
