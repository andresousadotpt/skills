# Skill ideas

Rough ideas for skills that don't exist yet. Keep each one short: the idea and what it might do. Working out how to build it comes later, through research and iteration.

## Template

```markdown
## <name>

- **Idea:** what the skill is for and when we'd use it.
- **What it might do:** possible directions, not a design.
- **Open questions:** optional.
```

## determinism

- **Idea:** bring determinism to the work an agent does. The code it writes can't come out identical every time, so the goal is to surround the work with deterministic guardrails that constrain and check it.
- **What it might do:**
  - Add or tighten linters, formatters and type checkers, so style and a whole class of mistakes are settled by tools, not by the model.
  - Replace repeated agent judgment with scripts, e.g. generate a file with code instead of having the agent write it each time.
  - Pin what varies between runs: versions, seeds, ordering, timestamps, output schemas.
  - Add checks that fail when output drifts, like tests, snapshots or schema validation.
  - Reuse tested code from [Canon](https://github.com/andresousadotpt/canon) instead of generating it: search the catalog before writing general-purpose code, start from a pinned snippet, and adapt it. The `canon` skill covers how.
- **Open questions:** Does it cover LLM output (prompts, structured output) as well as code?

## retro

- **Idea:** after finishing a piece of work, the agent looks back over what it built and checks it against a short checklist, so lessons and reusable pieces don't get lost when the session ends.
- **What it might do:**
  - Walk a checklist: what worked, what was harder than expected, what it would do differently.
  - Check for reuse: did it write code that already exists elsewhere in the codebase, or in [Canon](https://github.com/andresousadotpt/canon)?
  - Spot snippet candidates: code that's general enough to help other codebases. If it finds one, draft a Canon entry and hand it to the human to open the PR. The `canon` skill covers how to contribute.
- **Open questions:** When should it run: at the end of every task, or only when asked? How does it avoid suggesting a snippet for code that's only useful in this one project?

## reuse

- **Idea:** scan a codebase for duplicated code and repeated patterns, and suggest how to make them reusable. Where general-purpose code already exists in [Canon](https://github.com/andresousadotpt/canon), point to it; where it doesn't, propose contributing it.
- **What it might do:**
  - Find code repeated across files: copy-pasted helpers, near-identical functions, the same pattern solved three different ways.
  - Suggest a shared module, helper or pattern for each cluster, with the call sites it would replace.
  - Check each general-purpose piece against Canon: swap in a pinned snippet when one fits, and flag the gap when none does.
  - For gaps, draft a Canon entry and hand it to the human to open the PR. The `canon` skill covers how.
  - Present the findings as a self-contained HTML report written to the temp directory and opened for the user, like Matt Pocock's `improve-codebase-architecture` does, then dig into whichever finding the user picks.
- **Open questions:** How does it tell real duplication from code that only looks alike? Where does it end and `retro` begin: is `retro` the same check scoped to one task's changes? Does it share vocabulary with `codebase-design`, or stay focused on reuse rather than module depth?
