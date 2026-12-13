"""Split the Fig. 13 pieces German or Arabic still lacks into batches for translators, with tags and maths masked.
    I18N_FIG13=1 python3 tools/i18n/build.py --todo de > todo.json
    python3 notes/fig13/i18n/full/batches.py todo.json <dir> [words per batch]
Writes <dir>/bNN.json = {"page": served, "items": {key: masked English}} and <dir>/masks.json = {key: [original segments]}.
A mask is a token like ⟪3 b⟫, ⟪4 /b⟫ or ⟪5 m⟫ (tag name or m for maths); translators keep every token, in the same order."""
import json, os, re, sys
TOK = re.compile(r'(\\\(.*?\\\)|\\\[.*?\\\]|\$\$.*?\$\$|</?[A-Za-z][^>]*>)', re.S)
def mask(s):
    segs = []
    def rep(m):
        x = m.group(0); segs.append(x)
        name = 'm' if x[0] in '\\$' else re.match(r'</?[A-Za-z0-9]+', x).group(0)[1:]
        return f'⟪{len(segs)} {name}⟫'
    return TOK.sub(rep, s), segs
def words(s): return len(re.sub(r'⟪[^⟫]*⟫', ' ', s).split())
if __name__ == '__main__':
    todo = json.load(open(sys.argv[1], encoding='utf-8')); out = sys.argv[2]; per = int(sys.argv[3]) if len(sys.argv) > 3 else 9000
    os.makedirs(out, exist_ok=True); masks = {}; batches = []; cur = None
    for page, items in todo.items():
        if page in ('strings', 'walk') or not items: continue
        main = page.endswith('momentum-spirographs.html')
        for k, s in items.items():
            assert '⟪' not in s and '⟫' not in s, k
            m, segs = mask(s); masks[page + '|' + k] = segs
            if cur is None or cur['page'] != page and main or (main and cur['w'] + words(m) > per):
                if cur is None or cur['w'] > 0 and (main or cur['page'].endswith('momentum-spirographs.html')): cur = {'page': page, 'items': {}, 'w': 0, 'pages': {}}; batches.append(cur)
            cur['pages'].setdefault(page, {})[k] = m; cur['w'] += words(m)
    for i, b in enumerate(batches, 1):
        json.dump({'words': b['w'], 'pages': b['pages']}, open(os.path.join(out, f'b{i:02d}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'b{i:02d}', b['w'], 'words', sum(len(v) for v in b['pages'].values()), 'pieces', list(b['pages'])[:3])
    json.dump(masks, open(os.path.join(out, 'masks.json'), 'w', encoding='utf-8'), ensure_ascii=False)
