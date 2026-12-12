# Cold read of the Fig. 13 story: report (12 December 2026)

Step 2 of 4. Chapters 0–21 and appendices A, B, C were read by six blind readers (one per part, chapter files only), then
fixed by six editors (one per part) and by the lead. Notes only: nothing outside `notes/fig13/readability/` changed; the
live page is untouched. No simulation, Kaggle or rendering. All six SymPy check scripts end with 0 failures.

Files: reader reports `reader-P1..P6.md`; fix logs `fixes-P1..P6.md` (one line per finding: fixed / rejected / open);
`recount_shares.py` + `.out.txt` (Table 6.1, the chapter 9 streak table and the chapter 6 pupil counts recounted from the
stored glow map, exact); `state.md`.

## Counts

| Part | Chapters | Reader: blockers / major / minor | Fixed | Rejected | Open after the lead |
|---|---|---|---|---|---|
| P1 | 0–4, C | 2 / 6 / 32 | 37 (14 by the lead) | 3 | 0 |
| P2 | 5–8 | 0 / 6 / 38 | 35 + 4 in ch. 0 by the lead | 3 | 1 (5.8 miss) |
| P3 | 9–11 | 0 / 11 / 22 | 27 + ch. 0 items by the lead | 3 | 1 (ring cells) |
| P4 | 12–14 | 1 / 10 / 21 | 28 + ch. 0 items by the lead | 1 | 1 (Floquet split) |
| P5 | 15–17, A | 3 / 12 / 29 | 37 + 5 in ch. 0 by the lead | 1 | 1 (energy-error units) |
| P6 | 18–21, B | 1 / 8 / 31 | 35 + 5 in ch. 0/notation by the lead | 0 | 0 |

## What broke, per chapter, and how it was fixed (short; details in the fix logs)

- **0 Reading guide.** Broken abstract sentences (pupil, 29.4 J unexplained, streak = "just fails to fold"), "chaotic"
  without its threshold, "the page" undefined, R's order, missing symbols. Fixed: abstract rewritten with 2U₁ and
  2U₁ + 2U₂ named, v > 0.5 defined; "the page" defined as a handle only; R = usual time reversal followed by the mirror
  (they commute); rows added (U, Θ, F_pin, g_n, c_n, Γ, E_R, P, apparatus letters); t_w lists every watch; d₀'s unit;
  w_τ in s·(N·m)⁻²; alignment strobe = Δ passing a multiple of 2π with Δ̇ > 0; fold vocabulary (below).
