---
name: physics-in-films
description: Put real physics into an animation or explainer film - integrate the equations of motion in the page (RK4 at start, stored by time so any frame can be drawn alone), choose example initial conditions by computing first, show sensitivity with a twin started a hair apart, switch gravity or a coupling off to isolate an effect, and make the film prove its numbers with checks (energy drift, conserved quantities, separations). Use whenever an animation shows a pendulum, orbit, oscillator, particle or any simulated mechanical system, or when a film must demonstrate chaos, stability, a conserved quantity or "what it looks like in real life". Includes a JavaScript integrator in assets/sim.js.
---

# Physics inside a film

A film that shows a pendulum must show the real pendulum: the same equations as the figure it explains, integrated well
enough that a check can prove it, and examples chosen by computation, not by eye.

## Integrate once, index by time

At start-up, integrate every motion the film shows and store the state 240 times a second; draw any frame by interpolating at
its time. Then `renderFrame(f)` never depends on the frame before, so a renderer or a player can jump anywhere.
`assets/sim.js` has a Hamiltonian integrator for two coupled angles with a constant-structure mass matrix
M = [[A, C cos(θ₁ − θ₂)], [C cos(θ₁ − θ₂), B]] and potential −U₁ cos θ₁ − U₂ cos θ₂ (the double pendulum and its relatives, after
Dullin), RK4 with ten steps of 1/2400 s per stored sample. Switching a parameter gives a different machine with no new code:
U₁ = U₂ = 0 is gravity off; C = 0 is the pendulum whose rods do not drag each other.

Accuracy: report the energy drift over the longest run as a check; under 1e-6 J is what was reached with 1/2400 s steps.

## Choose examples by computing first

Before writing a scene that claims "this one parts and that one stays", scan candidates in a short script and keep the ones
that show the effect clearly and robustly. Examples from the pendulum films:

- a strike whose twin (θ₁ + 0.0001 rad) is 0.13 m away after 2 s and 2.4 m after 4 s, and one whose twin stays within 0.0002 m;
- at the same energy without gravity, splits of 50, 55 and 58° swing back and 62, 65, 70° fold through: show 55° and 65°;
- on the 60° line with gravity, at 100 J, the twins are 0.72 m apart after 4 s.

## Show an effect alone, then together

Switch off what hides the effect (gravity, a coupling, friction), say so on screen ("gravity off" in a corner), show the clean
behaviour, then switch it back on and show what it changes. A ghost of the starting position, drawn faint, lets the viewer see
what did not move at the first instant.

## The twin

Sensitivity is shown by a second copy started a hair apart, drawn first in pale blue so the main one lies on top, with the
distance between their tips in the readout. "Bright" and "dark" on a chaos map then have a picture the viewer has seen.

## Checks to put in FILM.checks()

Energy drift; each conserved quantity that should be conserved (p₁ + p₂ without gravity); the initial velocities a caption
quotes (ω computed from the strike by M⁻¹p); every "parts" and "stays" claim with its distance; every threshold claim with the
number that decides it (largest |θ₂ − θ₁| below or above π).
