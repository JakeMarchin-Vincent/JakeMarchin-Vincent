# Find the original before you start another build

[Directory](README.md) / Engineering

A report displays the wrong answer. Should you change the prompt, the screen or the parser? Save a fictional failing reply first. If the reply is correct but the screen drops a field, run the [parser tests](chat.md) before changing any instructions.

## Search the public sources

From this checkout run `python3 find_work.py chat` or replace `chat` with `workflow`, `plugin`, `design`, `test` or `assessment`. This prints matching links from the guides without a GitHub login. No match means the directory has no entry, not that the work doesn’t exist.

## Brief the next contributor

Paste this into an issue in the project that owns the work. For a skill, use [the catalogue](https://github.com/JakeMarchin-Vincent/skills/issues/new). Use invented examples and leave private links out of public issues.

```text
User and job:
What goes wrong now, with one repeatable example:
Existing implementations checked, versions and owners:
Reuse, extend or build separately? What rules out the other two?
What stays specific to this product? Data, permissions, brand, tools:
Input, expected result and one case that should be refused:
Smallest change and what must not change:
How to test it and undo it:
Who uses it, which version and where the result was checked:
```

## Keep the lesson with the work

| What changed | Update the original |
|:--|:--|
| Agent judgement | Keep a fictional difficult choice beside the [role brief](departments.md). Include the answer that should fail. |
| Instructions or a goal prompt | Save the starting prompt, constraints, expected output and a counterexample beside the [skill](https://github.com/JakeMarchin-Vincent/skills/tree/master/_template). |
| Shared screen or service | Keep the interface, tests and version together. Link each consumer to that version. Run the same failure case in both before switching. |
| Installation or connection | Record versions, permission names, setup, a harmless read and disconnection steps. Use placeholders instead of keys. |
| Image or film | Record rights, references, prompt, model, settings, aspect ratio, timing and export. Keep the failed comparison and explain the choice. |
| A mistake or experiment | Write a [field note](field-note.md) with the observed result. Add the smallest test that would catch it next time. |

Before release, follow [the maintenance workflow](https://github.com/JakeMarchin-Vincent/skills/blob/master/docs/workflows/maintain-reusable-work.md). After release, check the installed version and repeat the example in the consuming product. Record failure separately from publication.
