# Reading the code

For open-source tools, the docs say what the tool is meant to do, and the code at a given version shows what it actually does. When the two disagree, or the code does more than the docs say, tell the user, cite both, and treat the code as the truth for that version.

## How deep to read

- **Check** (the docs say nothing, or are vague, about a claim): get the real code (below), find the function that decides the claim, read it, and link its lines. You are done when the claim links to the lines that decide it. You do not need to look at what calls the function, or at other parts of the project.
- **Trace**, in two kinds. Both start with "Get the real code" and "Find every part", and both end with "Also check". In between:
  - **How it works** (how something behaves from start to finish): follow the path, below.
  - **Edge case** (limits, failures, conflicts, defaults, validation, fallbacks): start from the rule, below.

  You are done when that kind's list under "Done when" is true.

## Get the real code

Fetching a source page with a web tool gives you a summary of one file, usually from the main branch. It cannot show you what else calls that code, so it does not count as reading the code.

- **Find the official repository.** Use the one the project's docs or website names (GitHub, GitLab, Codeberg, Gerrit, a self-hosted server, and so on). A copy on GitHub is fine to read, but link to the official one.
- **Use the release tag** for the version the user asked about (the latest release if they did not say), never the main branch. `git ls-remote --tags <repo-url>` lists the tags on any host.
- **If you have a shell, clone it:** `git clone --depth 1 --branch <tag> <repo-url>`, then search it with grep. This works the same on every git host, and public repositories need no login. Clone even when the host's own CLI or API refuses you.
- **If you cannot clone** (no shell, no git, or the repository is too large), you still need every place that uses the rule, not just the file that defines it. Find them in this order:
  1. The host's code search (`gh search code`, GitLab or Gitea search), or a public search site such as Sourcegraph or grep.app. These usually search the main branch, so open each result at the tag before you cite it.
  2. Raw files at the tag (table below) for the exact lines. Start with the test files next to the rule.
  3. The project's history: search merged pull requests and issues for the rule's name. A silent failure is often named in a pull request title.

  Say in the answer that you could not clone, and which of these you used. If none of them can find every place that uses the rule, the trace is incomplete: name the parts you could not search, tag any claim about them **[AI INFERRED]**, and do not claim that they never do something.
- **No git repository** (only release downloads): download the archive for the version and search it the same way.
- **Link to the exact lines** at the tag, with the file path and line range, in the host's format.

| Host | Raw file at a tag | Line range in a link |
| --- | --- | --- |
| GitHub | `https://raw.githubusercontent.com/<owner>/<repo>/<tag>/<path>` | `#L10-L20` |
| GitLab | `https://<host>/<group>/<project>/-/raw/<tag>/<path>` | `#L10-20` |
| Bitbucket | `https://bitbucket.org/<workspace>/<repo>/raw/<tag>/<path>` | `#lines-10:20` |
| Gitea, Forgejo, Codeberg | `https://<host>/<owner>/<repo>/raw/tag/<tag>/<path>` | `#L10-L20` |
| Gitiles (`*.googlesource.com`) | `https://<host>/<repo>/+/refs/tags/<tag>/<path>?format=TEXT` (base64) | `#10` |

For any other host, find the "raw" or "permalink" button on a file page and copy its URL pattern.

## Find every part

One behaviour often involves several parts of a project: the client that sends the request, the server that applies the rule, and libraries that both of them use. List every part that uses the name you are searching for, and search each one.

Large projects publish who owns which code. Use that list to find the parts instead of guessing:

- **Kubernetes:** `sigs.yaml` in `kubernetes/community` lists each SIG's subprojects, with OWNERS links to the repositories and folders each one owns. The SIG's README in the same repository lists its subprojects, and its KEPs are under `keps/sig-<name>/` in `kubernetes/enhancements`. For example, `kubectl apply` involves kubectl (SIG CLI), the API server, and apimachinery (SIG API Machinery). Cloning `kubernetes/kubernetes` at the release tag gets all three, under `staging/src/k8s.io/`.
- **Other projects:** look for `CODEOWNERS`, `OWNERS`, or `MAINTAINERS` files, and a governance or team page.

## Follow the path (how it works)

1. Start where the user starts: the command, API call, function, or setting they use.
2. Follow each function call from there to the result the question asks about. Read each function; do not guess from its name. Note each place where the path splits on a flag, mode, or state, and which way the user's case goes.
3. When the path moves into another part (client to server, a library, a plugin, a background job), read that part's code at its matching version.
4. When a step can be configured, find its default and where that default is set.

## Start from the rule, not the symptom (edge cases)

The rule is whatever decides the result: a limit, a validation check, a default, a feature flag, a timeout, a permission check, a fallback. The error message or symptom leads you to the one place that fails loudly. Start there, then widen the search:

1. Search from two starting points: the rule itself (its constant, setting, flag, or check function, and every function that reads or wraps it) and the thing it applies to (the field, key, resource, or operation). Each search finds places the other misses.
2. Search for every place that calls those functions, across the whole repository at the tag, not only the part you started in.
3. At each of those places, read what the code does when the check fails. It may return an error, delete, cut short, skip, fall back, retry, or log a message and carry on. Write down each place and what it does. Different places often handle the same failure differently. **Code that handles the failure itself, instead of passing the error back, is a silent failure.** Look hardest at code that runs around the check, or after the main request has already succeeded, often in a different part from the one that shows the error.
4. When something is quietly removed, reset, or no longer updated, find out whether it ever comes back, and when.

## Also check

- **Every alternative you mention.** If the answer covers different modes, flags, commands, or paths, trace each one under the same conditions as the question, not only the default.
- **The tests.** Search the test files for the rule's name and its functions, plus words for the case in question (for a limit: `large`, `max`, `exceed`; for a failure: `error`, `fail`, `retry`, `fallback`; for a default: `default`, `unset`, `empty`). Tests state edge-case behaviour plainly, and show which behaviour the maintainers intend.

## Done when

Both kinds:

- You have searched every part the path goes through.
- You have traced every alternative or fix in the answer under the same conditions as the question.

How it works:

- Each step of the path in the answer, from where the user starts to the result, links to the code that does it, at the tag.
- Each split in the path that matters to the user's case is named, with the condition that decides which way it goes.

Edge case:

- The answer lists every place that uses the rule and what each does when the rule is hit (`file:line` and the result, in the scenario table or the "Looked in" note). A place you skipped then shows up as missing from the list, not as a confident claim.
- Every row of the answer's scenario table links to code, a test, or the docs.
