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

### Result 1: the sheet at 91.06 J (3 December 2026, 20:05 Berlin, CPU, 581 s)
- Grid 480 × 270 over θ₂ ∈ [−π, π] and p₂ ∈ [−7.79, 7.79]; 97.3 % of the points can be reached at this energy; watch 300 units (95.8 s);
  branch ω₁ < 0. Largest energy error of the start points 8.5e-14 J. File: scratchpad `leaf/section_E91_480.npz`, picture `leaf/section_E91.png`.
- Parted within 95.8 s: 89.6 % of the reachable points.
- Check against the kick map: the two columns nearest θ₂ = 0 (θ₂ = ±0.0065 rad) give the same verdict (parted within 95.8 s or not) as the
  stored eye map along the same 201 kicks, 99.5 % and 98.5 % (nearest eye pixel; the columns sit 0.0065 rad off the line).
- What the sheet shows: black islands of regular motion (a large one at the bottom, two lens-shaped ones on either side, a thin one
  lying along θ₂ = 0 in the upper half), and a sea whose colours are swept into folded filaments: the stable manifolds.

### Result 2: why θ = 0 is a special slice (algebra)
The map R: (θ, p, t) → (−θ, p, −t) is a reversing symmetry. H(−θ, p) = H(θ, p) because M depends on cos(θ₁ − θ₂) and U on cos θ;
∂H/∂p is even in θ and ∂H/∂θ odd. So if x(t) is a motion, R x(−t) is one too. Its fixed set {θ = 0} is exactly the plane of kicks.

So every kicked motion is symmetric: its past is the mirror image of its future, x(−t) = R x(t). The plane of kicks is not an arbitrary slice but the
symmetry plane of the dynamics. On each sheet Σ_E, R acts as (θ₂, p₂) → (−θ₂, p₂) and reverses the return map; the kick line θ₂ = 0 is
the sheet's symmetry line. Consequences, seen in the picture:
- islands and the regular set are exactly mirror-symmetric about θ₂ = 0, while t* (a forward-time quantity) is only nearly so;
- islands around symmetric periodic orbits sit on the line and are often long and thin along it. The kick line then runs down the length
  of an island, which shows up in the kick map as a smooth black band that ends where the island ends.

The larger space Numa felt: the kick plane is the symmetry plane inside each 3-D energy shell. Any start with θ ≠ 0 lies off it and
shows the two missing directions.

## 6. The same story in fourteen small steps

1. **A state is four numbers.** Two angles (θ₁, θ₂) say where the rods are; two angular momenta (p₁, p₂) say how hard they are turning.
   Four numbers fix the whole future: the motion is a curve x(t) in a 4-D space.
2. **Energy fences the motion in.** H is constant, so the curve never leaves its energy shell H = E. One equation removes one dimension,
   so the shell is 3-D. It is like a marble on a hilly floor that can never climb above the height its speed allows.
3. **A kick is a start from hanging still.** θ₁ = θ₂ = 0, so only (p₁, p₂) are free: the kicks form a 2-D plane.
4. **The plane meets each shell in a curve.** On the plane, H = K(p) = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂², so the kicks of one energy form
   the ellipse K = E: one dimension out of the shell's three.
5. **A strobe photograph flattens a shell to a sheet.** Flash a lamp each time the upper rod swings through the bottom (θ₁ = 0, turning
   one fixed way), and note the lower rod's angle θ₂ and momentum p₂. Each motion leaves a trail of dots on a 2-D sheet Σ_E. p₁ is
   not free there: the energy fixes it, p₁ = [C cos θ₂ p₂ ± √D]/B (equation in §2).
6. **The kicks are one line on that sheet.** A kick has θ₂ = 0 at the flash, so the kicks of energy E are the line θ₂ = 0 of Σ_E.
7. **Regular motion draws closed curves.** If the motion is regular (like a planet's orbit), its dots lie on a closed curve on the
   sheet, a slice of an invariant torus. Many such curves nested together form an island.
8. **In an island the twin drifts and does not explode.** Near a torus the twin's frequency differs a little, so the gap grows in
   proportion to time: d(t) ≈ d₀ + (∂ω/∂I) δI · t. From 10⁻⁴ to 0.1 is a factor 1000. With a slow linear drift that takes a very long
   time, often longer than any watch. So islands look black. (Inference: a regular kick can still part if the watch is long enough,
   through the drift alone.)
9. **In the sea the twin explodes.** Chaotic dots fill an area. There the gap grows like d₀ e^{λt}, and the twin parts after
   t* ≈ (1/λ) ln(0.1/10⁻⁴) = 6.91/λ. At λ of order 0.1 to 1 per second that is seconds to a minute or so.
10. **Some starts linger on a ridge first.** Unstable periodic orbits are like a ball balanced on a ridge. The starts that lead onto
    the ridge (its stable manifold) are curves on the sheet. A start a distance δ from such a curve rides the ridge for a time of
    about (1/λ) ln(1/δ) before falling off. That adds to t*, which is why t* rises without bound as a start nears a manifold.
11. **Stretching and folding make the filaments.** The flow stretches each small patch of the sheet and folds it back, like kneading
    dough. Each fold copies the manifold curves into thinner and thinner layers. That is the swirled, layered look of the sea, and the
    fractal: there is structure at every magnification.
12. **The mirror that makes the kick plane special.** The energy does not change when both angles flip sign. A motion run backwards
    and mirrored, θ → −θ, is therefore again a motion. The states that the mirror leaves alone are exactly θ = 0: the kicks. So every
    kicked motion is symmetric in time, and its past is the mirror image of its future.
13. **On the sheet the mirror is the line θ₂ = 0.** Islands and the regular set are mirror images about it. Islands around symmetric
    periodic orbits sit on the line, often long and thin along it. The kick line runs down the length of such an island and leaves it
    where its closed edge crosses the line.
14. **That is the cutoff.** Seen only along the line, a smooth region stops dead. Seen on the sheet, the same region bends away
    into θ₂ ≠ 0, a direction the kick plane cannot show. The fluid look is the colours of the sea; the cutoffs are island edges
    met at an angle.

### Result 3: the same sheet at 3840 × 2160 on the GPU (run s1, notebook fig-13-fractal-tail v3, 21:49 to 22:26 Berlin)
- 8,062,820 of 8,294,400 points reachable; watch 1000 units (319.4 s); 2,137 s on 2 T4. Checks: GPU against processor identical on 512 sheet points
  at both thresholds (max step difference 0); the usual 1,024-kick check identical too.
- Parted within 31.9 / 95.8 / 319.4 s: 76.2 % / 89.7 % / 95.9 % of the reachable points. Not parted at 319.4 s: 4.08 %.
- Pictures (scratchpad `leaf/`): sheet_E91_4k_w1000.png (whole, 1 point per pixel) and sheet_E91_4k_w300.png. Read-back, alpha first:
  opaque, every reachable pixel identical to the colour of its stored t* (share 1.0), black share = not-parted share at both watches.
- What it shows, three close-ups at full resolution:
  - spine: the thin island lying along θ₂ = 0 (the kick line). It is broken where a band of filaments crosses the line. So along the
    kick line, the black stops exactly where a filament band cuts across it. That is the cutoff of the kick map, seen from the side.
  - island: the big island at the bottom, with rings of regular motion and a ragged edge of broken rings and small black flecks (islands
    around islands); the last partings (green) hug its edge.
  - lens: the side islands are chains of thin slanted pieces, each with a green fringe, sitting on the swirls of the sea.
