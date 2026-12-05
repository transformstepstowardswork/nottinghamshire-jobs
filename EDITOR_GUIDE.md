# Articles and Activities editor guide

Articles and Activities are Markdown files in this repository. The editor is
Codex or ChatGPT using the existing GitHub access. Anthony is the sole publisher.
Use the same source format for a single entry or a batch.

## Files and languages

| Entry | English | Traditional Chinese |
| --- | --- | --- |
| Article | `_articles_en/` | `_articles_zh/` |
| Activity | `_activities_en/` | `_activities_zh/` |

Prepare both English and Traditional Chinese by default for new entries and
updates, including when supplied copy is in only one language. A single-language
request from Anthony overrides this default. The versions are stored separately:
find existing counterparts by subject or Activity registration URL, update both,
and create a missing counterpart for the requested item. Keep facts and supplied
image references consistent, with natural translated copy, categories/tags and
alt text. Preserve names, addresses and links. This does not require translating
unrelated historical entries. Keep each existing entry's filename when editing it.
The filename determines its stable public address, even if the title changes.
New files use an unused `YYYY-MM-DD-HH-MM-SS.md` filename.

Use UTF-8 Markdown with YAML frontmatter between two `---` lines. Put the body
after the second delimiter; there is no separate `body` frontmatter field.
The layout supplies the title and structured details. Start body headings at H2.
Quote text containing colons, quotes, numeric-looking values and times.

The [machine-readable schema](scripts/editorial_schema.json) owns field names and
types. This guide owns their editorial meaning. Existing content and the actual
source material supply facts.

## Links

External web links open in a new tab. Ordinary links within this site and page
anchors stay in the same tab. The My Next Step walkthrough is an explicit
new-tab exception because it has no return navigation. Email and telephone links
keep their normal handling.

Use normal Markdown links. After Jekyll renders Articles and Activities, the
shared build adds `target="_blank"` and `rel="noopener noreferrer"` to external
web links, including body, registration and source-credit links. This works
without JavaScript and applies to existing entries too. Check both an external
destination and internal navigation when verifying publication.

## Article fields

Required: `title` and `date` (actual publication date, `YYYY-MM-DD`).

Optional: `summary`, `category`, `tags`, `image`, `image_alt`, `author_name`,
`source_name`, `source_url`, and the contributed-article fields below.

Use a concise summary that helps a reader choose the article. Select the most
useful primary category; topics are a separate multi-value list.

| English category | Traditional Chinese category |
| --- | --- |
| Job seeking | 求職 |
| Skills and careers | 技能與職涯 |
| Life and wellbeing | 生活與身心健康 |
| Transform updates | Transform 最新消息 |

These are the initial browsing categories, not a reason to distort an article.
A useful future category may be added deliberately. Reuse the existing
target-language tags before creating a new one. Store each topic as a YAML list
item without a leading `#`; avoid duplicate case/spacing variants. A small set of
relevant topics is more helpful than tagging every possible association.

For a repost, use the supplied author name, source publication/website name and
HTTP(S) URL, and confirm permission before publication. A credit is not permission.
Do not infer an author from an email sender or translate credited names without
instruction. Ordinary articles can leave unknown credits absent. Detail pages
show the supplied author/source; archive entries show the author only.

## Activity fields

Required: `title`.

Optional: `summary`, `start_date`, `start_time`, `end_date`, `end_time`, `venue`,
`organiser`, `eligibility`, `cost`, `registration_url`, `tags`, `image` and
`image_alt`.

Dates use `YYYY-MM-DD`; times use quoted 24-hour `HH:MM` in Europe/London.
Use an end date for a multi-day programme. Unknown dates/times, cost, venue and
eligibility stay absent or blank; unknown cost does not mean free. Keep structured
details consistent with the body. Registration/details links use HTTP(S).

Activities support multiple tags, following the same target-language topic
conventions as Articles. Use subjects that help people discover the activity,
such as CV, Interviews or their established Chinese labels. Current, uncertain
and past states are calculated from the actual dates, not authored as marketing
claims. An ended activity does not prove that an external booking page is closed.

