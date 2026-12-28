# skills

The agent skills I use every day, shared for anyone to install, use, and improve. Skills are grouped by domain: `skills/<domain>/<name>/SKILL.md`.

| Skill | What it does |
|---|---|
| [`pr-handoff`](skills/engineering/pr-handoff/SKILL.md) | Takes one issue to a reviewed pull request when several agents share the work: what a brief holds, which checks a change needs, and when to stop for a person. |
| [`technical-research`](skills/engineering/technical-research/SKILL.md) | Answers technical questions from primary sources: tiered citations, `[AI INFERRED]` tags, and a "Read this" reading list. |
| [`writing-style`](skills/writing/writing-style/SKILL.md) | Writes and edits text that people read, in plain English based on ISO 24495-1. |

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

Issues and pull requests are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md) and the [code of conduct](CODE_OF_CONDUCT.md). Report security problems privately, as [SECURITY.md](SECURITY.md) describes. Every change to a skill comes with a [changeset](.changeset/README.md); [CHANGELOG.md](CHANGELOG.md) lists what changed in each skill, per release.

## Releasing

Claude Code only ships an update to plugin users when `version` in `.claude-plugin/plugin.json` changes. Releases are automatic: when a pull request with changesets merges into `main`, the Version workflow bumps the version (the highest bump among the changesets), writes `CHANGELOG.md`, deletes the changesets, commits `Release vX.Y.Z`, tags it, and starts the Release workflow. A merge without changesets releases nothing.

The Release workflow runs in the `release` environment (deploys only from `v*` tags). It checks the tag matches `plugin.json`, packages each skill as `<name>.zip` (ready to upload to claude.ai), attaches build provenance, and publishes the release with that version's changelog as its notes. To release by hand instead, run `python3 -I scripts/release.py version`, commit, and push a `vX.Y.Z` tag. Verify a download with:

```sh
gh attestation verify technical-research.zip --repo andresousadotpt/skills
```

To stay on a release instead of `main`: `/plugin marketplace add andresousadotpt/skills#vX.Y.Z`.

## License

[MIT](LICENSE)
