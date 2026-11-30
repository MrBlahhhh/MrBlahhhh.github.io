#!/usr/bin/env python3
"""Prevent private paths, scripts, repository links and reproduction sections in AOS pages."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import os
import re
import sys

PATH = re.compile(r'(?<![\w])(?:/home/|~/|/dev/shm(?:/|\b))', re.I)
SCRIPT = re.compile(r'(?<![\w.-])[\w.-]+\.(?:py|sh)(?![\w.-])', re.I)
REPRODUCTION = re.compile(r'\b(?:reproduc|rebuild)', re.I)


class Page(HTMLParser):
    def __init__(self, repository):
        super().__init__(convert_charrefs=True)
        self.owner, self.repo = (part.casefold() for part in repository.split('/', 1))
        self.ignored = 0
        self.text = []
        self.links = []
        self.heading = None
        self.headings = []

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.ignored += 1
            return
        if self.ignored:
            return
        if re.fullmatch(r'h[1-6]', tag):
            self.heading = []
        for key, value in attrs:
            if key == 'href' and value is not None:
                self.links.append(value)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.ignored = max(0, self.ignored - 1)
        elif not self.ignored and self.heading is not None and re.fullmatch(r'h[1-6]', tag):
            self.headings.append(''.join(self.heading))
            self.heading = None

    def handle_data(self, data):
        if not self.ignored:
            self.text.append(data)
            if self.heading is not None:
                self.heading.append(data)

    def violations(self):
        bad = []
        for heading in self.headings:
            if REPRODUCTION.search(heading):
                bad.append('reproduction heading')
        for value in (' '.join(self.text), ''.join(self.text), *self.links):
            decoded = unquote(value)
            if PATH.search(decoded):
                bad.append('private path')
            if SCRIPT.search(decoded):
                bad.append('script filename')
        for href in self.links:
            url = urlsplit(unquote(href))
            pieces = [p.casefold() for p in url.path.split('/') if p]
            if (url.hostname or '').casefold() in ('github.com', 'www.github.com') and pieces and pieces[0] == self.owner:
                if len(pieces) < 2 or pieces[1].removesuffix('.git') != self.repo:
                    bad.append('other account repository link')
        return sorted(set(bad))


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
    repository = os.environ.get('GITHUB_REPOSITORY', '')
    if repository.count('/') != 1 or not all(repository.split('/')):
        raise SystemExit('Set GITHUB_REPOSITORY to the Pages owner/repository before checking')
    paths = sorted(root.glob('135i-aos-v*-3d/**/*.html'))
    if not paths:
        raise SystemExit('No AOS pages found; refusing to publish without checking them')
    bad = []
    for path in paths:
        parser = Page(repository)
        parser.feed(path.read_text(encoding='utf-8'))
        bad.extend(f'{path}: {reason}' for reason in parser.violations())
    if bad:
        raise SystemExit('Public page check failed:\n' + '\n'.join(bad))
    print(f'Checked {len(paths)} AOS HTML pages for private text and links')


if __name__ == '__main__':
    main()
