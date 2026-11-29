import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from PIL import Image
from scripts.prepare_editorial import read_entry, validate, validate_fields, prepare_images


class EditorialPreparationTests(unittest.TestCase):
    def test_frontmatter_parser_preserves_multiline_values_and_body(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'entry.md'
            body = '\n## Heading\n\nText with --- inside a paragraph.\n'
            path.write_text('---\ntitle: "Advice: next steps"\nsummary: >-\n  A useful\n  summary.\ntags: [CV, 求職]\n---\n' + body, encoding='utf-8')
            fields, result = read_entry(path)
            self.assertEqual(fields['summary'], 'A useful summary.')
            self.assertEqual(fields['tags'], ['CV', '求職'])
            self.assertEqual(result, body)

    def test_required_fields_and_types_without_inventing_activity_details(self):
        self.assertEqual(validate_fields({'title': 'A workshop'}, '_activities_en'), [])
        errors = validate_fields({'title': 'Advice', 'tags': 'CV, AI', 'image': 'x.png'}, '_articles_en')
        self.assertTrue(any('date is required' in error for error in errors))
        self.assertTrue(any('list' in error for error in errors))
        self.assertTrue(any('image_alt' in error for error in errors))
        self.assertTrue(validate_fields({'title': 'Advice', 'date': '2026-02-30'}, '_articles_en'))
        self.assertFalse(validate_fields({'title': 'Advice', 'date': '2026-11-29', 'category': 'A new useful category'}, '_articles_en'))

    def test_image_output_is_deterministic_resized_and_keeps_original_bytes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            media = root / 'media/images'
            media.mkdir(parents=True)
            path = media / 'flyer.jpg'
            Image.new('RGB', (1600, 800), '#edb681').save(path)
            original = path.read_bytes()
            first = prepare_images(root)
            meta = first['/nottinghamshire-jobs/media/images/flyer.jpg']
            self.assertEqual((meta['width'], meta['height']), (1600, 800))
            self.assertEqual([v['width'] for v in meta['variants']], [400, 900])
            outputs = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (media / 'generated').iterdir()}
            self.assertEqual(prepare_images(root), first)
            self.assertEqual(outputs, {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (media / 'generated').iterdir()})
            self.assertEqual(path.read_bytes(), original)
            self.assertEqual(json.loads((root / '_data/editorial_images.json').read_text()), first)

    def test_only_collection_markdown_is_validated(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            collection = root / '_articles_en'
            collection.mkdir()
            (collection / 'a.md').write_text('---\ntitle: A\ndate: 2026-11-29\n---\nBody', encoding='utf-8')
            (root / 'README.md').write_text('Not an entry', encoding='utf-8')
            self.assertEqual(validate(root), (1, []))


if __name__ == '__main__':
    unittest.main()
