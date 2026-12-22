"""Search the hand-maintained directory without maintaining a second index."""
import argparse
from pathlib import Path
import re


def links(root, query):
    seen = set()
    for page in sorted(root.glob('*.md')):
        for line in page.read_text(encoding='utf-8').splitlines():
            for label, url in re.findall(r'\[([^]]+)\]\(([^)]+)\)', line):
                if url not in seen and query.casefold() in (label + ' ' + url).casefold():
                    seen.add(url)
                    yield f'{label}: {url}'


if __name__ == '__main__':
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('query')
    matches = list(links(Path(__file__).resolve().parent, args.parse_args().query))
    print('\n'.join(matches) or 'No directory entry. Check the owning project before building.')
