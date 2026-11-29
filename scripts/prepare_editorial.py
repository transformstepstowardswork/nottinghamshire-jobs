"""Validate editorial frontmatter and prepare image variants for the Jekyll build."""
import argparse
from datetime import date, datetime
import hashlib
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((Path(__file__).with_name('editorial_schema.json')).read_text(encoding='utf-8'))


def read_entry(path):
    text = path.read_text(encoding='utf-8')
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != '---':
        raise ValueError('YAML frontmatter must start with ---')
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == '---'), None)
    if end is None:
        raise ValueError('YAML frontmatter needs a closing ---')
    fields = yaml.safe_load(''.join(lines[1:end]))
    if not isinstance(fields, dict):
        raise ValueError('frontmatter must be a mapping')
    return fields, ''.join(lines[end + 1:])


def validate_fields(fields, collection):
    errors = []
    for name in SCHEMA['collections'][collection]['required']:
        if fields.get(name) is None or not str(fields[name]).strip():
            errors.append(f'{name} is required')
    for name in SCHEMA['text_fields']:
        if fields.get(name) is not None and not isinstance(fields[name], str):
            errors.append(f'{name} must be text (quote times and numeric-looking text)')
    for name in SCHEMA['list_fields']:
        value = fields.get(name)
        if value is not None and (not isinstance(value, list) or any(not isinstance(item, str) for item in value)):
            errors.append(f'{name} must be a list of text values')
    # Missing Activity dates are valid. Malformed dates are not silently repaired.
    for name in SCHEMA['date_fields']:
        value = fields.get(name)
        if value in (None, ''):
            continue
        if isinstance(value, datetime):
            errors.append(f'{name} must be a calendar date without a time')
        elif not isinstance(value, date):
            try:
                if not isinstance(value, str) or date.fromisoformat(value).isoformat() != value:
                    raise ValueError()
            except ValueError:
                errors.append(f'{name} must use YYYY-MM-DD')
    if fields.get('image') and not fields.get('image_alt', '').strip():
        errors.append('image needs an image_alt description')
    return errors


def validate(root=ROOT):
    errors = []
    count = 0
    for collection in SCHEMA['collections']:
        for path in sorted((root / collection).glob('*.md')):
            count += 1
            try:
                fields, _ = read_entry(path)
                errors.extend(f'{path.relative_to(root)}: {error}' for error in validate_fields(fields, collection))
            except (ValueError, yaml.YAMLError, UnicodeError) as exc:
                errors.append(f'{path.relative_to(root)}: {exc}')
    return count, errors


def prepare_images(root=ROOT):
    from PIL import Image, ImageOps
    directory = root / 'media/images'
    generated = directory / 'generated'
    manifest = {}
    # Generated files never become input; originals and existing URLs remain intact.
    for path in sorted(directory.iterdir()):
        if not path.is_file() or path.suffix.lower() not in {'.jpg', '.jpeg', '.png', '.webp', '.gif'}:
            continue
        with Image.open(path) as original:
            image = ImageOps.exif_transpose(original)
            width, height = image.size
            meta = {'width': width, 'height': height, 'variants': []}
            if not getattr(original, 'is_animated', False):
                digest = hashlib.sha256(path.read_bytes()).hexdigest()[:16]
                generated.mkdir(exist_ok=True)
                for size in sorted({min(width, 400), min(width, 900)}):
                    variant = image.copy()
                    variant.thumbnail((size, max(1, round(height * size / width))), Image.Resampling.LANCZOS)
                    if variant.mode not in {'RGB', 'RGBA'}:
                        variant = variant.convert('RGBA' if 'transparency' in image.info else 'RGB')
                    target = generated / f'{digest}-{size}.webp'
                    if not target.exists():
                        variant.save(target, 'WEBP', quality=82, method=6)
                    meta['variants'].append({'url': SCHEMA['media_prefix'] + 'generated/' + target.name,
                                             'width': variant.width, 'height': variant.height})
            manifest[SCHEMA['media_prefix'] + path.name] = meta
    data = root / '_data'
    data.mkdir(exist_ok=True)
    (data / 'editorial_images.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Validate content without generating image files')
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='Repository root (defaults to current directory)')
    args = parser.parse_args()
    count, errors = validate(args.root)
    if errors:
        parser.exit(1, '\n'.join(errors) + '\n')
    if not args.check:
        manifest = prepare_images(args.root)
        print(f'Prepared responsive metadata for {len(manifest)} original images.')
    print(f'Editorial schema v{SCHEMA["version"]}: {count} entries validated.')


if __name__ == '__main__':
    main()
