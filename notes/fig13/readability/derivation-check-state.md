# Derivation check of the Fig. 13 page: chat state

Thread "Check every Fig. 13 derivation against sources" (started 11 Dec 2026, 15:09 UTC).

## Aim
Check every numbered equation (1 to 94) and every quantitative claim of the Fig. 13 article
(public/simulations/momentum-spirographs.html, built by tools/fig13/build_page.py) by an independent
sympy rederivation, find open outside sources, give each a verdict, and list background a bachelor reader needs.
Read-only on the page: notes only.

## Rules
- Do not change the page, its sources or anything live. No simulations, rendering, Kaggle or GPU.
- Web: skill web-tool-ladder first; free tools only (WebSearch, WebFetch, TinyFish). Never Firecrawl.
- Mark Fact (with handle) / Inference / Opinion. Do not message other threads. One-line reply per milestone.
- Commits authored as Numa Koudsie, no Claude attribution lines.

## Files
- notes/fig13/readability/derivation-check-state.md (this file)
- notes/fig13/readability/derivation-check.md (the report, written 11 Dec)
- notes/fig13/readability/check_derivations.py (sympy checks) + check_derivations.out.txt

## Progress
- [x] Page text extracted (55 sections, 94 equations; Parts I-V; "Part III" of build_page is the hunt, sections 20-25)
- [x] check_derivations.py: 125 checks, 0 failures (output in check_derivations.out.txt)
- Findings so far: sec 9 cross-ref "eigenvalues of section 6" should be section 7; letters mu, lambda, alpha, phi, psi, Delta, K reused
  with different meanings (Delta = th1 - th2 in sec 20 vs th2 - th1 elsewhere); sec 18/19/23/28 call the butterfly both "neutral"
  (trace 2.000) and "weakly unstable" (1.0198/lap); sec 22 "p2 matches too" skips the second root 3/4 p1 - p2;
  sec 22 det J = 1 needs canonical coords (true at fixed point); sec 41 step h = 1/2400 "(or 2h)" vs sec 54 "1/1200 s every earlier map";
  sec 46 box-count score 0.5 for an area (seems 1/D, undefined); sec 46 Liouville-Arnold applied to a non-integrable system (KAM torus);
  sec 91 grid is shifted half a cell (fine, count 823 471 reproduced).
- [x] sources (WebSearch, TinyFish fetch; no Firecrawl)
- [x] coordinator relay (15:20 UTC): audit items sec 22 det J, sec 44 fixed set, contradictions, sample-machine.md algebra + sources: all checked (R22a-c, R44, R46, S1.*), 140 checks, 0 failures
- [x] report written; PR + squash merge (this commit)
- Open: nothing for this thread except Numa's reading of the report.
