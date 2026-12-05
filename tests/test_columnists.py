import copy
import json
from pathlib import Path
import tempfile
import unittest

from scripts.prepare_editorial import read_columnists, prepare_columnists, validate, validate_fields


def columnist(identifier='fixture-writer', approved=True):
    return {'id': identifier, 'approved': approved, 'display_name': 'Fixture Writer',
            'profile_platform': 'Example', 'profile_url': 'https://example.org/writer',
            'locales': {'en': {'headline': 'A test writer', 'biography': 'Synthetic English introduction.'},
                        'zh-Hant': {'headline': '測試作者', 'biography': '純屬測試的中文簡介。'}}}


def contribution(locale='en'):
    return {'title': 'Fixture', 'date': '2026-12-01', 'author_id': 'fixture-writer',
            'author_name': 'Original supplied credit', 'source_name': 'Example',
            'source_url': 'https://example.org/post',
            'contribution': 'adaptation' if locale == 'en' else 'original',
            'republication_permission': True, 'adaptation_permission': True}


class ColumnistTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / '_data').mkdir()
        self.registry([columnist()])

    def registry(self, authors):
        (self.root / '_data/columnists.json').write_text(json.dumps(authors), encoding='utf-8')

    def test_registry_identity_uniqueness_bilingual_approval_and_urls(self):
        self.assertEqual(read_columnists(self.root)[1], [])
        cases = []
        a = columnist(); a['id'] = '../bad'; cases.append([a])
        cases.append([columnist(), columnist()])
        a = columnist(); del a['locales']['zh-Hant']; cases.append([a])
        a = columnist(); a['approved'] = 'true'; cases.append([a])
        for url in ('javascript:alert(1)', '//example.org', 'https://', 'https://u:p@example.org', 'https://example.org:bad'):
            a = columnist(); a['profile_url'] = url; cases.append([a])
        for authors in cases:
            with self.subTest(authors=authors):
                self.registry(authors)
                self.assertTrue(read_columnists(self.root)[1])

    def test_photo_needs_approved_local_file_and_bilingual_alt(self):
        a = columnist(); a['profile_image'] = '/nottinghamshire-jobs/media/images/portrait.png'
        self.registry([a]); self.assertTrue(read_columnists(self.root)[1])
        (self.root / 'media/images').mkdir(parents=True)
        (self.root / 'media/images/portrait.png').write_bytes(b'fixture')
        a['image_approved'] = True
        for local in a['locales'].values(): local['image_alt'] = 'Approved fixture portrait'
        self.registry([a]); self.assertEqual(read_columnists(self.root)[1], [])
        a['profile_image'] = '/nottinghamshire-jobs/media/images/../portrait.png'
        self.registry([a]); self.assertTrue(read_columnists(self.root)[1])

    def test_contribution_permissions_source_and_activity_boundary(self):
        for locale, collection in [('en', '_articles_en'), ('zh-Hant', '_articles_zh')]:
            fields = contribution(locale)
            self.assertEqual(validate_fields(fields, collection), [])
            for missing in ('author_name', 'source_name', 'source_url', 'republication_permission'):
                bad = copy.deepcopy(fields); bad.pop(missing)
                self.assertTrue(validate_fields(bad, collection), missing)
        bad = contribution(); bad['adaptation_permission'] = False
        self.assertTrue(validate_fields(bad, '_articles_en'))
        for value in ('yes', 1):
            bad = contribution(); bad['republication_permission'] = value
            self.assertTrue(validate_fields(bad, '_articles_en'))
        self.assertTrue(validate_fields(contribution(), '_activities_en'))
        self.assertTrue(validate_fields(contribution(), '_articles_zh'))
        bad = contribution(); bad['source_parts'] = ['javascript:alert(1)']
        self.assertTrue(validate_fields(bad, '_articles_en'))
        self.assertEqual(validate_fields({'title': 'Activity'}, '_activities_en'), [])
        self.assertEqual(validate_fields({'title': 'Legacy', 'date': '2026-12-01', 'author_name': 'One-off'}, '_articles_en'), [])
        self.assertEqual(validate_fields({'title': 'Legacy', 'date': '2026-12-01', 'source_url': '   '}, '_articles_en'), [])

    def test_article_references_and_bilingual_pairing(self):
        import yaml
        for locale, collection in [('en', '_articles_en'), ('zh-Hant', '_articles_zh')]:
            directory = self.root / collection; directory.mkdir()
            (directory / 'paired.md').write_text('---\n' + yaml.safe_dump(contribution(locale)) + '---\nOriginal body', encoding='utf-8')
        self.assertEqual(validate(self.root), (2, []))
        self.registry([columnist(approved=False)])
        self.assertTrue(any('approved registered' in e for e in validate(self.root)[1]))
        self.registry([columnist(), columnist('other')])
        path = self.root / '_articles_zh/paired.md'
        path.write_text(path.read_text().replace('author_id: fixture-writer', 'author_id: other'))
        self.assertTrue(any('same author_id' in e for e in validate(self.root)[1]))

    def test_generation_has_static_routes_and_removes_stale_profiles(self):
        self.registry([columnist(), columnist('unreleased', False)])
        prepare_columnists(self.root)
        for collection, route in [('_columnists_en', '/articles/columnists/fixture-writer/'),
                                  ('_columnists_zh', '/articles/zh-hant/columnists/fixture-writer/')]:
            files = list((self.root / collection).glob('*.md'))
            self.assertEqual([p.name for p in files], ['fixture-writer.md'])
            text = files[0].read_text(encoding='utf-8')
            self.assertIn(route, text)
            self.assertIn('alternate_zh:', text)
            self.assertIn('article_collection: articles_', text)
        self.registry([]); prepare_columnists(self.root)
        self.assertEqual(list((self.root / '_columnists_en').glob('*.md')), [])


if __name__ == '__main__':
    unittest.main()
