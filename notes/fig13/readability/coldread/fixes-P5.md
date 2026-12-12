# P5 cold read: fixes (12 December 2026)

Files edited: `chapters/15-parting-time-map.md`, `16-wall-and-mirror.md`, `17-calm-motions.md`, `A-computing.md`, and the check
script `chapters/P5-check.py` (new checks only, none weakened). No equation tag, `% anchor` or `{N:key}` reference was removed or
renumbered. New tag: (16.3a) for the root formula.

Score: **37 fixed, 1 rejected, 6 open.** Items 40–44 are open only because they sit in chapter 00, which is not mine; they are
passed on below.

## Blockers

1. **fixed.** I traced the 99.77 % to run v3 (`notes/fig13/fractal-time/deep/state.md` lines 59–66; RUNS.md rows ft1 and v3). It
   is of the black pixels of **A1's zoom 4**, a square 1/64 kg m²/s wide at (5.4047, 2.0275) kg m²/s, recomputed at 3840 × 2160
   and watched 95.83 s. That square was 14.8 % black at 31.94 s and 0.010 % black at 95.83 s. Of A1's black pixels, 99.77 % had
   all four new strikes parted. §15.4 now says exactly this. It also adds the whole-window contrast from run v4: 61.19 % black →
   58.90 %. Data note 15.2 holds both runs.
2. **fixed, but the reader's proposed physics is wrong.** The clash is real. The resolution goes the other way from the
   reader's. A strike starts on a fixed plane of R, so a twin that differs only in an angle starts on the **same** doughnut to
   first order. This is not a neighbouring doughnut. The along-path lag therefore does not grow in proportion to time.
   Derivation: `notes/fig13/fractal-time/deep/indicator.md` §5. Tests in §6.1: the gap stays within 4.29 × its start over
   319 s, with no growth in time, for offsets 10⁻⁶ to 3×10⁻² rad, while momentum offsets grow linearly.
   - §17.5 now splits the gap into a lag along the path and ξ across it. It derives the same-doughnut fact from §16.5 by
     counting the directions R reverses.
   - It quotes the stored calm numbers: twin gap ≤ e^1.54 = 4.7 in the minute and 1.47 at its end. ξ ≤ 1.03 for the start
     (1, 0). The worst start stretches e^2.27 ≈ 9.7 over 1–59 s.
   - 17:331's 1.03 is now labelled as ξ for that start. Chapter 15 §15.3 now cites §17.5.
3. **fixed.** The wall is the sheet stood on edge **and folded**. Each (p₂, E) holds the two roots of (16.3a), one per branch.
   The other half reaches a one-branch wall through the mirror (1.19) at (−p₂, E). The fold line is the bowl. The text is
   changed in §16.1, §16.4 and the Key result. A new check confirms the opposite θ̇₁ of the two roots and the landing point of
   the mirror image.

## Major

4. **fixed.** The ruler's unit statement now applies to momenta with the inverse measure M⁻¹/(2(E − V)). A check is added.
5. **fixed.** I read the R2 scale file itself (WebFetch, free rung). Formula (15.5) in the chapter was **wrong**: the stored
   rule is pos = 0.06 + 0.94(1 − 0.7 crowd − 0.3 even).
   - even = ln(t/0.3 s)/ln(2000 s/0.3 s), clamped to [0, 1].
   - crowd = share of the **wide 2000 s view's** 315 947 parted strikes with t* ≤ t. That view is the stored window map plus
     run eyetime1, out to 600 J. It is not the disc map.
   - 64 knots, linear in ln t; stops at 0, 0.2, …, 1.
   The new text, the range check in §15.7 (pos ∈ [0.06, 1]) and Data note 15.4 state all this. New checks: pos(0.3) = 1,
   pos(2000) = 0.06 = tail, and the bar shares sum to 0.94.
6. **fixed.** F, G, "approved notes" and "the eye" are gone from the prose. The rule is now stated, with its sources in Data
   note 15.4.
7. **fixed.** See item 2 for the physics. "Hours" is gone. The open question is stated: whether a calm twin ever reaches 0.1
   has not been measured.
8. **fixed.** §16.6 now says that R relates the future of Rz to the past of z. It gives two causes for the 0.19 %. The mirror
   paragraph is unchanged.
9. **fixed.** Added the calm strike's θ̇₁ = −9.35 rad/s (branch θ̇₁ < 0, on the wall). It sits on θ₂ = π on this branch because
   the upper rod rocks once per lower-rod turn. That explanation is marked Inference: the other branch's flashes are not stored.
10. **fixed.** The Key result calls the trace test linear and on one path, and points to KAM in §17.3.
11. **fixed.** A share moves only if t* crosses t, so the shares hold to ±0.07 points. That is coarser than the two decimals:
    read 42.1 %. The test line parts at 22–84 s, so it says nothing about late partings. Open: a rerun at 1/2400 s.
12. **fixed.** The Key result now names what was actually checked: a random sample per run, and 400 strikes per data set.
13. **fixed.** Renamed to Δt_frame, t_trail and Ξ, Ξ₀, the letters notation.md already gives for them.
14. **fixed.** The table's "Read from" column became "Record → A.1 (n)", with all 15 file/line rows in Data note A.1. Paths in
    the prose moved to A.2–A.5a.
15. **fixed** for my files. The page remarks moved to new notes: 16.2a, 17.7, A.2a, and the 15.5 caption remark. In the prose,
    16:221 now reads "−π and π are the same angle". Chapter 00 is not mine.
16. **fixed.** Section references are written §16.5 and §16.6 (also in §17). Bare section numbers in ch 17 (17.2, 17.5) are
    marked §.
