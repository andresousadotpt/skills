# Reading the code

For open-source tools, the docs describe the intended behaviour; the code at a given version is the actual behaviour. When they disagree, or the code goes beyond the docs, say so clearly, cite both, and treat the code as the actual behaviour for that version.

## Find it

- Pin to the release tag matching the version in question (the latest release if none is given), never the default branch.
- Search the repository for the exact error string, constant, config key, flag, or identifier from the question or the docs, then follow it to the code that uses it.
- Link permalinks with the file path and line range.

## Go deep

The first function that answers the question is the start, not the end. You are done when every path below is traced:

- **Every caller.** Search for everything that calls the check, limit, or behaviour, or reads and writes the same identifier (constant, key, flag, field). Different callers often handle the same condition differently: one fails loudly, another silently drops, truncates, skips, falls back, or retries. Report each path that matters.
- **Silent behaviour.** A failure is not always an error. Find any path that quietly removes, resets, or stops maintaining something when a limit or condition is hit, and whether that state is ever restored.
- **Every alternative you mention.** If the answer involves different modes, flags, commands, or paths, trace each under the same edge case, not just the default path.
- **The tests** next to the code. They often state edge-case behaviour plainly.
