import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tempfile
import unittest
import zipfile

from scripts.package_editorial_skill import build, NAME, ROOT


class EditorialPackageTests(unittest.TestCase):
    def test_packages_are_self_contained_reproducible_and_allowlisted(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / 'output'
            first = build(output)
            self.assertEqual(first, build(output))
            for host in ['codex', 'chatgpt']:
                with zipfile.ZipFile(output / f'{NAME}-{host}.zip') as archive:
                    names = archive.namelist()
                    self.assertTrue(all(name.startswith(NAME + '/') and '..' not in PurePosixPath(name).parts for name in names))
                    self.assertFalse(any('.j_os' in name or 'jobs.csv' in name or 'fixtures/' in name for name in names))
                    manifest = json.loads(archive.read(NAME + '/manifest.json'))
                    for name, digest in manifest['files'].items():
                        self.assertEqual(hashlib.sha256(archive.read(NAME + '/' + name)).hexdigest(), digest)
                    self.assertIn(NAME + '/references/EDITOR_GUIDE.md', names)
                    self.assertIn(NAME + '/references/editorial_schema.json', names)
                    self.assertNotIn(b'.pages.yml', archive.read(NAME + '/SKILL.md'))
                    self.assertNotIn(b'C:/', archive.read(NAME + '/SKILL.md'))
                    archive.extractall(Path(temp) / host)
            # Run the extracted helper against a separate collection root: no checkout-relative dependency.
            content = Path(temp) / 'content'
            (content / '_articles_en').mkdir(parents=True)
            (content / '_articles_en/a.md').write_text('---\ntitle: Advice\ndate: 2026-11-29\n---\nBody', encoding='utf-8')
            helper = Path(temp) / 'chatgpt' / NAME / 'scripts/prepare_editorial.py'
            result = subprocess.run([sys.executable, str(helper), '--root', str(content), '--check'], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('1 entries validated', result.stdout)

    def test_committed_distribution_matches_maintained_sources(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp)
            build(output)
            for name in [f'{NAME}-codex.zip', f'{NAME}-chatgpt.zip', 'SHA256SUMS', 'chatgpt-project-instructions.md']:
                self.assertEqual((output / name).read_bytes(), (ROOT / 'editorial-packages' / name).read_bytes(), name + ': regenerate the distribution packages')


if __name__ == '__main__':
    unittest.main()
