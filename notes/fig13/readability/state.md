# Readability audit of the Fig. 13 page: state of this chat

Thread "Audit the Fig. 13 page for readability" (11 December 2026). Reread this file first after a compaction.

## Aim
Step one of four in Numa's new main task: make the Fig. 13 page and its subpages one readable story at bachelor physics
level. This step is the reader's audit only. A sibling thread checks the derivations against outside sources; rewrite
threads start only after Numa has judged the outline and the sample.

## Deliverables (all in this folder)
- `README.md`: what is here and the short summary.
- `audit.md`: global problems, then problems section by section (sections 1 to 55 and the subpages).
- `outline.md`: the proposed story, chapter by chapter, with what happens to each existing section, and what is missing.
- `sample-machine.md`: one section rewritten in the target style (the machine: Lagrangian, momenta, Hamiltonian, strike).

## Rules in force
- Read-only on the page and its sources (`tools/fig13/*.html`, `tools/fig13/organiser/part5.html`, the built page).
- No computing, rendering, Kaggle or GPU proposals. Files in repo notes or R2 only. Never Numa's computer.
- Web lookups: skill `web-tool-ladder` first, free tools only, never Firecrawl. (None were needed: the physics judgments
  here are algebra written out in the report, or are marked "not checked here".)
- Mark statements Fact (with a handle), Inference or Opinion.
- Commits authored as Numa Koudsie, no attribution lines. PR with notes only; merge it myself (routine).
- Report to the coordinator by replying in the thread: one line per milestone, then the final summary.

## Done
- Read the built article (text extracted from `public/simulations/momentum-spirographs.html`) and every subpage under
  `public/simulations/fig13/`, including the captions of the films derive.html, eye.html, axes.html and ruler.html.
- Branch `claude/project-thread-k6mlt5`.

- Wrote audit.md, outline.md, sample-machine.md, README.md.

## Left
- Open the PR (notes only), merge it, report the summary and link in the thread.
- Then nothing, except Numa's judgement of the outline and the sample.
