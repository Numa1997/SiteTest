# P5 cold read: chapters 00, 15, 16, 17, A

I read only the five chapter files. My scratch checks are `p5check.py` and `p5check2.py` in this folder.
Severity: BLOCKER = wrong physics or maths, or the reader cannot go on. MAJOR = the reader stumbles badly. MINOR = everything else.
Categories: 1 symbol or word, 2 derivation, 3 claim or source, 4 numbers, 5 lost reader, 6 Fact/Inference/Open.

## Findings

### BLOCKER

1. **15-parting-time-map.md:102-106**, cat. 4, BLOCKER. "99.77 % of the first map's black had parted" by 95.8 s cannot be true of the whole black region. A strike black at 95.8 s was also black at 31.9 s. By §15.3, 58.9 % of the window is black at 95.8 s. If 99.77 % of the 31.9 s black had parted, the 31.9 s map would need 0.589/0.0023 = 256 times the window in black (`p5check.py`, last lines). The number must refer to something narrower, probably the black pixels of the stripes in A1's zoom.
   *Fix:* "… and 99.77 % of the black pixels **inside the striped region** (A1's zoom) had parted." Say which region it is, and put its size in Data note 15.2.

2. **17-calm-motions.md:282**, together with **15-parting-time-map.md:93-95** and **17:331**, cat. 2/4, BLOCKER. Chapter 17 says the part of the twins' gap along the path is "one twin a little ahead of the other, which does not grow". Chapter 15 cites chapter 17 for the opposite claim: twins of a calm strike drift apart in proportion to time, seventeenfold in 958 s. The twin starts on a neighbouring torus, whose rhythms are slightly different, so the along-path lag grows in proportion to time. That is the source of the linear drift. Only ξ, the part across the path, stays bounded. The numbers clash too. Linear growth of 17 times in 958 s gives 2.0 times after 60 s, but 17:331 says "the calm gap never exceeds 1.03 times its start" in the minute. That 1.03 is ξ alone, not the twins' gap d.
   *Fix (17:282):* "… a part *along* it (one twin a little ahead of the other: the twin sits on a neighbouring doughnut whose rhythms differ slightly, so this lag grows in proportion to time) and a part *across* it."
   *Fix (17:331):* "the calm gap ξ across the path never exceeds 1.03 times its start (the lag along the path grows slowly, in proportion to time; chapter 15)."
   Chapter 15:93 should then cite this sentence.

3. **16-wall-and-mirror.md:33, 122-124**, cat. 2, BLOCKER. "The wall is exactly the sheet of strikes … stood on its edge" and "the strikes fill the plane θ₂ = 0 of the book" are false as stated. The renaming (p₁, p₂) → (p₂, E) is two-to-one: one wall point has the two roots of 16:141. A leaf, and the stored wall (Data note 16.1, branch θ̇₁ < 0), holds only one root. So the wall shows half the sheet, the side p₁ < 1.5 p₂ (by (16.6), θ̇₁ < 0 there). The other half reaches the same wall only through the point mirror (1.19), as (−p₂, E). The sheet is in effect folded along the line θ̇₁ = 0, and that fold is the bowl.
   *Fix (16:33):* "the wall is the sheet of strikes stood on its edge **and folded**: each wall point (p₂, E) holds two strikes, one on each side of the line θ̇₁ = 0; a leaf of one branch shows one side, and the other side is its point-mirror image (1.19)."
   *Fix (16:123):* "… fill the part of the plane θ₂ = 0 above the bowl, once on each branch."

### MAJOR

4. **17-calm-motions.md:258-259**, cat. 2, MAJOR. "The momenta whose step has ruler length 1 per unit time obey pᵀM⁻¹p/(2(E−V)) = 1" is wrong in words. On a real path the ruler speed is ds/dt = 2T (17:206), not 1. A step of ruler length 1 per unit time needs θ̇ᵀMθ̇ = 1/(2(E−V)), which is a differently sized ellipse. The equation shown is right, but it is the unit circle of the ruler's measure *for momenta*, the inverse metric M⁻¹/(2(E−V)).
   *Fix:* "Measure the momenta with the ruler's own measure for momenta, the inverse of (17.8), M⁻¹/(2(E − V)). Every momentum the pendulum can have at the pose then has length exactly 1: pᵀM⁻¹p/(2(E − V)) = 2T/2T = 1, the breathing ellipse (17.2) again."

