"""Validate editorial frontmatter and prepare image variants for the Jekyll build."""
import argparse
from datetime import date, datetime
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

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
    contribution_fields = ('author_id', 'contribution', 'republication_permission', 'adaptation_permission', 'source_parts')
    if collection.startswith('_activities') and any(name in fields for name in contribution_fields):
        errors.append('columnist and contribution fields apply only to Articles')
    if 'author_id' in fields and not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', str(fields['author_id'])):
        errors.append('author_id must be a stable lowercase URL-safe identifier')
    for name in ('republication_permission', 'adaptation_permission'):
        if name in fields and type(fields[name]) is not bool:
            errors.append(f'{name} must be a boolean')
    contribution = fields.get('contribution')
    if 'contribution' in fields and contribution not in ('original', 'adaptation'):
        errors.append('contribution must be original or adaptation')
    if fields.get('author_id') and not contribution:
        errors.append('registered columnist articles require contribution metadata')
    if contribution:
        for name in ('author_name', 'source_name', 'source_url'):
            if not isinstance(fields.get(name), str) or not fields[name].strip():
                errors.append(f'contribution requires {name}')
        if fields.get('republication_permission') is not True:
            errors.append('contribution requires confirmed republication_permission: true')
        if contribution == 'adaptation' and fields.get('adaptation_permission') is not True:
            errors.append('adaptation requires confirmed adaptation_permission: true')
        if collection == '_articles_zh' and contribution != 'original':
            errors.append('Traditional Chinese contributions must preserve the original')
        if collection == '_articles_en' and contribution != 'adaptation':
            errors.append('English contributions must be identified as adaptations')
    elif any(name in fields for name in ('republication_permission', 'adaptation_permission', 'source_parts')):
        errors.append('permission and source_parts fields require contribution metadata')
    if fields.get('source_url') and (not isinstance(fields['source_url'], str) or fields['source_url'].strip()) and not web_url(fields['source_url']):
        errors.append('source_url must be an HTTP(S) URL')
    parts = fields.get('source_parts')
    if parts is not None and (not isinstance(parts, list) or not parts or any(not web_url(url) for url in parts)):
        errors.append('source_parts must be a nonempty list of HTTP(S) URLs')
    return errors


def web_url(value):
    if not isinstance(value, str) or not value or any(c.isspace() or ord(c) < 32 for c in value) or '\\' in value:
        return False
    try:
        parts = urlsplit(value)
        parts.port  # Reject malformed ports too.
        return parts.scheme.lower() in ('http', 'https') and bool(parts.hostname) and not (parts.username or parts.password)
    except ValueError:
        return False


def read_columnists(root):
    path = root / '_data/columnists.json'
    if not path.exists():
        return [], []  # Existing standalone editorial helper roots remain supported.
    errors = []
    try:
        authors = json.loads(path.read_text(encoding='utf-8'))
    except (ValueError, UnicodeError) as exc:
        return [], [f'columnists.json: {exc}']
    if not isinstance(authors, list):
        return [], ['columnists.json must contain a list']
    seen = set()
    for author in authors:
        if not isinstance(author, dict):
            errors.append('columnist must be an object')
            continue
        identifier = author.get('id')
        if not isinstance(identifier, str) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', identifier):
            errors.append('columnist id must be a stable lowercase URL-safe identifier')
        elif identifier in seen:
            errors.append(f'duplicate columnist id: {identifier}')
        else:
            seen.add(identifier)
        label = f'columnist {identifier}'
        if type(author.get('approved')) is not bool:
            errors.append(f'{label}: approved must be a boolean')
        for name in ('display_name', 'profile_platform'):
            if not isinstance(author.get(name), str) or not author[name].strip():
                errors.append(f'{label}: {name} is required text')
        if not web_url(author.get('profile_url')):
            errors.append(f'{label}: profile_url must be an HTTP(S) URL')
        locales = author.get('locales')
        for locale in ('en', 'zh-Hant'):
            local = locales.get(locale) if isinstance(locales, dict) else None
            if not isinstance(local, dict):
                errors.append(f'{label}: {locale} profile is required')
                continue
            for name in ('headline', 'biography'):
                if not isinstance(local.get(name), str) or not local[name].strip():
                    errors.append(f'{label}: {locale}.{name} is required text')
            for name in ('display_name', 'image_alt'):
                if name in local and (not isinstance(local[name], str) or not local[name].strip()):
                    errors.append(f'{label}: {locale}.{name} must be nonblank text')
            if author.get('profile_image') and not local.get('image_alt'):
                errors.append(f'{label}: {locale}.image_alt is required with a photograph')
        if author.get('profile_image'):
            image = author['profile_image']
            prefix = SCHEMA['media_prefix']
            if (not isinstance(image, str) or not image.startswith(prefix) or
                    not re.fullmatch(r'[A-Za-z0-9_-]+\.(?:jpg|jpeg|png|webp|gif)', image[len(prefix):], re.I) or
                    not (root / 'media/images' / image[len(prefix):]).is_file() or
                    not (root / 'media/images' / image[len(prefix):]).resolve().is_relative_to((root / 'media/images').resolve())):
                errors.append(f'{label}: profile_image must be an existing local original image')
            if author.get('image_approved') is not True:
                errors.append(f'{label}: photograph requires image_approved: true')
    return authors, errors


