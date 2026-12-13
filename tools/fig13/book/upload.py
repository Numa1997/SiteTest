#!/usr/bin/env python3
"""Store the files of <transit>/files/ in R2 under <prefix> (each read back: size and SHA-256), then fetch each through the site
(https://phyeinusul.com/r2/<key>) and compare again. Writes <transit>/r2-index.json.
    python3 tools/fig13/book/upload.py <transit-dir> <prefix>   (keys: R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY)"""
import hashlib, json, os, sys, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'sims'))
import r2

T, PREFIX = sys.argv[1], sys.argv[2].rstrip('/') + '/'
idx = {'store': 'r2', 'bucket': r2.BUCKET, 'served_at': '/r2/', 'prefix': PREFIX, 'files': []}
for root, _, names in os.walk(os.path.join(T, 'files')):
    for n in sorted(names):
        p = os.path.join(root, n); rel = os.path.relpath(p, os.path.join(T, 'files'))
        b = open(p, 'rb').read(); sha = hashlib.sha256(b).hexdigest()
        status = r2.put(p, PREFIX + rel, sha, len(b))
        url = 'https://phyeinusul.com/r2/' + PREFIX + rel
        with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'fig13-book-check'}), timeout=300) as r:
            got = r.read(); ct = r.headers.get('content-type')
        live = 'matches' if hashlib.sha256(got).hexdigest() == sha and len(got) == len(b) else 'DIFFERS'
        idx['files'].append({'key': PREFIX + rel, 'size': len(b), 'sha256': sha, 'url': url, 'status': status, 'live': live, 'content_type': ct})
        print(rel, len(b), status, 'live', live, ct)
json.dump(idx, open(os.path.join(T, 'r2-index.json'), 'w'), indent=1)
