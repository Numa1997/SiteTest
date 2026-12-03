# Fig. 13 ratio study: state of this chat

Branch `fig13-ratio-study` (from `main` at 99a81af, 2 December 2026). Reread this file first after a compaction.

## Aim
The handoff (2 December 2026) asks for: (1) the derivation of the generalised double pendulum (μ = m₂/m₁, λ = l₂/l₁),
checked in Wolfram Language; (2) chaos maps over μ, λ, watch time τ, twin offset, and the redundant SI set m, l, g, run on
Kaggle with a generalised `kaggle_ratio_study.py`; (3) a divergence-time map t* (first time the twin gap reaches a threshold),
with a box count and a fat-fractal fit μ(ε) = Aε^β + μ(0); (4) a page section with two slider sets; (5) the lecture note.

The user's first request in this chat (2 December 2026): a working MP4 that shows the fractals, now.

## Done
- `notes/fig13/ratio-study/film/fractal-dive.html`: explainer film, 121.0 s, 12 scenes, 1080 × 1920. A continuous dive
  from the whole sheet (6.67 s watch) through the eye (26.67 s) and the six nested Kaggle zooms (26.67 s, factor 8 each)
  to 291,271 × magnification, and back out. It computes nothing about the pendulum; it shows the stored pictures
  `public/images/fig13/chaos-sheet-fine.webp`, `chaos-eye-fine.webp`, `chaos-zoom0..5.webp`.
  42 checks pass: nesting of all seven windows, magnification 291,271, factor 8, every picture drawn (opaque),
  chaotic share read back from the pixels (R > 122 ⇔ v > 0.5 on the ramp of `render_fractal.py`) within 1.5 points of the
  stored share (5.6/5.5, 37.1/37, 46.8/47, 50.3/51, 47.4/48, 47.8/49, 46.1/47, 45.1/46 %), the view inside the picture
  under it at every frame, reading time of each scene.
- `notes/fig13/ratio-study/film/make_stage.sh STAGE`: copies film, pictures and fonts into a folder to serve and render.
- The MP4 is rendered in the scratchpad, not in the repository (size).

## Left
- Nothing for prompt B here: the ratio study (derivation, Wolfram check, mu/lambda maps, sliders, note section) belongs to the
  parent session (its state file: state-prompt-b.md). This session now works on prompt A, the divergence-time fractal, on the
  branch fig13-fractal-time (state: notes/fig13/fractal-time/state.md there). The Kaggle run of kaggle_ratio_study.py started
  2 December 2026, 23:09 Berlin, computes t* for equal rods; prompt A uses its parting-time arrays.

## Rules (from CLAUDE.md, AGENTS.md and the handoff)
- Do not touch `tools/fig13/gift/`, `notes/fig13/handoff-film-rework.md`, `notes/fig13/cowork-state.md`; never merge `fig13-study-bundle`.
- Kaggle only for computation; arrays stay in a private Kaggle dataset; images in `public/` stay well under 24 MB.
- Measure numbers; no round figures; Berlin time; metric units.
- Films: explainer-film skill; nothing on the site until the user has judged the film.
- House design: Instrument Serif titles, IBM Plex Sans text, IBM Plex Mono labels.