5. **15-parting-time-map.md:128-131, 153**, cat. 2/4, MAJOR. The range of the scale is never given, and `even` is never written out. The text says both curves "rise from 0 to 1 as ln t runs over the range". Yet pos(2000 s) = 0.06 while (15.5) holds up to 2000 s, so at least one curve is below 1 at 2000 s. From the bar shares of Data note 15.4 (sum to 2000 s = 93.97 %, so pos(0.3 s) = 1): if `even` spans 0.3 s to 2000 s, then `crowd` reaches only about 0.914 at 2000 s. That contradicts "crowd was measured … up to 2000 s" if crowd is the share of partings so far. The reader cannot rebuild the bar.
   *Fix:* "The scale runs from t_lo = 0.3 s to t_hi = … s; even(ln t) = (ln t − ln t_lo)/(ln t_hi − ln t_lo); crowd(ln t) is the share of the disc map's partings up to t, divided by …". Fill in the values from the R2 scale file. Change 15:198 (pos ∈ (0, 1]) to match.

6. **15-parting-time-map.md:138**, cat. 1, MAJOR. "'F frozen from the stored eye to 2000 s' (the approved notes call crowd F and even G)" does three things wrong. It uses "the eye" as a data set, which 15:50 just ruled out. It brings back F and G, which the header says clash (F is force, G = ½M₀⁻¹). It talks about "approved notes" and a "project decision", which the reader never sees.
   *Fix:* "(The formula (15.5), with crowd frozen from the stored disc map up to 2000 s, is the project's fixed definition of 8 December 2026. The description of crowd and even is Inference from that formula and from the bar shares measured on it, Data note 15.4: …)"

7. **15-parting-time-map.md:93-95**, cat. 3/5, MAJOR. "Chapter 17 shows that the twins of a calm strike drift apart in proportion to time": chapter 17 does not show this (see item 2). "'parting slowly', not 'parting late'" also reads as two names for the same thing.
   *Fix:* "Twins on a calm island drift apart only in proportion to time, because the twin sits on a neighbouring doughnut whose rhythm differs slightly (chapter 17, §17.5). Seventeenfold in 958 s on one calm strike (Fact, page sec. 41) means about 16 hours to reach 0.1 if the growth stays linear (Inference, arithmetic: 958 s × 999/16). Black on a calm island means 'will part, but only after hours', not 'chaotic but slow'."

8. **16-wall-and-mirror.md:268-273**, cat. 3/6, MAJOR. R is a *reversing* symmetry. The forward motion from Rz is the mirror image of the *backward* motion from z. So "a strobe point and its reflection have twins that part, or do not, together" holds for membership of an island or the sea (an invariant set), not for a finite 319 s verdict. The 0.19 % disagreement then has two causes: forward against backward behaviour over a finite watch, and the twin offset. The text gives only the twin. The paragraph on the mirror (1.19) at 16:275-279 is correct, because (1.19) is a true symmetry.
   *Fix (16:272):* "The rest has two causes (Inference): the verdict at Rz is about the *backward* motion from z, which over a finite watch need not match the forward one near an island's edge; and the twin of a state sits 10⁻⁴ rad further round in θ₁, while the reflection of that twin is not the twin of the reflection."