## Images and body

Use supplied or approved repository images. Put originals in `media/images/`
with safe filenames, and reference them as
`/nottinghamshire-jobs/media/images/filename.jpg`. Cover and inline images need
meaningful alt text. Do not put local computer paths or private participant
information in public content.

The build prepares image dimensions and responsive WebP variants automatically.
Keep originals; do not author the generated paths. Prefer ordinary Markdown
headings, paragraphs, lists and links. Unsupported raw HTML, scripts, forms and
iframes are rejected. Keep supplied final copy unless an edit was requested.

## Prepare and publish

1. Read the target entry or existing topics and the supplied factual material.
2. Prepare the requested entry/entries and any images. Show a draft when asked;
   publish when instructed. Never invent a missing fact.
3. Check the content diff, YAML, language, metadata/body agreement, links and images.
   With a local Python environment, install `scripts/requirements-editorial.txt`
   and run `py -X utf8 scripts/prepare_editorial.py --check`.
4. Use existing GitHub access to submit the approved source change. Several entries
   can reach main together in one batch/build; a single entry remains supported.
   Anthony may complete a necessary merge or GitHub web/mobile step.
5. Follow the exact revision's Actions run, then check the public entry, its
   language archive, image and registration/details link. Distinguish saved source,
   a passing build and a verified live page.

The current production publisher starts on a push to main. A change on another
branch is not live. Follow the [publishing runbook](PAGES_RUNBOOK.md) for verification
and recovery; never change publisher settings to force an entry online.

Repository branches and committed drafts are public, even before publication.
Keep private material out of this repository. The generated image directory and
`_data/editorial_images.json` are build output, not additional content to maintain.


## Guest columnists and contributed articles (schema v2)

Authors are independent of categories and topic tags. Register a recurring writer
once in `_data/columnists.json`, a JSON array. Each entry has:

- `id`: unique stable lowercase letters/digits separated by single hyphens. The
  intended first real ID is `recruiterinuk`. Keep it when a name changes.
- `approved`: boolean. Set true only after Anthony approves publishing both
  language profiles. False entries are excluded from the directory and generated
  profiles and cannot be referenced by published articles. This repository is
  public: keep private/incomplete biographies outside it, including draft branches.
- `display_name`: author's chosen credited name; do not invent a translation.
- `profile_platform` and `profile_url`: platform name and HTTP(S) public URL.
- `locales`: `en` and `zh-Hant`, each with required plain-text `headline` and
  `biography`; optional authorised `display_name` and `image_alt`. Both languages
  are required, so the site never substitutes English biography for Chinese.
- Optional `profile_image`: an approved original under
  `/nottinghamshire-jobs/media/images/`, using a safe filename and
  jpg/jpeg/png/webp/gif extension. The file must exist. With an image,
  `image_approved: true` and meaningful `image_alt` in both locales are required.
  Never download a social profile photograph automatically.

Update the same registry entry to change a biography/headline/image after approval.
No code changes or manual article lists are needed for later writers. The build
creates both static profiles in the ignored `_columnists_en/` and `_columnists_zh/`
folders. Do not edit these generated files. Profiles live at
`/articles/columnists/<id>/` and `/articles/zh-hant/columnists/<id>/`, beneath the
configured site base path. Directories and language switches work without JS.
Profiles list only that language's published articles, newest publication first.
All entries remain readable without JS; with JS the shared archive provides
search, topic/category filtering and twelve-entry pagination.

### Attribution and permission

`author_id` is optional and Article-only. When supplied it must reference an
approved registered columnist. Keep an article's original `author_name` intact,
even when it differs from the registry display name. That supplied credit is
shown and linked to the profile; the registry name is only a fallback for absent
credits. Do not alter a supplied credit to match the registry. Existing credited
one-off articles without an ID keep their existing rendering.

