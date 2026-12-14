---
skill: technical-research
bump: patch
---
`technical-research` now finds silent paths more reliably: it searches the callers of a limit across the whole repository, lists each call site in the answer, has fallbacks for finding callers without a clone, and checks what the user says it missed before explaining it.