9. **17-calm-motions.md:136-141**, cat. 5/4, MAJOR. The calm strike is a strike: θ₂ = 0 at a flash, with θ̇₁ = −9.35 rad/s (my computation from (16.6)), so it is on the stored branch θ̇₁ < 0. Yet "its dots … within 4.5° of straight up: the loop sits on … θ₂ = π". A reader fresh from chapter 16 (calm islands on the line θ₂ = 0) will think this is a contradiction. It is not. On the branch θ̇₁ > 0 (chapter 4's strobe), the flashes come half an upper-rod swing later, when the lower rod is up. The text never says which branch is meant.
   *Fix:* add "(This is chapter 4's strobe, θ̇₁ > 0. The strike itself is a flash of the other branch, θ̇₁ < 0, at θ₂ = 0, on the wall of chapter 16. Half an upper-rod swing later the lower rod is up, so on this branch the same island sits on θ₂ = π.)"

10. **17-calm-motions.md:289-292 and Key result 17:369-372**, cat. 3/6, MAJOR. "It is calm because the ground under it repeats in step with its own turning" is circular and claims too much. Along any (nearly) periodic path the curvature repeats with the path's period. The test that matters is |tr Φ_ξ| < 2. Even that is linear stability of one path. It does not prove that the island survives (that is KAM, 17:171). The statement is unmarked.
   *Fix (Key result):* "It is calm, to linear order, because the monodromy of the swing over one beat has trace 0.40, inside (−2, 2), so every beat turns the gap by ϑ ≈ 78° and the pushes never add up (Inference: a linear test on one path; that the whole island survives is KAM's statement, §17.3)."

11. **A-computing.md:113-118**, cat. 2/4, MAJOR. "A share like 42.13 % could move by of order 0.07 % … below the precision printed" is wrong. 0.07 percentage points is seven times the 0.01-point precision of "42.13 %". Also, the test changed t* on a 31.9 s watch in one stripe. On a 958 s watch, late partings are far more sensitive to the step.
   *Fix:* "A share changes only if a parting time crosses the watch's end. 0.07 % of strikes moved by more than 0.01 s, so the shares are safe to about ±0.07 points, which is coarser than the two decimals printed (Inference: one stripe, 31.9 s watch; not tested at 958 s). Print the 958 s share as 42.1 %, or rerun at 1/2400 s."

12. **A-computing.md:219** (Key result), cat. 3, MAJOR. "Every stored map was recomputed on a second machine and by a second integrator" claims too much. §A.6 says each run was compared with the processor "on its own random sample", and the independent integrator redid 400 strikes per data set.
   *Fix:* "Every stored map was spot-checked on a second machine (a random sample per run) and by a second integrator (400 strikes per map: 1 200 of 1 200 agree)."

13. **A-computing.md:190-191**, cat. 1, MAJOR. Three symbols get a second meaning, against chapter 0's "one symbol has one meaning". Δt (integration step) is used for the frame interval. τ (motor torque, ch. 14) is used for the trail memory. D (dimension, ch. 17 and 19) is used for the exposure.
   *Fix:* "Every frame the plate fades by e^{−t_frame/τ_trail}; the trail memory τ_trail … The exposure 𝓔 is turned into colour through ln(1 + 𝓔/𝓔₀)." Use any letters that are free in notation.md.

14. **A-computing.md, §A.3 table (lines 74-90), §A.4 (110, 115, 122, 127), §A.5 (141), §A.8**, cat. 5, MAJOR. The running text of the appendix is full of file paths, line numbers, variable names and run names. The brief says these belong only in the Data notes. The table's "Read from" column and every "(Fact: `chaos_map.py` lines 25–26 …)" should move to Data note A.1/A.2.
   *Fix:* in the table keep the columns What / Where / Step / Watch, plus a column "Data note" holding A.1 row n. In the prose, write "(Fact: Data note A.2)".

15. **Editorial remarks about "the page" in the running prose**, cat. 5, MAJOR, because there are many and the reader has never seen "the page": 15:172-174, 16:67-69, 16:205-206, 16:220-222, 17:118-119, 17:126 ("the page's (77)"), 17:152-153, 17:328-329, A:62-63, A:95-99. Each one argues with a text the reader cannot see, and "the page" and "this story" get mixed up.
   *Fix:* move each one to the chapter's Data note as "Correction to page sec. N: …". Keep in the prose only what the reader needs, for example 16:221 → "Note that −π and π are the same angle, so the fixed set is four planes, not one."

### MINOR

16. **16-wall-and-mirror.md:257, 353, 357**, cat. 1. "by 16.5" and "(16.5)" mean *section* 16.5. Equation (16.5) is θ̇₁ = ±√…. A reader who looks up the equation lands on the wrong thing. *Fix:* write "§16.5" everywhere a section is meant.

17. **16-wall-and-mirror.md:139**, cat. 1. "(16.5) at θ₂ = 0 … gives the two strikes": the root formula (16:84) has no number, and (16.5) is the formula for θ̇₁. *Fix:* number the root formula (16.4a) and cite that.

18. **00-reading-guide.md:123 and 16:56**, cat. 1. R, (θ, p, t) → (−θ, p, −t), is called "time reversal". A physics graduate knows time reversal as p → −p. R is that reversal composed with the mirror (1.19). §16.5 explains it, but only after the name is used. *Fix (00:123):* "time reversal with mirror ('mirror reversal'): run the film backwards and reflect it, (θ, p, t) → (−θ, p, −t); plain p → −p reversal is R followed by the mirror (1.19)."

19. **17-calm-motions.md:288**, cat. 2. "The spring per second squared is κ·(2T)², because ds = 2T dt" leaves out a term. With ṡ = 2T, d²ξ/ds² = (ξ̈ − (s̈/ṡ) ξ̇)/ṡ², so the equation in t is ξ̈ − (s̈/ṡ)ξ̇ + κṡ²ξ = 0. *Fix:* "… is κ·(2T)² (leaving aside a small friction-like term from the changing speed 2T)". The SymPy line: `sp.diff(xi(s(t)),t,2)` gives `xi''(s)*s'(t)**2 + xi'(s)*s''(t)`, solve for xi''(s).

20. **17-calm-motions.md:332-333 against 17:284**, cat. 4. For the wild strike, the Jacobi gap growing 1 100-fold in 8 s is a rate of ln 1098/8 = 0.875 /s. The twins part at 1.32 /s, a ratio of 0.66. The chapter has just said that the two rates agree with median ratio 0.997. *Fix:* say why this strike is off (a transient in the first 8 s?) or give the strike's long-run Jacobi rate.

21. **17-calm-motions.md:155**, cat. 1. "twins drifting apart no faster than 0.1 per second" reads as a speed. It is an exponential rate (Data note: Lyapunov rate below 0.1 /s). *Fix:* "whose twins' gap grows by less than a factor e every 10 s (rate below 0.1 /s)".

22. **17-calm-motions.md:171-174**, cat. 5. KAM's "small push" needs an unperturbed motion, and the chapter never names it. *Fix:* "the orderly motion without gravity, g = 0, where L is kept as well as E (chapter 11); the push is gravity, of relative size ε = 2(U₁ + U₂)/E = 0.98 at 40 J (chapter 9), not small."

23. **17-calm-motions.md:233-234**, cat. 2. "because √T̃ is proportional to d/dt̃" is vague. *Fix:* "because 𝓛_J is of first degree in θ′: doubling the speed along the path halves dt̃ and doubles 𝓛_J. The Euler–Lagrange equations then hold in any parameter, so we may fix the parameter after varying." My SymPy check confirms (17.11) once T̃ = E_k (`p5check2.py`).

24. **16-wall-and-mirror.md:166-170**, cat. 4/2. "the wall's rows lie up to 0.04 J from 91.06 J" does not obviously fit Data note 16.1 (0.2 J per row, every second ring) or 16.3 ("three rings nearest 91.06 J"). With equal spacing, three nearest rows cannot all lie within 0.04 J. "Both larger than the twin's offset of 10⁻⁴ rad" also compares joules with radians. *Fix:* give the three rows' energies in Data note 16.3, and rewrite: "the leaf's middle columns lie 0.0008 rad from θ₂ = 0, eight times the twin's offset; the wall's rows lie up to 0.04 J off, which moves p₁ by about …".

25. **16-wall-and-mirror.md:296-299**, cat. 3. "So the islands around them are of the first kind" does not follow from "symmetric periodic motions come in families". Non-symmetric stable orbits exist too, in pairs (Devaney, as cited at 16:398). It is marked Inference, but the "So" makes it sound like a deduction. Lamb and Roberts is cited for content although only its abstract was read (16:403). *Fix:* "Most islands are then expected to be of the first kind (Inference; the data below test it)". Cite only Devaney in the text.

26. **16-wall-and-mirror.md:305-306**, cat. 3. "cut through their middle, the widest place" holds for convex islands symmetric about the line, not in general. *Fix:* "cut along their axis of symmetry".

27. **A-computing.md:99-100, 214-216**, cat. 4. "Every parting-time map of chapters 15 to 18 at 1/1200 s" contradicts the table: A1 (§15.4) ran at 1/2400 s. *Fix:* "every parting-time map after A1 (window map, leaf, rings, chapters 15 to 18)".

28. **A-computing.md:125 against Data note A.2 (A:239)**, cat. 4. The text has "a run at an eighth of the step" (1/2400 ÷ 8 = 1/19 200 s), but the Data note has "comparison with 1/9600 s", which is a quarter. *Fix:* use one value.

29. **A-computing.md:125-126**, cat. 1/4. The energy was "held to about 2×10⁻¹²", and the energy error at 2000 s was 3.8×10⁻¹¹. Neither has a unit (joules or relative), and the two look inconsistent. *Fix:* "relative energy error about 2×10⁻¹² per … ; 3.8×10⁻¹¹ after 2000 s".

30. **A-computing.md:131**, cat. 4. The corner strike (−32, 18) has K = 3469.7 J by (1.18), not 3450 J (`p5check.py`). The relative error 0.14/3470 = 4.0×10⁻⁵ is unchanged. *Fix:* "0.14 J of 3470 J".

31. **A-computing.md:139**, cat. 1. "random strikes of the eye at 100 units (31.9 s)": "units" is undefined (it is 100 t₀), and "the eye" is used as a data set (see 15:50). *Fix:* "2 000 random strikes of the window, watched 100 t₀ = 31.9 s".

32. **A-computing.md:31**, cat. 4. "Hamilton's equations (1.15)", but 16:91 and 16:194 call (1.14) Hamilton's equations and 16:208 calls (1.15) "the equations of motion". *Fix:* "Hamilton's equations (1.14)", or make chapter 16 match.

33. **A-computing.md:107**, cat. 3. "At the step of the video that inspired the page (2swap, 0.05/30 s)": the evidence is our own code comment, not 2swap's video or swaptube's source. *Fix:* "(0.05/30 s, the step our first map took from 2swap's description; not checked against swaptube)", or check it in swaptube's repository.

34. **A-computing.md:156**, cat. 5. "The published machine on the sweeps' grid" is jargon. *Fix:* "On the grid of the ratio sweeps (1 036 800 strikes), the graphics-card kernel and the processor agreed on 1 036 799 …".

35. **A-computing.md:259-261 and 17:434-435**, cat. 3. Hairer–Lubich–Wanner §IV.4 ("abstract read … not opened") and Arnold §45 ("not opened") are cited for content. The project rule is to read primary sources. Hill's equation and KAM rest on Wikipedia. *Fix:* open them, or drop the citation and mark the statements as standard (Inference).

36. **15-parting-time-map.md:117-118**, cat. 4. "Everything before 100 s … would get the same colour" overstates. On a bar even in t from 0 to 3900 s, 0–100 s takes 2.6 % of the bar. *Fix:* "would be squeezed into the first 2.6 % of the bar".

37. **15-parting-time-map.md:190, 192-194**, cat. 3/6. "144 of 144 checks pass" is unexplained, and an *Open* sits inside the reader's caption block. *Fix:* "(every on-screen number checked against the stored arrays, 144 checks)", and move the Open to Data note 15.5.

38. **15-parting-time-map.md:47; 16:62, 16:68, 16:146, 16:320; 17:41, 17:118, 17:138, 17:156, 17:348; 00:86**, cat. 5. Code and file names appear in the running prose: `notation.md`, "the formula of the code", P5-check.py, "the code classes them". *Fix:* turn each into a chapter or section cross-reference, or move it to the Data note.

39. **All five header blocks** (00:1-12, 15:1-17, 16:1-17, 17:1-22, A:1-15), cat. 5/6. They are full of writers' metadata: audit numbers, "seam repair", old notation, Open items. If they ship to readers they are noise. Open items still live: 15 Open (1) (the scale script is missing) and (2) (film 14's colours); 16 Open (2) (θ₂ = π mirror line not counted); A Open (the window map ran at 2h). Each Open is also flagged in the prose, which is good. *Fix:* strip the headers at assembly.

