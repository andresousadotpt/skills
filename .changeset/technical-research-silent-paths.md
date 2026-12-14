---
skill: technical-research
bump: patch
---
`technical-research` no longer treats every question as a question about a limit. Code traces come in two kinds: "how it works" follows the path from entry point to outcome, and "edge case" searches from the rule that decides the outcome (a limit, check, default, flag, timeout, or fallback), lists every call site in the answer, and has fallbacks for finding callers without a clone. The pre-answer checklist is split into checks for every answer and checks for edge-case questions only. When the user says something was missed, it searches for that before explaining it.

The skill's instructions are rewritten in plain English (following ISO 24495-1): academic or niche words like "call site", "canonical repo", and "rationale" become everyday ones, while words engineers use daily (pin, caller, permalink) stay.
