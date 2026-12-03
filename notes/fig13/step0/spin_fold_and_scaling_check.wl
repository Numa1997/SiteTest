(* Fig. 13: checks run in Wolfram Language on 2 December 2026 (results quoted in notes/fig13/step0/README.md).
   1. Mass matrix of two uniform rods, its value at the hanging position, and the spin/fold change of angles.
   2. Natural units: H/(m1 g l1) depends only on mu = m2/m1 and lambda = l2/l1; the threshold energies. *)
ClearAll["Global`*"];
r1c = {l1/2 Sin[th1[t]], -l1/2 Cos[th1[t]]};
r2c = {l1 Sin[th1[t]] + l2/2 Sin[th2[t]], -l1 Cos[th1[t]] - l2/2 Cos[th2[t]]};
T = 1/2 m1 D[r1c, t].D[r1c, t] + 1/2 (m1 l1^2/12) th1'[t]^2 + 1/2 m2 D[r2c, t].D[r2c, t] + 1/2 (m2 l2^2/12) th2'[t]^2;
V = m1 g r1c[[2]] + m2 g r2c[[2]];
w = {th1'[t], th2'[t]};
M = Simplify[Table[D[T, w[[i]], w[[j]]], {i, 2}, {j, 2}]];
M0 = Simplify[M /. {th1[t] -> 0, th2[t] -> 0}];
equal = {m1 -> m, m2 -> m, l1 -> l, l2 -> l};
Lam = {{11/16, 5/16}, {-1, 1}};                       (* phi = (11 th1 + 5 th2)/16, Delta = th2 - th1 *)
Mnew = Simplify[Transpose[Inverse[Lam]] . (M0 /. equal) . Inverse[Lam]];   (* -> diag(8/3, 7/96) m l^2 *)
pnew = Transpose[Inverse[Lam]] . {p1, p2};             (* -> {p1 + p2, (11 p2 - 5 p1)/16} *)
K = 1/2 {p1, p2} . Inverse[M0 /. equal] . {p1, p2};
Knew = 1/2 pnew . Inverse[Mnew] . pnew;
{M // MatrixForm, M0/.equal, Mnew, Simplify[pnew], Expand[K /. {m -> 1, l -> 1}], Simplify[K - Knew],
 Solve[(Transpose[Inverse[{{a, 1 - a}, {-1, 1}}]] . (M0 /. equal) . Inverse[{{a, 1 - a}, {-1, 1}}])[[1, 2]] == 0, a],
 Simplify[(D[T, th1'[t]] + D[T, th2'[t]]) - (m1 Cross[Append[r1c,0], Append[D[r1c,t],0]][[3]] + m1 l1^2/12 th1'[t] + m2 Cross[Append[r2c,0], Append[D[r2c,t],0]][[3]] + m2 l2^2/12 th2'[t])]}
(* Natural units *)
Mth = {{l1^2 (m1 + 3 m2)/3, l1 l2 m2 Cos[a - b]/2}, {l1 l2 m2 Cos[a - b]/2, l2^2 m2/3}};
Vth = -g (l1 (m1 + 2 m2) Cos[a] + l2 m2 Cos[b])/2;
H = 1/2 {p, q}.Inverse[Mth].{p, q} + Vth;
sub = {m2 -> mu m1, l2 -> lam l1, p -> P m1 l1^2 Sqrt[g/l1], q -> Q m1 l1^2 Sqrt[g/l1]};
Hs = Simplify[(H /. sub)/(m1 g l1), {m1 > 0, l1 > 0, g > 0}];
{Complement[Variables[Level[Hs, {-1}]], {a, b, P, Q}],                       (* -> {lam, mu} *)
 Simplify[((Vth /. {a -> 0, b -> Pi}) - (Vth /. {a -> 0, b -> 0}))/(m1 g l1) /. sub],   (* lower rod over: lam mu *)
 Simplify[((Vth /. {a -> Pi, b -> Pi}) - (Vth /. {a -> 0, b -> 0}))/(m1 g l1) /. sub]}  (* both upright: 1 + 2 mu + lam mu *)
