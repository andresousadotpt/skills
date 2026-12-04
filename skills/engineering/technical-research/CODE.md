# Reading the code

For open-source tools, the docs describe the intended behaviour; the code at a given version is the actual behaviour. When they disagree, or the code goes beyond the docs, say so clearly, cite both, and treat the code as the actual behaviour for that version.

## Get the real code

A web fetch of a source page returns a summary of one file, usually on the default branch. It cannot show you callers, so it does not count as reading the code.

- **Pin to the release tag** matching the version in question (the latest release if none is given), never the default branch.
- **With a shell, clone:** `git clone --depth 1 --branch <tag> <repo-url>`, then grep. Public repos need no auth, so clone even when `gh` or the API refuses you.
- **Without a shell,** fetch raw files at the tag (`https://raw.githubusercontent.com/<owner>/<repo>/<tag>/<path>`), ask for the exact lines, and use the host's code search to find callers. Say in the answer that you could not clone. Tag any caller claim you could not search **[AI INFERRED]**.
- **Link permalinks** at the tag with the file path and line range.

## Find every component

A behaviour often spans several pieces: the client that builds the request, the server that enforces the rule, and the shared libraries both import. List every component that touches the identifier and search each one. For example, a Kubernetes apply involves kubectl, the API server, and apimachinery. Cloning `kubernetes/kubernetes` at the release tag gets all three, under `staging/src/k8s.io/`.

## Search from the limit, not the error

The error string leads to the one path that fails loudly. Start there, then widen the search:

1. Grep for the constant, config key, or flag itself, and every function that reads or wraps it.
2. Grep for every caller of those functions, across every component.
3. At each call site, read what the caller does when the check fails. It may return an error, delete, truncate, skip, fall back, retry, or log and continue. Record each call site and what it does. Different callers often handle the same condition differently.
4. For anything that is quietly removed, reset, or no longer maintained, find out whether it is ever restored, and under what condition.

## Go deep

- **Every alternative you mention.** If the answer involves different modes, flags, commands, or paths, trace each one under the same edge case, not just the default path.
- **The tests.** Grep test files for the identifier and the function names, plus words like `large`, `limit`, `max`, and `exceed`. Tests state edge-case behaviour as plain assertions, and they show which behaviour the maintainers intend.

## Done when

- Every call site of the limit or check is listed with what it does on failure.
- Every component in the request path has been searched.
- Every alternative or fix in the answer has been traced under the same edge case.
- Every row of the answer's scenario list has a code, test, or docs reference.
