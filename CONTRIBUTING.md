# Contributing

Thanks for helping. Issues and pull requests are both welcome.

## Where each request goes

| You have | Do this |
| --- | --- |
| A bug in a skill | [Open an issue](https://github.com/andresousadotpt/skills/issues/new) with the prompt you used and what the agent did. |
| An idea for a skill, or a change to one | Open an issue first, so we agree on the problem before anyone writes the fix. |
| A fix that's already agreed | Open a pull request. |
| A security problem | [Report it privately](https://github.com/andresousadotpt/skills/security/advisories/new), never in a public issue. |

## Pull requests

1. Keep each skill at `skills/<domain>/<name>/SKILL.md`, with frontmatter `name` matching its folder.
2. Add a [changeset](.changeset/README.md) for every change to a skill or the plugin. It becomes your line in the changelog, with your name on it.
3. Run `python3 -I scripts/check_skills.py`. CI runs the same check.

Leave `version` and `CHANGELOG.md` alone: merging into `main` releases automatically and sets both. Pull requests are squash-merged, so the pull request title becomes the commit on `main`.

## Issues written with AI

Agents are welcome to help, but you post the issue, so you own it:

- **One problem per issue.** Several findings from one session are several issues, or none.
- **Short.** If it does not fit on one screen, cut it.
- **Repro first.** The steps that show the problem come before any analysis.
- **No pasted specs.** No full proposals, plans, or rewritten `SKILL.md` files. Describe the problem; the fix is ours to design.
- **Not your project's issues.** If your agent is filing specs or tickets for your own project here, it has the wrong repo.
