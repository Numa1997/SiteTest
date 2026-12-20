#!/usr/bin/env python3
"""Nothing lost (20 December 2026): the Fig. 13 page was split into the story page and eight subpages. This compares the page before the split
(a git revision, default the commit the split started from) with the pages now: every id and every block of text of the old page must be
on one of the new pages. A block is the text of a p, li, td, th, h1-h6, figcaption, summary or button. What the split itself rewrote (the
doors, the Derivations rows and the headings of the data log) is listed in EXPECTED and may differ.
Usage: python3 tools/fig13/shrink_lost.py [revision]"""
import re, subprocess, sys, pathlib
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parents[2]
REV = sys.argv[1] if len(sys.argv) > 1 else '4ad9e1f'
OLD = subprocess.run(['git', 'show', '%s:public/simulations/momentum-spirographs.html' % REV], cwd=ROOT, capture_output=True, text=True, check=True).stdout
NEW = ['momentum-spirographs.html'] + ['fig13/' + n + '.html' for n in ('working-i', 'working-ii', 'working-iii', 'working-iv', 'working-v', 'working-vi', 'computing', 'data-log')]
BLOCKS = {'p', 'li', 'td', 'th', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'figcaption', 'summary', 'button'}
# text the split rewrote on purpose: (start of the old block) -> why
EXPECTED = ('The story · Fig. 13 · six parts, 22 chapters and four appendices', 'Pictures, films and results are open; the algebra waits in folds',
            'All the algebra is written out. It sits inside the chapters', 'Open all the working',
            'The whole argument in plain words, from the machine', '3Understand I · Foundations', '4Derivations')   # the story's intro line and the contents panel, rewritten


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.blocks, self.stack, self.skip = set(), [], [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        if tag in ('script', 'style', 'svg'): self.skip += 1
        if tag in BLOCKS and not self.skip: self.stack.append([tag, []])

    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'svg'): self.skip = max(0, self.skip - 1)
        if tag in BLOCKS and self.stack and self.stack[-1][0] == tag:
            t = re.sub(r'\s+', ' ', ''.join(self.stack.pop()[1])).strip()
            if t: self.blocks.append(t)
            if self.stack: self.stack[-1][1].append(' ' + t + ' ')

    def handle_data(self, d):
        if self.stack and not self.skip: self.stack[-1][1].append(d)


def parse(t):
    p = P(); p.feed(t); return p


old = parse(OLD)
new_ids, new_blocks = set(), set()
for f in NEW:
    p = parse((ROOT / 'public/simulations' / f).read_text(encoding='utf8'))
    new_ids |= p.ids; new_blocks |= set(p.blocks)
lost_ids = sorted(i for i in old.ids if i not in new_ids)
lost = [b for b in dict.fromkeys(old.blocks) if b not in new_blocks and not b.startswith(EXPECTED)]
print('old page: %d ids, %d text blocks; new pages: %d ids, %d text blocks' % (len(old.ids), len(set(old.blocks)), len(new_ids), len(new_blocks)))
print('ids of the old page not found on any new page: %d' % len(lost_ids))
for i in lost_ids[:60]: print('  #' + i)
print('text blocks of the old page not found on any new page (apart from the rewritten ones): %d' % len(lost))
for b in lost[:60]: print('  ' + b[:140])
sys.exit(1 if lost_ids or lost else 0)
