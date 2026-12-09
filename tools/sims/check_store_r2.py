"""Dry run of the store decision (organiser thread, 9 December 2026): for every simulation in tools/sims/registry.json, run
pipeline.main() up to the point where it picks a store, with run_r2 and run_repo replaced by stand-ins that only record which one was
picked. Nothing is computed, uploaded or written; the script proves that by hashing public/data before and after.
    python3 tools/sims/check_store_r2.py barton double_pendulum wave_interference2 coupled windpend spinners
Exit 0 only if every named simulation goes to the R2 store and public/data is unchanged."""
import hashlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path.insert(0, HERE)
def tree_hash(d):
    h = hashlib.sha256(); n = 0
    for base, dirs, files in sorted(os.walk(d)):
        dirs.sort()
        for f in sorted(files):
            p = os.path.join(base, f); h.update(p.encode()); h.update(open(p, 'rb').read()); n += 1
    return h.hexdigest(), n
import pipeline
picked = {}
pipeline.run_r2 = lambda a, sc, K: picked.__setitem__(a.sim, 'r2')
pipeline.run_repo = lambda a, sc, K: picked.__setitem__(a.sim, 'repo')
names = sys.argv[1:]
before = tree_hash(os.path.join(ROOT, 'public/data'))
for sim in names:
    sys.argv = ['pipeline.py', sim, '0' * 40]; pipeline.main()
after = tree_hash(os.path.join(ROOT, 'public/data'))
for sim in picked: print(f'{sim:20s} -> store {picked[sim]}')
print(f'public/data: {before[1]} files, tree SHA-256 {before[0][:16]} before, {after[0][:16]} after:', 'unchanged' if before == after else 'CHANGED')
ok = before == after and all(v == 'r2' for v in picked.values()) and set(picked) == set(names)
print('PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
