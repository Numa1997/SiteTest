"""27 December 2026: the Fig. 11 note in Numa's voice. Run once from the repository root.
NEW replaces a translatable piece of the note (index among the note's pieces), PRE puts sentences at its start, SUF at its end,
SUB replaces numbers inside it, BEFORE puts new paragraphs before its element. Each entry carries English, German and Arabic."""
import sys, json
sys.path.insert(0, 'tools/i18n'); import build as B
P = 'public/simulations/pendulum-control.html'
J = 'i18n/%s/simulations__pendulum-control.html.json'
NEW, PRE, SUF, SUB, BEFORE = {}, {}, {}, {}, {}
exec(open('notes/fig11/voice_en_de_ar.py', encoding='utf-8').read())

src = open(P, encoding='utf-8').read()
pieces, _ = B.cut(src, False)
a, b = src.index('<article class="paper"'), src.rindex('</article>')
n = [p for p in pieces if a <= int(p[0]) < b]
assert len(n) == 224, len(n)
tab = {l: json.load(open(J % l, encoding='utf-8')) for l in ('de', 'ar')}

def entry(lang, en, tr):
    tab[lang][B.key(en)] = {'src': B.norm(en), 'tr': tr}

for i in sorted(set(NEW) | set(PRE) | set(SUF) | set(SUB) | set(BEFORE), reverse=True):
    x, y = int(n[i][0]), int(n[i][1])
    old = src[x:y]
    en = old
    tr = {l: tab[l][B.key(old)]['tr'] for l in ('de', 'ar')} if i not in NEW else {}
    if i in NEW:
        en, tr['de'], tr['ar'] = NEW[i]
    for o, new, ar_o in [(s[0], s[1], None) for s in SUB.get(i, [])]:
        assert o in en, (i, o)
        en = en.replace(o, new)
        for l in tr:
            oo, nn = (LOC[l].get(o, o), LOC[l].get(new, new))
            assert oo in tr[l], (i, l, oo)
            tr[l] = tr[l].replace(oo, nn)
    if i in PRE:
        en = PRE[i][0] + ' ' + en
        tr['de'], tr['ar'] = PRE[i][1] + ' ' + tr['de'], PRE[i][2] + ' ' + tr['ar']
    if i in SUF:
        en = en + ' ' + SUF[i][0]
        tr['de'], tr['ar'] = tr['de'] + ' ' + SUF[i][1], tr['ar'] + ' ' + SUF[i][2]
    if en != old:
        for l in tr:
            entry(l, en, tr[l])
    src = src[:x] + en + src[y:]
    if i in BEFORE:
        start = src.rfind('<p', 0, x)
        src = src[:start] + ''.join('<p>%s</p>' % t[0] for t in BEFORE[i]) + src[start:]
        for t in BEFORE[i]:
            entry('de', t[0], t[1]); entry('ar', t[0], t[2])

open(P, 'w', encoding='utf-8').write(src)
for l in tab:
    json.dump(tab[l], open(J % l, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
