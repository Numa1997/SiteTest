---
name: skill-transfer-bundle
description: Hand skills and other learnt files to the user so that another Claude session (Cowork, Claude Code, claude.ai) can verify them and offer each one for a one-click Save - one .skill file per skill, each self-contained, every skill sent separately in chat, plus one flat zip with every file at the top level, a README of steps for the receiving session and a checksum manifest. Use whenever the user asks for skills, "all the files", a zip, a download, something to add to their profile or app, or to move what was learnt in one session into another. Includes make_bundle.py.
---

# Handing skills over

What the user sees is what counts. Twice this went wrong: a zip whose files sat in folders looked empty on a phone, and one
skill was sent when several were asked for. The rules below come from those two failures.

## Rules

1. **Several skills when the work has several parts.** One skill per job a future session might need alone (planning a film,
   its look, checking it, animating a linear map, simulating physics, the subject knowledge, handing things over), plus a hub
   that points to the others. Each must still work if installed alone.
2. **Each skill self-contained.** Fonts, pictures, scripts and examples it needs go inside it; paths are relative to the skill
   folder; nothing points into a repository it will not have. Test it from a copy outside the repository.
3. **Validate and package each**: the skill-creator's `quick_validate.py` and `package_skill.py` (name and description in the
   front matter; description says what it does and when to use it).
4. **Send every .skill file separately in chat** with the file tool, all in one call. Each card shows its own Save button.
   This is what the user clicks; a zip is only the archive.
5. **One flat zip** with every file at the top level, no folders: every .skill, every file of every skill under a unique name
   (`skillname--path--file`), the instructions text for a CLAUDE.md, any films or results the user was given, a README and a
   MANIFEST.json (name, bytes, SHA-256, where it belongs). Unzip it again and verify before sending.
6. **Say plainly** how many skills and files there are, what each skill is for, and what was not tested.

## The script

```bash
python3 scripts/make_bundle.py OUT.zip SKILL_DIR [SKILL_DIR ...] --extra FILE [--extra FILE ...] --package-tool SKILL_CREATOR_DIR
```

It validates and packages each skill, flattens every file into the zip with a unique name, writes README.md and MANIFEST.json,
re-opens the zip and checks every checksum, and prints the list of .skill files to send in chat.

## README for the receiving session (the script writes it)

Unpack; check every file against MANIFEST.json; present every `.skill` file with the file tool so the user can click Save on
each; show the CLAUDE.md text for the user to paste (a session cannot write personal instructions); do not change files.
