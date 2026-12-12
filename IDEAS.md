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

## teach

- **Idea:** teach the user a new concept or skill over several sessions, like Matt Pocock's [`teach`](https://github.com/mattpocock/skills/tree/main/skills/productivity/teach). The workspace holds the learning state, so each session picks up where the last one stopped.
- **What it might do:**
  - Start from a mission: ask why the user wants to learn this, and tie every lesson back to it.
  - Keep learning records of what the user already knows, and use them to choose the next lesson at the edge of what they can do.
  - Build each lesson from vetted primary sources and cite them, the way `technical-research` does, instead of relying on what the model remembers.
  - Write short, self-contained HTML lessons and cheat sheets, with quizzes that use retrieval practice and spacing.
  - Teach knowledge first, then build skills through tight feedback loops: exercises the user does and the agent checks.
- **Open questions:** Should it reuse `technical-research` for sourcing, or carry its own rules? Does the workspace live in its own folder, or inside the project the user is learning for? How much of Matt's file layout (mission, resources, learning records) is worth keeping?

## writing-style

- **Idea:** make text an agent writes for people read like a person wrote it. Today it's easy to spot: puffed-up wording, a summary closing every section, the same sentence shapes over and over. `writing-for-agents` covers text that agents read. This one covers text that humans read: PR bodies, docs, READMEs, emails, issue comments.
- **What it might do:**
  - Build on [blader/humanizer](https://github.com/blader/humanizer), an existing skill that rewrites text using Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), the field guide WikiProject AI Cleanup uses to catch chatbot prose.
  - Ground the positive rules in published writing standards rather than taste:
    - [ISO 24495-1:2023](https://www.iso.org/standard/78907.html), _Plain language — Part 1: Governing principles and guidelines_. The closest thing to an ISO for writing. Its principles: readers get what they need (relevant), can find it (findable), can understand it, and can use it.
    - [ASD-STE100](https://www.asd-ste100.org/) Simplified Technical English. Issue 9 (January 2025) made it an international standard. It's a controlled language with a fixed dictionary and writing rules, like one topic per sentence and active voice for instructions. Too strict for most prose, but its rules are concrete enough to check. An `asd-ste100` skill already exists that could cover this part.
    - The [US federal plain language guidance](https://digital.gov/guides/plain-language) (formerly plainlanguage.gov), written to support the Plain Writing Act of 2010.
    - On the RFC side, [RFC 7322](https://www.rfc-editor.org/rfc/rfc7322) (the RFC Style Guide) and [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119)/[RFC 8174](https://www.rfc-editor.org/rfc/rfc8174) (MUST, SHOULD, MAY). These cover formatting and requirement wording, not prose style, so they only help with specs.
    - House style guides like the [Google developer documentation style guide](https://developers.google.com/style) and the [Microsoft Writing Style Guide](https://learn.microsoft.com/style-guide/welcome/). They aren't standards, but they're specific and widely used.
  - Work two ways: a checklist the agent follows while writing, and a review pass that finds the tells in a draft and rewrites them.
  - Keep the tell list as a file the skill loads, so it's easy to update as models change how they write.
- **Open questions:** Should "human" mean plain language in general, or the user's own voice, learned from samples of their writing? Should it trigger on its own whenever the agent writes for people, or only when asked? The Wikipedia guide says its signs are hints, not proof, so how do we stop the skill from stripping out things good human writers also do? Can we measure the result, e.g. blind comparisons, rather than trusting the checklist?

## code-review-reusability (rename me for easier skill name, or more specific skill name)

- **Idea:** Like ponytail, but can we have a way (a tool? just this skill?) to be able to analyze a codebase for code that can be reused.
- **What it might do:**
- **Open questions:** Can we somehow make this output deterministic, with deterministic tool? Kinda hard, since a code could indeed be reused but just coded differently, but fundamentally does the same.
