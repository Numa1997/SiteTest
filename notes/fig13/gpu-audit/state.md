# GPU-hour audit, week Sat 5 Dec 01:00 -> Sat 12 Dec 01:00 Berlin (thread "Account for this week's Kaggle GPU hours")
Aim: every Kaggle GPU hour of the week, per notebook version. Audit only: read, change nothing on Kaggle.
Rules: Fact/Inference/Opinion, metric, Berlin times, report to R2 + phone link. No Firecrawl. Never Numa's computer.
Quota call 9 Dec 14:29 UTC: 100,808.8 s used of 108,000 s; refresh 2026-12-12T00:00Z.
Source per row: Kaggle list_notebook_session_output "log" (latest version only; time field = s since session start).

## Measured so far (latest version of each notebook)
| notebook | kernel-version id | start Berlin | wall s | acc |
| fig-13-fractal-time | 378327901 | 5 Dec 05:02:47 | 5655 | 2xT4 |
| fig-13-films | 378482640 | 5 Dec 13:11:17 | 473 | ? |
| fig-13-films-trajectory | 378545882 | 5 Dec 16:04:48 | 905 | ? |
| fig-13-one | 378707791 | 6 Dec 01:05:37 | 174 | 2xT4 |
| fig-13-fractal-tail | 378721529 | 6 Dec 04:13:23 | 5770 | 2xT4 |
| fig-13-eye-in-time | 379632145 | 8 Dec 02:59:06 | 19326 | 2xT4 |
| fig-13-films-ellipse | 378955232 | 6 Dec 14:32:34 | 304 | ? (film render, chromium) |
| fig-13-films-dome | 378955224 | 6 Dec 14:32:36 | 382 | ? (film render) |
| fig-13-film-watch | 378975169 | 6 Dec 15:24:48 | 1132 | ? (film render) |
| fig-13-topology | 378975602 | 6 Dec ~15:25 | 384 | ? (curvature, sympy) |

## 9 Dec, audit closed
- All runs measured; report in notes/fig13/gpu-audit/REPORT.md. Total 100,763 s vs reading 100,809 s.
- New facts: r200 RAN 7 Dec 23:54-8 Dec 02:20 (8,755 s), trunk-edge RAN 6 Dec 22:57-23:22 (1,479 s), z4 v9 almost surely ran too (5,772 s gap).
- Left: commit, push, reply, memory.
