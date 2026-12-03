(* Fig. 13 ratio study: symbolic check of the derivation for a double pendulum of two uniform rods
   of masses m1, m2 and lengths l1, l2, angles th1, th2 from straight down, gravity g.
   Run: wolframscript -file tools/fig13/ratio_study_check.wl   (every line printed must end in True)
   Expected output: 27 lines "step k ... True", then three formulas:
     Kn   = 6 (lam^2 mu q1^2 - 3 lam mu q1 q2 + (1 + 3 mu) q2^2) / (lam^2 mu (4 + 3 mu))   (strike energy, natural units)
     C/B  = 3/(2 lam)                                                                    (shear, free of mu)
     a    = (2 + 3 (2 + lam) mu) / (2 + 2 (3 + 3 lam + lam^2) mu)                         (11/16 for equal rods)
   Run 2 December 2026 in the Wolfram Language (Wolfram connector): all 22 True. Step 8 (tilt of the eye, widest lines,
   order of the energies, worked example mu = 2, lam = 1/2) added after review; run 3 December 2026: all 27 True. *)

ClearAll["Global`*"];
assume = m1 > 0 && m2 > 0 && l1 > 0 && l2 > 0 && g > 0 && mu > 0 && lam > 0;
ok[name_, expr_] := Print[name, "  ", TrueQ[Simplify[expr, assume]]];

(* Step 1. Centres of the rods and the elbow. *)
elbow = l1 {Sin[th1[t]], -Cos[th1[t]]};
c1 = elbow/2;
c2 = elbow + (l2/2) {Sin[th2[t]], -Cos[th2[t]]};

(* Step 2. Kinetic energy: centre-of-mass motion plus spin of each rod about its centre (I = m l^2/12). *)
Tk = m1/2 D[c1, t].D[c1, t] + m1 l1^2/24 th1'[t]^2 +
     m2/2 D[c2, t].D[c2, t] + m2 l2^2/24 th2'[t]^2;
w = {th1'[t], th2'[t]};
M = {{l1^2 (m1 + 3 m2)/3, l1 l2 m2 Cos[th1[t] - th2[t]]/2},
     {l1 l2 m2 Cos[th1[t] - th2[t]]/2, l2^2 m2/3}};
ok["step 1-2: T = (1/2) w.M.w with the stated mass matrix", Tk - w.M.w/2 == 0];

(* Step 3. Potential energy. *)
V = g (m1 c1[[2]] + m2 c2[[2]]);
ok["step 3: V = -(g/2)[l1(m1+2m2)cos th1 + l2 m2 cos th2]",
   V + (g/2) (l1 (m1 + 2 m2) Cos[th1[t]] + l2 m2 Cos[th2[t]]) == 0];

