# Seam repair: report (12 December 2026)

Step 1 of 4: the chapters 0–21, the appendices A–C, `notation.md` and `parts.md` now agree with each other. This was text and algebra work only:
nothing was computed or rendered, and nothing outside `notes/fig13/readability/` changed. All six SymPy scripts still run with
0 failures. Their output is identical to the stored `.out.txt` files. The scripts check no renamed symbol, so none needed changing.

Each statement is labelled Fact (with a file or source), Inference or Opinion.

## 1. The faults of the brief, and what changed

| # | Fault | Change |
|---|---|---|
| 1 | E_B on the old energy zero | Fact: `notation.md` E_B row and §3, `parts.md` 13:strike, ch. 0 table and appendix A now give **E_B = K = 410.38 J** with V = 0 hanging. §3 also says that page Parts II–IV, `pendulum.js` and `hunt.py` count from −19.6 J, so their energies are higher by 19.6 J in the story (390.78 → 410.38, 60 → 79.6, 689.0 → 708.6). In ch. 13 the Open note is closed and the 13a–d checks are unchanged. |
| 2 | χ_w called a half-width | Fact: `notation.md` and the ch. 0 table say "full width (60° and 120° layers summed, 4.375° at 600 J)", as ch. 18 and 19 use it. |
| 3 | f(d₀) tied to the twins' gap | The `notation.md` rows are now υ (aim error, a shift of the strike in grid steps, not d₀; it replaces the k of (86)), f(υ) and γ (f ∝ υ^γ, D = 2 − γ). `parts.md` and the ch. 0 table changed the same way. d₀ keeps only its meaning as the twins' starting gap (ch. 5). |
| 4 | Mirror vs reversal | The sheets now follow the drafts: **mirror** = the left-right flip (1.19), (θ, p) → (−θ, −p), seen on the sheet as a half turn; **reversal** = R (1.20), four fixed planes; **mirror line** = θ₂ = 0 or π on a leaf (the mirror lines of the reversal). `parts.md` 1:mirror is called "mirror (left-right)". In ch. 16 the reversal is no longer called a mirror: §16.5 is "Time reversal ★", §16.6 "The reversal on the leaf ★", and its images are called "reflected". |
| 5 | Colliding spare Greek letters | Fact: each letter now has one meaning in the whole story. The table is in §2 below and is recorded in `notation.md` ("Chapter-local letters"). `notation.md` §6 now says that the free pool is used up except for the Latin o. |
| 6 | Sec. 21's α mapped to χ | Fact: `notation.md` χ row: the flower-hunt chart's axis is the sheet angle atan2(p₂, p₁), written out with no letter, as ch. 11 does. |
| 7 | Strobe sign | `notation.md` strobe row: the stored leaf and book of ch. 16 are the branch θ̇₁ < 0. They are the θ̇₁ > 0 leaf turned half a turn by the mirror. The ch. 16 data notes write "θ̇₁ < 0 (the code's `w1 < 0`)" instead of "ω₁ < 0", because ω₁ is a mode frequency. |
| 8 | α₀, α₁ "fitted"; Γ_I with two units | α₀ and α₁ are the coefficients of the torque law, computed again at every step; only α_Ψ is fitted. Changed in the `notation.md` row, the family rule and §6. Γ_I is split into **Γ_{I,E}** (energy memory, a pure number, 2.5 × 10⁻⁴) and **Γ_{I,A}** (swing memory, 0.005 kg⁻¹m⁻²s⁻¹), in `notation.md`, (14.3), the gain sentence of ch. 14 and Data note 14.3. Fact (ch. 14 Data note): the code uses one 0.005 with a factor 0.05. |
| 9 | 42.13 % "of 4 361 866" | Fact: `derivation-check.md` now says 42.13 % of the window map's 8 294 400 strikes. 4 361 866 is the number still together at 95.8 s. |
| 10 | Window 35.6 vs 35.56 | Fact: the data files use 20 × 16/9 = 35.56 (`kaggle_fractal_deep.py` l.33, `kaggle_ratio_study.py` l.41, `families_ground.py` l.4). `hunt.py` l.130 filters with 35.6. `notation.md` §4 and §7, `parts.md`, ch. 2 (Data note 2 cites all four lines), ch. 5 and B now say 35.56. |
| 11 | Ch. 7 re-derives {2:sides}; anchors | (7.2) now quotes {2:sides}. The tag (7.2) is kept because later equations cite it. Anchor audit (Fact, script over every `% anchor` and `{N:key}`): 84 anchors are defined and no citation is undefined; the only double definitions are 3:modes ((3.3), (3.4)) and B:figures, both on purpose. A:checks is defined as a text line in §A.6, not as a `% anchor` comment, so the assembly step must handle that one by hand. 134 bare citations such as "(9:separatrix)" or "15:scale", mostly in ch. 18–21 and B, are now wrapped as `{N:key}`. The tilt in ch. 17 now cites {7:G} (with C → C cos Δ) instead of deriving it again. |
| 12 | Lall, not Boyd; Shiriaev | Fact: `parts.md` (three places, with slide numbers) and C row 4 now give **S. Lall, EE363** (slides 3, 14, 19, 20, 26–27). New C row 20a: Shiriaev, Freidovich, Gusev, ACC 2009, St. Louis, p. 3039, folk.ntnu.no/skoge/prost/proceedings/acc09/data/papers/0312.pdf (the abstract was read). The ch. 14 Lall note says the sheets are corrected. |
| 13 | Film 14 caption | Cancelled by the coordinator (21:03 UTC). No caption was added and no Film 14 text changed. The places are listed in §4. |

