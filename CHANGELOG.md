# Changelog

Changes to each skill, newest first. Written from [changesets](.changeset/README.md) at release time.

## 1.3.0 (2026-12-29)

### `pr-handoff`

- [#6](https://github.com/andresousadotpt/skills/pull/6) [`acff1a5`](https://github.com/andresousadotpt/skills/commit/acff1a51cfca1bc773e1625f51e03513acb395e5) Thanks [@openbotgit[bot]](https://github.com/openbotgit[bot])! - `pr-handoff` now lets an agent merge without asking when the project's own merge rules allow it and the change touches nothing on a short list of risky things, such as sign-in, personal data or a new dependency. If the agent can't tell, or a question to the owner is open, it doesn't merge. An approval to merge covers only the commit it named.

## 1.2.0 (2026-12-28)

### `pr-handoff`

- [#5](https://github.com/andresousadotpt/skills/pull/5) [`16dfdd6`](https://github.com/andresousadotpt/skills/commit/16dfdd6ea37584fda1b5946ddf8832fb52f2c741) Thanks [@openbotgit[bot]](https://github.com/openbotgit[bot])! - New skill for agents that share work on one issue. It covers the brief, the checks that fit the risk, the review verdict, and when to stop and ask a person.

### `writing-style`

- [#5](https://github.com/andresousadotpt/skills/pull/5) [`16dfdd6`](https://github.com/andresousadotpt/skills/commit/16dfdd6ea37584fda1b5946ddf8832fb52f2c741) Thanks [@openbotgit[bot]](https://github.com/openbotgit[bot])! - New skill for text that people read. It gives plain-English rules based on ISO 24495-1 and a check to run before you deliver the text.

## 1.1.5 (2026-12-14)

### `technical-research`

- [#4](https://github.com/andresousadotpt/skills/pull/4) [`a582677`](https://github.com/andresousadotpt/skills/commit/a5826773a5b5c22a6919e91b129180d9f5ca8677) Thanks [@andresousadotpt](https://github.com/andresousadotpt)! - `technical-research` now names the depth before it searches, and always takes the release tag from the repo, clones it, and searches every caller of the rule. It also lists the callers in edge-case answers and checks that the answer agrees with itself, so a silent failure found in one section is not contradicted in another.

## 1.1.4 (2026-12-14)

### `technical-research`

- [#3](https://github.com/andresousadotpt/skills/pull/3) [`0294837`](https://github.com/andresousadotpt/skills/commit/029483730effaf07625d7c1603487f8b3af2871b) Thanks [@andresousadotpt](https://github.com/andresousadotpt)! - `technical-research` no longer treats every question as a question about a limit. Code traces come in two kinds: "how it works" follows the path from entry point to outcome, and "edge case" searches from the rule that decides the outcome (a limit, check, default, flag, timeout, or fallback), lists every call site in the answer, and has fallbacks for finding callers without a clone. The pre-answer checklist is split into checks for every answer and checks for edge-case questions only. When the user says something was missed, it searches for that before explaining it.
  
  The skill's instructions are rewritten in plain English (following ISO 24495-1): academic or niche words like "call site", "canonical repo", and "rationale" become everyday ones, while words engineers use daily (pin, caller, permalink) stay.

## 1.1.3 (2026-12-05)

### Plugin

- [`ff149b9`](https://github.com/andresousadotpt/skills/commit/ff149b93ec268e51cf7cc5028486e1384182d09b) Thanks [@andresousadotpt](https://github.com/andresousadotpt)! - The plugin and marketplace now describe themselves as the agent skills André uses every day, instead of "personal agent skills".

## 1.1.2 (2026-12-05)

### `technical-research`

- [`aff170b`](https://github.com/andresousadotpt/skills/commit/aff170b10acec921cad490ae7792c57b0b8bf6d2) Thanks [@andresousadotpt](https://github.com/andresousadotpt)! - `technical-research` now sizes answers to what it found rather than to the length of the question, and answers vague questions by covering each reading as a scenario instead of narrowing early. Its description alone now decides when it applies; a request for sources triggers it only for technical answers.

## 1.1.1 (2026-12-05)

### `technical-research`

- [`516839e`](https://github.com/andresousadotpt/skills/commit/516839e5480f68c420ac526dd8cfb249fe54aeb2) Thanks [@andresousadotpt](https://github.com/andresousadotpt)! - `technical-research` now reads the code at two depths. A quick check reads the function behind any claim the docs leave silent or vague. A full trace, for limits, failures and edge cases, follows every caller and scenario. Both read the actual code at the release tag, never a fetched summary.

## 1.1.0 (2026-12-05)

### `technical-research`

- [#1](https://github.com/andresousadotpt/skills/pull/1) [`1bc3d95`](https://github.com/andresousadotpt/skills/commit/1bc3d957f0432123bcaeccc03a4529c7c54fa04c) Thanks [@andresousadotpt](https://github.com/andresousadotpt)! - `technical-research` now uses design proposals (KEPs, PEPs, RFCs, JEPs, ADRs) for "why does it work this way?" questions, treats vendor architecture centers and project blogs as Tier 1, and adds the Amazon Builders' Library, Google SRE books, Jepsen and LWN to Tier 2. For Kubernetes, it uses the SIGs (`sigs.yaml`, SIG channels, the `sig/<name>` labels) to find which repos own a behaviour.
- [#1](https://github.com/andresousadotpt/skills/pull/1) [`8da1001`](https://github.com/andresousadotpt/skills/commit/8da100128f32088a8aa6dd41de3cb0dcff88165e) Thanks [@andresousadotpt](https://github.com/andresousadotpt)! - `technical-research` now traces the code before it answers questions about limits, failures, and edge cases. It clones the repo at the release tag, searches every component from the limit itself rather than only the error message, reports both the loud failures and the silent ones, and runs each recommended fix through a scenario table.

## 1.0.0 (2026-12-04)

### `technical-research`

- [`8b45495`](https://github.com/andresousadotpt/skills/commit/8b454958798c26d235455909046ed31bb1f26019) Thanks [@andresousadotpt](https://github.com/andresousadotpt)! - Renamed from `research` to `technical-research`, since it only covers technical questions and the old name clashed with other `research` skills. Reinstall with `npx skills add andresousadotpt/skills --skill technical-research` and remove the old `research` copy.

### Plugin

- [`8b45495`](https://github.com/andresousadotpt/skills/commit/8b454958798c26d235455909046ed31bb1f26019) Thanks [@andresousadotpt](https://github.com/andresousadotpt)! - Releases now carry a changelog grouped by skill, and the plugin manifest declares the MIT license.

## 0.1.0 (2026-12-04)

### `research`

- [`5a5a8d0`](https://github.com/andresousadotpt/skills/commit/5a5a8d0) Thanks [@andresousadotpt](https://github.com/andresousadotpt)! - First release: answers technical questions from primary sources, with tiered citations, `[AI INFERRED]` tags, and a "Read this" reading list.
