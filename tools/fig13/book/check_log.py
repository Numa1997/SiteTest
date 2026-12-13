#!/usr/bin/env python3
"""Read a LuaLaTeX log and fail on what would show as a defect on the page: an error, a glyph the font lacks (it would be
missing from the page), or a line wider than the text block by more than 1 pt (it would run into the margin).
    python3 tools/fig13/book/check_log.py main.log"""
import re, sys
log = open(sys.argv[1], encoding='utf8', errors='replace').read()
errors = re.findall(r'^! .*', log, flags=re.M)
missing = sorted(set(re.findall(r'Missing character: There is no (.) \(U\+([0-9A-F]+)\)', log)))
over = [(float(w), m) for m in re.finditer(r'Overfull \\hbox \(([\d.]+)pt too wide\)[^\n]*', log) for w in [m.group(1)] if float(w) > 1.0]
print('errors %d, missing glyphs %d, lines over the margin by > 1 pt: %d' % (len(errors), len(missing), len(over)))
for e in errors[:10]: print('  ', e)
for c, u in missing: print('   missing U+%s %s' % (u, c))
for w, m in over[:40]: print('   %s' % m.group(0))
shr = [(float(a) and float(b) / float(a), a, b, ln, pg) for a, b, ln, pg in
       re.findall(r'FITMATH shrink: ([\d.]+)pt to ([\d.]+)pt at (\S+) page (\S+)', log)]
print('displays shrunk to fit the line: %d (smallest scale %.2f)' % (len(shr), min([x[0] for x in shr] or [1])))
for f, a, b, ln, pg in sorted(shr)[:60]: print('   scale %.2f  page %s  (%s pt to %s pt)' % (f, pg, a, b))
pages = re.search(r'Output written on .*\((\d+) pages', log)
print('pages:', pages.group(1) if pages else '?')
small = [x for x in shr if x[0] < 0.75]
if small: print('displays shrunk below 0.75 (too small to read): %d' % len(small))
sys.exit(1 if errors or missing or over or small else 0)
