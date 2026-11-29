import unittest
from scripts.verify_editorial_html import EditorialParser, ANALYTICS_SCRIPT

HEAD = '<!doctype html><html><head><script src="/nottinghamshire-jobs/locale.js" defer></script></head><body>'
TAIL = '</body></html>'
BEACON = '<script type=\'module\' src=\'https://static.cloudflareinsights.com/beacon.min.js\' data-cf-beacon=\'{"token": "cf190a01d4624debbc4128a92c9a0d2f"}\'></script>'


def errors(fragment):
    parser = EditorialParser('/nottinghamshire-jobs/articles/en/sample/')
    parser.feed(HEAD + fragment + TAIL)
    return parser.finish()


class EditorialSafetyTests(unittest.TestCase):
    def test_exact_async_analytics_is_allowed_without_expanding_script_access(self):
        parser = EditorialParser('/nottinghamshire-jobs/articles/')
        attrs = ' '.join(f'{key}=\'{value}\'' for key, value in ANALYTICS_SCRIPT.items())
        parser.feed(HEAD + '<script async ' + attrs + '></script>' + TAIL)
        self.assertEqual(parser.finish(), [])

    def test_editorial_controls_and_responsive_images_remain_passive(self):
        parser = EditorialParser('/nottinghamshire-jobs/articles/')
        parser.feed(HEAD + '<label for="search">Search</label><input id="search" type="search" autocomplete="off"><button type="button">Reset</button><select><option value="CV">CV</option></select><details><summary>Contents</summary><p>Headings</p></details><img src="/nottinghamshire-jobs/media/images/flyer.jpg" alt="Flyer" width="1600" height="800" loading="lazy" decoding="async" srcset="/nottinghamshire-jobs/media/images/generated/small.webp 400w, /nottinghamshire-jobs/media/images/flyer.jpg 1600w" sizes="100vw">' + TAIL)
        self.assertEqual(parser.finish(), [])
        for source in ['javascript:alert(1) 400w', 'https://evil.test/x.png 400w', '/nottinghamshire-jobs/media/images/x.png 0w']:
            parser = EditorialParser('/nottinghamshire-jobs/articles/')
            parser.feed(HEAD + '<img src="/nottinghamshire-jobs/media/images/x.png" alt="x" srcset="' + source + '">' + TAIL)
            self.assertTrue(parser.finish(), source)

    def test_approved_analytics_beacon_is_allowed_once_in_body(self):
        self.assertEqual(errors('<main><p>Article</p></main>' + BEACON), [])
        self.assertTrue(errors(BEACON + BEACON))

    def test_analytics_exception_is_limited_to_exact_beacon(self):
        for fragment in [
            BEACON.replace('static.cloudflareinsights.com', 'evil.example'),
            BEACON.replace('cf190a01d4624debbc4128a92c9a0d2f', 'another-token'),
            BEACON.replace("type='module'", "type='text/javascript'"),
            BEACON.replace("type='module'", "type='module' onload='alert(1)'"),
            BEACON.replace('</script>', 'alert(1)</script>'),
            '<article>' + BEACON + '</article>',
        ]:
            with self.subTest(fragment=fragment):
                self.assertTrue(errors(fragment))
        parser = EditorialParser('/nottinghamshire-jobs/articles/')
        parser.feed(HEAD.replace('</head>', BEACON + '</head>') + TAIL)
        self.assertTrue(parser.finish())

    def test_safe_markdown_output(self):
        self.assertEqual(errors('<h2>Heading</h2><p><strong>Bold</strong> <a href="https://example.org/">link</a></p><ul><li>One</li></ul><img src="/nottinghamshire-jobs/media/images/test.png" alt="Example">'), [])

    def test_rejects_unsafe_urls_and_obfuscation(self):
        for url in ['javascript:alert(1)', 'JaVaScRiPt:alert(1)', '&#x6a;avascript:alert(1)', 'java&#x09;script:alert(1)', 'javascript%3Aalert(1)', '%256aavascript%253aalert(1)', 'data:text/html,hello', '//evil.example/x', '/outside', 'https://example.org\\@evil.test']:
            with self.subTest(url=url):
                self.assertTrue(errors(f'<a href="{url}">link</a>'))

    def test_rejects_active_and_unsupported_html(self):
        for fragment in ['<script>alert(1)</script>', '<iframe src="https://example.org/"></iframe>', '<img src="/nottinghamshire-jobs/media/images/a.png" alt="x" onerror="alert(1)">', '<a href="https://example.org" onclick="alert(1)">x</a>', '<!-- raw HTML omitted -->', '<svg><a href="https://example.org/">x</a></svg>', '<img src="https://evil.test/x.png" alt="x">', '<img src="/nottinghamshire-jobs/media/images/a.png">', '<img src="/nottinghamshire-jobs/media/images/a.png" alt="">', '<a href="https://example.org" href="javascript:alert(1)">x</a>']:
            with self.subTest(fragment=fragment):
                self.assertTrue(errors(fragment))

    def test_rejects_unsupported_metadata_and_inline_script(self):
        self.assertTrue(errors('<meta http-equiv="refresh" content="0;url=https://evil.test">'))
        self.assertTrue(errors('<script src="/nottinghamshire-jobs/locale.js" defer>alert(1)</script>'))
        self.assertTrue(errors('<script src="/nottinghamshire-jobs/articles.js" defer></script>'))

    def test_article_script_is_allowed_only_once_in_head(self):
        parser = EditorialParser('/nottinghamshire-jobs/articles/')
        parser.feed('<!doctype html><html><head><script src="/nottinghamshire-jobs/locale.js" defer></script><script src="/nottinghamshire-jobs/articles.js" defer></script></head><body><a href="/nottinghamshire-jobs/articles/?tag=Career+%26+Training">#Career &amp; Training</a></body></html>')
        self.assertEqual(parser.finish(), [])
        parser = EditorialParser('/nottinghamshire-jobs/articles/')
        parser.feed('<!doctype html><html><head><script src="/nottinghamshire-jobs/locale.js" defer></script><script src="/nottinghamshire-jobs/articles.js" defer></script><script src="/nottinghamshire-jobs/articles.js" defer></script></head><body></body></html>')
        self.assertTrue(parser.finish())


if __name__ == '__main__':
    unittest.main()
