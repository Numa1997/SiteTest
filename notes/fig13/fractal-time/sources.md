# Sources for the divergence-time fractal, read in full (2 December 2026)

PDFs read whole with pdftotext; swaptube cloned and read at commit 5a775b6 (5 July 2025).

1. **J. S. Heyl, "The Double Pendulum Fractal"**, University of British Columbia, preprint dated 11 August 2008, 5 pp.
   (copy: https://www.famaf.unc.edu.ar/~vmarconi/fiscomp/Double.pdf). Not on arXiv: arXiv:0808.1593, sometimes given for it, is an
   unrelated paper (Hardcastle et al., Centaurus A). Model: "two identical thin rods (I = 1/12 Ml²)", the same machine as Fig. 13.
   Starts: both rods at rest, −π < θ₁, θ₂ < π. Colour: time until either rod flips (θ = π), in units of √(l/g): bands < 10, 10–100,
   100–1000, 1000–10000, white if no flip within 10⁴. Adaptive RK4 (Numerical Recipes). "quasi-self-similar structure".
   Fat fractal: on a 2¹⁵ × 2¹⁵ grid, μ(ε) = (boundary points) × ε², boundary point = non-flipping with a flipping neighbour; fit
   μ(ε) = Aε^β + μ(0): "For the entire set μ(0) ≈ 0.057 or about 0.15% of the entire area of initial conditions (4π²)" (0.144 %).
   No value of β or A and no uncertainties are given.
2. **C. M. Bender, J. Feinberg, D. W. Hook, D. J. Weir, "Chaotic systems in complex phase space"**, Pramana – J. Phys. 73, 453–470
   (2009), DOI 10.1007/s12043-009-0099-3, arXiv:0809.1975. Point masses on massless unit rods (not Heyl's rods). Repeat Heyl's
   picture with a three-stage Gauss–Legendre Runge–Kutta method (fully symplectic): 600 × 600 angles at rest, flip when either bob's
   angle exceeds π, black if no flip within 100 time units. Then extend the dynamics to complex phase space.
3. **J. P. Parker, D. Goluskin, G. M. Vasil, "A study of the double pendulum using polynomial optimization"**, Chaos 31, 103102
   (2021), DOI 10.1063/5.0061316, arXiv:2106.13518. Point masses, g = 1. Flip defined as the rods crossing (θ₂ − θ₁ = ±π), not
   Heyl's. Fig. 2: time to first flip from rest, truncated at t = 100 (ode45, abs. tol. 1e-10, rel. tol. 1e-7). Sum-of-squares
   barrier functions prove, for ovals of starting angles, that no flip happens before T = 6: an inner bound on the non-flipping set.
4. **2swap, "Double Pendulums are Chaoticn't"**, YouTube, 11 July 2025, https://www.youtube.com/watch?v=dtjb2OhEQcU; code
   github.com/2swap/swaptube. Heyl's rod equations, g = 9.8, l = 1, m = 1, fixed-step RK4, double. The momentum map: θ₁ = θ₂ = 0,
   p₁ ∈ ±20·W/H, p₂ ∈ ±20; twin θ₁ + 1e-4; after each step d = min(1, √(Δθ₁² + Δθ₂² + Δp₁² + Δp₂²)), averaged (4000 steps of
   0.05/30 s = 6.67 s). This is exactly Fig. 13's published measure. His description credits Heyl and says Heyl plots flips "as
   opposed to divergent behavior, which I focused on".

What is new in Fig. 13's divergence-time picture: the plane of kicks given to the hanging pendulum (momenta), not starting angles
at rest; the time until the twins part (gap 0.1, uncapped), not the time to a flip; and Heyl's flip time recorded alongside for
comparison.
