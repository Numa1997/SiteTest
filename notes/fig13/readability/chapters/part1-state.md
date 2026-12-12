# Part 1 (foundations) rewrite thread: state

Thread "Rewrite the foundations chapters", started 12 December 2026. Branch `claude/project-thread-awbjja`.
Reread this file first after a compaction.

## Aim
Write chapters 0–4 and appendix C of the Fig. 13 story as Markdown drafts in this folder, per `../parts.md` (Part 1),
`../notation.md` (symbols, fixed; do not edit), style of `../sample-machine.md`. Notes only: live page, figures, films,
data untouched. One PR (only my chapter files + this state file), merge it myself, report in the thread.

## Rules (Numa, via coordinator and CLAUDE.md)
- Drafts only; no integration runs, rendering, Kaggle, GPU, nothing on Numa's computer. SymPy for my own algebra is fine.
- Web: skill web-tool-ladder first; free tools only; never Firecrawl. Cite only sources opened at the place named.
- Do not message other threads; report only in this thread. Fact/Inference/Opinion labels; metric units.
- Commits authored "Numa Koudsie", no attribution lines. One line in the thread per finished chapter.
- Do not change notation.md or parts.md; report faults instead.

## Files (planned)
- `00-reading-guide.md`, `01-machine.md`, `02-strike-and-sheet.md`, `03-small-swings.md`, `04-phase-space.md`,
  `C-sources.md`, `part1_checks.py` (SymPy checks of my algebra), this file.

## Sources opened in this thread (12 Dec)
- Tong, Classical Dynamics, chapters 2 and 4 (davidtong.org clas2.pdf, clas4.pdf), via a fetch agent: §2.1; §2.5.2
  double pendulum Lagrangian (2.72); §2.6 small oscillations, eq. (2.129) Vµ = ω²Tµ; §2.6.1 double pendulum, point
  masses, ω² = (g/l)(2 ∓ √2); §4.2 Liouville (statement unnumbered, proof via Jacobian eq. 4.45); §4.5.2 Integrable
  systems, eqs. (4.131)–(4.132), "Liouville's Theorem on Integrable Systems" (unnumbered). KAM not found in Tong.
- Meiss, "Hamiltonian systems", Scholarpedia 2(8):1943 (2007): eq. (1) ż = J∇H; Liouville (divergence zero);
  Poincaré invariant eq. (9); symplectic maps eq. (10) and the Poincaré section q_n = 0 is symplectic; action-angle
  eq. (11); Liouville integrability; KAM with twist condition D²H₀ nonsingular; island chains. Read whole.
- Chierchia and Mather, "Kolmogorov–Arnold–Moser theory", Scholarpedia 5(9):2123 (2010): intro; nearly-integrable
  systems; Remarks (non-degeneracy = frequency map local diffeo); "Iso-energetic tori and perpetual stability" (2 dof:
  tori separate the energy surface). Read.
- Dullin, "Melnikov's method applied to the double pendulum", Z. Phys. B 93 (1994) 521; preprint
  secure.maths.usyd.edu.au/u/dullin/preprints/dopePRELIM.pdf: eqs. (1)–(2) same Lagrangian, V_i(1 − cos φ_i), Δ = φ2 − φ1,
  M1M2 > C²; integrable cases g = 0 and C = 0 (§2); chaos proven near C = 0 (§3–4). Read.
- Salnikov, arXiv:1303.4904, abstract: non-integrability of the double pendulum in constant gravity. Abstract read.
- Wikipedia "Poincaré map" (definition; stability via fixed point), "KAM theorem" (statement). Read.
- Wikipedia "Pendulum (mechanics)" rev. 1381752772: arbitrary-amplitude period T = T0(1 + θ0²/16 + …); compound pendulum. Read (TinyFish).

## Status (12 Dec)
- [x] ch 0  [x] ch 1  [x] ch 2  [x] ch 3  [x] ch 4  [x] C  [x] checks (55 ok, 0 failures)  [ ] PR merged  [ ] final report
- Commits on the branch: 9eae1a7 ch1, 68027da ch2, 7a7090e ch3, abfd718 ch4, e0db18c symbols, e7d308b/f6e2bd0 ch0, then C.

## Faults found in shared ground (for the final report; not edited)
1. notation.md §7 defines "mirror" as the time reversal R, but parts.md names (1.19) (θ, p) → (−θ, −p) `1:mirror`. The
   drafts use "mirror" for (1.19) (left-right image) and "reversal" for R.
2. parts.md lists Tong §2.6.1 as "the double pendulum": it is the point-mass double pendulum (fine for the method). parts.md
   lists Tong §4.5 for Liouville–Arnold/KAM: Tong has no KAM; KAM is sourced to Scholarpedia (Meiss; Chierchia–Mather).
3. τ is defined in notation.md as chapter 14, but parts.md merges page (54) (motor torque) into ch 1: ch 1 uses τ once in a ★ box.
4. derivation-check.md attaches 42.13 % to 4 361 866 (known slip; notation.md §7 already says so).
5. The window half-width 35.6 (page, notation.md) vs the listed cell centres (±3.556 … ±32.00), which imply 35.56.
6. notation.md has no symbol for chapter 3's mode shapes etc.; used free letters ϖ, Υ, 𝛖, ς, ι (local). The page's (73)
   uses the old zero of V; chapter 4 rewrites it. W (energy left at the flash) would clash with the Gramian W: used T.

## Claims not justified from page or source (for the final report)
- "Inference" in ch 3 §3.6 that the sub-9.8 J chaotic layers are too thin/slow for the 6.67 s map: an inference, not tested.
- ch 4 §4.8 "breaks first near whole-number ratios" rests on Meiss's KAM section (island chains at resonances), stated in words.