(* Step 4. The strike: an impulse at t = 0 from hanging still. Angles do not jump; the conjugate momenta
   p = dL/dw jump to the impulses' moments, p = M(0).w just after. *)
L = Tk - V;
p = {D[L, th1'[t]], D[L, th2'[t]]};
ok["step 4: p = M.w", p - M.w == {0, 0}];
M0 = M /. {th1[t] -> 0, th2[t] -> 0};
{Aa, Cc, Bb} = {M0[[1, 1]], M0[[1, 2]], M0[[2, 2]]};
Kstrike = Simplify[{P1, P2}.Inverse[M0].{P1, P2}/2];

(* Step 5. Natural units: mass m1, length l1, time Sqrt[l1/g]. Momenta in m1 Sqrt[g l1^3], energies in m1 g l1.
   Everything depends only on mu = m2/m1 and lam = l2/l1. *)
nat = {m2 -> mu m1, l2 -> lam l1};
Kn = Simplify[(Kstrike /. {P1 -> q1 m1 Sqrt[g l1^3], P2 -> q2 m1 Sqrt[g l1^3]} /. nat)/(m1 g l1), assume];
ok["step 5: strike energy in m1 g l1 has no m1, l1, g left", FreeQ[Kn, m1 | l1 | g]];
U1 = (g/2) l1 (m1 + 2 m2); U2 = (g/2) l2 m2;
ok["step 5: 2 U2 = mu lam m1 g l1", (2 U2 /. nat) == mu lam m1 g l1];
ok["step 5: 2 U1 = (1+2mu) m1 g l1", (2 U1 /. nat) == (1 + 2 mu) m1 g l1];
ok["step 5: 2(U1+U2) = (1+2mu+mu lam) m1 g l1", (2 (U1 + U2) /. nat) == (1 + 2 mu + mu lam) m1 g l1];
ok["step 5: equal rods give 9.8, 29.4, 39.2 J",
   ({2 U2, 2 U1, 2 (U1 + U2)} /. {m1 -> 1, m2 -> 1, l1 -> 1, l2 -> 1, g -> 49/5}) == {49/5, 147/5, 196/5}];

(* Step 6. Spin and fold. phi = a th1 + (1-a) th2, Delta = th2 - th1, with a = (A+C)/(A+B+2C), makes M0 diagonal:
   diag(I_s, mu_f), I_s = A+B+2C, mu_f = det M0 / I_s. Momenta: p_phi = p1 + p2, p_Delta = (1-a) p2 - a p1 ... *)
a = (Aa + Cc)/(Aa + Bb + 2 Cc);
J = {{1, -(1 - a)}, {1, a}};            (* (th1', th2') = J.(phi', Delta') *)
Md = Simplify[Transpose[J].M0.J];
ok["step 6: M0 diagonal in (phi, Delta)", Md[[1, 2]] == 0];
ok["step 6: I_s = A + B + 2C", Md[[1, 1]] == Aa + Bb + 2 Cc];
ok["step 6: fold inertia = det M0 / I_s", Md[[2, 2]] == Det[M0]/(Aa + Bb + 2 Cc)];
ok["step 6: a = 11/16 for equal rods", (a /. {m1 -> 1, m2 -> 1, l1 -> 1, l2 -> 1}) == 11/16];
pn = Transpose[J].{P1, P2};   (* momenta conjugate to (phi, Delta) *)
ok["step 6: p_phi = p1 + p2, p_Delta = a p2 - (1-a) p1", pn == {P1 + P2, a P2 - (1 - a) P1}];
ok["step 6: shear amount C/B = 3/(2 lam) (independent of mu)", (Cc/Bb /. nat) == 3/(2 lam)];
(* spin energy X^2 = (p1+p2)^2/(2 I_s); K = X^2 + Y^2 *)
X2 = (P1 + P2)^2/(2 (Aa + Bb + 2 Cc));
ok["step 6: K - X^2 = fold energy >= 0, zero only on pure spin",
   Kstrike - X2 - pn[[2]]^2/(2 Md[[2, 2]]) == 0];

(* Step 7. Very hard kicks: the strike energy K is many times 2(U1+U2); gravity then changes K and L = p1 + p2 by a
   fraction of order 2(U1+U2)/K over a swing. With K and L kept, the elbow can bend at Delta only if
   K >= L^2/(2 I(Delta)), I(Delta) = A + B + 2 C cos Delta (the least energy at given L and Delta).
   It folds through (Delta = pi) iff K >= L^2/(2 I_f), I_f = A + B - 2C. On spin/fold axes the border is the
   line at angle alpha from the spin axis with cos^2 alpha = I_f/I_s. *)
Mdel = M /. {th1[t] -> 0, th2[t] -> del};
e = {1, 1}; u = {u1, u2}; cc = e.Mdel.u/(e.Mdel.e);
ok["step 7: u.M.u/2 - (e.M.u)^2/(2 e.M.e) = (u - c e).M.(u - c e)/2 >= 0, so the least energy at given L is L^2/(2 e.M.e)",
   u.Mdel.u/2 - (e.Mdel.u)^2/(2 e.Mdel.e) - (u - cc e).Mdel.(u - cc e)/2 == 0];
ok["step 7: e.M(Delta).e = I(Delta) = A + B + 2 C cos Delta", e.Mdel.e == Aa + Bb + 2 Cc Cos[del]];
(* border K = X^2 I_s / I_f, i.e. tan^2 alpha = Y^2/X^2 = I_s/I_f - 1 *)
Is = Aa + Bb + 2 Cc; If2 = Aa + Bb - 2 Cc;
ok["step 7: cos^2 alpha = I_f/I_s on the border", Simplify[1/(1 + (Is/If2 - 1))] == If2/Is];
ok["step 7: equal rods: I_f/I_s = 1/4, alpha = 60 degrees",
   ((If2/Is /. {m1 -> 1, m2 -> 1, l1 -> 1, l2 -> 1}) == 1/4) && ArcCos[Sqrt[1/4]] == Pi/3];
ok["step 7: I_f/I_s in mu, lam",
   (If2/Is /. nat) == (4 + 12 mu + 4 mu lam^2 - 12 mu lam)/(4 + 12 mu + 4 mu lam^2 + 12 mu lam)];
ok["step 7: I_f > 0 for all mu, lam > 0 (the folded stick never has zero inertia)",
   Reduce[(If2 /. nat) <= 0 && mu > 0 && lam > 0 && m1 > 0 && l1 > 0, {mu, lam, m1, l1}, Reals] === False];
(* No coupling: as lam -> 0, C = mu lam/2 -> 0 but C/B = 3/(2 lam) grows without bound, so the tie never becomes small
   against the lower rod's own inertia and no member of this family approaches C = 0. That machine is a different one
   (for example the lower rod hung at its middle). There I_f = I_s, alpha = 0: no streak and no lean. *)
ok["step 7: no coupling (C = 0, a different machine) gives I_f = I_s: no streak", ((x + y - 2 z)/(x + y + 2 z) /. z -> 0) == 1];
(* Step 8. The tilt of the eye on the page's axes: the long axis of the energy ellipse is an eigenvector of M0 (largest
   inertia, cheapest strike). The rotated matrix has no cross term when tan 2 theta = 2C/(A - B). *)
