#!/usr/bin/env python3
"""Read-only check that every output of the Fig. 13 Kaggle notebooks is in R2: for each file named in the R2 index files
(notes/fig13/runs/r2/*.json, public/data/fig13/ratios/index.json) and in the archive manifests, ask the public site
(https://phyeinusul.com/r2/<key>) for the size; files up to 60 MB are also read whole and compared by SHA-256.
Writes transit/verify.json. Changes nothing, computes nothing. Run in a temporary GitHub transit branch (verify.yml), because the
agent container cannot reach the site.   python3 tools/fig13/kaggle_archive/verify_r2.py"""
import glob, hashlib, json, os, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE = 'https://phyeinusul.com/r2/'


def req(key, method):
    r = urllib.request.Request(BASE + urllib.parse.quote(key), headers={'User-Agent': 'curl/8'}, method=method)
    return urllib.request.urlopen(r, timeout=300)


def check(row):
    key, size, sha = row['key'], row['size'], row.get('sha256')
    out = dict(key=key, size=size)
    try:
        if size <= 60e6 and sha:
            h = hashlib.sha256(); n = 0
            with req(key, 'GET') as r:
                while True:
                    b = r.read(1 << 20)
                    if not b: break
                    h.update(b); n += len(b)
            out.update(got=n, size_ok=(n == size), sha_ok=(h.hexdigest() == sha), mode='sha')
        else:
            with req(key, 'HEAD') as r: n = int(r.headers.get('content-length', -1))
            out.update(got=n, size_ok=(n == size), sha_ok=None, mode='size')
    except Exception as e:
        out.update(error=str(e)[:120], size_ok=False, sha_ok=None, mode='error')
    return out


def rows_of(d):
    return [dict(key=f['key'], size=f.get('size', f.get('bytes')), sha256=f.get('sha256')) for f in d.get('files', [])
            if 'key' in f and f.get('size', f.get('bytes')) is not None]


groups = {}
WANT = ('kaggle-', 'eye-live-v1', 'control-40J', 'islands-film-data', 'film-combined-data', 'film-data-full-eye', 'derived-full', 'topology')
for p in sorted(glob.glob('notes/fig13/runs/r2/*.json')):
    if not os.path.basename(p).startswith(WANT): continue   # only what a Kaggle notebook made or its direct merge
    rows = rows_of(json.load(open(p)))
    if rows: groups['index:' + os.path.basename(p)[:-5]] = rows
try:
    rows = rows_of(json.load(open('public/data/fig13/ratios/index.json')))
    if rows: groups['index:ratios-2026-12-03'] = rows
except Exception as e:
    print('ratios index:', e)
summary = json.load(open('notes/fig13/kaggle/archive-summary.json'))
for k in summary['kernels']:
    name = f"archive:{k['kernel'].split('/')[1]}/v{k['version']}"
    try:
        with req(k['manifest'], 'GET') as r: man = json.load(r)
        groups[name] = [dict(key=f['key'], size=f['size'], sha256=f['sha256']) for f in man['files']]
    except Exception as e:
        groups[name] = [dict(key=k['manifest'], size=1, sha256=None)]
        print('manifest not readable:', name, e)
t0 = time.time()
allrows = [(g, r) for g, rows in groups.items() for r in rows]
with ThreadPoolExecutor(8) as ex: outs = list(ex.map(lambda gr: check(gr[1]), allrows))
res = {}
for (g, _), o in zip(allrows, outs): res.setdefault(g, []).append(o)
rep = {}
for g, os_ in res.items():
    rep[g] = dict(files=len(os_), bytes=sum(o['size'] for o in os_), size_ok=sum(1 for o in os_ if o['size_ok']),
                  sha_checked=sum(1 for o in os_ if o['mode'] == 'sha'), sha_ok=sum(1 for o in os_ if o['sha_ok']),
                  bad=[o for o in os_ if not o['size_ok'] or o['sha_ok'] is False][:20])
os.makedirs('transit', exist_ok=True)
json.dump(dict(seconds=round(time.time() - t0, 1), groups=rep), open('transit/verify.json', 'w'), indent=1)
print(len(rep), 'groups,', sum(r['files'] for r in rep.values()), 'files,', sum(1 for r in rep.values() if r['bad']), 'groups with a problem')
