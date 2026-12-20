#!/usr/bin/env python3
"""German and Arabic tables for the Fig. 13 story page and its eight subpages (20 December 2026).
Before the split one table held every piece of the page (i18n/<lang>/simulations__momentum-spirographs.html.json). Each page of the split has its
own table now; this seeds each from the pool of the old table (a git revision, default the commit the split started from) and the pages' own
tables, keeping only the pieces a page has today and whose English is unchanged, and prints what is still untranslated (--todo writes it as JSON).
Run it after story_build.py whenever the split changes; then store the missing pieces with tools/i18n/fill.py.
Usage: python3 tools/fig13/story/i18n_split.py [--todo] [revision]"""
import json, os, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'i18n'))
import build as B
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n_new_pieces as NEW
args = [a for a in sys.argv[1:] if not a.startswith('--')]
REV = args[0] if args else '4ad9e1f'
SERVED = ['simulations/momentum-spirographs.html'] + ['simulations/fig13/%s.html' % n for n in ('working-i', 'working-ii', 'working-iii', 'working-iv', 'working-v', 'working-vi', 'computing', 'data-log')]
files = dict((s, p) for p, s in B.PAGES)
todo = {}
for lang in B.LANGS:
    old = json.loads(subprocess.run(['git', 'show', '%s:i18n/%s/simulations__momentum-spirographs.html.json' % (REV, lang)], cwd=ROOT, capture_output=True, text=True, check=True).stdout)
    for served in SERVED:
        path, own = B.table(lang, served)
        pool = dict(old); pool.update(own)
        src = open(os.path.join(ROOT, files[served]), encoding='utf-8').read()
        pieces, attrs = B.cut(src, True)
        new, miss = {}, []
        eng = {B.norm(e['src']): e['tr'] for e in pool.values() if e.get('tr')}      # English -> translation, for the titles inside new pieces
        for x in [p[2] for p in pieces] + [a[3] for a in attrs]:
            k = B.key(x); e = pool.get(k)
            if e and B.norm(e.get('src', '')) == B.norm(x) and e.get('tr'): new[k] = e
            elif NEW.translate(B.norm(x), lang, eng): new[k] = {'src': B.norm(x), 'tr': NEW.translate(B.norm(x), lang, eng)}
            else: miss.append((k, B.norm(x)))
        if '--todo' not in sys.argv:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            json.dump(dict(sorted(new.items())), open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        todo.setdefault(lang, {})[served] = dict(miss)
        print('%s %-48s %5d pieces kept, %3d still to translate' % (lang, served, len(new), len(miss)))
if '--todo' in sys.argv: print(json.dumps(todo, ensure_ascii=False, indent=1))
