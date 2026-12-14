# Fig. 13 Kaggle archive (14 Dec 2026): copy what Kaggle holds for each Fig. 13 notebook into R2 before any notebook is reorganised.
# For every kernel of transit/request.json: pull its latest source and metadata (kaggle kernels pull -m) and its latest output and
# log (kaggle kernels output); hash every file; a file whose SHA-256 an R2 index already lists is NOT uploaded again (its existing
# key is recorded); every other file goes to <prefix><slug>/v<version>/<path> via tools/sims/r2.py (never overwrites, reads back,
# compares SHA-256). One manifest.json per kernel is stored beside its files; transit/summary.json is committed back to this branch.
# Runs nothing on Kaggle and changes nothing there.
import json, os, sys, hashlib, subprocess, shutil, time
if os.path.exists('transit/delete-branch'): print('second pass: delete branch'); raise SystemExit(0)
sys.path.insert(0, 'transit'); import r2
R = json.load(open('transit/request.json')); KNOWN = json.load(open('transit/known.json'))
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''): h.update(b)
    return h.hexdigest()
summary = []
def one(k):
    slug, v = k['slug'], k['version']; ref = f'numakoudsie/{slug}'; base = f"{R['prefix']}{slug}/v{v}/"
    d = f'/tmp/arch/{slug}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(f'{d}/source'); os.makedirs(f'{d}/output')
    t0 = time.time(); err = []
    for args, sub in ((['pull', ref, '-p', f'{d}/source', '-m'], 'source'), (['output', ref, '-p', f'{d}/output'], 'output')):
        p = subprocess.run(['kaggle', 'kernels'] + args, capture_output=True, text=True)
        if p.returncode != 0: err.append(f'{sub}: {p.stderr.strip()[-300:]}')
    rows = []
    for root, _, names in os.walk(d):
        for x in sorted(names):
            path = os.path.join(root, x); rel = os.path.relpath(path, d); s = sha(path); n = os.path.getsize(path)
            if s in KNOWN: rows.append(dict(path=rel, size=n, sha256=s, key=KNOWN[s], new=False))
            else:
                key = base + rel; res = r2.put(path, key, s, n); rows.append(dict(path=rel, size=n, sha256=s, key=key, new=True, r2=res))
            os.remove(path)
    man = dict(kernel=ref, version=v, fetched_utc=time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime()), errors=err, files=rows)
    mp = f'{d}/manifest.json'; json.dump(man, open(mp, 'w'), indent=1); r2.put(mp, base + 'manifest.json', sha(mp), os.path.getsize(mp))
    new = [r for r in rows if r['new']]
    summary.append(dict(kernel=ref, version=v, files=len(rows), new=len(new), new_bytes=sum(r['size'] for r in new),
                        known=len(rows) - len(new), errors=err, seconds=round(time.time() - t0, 1), manifest=base + 'manifest.json'))
    print(json.dumps(summary[-1]), flush=True); shutil.rmtree(d, ignore_errors=True)
for k in R['kernels']:
    try: one(k)
    except Exception as e:
        summary.append(dict(kernel=k['slug'], version=k['version'], failed=repr(e)[:400])); print('FAILED', k['slug'], repr(e)[:400], flush=True)
json.dump(dict(prefix=R['prefix'], kernels=summary), open('transit/summary.json', 'w'), indent=1)
print('done', len(summary), 'kernels', flush=True)
