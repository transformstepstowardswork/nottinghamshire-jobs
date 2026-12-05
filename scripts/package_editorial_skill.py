"""Build self-contained editorial skill ZIPs for Codex and ChatGPT."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NAME = 'nottinghamshire-editorial'
VERSION = '1.1.0'
REPO = 'https://github.com/transformstepstowardswork/nottinghamshire-jobs/blob/main/'

PROJECT_INSTRUCTIONS = '''Use the Nottinghamshire editorial skill to create, edit or publish Transform Jobs Articles and Activities in transformstepstowardswork/nottinghamshire-jobs. Read the repository's current EDITOR_GUIDE.md and scripts/editorial_schema.json through the existing GitHub tools. Prepare or update both English and Traditional Chinese by default, even when supplied copy is in one language; do only one language when Anthony explicitly requests it. Find existing counterparts by subject or Activity registration URL, preserve each filename/URL, and keep both versions factually consistent. External web links open in a new tab; ordinary internal links stay in the same tab, with the My Next Step walkthrough retaining its new-tab exception. The shared build applies this to Markdown links. Honour the requested draft/publication endpoint. Use the same files for individual or batch updates. Preserve factual unknowns, attribution and supplied wording in its original language. Anthony can complete a necessary publishing step through GitHub web/mobile. Use the existing Pages workflow and distinguish saved source, successful build and verified live content. The repository and its existing publishing path are the content authority.\n'''

EXAMPLES = '''# Editorial examples

These are structural examples, not content to publish. Ask for actual missing facts.

## Article

```yaml
---
title: "Preparing examples for your interview"
date: "2026-11-29"
summary: "A practical way to organise examples from your own experience."
category: "Job seeking"
tags: [Interviews, Transferable skills]
---
```

Follow the delimiter with Markdown paragraphs and H2 headings. For a repost add
the supplied author_name, source_name and source_url and confirm permission.

## Activity

```yaml
---
title: "CV workshop"
summary: "Practise explaining your experience."
tags: [CV, Job seeking]
---
```

The example deliberately has no invented event date, venue, cost or booking link.
Add those fields only from supplied facts. Quote HH:MM times; use London time.

## Normal bilingual request

"Update this Activity using the supplied Chinese text and poster."

Find both existing language entries using the Activity's registration URL. Keep
each filename/URL, update the supplied Chinese copy and the English counterpart,
and use the same factual event details and poster with language-appropriate alt
text. Create a missing language counterpart if needed. Review both in one change;
do not leave the English entry stale because the source copy was Chinese.

## Explicit single-language batch request

"Prepare these two Articles and this Activity in Traditional Chinese only, preserving
the supplied dates and links. Let me review the drafts, then publish them together."

Read existing target-language topics, prepare separate Markdown files, review the
whole batch, and use one combined authorised main change/build. Here the explicit
Chinese-only request overrides the normal bilingual default. An edit preserves
the existing filename and URL.
'''


def portable_markdown(text, source):
    """Keep bundled references local; turn other repository links into live links."""
    bundled = {'EDITOR_GUIDE.md', 'PAGES_RUNBOOK.md', 'editorial_schema.json'}
    def replace(match):
        label, target = match.groups()
        if '://' in target or target.startswith('#'):
            return match.group(0)
        name = Path(target.split('#')[0]).name
        if name in bundled:
            return f'[{label}]({name})'
        resolved = (source.parent / target.split('#')[0]).resolve()
        try:
            relative = resolved.relative_to(ROOT).as_posix()
        except ValueError:
            return label
        return f'[{label}]({REPO}{relative})'
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', replace, text)


def package_files(host):
    skill = ROOT / '.agents/skills' / NAME
    files = {
        'SKILL.md': (skill / 'SKILL.md').read_bytes(),
        'scripts/publication_context.py': (skill / 'scripts/publication_context.py').read_bytes(),
        'scripts/prepare_editorial.py': (ROOT / 'scripts/prepare_editorial.py').read_bytes(),
        'scripts/editorial_schema.json': (ROOT / 'scripts/editorial_schema.json').read_bytes(),
        'scripts/requirements-editorial.txt': (ROOT / 'scripts/requirements-editorial.txt').read_bytes(),
        'references/editorial_schema.json': (ROOT / 'scripts/editorial_schema.json').read_bytes(),
        'references/examples.md': EXAMPLES.encode('utf-8'),
    }
    for name in ['EDITOR_GUIDE.md', 'PAGES_RUNBOOK.md']:
        source = ROOT / name
        files['references/' + name] = portable_markdown(source.read_text(encoding='utf-8'), source).encode('utf-8')
    if host == 'codex':
        files['agents/openai.yaml'] = (skill / 'agents/openai.yaml').read_bytes()
    elif host == 'chatgpt':
        files['references/project-instructions.md'] = PROJECT_INSTRUCTIONS.encode('utf-8')
    else:
        raise ValueError('Unsupported host')
    # Git normalises tracked text to LF; packages must match on Windows and CI.
    files = {name: data.replace(b'\r\n', b'\n') for name, data in files.items()}
    manifest = {'name': NAME, 'version': VERSION, 'schema_version': 2, 'host': host,
                'files': {name: hashlib.sha256(data).hexdigest() for name, data in sorted(files.items())}}
    files['manifest.json'] = (json.dumps(manifest, indent=2) + '\n').encode('utf-8')
    return files


def build(output):
    output.mkdir(parents=True, exist_ok=True)
    checksums = []
    for host in ['codex', 'chatgpt']:
        target = output / f'{NAME}-{host}.zip'
        # Stored ZIP members avoid platform-specific zlib output for these small packages.
        with zipfile.ZipFile(target, 'w', compression=zipfile.ZIP_STORED) as archive:
            for name, data in sorted(package_files(host).items()):
                info = zipfile.ZipInfo(NAME + '/' + name, date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_STORED
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                archive.writestr(info, data)
        checksums.append(hashlib.sha256(target.read_bytes()).hexdigest() + '  ' + target.name)
    (output / 'SHA256SUMS').write_text('\n'.join(checksums) + '\n', encoding='utf-8')
    (output / 'chatgpt-project-instructions.md').write_text(PROJECT_INSTRUCTIONS, encoding='utf-8')
    return checksums


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'editorial-packages')
    args = parser.parse_args()
    print('\n'.join(build(args.output)))
