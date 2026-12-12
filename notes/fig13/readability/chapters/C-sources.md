```
Appendix C · Sources · Part 1
Draws on: page sec. 14, 25 ("Sources and thanks"), 39 ("Further reading"), 55 (sources); derivation-check.md §2, §5, §6;
       the sources opened in this thread for chapters 0 to 4
Fixes: four separate source lists on the page become one; each entry names the exact place used and how far it was read
Provides anchors: none
Notation added: none
Open: parts 2 to 6 cite further sources in their own "Sources used" lists; the assembly step merges them here (the seam
       repair of 12 Dec added only Lall (was "Boyd"), Shiriaev et al. and the 1996 Åström–Furuta version). Entries
       marked "cited from the page" were not opened by this thread; their status is the page's own statement.
```

# Appendix C Sources

One list for the whole story, sorted by author. Each entry gives the full reference, an open link where one exists, the
places used and the chapters that use them, and how far the source was read:

- **read here**: opened and read at the places named by the thread that wrote chapters 0 to 4;
- **read (derivation check)**: read at the places named by the derivation-check thread (`../derivation-check.md`);
- **read (page)**: the page states that it was read by the session that made the measurement;
- **abstract read**: only the abstract was read;
- **located**: the citation was checked and the place found, but the text was not read whole;
- **cited from the page**: taken from the page's own list, not opened here.

No source is cited for anything it does not say at the place named. Where only an abstract was read, only the abstract's
claim is used.