40. **00-reading-guide.md:20-22**, cat. 5. The abstract sentence does not parse: "In its dark pupil, strikes below 9.8 J, too weak to throw the lower rod over the top, no twins part on this short map." *Fix:* "In its dark pupil lie the strikes below 9.8 J, too weak to throw the lower rod over the top; on this short map none of their twins part."

41. **00-reading-guide.md:22**, cat. 5. "where a rod can flip while gravity still decides which way" does not say which rod, or what 29.4 J is. *Fix:* "Between 29.4 J (enough to raise the upper rod to the top, 2U₁) and 39.2 J (enough for both rods, 2U₁ + 2U₂), …".

42. **00-reading-guide.md:145-146**, cat. 1. d(t) adds radians and kg·m²/s "in the page's fixed units", and the units are not given here. d₀ is listed in "rad" while d is "mixed". *Fix:* give d₀'s unit as "units of d (here a pure angle shift)", or state the units in one line.

43. **00-reading-guide.md:37-39, 243-244**, cat. 3. The 2swap video and the time stamps 7:08–7:20 are cited, but the video "was not watched". *Fix:* watch 7:08–7:20 and confirm, or write "(as cited by the page, sec. 14; not checked)".

44. **00-reading-guide.md:151**, cat. 4. The list of t_w omits the 31.9 s (A1, ratio sweeps) and 319 s (leaf) watches used in chapters 15, 16 and A. *Fix:* "(6.67 s, 31.9 s, 95.8 s, 319 s, 958 s, 3900 s; t₀ multiples 100, 300, 1000, 3000)".

