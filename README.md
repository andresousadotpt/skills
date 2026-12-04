# skills

Personal agent skills. Skills are grouped by domain: `skills/<domain>/<name>/SKILL.md`.

| Skill | What it does |
|---|---|
| [`technical-research`](skills/engineering/technical-research/SKILL.md) | Answers technical questions from primary sources: tiered citations, `[AI INFERRED]` tags, and a "Read this" reading list. |

## Install

Any agent (Claude Code, Codex, Cursor, …) via the [`skills`](https://github.com/vercel-labs/skills) CLI:

```sh
npx skills add andresousadotpt/skills            # pick skills interactively
npx skills add andresousadotpt/skills --skill technical-research
npx skills update                                 # pull the latest versions
```

Claude Code as a plugin:

```
/plugin marketplace add andresousadotpt/skills
/plugin install andresousadotpt-skills@andresousadotpt
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Every change to a skill comes with a [changeset](.changeset/README.md); [CHANGELOG.md](CHANGELOG.md) lists what changed in each skill, per release.

## Releasing

Claude Code only ships an update to plugin users when `version` in `.claude-plugin/plugin.json` changes. Changesets pile up on `main` until a release turns them into that bump:

```sh
python3 -I scripts/release.py version   # bump version, write CHANGELOG.md, delete changesets
git commit -am "Release vX.Y.Z" && git push
git tag vX.Y.Z && git push origin vX.Y.Z
```

The tag starts the release workflow, which waits for approval in the `release` environment, then checks the tag matches `plugin.json`, packages each skill as `<name>.zip` (ready to upload to claude.ai), attaches build provenance, and publishes the release with that version's changelog as its notes. Verify a download with:

```sh
gh attestation verify technical-research.zip --repo andresousadotpt/skills
```

To stay on a release instead of `main`: `/plugin marketplace add andresousadotpt/skills#vX.Y.Z`.

## License

[MIT](LICENSE)
