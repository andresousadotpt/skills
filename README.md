# skills

Personal agent skills. Skills are grouped by domain: `skills/<domain>/<name>/SKILL.md`.

| Skill | What it does |
|---|---|
| [`research`](skills/engineering/research/SKILL.md) | Answers technical questions from primary sources: tiered citations, `[AI INFERRED]` tags, and a "Read this" reading list. |

## Install

Any agent (Claude Code, Codex, Cursor, …) via the [`skills`](https://github.com/vercel-labs/skills) CLI:

```sh
npx skills add andresousadotpt/skills            # pick skills interactively
npx skills add andresousadotpt/skills --skill research
npx skills update                                 # pull the latest versions
```

Claude Code as a plugin:

```
/plugin marketplace add andresousadotpt/skills
/plugin install andresousadotpt-skills@andresousadotpt
```

## Adding a skill

1. Create `skills/<domain>/<name>/SKILL.md` (frontmatter `name` must match the folder).
2. Add `./skills/<domain>/<name>` to `skills` in `.claude-plugin/plugin.json` and bump `version`.
3. Add a row to the table above.
4. Run `python3 -I scripts/check_skills.py`.

## Releasing

Claude Code only ships an update to plugin users when `version` in `.claude-plugin/plugin.json` changes, so CI fails any push or PR that changes `skills/` or `.claude-plugin/` without bumping it.

To publish a release, tag the bumped version on `main`:

```sh
git tag v0.2.0 && git push origin v0.2.0
```

The release workflow checks the tag matches `plugin.json`, packages each skill as `<name>.zip` (ready to upload to claude.ai), attaches build provenance, and creates the GitHub release. Verify a download with:

```sh
gh attestation verify research.zip --repo andresousadotpt/skills
```

To stay on a release instead of `main`: `/plugin marketplace add andresousadotpt/skills#v0.2.0`.

## License

[MIT](LICENSE)
