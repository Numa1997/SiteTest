"""Fig. 13 PDF, step 7: download each stored PDF through the site (https://phyeinusul.com/r2/<key>) and compare size and SHA-256
with the R2 index. Usage: python3 tools/fig13/pdf/live_check.py <transit-dir>  (reads <transit>/r2-index.json)."""
import hashlib, json, os, sys, urllib.request
idx = json.load(open(os.path.join(sys.argv[1], 'r2-index.json')))
for f in idx['files']:
    url = 'https://phyeinusul.com/r2/' + f['key']
    req = urllib.request.Request(url, headers={'User-Agent': 'fig13-pdf-check'})
    with urllib.request.urlopen(req, timeout=300) as r:
        b = r.read(); ct = r.headers.get('content-type')
    sha = hashlib.sha256(b).hexdigest()
    print(f"live {url}: {len(b)} bytes, {ct}, sha256 {'matches' if sha == f['sha256'] and len(b) == f['size'] else 'DIFFERS ' + sha}")
