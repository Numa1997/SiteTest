# Self-contained edition of the 16 skills: what was changed and why (2 Dec 2026)

Ten skills are byte-for-byte as their authors published them. Six were edited so that no skill installs anything, calls an outside
service, needs a key, calls a skill that is not in the bundle, or points at a file outside its own folder.

| Skill | What reached outside | What it does now |
|---|---|---|
| concept-explainer | copied every result to a Dropbox folder; exported a PDF through another skill; ran plots with `uv run` (which can install packages); called four other skills (reference search, image prompts, image generation, git commits); named commercial image services | writes only into a folder the user names; no PDF, no copy elsewhere; plots run with the Python already present and fall back to plain matplotlib if `scienceplots` is absent; image prompts are written by the skill itself and never sent anywhere; citations only from sources supplied or actually read |
| scientific-critical-thinking | optional figures through a paid outside service with an API key, via another skill | figures are made with tools at hand or described in words; no key, no outside call |
| uncertainty-and-units | told the agent to create an environment and install four packages; its scripts' error messages printed the install command; script paths pointed at the authors' repository layout | installs nothing; if a package is missing the script says which and the user is asked; paths are relative to the skill |
| theoretical-physics-teach | pointed at template files and a checker that the first bundle had left out | the 16 templates and the read-only checker are now inside the skill |
| convergence-study, numerical-stability | linked to a document in the authors' repository | the sentence states the rule itself |
| simulation-validator, time-stepping, benchmark-and-mms-planner, numerical-stability (one reference page) | script paths in the authors' repository layout; references to a sister skill as if always present | paths relative to the skill; the sister skill is named "if installed", with the hand formula beside it |

Not changed, on purpose:
- Plain web addresses given as references (standards bodies, package manuals, papers). A reference is text; nothing fetches it.
- The words `srun`, `sbatch`, `mpirun`, `conda`, `docker` where a skill describes how clusters are used. They are knowledge, not
  commands for the agent to run.
- Python packages three skills can use if present: numpy (numerical-stability), numpy and matplotlib (concept-explainer),
  numpy, scipy, pint, uncertainties (uncertainty-and-units). They cannot be bundled; without them the scripts stop with a clear
  message and the written guidance still works.
- theoretical-physics-teach writes course notes into a folder the user designates. That is its purpose; it never writes elsewhere.

Checks after the edits: a search for every pattern above finds nothing; all 28 Python files still parse; every file a skill names
exists inside that skill. Nothing was executed. Licences (Apache-2.0, MIT) are kept inside each skill; both allow modification, and
this file is the required notice of change.
