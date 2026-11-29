from pathlib import Path
import tempfile
import unittest

from scripts.editorial_links import BASE, SITE, LinkParser, new_tab, normalize_links, prepare
from scripts.verify_editorial_html import EditorialParser


class EditorialLinkTests(unittest.TestCase):
    def test_destinations_use_the_actual_site_not_a_hostname_prefix(self):
        page = BASE + 'activities/en/workshop/'
        for href in ['https://eventbrite.co.uk/e/123', 'http://example.org', SITE + '.evil.test/x', SITE + ':444' + BASE, SITE + '/another-project/']:
            self.assertTrue(new_tab(href, page), href)
        for href in ['#details', '?tag=CV', '../other/', BASE + 'articles/', SITE + ':443' + BASE + 'articles/', 'mailto:admin@example.org', 'tel:+441234']:
            self.assertFalse(new_tab(href, page), href)
        for lang in ['en', 'zh-hant']:
            self.assertTrue(new_tab(BASE + f'demos/my-next-step-{lang}.html', page))

    def test_body_registration_credits_and_internal_links(self):
        source = '''<article>中文 &amp; English
<a class="editorial-primary" href="https://eventbrite.co.uk/e/123?a=1&amp;b=2" rel="nofollow opener">Register</a>
<p><a href='https://example.org/source'>Source</a> <a href="/nottinghamshire-jobs/articles/" target="_blank">Back</a></p>
<a href="#details">Details</a><a href="mailto:editor@example.org">Email</a>
</article>'''
        revised = normalize_links(source, BASE + 'activities/en/workshop/')
        self.assertIn('rel="nofollow noopener noreferrer"', revised)
        self.assertIn('href="https://example.org/source" target="_blank"', revised)
        self.assertIn('<a href="/nottinghamshire-jobs/articles/">Back</a>', revised)
        self.assertIn('<a href="#details">Details</a><a href="mailto:editor@example.org">Email</a>', revised)
        self.assertIn('a=1&amp;b=2', revised)
        self.assertIn('中文 &amp; English', revised)
        self.assertEqual(normalize_links(revised, BASE), revised)
        checked = LinkParser(revised, BASE)
        checked.feed(revised)
        self.assertEqual(checked.errors, [])
        unchecked = LinkParser(source, BASE)
        unchecked.feed(source)
        self.assertEqual(len(unchecked.errors), 3)

    def test_other_markup_and_unsafe_content_are_not_sanitised(self):
        unsafe = '<script>const sample = "<a href=\'https://evil.test\'>";</script><a href="https://example.org" href="javascript:alert(1)">x</a>'
        self.assertEqual(normalize_links(unsafe, BASE), unsafe)
        parser = EditorialParser(BASE)
        parser.feed(unsafe)
        self.assertTrue(parser.finish())
        source = '<p>First\u2028second\r\n<a\n href="https://example.org/">中文</a></p>'
        revised = normalize_links(source, BASE)
        self.assertTrue(revised.startswith('<p>First\u2028second\r\n'))
        self.assertTrue(revised.endswith('>中文</a></p>'))
        self.assertIn('target="_blank"', revised)

    def test_only_generated_editorial_pages_are_changed(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for name in ['articles/index.html', 'activities/zh-hant/event/index.html', 'support.html', 'jobs.csv']:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text('<a href="https://example.org">Go</a>', encoding='utf-8')
            self.assertEqual(prepare(root), 2)
            self.assertEqual(prepare(root), 0)
            self.assertNotIn('target=', (root / 'support.html').read_text())
            self.assertNotIn('target=', (root / 'jobs.csv').read_text())


if __name__ == '__main__':
    unittest.main()
