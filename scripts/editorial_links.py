"""Set link destinations in generated editorial HTML before verification/upload."""
import argparse
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

SITE = 'https://transformstepstowardswork.github.io'
BASE = '/nottinghamshire-jobs/'
WALKTHROUGHS = {BASE + 'demos/my-next-step-en.html', BASE + 'demos/my-next-step-zh-hant.html'}


def new_tab(href, page_path):
    """External HTTP(S) links and the owner's walkthrough exception use a new tab."""
    try:
        url = urlsplit(urljoin(SITE + page_path, href))
        if url.scheme.lower() not in {'http', 'https'}:
            return False
        origin = (url.scheme.lower(), url.hostname, url.port or (443 if url.scheme.lower() == 'https' else 80))
        internal = origin == ('https', 'transformstepstowardswork.github.io', 443) and url.path.startswith(BASE)
        return not internal or url.path in WALKTHROUGHS
    except ValueError:
        return False  # The existing URL verifier reports malformed URLs.


class LinkParser(HTMLParser):
    def __init__(self, text, page_path):
        super().__init__(convert_charrefs=True)
        self.text, self.page_path, self.edits, self.errors = text, page_path, [], []
        self.lines = [0] + [index + 1 for index, char in enumerate(text) if char == '\n']

    def handle_starttag(self, tag, attrs):
        if tag != 'a' or not dict(attrs).get('href'):
            return
        names = [name for name, _ in attrs]
        if len(names) != len(set(names)):
            return  # Preserve duplicate attributes for the safety verifier to reject.
        fields = dict(attrs)
        rel = (fields.get('rel') or '').lower().split()
        separate = new_tab(fields['href'], self.page_path)
        correct = (fields.get('target') == '_blank' and {'noopener', 'noreferrer'} <= set(rel) and 'opener' not in rel) if separate else fields.get('target') in (None, '_self')
        if correct:
            return
        self.errors.append(f'{self.getpos()[0]}: link must open in {"a new" if separate else "the same"} tab: {fields["href"]}')
        updated = [(name, value) for name, value in attrs if name != 'target' and (name != 'rel' or not separate)]
        if separate:
            rel = list(dict.fromkeys(token for token in rel if token != 'opener'))
            rel.extend(token for token in ['noopener', 'noreferrer'] if token not in rel)
            updated.extend([('target', '_blank'), ('rel', ' '.join(rel))])
        raw = self.get_starttag_text()
        replacement = '<a' + ''.join(' ' + name + ('' if value is None else '="' + escape(value, quote=True) + '"') for name, value in updated) + ('/>' if raw.endswith('/>') else '>')
        line, column = self.getpos()
        start = self.lines[line - 1] + column
        self.edits.append((start, start + len(raw), replacement))


def normalize_links(text, page_path):
    parser = LinkParser(text, page_path)
    parser.feed(text)
    for start, end, replacement in reversed(parser.edits):
        text = text[:start] + replacement + text[end:]
    return text


def prepare(site):
    count = 0
    for section in ['articles', 'activities']:
        for path in (site / section).rglob('*.html'):
            original = path.read_bytes().decode('utf-8')
            revised = normalize_links(original, BASE + path.relative_to(site).as_posix())
            if revised != original:
                path.write_bytes(revised.encode('utf-8'))
                count += 1
    return count


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('site', type=Path)
    print(f'Prepared link destinations on {prepare(cli.parse_args().site)} editorial pages.')
