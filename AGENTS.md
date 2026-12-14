# Agent rules

## Commits

Write every commit message, and every pull request title (pull requests are squash-merged, so the title becomes the commit on `main`), as a [Conventional Commit](https://www.conventionalcommits.org/en/v1.0.0/):

```
<type>(<scope>): <summary>
```

- **Scope** is what the change touches: the skill's folder name (`technical-research`), the same value as the changeset's `skill` field. Use `plugin` for manifests and packaging, `release` for release commits, `ci` for workflows, `repo` for repo-wide docs and config.
- **Type** is `feat` for new behaviour, `fix` for a correction, `docs` for wording that leaves behaviour unchanged, `refactor`, `ci`, or `chore`.

Example: `fix(technical-research): drop the scope section left over from the system prompt`.

## Writing

Write everything in this repo in plain English, following [ISO 24495-1](https://www.iso.org/standard/78907.html): skills and the files they point to, docs, changesets, commit messages, and pull requests. The readers are the user and the agent running the skill, so use words both already know.

- Use the words engineers say every day, even when they are jargon: pin, caller, permalink, repo, PR, default branch, mirror, component, entry point, branch, wrapper, truncate, edge case, fallback, release tag. They are short and both readers know them.
- Replace academic or niche words with plain ones: "caller", not "call site"; "official repo", not "canonical repo"; "name", not "identifier"; "the reasons behind a design", not "rationale"; "add to", not "supplement"; "fails silently", not "degrades silently".
- Keep commands and code (`git clone`, `grep`) and a skill's own labels (Tier 1, `[AI INFERRED]`) as they are.
- Write short sentences in the active voice, and use headings that say what is under them.