rot = {{Cos[th], -Sin[th]}, {Sin[th], Cos[th]}};
ok["step 8: cross term of M0 rotated by theta is (B - A) sin th cos th + C cos 2th, zero iff tan 2th = 2C/(A - B)",
   (Transpose[rot].M0.rot)[[1, 2]] - ((Bb - Aa) Sin[th] Cos[th] + Cc Cos[2 th]) == 0];
ok["step 8: 2C/(A - B) in mu, lam = 3 mu lam/(1 + 3 mu - mu lam^2)", (2 Cc/(Aa - Bb) /. nat) == 3 mu lam/(1 + 3 mu - mu lam^2)];
ok["step 8: lines widest where d(lam/P)/dlam = (1 + 3 mu - mu lam^2)/P^2 = 0, P = 1 + 3mu + mu lam^2, i.e. lam^2 = (1 + 3 mu)/mu",
   D[lam/(1 + 3 mu + mu lam^2), lam] - (1 + 3 mu - mu lam^2)/(1 + 3 mu + mu lam^2)^2 == 0];
ok["step 8: mu lam - (1 + 2 mu) = mu (lam - (2 + 1/mu)), so mu lam > 1 + 2 mu iff lam > 2 + 1/mu",
   mu lam - (1 + 2 mu) - mu (lam - (2 + 1/mu)) == 0];
ex = {m1 -> 1, l1 -> 1, m2 -> 2, l2 -> 1/2};
ok["step 8: worked example mu = 2, lam = 1/2: A, B, C = 7/3, 1/6, 1/2; I_s = 7/2, I_f = 3/2; a = 17/21; mu_f = 5/126; tan 2theta = 6/13",
   ({Aa, Bb, Cc, Is, If2, a, Det[M0]/Is, 2 Cc/(Aa - Bb)} /. ex) == {7/3, 1/6, 1/2, 7/2, 3/2, 17/21, 5/126, 6/13}];
Print["Kn = ", Kn]; Print["C/B = ", Simplify[Cc/Bb /. nat, assume]]; Print["a = ", Simplify[a /. nat, assume]];
