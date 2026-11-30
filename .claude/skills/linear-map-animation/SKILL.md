---
name: linear-map-animation
description: Show a linear transformation of a picture (a shear, stretch, rotation, change of axes, or straightening of tilted ellipses) as a smooth animation whose matrix is exact and invertible - find the matrix that makes a quadratic form (an energy, a variance, a metric) into a sum of squares, split it into shear, stretch and turn, animate each move with its parameter on screen, carry every drawn thing with it, and undo it at the end. Use whenever a picture looks tilted, sheared, squashed or skewed and someone asks why, wants it "unsheared", "straightened", "centred", or wants a change of coordinates or a linear map animated or explained. Includes decompose.py.
---

# Animating a linear map

A picture that looks sheared usually has a quadratic quantity behind it (an energy, a variance, a cost) whose level curves are
tilted ellipses. The straight view is the one in which that quantity is a plain sum of squares. Finding it is algebra; showing it
is three moves the eye can follow.

## 1. Find the matrix

Write the quantity as K = vᵀ G v with G symmetric and positive. Any T with Tᵀ T = G gives new coordinates u = T v in which
K = |u|², so its level curves are circles. Every such T differs from another by a rotation, so choose the rotation that gives
the new axes a meaning (in the double pendulum: across = spin, both rods together; up = fold, rods against each other).

`scripts/decompose.py` does the algebra for a 2 by 2 G: it prints the shear, stretch and turn, the full matrix, its inverse
and determinant, the tilt of the ellipses and the angle between the old axes measured by G, and checks Tᵀ T = G.

```bash
python3 scripts/decompose.py 6/7 -9/7 24/7                 # G = [[a, b], [b, c]]: K = a x² + 2b xy + c y²
python3 scripts/decompose.py 6/7 -9/7 24/7 --target "0.4330 0.4330 -0.8183 1.8003"   # match a chosen T up to rounding
```

## 2. Split it into moves the eye can follow

T = Q · D · S, with

- S = [[1, −s], [0, 1]], a shear: x becomes x − s·y, with s = −G₁₂/G₁₁, from completing the square:
  K = G₁₁(x − s y)² + (det G / G₁₁) y². It is the essential move. Tell the viewer what s is physically; in the pendulum it is the coupling
  between the rods divided by the lower rod's inertia, 3/2.
- D = diag(√G₁₁, √(det G / G₁₁)), a stretch that turns the upright ellipses into circles.
- Q, a rotation by the angle that puts the meaningful directions on the axes.

Animate them one after another, never together, each with its own 0-to-1 progress and its own scene and caption. Build the
matrix of the moment as Q(u_r) · D(u_d) · S(u_s). At full progress it must equal T; make that a check of the film.

## 3. Carry everything with it

Draw the picture, a faint grid of the old axes, the level curves, the axes, and their labels all through the same matrix
(see film-motion-and-layout for the `scr()` function and the image transform). The grid is what makes a shear visible.
Show the matrix in the readout as it changes, with the parameter (`s = 0.51`), so the viewer sees the numbers move with the
picture. Draw level curves from the circle in the new coordinates carried back by T⁻¹: they are then exact at every instant.

## 4. Undo it

The determinant is never zero, so every move can be undone. End the film by running the three moves backwards, last first.
It proves nothing was lost, and it returns the viewer to the picture they know.

## 5. Say what did not change

A change of coordinates renames points; it moves no object. If the viewer asks "what is the physical system of the straight
picture", answer: the same system, with each point named by what it does. Then, if one exists, show the different system whose
own picture is straight without any transformation (in the pendulum: the lower rod hung at its middle, coupling zero), and
what it loses (there, the chaos).