def prepare_columnists(root):
    """Generate only approved static profiles; these dedicated folders are build output."""
    authors, errors = read_columnists(root)
    if errors:
        raise ValueError('\n'.join(errors))
    for locale, collection, route in (('en', '_columnists_en', '/articles/columnists/'),
                                       ('zh-Hant', '_columnists_zh', '/articles/zh-hant/columnists/')):
        directory = root / collection
        directory.mkdir(exist_ok=True)
        expected = set()
        for author in authors:
            if author.get('approved') is not True:
                continue
            identifier = author['id']
            expected.add(identifier + '.md')
            fields = {'layout': 'columnist', 'section': 'articles', 'locale': locale,
                      'article_collection': 'articles_en' if locale == 'en' else 'articles_zh',
                      'columnist_id': identifier, 'permalink': route + identifier + '/',
                      'title': author['locales'][locale].get('display_name', author['display_name']),
                      'intro': author['locales'][locale]['headline'],
                      'alternate_en': '/articles/columnists/' + identifier + '/',
                      'alternate_zh': '/articles/zh-hant/columnists/' + identifier + '/'}
            (directory / (identifier + '.md')).write_text('---\n' + yaml.safe_dump(fields, allow_unicode=True, sort_keys=False) + '---\n', encoding='utf-8')
        for path in directory.glob('*.md'):
            if path.name not in expected:
                path.unlink()


def validate(root=ROOT):
    authors, errors = read_columnists(root)
    valid_ids = {author.get('id') for author in authors if isinstance(author, dict) and isinstance(author.get('id'), str) and author.get('approved') is True}
    count = 0
    pairs = {}
    for collection in SCHEMA['collections']:
        for path in sorted((root / collection).glob('*.md')):
            count += 1
            try:
                fields, _ = read_entry(path)
                errors.extend(f'{path.relative_to(root)}: {error}' for error in validate_fields(fields, collection))
                if fields.get('author_id') and (not isinstance(fields['author_id'], str) or fields['author_id'] not in valid_ids):
                    errors.append(f'{path.relative_to(root)}: author_id must reference an approved registered columnist')
                if collection.startswith('_articles'):
                    pairs.setdefault(path.name, []).append(fields.get('author_id'))
            except (ValueError, yaml.YAMLError, UnicodeError) as exc:
                errors.append(f'{path.relative_to(root)}: {exc}')
    for name, ids in pairs.items():
        if len(ids) == 2 and ids[0] != ids[1]:
            errors.append(f'{name}: bilingual articles must use the same author_id')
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
        prepare_columnists(args.root)
        manifest = prepare_images(args.root)
        print(f'Prepared responsive metadata for {len(manifest)} original images.')
    print(f'Editorial schema v{SCHEMA["version"]}: {count} entries validated.')


if __name__ == '__main__':
    main()
