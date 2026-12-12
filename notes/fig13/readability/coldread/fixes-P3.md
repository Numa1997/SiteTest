# Fixes for reader-P3 (chapters 09, 10, 11), 12 December 2026

Files edited: `chapters/09-gravity-off.md`, `chapters/10-other-rods.md`, `chapters/11-tip-drawings.md`. Every equation
tag, `% anchor` line and {N:key} reference kept; no renumbering. New displays are unnumbered.

1. **skipped**: chapter 0 abstract, another editor's item.
2. **open (not my file)**: the reader is right. The chapter-0 abstract still says "Two streaks hold strikes whose elbow just fails to fold through";
   §9.5 and §9.8 say the streaks are the border, with strikes on both sides lingering. The fix is proposed below.
3. **fixed** (09–11 part): the page's equation numbers (8), (32), (49), (84), "page Figure 8.1" and "Gravity slider" moved
   to the new Data note 6 of ch. 9. "On the page's axes" is now "on the sheet's axes" (ch. 10). §10.10 is retitled "What the
   units do to a map in fixed units". In ch. 11, "On the page" is retitled "Measured: the lobe turn against the direction",
   "this page" is now "this story", "the page repeats" is now "the computer repeats", and the page's (47) moved to Data
   note 2. Page citations now appear only as handles, "page sec. n".
4. **fixed** (ch. 9): the table now names the glow map (921 600 strikes, 6.67 s) and defines "chaotic by the glow" as
   v > 0.5 in (5.3). It says the angle is measured on the sheet, atan2(p₂, p₁), from the nearer line (9.10), modulo 180°.
   A note says χ angles differ because 𝒯 does not keep angles. Column headers renamed. Data note 3 now gives the
   recount's rule: v from alpha^(1/0.8), angle modulo π, 80.91 % above 196 J.
