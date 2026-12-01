# Handoff to a fresh session: the Guinness spill model (Fig. 16), 1 Dec 2026, 02:55 UTC

The owner asked for a new session that knows the aim, reads all the work so far with fresh eyes, and improves on it.
Trust the measured numbers in the files. Do not trust the previous session's interpretations; they are marked "Inference" and
several were wrong. Never write the owner's name anywhere; call him "the owner".

## 1. The aim

A pint of stout with a 19 mm head of foam stands glued to a four-wheel cart (Fig. 16 of phyeinusul.com, this repository). The cart
runs over a kerb with its control off. Compute, not draw, where all the stout and the foam go: what stays in the glass, what flies
out, what runs down the outside, what lands on the deck and runs off. Store the result as frames at 60 per second; the page only
plays them back. The plan has 8 steps (old handoff, section 10). The work is stuck at the end of Step 4.

**What "Step 4 done" means:** test 4.5 (free slosh of the pint with its foam head, 1.5 mm grid, GPU) passes every mark fixed in
`notes/coord/handoff/HANDOFF-code-session-guinness-spill.md` section 5. It passes frequency (2.815 Hz) and damping (0.143). It fails
the energy books: the heat the model produces (plastic work in the foam plus wall friction) is larger than the mechanical energy the
slosh loses, by 51 % at 1.5 mm and 13 % at 3 mm. Then `notes/spill/HANDOFF-step5.md` has to be written.

## 2. Read these, whole, in this order

1. `CLAUDE.md` and `AGENTS.md` (how the owner works; binding).
2. `notes/coord/handoff/HANDOFF-code-session-guinness-spill.md` (the model, what is verified, the standing rules in section 7).
3. `notes/spill/STATE-projection-fix.md` (the log of every run, newest at the bottom; the last ~150 lines are this energy problem).
4. `notes/coord/to-coordinator/0004-report.md` (the energy audit) and `notes/coord/neon/` (three files: an outside model's analysis
   and the requests sent to it). Later answers of that model are summarised in the state log, not filed.
5. The code: `tools/fig12/kaggle/stout_jax.py` (`Stout.step`, `Stout.pressure`, `Stout.extrapolate`, `p2g_evp`, `g2p`,
   `evp_return_map`, `grad_projected`, `_audit_evp`), `tools/spill/audit_0004.py`, `tools/spill/rest_variants.py` (STEP45 block).

## 3. Where things stand (Fact, each with its file)

- Branch `claude/guinness-projection-fix`. Nothing of this is on `main`. The live site is untouched.
- Switches added to `Stout`, all off by default: `evp_hw` (Hughes-Winget increment in the return map), `evp_consistent` (return map
  driven by the stress kick's own velocity), `evp_projgrad` (return map from the pressure-corrected velocity), `proj_mass`
  (mass-weighted divergence in the pressure step), `evp_kick_implicit` (damped stress kick), `extrap_mass` (extrapolation keeps
  faces that carry mass), `audit` (energy ledger, read-only).
- Measured so far at 3 mm, window 0.2-1.0 s (state log and `notes/spill/step4/audit_0004*/`, `audit_matrix/`):
  old scheme: mechanical loss 1.299 mJ, plastic work 0.871, wall friction 0.597; stress-kick work on the grid 0.277;
  particle-to-grid transfer +2.506, grid-to-particle and collisions -3.009; gravity plus pressure +0.088.
  `evp_hw`: pure rotation makes no stress any more (was 7.48 Pa). `evp_projgrad`: energy ratio unchanged (1.143 vs 1.130).
  First `proj_mass` (replaced): the pint lost its level, 5.4 mm in 1 s. Second `proj_mass` (now in the code): rest marks pass.
  `extrap_mass`: fails the rest marks (4 x the kinetic energy from rest).
- **Running now:** Kaggle notebook `numakoudsie/step4-energy-audit-cpu` version 13 (GPU despite its name), launched 02:45:48 UTC:
  eight combinations of the switches at 3 mm to 1.0 s. The previous session commits its outputs to
  `notes/spill/step4/audit_matrix/full_v13/` and a table to the state log; pull before you start.
- **Open check:** the "default path is bit for bit identical to commit 5acb718" comparison passed on CPU up to commit af1747b and
  came back NOT identical on GPU at 688537a (smoke v12). Not yet decided whether that is GPU scatter order or a real change. Run it
  on CPU at the current head before trusting any new result (`ONLY=ident`).
- Marks for the matrix are fixed in the state log (M1-M6, "1 Dec ~02:45 UTC"). They were set before the numbers. Do not change them.

## 4. How runs are launched

Everything computes on Kaggle. Auth is injected by the session's proxy for api.kaggle.com; no key is needed.
- `tools/spill/build_audit_0004.py OUT.py COMMIT SUBRUN ONLY EVPFIX DTFAC RUNS PLATFORM` builds a self-contained notebook (code
  embedded and byte-checked against git). `RUNS` is "TAG:FLAG1,FLAG2:DTFAC[:ONLY];..." and runs one after the other.
- `tools/spill/kaggle/launch_cpu.sh COMMIT SUBRUN ONLY EVPFIX DTFAC`, `tools/spill/kaggle/launch_gpu.sh COMMIT SUBRUN RUNS`,
  `tools/spill/kaggle/wait2.sh OUTDIR` (waits, then downloads the outputs keeping their folders).
- GPU launches: internet off, `enableGpu` only, never a machine shape; read the quota first and state the cost
  (1 Dec 02:36 UTC: 13 250 s used of 108 000 s, reset 5 Dec). A smoke run first, always.
- A new version of a notebook hides the previous version's outputs from the API: wait for a run to end before pushing the next.
- The 1.5 mm test 4.5 itself: `tools/spill/build_l45_offline.py OUT.py COMMIT [EVPFIX]`; the harness reads `EVPFIX=proj` only, so
  it needs a line for whichever switches you choose.

## 5. Mistakes of the previous session (so you do not repeat them)

- Launched a full run after its own smoke had shown the scheme was broken. Read the smoke before launching anything.
- Told the outside model that "kick 0.0066 m/s per step vs 0.009 m/s across a cell" was measured. It was that model's own estimate.
- Sent the owner to look for stuck Kaggle sessions that did not exist.
- Judged the solver by "heat <= mechanical loss" for days without first asking whether that inequality has to hold, and which
  energies belong in it. Settle the correct ledger first (affine kinetic energy and elastic energy included, numerical transfer
  losses named), then test against it.
- Pasted outside code that had not been run anywhere. Outside code is a proposal; a test decides.

## 6. What the owner wants

Finish Step 4. Short turns, plain words, numbers with their files, marks fixed before runs, nothing merged to `main` until Step 8.
Commit under the identity of the existing commits on this branch (see `git log`), with no assistant or model names.