## 2. Renamed symbols

| Old | New | Chapters | Why |
|---|---|---|---|
| bold υ (mode shapes) | bold Υ, 𝚼₁, 𝚼₂ | 3 (35 times) | υ is the aim error of ch. 19 |
| **f**(**z**) (velocity field), Df | ż(**z**), Dż | 4 | f is f(υ) of ch. 19 |
| x, f, k₁…k₄, h, C h⁵, N = t/h | **z**, ż, ż⁽¹⁾…ż⁽⁴⁾, Δt, "proportional to Δt⁵", t/Δt | A | x is a coordinate, C is the tie, h is height, N is a count; Δt is notation.md's step |
| s, s′ (distance below pin/elbow) | r | 7 | notation.md's r |
| W (change matrix) | P | 8 | W is the Gramian of ch. 14 |
| k_f; x, x₀; a | ω_f; δΔ, δΔ₀; Δ̇²_top | 9 | k is the lobe count; x is a coordinate |
| Υ (closure gap) | Θ | 12 | Υ is ch. 3's shape ratio |
| Γ_I | Γ_{I,E}, Γ_{I,A} | 14 | two units in one letter |
| ς; F; G (scale words) | pos; crowd; even | 15 | ς is ch. 3's mode coordinate; F is a force, G = ½M₀⁻¹ |
| ϑ, **π**; s = −t; τ, u, v, w; x; U = R𝒫 | θ_R, p_R; t′; t_r, t_h, t″; **z**; R𝒫 written out | 16 | ϑ is ch. 17's turn per beat, π is the number, τ is the torque, s is the Jacobi arc length, U is diag(U₁, U₂) |
| ι± ; O; υ; ℓ, d (nn test) | M±; Rot(β); t̃, T̃, E_k; units of the set, d_nn | 17 | ι is ch. 3's mode inertia; O is the reference point; υ is the aim error; ℓ is an angular momentum, d a gap |
| ℓ, 𝒜 (ch. 19 line remark) | words | 19 | same |

New and kept letters (F_pin, Γ_Ė, Γ_L̇, E_R, Σ, E_k) are recorded in the same `notation.md` table.

## 3. Found beyond the list

