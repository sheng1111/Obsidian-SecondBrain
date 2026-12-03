#!/usr/bin/env python3
"""List links and material to inspect in Markdown captures without fetching them."""

from __future__ import annotations

import argparse
from html import unescape
import json
from pathlib import Path
import re
import sys


INLINE_IMAGE = re.compile(
    r'!\[[^\]\n]*\]\(\s*(?:<([^>\n]+)>|((?:\\.|[^()\s\\]|\([^()\n]*\))+))'
    r'(?:\s+["\'][^\n]*?["\'])?\s*\)'
)
REFERENCE_IMAGE = re.compile(r'!\[([^\]\n]+)\]\[([^\]\n]*)\]')
REFERENCE_TARGET = re.compile(r'(?m)^ {0,3}\[([^\]\n]+)\]:\s*(?:<([^>\n]+)>|(\S+))')
WIKI_EMBED = re.compile(r'!\[\[([^\]|\n]+)(?:\|[^\]\n]*)?\]\]')
HTML_MEDIA = re.compile(
    r'<(?:img|video|source|audio|iframe)\b[^>]*?\bsrc\s*=\s*["\']([^"\']+)["\']',
    re.IGNORECASE,
)
URL = re.compile(r'https?://[^\s<>\[\]"\'()]+')
ESCAPE = re.compile(r'\\([\\_~*()[\]<>])')
FENCE = re.compile(r'(?ms)^ {0,3}(\x60{3,}|~{3,})[^\n]*\n.*?^ {0,3}\1[ \t]*(?:\n|$)')


def clean(value: str) -> str:
    return unescape(ESCAPE.sub(r'\1', value.strip()))


def describe(path: Path, root: Path) -> dict:
    text = FENCE.sub('', path.read_text(encoding='utf-8-sig'))
    references = {
        label.casefold(): clean(wrapped or bare)
        for label, wrapped, bare in REFERENCE_TARGET.findall(text)
    }
    media = {clean(wrapped or bare) for wrapped, bare in INLINE_IMAGE.findall(text)}
    media.update(
        references.get((reference or label).casefold(), '')
        for label, reference in REFERENCE_IMAGE.findall(text)
    )
    media.update(clean(target) for target in WIKI_EMBED.findall(text))
    media.update(clean(target) for target in HTML_MEDIA.findall(text))
    media.discard('')
    links = {clean(value).rstrip('.,;!?。；，！？') for value in URL.findall(text)}
    # A bare URL match can be a prefix of a parenthesized media destination.
    links = {link for link in links if not any(link == asset or asset.startswith(link + '(') for asset in media)}
    display = path.relative_to(root) if path.is_relative_to(root) else path
    return {
        'capture': display.as_posix(),
        'links': sorted(links),
        'embeds': sorted(media),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scopes', nargs='+', type=Path, metavar='FILE_OR_FOLDER')
    args = parser.parse_args()
    paths = set()
    for scope in args.scopes:
        if not scope.exists():
            parser.error(f'Scope does not exist: {scope}')
        if scope.is_dir():
            paths.update(path.resolve() for path in scope.rglob('*.md') if path.is_file())
        elif scope.suffix.lower() == '.md':
            paths.add(scope.resolve())
        else:
            parser.error(f'Expected a Markdown capture: {scope}')
    sys.stdout.reconfigure(encoding='utf-8')
    print(json.dumps([describe(path, Path.cwd()) for path in sorted(paths)], indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
