# Reading the code

For open-source tools, the docs say what the tool is meant to do, and the code at a given version shows what it actually does. When the two disagree, or the code does more than the docs say, tell the user, cite both, and treat the code as the truth for that version.

## How deep to read

- **Check** (the docs say nothing, or are vague, about a claim): get the real code (below), find the function that decides the claim, read it, and link its lines. You are done when the claim has a permalink to the lines that decide it. You do not need its callers or other components.
- **Trace**, in two kinds. Both start with "Get the real code" and "Find every component", and both end with "Also check". In between:
  - **How it works** (how something behaves from start to finish): follow the path, below.
  - **Edge case** (limits, failures, conflicts, defaults, validation, fallbacks): start from the rule, below.

  You are done when that kind's list under "Done when" is true.

## Get the real code

Fetching a source page with a web tool gives you a summary of one file, usually on the default branch. It cannot show you its callers, so it does not count as reading the code.

- **Find the official repo.** Use the one the project's docs or website names (GitHub, GitLab, Codeberg, Gerrit, a self-hosted server, and so on). A GitHub mirror is fine to read, but link to the official repo.
- **Pin to the release tag** for the version the user asked about (the latest release if they did not say), never the default branch. `git ls-remote --tags <repo-url>` lists the tags on any host. Take the tag from that list, never from memory: the version you remember is usually several releases old.
- **If you have a shell, clone it:** `git clone --depth 1 --branch <tag> <repo-url>`, then search it with grep. This works the same on every git host, and public repos need no auth. Clone even when the host's own CLI or API refuses you.
- **If you cannot clone** (no shell, no git, or the repo is too large), you still need the callers, not just the file that defines the rule. Find them in this order:
  1. The host's code search (`gh search code`, GitLab or Gitea search), or a public search site such as Sourcegraph or grep.app. These usually search the default branch, so open each result at the tag before you cite it.
  2. Raw files at the tag (table below) for the exact lines. Start with the test files next to the rule.
  3. The project's history: search merged PRs and issues for the rule's name. A silent failure is often named in a PR title.

  Say in the answer that you could not clone, and which of these you used. If none of them can list the callers, the trace is incomplete: name the components you could not search, tag any claim about them **[AI INFERRED]**, and do not claim that they never do something.
- **No git repo** (release tarballs only): download the tarball for the version and search it the same way.
- **Link permalinks** at the tag, with the file path and line range, in the host's format.

| Host | Raw file at a tag | Line range in a permalink |
| --- | --- | --- |
| GitHub | `https://raw.githubusercontent.com/<owner>/<repo>/<tag>/<path>` | `#L10-L20` |
| GitLab | `https://<host>/<group>/<project>/-/raw/<tag>/<path>` | `#L10-20` |
| Bitbucket | `https://bitbucket.org/<workspace>/<repo>/raw/<tag>/<path>` | `#lines-10:20` |
| Gitea, Forgejo, Codeberg | `https://<host>/<owner>/<repo>/raw/tag/<tag>/<path>` | `#L10-L20` |
| Gitiles (`*.googlesource.com`) | `https://<host>/<repo>/+/refs/tags/<tag>/<path>?format=TEXT` (base64) | `#10` |

For any other host, find the "raw" or "permalink" button on a file page and copy its URL pattern.

## Find every component

One behaviour often involves several components: the client that sends the request, the server that applies the rule, and libraries that both of them use. List every component that uses the name you are searching for, and search each one.

Large projects publish who owns which code. Use that list to find the components instead of guessing:

- **Kubernetes:** `sigs.yaml` in `kubernetes/community` lists each SIG's subprojects, with OWNERS links to the repos and folders each one owns. The SIG's README in the same repo lists its subprojects, and its KEPs are under `keps/sig-<name>/` in `kubernetes/enhancements`. For example, `kubectl apply` involves kubectl (SIG CLI), the API server, and apimachinery (SIG API Machinery). Cloning `kubernetes/kubernetes` at the release tag gets all three, under `staging/src/k8s.io/`.
- **Other projects:** look for `CODEOWNERS`, `OWNERS`, or `MAINTAINERS` files, and a governance or team page.

## Follow the path (how it works)

1. Find the entry point the user touches: the command, API call, function, or setting.
2. Follow each function call from there to the result the question asks about. Read each function; do not guess from its name. Note where the path branches on a flag, mode, or state, and which branch the user's case takes.
3. When the path moves into another component (client to server, a library, a plugin, a background job), read that component's code at its matching version.
4. When a step can be configured, find its default and where that default is set.

## Start from the rule, not the symptom (edge cases)

The rule is whatever decides the result: a limit, a validation check, a default, a feature flag, a timeout, a permission check, a fallback. The error message or symptom leads you to the one place that fails loudly. Start there, then widen the search:

1. Search from two starting points: the rule itself (its constant, setting, flag, or check function, and every function that reads or wraps it) and the thing it applies to (the field, key, resource, or operation). Each search finds places the other misses.
2. Search for every caller of those functions, across the whole repo at the tag, not only the component you started in.
3. At each caller, read what it does when the check fails. It may return an error, delete, truncate, skip, fall back, retry, or log a message and carry on. Write down each caller and what it does. Different callers often handle the same failure differently. **A caller that handles the failure itself, instead of returning the error, is a silent failure.** Look hardest at wrappers and at code that runs after the main request has already succeeded, often in a different component from the one that shows the error.
4. When something is quietly removed, reset, or no longer updated, find out whether it ever comes back, and when.

## Also check

- **Every alternative you mention.** If the answer covers different modes, flags, commands, or paths, trace each one under the same conditions as the question, not only the default.
- **The tests.** Search the test files for the rule's name and its functions, plus words for the case in question (for a limit: `large`, `max`, `exceed`; for a failure: `error`, `fail`, `retry`, `fallback`; for a default: `default`, `unset`, `empty`). Tests state edge-case behaviour plainly, and show which behaviour the maintainers intend.

## Done when

Both kinds:

- The tag came from the repo's tag list, and you searched a clone at that tag (or said why you could not, and what you used instead).
- You have searched every component the path goes through.
- You have traced every alternative or fix in the answer under the same conditions as the question.

How it works:

- Each step of the path in the answer, from the entry point to the result, has a permalink to the code that does it, at the tag.
- Each branch that matters to the user's case is named, with the condition that selects it.

Edge case:

- The answer lists every caller of the rule and what each does when the rule is hit (`file:line` and the result, in the scenario table or the "Looked in" note). A caller you skipped then shows up as missing from the list, not as a confident claim.
- Every row of the answer's scenario table links to code, a test, or the docs.
