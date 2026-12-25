# CV rebuild, state (16 December 2026)

Aim: a new one-page CV design with an HTML source, the site CV updated with the continuous employment line, and a
tailored variant for applications (kept outside this public repository).

Live after merge: public/cv/Numa_Koudsie_CV.pdf (German page, then English page), cv-de.webp, cv-en.webp, built by tools/cv/.

Open: the owner is to confirm the till maker's name (Vectron). 16 December: the Göttingen semester and the word Minijob were removed at his word; neither belongs on the CV.
Once confirmed, remove the matching pairs from `neutral=` in tools/cv/cv.py, rebuild both pages and the two images.

Rules followed: facts only from the owner; one A4 page per language (render.py fails otherwise); house fonts only;
commits authored by the owner alone.

## 25 December 2026
The default CV (German page, English page) is now aimed at Berechnungsingenieur and Berechnungsphysiker roles (Numa's word). Content in
`tools/cv/cv_content.py`, described in docs/pages.md. The earlier production-and-process version is commit 4ad9e1f0 (`git show 4ad9e1f0:public/cv/Numa_Koudsie_CV.pdf`).
Open: confirm the till maker's name (Vectron) as before. Not claimed: transformers, high voltage, FEM tools.

25 December 2026, later (Numa): portfolio and simulation links removed from the CV, both pages. Only contact links remain (mailto, phyeinusul.com, GitHub, LinkedIn). PDF and webp rebuilt; page fit unchanged (DE slack 19 px, EN 4 px).
