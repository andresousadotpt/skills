---
skill: technical-research
bump: patch
---
`technical-research` now names the depth before it searches, and always takes the release tag from the repo, clones it, and searches every caller of the rule. It also lists the callers in edge-case answers and checks that the answer agrees with itself, so a silent failure found in one section is not contradicted in another.
