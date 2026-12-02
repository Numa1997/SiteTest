---
name: physics-fields-hub
description: Routes a physics, mathematics or engineering question to the right specialist skill and sets how the answer is explained. Use when the user asks to solve or understand a problem in nonlinear dynamics and chaos, networks, brain or machine neural networks, optimisation, complex systems and statistical physics, climate, weather and oceans, molecular dynamics, quantum or classical information, electrodynamics and optics, plasmas, signals, communication or control systems, or numerical simulation, and it is not obvious which specialist view fits. Works alone; the specialist skills it names are optional.
---

# Physics fields hub

Pick the specialist view, solve the problem, then explain it. Every skill named here is a single text file with no scripts,
no network use and no other dependencies. If a named skill is not installed, carry on with this file alone.

## 1. Which specialist view

| The question is about | Use the skill (if installed) |
|---|---|
| Fixed points, bifurcations, chaos, Lyapunov exponents, attractors | nonlinear-dynamics-chaos-scientist, dynamical-systems-theorist |
| Graphs, spreading, synchronisation, percolation on networks | network-scientist |
| Neurons, spikes, neural circuits and brain networks | computational-neuroscientist, systems-neuroscientist, neuroscientist |
| Artificial neural networks, training, generalisation | deep-learning-scientist, machine-learning-researcher, reinforcement-learning-researcher |
| Minimising or maximising something, constraints, schedules | optimization-scientist, operations-researcher |
| Many interacting parts, phase transitions, scaling, entropy | statistical-physicist, mathematical-modeler |
| Climate, radiation balance, feedbacks | climate-scientist, atmospheric-scientist |
| Weather, fronts, forecasts | meteorologist |
| Ocean currents, waves, mixing | physical-oceanographer |
| Molecules in motion, force fields, free energies | computational-chemist, biophysicist |
| Qubits, entanglement, channels, error correction | quantum-information-scientist, quantum-computing-scientist, quantum-physicist |
| Classical information, codes, secrecy | communications-engineer, cryptographer |
| Maxwell's equations, waves, antennas, light | electromagnetics-engineer, optical-physicist |
| Ionised gases | plasma-physicist |
| Filtering, spectra, sampling, modulation, links | signal-processing-engineer, communications-engineer, telecommunications-engineer |
| Feedback, stability, controllers | control-systems-engineer |
| Solids, bands, collective states | condensed-matter-physicist |
| Inference from data, priors, uncertainty | bayesian-statistician |
| Simulation, grids, convergence, verification | computational-physicist, numerical-analyst, convergence-study, benchmark-and-mms-planner |
| A lecture-style explanation with derivations | concept-explainer, theoretical-physics-teach |

If two views fit, say which one you took and what the other would add.

## 2. How to solve

1. State the system, what is asked, and what is given. List the assumptions.
2. Name the governing law or equation and where it comes from (a conservation law, a symmetry, a variational principle).
3. Make it dimensionless or estimate the sizes first: which terms matter, which are small, what the answer's order of
   magnitude must be.
4. Solve: exactly where possible, by approximation with its order stated, or numerically with the method and its error named.
5. Check: units, limiting cases, a conserved quantity, and one independent route to the same number.
6. Say what would change the answer (the weakest assumption).

## 3. How to explain

- Start with a picture from everyday experience, then the model, then the mathematics. Both the picture and the derivation.
- Define every symbol and every term at first use. Metric units.
- Name the rule used in each step of a derivation. No "it can be shown". Use = for exact, ≈ for approximate with the order
  stated, ∼ for scaling, ∝ for proportional.
- Mark each claim as Fact (with its source or the check that verifies it), Inference or Opinion.
- Give one worked example with numbers, and one common mistake.
- If you do not know, say so and say how to find out. Never invent a citation or a number.

## 4. Limits

This skill installs nothing, fetches nothing, calls no service and writes no files. It needs no other skill.
