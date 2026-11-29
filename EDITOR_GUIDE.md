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
`source_name` and `source_url`.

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
