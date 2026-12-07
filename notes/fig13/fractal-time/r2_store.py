"""Store files of the Fig. 13 fractal-time work in Cloudflare R2 (bucket phyein-usul-runs), by the rules of docs/usul.md ("The run store"):
first download and require a 404, PUT through the Cloudflare REST API (the session's proxy adds the token), download again and compare
size and SHA-256, never overwrite a key. The repository keeps only the index this script writes. Reuses put() and account() of
notes/fig13/ratio-study/r2_store.py.

Usage: python3 notes/fig13/fractal-time/r2_store.py PREFIX INDEX_OUT NOTE LOCAL=REL [LOCAL=REL ...]
  e.g. PREFIX data/fig13/fractal-time/2026-12-03/cpu-run-2dec/   REL media/fig13-when-does-the-twin-part.mp4
Objects are then served at https://phyeinusul.com/r2/<PREFIX><REL> by worker/r2.js.
"""
import sys, os, json, importlib.util
spec = importlib.util.spec_from_file_location('r2r', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ratio-study', 'r2_store.py'))
r2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(r2)

def main():
    prefix, index_out, note = sys.argv[1:4]; pairs = [a.split('=', 1) for a in sys.argv[4:]]
    assert prefix.startswith('data/fig13/fractal-time/') and prefix.endswith('/'), prefix
    for p, _ in pairs: assert os.path.isfile(p), p
    url = r2.API.format(acct=r2.account()); tmp = os.path.join(os.path.dirname(os.path.abspath(index_out)), '.r2-readback.tmp'); rows = []
    for path, rel in pairs:
        size, digest, how = r2.put(url, path, prefix + rel, tmp)
        rows.append(dict(key=prefix + rel, file=rel, size=size, sha256=digest, url='/r2/' + prefix + rel)); print(how, rel, size, digest, flush=True)
    idx = dict(store='r2', bucket='phyein-usul-runs', served_at='/r2/', prefix=prefix, note=note,
               total_bytes=sum(r['size'] for r in rows), files=rows)
    json.dump(idx, open(index_out, 'w'), indent=1, ensure_ascii=False); print('index', index_out, idx['total_bytes'], 'bytes')

if __name__ == '__main__': main()
