```
Appendix C · Sources · Part 1
Draws on: page sec. 14, 25 ("Sources and thanks"), 39 ("Further reading"), 55 (sources); derivation-check.md §2, §5, §6;
       the sources opened in this thread for chapters 0 to 4
Fixes: four separate source lists on the page become one; each entry names the exact place used and how far it was read
Provides anchors: none
Notation added: none
Open: none. Cold read (12 Dec): the "Sources used" lists of chapters 5 to 21, A and B are merged here (rows 26–32 new;
       rows 5, 6, 9, 11, 12, 15, 19, 20, 21 updated; authors of rows 5, 15, 20, 21 and 28–29 checked on arXiv, which
       corrected "A. Cabrera" to S. Cabrera and "M. I. Soskin" to S. M. Soskin). Entries marked "cited from the page" were
       not opened; their status is the page's own statement.
Cold read (12 Dec, P1 editor): Tong chapters 2, 3, 4 reopened and every place of row 23 checked (all section and equation
       numbers right; "König" is our name, not Tong's); ChaosBook row 9 §5.3 and §8.4 reread, chapter 4 now cites the same
       chapter titles; Rafat row 19 gains §IV eq. (21) (energy unit) and §V.C; heading "What is not sourced"; file names
       moved out of the prose into the Data notes.
```

# Appendix C Sources

One list for the whole story, sorted by author. Each entry gives the full reference, an open link where one exists, the
places used and the chapters that use them, and how far the source was read:

