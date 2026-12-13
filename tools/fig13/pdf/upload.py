"""Fig. 13 PDF, step 6: store the checked PDF (and the variant with films, if one was made) in R2 under data/fig13/pdf/<date>/,
read each back (tools/sims/r2.py: size and SHA-256 compared from a full download), and write the index JSON.
Usage: python3 tools/fig13/pdf/upload.py <transit-dir>   (keys from the environment: R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY)"""
import hashlib, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'sims'))
import r2

T = sys.argv[1]
PREFIX = 'data/fig13/pdf/2026-12-12/'
files = [f for f in ['fig13-story.pdf', 'fig13-story-with-films.pdf'] if os.path.exists(os.path.join(T, f))]
idx = {'store': 'r2', 'bucket': r2.BUCKET, 'served_at': '/r2/', 'prefix': PREFIX, 'files': []}
for f in files:
    p = os.path.join(T, f); b = open(p, 'rb').read(); sha = hashlib.sha256(b).hexdigest()
    status = r2.put(p, PREFIX + f, sha, len(b))
    idx['files'].append({'key': PREFIX + f, 'file': f, 'size': len(b), 'sha256': sha, 'url': '/r2/' + PREFIX + f, 'status': status})
idx['total_bytes'] = sum(x['size'] for x in idx['files'])
json.dump(idx, open(os.path.join(T, 'r2-index.json'), 'w'), indent=1)
print(json.dumps(idx))
