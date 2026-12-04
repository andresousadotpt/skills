# Changesets

Every change to a skill or the plugin ships with a changeset: one small file here that becomes a line in [`CHANGELOG.md`](../CHANGELOG.md) at release time.

Add `.changeset/<short-kebab-name>.md`:

```markdown
---
skill: technical-research
bump: patch
---
`technical-research` now links the exact docs section instead of the page.
```

- **`skill`**: the skill's folder name, or `plugin` for changes to the plugin itself (manifests, packaging).
- **`bump`**: `patch` for fixes and wording, `minor` for new behaviour or a new skill, `major` for a rename, removal, or anything that breaks how people use a skill.
- **Body**: one or two sentences on what changed for someone using the skill, not how you changed the file.

One changeset per change; a pull request touching two skills adds two. The release credits whoever opened the pull request (or authored the commit) that added the changeset.
