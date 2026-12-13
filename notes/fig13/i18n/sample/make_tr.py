"""Turn the templates into fill.py input with the exact English maths, and check each entry as apply_review.py does.
    python3 notes/fig13/i18n/sample/make_tr.py <out dir>     writes tr_de.py and tr_ar.py there"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'i18n')); sys.argv = sys.argv[:2]
import build as B
sys.path.insert(0, HERE); from ch1_templates import DE, AR
_argv = sys.argv; sys.argv = ['x']; import apply_review as R; sys.argv = _argv
src = open(os.path.join(ROOT, 'public/simulations/momentum-spirographs.html'), encoding='utf-8').read()
pieces, attrs = B.cut(src); eng = {B.key(x): B.norm(x) for x in [p[2] for p in pieces] + [a[3] for a in attrs]}
out = sys.argv[1]; bad = 0
for lang, T in (('de', DE), ('ar', AR)):
    TR = {}
    for k, t in T.items():
        en = eng[k]; m = re.findall(r'\\\(.*?\\\)', en, flags=re.S)
        tr = re.sub(r'<(\d+)>', lambda g: m[int(g.group(1))], t)
        if len(set(re.findall(r'<(\d+)>', t))) != len(m): print(lang, k, 'uses', len(set(re.findall(r'<(\d+)>', t))), 'of', len(m), 'formulas'); bad += 1
        why = R.same(en, tr)
        if why: print(lang, k, 'differs in', why); bad += 1
        TR[k] = tr
    open(os.path.join(out, f'tr_{lang}.py'), 'w', encoding='utf-8').write('TR = ' + json.dumps(TR, ensure_ascii=False, indent=1) + '\n')
print('checked', len(DE) + len(AR), 'entries,', bad, 'problems')
