# Fixes for the P1 cold read (chapters 00 to 04 and appendix C), 12 December 2026

Files edited: chapters/00-reading-guide.md, 01-machine.md, 02-strike-and-sheet.md, 03-small-swings.md, 04-phase-space.md,
C-sources.md. Each header's "Cold read (12 Dec)" line lists the changes in that file.
Sources reopened for this pass (free tools: TinyFish fetch, WebFetch, WebSearch): Tong, *Classical Dynamics*, chapters 2
and 3 (damtp.cam.ac.uk) and 4 (davidtong.org copy; damtp did not answer); ChaosBook v16 ch. 5 and ch. 8 (chaosbook.org);
Rafat, Wheatland, Bedding, arXiv:0812.0393 full text.

## reader-P1.md

1. fixed (lead editor): ch. 4 problem 2 rewritten.
2. fixed (lead editor): ch. 2 problem 1 answer by effective inertias.
3. fixed (lead editor): §1.12 strike reversal with time reversal.
4. fixed (lead editor): ch. 0 "always predictable" removed.
5. fixed (lead editor): §4.3 "More than volume" not ★, only the proof (4.4).
6. fixed (lead editor): "the page" defined in §0.3. Also done here: the remaining story sentences that argued with the
   page were moved to Data notes (ch. 2 "range P = 20"; ch. 4 the page's (72), (73), sec. 22, sec. 46 → Data note 4.3;
   ch. 3 the page's (90) → Data note 3.1); ch. 0 §0.3 example handle changed from (59) to (73).
7. fixed: the page's (90) paragraph and tag `3.p90` moved from Checks to ch. 3 Data note 1.
8. fixed (lead editor).
9. fixed: one value, 3.557, for the orbit; §2.9 says it lies 0.002 right of the cell column p₁ = 3.556 on which it was
   searched; Data note 2.2 gives the refined 3.557313 (tools/fig13/release_check.py:16) and the column 3.556.
10. fixed: ch. 3 source line now "M. Z. Rafat" (initials checked on the arXiv PDF).
11. fixed: Tong chapters 2, 3, 4 reopened today and every place cited in ch. 1 checked; ch. 1 source line and C row 23 now
    say so, so the statuses agree.
12. fixed in part, rejected in part. The place is right: the split is Tong §3.3 eq. (3.30) (§3.2 is the inertia tensor),
    and the quote matches his text ("So we find that the dynamics separates into the motion of the centre of mass R,
    together with rotation about the centre of mass"). Tong does not use the name König: ch. 1 now says the split "is
    usually called König's theorem, a name Tong does not use". Also: the ℓ formula cited to (3.27) now says (3.27) is the
    turning part only.
13. rejected: Tong §2.6.1 is "Example: The Double Pendulum" (normal modes of equal point masses); §2.6.2 is the linear
    triatomic molecule; §2.5.2 derives the Lagrangian. Checked in the damtp PDF of chapter 2.
14. fixed: ChaosBook v16 ch. 5 is "Cycle stability" (its file is invariants.pdf, the source of the old label
    "Invariants"), §5.3 "Floquet multipliers are invariant"; ch. 8 "Hamiltonian dynamics", §8.4 "Symplectic maps" holds
    "if Λ is an eigenvalue of J, so are 1/Λ, Λ* and 1/Λ*". Ch. 4 §4.6 and its source line now cite these titles, as C row 9.
15. fixed (lead editor).
16. fixed: ch. 0 §0.1 and ch. 2 §2.1: taps lie in the swing plane, run from hard left through none to hard right along a
    row and front to back; Fig. 13 is a plan of the hall with each pendulum's photograph at its place.
17.–20. fixed (lead editor).
21. fixed: U = diag(U₁, U₂) added to ch. 3's header notation list and to the ch. 0 symbol table (as in notation.md's
    chapter-local table).
22. fixed: "d" replaced by det D𝒫 / "determinant"; the complex pair written Λ± = ½tr ± (i/2)√(4 − tr²), no angle letter.
    (ν, the reader's proposal, is taken: notation.md's apparatus letter.)
23. fixed: the borderline |tr| = 2 (double root ±1) named; |tr| < 2 called linearly stable (elliptic); "centre of an
    island" marked Inference, with Data note 4.3 saying it is the map form of KAM and not checked for any fixed point here.
24. fixed: marked Inference, plus "Not checked here: that on a fixed floor the ratio Ω₁/Ω₂ changes from torus to torus";
    the same line is in the header's Open.
25. fixed: "Inference: chaos therefore need not wait …", with a note that KAM does not by itself say how wide layers are.
26. fixed: Rafat's unit read from the paper, §IV eq. (21): energy in units of (1/12)m₂gL. Text now gives the fractions
    (first chaos at 0.24 of the outer plate's turn-over energy, global chaos at about two thirds of the inner plate's,
    and for point masses first chaos at 0.42, §V.C), with the raw numbers in their unit.
27. fixed: "the upper rod swings half as far as the lower".
28. fixed: "about" deleted.
29. fixed: key-result box moved after §3.6 and Checks (before Problems, the §0.3 order), with the added line on regularity
    and thin layers below 9.8 J, marked Inference.
30. fixed (lead editor).
31. fixed: "a stack of surfaces, one for each energy, that never cut each other".
32. fixed: "each connected, bounded piece of a set where both are fixed (and where the two are independent)".
33. fixed: §1.9 states ṗᵢ = ∂ℒ/∂θᵢ at fixed speeds outside the ★ (as a display), the identity is a ★ paragraph ending
    "(End of ★.)"; §1.7's ★ proof also ends visibly.
34. fixed (lead editor).
35. fixed: "enough to lift the lower rod over the top (9.8 J), or the upper rod with the lower one hanging from it
    (29.4 J), but not both rods up at once (39.2 J)".
36. fixed: tags moved to ch. 1 Data note 1; answer to problem 2 (Δp₁ = 0, Δp₂ = −Ĵd, θ̇₁ = CĴd/(AB − C²) ≠ 0, checked in
    SymPy) and to problem 4 (both equations change sign on both sides; through (π, 0) the motion is its own reversal: pose
    (π − a, b) a time s before, (π + a, −b) a time s after, same momenta).
37. rejected: the {N:key} anchors are the agreed cross-reference form; parts.md:22–25 says the assembly step turns them into
    numbers, and the brief requires them kept intact.
38. rejected: the fenced headers are writers' notes that are not shown to readers (brief; parts.md:452 on assembly); they
    were kept and updated, not stripped.
39. fixed: C heading now "What is not sourced"; the script names and `../derivation-check.md` moved from the prose to
    C's Data notes 2 and 3.
40. fixed: ch. 0 window row gives kg·m²/s on both bounds and says 35.56 is 16/9 of 20, the screen's shape; ch. 2 §2.2 says
    the window is 16/9 as wide as it is tall.

## Other readers, items in chapter 0

- P2 1: fixed. The abstract no longer says "part": "none of them is chaotic by the glow", "64 % are"; Data note 0.1 says
  the 64 % is the share chaotic by the glow, not parted.
- P2 2: fixed (the sentence has a subject: "Its dark pupil holds the strikes …; … none of them is chaotic by the glow").
- P2 3 ("fold" with two meanings): fixed in chapter 0 only, open for the story. The word table now has a row "spin,
  fold; folded, fold through" saying exactly which use is which (as notation.md §7 already does). The real fix, one word
  for the motion (bend), belongs to chapters 8 and 9 (see the note below).
- P3 1 (broken abstract sentence): fixed (same as P2 2).
- P3 2/"streaks hold strikes whose elbow just fails to fold through": fixed. Abstract: "Two bright streaks mark the
  strikes that carry just enough energy to fold the elbow through; strikes close to that border, on either side, linger
  with the elbow almost folded, and there gravity decides what they do" (ch. 9 §9.5, §9.7, §9.8).
- P3 (chaotic by the glow needs v > 0.5 and v defined): fixed. The abstract defines "chaotic by the glow" (glow value v,
  0 to 1, above one half); the word table says v > 0.5 on the 6.67 s glow map, mean gap d̄ > 0.032 (ch. 5 §5.4), and
  "not the same test as parted"; v is in the symbol table.
- P4 28 (broken abstract sentence): fixed (lead editor, and the sentence rewritten again for P2 1).
- P4 27 (missing symbols in the 00 table): fixed. Rows added: U, Θ, **F**_pin, **g**_n, c_n, Γ_Ė, Γ_L̇, E_R; a small
  apparatus table ν, t_c, r_w, ω_w; the word "alignment strobe". The Δt row now names both steps (integration, ch. 5;
  controller 1.108 ms, ch. 14). The L_reach/Γ rows already cite (14.3).

## Counts

reader-P1: 14 fixed by the lead editor (1–6, 8, 15, 17–20, 30, 34), 23 fixed here, 3 rejected (13, 37, 38), item 12
partly rejected (place right) and fixed (name). Other readers: 5 fixed, 1 fixed in ch. 0 and open for chapters 8–9 (P2 3).
Open: none in my files beyond the header "Open" lines (ch. 4: iso-energetic twist not checked; ch. 0: "fold" rename).

## Check scripts

`python3 part1_checks.py` (from chapters/, 12 Dec after all edits): last line "0 failures". No check encoded a wrong value;
no script was changed. part1_checks.out.txt was not rewritten (not in my file list); the rerun matches it.

## For the lead editor (files not mine)

1. 08-spin-and-fold.md:48 ("changes the bend: a **fold**") and the Y "fold coordinate" / "fold energy" of ch. 8–9 (also
   notation.md §2 row X, Y and §7 "spin, fold"): name the motion "bend" (bend coordinate Y, bend energy Y², "spin and
   bend") and keep "fold" for Δ = π and "fold through"; then drop the "fold" caveat in 00's word table and header.
2. 14-catch.md:171 uses Δt for the controller step (1.108 ms) while notation.md has Δt = integration step; 00's table now
   names both, but a subscript (Δt_c) in ch. 14 would restore one symbol, one meaning. Also P4 item 13: w_τ's unit in
   14-catch.md:211–215 and the 00 table row w_τ should become s·(N·m)⁻² if ch. 14 adopts that fix.
3. notation.md §2/§7 should gain what 00 now shows: rows g_n, c_n (ch. 14), word rows "alignment strobe" and
   "folded"; and part1_checks.out.txt can be regenerated (0 failures).
