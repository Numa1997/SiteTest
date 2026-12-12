# Fig. 13 readability audit (11 December 2026)

Step one of four in making the Fig. 13 page one readable story at bachelor physics level: the reader's audit. Read-only:
nothing on the page changed.

- [`audit.md`](audit.md): global problems first, then every section (1 to 55, the unnumbered "Play the hour back") and the
  subpages, each problem coded (undefined term, skipped step, unjustified claim, unexplained figure, order, jargon, length,
  error).
- [`outline.md`](outline.md): the proposed story in 22 chapters plus appendices, what happens to each existing section, what
  is missing, and a draft notation table.
- [`sample-machine.md`](sample-machine.md): chapter 1, "The machine and the strike", rewritten in the target style as a sample.
- [`state.md`](state.md): this chat's working state.

## The short version

1. **Symbols change meaning** from section to section: μ has four meanings, λ four, α four, φ four, τ four, J three, P three;
   one angle has three names (ψ, α, φ). This is the biggest obstacle for a student (audit 1.1).
2. **Seven contradictions or errors** a reader will trip over (audit 1.2): the colour scale is described backwards in
   section 40; the step size in section 41 contradicts section 54; the abstract says 958 s, Part V says 3900 s; section 19
   cites section 27 for what is in section 28; "the eye" is two different sets with 42.13 % and 16.93 % parted; three
   conventions for the tip's coordinates; section 46 calls a nearest-neighbour test "box-counting".
3. **The foundation is missing from the text** (audit 1.3): T, V, the Lagrangian and Hamilton's equations are stated in
   section 2 but derived nowhere in the article (the Lagrangian first appears in Part IV); phase space, Poincaré sections and
   the Lyapunov exponent are used but never introduced. The film "The eye, derived step by step" already has the derivation.
4. **The same result is told up to five times** (fold-through condition four times, the model five times, the butterfly
   six) while other steps are skipped (audit 1.4).
5. **Run names, file paths, JSON keys and the history of the computing sit in the prose** of Part V (audit 1.6); interface
   text sits inside the physics in Part I and IV (audit 1.7); the ★ is never explained (audit 1.8).
6. Two physics points for the derivation-check thread (audit 1.10): the area argument for det J = 1 in section 22 holds in
   (θ₂, L), not in (θ₂, p₁) (still right at fixed points); the fixed set of the time reversal in section 44 is four planes,
   not one.

The outline fixes the order from first principles: machine → strike and sheet → small swings → phase space → twins and
the Lyapunov exponent → the eye → its lean → spin and fold → gravity off and the 60° lines → other rods → what the tip
draws → closed orbits → the butterfly → catching it → the parting-time map → the strikes among all motions → why calm stays
calm → the four trunks → the fractal border → the hour-long watch → limits; apparatus in two appendices.

## Shared ground for the rewrite (12 December 2026)

- [`notation.md`](notation.md): one symbol for each quantity and one meaning for each symbol, with units, first chapter
  and what it replaces; the shared vocabulary ("the eye", window map, disc map, nearest-neighbour test, …).
- [`parts.md`](parts.md): the story cut into six parts for parallel writers, with file names, fixes, sources, anchors to
  cite across parts, and the style sheet.
