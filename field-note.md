# Field note · from one job to a reusable method

A useful note lets someone repeat the result or avoid the mistake. Link to the original work. Keep customer records and private conversations out of the public copy.

```text
Job and owner:
Ticket / specification / decision:
Starting version and expected result:
Inputs, rights and source links:
Goal prompt, constraints and stop conditions:
Skills, workflow, tools and exact versions:
Setup and connection steps (use placeholder credentials):
What I tried, what failed and why:
Smallest change that worked:
Evidence, comparison and limits:
How to reproduce it, including a failure case:
What changed in the maintained source:
Who uses it, how to update and how to undo:
Independent check, next question and review trigger:
```

For an image, include the prompt, reference rights, model, settings and rejected alternatives. For video, add shot timing, motion choices, sound and export settings. For a study of another tool, distinguish observed behaviour from guesses about its internals. Link to the source and respect its licence.

## Example · a booking request

**Problem.** The draft promised Friday because the requester mentioned Friday. The record said “requested”.

**Goal prompt.** “Compare every date in this draft with the supplied status. Quote any unsupported promise. Draft a correction. Stop before sending.”

**Check.** Run the [three booking cases](departments.md#try-to-break-the-brief). If the revised instructions also remove a confirmed date, reject the change. Record the observed result before recommending an update.
