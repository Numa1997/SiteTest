"""Fig. 13 layout: compare two inventories written by tools/fig13/layout_inventory.cjs.

Usage: python3 tools/fig13/layout_diff.py BEFORE.json AFTER.json REPORT.md
Every item of BEFORE must be in AFTER (compared as multisets, so a moved item counts as present). Removed items are failures;
added items are listed. Text blocks are compared by hash; a text whose hash is gone is shown with the new text that starts the
same way, side by side. Exit code 1 if anything was removed. Written 3 December 2026 (notes/fig13/layout/).
"""
import json
import sys
from collections import Counter

# the Cloudflare analytics beacon is added by the live server only; it is not part of the page
IGNORE_SCRIPTS = ('https://static.cloudflareinsights.com/',)


def key(kind, x):
    if kind == 'texts':
        return (x['tag'], '(live value)') if x['tag'] == 'output' else (x['tag'], x['hash'])
    if kind == 'scripts':
        return x if not x.startswith('inline:') else 'inline script'
    if isinstance(x, dict):
        return json.dumps(x, sort_keys=True, ensure_ascii=False)
    return x


def main(bpath, apath, rpath):
    b, a = json.load(open(bpath)), json.load(open(apath))
    kinds = ['sections', 'headings', 'figures', 'media', 'stations', 'films', 'inputs', 'buttons', 'links', 'ids',
             'eqTagsSource', 'scripts', 'styles', 'texts']
    lines = ['# Fig. 13 layout: inventory before and after', '',
             f'Before: {b["url"]} ({b["when"]}). After: {a["url"]} ({a["when"]}).', '',
             'Every item of the page before must be on the page after; a moved item counts as present (compared as multisets).',
             'An `<output>` holds a live reading (the clock t, a slider value): outputs are counted, their words not compared.', '',
             '| kind | before | after | removed | added |', '|---|---:|---:|---:|---:|']
    removed_all, detail = 0, []
    for k in kinds:
        bl = [x for x in b.get(k, []) if not (k == 'scripts' and x.startswith(IGNORE_SCRIPTS))]
        al = [x for x in a.get(k, []) if not (k == 'scripts' and x.startswith(IGNORE_SCRIPTS))]
        cb, ca = Counter(key(k, x) for x in bl), Counter(key(k, x) for x in al)
        rem, add = cb - ca, ca - cb
        removed_all += sum(rem.values())
        lines.append(f'| {k} | {len(bl)} | {len(al)} | {sum(rem.values())} | {sum(add.values())} |')
        if rem or add:
            detail.append(f'\n## {k}\n')
            heads_b = {key(k, x): x['head'] for x in bl} if k == 'texts' else {}
            heads_a = {key(k, x): x['head'] for x in al} if k == 'texts' else {}
            for item, n in rem.items():
                shown = heads_b.get(item, item)
                if k == 'texts':
                    twin = [heads_a[i] for i in add if i[0] == item[0] and heads_a[i][:25] == shown[:25]]
                    detail.append(f'- REMOVED ({n}×) `{item[0]}` "{shown}"' + (f' → rewritten as "{twin[0]}"' if twin else ''))
                else:
                    detail.append(f'- REMOVED ({n}×) {shown}')
            for item, n in add.items():
                detail.append(f'- added ({n}×) ' + (f'`{item[0]}` "{heads_a[item]}"' if k == 'texts' else str(item)))
    hb, ha = b.get('hooks', {}), a.get('hooks', {})
    for h in ('__fig13', '__fig13ratios'):
        miss = sorted(set(hb.get(h) or []) - set(ha.get(h) or []))
        lines.append(f'\nTest hook `window.{h}`: before {hb.get(h)}, after {ha.get(h)}; missing: {miss or "none"}.')
        removed_all += len(miss)
    lines.append(f'\nPage errors: before {len(b.get("errors", []))}, after {len(a.get("errors", []))}.')
    lines.append(f'\n**Result: {"FAIL, " + str(removed_all) + " items removed" if removed_all else "nothing removed"}.**')
    open(rpath, 'w').write('\n'.join(lines + detail) + '\n')
    print('\n'.join(lines[-1:]))
    return 1 if removed_all else 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:4]))
