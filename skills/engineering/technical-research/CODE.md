# Reading the code

For open-source tools, the docs describe the intended behaviour; the code at a given version is the actual behaviour. When they disagree, or the code goes beyond the docs, say so clearly, cite both, and treat the code as the actual behaviour for that version.

## Two depths

- **Check** (the docs are silent or vague on a claim): get the real code (below), find the function that decides the claim, read it, and link the lines. Done when the claim has a permalink to the code that decides it. Callers, components, and scenarios are not needed.
- **Trace** (limits, failures, conflicts, edge cases, defaults, validation): everything in this file. Done when the "Done when" list at the end holds.

## Get the real code

A web fetch of a source page returns a summary of one file, usually on the default branch. It cannot show you callers, so it does not count as reading the code.

- **Find the canonical repo.** Use the one the project's docs or website names (GitHub, GitLab, Codeberg, Gerrit, a self-hosted forge, and so on). A GitHub mirror is fine for reading, but cite the canonical host.
- **Pin to the release tag** matching the version in question (the latest release if none is given), never the default branch. `git ls-remote --tags <repo-url>` lists the tags on any host.
- **With a shell, clone:** `git clone --depth 1 --branch <tag> <repo-url>`, then grep. This works the same on every git host, and public repos need no auth. Clone even when a host's CLI or API refuses you.
- **When you cannot clone** (no shell, no git access, or the repo is too large), you still need the callers, not just the file that defines the limit. Get them, in this order:
  1. The host's code search (`gh search code`, GitLab or Gitea search), or a public index such as Sourcegraph or grep.app. These usually index the default branch, so open each hit at the tag before citing it.
  2. Raw files at the tag (table below) for the exact lines, starting with the test files next to the check.
  3. The project's history: search merged PRs and issues for the constant and the check function's name. A silent path is often named in a PR title.

  Say in the answer that you could not clone and which of these you used. If none of them can list the callers, the trace is partial: name the components you could not search, tag any caller claim **[AI INFERRED]**, and make no negative claim about those components.
- **No git repo** (release tarballs only): download the tarball for the version and search it the same way.
- **Link permalinks** at the tag with the file path and line range, in the host's format.

| Host | Raw file at a tag | Line range in a permalink |
| --- | --- | --- |
| GitHub | `https://raw.githubusercontent.com/<owner>/<repo>/<tag>/<path>` | `#L10-L20` |
| GitLab | `https://<host>/<group>/<project>/-/raw/<tag>/<path>` | `#L10-20` |
| Bitbucket | `https://bitbucket.org/<workspace>/<repo>/raw/<tag>/<path>` | `#lines-10:20` |
| Gitea, Forgejo, Codeberg | `https://<host>/<owner>/<repo>/raw/tag/<tag>/<path>` | `#L10-L20` |
| Gitiles (`*.googlesource.com`) | `https://<host>/<repo>/+/refs/tags/<tag>/<path>?format=TEXT` (base64) | `#10` |

For any other host, find the "raw" or "permalink" button on a file page and copy its URL pattern.

## Find every component

A behaviour often spans several pieces: the client that builds the request, the server that enforces the rule, and the shared libraries both import. List every component that touches the identifier and search each one.

Large projects publish who owns which code. Use that map to find the components instead of guessing:

- **Kubernetes:** `sigs.yaml` in `kubernetes/community` lists each SIG's subprojects, with OWNERS links to the repos and paths each one owns. The SIG's README in the same repo lists its subprojects, and its KEPs are under `keps/sig-<name>/` in `kubernetes/enhancements`. For example, a Kubernetes apply involves kubectl (SIG CLI), and the API server and apimachinery (SIG API Machinery). Cloning `kubernetes/kubernetes` at the release tag gets all three, under `staging/src/k8s.io/`.
- **Elsewhere:** look for `CODEOWNERS`, `OWNERS`, or `MAINTAINERS` files, and a governance or team page.

## Search from the limit, not the error

The error string leads to the one path that fails loudly. Start there, then widen the search:

1. Grep from two starting points: the limit itself (the constant, config key, or flag, and every function that reads or wraps it) and the thing it limits (the field, key, or resource name). Each finds call sites the other misses.
2. Grep for every caller of those functions, across the whole repository at the tag, not only the component you started in.
3. At each call site, read what the caller does when the check fails. It may return an error, delete, truncate, skip, fall back, retry, or log and continue. Record each call site and what it does. Different callers often handle the same condition differently. **A caller that handles the failure itself instead of returning it is a silent path.** Look hardest at wrappers and post-processing steps that run after the main request has already succeeded, often in a different component from the one that rejects loudly.
4. For anything that is quietly removed, reset, or no longer maintained, find out whether it is ever restored, and under what condition.

## Go deep

- **Every alternative you mention.** If the answer involves different modes, flags, commands, or paths, trace each one under the same edge case, not just the default path.
- **The tests.** Grep test files for the identifier and the function names, plus words like `large`, `limit`, `max`, and `exceed`. Tests state edge-case behaviour as plain assertions, and they show which behaviour the maintainers intend.

## Done when

- Every call site of the limit or check is listed with what it does on failure, and that list is in the answer (`file:line` and the outcome, in the scenario table or the "Looked in" note). A step you skipped then shows up as a missing call site, not as a confident claim.
- Every component in the request path has been searched.
- Every alternative or fix in the answer has been traced under the same edge case.
- Every row of the answer's scenario list has a code, test, or docs reference.
