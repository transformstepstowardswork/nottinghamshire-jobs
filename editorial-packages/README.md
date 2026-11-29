# Editorial skill packages

The skill supports individual or batch Articles and Activities in both English
and Traditional Chinese by default, using the existing repository and GitHub
publishing path. Anthony can explicitly request a single-language exception.

## Codex

The repository's `.agents/skills/nottinghamshire-editorial/` skill is already
discoverable in this checkout. For another Codex environment, extract
`nottinghamshire-editorial-codex.zip` and install its `nottinghamshire-editorial`
folder in that environment's skills location. Use it from the Nottinghamshire
Jobs checkout. The package includes its own references and helpers.

## ChatGPT

Download `nottinghamshire-editorial-chatgpt.zip`. Where native Skills are available,
upload/install the ZIP through the Skills interface. Add the accompanying
`chatgpt-project-instructions.md` text to the existing ChatGPT Project instructions.
Use the existing authorised GitHub access.

If native skill installation is unavailable on the account, extract the package
and add SKILL.md plus the files from references/ as Project reference material,
then use the same Project instructions. Installation is performed by Anthony.
These packages do not create a connection or change GitHub permissions.

## Maintain and check

The repository skill, EDITOR_GUIDE.md, publishing runbook and schema are the
maintained sources. Regenerate packages after changing them:

```powershell
py -X utf8 scripts/package_editorial_skill.py
```

Both ZIPs contain a single skill folder and a manifest with per-file hashes.
SHA256SUMS checks the whole archives. A packaged guide supports offline drafting;
read the current repository guide/schema before publication. Package version is
1.0.1 and editorial schema version is 1.
