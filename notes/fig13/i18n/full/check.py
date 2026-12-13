"""Check a translator's output for one batch, or assemble all batches for fill.py.
    python3 notes/fig13/i18n/full/check.py <dir> <lang> NN        check <dir>/out/<lang>_bNN_*.json against <dir>/bNN.json
    python3 notes/fig13/i18n/full/check.py <dir> <lang> --assemble write <dir>/tr/<lang>/<page with / as __>.py (TR = {key: tr})
Output parts are JSON objects {key: masked translation}; tokens ⟪n …⟫ must all be kept, in order. Unmasked entries must pass
apply_review.same (tags, maths in order, numbers, markers, edge spaces)."""
import glob, json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'i18n')); _a = sys.argv; sys.argv = ['x']; import apply_review as R; sys.argv = _a
d, lang, which = sys.argv[1], sys.argv[2], sys.argv[3]
masks = json.load(open(os.path.join(d, 'masks.json'), encoding='utf-8'))
def unmask(page, k, t):
    segs = masks[page + '|' + k]; got = [int(n) for n in re.findall(r'⟪(\d+)[^⟫]*⟫', t)]
    if got != list(range(1, len(segs) + 1)): return None, f'tokens {got} expected 1..{len(segs)}'
    return re.sub(r'⟪(\d+)[^⟫]*⟫', lambda m: segs[int(m.group(1)) - 1], t), None
def english(page, k, m): return re.sub(r'⟪(\d+)[^⟫]*⟫', lambda g: masks[page + '|' + k][int(g.group(1)) - 1], m)
def load(n):
    out = {}
    for f in sorted(glob.glob(os.path.join(d, 'out', f'{lang}_b{n}_*.json'))): out.update(json.load(open(f, encoding='utf-8')))
    return out
def check(n):
    b = json.load(open(os.path.join(d, f'b{n}.json'), encoding='utf-8')); out = load(n); bad = []; done = {}
    for page, items in b['pages'].items():
        for k, m in items.items():
            if k not in out or not str(out[k]).strip(): bad.append((k, 'missing')); continue
            tr, why = unmask(page, k, out[k])
            if why: bad.append((k, why)); continue
            w = R.same(english(page, k, m), tr)
            if w: bad.append((k, 'differs in ' + ', '.join(w)))
            else: done.setdefault(page, {})[k] = tr
    return b, bad, done
if which == '--assemble':
    allp = {}
    for f in sorted(glob.glob(os.path.join(d, 'b??.json'))):
        n = os.path.basename(f)[1:3]; _, bad, done = check(n)
        print(f'b{n}', sum(len(v) for v in done.values()), 'ok,', len(bad), 'problems')
        for p, v in done.items(): allp.setdefault(p, {}).update(v)
    os.makedirs(os.path.join(d, 'tr', lang), exist_ok=True)
    for p, v in allp.items():
        open(os.path.join(d, 'tr', lang, p.replace('/', '__') + '.py'), 'w', encoding='utf-8').write('TR = ' + json.dumps(v, ensure_ascii=False, indent=1) + '\n')
else:
    b, bad, done = check(which)
    total = sum(len(v) for v in b['pages'].values())
    print(f'{lang} b{which}: {total - len(bad)} of {total} pass;', len(bad), 'problems')
    for k, why in bad[:60]: print(' ', k, why)
