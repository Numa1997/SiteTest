#!/usr/bin/env python3
"""Reads (never runs) the scripts of the Fig. 13 Kaggle runs and lists, per script, the libraries it imports, the functions it
defines and every library function or method it calls. Static reading with Python's ast module: no script is imported or executed.
    python3 tools/fig13/kaggle_pdf/survey.py OUT.json
The scripts are the pinned ones (notes/fig13/kaggle/pins.md); for a script pinned at several commits the latest pin is read and the
calls the earlier pins add or lack are listed under 'by_commit'."""
import ast, builtins, json, subprocess, sys
PINS = {'tools/fig13/kaggle_fractal.py': ['df16bf76'], 'tools/fig13/kaggle_ratio_study.py': ['0da7bb01', 'b82516d0', 'eb27b0b2'],
        'tools/fig13/kaggle_fractal_time.py': ['7f0d7014'],
        'tools/fig13/kaggle_fractal_deep.py': ['65cd5c88', '4c6c5560', 'd31ed5bb', '0aefb179', 'e0c0fcec', 'fe597ef8', '17db60ba', '4b31e0d2',
                                               'b9fe83a3', 'c354d209', 'd89b5098', '48086452', 'c1138052'],
        'tools/fig13/kaggle_sweep.py': ['53d7dbc8', '78d28011', '355fd6a6', '816630b2'], 'tools/fig13/merge_full_tails.py': ['ee7e74aa'],
        'tools/fig13/eye_time/kaggle_eyetime.py': ['e7844c6c'], 'tools/fig13/eye_live/kaggle_watch.py': ['1eb90fad'],
        'tools/fig13/eye_live/kaggle_fill.py': ['1b6fe7ac'], 'tools/fig13/kaggle_topology.py': ['b76d7661'],
        'tools/fig13/kaggle_control.py': ['18328e71'], 'tools/fig13/kaggle_islands_film_data.py': ['17a97586'],
        'tools/fig13/film_combined_data.py': ['5e3487c1'], 'tools/fig13/film_data_refresh.py': ['8b73002b']}

def dotted(n):
    if isinstance(n, ast.Name): return n.id
    if isinstance(n, ast.Attribute):
        b = dotted(n.value); return b + '.' + n.attr if b else None
    return None

def read(src):
    t = ast.parse(src); alias = {}; imports = set(); defs = {}; calls = {}
    for n in ast.walk(t):
        if isinstance(n, ast.Import):
            for a in n.names: alias[a.asname or a.name.split('.')[0]] = a.name if a.asname else a.name.split('.')[0]; imports.add(a.name)
        elif isinstance(n, ast.ImportFrom) and n.module:
            for a in n.names: alias[a.asname or a.name] = n.module + '.' + a.name; imports.add(n.module + '.' + a.name)
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            decs = [dotted(d.func if isinstance(d, ast.Call) else d) or '' for d in n.decorator_list]
            defs[n.name] = dict(line=n.lineno, decorators=decs, doc=(ast.get_docstring(n) or '').split('\n')[0])
    for n in ast.walk(t):
        if isinstance(n, ast.Call):
            f = n.func; name = dotted(f)
            if isinstance(f, ast.Subscript): name = dotted(f.value)            # kernel[grid, block](...) launches
            if not name: continue
            head = name.split('.')[0]
            if head in alias: name = alias[head] + name[len(head):]
            elif '.' in name: name = 'method:' + name.split('.')[-1]           # a method of an object (array, file, thread)
            elif hasattr(builtins, head): name = 'builtin:' + name
            else: name = 'local:' + name                                       # a function of the script, a lambda or a kernel
            calls[name] = calls.get(name, 0) + 1
    return dict(imports=sorted(imports), defined=defs, calls=dict(sorted(calls.items())))

out = {}
for path, cs in PINS.items():
    per = {c: read(subprocess.run(['git', 'show', f'{c}:{path}'], capture_output=True, text=True, check=True).stdout) for c in cs}
    last = per[cs[-1]]; by = {}
    for c in cs[:-1]:
        a, b = set(per[c]['calls']), set(last['calls'])
        if a != b: by[c] = dict(only_here=sorted(a - b), missing_here=sorted(b - a))
    out[path] = dict(commit=cs[-1], **last, by_commit=by)
json.dump(out, open(sys.argv[1], 'w'), indent=1)
libs = sorted({c.split('.')[0] for s in out.values() for c in s['calls'] if not c.startswith(('local:', 'method:', 'builtin:'))})
print(len(out), 'scripts; libraries called:', libs)