For new contributed content, use `contribution: original` on the unchanged
Traditional Chinese version, and `contribution: adaptation` on its UK English
adaptation. Both require nonblank `author_name`, `source_name`, HTTP(S)
`source_url`, and boolean `republication_permission: true`. An adaptation also
requires `adaptation_permission: true`. Set these booleans only after confirming
permission for this specific republication and English adaptation; an author
registration or credit never establishes permission. Registered columnist
articles require contribution metadata. One-off authorised contributions may
use these same notices without an author ID. Ordinary historical third-party
credits do not automatically acquire a guest notice.

The layout renders the permission/adaptation notice separately from the body;
editors must not insert it into or rewrite the original text to add attribution.
`source_url` always links to the individual original article, never merely the
profile. On multi-part Threads articles, retrieve every part, verify the correct
sequence and completeness, retain the opening-post URL as `source_url`, and
optionally record the ordered additional URLs in `source_parts` (HTTP(S) list).
Keep source verification/permission evidence in the approved editorial working
context; do not publish private correspondence as article metadata.

### Preserve the original; adapt the English faithfully

The Chinese article body must remain **100% unchanged**: Cantonese/Traditional
Chinese wording, embedded English, spelling errors, punctuation, emojis, paragraph
structure and voice. Do not proofread, standardise or polish it. An editorial
title can be separate metadata when the original has no title; keep the original
opening text. Keep any editorial introduction/summary/explanation clearly separate
from the original body. Preserve factual claims, personal experiences,
qualifications, nuance and voice in the faithful, natural UK English adaptation.
Do not add recruitment claims as if the writer made them.

Create both versions with the same unused timestamp filename and `author_id`.
The validator checks same-filename counterparts for identifier consistency. For
an existing pair with different filenames, preserve its URLs and check that pair
explicitly during editorial review; do not rename it to satisfy convention.

### Valid structural example (synthetic, not approved content to publish)

These examples are valid together after registering the following **synthetic**
profile. They are not permission evidence for any real writer and must stay out
of public content. Replace every factual value with approved material for real use.

```json
[
  {
    "id": "example-writer",
    "approved": true,
    "display_name": "Example Writer",
    "profile_platform": "Example",
    "profile_url": "https://example.org/writer",
    "locales": {
      "en": {"headline": "Synthetic professional introduction", "biography": "A fictional biography used only to demonstrate the schema."},
      "zh-Hant": {"headline": "純屬示例的專業簡介", "biography": "此虛構簡介僅用於示範欄位格式。"}
    }
  }
]
```

English `_articles_en/2026-12-05-12-00-00.md` metadata:

```yaml
---
title: "An example of interview preparation"
date: "2026-12-05"
category: "Job seeking"
tags: [Interviews]
author_id: "example-writer"
author_name: "Example Writer"
source_name: "Example"
source_url: "https://example.org/writer/post/1"
contribution: "adaptation"
republication_permission: true
adaptation_permission: true
---
```

Traditional Chinese `_articles_zh/2026-12-05-12-00-00.md` metadata:

```yaml
---
title: "面試準備示例"
date: "2026-12-05"
category: "求職"
tags: [面試]
author_id: "example-writer"
author_name: "Example Writer"
source_name: "Example"
source_url: "https://example.org/writer/post/1"
contribution: "original"
republication_permission: true
---
```

### Validate and publish

Run `py -X utf8 scripts/prepare_editorial.py --check` before publication. The
normal build runs preparation without `--check` to generate profiles and image
variants before Jekyll. Unknown/unapproved IDs, duplicate registry IDs, invalid
URLs, missing bilingual profile details, unsafe/missing photographs, missing
permission metadata and mismatched paired author IDs fail before publication.
The machine-readable field authority is `scripts/editorial_schema.json` v2.

Use the existing non-deploying Pages readiness PR build and inspect real output,
including both directories, profiles, original source links and the existing
Articles/Activities archives. Follow the publication steps above and the runbook;
Anthony must approve merge/publication. Check the exact deployed revision and
both language routes after publication. Test fixtures in `tests/` are excluded
from production; their separate CI artifacts are never deployment inputs.
