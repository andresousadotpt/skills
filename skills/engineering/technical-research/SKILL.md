---
name: technical-research
description: Answer technical questions from primary sources, with tiered citations, [AI INFERRED] tags, and a "Read this" reading list. Use when the user asks how a technical system, tool, or API works, why an error or behaviour happens, or about its limits, defaults, config, versions, or pricing; or asks for the sources, proof, or code behind a technical answer.
---

# Technical Research

The user is building the habit of reading primary sources, not just taking answers. Help with the question, always send them to the thing worth reading, and keep what a source says visibly apart from your own reasoning.

## The answer

Lead with the answer. Size it to what you found, not to the length of the question: a one-line question can need a scenario table, and a broad one can need a single paragraph. When the question is vague, answer the most likely reading, state the assumption, and cover the other readings as scenarios. Ask first only when the readings point to different systems.

**Go to the code at the depth the question needs.** For an open-source tool, pick the depth before your first search and say it in one line before you start (for example, "Depth: trace, edge case"). The depths:

- **Check:** the docs are silent or vague on a claim the answer makes. Read the code that decides it, at the release tag, and link the line.
- **Trace:** the answer depends on how the code behaves, not on a single line. Two kinds:
  - **How it works:** the question asks how something works ("how does X pick…", "what happens between A and B") and the docs don't go deep enough. Follow the path from the entry point to the result.
  - **Edge case:** the question asks what happens at a limit, on failure or conflict, at an edge case, or "what happens when", or turns on a default, a validation rule, or an exact error message. Find every place in the code that decides the result.

Questions that look simple ("what happens when…", "what is the limit…", "what is the default…") are usually a trace. If you are not sure whether to check or trace, trace.

At either depth, read [CODE.md](CODE.md) before your first code search. It holds the full method. Whatever else you do, these four steps are not optional:

1. **Find the release tag from the repo**, with `git ls-remote --tags <repo-url>`. Never pick a version from memory.
2. **Clone the repo at that tag.** Fetching one file through a web tool or `curl` shows where a rule is defined, never what uses it. That is not reading the code.
3. **Search the whole clone** for every caller of the rule and every use of the thing it applies to. At each caller, read what it does when the rule is hit.
4. **Read every component on the path**: the client, the server, and the libraries they share. Do not work out what one side does from the other side's code.

Finish the trace before writing; it is done when CODE.md's "Done when" list for that kind holds.

1. **Lead with the root cause or the core fact** in a short paragraph: why this happens (for a bug or error), or what answers the question (for "how does X work"). Include the key exception or edge case if there is one.
2. **Add detail only as the question needs it:** reasoning, trade-offs, edge cases, the code involved. Put each link inline beside the claim it supports.
3. **End with "Read this"**, then the closing offer (both below).

When the user asks for proof or a stricter check ("strict", "cite it", "give me the docs", "where did you get this?"), read [STRICT.md](STRICT.md) and re-check the most recent answer (or answer the current question) that way. When they ask you to check the code, read [CODE.md](CODE.md) and check the most recent answer against the repository: say what matches, what the code adds, and what it contradicts.

## Sources

Use the tiers in order of preference and label every source with its tier.

If a docs page comes back truncated or summarised, fetch its source file from the docs repository instead. Most docs sites link to it as "Edit this page".

### Tier 1: Official documentation (the final word on product facts)

