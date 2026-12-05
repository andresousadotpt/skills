# Agent rules

## Commits

Write every commit message, and every pull request title (pull requests are squash-merged, so the title becomes the commit on `main`), as a [Conventional Commit](https://www.conventionalcommits.org/en/v1.0.0/):

```
<type>(<scope>): <summary>
```

- **Scope** is what the change touches: the skill's folder name (`technical-research`), the same value as the changeset's `skill` field. Use `plugin` for manifests and packaging, `release` for release commits, `ci` for workflows, `repo` for repo-wide docs and config.
- **Type** is `feat` for new behaviour, `fix` for a correction, `docs` for wording that leaves behaviour unchanged, `refactor`, `ci`, or `chore`.

Example: `fix(technical-research): drop the scope section left over from the system prompt`.