- Local clashes, all fixed (§2): ch. 16 (ϑ, π, τ, s, u, v, w, x, U), ch. 17 (O, ι, υ, ℓ, d), ch. 9 (x, a, k_f), ch. 7 (s), ch. 19 (ℓ, 𝒜), ch. A (x, h, C, N, k, f), ch. 4 (f), ch. 8 (W).
- Ch. 15: its G clashed with G = ½M₀⁻¹ and its F with the force. L* is now explained as CIELAB lightness, 16.5 to 91.7 on a scale of 0 to 100.
- Ch. 16 data notes used ω₁ for θ̇₁ and "1000 units of √(l/g)" for 1000 t₀. Both fixed. "2h = 1/1200 s" now reads "1/1200 s".
- Ch. 17 §17.4: the Maupertuis derivation is rewritten with a free path parameter t̃, E_k = E − V and T̃ = ½θ′ᵀMθ′. Choosing T̃ = E_k makes t̃ the time. The positivity argument now also states that the sum is > 0.
- Appendix C cited Åström–Furuta 2000, but ch. 14 read the 1996 version. Row 3 now names both (ast_fur96.pdf, §3).
- Ch. 0's header named ch. 4's 𝐟; it now names ż. Ch. 13's Open note on E_B is closed, and its F_pin note no longer offers Σ.
- Opinion: §4 of `notation.md` already asked for ΔE ∝ t Δt⁴ in place of c t h⁴. Appendix A now writes it that way and explains the page's form in parentheses.

## 4. Film 14 colour-scale places, left as they are (for the verdict of "Check Film 14's colour scale")

Where the colour scale is named (Fact: grep for "earlier scale", "watch_scale", "Film 14"):
- `chapters/15-parting-time-map.md` l.15–16 (header Open (2): "Film 14 is painted on the earlier colour scale, opposite …")
- `chapters/15-parting-time-map.md` l.173–175 ("That was an earlier scale, used for the pictures and …")
- `chapters/15-parting-time-map.md` l.178–190 (the Film 14 box; l.189–190 "dark red earliest, pale gold latest, the reverse of …")
- `chapters/15-parting-time-map.md` l.254–258 (Data note 15.5, `watch_scale.py` l.1–2)
- `chapters/16-wall-and-mirror.md` l.369 (the ring script's colours "come from `watch_scale.py`, the earlier scale")
- `chapters/P5-state.md` l.13 (the writer's state note)

Where Film 14 is named but its colours are not: `04-phase-space.md` l.138 and l.303; `16-wall-and-mirror.md` l.38; `B-equation-to-screen.md` l.247 (row 21, cites {15:scale}).

The v4 eye film (Fig. 54.3): no chapter calls it unjudged (Fact: grep for "unjudged" and "judged" finds nothing in `chapters/`). Nothing changed.

## 5. Still open, for the cold reader

None of these has a source in the repository, so they keep their Inference or Open label. No value was invented.
1. Pin force 0.9 / 4.3 kN (ch. 13): no script computes it.
2. Share tables: Table 6.1 (ch. 6) and the streak-share table of sec. 6 (ch. 9) name no counting script or data file.
3. "12, 14, 16 lobes" (page sec. 23, ch. 13) against the motor list of 12/18/24/32 turns: unresolved.
4. The scale v2 script is not in git (ch. 15 Data note 15.4). Only the JSON in R2 is.
5. The window map ran at 1/1200 s, but the kernel comment says "measurements use h" (appendix A table).
6. The turn angles of page sec. 48 are only arccos(tr/2) of the traces, taken at 1, 20 and 40 s, not on successive turns (ch. 17).
7. Film 14's colour direction is pending the verdict of the separate thread (§4).
8. The 2swap video is cited from the page and has not been watched (ch. 0, C).
9. Appendix C is not yet merged with the source lists of Parts 2–6.
10. Ch. 17 does not state which branch its strobe at 40 J uses.
11. The width of the chaotic layer as g → 0 (ch. 9, 18) is Inference only; no source computes it.
12. Page station texts: "192 shapes" is stale; "Below 9.8 J … nothing for a hair to decide" overstates (B / ch. 6).
13. Local Latin abbreviations and one-off sub- and superscripts were checked chapter by chapter but not exhaustively; the cold reader should flag any left.
14. Ch. 3 uses U = diag(U₁, U₂), while ch. 16 used U for R𝒫 before this repair. Now only ch. 3 uses it, and it is recorded.
