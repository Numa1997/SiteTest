# The missing leaf: what the plane of kicks is a slice of

Numa's observation (3 December 2026): the parting-time map "looks beautifully smooth like a fluid, yet the borders seem like they're
suffering a cutoff ... feels like the entire space we have is a subspace of something bigger and more general." This note gives the
reason, with the algebra. `leaf.py` computes the larger picture.

## 1. Counting dimensions

The state of the pendulum is a point x = (θ₁, θ₂, p₁, p₂) of a 4-dimensional phase space. The energy

  H(x) = ½ pᵀ M(θ)⁻¹ p + U₁(1 − cos θ₁) + U₂(1 − cos θ₂),   M(θ) = [[A, C cos(θ₁−θ₂)], [C cos(θ₁−θ₂), B]],

is conserved (A = 4/3, B = 1/3, C = 1/2 kg m², U₁ = 14.7 J, U₂ = 4.9 J). So each motion stays on a 3-dimensional energy shell
H = E. The fractal lives on these shells.

A kick starts at θ₁ = θ₂ = 0. The plane of kicks is therefore the 2-dimensional slice θ = 0 of the 4-dimensional space. On it
H = K(p) = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂², and each energy shell meets the plane in one ellipse K(p) = E, which is 1-dimensional.

So for each energy the map shows **one curve out of a 3-dimensional shell**: two dimensions of every shell are missing. The
picture is a stack of ellipses, one per energy, each a thin slit through a much larger object.

## 2. The leaf each energy owns: a Poincaré section

The usual way to see a whole energy shell is a Poincaré section. Take the moments when the upper rod passes straight down
(θ₁ = 0) turning one way (sign of ω₁ fixed). On those moments, θ₂ and p₂ are free, and p₁ follows from the energy. This gives a 2-dimensional leaf Σ_E.

At θ₁ = 0 the energy is a quadratic in p₁:

  B p₁² − 2C cos θ₂ p₂ p₁ + (A p₂² − 2 det M · K) = 0,   K = E − U₂(1 − cos θ₂),   det M = AB − C² cos² θ₂,

so p₁ = [C cos θ₂ p₂ ± √D]/B, with D = (C cos θ₂ p₂)² − B(A p₂² − 2 det M K). The sign is the sign of ω₁ = (B p₁ − C cos θ₂ p₂)/det M.
Points with D < 0 cannot be reached at this energy.

**The kicks of energy E are exactly the line θ₂ = 0 of Σ_E** (with the sign of ω₁ that the kick has: for the border windows,
ω₁ < 0, so the minus sign). The kick map is one vertical line through each of these leaves, and the leaves are stacked over E.

## 3. Why the smooth regions end abruptly

In a section Σ_E of a two-degree-of-freedom system (KAM theory; see e.g. Lichtenberg and Lieberman, *Regular and Chaotic Dynamics*):

- **Regular motions** lie on invariant tori. A torus pierces Σ_E in a closed curve. Nested closed curves form an island.
- **Chaotic motions** fill a sea between the islands.
- **The stable manifolds** of the unstable periodic orbits are curves in Σ_E. They fold back and forth without end, and t* grows
  like −ln(distance)/λ near each of them.

A straight line through such a section passes in and out of islands and crosses bundles of manifold curves. Inside an island the
twin never parts, and t* is smooth along the line. Where the line leaves the island, it crosses the island's edge, a closed curve, at
an angle. Seen only along the line, a smooth region simply stops. That is the "cutoff" Numa saw. The region does not end there:
it goes on, curving round, at θ₂ ≠ 0, which is outside the plane of kicks.

Stacking the lines over E makes the 2-D kick map. An island's two crossing points trace two edges of a band in the kick plane. The
band ends where the line becomes tangent to the island, or where the island shrinks away as E changes.

## 4. What is predicted, and how it is tested

1. In Σ_E at the energy of border window 2 (E = 91.06 J), the section shows islands and a sea. The line θ₂ = 0 crosses them where
   the kick map has its bands. Test: `leaf.py section` at that energy, and compare the line θ₂ = 0 with the kick map along the
   ellipse of the same energy.
2. The same kernel, run on the stored kicks (θ₂ = 0), must give the stored parting steps: the section is the same quantity as the
   kick map, not a new one. Test: `leaf.py check`.
3. The edges of the black bands in border windows 2 and 3 are island edges (or thin layers of very slow chaos near them), not
   artefacts of the watch: t* climbs towards them like −ln(distance)/λ. Test: fit t* against log distance to the nearest band edge
   (to do).

## 5. Status

Results are entered below as they come.
