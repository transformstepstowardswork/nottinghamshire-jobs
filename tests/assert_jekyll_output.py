from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.verify_editorial_html import EditorialParser, ANALYTICS_SCRIPT

site = Path('_site')
for section in ('articles', 'activities'):
    for path in (site / section).rglob('*.html'):
        html = path.read_text(encoding='utf-8')
        parser = EditorialParser('/nottinghamshire-jobs/' + path.relative_to(site).as_posix())
        parser.feed(html)
        assert parser.finish() == [], path
        assert ANALYTICS_SCRIPT['src'] in parser.scripts, f'Analytics missing: {path}'
for name in ['app.js', 'jobs.csv', 'locale.js', 'styles.css', 'logo_wbg.jpg', 'manifest.webmanifest', 'icons/apple-touch-icon.png']:
    assert (site / name).read_bytes() == Path(name).read_bytes(), name
for name in ['index.html', 'support.html']:
    assert (site / name).read_bytes() == Path(name).read_bytes(), name
assert 'fetch(`jobs.csv?updated=' in (site / 'app.js').read_text(encoding='utf-8')
assert 'https://docs.google.com/forms/d/e/1FAIpQLSdNvpfdxKyYjFht-jtmrJQWefQim73-8gIyjxbJ3rtxWtCBLg/viewform?pli=1' in (site / 'support.html').read_text(encoding='utf-8')
en = (site / 'articles/index.html').read_text(encoding='utf-8')
zh = (site / 'articles/zh-hant/index.html').read_text(encoding='utf-8')
assert 'English synthetic sample' in en and '中文測試文章' not in en
assert '中文測試文章' in zh and 'English synthetic sample' not in zh
assert '/nottinghamshire-jobs/articles/en/sample/' in en
article = (site / 'articles/en/sample/index.html').read_text(encoding='utf-8')
chinese = (site / 'articles/zh-hant/sample/index.html').read_text(encoding='utf-8')
activity = (site / 'activities/en/sample/index.html').read_text(encoding='utf-8')
assert '<html lang="zh-Hant"' in chinese
assert '/nottinghamshire-jobs/articles/zh-hant/' in chinese
assert 'Sample heading' in article and 'https://example.org/' in article
for html, author_label, source_label in [(article, 'By ', 'Source: '), (chinese, '作者：', '來源：')]:
    assert author_label + 'Alex &lt;Writer&gt; &amp; Co' in html
    assert source_label in html
    assert 'href="https://example.org/credits?from=article&amp;lang=en"' in html
    assert '>Career &lt;Notes&gt; &amp; Advice</a>' in html
    assert '<Writer>' not in html and '<Notes>' not in html
    assert html.index('class="article-credit"') < html.index('class="lede"')
for html, label in [(en, 'By '), (zh, '作者：')]:
    assert label + 'Alex &lt;Writer&gt; &amp; Co' in html
    assert 'example.org/credits' not in html, 'Source link belongs on the article, not its archive card'
assert 'class="article-credit"' not in (site / 'articles/en/untagged/index.html').read_text(encoding='utf-8')
assert 'class="article-credit"' not in activity
assert 'href="javascript:' not in article.lower(), 'Unsafe Markdown link survived rendering'
assert '<script>alert' not in article.lower(), 'Raw script survived rendering'
assert 'alt="Inline example"' in article
assert 'href="javascript:' not in activity.lower()
assert 'Sample image' in article and '/nottinghamshire-jobs/media/images/example.png' in article
assert (site / 'media/images/example.png').read_bytes() == Path('icons/apple-touch-icon.png').read_bytes()
assert not (site / 'tests').exists()
print('Jekyll collections, safe links, language isolation and protected assets verified.')
