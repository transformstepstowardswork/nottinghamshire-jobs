"""Install and inspect synthetic columnist content in CI only, never production."""
import json
from pathlib import Path
import re
import sys

import yaml
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from test_columnists import columnist, contribution


def prepare():
    authors = [columnist(), columnist('other-writer'), columnist('empty-writer'), columnist('unreleased', False)]
    authors[0]['profile_image'] = '/nottinghamshire-jobs/media/images/example.png'
    authors[0]['image_approved'] = True
    for local in authors[0]['locales'].values(): local['image_alt'] = 'Synthetic approved portrait'
    # Preserve real registered authors so existing contributed articles remain valid.
    registry = Path('_data/columnists.json')
    existing = json.loads(registry.read_text(encoding='utf-8'))
    if {author['id'] for author in existing} & {author['id'] for author in authors}:
        raise ValueError('Synthetic columnist IDs collide with the existing registry')
    registry.write_text(json.dumps(existing + authors, ensure_ascii=False), encoding='utf-8')
    for locale, collection in [('en', '_articles_en'), ('zh-Hant', '_articles_zh')]:
        for i in range(14):
            fields = contribution(locale)
            fields.update(title=f'Columnist fixture {locale} {i:02}', date=f'2026-11-{i+1:02}')
            Path(collection, f'columnist-fixture-{i:02}.md').write_text(
                '---\n' + yaml.safe_dump(fields, allow_unicode=True) + '---\n\n原文 typo 😀\n\nSecond paragraph.\n', encoding='utf-8')
        fields = contribution(locale); fields['author_id'] = 'other-writer'; fields['title'] = 'Other writer exclusive'
        Path(collection, 'columnist-other.md').write_text('---\n' + yaml.safe_dump(fields) + '---\nOther writer body.\n', encoding='utf-8')


def check():
    root = Path('_site')
    for locale, route, other_route in [('en', 'articles/columnists', 'articles/zh-hant/columnists'),
                                       ('zh-Hant', 'articles/zh-hant/columnists', 'articles/columnists')]:
        profile = (root / route / 'fixture-writer/index.html').read_text(encoding='utf-8')
        author = columnist()
        assert author['locales'][locale]['biography'] in profile
        assert profile.count('data-entry ') == 14, 'All articles must be statically readable without JS'
        assert 'Other writer exclusive' not in profile
        assert f'Columnist fixture {"en" if locale != "en" else "zh-Hant"}' not in profile
        assert profile.index(f'Columnist fixture {locale} 13') < profile.index(f'Columnist fixture {locale} 00')
        assert 'data-language-page' in profile
        assert f'href="/nottinghamshire-jobs/{other_route}/fixture-writer/"' in profile
        assert 'class="editorial-pagination"' in profile
        archive = 'articles/index.html' if locale == 'en' else 'articles/zh-hant/index.html'
        listing = (root / archive).read_text(encoding='utf-8')
        target = f'href="/nottinghamshire-jobs/{route}/fixture-writer/"'
        assert target in listing and 'Original supplied credit' in listing
        detail_route = 'en' if locale == 'en' else 'zh-hant'
        detail = (root / f'articles/{detail_route}/columnist-fixture-00/index.html').read_text(encoding='utf-8')
        assert target in detail and 'Original supplied credit' in detail
        assert 'href="https://example.org/post" target="_blank" rel="noopener noreferrer"' in detail
        assert ('adapted from the original Chinese' if locale == 'en' else '中文內容保留原文，未經修改') in detail
        assert '原文 typo 😀' in detail
        directory = (root / route / 'index.html').read_text(encoding='utf-8')
        assert '14 ' in directory and 'unreleased' not in directory
        empty = (root / route / 'empty-writer/index.html').read_text(encoding='utf-8')
        assert ('once published' if locale == 'en' else '刊登後') in empty
        assert not (root / route / 'unreleased').exists()
    # A populated registry must never supply authorship or links to legacy entries.
    legacy = (root / 'articles/en/sample-2/index.html').read_text(encoding='utf-8')
    assert '<span>By Alex &lt;Writer&gt; &amp; Co</span>' in legacy
    for name in ('untagged', 'blank-credit', 'url-only'):
        html = (root / f'articles/en/{name}/index.html').read_text(encoding='utf-8')
        assert 'class="article-credit"' not in html, f'Invented legacy authorship: {name}'
    archive = (root / 'articles/index.html').read_text(encoding='utf-8')
    legacy_cards = re.findall(r'<article\b[^>]*data-title="English synthetic sample".*?</article>', archive, re.S)
    assert legacy_cards, 'Legacy credited card fixture missing'
    for card in legacy_cards:
        assert 'By Alex &lt;Writer&gt; &amp; Co</p>' in card
        assert '/columnists/fixture-writer/' not in card, 'Legacy author acquired a columnist link'
    uncredited_cards = re.findall(r'<article\b[^>]*data-title="Untagged English fixture".*?</article>', archive, re.S)
    assert uncredited_cards, 'Legacy uncredited card fixture missing'
    assert all('class="article-credit"' not in card and 'data-author=""' in card for card in uncredited_cards)
    print('Static bilingual columnist profiles, automatic lists, credits, sources, approval and empty states verified.')


if __name__ == '__main__':
    {'prepare': prepare, 'check': check}[sys.argv[1]]()