17. **fixed.** The root formula is numbered **(16.3a)**, not (16.4a): it stands between (16.3) and (16.4). The wall's p₁ formula
    now cites (16.3a) with (16.4).
18. **fixed in ch 16.** R is introduced as "time reversal with the mirror", and plain p → −p is R followed by (1.19). Chapter 00
    line 123 still needs the same change (lead).
19. **fixed.** κ(2T)² is now given "leaving aside a small friction-like term". The chain rule is checked in P5-check.py.
20. **fixed.** The 1 100-fold in 8 s is the start of the run, a rate of 0.88 /s. The long-run stretch over 1–59 s is e^78.70, a
    rate of 1.36 /s against the twins' 1.32 /s, ratio 1.03. Stored key `swing_ln_stretch_1_59s`.
21. **fixed.** Now reads: a rate below 0.1 /s, less than a factor e every 10 s.
22. **fixed.** The unperturbed motion is named as g = 0, with L kept {9:Lkept}, and ε = 0.98 {9:epsilon}.
23. **fixed.** Now explains that 𝓛_J is of first degree in θ′, so the parameter can be fixed after varying.
24. **fixed.** The rings are 91.0, 91.1 and 91.2 J (`wall-relation.json`), so the nearest is 0.04 J off. I gave the shift in
    the gap's units: dp₁ = dE/θ̇₁ ≈ 0.04/17.7 = 0.0023, which is 20 × the twin offset. The leaf's offset is 0.0008 rad, 8 × the
    twin offset. A check is added.
25. **fixed.** "So … first kind" is now an expectation, tested by the data. The non-symmetric pairs are named (Devaney).
    Lamb–Roberts is dropped from the text.
26. **fixed.** Now reads "along the islands' own axis of symmetry", also in the Key result.
27. **fixed.** "Every parting-time map after A1 (window map, leaf, rings)" in §A.3 and the Key result.
28. **fixed.** The check run was at 1/9600 s. That is a quarter of the run's step (1/2400 s), the "H/8" of phys.py. Checked.
29. **open.** The records (`phys.py`, `eye-live/state.md`) give 2×10⁻¹² and 3.8×10⁻¹¹ without units. The text now says this,
    and says that either way the errors are far below the 0.4 % they replace.
30. **fixed.** By (1.18) the corner strike is 3469.7 J, so the text says 3470 J. The page's 3450 is noted in A.2a. Checked.
31. **fixed.** Now reads "window map's frame, watched 100 t₀ = 31.9 s".
32. **fixed.** Hamilton's equations are (1.14) (ch 1 l. 203).
33. **fixed.** The step 0.05/30 s is now described as taken over from 2swap's description, citing our code comment. It is not
    checked against swaptube (Data note A.2).
34. **fixed.** "the whole grid of the ratio sweeps, 1 036 800 strikes, graphics-card kernel and processor".
35. **fixed (sources reduced).** Arnold is no longer cited for content; Casetti, which was read, is cited instead. HLW §IV.4 is
    "located, not opened, not used". Hill and KAM are marked as standard results from a secondary source, and the monodromy
    algebra is derived in the text. Primary sources were still not opened. This is listed under Open in the ch 17 header.
36. **fixed.** Now reads "squeezed into the first 2.6 % of the bar".
37. **fixed.** Now reads "144 checks, all passed". The Open moved to Data note 15.5.
38. **fixed** in 15, 16 and 17: notation.md, "formula of the code", P5-check.py and "the code classes them" are gone from the
    prose. Chapter 00 line 86 is not mine.
39. **rejected.** The brief says the fenced headers are writers' notes that readers never see, and they are to stay. I updated
    their Open lines and added the "Cold read" lines.
40. **open (ch 00, not mine).**
41. **open (ch 00, not mine).**
42. **open (ch 00, not mine).**
43. **open (ch 00, not mine).**
44. **open (ch 00, not mine).**

**Extra fix, not in the report.** Chapter 15 said the window map covers |p₁| ≤ 35.56, |p₂| ≤ 20. The code gives
centre (0, 0) and width 28.8 kg m²/s at 3840 × 2160 (`kaggle_fractal_deep.py` l. 36, 50, 92, 96, 104), and
`wall-relation.json` key `eye` gives p₁ ±14.4, p₂ ±8.1. So the frame is **|p₁| ≤ 14.4, |p₂| ≤ 8.1**. Fixed in §15.2 and
Data note 15.1.

## Check script

`python3 P5-check.py` → 68 PASS, 0 FAIL, "ALL PASS" (output in `P5-check.out.txt`). Fifteen checks were added for items 2,
3, 4, 5, 9, 19, 20, 24, 28, 30 and 36. No existing check encoded a wrong value: the old (15.5) was never checked.

## For the lead editor

1. `05-twins.md` lines 68–70 (and 4:twist as used there) say "the twin starts on a neighbouring torus". For this story's twin
   (an angle offset at the strike, a fixed plane of R) that is wrong to first order: it starts on the same torus, and the gap
   wobbles (indicator.md §5–6; ch 17 §17.5). Proposed: "the twin, offset only in angle at a mirror point, starts on the same
   torus to first order, so (5.2) with δJ = 0 gives no steady drift; a momentum offset would drift as (5.2)."
2. `notation.md` l. 290 and parts.md say the window map is over "the window" (±35.56 × ±20). The frame is ±14.4 × ±8.1
   kg m²/s (see the extra fix). Check chapters 06 and 20 for the same slip. Also: crowd of {15:scale} was counted on the
   2000 s wide view, not the disc map. Chapter 20 and appendix B must not say otherwise.
3. Chapter 00: line 123 should name R "time reversal with the mirror" (item 18); line 86 has a file name in the prose
   (item 38). Items 40–44 are as the reader proposes, except 43: write "(as cited by the page, sec. 14; not checked)".