## Checked and correct

- t₀ = √(1/9.8) = 0.31944 s; 95.8, 319.4, 958 and 31.9 s are 300, 1000, 3000 and 100 t₀.
- M₀ = [[4/3, 1/2], [1/2, 1/3]], det 7/36; M₀⁻¹ = [[12/7, −18/7], [−18/7, 48/7]]; K = 6/7 p₁² − 18/7 p₁p₂ + 24/7 p₂² (SymPy).
- G eigenvalues 3.961 and 0.3246; tilt 22.5°; η = 138.59°; I_s = 8/3, I_f = 2/3, I_b = 7/96; χ_s = 60°.
- 𝒯ᵀ𝒯 = G exactly with X = (√3/4)(p₁+p₂), Y = (√(3/7)/4)(11p₂ − 5p₁). Rot₀ = √2 𝒯 M₀^{1/2} = [[0.8724, 0.4888], [−0.4888, 0.8724]], −29.26°.
- K_min = 3/2 p₂² (16.7); K − K_min = (3/14)(2p₁ − 3p₂)² = 6/7 (p₁ − 3/2 p₂)².
- (16.2), (16.4) discriminant (SymPy residual 0), (16.5), (16.6), both forms of the root at θ₂ = 0 (equal).
- Worked example 16.9: p₁ = 14.845 and −2.845; θ̇₁ = −15.2 rad/s.
- Leaf edges: |p₂| ≤ 7.79 at θ₂ = 0 and 7.36 at θ₂ = π (91.06 J). det M range 0.194 to 0.444.
- Reversal: H(−θ, p) = H(θ, p) (SymPy). The checks of (16.8) and (16.10) are correct, as are the period-2t_h argument, R𝒫R = 𝒫⁻¹, (R𝒫)² = 1, and Problem 5.
- Chapter 15 arithmetic: 4 885 402; 523 536; 85 432; 3 271; 15.7 %; ratio about 209; 3 494 431; Problem 1 (834 417); (15.6) values 0.03 and 0.02; Problem 2 (2×10⁶ s ≈ 23 d); 4.31 decades; 3840×2160.
- Colour-stop CIELAB lightness recomputed from the hex codes: 16.50, 20.45, 44.07, 63.82, 72.61, 91.70. These match Data note 15.4.
- Chapter 17: tan 2β = cos Δ and the ±22.5° extremes; area 2π(E−V)√det M (SymPy); M± formula; (17.6), (17.7), (17.9); units of (17.2), (17.3) and (17.8).
- (17.11): with T̃ = E_k, ∂𝓛_J/∂θ′ = Mθ′ and ∂𝓛_J/∂θ = ∂𝓛/∂θ (SymPy residuals vanish, since the quadratic form is positive).
- The Wronskian gives det Φ_ξ = 1; ϑ = 78.41°, 77.67°, 78.50° from the traces; calm strike K = 40.00 J, χ = 80.86°; U₁(1 − cos 10⁻⁴) = 7.3×10⁻⁸ J; the harmonics 8.149, 10.86, 13.58 Hz are 3, 4 and 5 × 2.716; the nearest-neighbour slope rule and Problem 4.
- Appendix A: the RK4 formula and Problem 3; the steps 1/4500, 1/9000, 1/2400, 1/1200 s; controller 1.108 and 0.277 ms; 16 000 steps at 6.67 s; Problem 2 (1 149 600 and 9 360 000); 390.7777 + 19.6 = 410.38 J; float32 resolution at 20 kg·m²/s is 1.9×10⁻⁶ (Problem 4); 900 points per second.

## Verdict

A bachelor reader can get through chapters 15–17 and A. The algebra is sound and checked step by step, and all the long derivations (leaf, reversal, Jacobi variation, Hill) hold up.
What stops a careful reader is the evidence and the wording around the algebra: numbers that cannot all be true, the editors' remarks about "the page", and file names in the prose.
The worst single problem is chapters 15 and 17 contradicting each other on how calm twins separate (items 2 and 7). Close behind are the impossible "99.77 % of the black parted" (item 1) and "the wall is exactly the sheet" (item 3).
