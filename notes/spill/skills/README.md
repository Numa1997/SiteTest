# Outside skills and lessons for the spill solver (Step 4 energy problem), 2 Dec 2026

The owner asked: learn from open-source projects like ours, fetch skills for these fields, check them for safety, save them
here, and act on them. These files are **reference text**. They sit under `notes/`, not under `.claude/skills/`, so no session
loads them as instructions by itself. Nothing in them was executed.

## What was saved (`external/`, 57 files, 628 kB, checksums in `SHA256SUMS`)

| Source | Commit | Licence | Skills kept |
|---|---|---|---|
| github.com/HeshamFS/materials-simulation-skills | a4bd93c | Apache-2.0 (`external/materials-simulation-skills/LICENSE`) | numerical-stability, convergence-study, time-stepping, simulation-validator, benchmark-and-mms-planner |
| github.com/K-Dense-AI/scientific-agents | 98c7fae | MIT (`external/scientific-agents/LICENSE.md`) | computational-physicist, numerical-analyst, fluid-dynamicist, soft-matter-physicist |

One binary test file (`fem_stiffness_spd.npy`, a 50 x 50 float64 matrix) was left out. Everything else is unchanged.
Found by: the web search tool and Exa. No public skill for the material point method (MPM) or APIC was found; the owner's own
account skills (openfoam-cfd, wolfram-physics, socratic-physics, jax-differentiable-physics, theoretical-fluids-and-pdes) stay in the
account and are not copied here.

## Security check (static, 2 Dec 2026; nothing run)

| Check | Result |
|---|---|
| File types | Markdown, JSON, Python, text logs only; no executables, no symbolic links |
| Hidden or direction-changing Unicode characters | 0 files |
| Phrases that redirect an agent (ignore instructions, secrets, keys, tokens, credentials, .ssh, .env) | none; the only hits are the word "token" in log-parsing comments |
| Python scripts (16): imports | sys, math, json, argparse, typing, os, pathlib, re, numpy, one local module, ctypes |
| Network, subprocess, eval/exec, pickle, base64, file deletion | none |
| ctypes | one use: free disk space on Windows (`simulation-validator/scripts/preflight_checker.py:31-39`) |
| numpy.load | `allow_pickle=False` in both places |
| URLs in the files | none |
| Shell commands the text tells an agent to run (curl, wget, pip install, npx, sudo, rm -rf, git push) | none |

Limits of this check: it is a text scan and a read of the scripts' imports and calls, not a proof. The scripts stay unrun; if one
is ever wanted, read it whole first and run it on Kaggle, not here.

## Open-source projects like ours, and what they do differently (Fact, with where it was read)

| Project | What it is | Weights for the stress force |
|---|---|---|
| Yue, Smith, Batty, Zheng, Grinspun 2015, "Continuum Foam" (cs.columbia.edu/cg/foam) | MPM foam with the same model as ours: elastic tensor b_e, Herschel-Bulkley flow, trial f = I + dt grad v, backward-Euler return map | follows Stomakhin et al. 2013 (smooth B-splines); read as an excerpt, not whole |
| Jiang et al. 2016 MPM course notes (SIGGRAPH), section 10.1 | the standard reference for APIC + MPM | quadratic or cubic B-splines; linear weights are called "not recommended" |
| Jiang thesis, section 5.4 | APIC on a MAC grid for liquids | trilinear, for a liquid with pressure only and no stress force |
| larsblatny/matter (GPL-3.0, commit f07c323) | elasto-viscoplastic MPM in C++ with APIC | quadratic B-spline by default (`src/tools.hpp:21`), cubic and linear selectable |
| Tang 2025, Zenodo 15463736 | elastic-viscoplastic MPM with APIC | GIMP and cubic splines |

Inference: our solver took the liquid's trilinear MAC weights (right for a liquid with pressure only) and added a stress force
with the same weights. Every comparable solver with a stress force uses smoother weights. With linear weights the weight gradient
jumps when a particle crosses a cell boundary, so the stress force is noisy at the grid scale. The crossing rate is speed / dx,
which would make the noise grow as 1 / dx at a fixed motion: the trend measured in test 4.5 (booked heat x 1.89 from 3 mm to
1.5 mm at the same time step). Not yet measured directly.

## What the skills say that bears on us, and what we do about it

1. A quantity that grows on refinement is not converged: check the implementation before any physical reading
   (`convergence-study/SKILL.md:116-119`). Our booked heat does this. Act: no physics conclusion from the heat until it converges.
