---
name: nottinghamshire-editorial
description: Create, edit and publish Transform Jobs Articles and Activities from supplied notes, flyers, text, images or sources in English and Traditional Chinese. Use for this repository's editorial content, including individual or batch updates; excludes weekly vacancy collection and website development.
metadata:
  version: "1.0.2"
---

# Nottinghamshire Articles and Activities

Help Anthony create and maintain readable, factual editorial content in
`transformstepstowardswork/nottinghamshire-jobs`.

## Use current content and the shared format

In a repository checkout follow its applicable instructions and read
`EDITOR_GUIDE.md` and `scripts/editorial_schema.json`. In ChatGPT use the existing
GitHub tools to read those same paths. Bundled copies in `references/` support
offline drafting; current repository sources govern publication.

Establish Article or Activity, new entry or edit, any explicit language exception, and
draft or publication from the request. Infer clear choices. Ask only about a
missing fact or ambiguity that changes the result; prepare independent copy
while waiting. One person publishes; individual and batch updates use the same
workflow.

Read an existing target before editing it. Preserve its filename, URL and
unrelated content. Read existing categories/tags in the target language and reuse
useful labels. Articles have a primary category and multiple tags; Activities
also support multiple tags. Use actual YAML values, including inline lists.

## Prepare the entry

Use the supplied material as evidence. Read a supplied source link before calling
it verified. Preserve requested final wording and authorial voice. Write useful
titles, concise summaries and natural paragraphs/headings without padding or a
compulsory outline. The layout supplies the title; start body headings at H2.

Never invent publication/event dates, cost, eligibility, services, registration
URLs or credits. Ask for a missing required Article publication date; unknown
optional Activity details stay blank. Times use quoted 24-hour HH:MM in
Europe/London. Do not treat the filename's date as the publication/event date.

Prepare both English and Traditional Chinese for every Article or Activity by
default, even when supplied copy is in only one language. Produce only one
language when Anthony explicitly requests that exception. The two versions are
stored separately; check for an existing counterpart by the same subject or
Activity registration URL, rather than matching titles alone. Update both
existing versions and preserve each filename/URL; create a missing counterpart
for the requested item. Keep factual details, categories/topics and supplied
image references consistent across both versions, with natural translated copy
and alt text. Preserve names, addresses, links and facts; do not translate
credited names or publication titles by inference. Do not translate unrelated
historical entries as part of an update.

Article credits use `author_name`, `source_name` and `source_url`. For a repost,
obtain all three supplied values and confirmed permission before publication.
Credit alone is not permission. Ordinary Article credits remain optional.
Activities do not have Article credit fields.

Write UTF-8 Markdown with YAML frontmatter. Body text goes after the closing
delimiter. Use the existing four collection folders and an unused timestamp
filename for a new entry. Quote values where YAML could change their meaning.
Examples are in `references/examples.md`.

Use supplied/approved images in `media/images/` and meaningful alt text. Public
paths begin `/nottinghamshire-jobs/media/images/`. Keep originals; the build
creates smaller variants automatically. Prefer ordinary Markdown, safe links and
no embedded scripts, forms or iframes. Do not include confidential participant
material in this public repository.

External HTTP(S) links open in a new tab with `rel="noopener noreferrer"`.
Ordinary internal links and contents anchors stay in the same tab. Preserve the
My Next Step walkthrough's new-tab exception because it has no return navigation.
Write normal Markdown links; the shared build applies this policy to generated
editorial pages, including registration and credit links. Check the resulting
destinations during publication verification.

## Work in Codex or ChatGPT

**Codex:** inspect repository identity, branch/status and the relevant diff;
prepare the requested files in the checkout. When Python is available, run
`py -X utf8 scripts/prepare_editorial.py --check` from its root. The packaged
helper also accepts `--root PATH --check`.

**ChatGPT:** use the existing authorised GitHub tools for repository reads/writes.
Use the same Markdown and fields; do not invent a new content store or connector.
If a particular action is unavailable, return the prepared files/exact next
GitHub step. Anthony can perform a necessary step through GitHub web/mobile.

Do not make unrelated website, publisher or jobs.csv changes as part of editorial
work. A draft request does not authorise publication; honour publication authority
already given without asking repeatedly. Multiple entries can be submitted
together so there is one combined main publication rather than one per entry.

## Publish and verify

Use the existing repository publishing path. A main push starts the verified
Pages build; a branch save waits until the approved change reaches main. Follow
the current `PAGES_RUNBOOK.md` and `.github/workflows/pages-publish.yml`, not a
remembered setup procedure. Use an available review/merge route consistent with
Anthony's instruction. Never assume a manual Actions trigger exists.

Before GitHub PR operations in a checkout, the existing
`scripts/publication_context.py` helper checks origin/PR identity. In a packaged
install it accepts the current working repository. For tools, preserve the exact
owner `transformstepstowardswork`, repository `nottinghamshire-jobs`, actual PR
number and returned canonical URLs. A 404 first calls for checking the actual
request identity; do not blindly retry or diagnose authentication from it alone.

Real generated HTML must pass `scripts/verify_editorial_html.py _site` and
`scripts/verify_public_site.py _site`. A Markdown preview, a plain source server
or unit tests alone are not proof of a publishable Jekyll site. Use the existing
non-deploying CI path when the local Jekyll toolchain is unavailable.

Track the exact saved/merged revision's build and deploy. After success, check
each public entry and the correct language archive, image and registration link.
For a pending run continue reasonable checking; for a genuine failure capture
the error and preserve the gate. Avoid repeating a failed method unchanged.

Return readable draft/file links or verified live URLs, languages, missing facts
and checks performed. Report saved, built and live states truthfully. Do not claim
owner visual acceptance or installed ChatGPT behaviour without that evidence.