| # | Source | Places used | Chapters | Status |
|---|---|---|---|---|
| 1 | 2swap, "Double Pendulums are Chaoticn't" (video, YouTube, 11 July 2025, 8:58), <https://www.youtube.com/watch?v=dtjb2OhEQcU>, 7:08 to 7:20; the open-source renderer swaptube | the picture of spirographs across a sheet of strikes and the twin-distance map (the idea of Fig. 13) | 0 | title, date, length and channel located (12 Dec 2026); the 7:08–7:20 scene cited from the page (sec. 14, 25), not watched |
| 2 | V. I. Arnold, *Mathematical Methods of Classical Mechanics*, 2nd ed., Springer (1989) | §49 Liouville–Arnold theorem; §45 Maupertuis' principle and the Jacobi metric | 4, 17 | cited from the page (sec. 55) |
| 3 | K. J. Åström, K. Furuta, "Swinging up a pendulum by energy control", *Automatica* 36 (2000) 287–295; the 1996 conference version, <https://www.control.utoronto.ca/~broucke/ece1653s/Intro/ast_fur96.pdf> | the energy law and its Lyapunov function $(E - E_0)^2/2$; combining energy control with a catching controller; 1996 version §3 "Energy control", eqs. (3)–(4) | 14 | 2000 version: read (page, sec. 39); 1996 version §3: read (part 4, 12 Dec) |
| 4 | S. Lall, EE363 (Stanford) lecture "Linear quadratic regulator: discrete-time finite horizon", <https://ee363.stanford.edu/lectures/015_dlqr.pdf> (the page and parts.md named it after Boyd; the slides carry Lall's name) | slide 3 (cost), 14 (dynamic programming), 19 (optimal input), 20 (Riccati recursion), 26–27 (steady state, time-varying) | 14 | read (part 4, 12 Dec) |
| 5 | A. Cabrera, E. D. Leonel, A. C. Marti, arXiv:2312.13436 | chaotic fraction against energy | 6, 18 | abstract read (derivation check); read (page, sec. 55) |
| 6 | L. Casetti, M. Pettini, E. G. D. Cohen, "Geometric approach to Hamiltonian dynamics and statistical mechanics", *Phys. Rep.* 337 (2000) 237, arXiv:cond-mat/9912092 | §III.A.1 eqs. (9)–(11) (Jacobi metric), eq. (27) (Jacobi equation) | 17 | read (derivation check) |
| 7 | L. Chierchia, J. N. Mather, "Kolmogorov–Arnold–Moser theory", *Scholarpedia* 5(9):2123 (2010), <http://www.scholarpedia.org/article/Kolmogorov-Arnold-Moser_theory> | introduction ("most … tori persist (slightly deformed)"); "Nearly-integrable Hamiltonian systems"; "Remarks" (non-degeneracy = frequency map a local diffeomorphism); "Iso-energetic tori and perpetual stability" (in two degrees of freedom tori separate the energy level) | 4 | read here |
| 8 | D. Cline, *Variational Principles in Classical Mechanics* (LibreTexts), §6.12 "Impulsive forces" | eq. 6.79, the generalised impulse $\Delta p_j = \sum\tilde{\mathbf P}\cdot\partial\mathbf r/\partial q_j$ | 1 | read (derivation check) |
| 9 | P. Cvitanović et al., *ChaosBook*, <https://chaosbook.org> | chapter "Invariants" §5.3 (marginal multiplier from the energy), §8.4 (multipliers in pairs); chapter on Poincaré sections; chapter "Lyapunov exponents" | 4, 5, 12 | §5.3, §8.4 read (derivation check); the other chapters located |
| 10 | Drew's Campfire, "Pushing Simulations to the LIMIT to Turn Chaos into Order" (video) | credited by 2swap as an inspiration | 0 | cited from the page (sec. 14, 25) |
| 11 | H. R. Dullin, "Melnikov's method applied to the double pendulum", *Z. Phys. B* 93 (1994) 521–528; preprint <https://secure.maths.usyd.edu.au/u/dullin/preprints/dopePRELIM.pdf> | abstract ("proving it to be a chaotic system"); eqs. (1)–(2) (Lagrangian with $V_i(1 - \cos\varphi_i)$, $\Delta = \varphi_2 - \varphi_1$, $M_1M_2 > C^2$); §2 (integrable cases $g = 0$ and $C = 0$); §4 (zeros of the Melnikov function) | 1, 4, 9 | read here |
| 12 | C. Grebogi, S. W. McDonald, E. Ott, J. A. Yorke, "Final state sensitivity: an obstruction to predictability", *Phys. Lett. A* 99 (1983) 415; open overview: Wikipedia "Uncertainty exponent" | the uncertainty exponent, $D = N - \gamma$ | 19 | cited from the page; the Wikipedia overview read (derivation check) |
| 13 | E. Hairer, C. Lubich, G. Wanner, *Geometric Numerical Integration*, 2nd ed., Springer (2006) | §IV.4 projection onto an invariant | 20, A | located (derivation check) |
| 14 | J. S. Heyl, *The Double Pendulum Fractal* (2008), <https://www.famaf.unc.edu.ar/~vmarconi/fiscomp/Double.pdf> | eq. 4 (the same $A, B, C$), eqs. 5–7 (strike energy as a quadratic form), eqs. 5–10 (Hamilton's equations for this pendulum), eq. 12; eq. (7) the energy argument for which rod can flip | 1, 2, 6 | read (derivation check) |
| 15 | J. Jiménez-López, V. J. García-Garrido, arXiv:2403.07000 | double pendulum chaos at high energy; no law for the fall | 18 | read (page, sec. 55) |
| 16 | J. S. W. Lamb, J. A. G. Roberts, "Time-reversal symmetry in dynamical systems: a survey", *Physica D* 112 (1998) 1; abstract <https://www.imperial.ac.uk/~jswlamb/papers/survey.abs> | reversing symmetries and their fixed sets | 1, 16 | abstract read (derivation check) |
| 17 | J. D. Meiss, "Hamiltonian systems", *Scholarpedia* 2(8):1943 (2007), <http://www.scholarpedia.org/article/Hamiltonian_systems> | eq. (1) the flow $\dot z = J\nabla H$; Liouville's theorem; eq. (9) Poincaré–Cartan integral invariant $\oint p\,dq - H\,dt$; eq. (10) symplectic maps, and the return map to the section $q_n = 0$, $\dot q_n > 0$, $H = E$ is symplectic; eq. (11) action-angle variables; KAM section (twist condition, island chains, chaotic layers) | 3, 4 | read here |
| 18 | E. Ott, C. Grebogi, J. A. Yorke, "Controlling chaos", *Phys. Rev. Lett.* 64 (1990) 1196; open overview: Wikipedia "Control of chaos" | waiting for a chaotic motion to come near an unstable periodic orbit and holding it | 14 | located; full text not opened (page, sec. 39) |
| 19 | M. Z. Rafat, M. S. Wheatland, T. R. Bedding, "Dynamics of a double pendulum with distributed mass", *Am. J. Phys.* 77 (2009), arXiv:0812.0393, <https://arxiv.org/abs/0812.0393> | eqs. 1–3 (rods' energies); §III.B (no torque without gravity, angular momentum kept); §V (first chaos at $E \approx 4$–4.5, below the 16.97 at which the outer plate can turn over; global chaos at $E \approx 25$, below 37.95) | 1, 3, 6, 9 | read (derivation check) |
| 20 | Salnikov, arXiv:1303.4904, <https://arxiv.org/abs/1303.4904> | non-integrability of the double pendulum in constant gravity | 4 | abstract read here |
| 20a | A. S. Shiriaev, L. B. Freidovich, S. V. Gusev, "Transverse linearization for mechanical systems with several passive degrees of freedom with applications to orbital stabilization", *Proc. 2009 American Control Conference*, St. Louis, 10–12 June 2009, p. 3039, <https://folk.ntnu.no/skoge/prost/proceedings/acc09/data/papers/0312.pdf> | transverse (orbital) linearisation as the next model for the catch (the page's "Shiriaev and co-workers", sec. 38) | 21 | abstract read (part 6, 12 Dec) |
| 21 | M. I. Soskin, R. Mannella, O. M. Yevtushenko, arXiv:0711.4827; I. I. Shevchenko, arXiv:1312.7099 | the width of the chaotic layer near a separatrix | 18 | located (derivation check) |
| 22 | G. J. Sussman, J. Wisdom, *Structure and Interpretation of Classical Mechanics* (SICM) | §4.5 Poincaré–Birkhoff (read); §4.6 KAM (located) | 4, 12, 17 | read / located (derivation check) |
| 23 | D. Tong, *Classical Dynamics* (Cambridge lecture notes), <https://www.damtp.cam.ac.uk/user/tong/dynamics.html> (read from the davidtong.org copies of chapters 2 and 4) | §2.1 principle of least action; §2.4 symmetries (Noether); §2.6 eq. (2.129) normal modes $V\mu = \omega^2T\mu$; §2.6.1 point-mass double pendulum, $\omega^2 = (2 \mp \sqrt2)g/l$; §3.2 eq. (3.23) the rod's $I = ml^2/12$; §3.2.2 eq. (3.27) angular momentum; §3.3 eq. (3.30) König's split; §4.1 Legendre transform and Hamilton's equations; §4.2 Liouville's theorem (the sentence "the area of phase space is invariant under any Hamiltonian evolution" is in §4.6.1); §4.4 canonical transformations; §4.5.1 the oscillator in action-angle variables; §4.5.2 eqs. (4.131)–(4.132) and the unnumbered Liouville theorem on integrable systems. Tong does not treat KAM or Poincaré sections. | 1, 2, 3, 4 | chapters 2 and 4 read here; §3.2, §3.2.2, §3.3 read (derivation check) |
| 24 | Wikipedia, "Pendulum (mechanics)", revision 1381752772, <https://en.wikipedia.org/wiki/Pendulum_(mechanics)> | "Arbitrary-amplitude period", power series $T = T_0(1 + \theta_0^2/16 + \dots)$; "Compound pendulum", a uniform rod swings like a simple pendulum of $\tfrac23$ its length | 3 | read here |
| 25 | Wikipedia, "Kolmogorov–Arnold–Moser theorem" and "Poincaré map" | statement of KAM; a periodic orbit is stable if and only if the fixed point of its Poincaré map is | 4 | read here (background; chapter 4 cites the Scholarpedia articles instead) |

## Sources the story does not use

Training memory is not a source. Where a fact in chapters 0 to 4 rests on none of the sources above, it is derived on the
page and checked in `part1_checks.py` (55 checks, 0 failures); `../check_derivations.py` checks the page's own equations.

---

### Data and checks

1. Places marked "read here" were opened in this thread on 12 December 2026 through the free web tools (WebSearch, the
   web-fetch agent and TinyFish fetch); Tong's notes were read from davidtong.org because damtp.cam.ac.uk was not reachable
   from this thread.
2. Places marked "read (derivation check)" are those listed in `../derivation-check.md` §2, §5 and §6.