5. **fixed / partly rejected**:
   - Fixed in ch. 9: the ratio r = p₁/p₂ and c = cos Δ are written out, and the blow profile f(t) became a written-out fraction (f is ch. 19's f(υ)).
   - Fixed in ch. 10: the matrix entries a, b, c became G₁₁, G₁₂, G₂₂ (off-diagonal ½(G₂₂ − G₁₁) sin 2β + G₁₂ cos 2β, re-derived in SymPy); R(β) became Rot(β); m(β) became I_β with direction **n**_β; r became "the tie ratio 2C/(A + B)", with no letter.
   - Fixed in ch. 10: the tilde for pure numbers became a small ring. The reason is that t̃ is ch. 17's path parameter; recorded in the header.
   - **Rejected**: δ as a prefix (δΔ, δE). notation.md rule 3 allows δ before a symbol for a small difference.
6. **rejected (not my file)**: the chapter-0 symbol row already reads "the reversal: time reversal followed by the mirror,
   (θ, p, t) → (−θ, p, −t)". That is (θ, −p, −t) composed with (θ, p) → (−θ, −p), which is correct.
7. **fixed**: ★ removed from §9.7 (whose result (9.15) is used in the Key result and §11.4), from §9.8 and from §10.8 (λ_max is in the Key result).
8. **open (not my file)**: the issue is in chapter 0. The fix is proposed below.
9. **fixed**: §9.2 now says E = T + V stays fixed and gravity moves at most 2(U₁ + U₂) between T and V. §9.8 says
   gravity moves up to εE between T and V. With gravity on, δE is defined as T − L²/2I_f (it equals E − L²/2I_f on the table).
   §9.1, §9.8, Problem 4 and §10.7 now say "hold as height energy" in place of "give or take".
10. **fixed**: "ε between 1 and 4, from 39.2 J down to 9.8 J".
11. **fixed**: §9.3 now says almost every motion lies on a torus. The separatrices lie on the seams between families of tori and are regular too.
12. **fixed**: §9.5 now reads "the wedge between the two lines (from 1.53° to 56.19°, 54.7° wide, and the opposite wedge)".
13. **fixed**: "pure spin" is defined in §9.1 (Y = 0, p_Δ = 0, turns the straight pendulum as one stick) and recalled in §9.6.
14. **fixed**: the text now names it "the ratio of gravity's swing rate to the hilltop rate, (|L|/I_f)/ω_f = √(7/12) = 0.764" (SymPy 0.76376).
15. **fixed**: the sentence is marked *Inference*, softened to "can disagree", and notes that no parting time is measured. Added as Open (c) in the ch. 9 header.
16. **fixed**: the text now reads "beyond 0.1 rad none is, on this 6.67 s map", and adds that the map shows only that the twins stayed together for 6.67 s.
17. **fixed**: the text states that the table's strikes fill 80.91 % of the window and that the remaining 19.09 % lie below 196 J (recount output).
18. **fixed**: Problem 3 now says that p₂ is not chapter 8's p_Δ. The momentum of Δ depends on which angle is held fixed, θ₁ or φ; at
    the hanging pose p_Δ = (11p₂ − 5p₁)/16.
19. **fixed**: §9.9 now says that with C = 0 the fold border collapses onto the spin axis, every strike except a pure spin
    folds through, and with a flat valley no streak stands out. §10.5 now uses the same words.
20. **fixed**: the following moved to the Data notes:
    - check-note path: ch. 9 Data note 2;
    - "tags 9.8": ch. 9 note 1;
    - dopePRELIM.pdf: Sources;
    - fig13_note.html: ch. 9 note 3;
    - check tags 10.13, 10.14b, 10.17r: ch. 10 note 1;
    - Kaggle run and paths: ch. 10 note 3;
    - check tags 11.4g, 11.5: ch. 11 note 1;
    - hunt.py and flower-hunt.html lines: ch. 11 note 2.
21. **rejected**: anchor keys such as {7:backward} are the cross-reference mechanism the brief requires to stay intact. Rendering them as
    "(7.12)" or "§8.3" is the build's job; the issue is flagged to the lead below.
22. **no change**: the lead editor already checked this (arXiv:1312.7099 is the preprint of Phys. Lett. A 372, 808 (2008)).
23. **fixed**: §10.5 now says the shear C/B grows as λ → 0. It adds that the streaks depend on the tie beside A + B (the tie ratio), which
    vanishes for a very short, very long or very light lower rod, so there the streaks close onto the spin axis as for C = 0.
    The text makes no claim about the lean in that limit. SymPy confirms C²/(AB) = 9μ/(4(1+3μ)) and 2C/(A+B) = 3μλ/(1+3μ+μλ²).
24. **fixed** from the code (`tools/fig13/kaggle_sweep.py`, sweep canti48, and the run card):
    - units: m₁ = 1 kg, l₁ = 1 m, g = 9.8;
    - watch: 31.9 s = 100 t₀;
    - parting: gap ≥ 0.1 in rad and kg·m²/s, twin offset 10⁻⁴;
    - strikes laid on the (X, Y) axes, not the sheet;
    - window: |Y| ≤ 2√(2(U₁+U₂)), |X| ≤ 16/9 of that, so its Y edge sits at 4 × the top energy.

    The momentum unit is read from the code, not from stored run metadata; this is listed as Open (c) in the ch. 10 header.
25. **fixed**: §11.3 now reads "Δ ≡ 0 (mod 2π)", and §11.4 reads "from one alignment to the next".
26. **fixed**: "turning rosette" is now defined by contrast. Its lobes visit k directions in turn, as every q ≠ 0 rosette on the table
    does, and the word separates it from the butterfly, whose lobe direction swings with gravity on.
27. **fixed**: the text now says rings stay outside 2l cos(Δ_max/2): near 2 m close to pure spin, 0.65 m at 55° (Example 11.1).
28. **fixed, with one open point**: a kind × count table was recomputed from the 100 cell centres with (9.9) (arithmetic only):
    - 60 cells fold through; they include the butterfly column and 4 tangles;
    - 38 are rings; they include the 2 tangles at (±17.78, ±2);
    - 2 are rings in the pupil, (±3.56, ±2) at 6.26 J.

    The text now says the with-gravity 60/32/6 is the page's count. **Open**: which six of the 38 fold with gravity is not recorded
    anywhere I found, and settling it would need integration.
29. **fixed**: the cell (17.78, 2) is at sheet angle 6.42°, 0.085 rad (4.9°) from the 1.53° line. In χ it is at −52.0°, 8.0° from −60°, with K = 193.2 J and ε = 0.20.
30. **fixed**: the example is headed "on the table (g = 0)". A bullet adds that at 40 J (ε = 0.98) the table predicts nothing, while from 160 J
    (ε = 0.25) it is a fair first guide.
31. **fixed**: now cited as "(Fact: (13.1), {13:strike}; chapter 13)".
32. **fixed**: I read Bocci & Mingari Scarpello §3, eqs. (3.1)–(3.7), via WebFetch on arxiv.org (free rung). The paper treats point masses, keeps the
    momentum of the upper angle, and gives time and the upper angle as quadratures in the cosine of the relative angle. I
    corrected the first author's initial (A., not C.), added the full title and DOI, and added a short paragraph after (11.6). Landau and
    Lifshitz is now cited only "through Fowler".
33. **fixed**: an unnumbered display was added for δE < 0: t_back = (2/ω_f) acosh(ω_f δΔ₀/|Δ̇_top|) ≈ (1/ω_f) ln(4ω_f²δΔ₀²/|Δ̇_top|²)
    for in and out together. SymPy checked the derivative; the log form agrees to 6 × 10⁻⁸ at |Δ̇_top|/(ω_f δΔ₀) = 5 × 10⁻⁴.

Counts: fixed 27 (3, 4, 5 except the δ point, 7, 9–20, 23–33). Rejected or no change: 3 (6, 21, 22). Not my file (open for the
lead) or skipped: 3 (1 skipped, 2, 8). Partly open inside fixed items: 28 (which six cells).

Check scripts (run from `chapters/`): `check_09-11.py` reports 0 failures. `part1_checks.py` and `check_part2.py` also exit 0. I did not
edit `check_09-11.py` (it is not in my file list).

For the lead editor:
- `00-reading-guide.md`:
  - abstract, line 22, item 2: write "Two streaks hold the strikes that carry just enough energy to fold the elbow through; on both sides of that border the elbow lingers at the fold, and the hard strikes there are the chaotic ones."
  - word table, row "chaotic (by the glow)": add "v > 0.5 on the 6.67 s glow map, (5.3)".
  - line 86: replace "notation.md §7" with "the notation sheet".
  - 2swap sentence: add "(the video itself was not watched)".
- `check_09-11.py`: add tags for the new algebra (the acosh return time; ½(G₂₂ − G₁₁) sin 2β + G₁₂ cos 2β; the tie ratio 2C/(A+B) = 3μλ/(1+3μ+μλ²)). Its variable r in 10.14 is now the "tie ratio" in the text.
- `notation.md`:
  - register the chapter-10 locals n_β, I_β, G₁₁/G₁₂/G₂₂ and the small ring for pure numbers in §10.3;
  - note that t̃ (ch. 17) was why the ring replaced the tilde.

  Anchor keys {N:key} must be rendered by the build (item 21).
