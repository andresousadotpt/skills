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
- **Open questions:** Does it cover LLM output (prompts, structured output) as well as code?
