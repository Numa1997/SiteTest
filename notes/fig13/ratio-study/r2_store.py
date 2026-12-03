"""Store every file of the Fig. 13 proportions study in Cloudflare R2 (bucket phyein-usul-runs), the way docs/kaggle-sims.md and
docs/usul.md ("The run store") ask: a key is never overwritten, each upload is downloaded again and its size and SHA-256 compared,
and the repository keeps only the index this script writes.

Usage: python3 notes/fig13/ratio-study/r2_store.py PICTURES ARRAYS RUN2 RUN3 MERGED INDEX_OUT
  PICTURES  folder with the 97 painted <name>.webp and maps.json (output of paint.py)
  ARRAYS    folder with the 97 <name>.npy (output of post_run3.py merge)
  RUN2/RUN3 the Kaggle outputs of runs 2 and 3 (maps.json, progress.log)
  MERGED    post_run3.py's folder (maps.json, measures.json, sheet.png)
  INDEX_OUT the index for the repository (public/data/fig13/ratios/index.json)

The Cloudflare API is reached through the session's proxy, which adds the account's token; no key is read or written here.
Objects are served by worker/r2.js at https://phyeinusul.com/r2/<key>.
"""
import sys, os, json, hashlib, subprocess, time, urllib.parse

PREFIX = 'data/fig13/ratios/2026-12-03/'
API = 'https://api.cloudflare.com/client/v4/accounts/{acct}/r2/buckets/phyein-usul-runs/objects/'


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()


def curl(*args):
    """curl with up to four tries on a network error or a 5xx answer (after 2, 8, 30 s); returns (status, body bytes)."""
    for wait in (2, 8, 30, None):
        r = subprocess.run(['curl', '-sS', '-m', '300', '-w', '\n%{http_code}', *args], capture_output=True)
        if r.returncode == 0:
            body, code = r.stdout.rsplit(b'\n', 1)
            code = int(code)
            if code < 500: return code, body
        if wait is None: raise RuntimeError(f'curl failed: {args[-1]} -> {r.returncode} {r.stderr[:200]!r}')
        time.sleep(wait)


def account():
    code, body = curl('https://api.cloudflare.com/client/v4/accounts')
    res = json.loads(body)['result']
    assert code == 200 and len(res) == 1, (code, len(res))
    return res[0]['id']


def remote(url, key, out):
    """Download the object at key to out; returns the HTTP status (404 when absent)."""
    code, _ = curl('-o', out, url + urllib.parse.quote(key, safe=''))
    return code


def put(url, path, key, tmp):
    size, digest = os.path.getsize(path), sha(path)
    code = remote(url, key, tmp)
    if code == 200:
        if os.path.getsize(tmp) == size and sha(tmp) == digest: os.remove(tmp); return size, digest, 'already stored'
        raise SystemExit(f'STOP: {key} holds other bytes; a key is never overwritten')
    if os.path.exists(tmp): os.remove(tmp)
    assert code == 404, (key, code)
    code, body = curl('-X', 'PUT', '--data-binary', '@' + path, '-H', 'content-type: application/octet-stream',
                      url + urllib.parse.quote(key, safe=''))
    assert code == 200 and json.loads(body)['success'], (key, code, body[:300])
    code = remote(url, key, tmp)
    ok = code == 200 and os.path.getsize(tmp) == size and sha(tmp) == digest
    os.remove(tmp)
    if not ok: raise SystemExit(f'STOP: {key} read back wrong (status {code}); delete it by hand before a retry')
    return size, digest, 'stored'


def main():
    pics, arrays, run2, run3, merged, index_out = sys.argv[1:7]
    names = [m['name'] for m in json.load(open(os.path.join(pics, 'maps.json')))['maps']]
    assert len(names) == 97 and len(set(names)) == 97
    files = [(os.path.join(pics, n + '.webp'), 'pictures/' + n + '.webp', 'picture') for n in names]
    files += [(os.path.join(pics, 'maps.json'), 'maps.json', 'page index')]
    files += [(os.path.join(arrays, n + '.npy'), 'arrays/' + n + '.npy', 'array') for n in names]
    files += [(os.path.join(run2, 'maps.json'), 'kaggle/run2-maps.json', 'kaggle'), (os.path.join(run2, 'progress.log'), 'kaggle/run2-progress.log', 'kaggle'),
              (os.path.join(run3, 'maps.json'), 'kaggle/run3-maps.json', 'kaggle'), (os.path.join(run3, 'progress.log'), 'kaggle/run3-progress.log', 'kaggle'),
              (os.path.join(merged, 'maps.json'), 'checks/merged-maps.json', 'check'), (os.path.join(merged, 'measures.json'), 'checks/measures.json', 'check'),
              (os.path.join(merged, 'sheet.png'), 'checks/sheet.png', 'check')]
    for p, _, _ in files: assert os.path.isfile(p), p
    url = API.format(acct=account())
    tmp = os.path.join(os.path.dirname(os.path.abspath(index_out)), '.r2-readback.tmp')
    rows, done = [], 0
    prog = os.environ.get('CLAUDE_PROGRESS_SH')
    for path, rel, kind in files:
        size, digest, how = put(url, path, PREFIX + rel, tmp)
        rows.append(dict(key=PREFIX + rel, file=rel, kind=kind, size=size, sha256=digest))
        done += 1
        if prog and done % 5 == 0: subprocess.run(['bash', prog, '-n', 'r2-store', f'{done}/{len(files)}', rel])
        print(how, rel, size, flush=True)
    if prog: subprocess.run(['bash', prog, '-n', 'r2-store', 'done'])
    idx = dict(store='r2', bucket='phyein-usul-runs', served_at='/r2/', prefix=PREFIX,
               note='Fig. 13 proportions study: 97 maps (Kaggle runs 2 and 3). Pictures as painted by paint.py, the raw float32 arrays '
                    '(mean capped twin gap d, 720 x 1280), the Kaggle outputs and the checks of post_run3.py. Every object was read back '
                    'after upload and matched this size and SHA-256.',
               total_bytes=sum(r['size'] for r in rows), files=rows)
    json.dump(idx, open(index_out, 'w'), indent=1)
    print('stored', len(rows), 'files,', idx['total_bytes'], 'bytes; index', index_out)


if __name__ == '__main__':
    main()
