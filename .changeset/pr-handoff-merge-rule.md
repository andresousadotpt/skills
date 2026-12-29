---
skill: pr-handoff
bump: minor
---
`pr-handoff` now lets an agent merge without asking when the project's own merge rules allow it and the change touches nothing on a short list of risky things, such as sign-in, personal data or a new dependency. If the agent can't tell, or a question to the owner is open, it doesn't merge. An approval to merge covers only the commit it named.