2. Refine the grid and the time step separately (`numerical-analyst/SKILL.md:136`). Act: every further
   test runs the triple 3 mm / 3 mm half step / 1.5 mm, never dx and dt together only.
3. Verify the code on a case with a known answer before a fix (`benchmark-and-mms-planner`). Act: before changing the weights, one
   known-answer case for the noise itself: a block of yielded foam carried at constant speed across the grid with no shear must
   book zero heat; any heat is the cell-crossing noise, and it must scale with speed / dx if the picture is right.
4. Acceptance belongs to one observable and one regime, never to a run as a whole (`computational-physicist/SKILL.md:26`). Act:
   frequency, damping and mechanical loss are accepted (grid-independent within 3-15 %); booked heat is not.
5. For a yield-stress material ask whether the response is bulk or wall-dominated (`soft-matter-physicist/SKILL.md:71`). Act: the
   audit splits every term by position (wall strip, top band, interior).

## Teaching skills added 2 Dec 2026 (`external/teaching/`, same static check, clean; total now 101 files, 1.3 MB)

| Source | Commit | Licence | Skills kept | What it is for |
|---|---|---|---|---|
| github.com/Axect/skills | 83e0dfb | MIT | concept-explainer | lecture-style explanation: define before use, name the rule of every step, mark = / ≈ / ∼, worked example, misconceptions |
| github.com/jiangweiqi001/theoretical-physics-teach | ac11fb3 | MIT | theoretical-physics-teach (SKILL.md and references only) | long derivations from the owner's sources with nothing skipped; a "code-theory bridge" from equations to code |
| github.com/K-Dense-AI/scientific-agent-skills | 4c84072 | MIT | scientific-critical-thinking, uncertainty-and-units | judging evidence and claims; units and error bars |
| github.com/K-Dense-AI/scientific-agents | 98c7fae | MIT | mathematical-physicist, applied-mathematician, computational-scientist | how such a specialist frames and checks a problem |

Three instructions inside these files must NOT be followed here (they are harmless but reach outside the repository):
- `concept-explainer/SKILL.md` step 10 archives its output to `~/Dropbox/ConceptExplainer/` automatically. Write explanations
  into the repository's notes instead.
- `scientific-critical-thinking/SKILL.md:69` offers optional figures through a paid outside service with an API key. Skip it.
- `uncertainty-and-units/SKILL.md:49` installs Python packages. Not needed; if ever wanted, on Kaggle only.
Their scripts import numpy, scipy, matplotlib, pint, uncertainties and the standard library; no network, no subprocess, no
eval, no file deletion. Nothing was run.

Teaching material found but not a skill (read as sources): Jiang et al. 2016, "The Material Point Method for Simulating Continuum
Materials" (SIGGRAPH course notes); Lu 2019, "Material point method, an almost complete walkthrough" (Berkeley CS284B);
Yue et al. 2015, "Continuum Foam".

## Self-contained edition (2 Dec 2026, on the owner's word)

`self-contained/` holds the 16 skills as installed in the owner's account: six edited so that nothing installs, fetches, needs a
key, calls a skill outside the set or points outside its own folder; ten unchanged. Every change is listed in
`CHANGES-self-contained-edition.md`. `external/` keeps the authors' originals for comparison (`diff -r external self-contained`
after allowing for the flat layout).

## Field skills added 2 Dec 2026 (`fields/`, 33 skills)

32 specialist skills from github.com/K-Dense-AI/scientific-agents (commit 98c7fae, MIT, licence copied into each), unchanged:
nonlinear dynamics and chaos, dynamical systems, computational / systems / general neuroscience, network science, deep learning,
machine learning, reinforcement learning, optimisation, operations research, statistical physics, mathematical modelling, climate,
atmosphere, meteorology, physical oceanography, computational chemistry (molecular dynamics), biophysics, quantum information,
quantum computing, quantum physics, electromagnetics, optics, plasma, communications, signal processing, telecommunications,
control, condensed matter, Bayesian statistics, cryptography. Each is ONE Markdown file: no scripts, no other files.
Strict check (same patterns as for the self-contained edition): no hidden characters, no install or fetch commands, no keys, no
paths outside the skill, no calls to other skills or services. Hits were read one by one and are ordinary words ("wind-stress
curl", "browse public data", a warning to keep cloud tokens secret). Nothing needed editing.
Plus `physics-fields-hub`, written here: a table from question to specialist skill, a six-step way to solve, and the owner's way
of explaining (picture first, every term defined, each step's rule named, Fact / Inference / Opinion).
