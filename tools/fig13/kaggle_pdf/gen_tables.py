"""Write libtable.tex from notes/fig13/kaggle/survey.json (made by survey.py, which reads the code and runs nothing).
One row per library function: the scripts that call it and how often."""
import json, os, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..', '..')
S = json.load(open(os.path.join(ROOT, 'notes/fig13/kaggle/survey.json')))
VER = {'fill': 'repository module tools/fig13/eye_live/fill.py', 'phys': 'repository module tools/fig13/eye_live/phys.py', 'numba': '0.61.2 (logs)', 'numpy': '2.1.3 (logs)', 'python': '3.13.16 (logs)'}
short = {p: os.path.basename(p).replace('.py', '') for p in S}
lib = collections.defaultdict(lambda: collections.defaultdict(int))
for path, v in S.items():
    for name, n in v['calls'].items():
        if ':' in name: continue                         # builtin:, local:, method: are not library calls
        lib[name][short[path]] += n
tex = lambda s: s.replace('\\', '\\textbackslash{}').replace('_', '\\_').replace('&', '\\&').replace('#', '\\#')
groups = collections.defaultdict(list)
for name in sorted(lib): groups[name.split('.')[0]].append(name)
out = ['\\begin{small}', '\\begin{longtable}{@{}p{0.40\\linewidth}p{0.55\\linewidth}@{}}', '\\toprule',
       'Function & Called in (script: number of call sites)\\\\', '\\midrule', '\\endhead']
for g in sorted(groups):
    ver = tex(VER.get(g, 'standard library of Python 3.13.16' if g in
                  'json math os sys time threading zlib base64 hashlib urllib subprocess shutil datetime glob io contextlib traceback random struct'.split()
                  else 'not recorded in the logs'))
    out.append(f'\\multicolumn{{2}}{{@{{}}l}}{{\\textbf{{\\code{{{tex(g)}}}}}\\enspace\\textit{{{ver}}}}}\\\\[1pt]')
    for name in groups[g]:
        where = ', '.join(f'{tex(s)}: {n}' for s, n in sorted(lib[name].items()))
        out.append(f'\\code{{{tex(name).replace(".", ".\\allowbreak{}")}}} & {where}\\\\')
    out.append('\\addlinespace')
out += ['\\bottomrule', '\\end{longtable}', '\\end{small}']
open(os.path.join(HERE, 'libtable.tex'), 'w').write('\n'.join(out) + '\n')
print(len(lib), 'library functions in', len(groups), 'libraries')
