---
name: writing-style
description: Write and edit text that people read, in clear, plain English based on ISO 24495-1. Use for docs, READMEs, guides, runbooks, release notes, issues, pull request descriptions, UI text and error messages, and when someone asks to make a text clearer, shorter or less like AI wrote it. Not for prompts or instructions that only an agent reads.
---

# Writing style

Write so that a busy reader understands the text the first time and can act on it. That is the test in [ISO 24495-1](https://www.iso.org/standard/78907.html), the plain language standard. Its four principles are the questions to ask of any draft:

1. **Relevant:** does the reader get what they need, and nothing they don't?
2. **Findable:** can they find it quickly?
3. **Understandable:** do they understand it on the first read?
4. **Usable:** can they do something with it?

The project's own style guide, glossary and spelling (American or British) win over this skill. Where the project has no rule, use the [Google developer documentation style guide](https://developers.google.com/style).

## Before you write

Decide who reads this and what they want to do afterward. That tells you which kind of document it is. Mixing kinds is the most common reason a doc is hard to use.

| The reader wants to | Write | It contains |
|---|---|---|
| Learn by doing | A tutorial | One path that always works, from start to finish |
| Get a task done | A how-to guide | Numbered steps, and how to tell that it worked |
| Look something up | A reference | Complete, exact facts in a predictable order |
| Understand why | An explanation | Reasons, trade-offs and decisions |

Then check the facts. Read the code, run the command, open the screen. Text that is clear and wrong does more harm than no text. If you couldn't confirm something, tell the person who asked.

## While you write

- Put the main point first, then the details that support it.
- Give each sentence one idea. Split a sentence that needs a second read.
- Use the common word: "use" for "utilize", "start" for "initiate".
- Say who does what: "The server deletes the file", not "The file is deleted".
- Talk to the reader as "you". Write steps as commands: "Run `make check`."
- Put the condition before the instruction: "If the build fails, run `make clean`."
- Use one name for one thing, every time. Explain a term where it first appears.
- Name the exact thing: the file, command, number or error text.
- Show an example when it explains faster than a paragraph does.
- Use numbered lists for steps, bullets for items without an order, and tables to compare. Use paragraphs for reasoning, because lists hide how ideas connect.
- Make link text say where the link goes. Give images alt text.

For requirements in a spec, use MUST, SHOULD and MAY as [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174) define them. Elsewhere, write "must" and "can" normally.

## Text that sounds generated

These habits make readers stop trusting a text. One alone can be fine, and people do write this way sometimes. Fix them because they carry little information, not to hide who wrote the text.

- Praise in place of facts: "robust", "seamless", "powerful", "comprehensive".
- Claims of importance: "plays a crucial role", "marks a shift".
- An opening that announces the text, or a closing that repeats it.
- "Not just X, but Y", when nobody suggested X.
- Groups of three where one or two items are true.
- Bold text or a heading on every few lines.
- Vague sources: "experts say", "it is widely known".

## Before you finish

Read the final text once from start to end as its reader, who hasn't seen your work or your chat. Cut what they don't need, and fix each place where you had to stop. Try the commands and links again. When you edit someone else's text, keep their meaning and voice, and change only what the task needs.
