# State: shrink and reorder the Fig. 13 page (20 December 2026)

Aim: the page is too big and too disorganised (Numa); make it smaller and better ordered, lose nothing, keep de/ar in step.
Branch `claude/project-thread-ituyuc` (from main 4ad9e1f). Plan and measurements: plan.md in this folder.

Done: split into story + six working pages + Computing + Data log by `tools/fig13/story_build.py`; where-resolver; de/ar tables seeded
(`tools/fig13/story/i18n_split.py`); checks (`shrink_check.cjs` 390 and 1280 ALL PASS, `shrink_lost.py` 0 lost, `build.py --check` rc 0);
docs (docs/simulations/fig13-momentum-spirographs.md "Smaller and in order", docs/scripts/fig13-where.md, styles.md, i18n.md, files.md).
Left: PR, merge, live check (TinyFish fetch_content; the container cannot reach phyeinusul.com).
Rules: English is the source, never hand-edit public/de, public/ar; revert stamp-only diffs of unrelated pages after build.py; no compute; commits as Numa Koudsie, no attribution lines.
Not changed: colour scale v2, film rule, Downloads stays on the story page.
