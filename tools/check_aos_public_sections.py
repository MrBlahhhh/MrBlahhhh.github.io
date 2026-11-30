#!/usr/bin/env python3
"""Block AOS Pages deployment when reproduction sections appear in output."""
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

class Headings(HTMLParser):
    def __init__(self):
        super().__init__()
        self.heading = None
        self.bad = []
    def handle_starttag(self, tag, attrs):
        if re.fullmatch(r'h[1-6]', tag):
            self.heading = []
    def handle_data(self, data):
        if self.heading is not None:
            self.heading.append(data)
    def handle_endtag(self, tag):
        if re.fullmatch(r'h[1-6]', tag) and self.heading is not None:
            value = ' '.join(''.join(self.heading).split())
            if re.search(r'\breproduc|\brebuild', value, re.I):
                self.bad.append(value)
            self.heading = None

root = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
paths = sorted(root.glob('135i-aos-v*-3d/**/*.html'))
if not paths:
    raise SystemExit('No AOS pages found; refusing to publish without checking them')
bad = []
for path in paths:
    parser = Headings()
    parser.feed(path.read_text(encoding='utf-8'))
    bad.extend(f'{path}: {title}' for title in parser.bad)
if bad:
    raise SystemExit('Private reproduction sections found:\n' + '\n'.join(bad))
print(f'Checked {len(paths)} AOS HTML pages for reproduction sections')
