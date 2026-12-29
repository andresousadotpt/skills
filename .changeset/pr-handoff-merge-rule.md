---
skill: pr-handoff
bump: minor
---
`pr-handoff` now lets an agent merge without asking when the owner's own rules for that project allow that kind of change. In every other case, or when the agent can't tell, it still asks first. An approval to merge covers only the commit it named.
