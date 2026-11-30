"""Package several skills, flatten every file into one zip, write a README and a checksum manifest, and verify the zip.
Usage: make_bundle.py OUT.zip SKILL_DIR [SKILL_DIR ...] [--extra FILE ...] --package-tool SKILL_CREATOR_DIR
SKILL_CREATOR_DIR is the folder of the skill-creator skill (it has scripts/quick_validate.py and scripts/package_skill.py).
Every file ends up at the top level of the zip: SKILL.skill for each skill, skill--path--file for each file inside it, and the
extras under their own names. Prints the .skill files to send in chat, one card each."""
import hashlib, json, os, subprocess, sys, tempfile, zipfile

a = sys.argv[1:]; out = a.pop(0); extras = []; tool = None; skills = []
while a:
    x = a.pop(0)
    if x == '--extra': extras.append(a.pop(0))
    elif x == '--package-tool': tool = a.pop(0)
    else: skills.append(x.rstrip('/'))
assert skills and tool, 'give at least one skill folder and --package-tool'
work = tempfile.mkdtemp(); entries = []   # (name in zip, path on disk, what, where)
for sk in skills:
    name = os.path.basename(sk)
    for script in ('quick_validate', 'package_skill'):
        args = [sys.executable, '-m', 'scripts.' + script, os.path.abspath(sk)] + ([work] if script == 'package_skill' else [])
        r = subprocess.run(args, cwd=tool, capture_output=True, text=True)
        if r.returncode != 0: raise SystemExit(f'{script} failed for {name}:\n{r.stdout}{r.stderr}')
    entries.append((name + '.skill', os.path.join(work, name + '.skill'), f'the skill {name}, packaged: present it, click Save', 'install'))
    for root, _, files in os.walk(sk):
        for f in sorted(files):
            p = os.path.join(root, f); rel = os.path.relpath(p, sk)
            entries.append((name + '--' + rel.replace(os.sep, '--'), p, f'{rel} of the skill {name}', f'inside {name}.skill at {rel}'))
for e in extras: entries.append((os.path.basename(e), e, 'extra file', 'as given'))
names = [e[0] for e in entries]; assert len(set(names)) == len(names), 'two files would have the same name'
man = []
for n, p, what, where in entries:
    b = open(p, 'rb').read(); man.append({'file': n, 'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest(), 'what': what, 'belongs': where})
sk_list = '\n'.join(f'- `{os.path.basename(s)}.skill`' for s in skills)
readme = f"""# Skills bundle: {len(skills)} skills, {len(man) + 2} files, all at the top level

## For the Claude session that opens this zip
1. Unpack it and check every file against MANIFEST.json (bytes and SHA-256). Say "all {len(man)} match", or name the ones that do not and stop.
2. Present every `.skill` file below to the user with your file tool, all at once. Each card has its own **Save skill** button.
   Do not change the files. If no Save button appears, say so.
{sk_list}
3. If a CLAUDE.md or instructions text is among the extra files, show it and ask the user to paste it into their instructions.
4. The files named `skill--path--file` are the contents of each .skill, flattened for reading. The .skill files already hold them.

## Files
""" + '\n'.join(f"- `{m['file']}` ({m['bytes']} bytes): {m['what']}" for m in man) + '\n'
open(os.path.join(work, 'README.md'), 'w').write(readme); json.dump({'files': man}, open(os.path.join(work, 'MANIFEST.json'), 'w'), indent=1)
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    z.write(os.path.join(work, 'README.md'), 'README.md'); z.write(os.path.join(work, 'MANIFEST.json'), 'MANIFEST.json')
    for n, p, _, _ in entries: z.write(p, n)
chk = tempfile.mkdtemp(); zipfile.ZipFile(out).extractall(chk)
bad = [m['file'] for m in man if hashlib.sha256(open(os.path.join(chk, m['file']), 'rb').read()).hexdigest() != m['sha256']]
assert not bad and all('/' not in n for n in zipfile.ZipFile(out).namelist()), f'verification failed: {bad}'
print(f'{out}: {len(man) + 2} files, all top level, {len(man)} verified, {os.path.getsize(out) // 1000} kB')
print('send in chat, one card each:'); [print('  ' + os.path.join(work, os.path.basename(s) + '.skill')) for s in skills]