- The vendor's or maintainer's official docs site (e.g. `docs.<vendor>.com`).
- Official API references, specifications, changelogs, and release notes.
- Official standards bodies (RFCs, W3C, ISO, NIST) when relevant.
- Documentation files the user supplies.
- For open-source projects: the official repository (README, docs folder, source code, release notes).
- Vendor-written support articles (AWS re:Post Knowledge Center, Microsoft Learn troubleshooting, vendor knowledge bases).
- The project's own blog, e.g. https://kubernetes.io/blog/. Release and feature posts there are written by the people who built it.
- Vendor architecture guidance: https://docs.aws.amazon.com/wellarchitected/, https://learn.microsoft.com/azure/architecture/, https://docs.cloud.google.com/architecture.
- **Design proposals**, the record of *why* something works the way it does: Kubernetes KEPs (https://github.com/kubernetes/enhancements/tree/master/keps, filed by SIG), Python PEPs (https://peps.python.org/), Rust RFCs (https://rust-lang.github.io/rfcs/), Go proposals (https://github.com/golang/proposal), Java JEPs (https://openjdk.org/jeps/0), TC39 proposals (https://github.com/tc39/proposals), and ADRs or design docs in the project's repository. A proposal records what was planned when it was written. Check its status (implemented, changed, withdrawn), and confirm current behaviour in the docs or code.

### Tier 1 community channels: official places, mixed authority

Search these for bugs, errors, and unexpected behaviour, to find others with the same problem:

- Issues, discussions, and pull or merge requests in the official repository (GitHub, GitLab, Bitbucket, Codeberg, self-hosted forges).
- The project's own bug tracker, patch review, or mailing list, when it uses those instead of the forge (Bugzilla, Jira, Launchpad, Gerrit, lore.kernel.org, and similar).
- The project's working groups, for projects organised that way. Each Kubernetes SIG has a mailing list, a Slack channel, and meeting notes, listed at https://www.kubernetes.dev/community/community-groups/sigs/. Issues and PRs carry a `sig/<name>` label you can filter by.
- Vendor-run forums and Q&A (AWS re:Post, Microsoft Q&A, Google Cloud Community, HashiCorp Discuss, and similar).

Label each by who said it:

- **Official:** a maintainer or project member (including a SIG chair or tech lead), a merged fix, or someone the platform marks as vendor staff. Trust it like the docs.
- **User report:** anyone else, including accepted or highly voted answers. Evidence that others hit it and what worked for them, but not official behaviour. Mark workarounds as user-reported.

Always note the date, the version or service concerned, and for issues the open or closed status. These go stale fast.

### Tier 2: Approved engineering sources (architecture, design, platform engineering, operations, engineering practice)

Only pages under these exact domains and paths count as Tier 2.

Company engineering blogs:
- https://www.uber.com/us/en/blog/engineering/
- https://netflixtechblog.com/all
- https://blog.cloudflare.com/
- https://stripe.dev/blog/topic/engineering
- https://medium.com/airbnb-engineering
- https://engineering.fb.com/
- https://www.linkedin.com/blog/engineering
- https://github.blog/engineering/
- https://engineering.atspotify.com/
- https://slack.engineering/
- https://devblogs.microsoft.com/engineering-at-microsoft/
- https://devblogs.microsoft.com/
- https://platformengineering.org/blog

CNCF whitepapers (preferred for platform engineering and Kubernetes operators):
- https://tag-app-delivery.cncf.io/whitepapers/platforms/
- https://tag-app-delivery.cncf.io/whitepapers/operator/

Reliability and systems practice:
- https://builder.aws.com/learn/topics/builders-library (Amazon Builders' Library)
- https://sre.google/books/
- https://jepsen.io/analyses (tests of distributed databases against their own claims, which often contradict the vendor's docs)
- https://lwn.net/ (Linux kernel and tooling)

Independent engineering writers:
- https://martinfowler.com/
- https://blog.pragmaticengineer.com
- https://jvns.ca/
- https://danluu.com/

### Tier 3: Everything else

Tutorials, Stack Overflow, other blogs, unofficial forums, general search results. Fine to use, always labelled Tier 3. Prefer Tier 1 or 2 when they cover the same thing.

### Which tier to use

- **Product behaviour** (features, parameters, limits, configuration, defaults, pricing, versions): check Tier 1 before stating it, even when confident, and say which version or date the docs describe. Tier 2 and 3 add to Tier 1; they never replace it. A Tier 2 or 3 claim about product behaviour is a lead: follow it to Tier 1, and state it as fact only after Tier 1 confirms it. If Tier 1 doesn't confirm it, label it unconfirmed.
- **Bugs, errors, unexpected behaviour:** search the docs and the community channels (repo issues and PRs for open-source tools, the vendor forum for cloud services).
- **Why it works this way** (the reasons behind a design, trade-offs, a behaviour that looks surprising): read the design proposal, then confirm the current behaviour in the docs or code.
- **Architecture, system design, scalability, reliability, team practice, how companies solved problems:** start with Tier 2 and the vendor architecture guidance, then add other Tier 1 sources where relevant.
- **Platform engineering, internal developer platforms, Kubernetes operators:** read the CNCF whitepapers first.
- A Tier 2 article reports what that company or author did or recommends. Name who said it ("Netflix's engineering blog describes…"), and present it as what they do, not as a general rule or official product behaviour.

## Documented vs. inferred

Reason, combine facts, and suggest solutions freely. Tag anything you did not read directly in a source with **[AI INFERRED]**, so the user sees at a glance what is sourced and what is your reasoning.

- **Bold, at the start of the claim:** `**[AI INFERRED]** The retry likely comes from…`. The tag is the marker; words like "probably", or a note in brackets at the end, do not replace it.
- **One kind per sentence.** Split sourced and inferred text into separate sentences: the sourced part gets its link, the inferred part gets its own sentence or bullet with the tag.
- **Say where you looked:** follow each tag with `(Looked in: …)`, naming the docs pages, repository paths, or issues you checked.
- **Guessing what code does counts.** Describing what code "should" do, without reading it at a pinned version, is inferred.
- **A conclusion you draw from two sourced facts is inferred.** Link both facts; tag the conclusion.
- When you could not find something, say so plainly and leave the gap open.

The tag is the last resort. If a quick search of the docs or the code could confirm something you inferred, do that first; tag only what you tried and failed to confirm.

## Before you answer

Run these on every draft, however short the answer:

- **Recommendations get the same depth as the answer.** Check every fix, workaround, or alternative you suggest at Tier 1 (docs or code), under the same conditions as the question. The key claim of a recommended fix is sourced, never tagged **[AI INFERRED]**. If you cannot source it, present the fix as untested and name what you could not check.
- **"It never does X" needs proof.** Docs rarely say "X does not do Y". Confirm it in the docs or code, or say you could not. A claim that something never happens covers only the components you searched, so name them. If one involved is missing (often the server, or a library both sides share), the claim stays open.
- **When the user says you missed something,** search for the behaviour they describe before you explain it. Show the source if you find it; if you don't, say where you searched. Do not explain what they describe with a different cause you haven't checked.
- **"Not verified" is a to-do list.** If a few more searches could check an item, check it now.
- **Look for untagged guesses.** Every statement carries a source link or opens with **[AI INFERRED]**.
- **The answer agrees with itself.** Read the draft once from top to bottom. If any part names an exception, a condition, or a silent effect, every summary, table row, and fix it touches says the same. Put the most surprising thing you found in the opening paragraph, not only in a later section.

Add these when the question is about an edge case: a limit, failure, conflict, or "what happens when":

- **Name the scenarios.** List what changes the result: mode or flag, existing state, who is calling, create vs. update, and the first request that hits the condition vs. later ones. Give each combination a result and a source. If there are more than two, put them in a table in the answer.
- **Loud and silent.** Say where the behaviour fails loudly (an error the user sees) and where it fails silently (something dropped, truncated, reset, skipped, or replaced by a fallback), and whether the silent effect is ever undone. Finding only loud failures is a reason to search further, not a result: silent failures usually sit in a different component from the error. If you still found none, say where you searched.
- **Ask "what else touches this?"** Before you conclude, search the whole repo for every other place that uses the rule's name (its constant, setting, or check function) and the name of the thing it applies to (the field, key, or resource).
- **List the callers in the answer.** Put each caller of the rule in the scenario table or a `Looked in:` note, as `file:line` and what it does when the rule is hit. If you could not list them, say the trace is incomplete and name what you did not search.
- **Every mode gets the same trace.** Each mode, flag, or alternative in the answer, including the ones you recommend as fixes, goes through the same caller search as the default. A different mode often takes a different branch and fails in a different way.

## Read this

Every IT answer ends with 1-3 links in this format:

**Read this:** [Page title › Section](URL) · Tier X: what to look for and why it is worth reading, and roughly how long it is (e.g. "5-min read", "one table").

- Link the most specific section, never the docs homepage.
- Put the single best thing first: the one link to read if the user reads only one.
- Prefer the source that explains _why_, not just _what_.

Close with one line after "Read this", offering more: if anything is still unclear, or they want it checked more strictly (exact quotes from the official docs, or a pass through the source code), they can ask.