- **read here**: opened and read at the places named by the thread that wrote chapters 0 to 4;
- **read (derivation check)**: read at the places named by the derivation-check thread (Data note 2);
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
| 5 | S. Cabrera, E. D. Leonel, A. C. Marti, "Regular and chaotic phase space fraction in the double pendulum", arXiv:2312.13436 (2023), <https://arxiv.org/abs/2312.13436> | abstract: regular at low energy, chaos abundant in between, regular again at high energy; the chaotic fraction grows exponentially at low energy | 6, 18 | abstract read (ch. 6 thread; authors' names checked on arXiv in the cold read) |
| 6 | L. Casetti, M. Pettini, E. G. D. Cohen, "Geometric approach to Hamiltonian dynamics and statistical mechanics", *Phys. Rep.* 337 (2000) 237–341, arXiv:cond-mat/9912092 | §III.A.1 eqs. (5)–(8) (Maupertuis), (9)–(11) (Jacobi metric), (12)–(14) and the Theorem after (14); eqs. (26)–(28) (Jacobi equation); text after eq. (58) (two dimensions: Gaussian curvature) | 17 | read (ch. 17 thread, full text) |
| 7 | L. Chierchia, J. N. Mather, "Kolmogorov–Arnold–Moser theory", *Scholarpedia* 5(9):2123 (2010), <http://www.scholarpedia.org/article/Kolmogorov-Arnold-Moser_theory> | introduction ("most … tori persist (slightly deformed)"); "Nearly-integrable Hamiltonian systems"; "Remarks" (non-degeneracy = frequency map a local diffeomorphism); "Iso-energetic tori and perpetual stability" (in two degrees of freedom tori separate the energy level) | 4 | read here |
| 8 | D. Cline, *Variational Principles in Classical Mechanics* (LibreTexts), §6.12 "Impulsive forces" | eq. 6.79, the generalised impulse $\Delta p_j = \sum\tilde{\mathbf P}\cdot\partial\mathbf r/\partial q_j$ | 1 | read (derivation check) |
| 9 | P. Cvitanović et al., *ChaosBook.org*, version 16, <https://chaosbook.org> | ch. 5 "Cycle stability" §5.2.1, §5.3.1, §5.4, §5.5, fig. 5.2; ch. 6 "Lyapunov exponents" §6.1 (rotation matrices), §6.2 eqs. (6.5)–(6.11), remark 6.1; ch. 8 "Hamiltonian dynamics" §8.4 eq. (8.21) (if Λ is a multiplier of a symplectic map, so is 1/Λ), §8.5 eq. (8.24); ch. 16 "Fixed points, and how to get them" eq. (16.2), §16.3; chapter on Poincaré sections | 4, 5, 7, 8, 12, 14 | read at these places (ch. 5, 7, 8, 12 threads; derivation check); §5.3 and §8.4 reread in the cold read (12 Dec) |
| 10 | Drew's Campfire, "Pushing Simulations to the LIMIT to Turn Chaos into Order" (video) | credited by 2swap as an inspiration | 0 | cited from the page (sec. 14, 25) |
| 11 | H. R. Dullin, "Melnikov's method applied to the double pendulum", *Z. Phys. B* 93 (1994) 521–528, <https://link.springer.com/doi/10.1007/BF01314257>; preprint <https://secure.maths.usyd.edu.au/u/dullin/preprints/dopePRELIM.pdf> | abstract ("proving it to be a chaotic system"); eqs. (1)–(7) (Lagrangian with $V_i(1 - \cos\varphi_i)$, $\Delta = \varphi_2 - \varphi_1$, $M_1M_2 > C^2$); §2, p. 4 (integrable cases $g = 0$ and $C = 0$; hyperelliptic functions without gravity; the weak-gravity layer "could be done"); §4 (zeros of the Melnikov function) | 1, 4, 9, 10, 11 | read (preprint; the journal version not opened) |
| 12 | C. Grebogi, S. W. McDonald, E. Ott, J. A. Yorke, "Final state sensitivity: an obstruction to predictability", *Phys. Lett. A* 99 (1983) 415 | the original definition of the uncertainty exponent | 19 | not read (no open copy found); cited through row 12a and Daza et al.'s ref. 15 |
| 13 | E. Hairer, C. Lubich, G. Wanner, *Geometric Numerical Integration*, 2nd ed., Springer (2006) | §IV.4 projection onto an invariant | 20, A | located (derivation check) |
| 14 | J. S. Heyl, *The Double Pendulum Fractal* (2008), <https://www.famaf.unc.edu.ar/~vmarconi/fiscomp/Double.pdf> | eq. 4 (the same $A, B, C$), eqs. 5–7 (strike energy as a quadratic form), eqs. 5–10 (Hamilton's equations for this pendulum), eq. 12; eq. (7) the energy argument for which rod can flip | 1, 2, 6 | read (derivation check) |
| 15 | J. Jiménez López, V. J. García-Garrido, "Chaos and Regularity in the Double Pendulum with Lagrangian Descriptors", arXiv:2403.07000 (2024), <https://arxiv.org/abs/2403.07000> | §2 eqs. (9)–(22) (non-dimensional equations); §4 (for a given mass ratio the chaotic fraction is largest at equal lengths); abstract (an exponential law for the chaotic fraction explored as a hypothesis) | 10, 18 | read (§2, §4; ch. 10 thread) |
| 16 | J. S. W. Lamb, J. A. G. Roberts, "Time-reversal symmetry in dynamical systems: a survey", *Physica D* 112 (1998) 1; abstract <https://www.imperial.ac.uk/~jswlamb/papers/survey.abs> | reversing symmetries and their fixed sets | 1, 16 | abstract read (derivation check) |
| 17 | J. D. Meiss, "Hamiltonian systems", *Scholarpedia* 2(8):1943 (2007), <http://www.scholarpedia.org/article/Hamiltonian_systems> | eq. (1) the flow $\dot z = J\nabla H$; Liouville's theorem; eq. (9) Poincaré–Cartan integral invariant $\oint p\,dq - H\,dt$; eq. (10) symplectic maps, and the return map to the section $q_n = 0$, $\dot q_n > 0$, $H = E$ is symplectic; eq. (11) action-angle variables; KAM section (twist condition, island chains, chaotic layers) | 3, 4 | read here |
| 18 | E. Ott, C. Grebogi, J. A. Yorke, "Controlling chaos", *Phys. Rev. Lett.* 64 (1990) 1196; open overview: Wikipedia "Control of chaos" | waiting for a chaotic motion to come near an unstable periodic orbit and holding it | 14 | located; full text not opened (page, sec. 39) |
| 19 | M. Z. Rafat, M. S. Wheatland, T. R. Bedding, "Dynamics of a double pendulum with distributed mass", *Am. J. Phys.* 77 (2009), arXiv:0812.0393, <https://arxiv.org/abs/0812.0393> | eqs. 1–3 (rods' energies); §III.B (no torque without gravity, angular momentum kept; read whole); §IV eq. (21) (energy unit $\tfrac1{12}m_2gL$); §V.B (first chaos at $E \approx 4$–4.5, below the 16.97 at which the outer plate can turn over; global chaos at $E \approx 25$, below 37.95); §V.C (simple double pendulum: first chaos at 0.42 of the outer mass's turn-over energy) | 1, 3, 6, 9 | read (derivation check; §III.B by the ch. 9 thread; §IV–§V reread in the cold read, 12 Dec) |
| 20 | V. Salnikov, "Integrability of the double pendulum – the Ramis' question", arXiv:1303.4904, <https://arxiv.org/abs/1303.4904> | non-integrability of the double pendulum in constant gravity | 4 | abstract read |
| 20a | A. S. Shiriaev, L. B. Freidovich, S. V. Gusev, "Transverse linearization for mechanical systems with several passive degrees of freedom with applications to orbital stabilization", *Proc. 2009 American Control Conference*, St. Louis, 10–12 June 2009, p. 3039, <https://folk.ntnu.no/skoge/prost/proceedings/acc09/data/papers/0312.pdf> | transverse (orbital) linearisation as the next model for the catch (the page's "Shiriaev and co-workers", sec. 38) | 21 | abstract read (part 6, 12 Dec) |
| 21 | S. M. Soskin, R. Mannella, O. M. Yevtushenko, "Separatrix chaos: new approach to the theoretical treatment", arXiv:0711.4827 (2007), §1, §2 eqs. (1)–(3), §4 eqs. (8)–(11); I. I. Shevchenko, "The width of a chaotic layer", *Phys. Lett. A* 372 (2008) 808–816, arXiv:1312.7099, §1, §2 eq. (1), §3 eq. (8) and the paragraph after it | the width of the chaotic layer near a separatrix; the slowly pulsating separatrix | 9, 18 | read at these places (ch. 9 and 18 threads); authors and journal checked on arXiv in the cold read |
| 22 | G. J. Sussman, J. Wisdom, *Structure and Interpretation of Classical Mechanics* (SICM) | §4.5 Poincaré–Birkhoff (read); §4.6 KAM (located) | 4, 12, 17 | read / located (derivation check) |
| 23 | D. Tong, *Classical Dynamics* (Cambridge lecture notes), <https://www.damtp.cam.ac.uk/user/tong/dynamics.html> (read from the davidtong.org copies of chapters 2 and 4) | §2.1 principle of least action; §2.4 symmetries (Noether); §2.6 eq. (2.129) normal modes $V\mu = \omega^2T\mu$; §2.6.1 point-mass double pendulum, $\omega^2 = (2 \mp \sqrt2)g/l$; §3.2 eq. (3.23) the rod's $I = ml^2/12$; §3.2.2 eq. (3.27) angular momentum; §3.3 eq. (3.30) the kinetic-energy split into centre motion and rotation (usually called König's theorem; Tong does not use the name); §4.1 Legendre transform and Hamilton's equations; §4.2 Liouville's theorem (the sentence "the area of phase space is invariant under any Hamiltonian evolution" is in §4.6.1); §4.4 canonical transformations; §4.5.1 the oscillator in action-angle variables; §4.5.2 eqs. (4.131)–(4.132) and the unnumbered Liouville theorem on integrable systems. Tong does not treat KAM or Poincaré sections. | 1, 2, 3, 4 | read here: chapters 2, 3 and 4 reopened in the cold read (12 Dec) and every place in this row checked |
| 24 | Wikipedia, "Pendulum (mechanics)", revision 1381752772, <https://en.wikipedia.org/wiki/Pendulum_(mechanics)> | "Arbitrary-amplitude period", power series $T = T_0(1 + \theta_0^2/16 + \dots)$; "Compound pendulum", a uniform rod swings like a simple pendulum of $\tfrac23$ its length | 3 | read here |
| 25 | Wikipedia, "Kolmogorov–Arnold–Moser theorem" and "Poincaré map" | statement of KAM; a periodic orbit is stable if and only if the fixed point of its Poincaré map is | 4 | read here (background; chapter 4 cites the Scholarpedia articles instead) |
| 26 | R. L. Devaney, "Reversible diffeomorphisms and flows", *Trans. Amer. Math. Soc.* 218 (1976) 89–113, <https://legacy-www.math.harvard.edu/~knill/diplom/lit/DevaneyReversible.pdf> | §1 Proposition 1.1 and the text after it; §4 Propositions 4.1–4.3 and the text after 4.3; §7 (families of symmetric periodic orbits); §2 (the Störmer problem) | 16 | read (ch. 16 thread) |
| 27 | M. Fowler, *Graduate Classical Mechanics* (University of Virginia, Physics 7010), lecture 5 "Mechanical Similarity", <https://galileoandeinstein.phys.virginia.edu/7010/CM_05_MechSim.html> (following Landau and Lifshitz, *Mechanics*, §10, not opened) | section "Lagrangian Treatment": scaling the time when the potential is absent or homogeneous | 11 | read (ch. 11 thread) |
| 28 | A. Bocci, G. Mingari Scarpello, "The Differential Equations of Gravity-free Double Pendulum: Lauricella Hypergeometric Solutions and Their Inversion", arXiv:2104.13211, *Asian Res. J. Math.* 18(3) (2022) 1–18 | abstract: the gravity-free double pendulum solved in closed form by hyperelliptic quadratures | 11 | abstract read |
| 29 | A. Daza, A. Wagemakers, B. Georgeot, D. Guéry-Odelin, M. A. F. Sanjuán, "Basin entropy: a new tool to analyze uncertainty in dynamical systems", *Sci. Rep.* 6 (2016) 31416, arXiv:1605.02342 | §1 eq. (1) (uncertainty exponent = dimension of the space − box dimension of the border); §2 eqs. (5), (6), (9) (box counts) | 19 | read in full (ch. 19 thread) |
| 30 | S. W. McDonald, C. Grebogi, E. Ott, J. A. Yorke, "Fractal basin boundaries", *Physica D* 17 (1985) 125, abstract at <https://ireap.umd.edu/node/3586> | locally connected and locally disconnected fractal borders | 19 | abstract read |
| 31 | Wikipedia, "Runge–Kutta methods", <https://en.wikipedia.org/wiki/Runge%E2%80%93Kutta_methods>, section "The Runge–Kutta method" | the classical RK4 formula and weights; local error $O(\Delta t^5)$, total $O(\Delta t^4)$ | 20, A | read (12 Dec 2026) |
| 32 | Wikipedia, "Hill differential equation"; "Minkowski–Bouligand dimension"; "Uncertainty exponent" | Floquet solutions and the monodromy of a periodic coefficient; box counting (to say what the nearest-neighbour test is not); $f \sim \varepsilon^\gamma$, $D_0 = N - \gamma$ | 17, 19 | read (12 Dec 2026), as background |

## What is not sourced

Training memory is not a source. Where a fact in chapters 0 to 4 rests on none of the sources above, it is derived in the
text itself and checked symbolically (Data note 3).

---

### Data and checks

1. Places marked "read here" were opened in this thread on 12 December 2026 through the free web tools (WebSearch, the
   web-fetch agent and TinyFish fetch); Tong's notes were read from davidtong.org because damtp.cam.ac.uk was not reachable
   from this thread.
2. Places marked "read (derivation check)" are those listed in `../derivation-check.md` §2, §5 and §6.
3. The symbolic checks of chapters 0 to 4: `part1_checks.py` in this folder (0 failures on 12 December 2026, rerun after
   the cold read); `../check_derivations.py` checks the page's own equations. Tong's chapters 2 and 3 were read in the
   cold read from damtp.cam.ac.uk, chapter 4 from the davidtong.org copy (damtp.cam.ac.uk did not answer for it);
   ChaosBook ch. 5 and 8 from chaosbook.org/chapters; Rafat et al. from arxiv.org/pdf/0812.0393.
