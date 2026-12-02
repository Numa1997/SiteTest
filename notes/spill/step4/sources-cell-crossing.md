# Cell-crossing error: what the primary sources say (read whole, 2 Dec 2026)

All three were read as full-text PDFs. Each item below is Fact: it is quoted or read in the source.

1. **Steffen, Kirby, Berzins 2008.** "Analysis and reduction of quadrature errors in the material point method (MPM)".
   Int. J. Numer. Meth. Engng 76(6):922-948. DOI 10.1002/nme.2360. PDF: www-old.cs.utah.edu/~kirby/Publications/Kirby-29.pdf
   - Section 3.2 (p. 927): "lack of regularity in grad phi_i is the root cause of grid cell crossing instabilities". The
     piecewise-linear basis is "only C0 continuous".
   - Section 5.2 (p. 933): the gradient jumps by 1/h, -2/h, 1/h when a particle crosses. The quadrature error of the internal force
     is bounded by (1/h) dx_p, where dx_p is the particle width.
   - Section 5.4 (p. 935): the quadratic B-spline has error O(dx_p^2 / h^2); piecewise-linear has error O(dx_p / h).
   - Section 6 (p. 941): linear MPM "shows a lack of convergence for 20 grid cells and higher".
   - Recommendation: bases "smoother than piecewise-linear". GIMP "greatly reduced the impact of grid crossing, [but] did not
     eliminate it" (p. 922).
2. **Bardenhagen, Kober 2004.** "The Generalized Interpolation Material Point Method". CMES 5(6):477-495.
   DOI 10.3970/cmes.2004.005.477.
   - Abstract: "The noise is due to the lack of smoothness of the interpolation functions, and occurs due to material points
     crossing computational grid boundaries."
   - Section 4.1 (p. 488): the force imbalance is "proportional to the particle stress multiplied by the difference between the
     number of particles on each side of a grid vertex".
   - Section 4.4 (p. 493): the MPM error grows as the cell size falls below some size. "Increasing the resolution will always
     ultimately result in cell crossings, no matter how small the deformation."
3. **Jiang et al. 2016, SIGGRAPH MPM course notes.** DOI 10.1145/2897826.2927348.
   - Section 8.1 (pp. 32-33): the multilinear kernel "is not suitable here". MPM typically requires C1 continuity "to prevent the
     so called cell-crossing instability". Quadratic or cubic B-splines are recommended.
   - Section 10.1 (p. 42), on APIC transfers: "(though not recommended) linear spline".

What this means for us (Inference): our foam stress force uses the C0 trilinear MAC weights. That is the case these papers call
noisy at cell crossings. None of them states "noise ~ 1/dx" for heat booked by a yielded material; test A measures that scaling
directly (`tools/spill/step4_noiseA.py`).