- **1–4.** Problems without answers (ch. 2, 4) answered; ch. 4 problem 2 rewritten (non-symmetric matrix caveat); strike
  reversal stated with time reversal; ★ marks reduced to true proofs; ChaosBook chapter titles corrected (ch. 5 "Cycle
  stability", ch. 8 "Hamiltonian dynamics"); Rafat et al. thresholds given in their units; Tong references checked.
- **5 Twins.** Oseledec remark and a bound for the "largest rate" proof; new worked example (−6, 2). The lead added why
  calm twins do not drift steadily: an angle-only offset at a point of the reversal's fixed set starts on the same torus
  to first order (actions are even in θ there).
- **6–8.** Iris = 9.8–39.2 J only; pupil 0 chaotic of 8 810 (now printed by `recount_shares.py`); 94 % of chaotic strikes
  above 196 J within 0.05 rad of the streak lines; Heyl correctly "rods released from rest"; ch. 7 both energy terms
  pictured, new worked example; ch. 8 "diag S"/"Rot" replaced by N_sh with the rotation proof written out.
- **9–11.** Energy wording (gravity moves energy between kinetic and height); table says glow map and v > 0.5; new acosh
  crossing time below a streak (SymPy); ch. 10 letter clashes removed (Rot, G₁₁…, n_β, I_β, small ring); §10.5 claim
  corrected; ch. 11 cell counts recomputed (the six tangles are not the six gravity-only fold-through cells).
- **12–14.** Blocker "gravity cannot stop a rod": §13.3 rewritten from the stored lap (lower rod 44.7–74.6 rad/s, never
  reverses; upper rod slow swing ±135° plus a jerk to ±156.7°, 48 stops a lap). Gravity-off speeds −25.3 and +33.4 rad/s
  re-derived by the lead (numpy, E = 410.38 J, L = 15.768). Pin force traced and recomputed (907 N mean, 4303 N max);
  lobes = turns, no conflict with the motor list; w_τ unit; release start 10⁻⁴ (not 0.005).
- **15–17, A.** Film 14 on the approved scale (yellow earliest, dark red latest, black never parted, log time), no
  old-scale remark. 99.77 % = black of A1's zoom 4 only. Formula (15.5) corrected to the stored rule
  pos = 0.06 + 0.94(1 − 0.7 crowd − 0.3 even), even = ln(t/0.3 s)/ln(2000/0.3) (also in `tools/fig13/eye_live/picture.py`
  l.74). The window map's frame is |p₁| ≤ 14.4, |p₂| ≤ 8.1 kg·m²/s (`kaggle_fractal_deep.py` l.50), not the whole window;
  notation.md fixed too. Calm-twin clash between 15 and 17 resolved (lag along the path vs gap across it). Strobe branch
  θ̇₁ > 0. A: precision ±0.07 points (42.1 %); corner strike 3470 J by (1.18); paths into Data notes; new Table A.1 row
  for the trunk windows.
- **18–21, B.** 4.3 % parted vs 2.43 % chaotic at 600 J: 0.8 points measured (slow-drift strikes), 1.1 points Open with
  two named candidates. Problem 19.3 answer corrected (f ≈ 4rυ/L²); stripe control text error fixed; check 20.extra
  corrected (3 900–4 400 points per extra hour); letters q → m_f, c → ε_c, c → ḋ.
- **Fold.** Kept as notation.md §7 and chapters 8–20 use it: bend = the angle Δ, fold = a motion that changes it,
  folded = Δ = π, fold through = Δ passes π. Chapter 0 and chapter 8 state it once.

## What could not be settled, and how the text now says it

- Scale v2's making script is not in git (Open, ch. 15 Data note 15.4); the formula is read from the stored JSON.
- Twins at (−6, 2): the slope predicts 8.34 s, they part at 5.99 s; the fit's intercept was never stored (Open, ch. 5).
- Floquet multipliers split by 0.0017: cause not settled without a rerun at two tolerances (Open, ch. 12).
- Ch. 18: 1.1 of the 1.9-point gap between parted and chaotic at 600 J (Open, two candidates named).
- Whether a calm twin ever reaches 0.1 (Open, ch. 15/17). Window map's late partings (41.10 → 42.13 %) only at 1/1200 s.
- Which six of the 38 ring cells fold through with gravity (Open, ch. 11). Energy errors in two records have no units (A).
- The g → 0 layer width stays an Inference (ch. 9). The 2swap scene at 7:08–7:20 was located, not watched.
- 1500-lap run's start and whether it was held: not recorded (ch. 14). LaSalle's principle: no read source yet.

## Verdict (Opinion)

A bachelor of physics can now get from chapter 0 to chapter 21 without being stopped by a broken sentence, an undefined
symbol or a wrong derivation that we found. The hardest stretch is still chapters 12–14 (Floquet blocks, the controller),
and Part V asks the reader to hold many runs in mind; the Data notes carry that load, not the prose. The story is honest
about what is measured and what is open. It is not yet light reading.

## For the live-page thread (step 3)

- Film 14: swap to the v2 film (R2 data/fig13/fractal-time/runs/film-combined-v2/…), new poster; page sec. 40 colour
  sentence must describe scale v2. The v4 eye film (Fig. 54.3) is approved; remove any "unjudged" flag.
- The window map covers |p₁| ≤ 14.4, |p₂| ≤ 8.1 kg·m²/s; check every page caption that says otherwise.
- 99.77 % belongs to A1's zoom 4 only. Corner strike 3470 J, not 3450 J. Energies of Parts II–IV are +19.6 J (E_B = 410.38 J).
- `tools/fig13/catch_note_body.html` l.59–70: "upper rod swings to ±156.7° like a slow pendulum", "0.0017 is the numerical
  splitting", "twenty times more" must follow §13.3 and §12.6. `pendulum.js` l.59–60 labels the 18- and 24-turn
  butterflies "neutral"; chapter 13 does not claim that. Station texts: appendix B states them as they are.
- The chapters cite figures and films by their page numbers as handles; the anchors {N:key} become numbers at assembly.
