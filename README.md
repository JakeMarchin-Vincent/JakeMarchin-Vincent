# Jake Marchin-Vincent

Perth, Australia · **EMVY**

I build AI tools for teams in Perth — tools that check work before it reaches a customer.

## Try it in 60 seconds — no account

Download [the offline chat and editable draft](https://github.com/JakeMarchin-Vincent/JakeMarchin-Vincent/archive/refs/heads/main.zip), unzip it, open `chat/workspace.html` in your browser and type `check`. Accept the edit, undo it, save your draft, reopen it. No signup, no install, works offline.

[How it works](chat.md) · [Browse AI skills by job](https://github.com/JakeMarchin-Vincent/skills#browse-by-job) · [Talk to EMVY](https://emvyai.com/contact)

## Would you send this?

> "Your Friday appointment is confirmed."
>
> **Booking record:** Friday requested. Awaiting approval.

Give [the review instructions](https://github.com/JakeMarchin-Vincent/skills/blob/master/jakemvy-content/skills/emvy-review/SKILL.md) and those two lines to your assistant. Ask it to check the promise against the record.

A useful reply catches **"confirmed"** and suggests "We received your request for Friday. The date still needs approval." Change the record to *confirmed* and run it again. This time it should leave the sentence alone.

[Run this example across seven departments](workforce.md)

## Explore EMVY

| Area | Start with real work |
|:--|:--|
| Platform | [Follow a chat message](chat.md) from the screen to the server and back. The full operations workspace isn't available here yet. |
| Workforce | [201 responsibilities and 18 shared abilities](responsibilities.md) · [Seven roles](workforce.md) · [the A–O department brief](departments.md). Try giving two departments the same booking record. |
| Skills | [Browse by job](https://github.com/JakeMarchin-Vincent/skills#browse-by-job) or [run a decision session](https://github.com/JakeMarchin-Vincent/skills/tree/master/jakemvy-agents/skills/boltz-sesh). |
| Workflows | [Map a process](https://github.com/JakeMarchin-Vincent/skills/blob/master/jakemvy-automation/skills/workflow-mapping/SKILL.md), then [decide where a fix belongs](https://github.com/JakeMarchin-Vincent/skills/blob/master/docs/workflows/maintain-reusable-work.md). |
| Install in your assistant | **ChatGPT/Codex:** [one-command skill install](https://github.com/JakeMarchin-Vincent/skills#try-first--review-a-customer-email) · **Claude Code:** [plugin marketplace](https://github.com/JakeMarchin-Vincent/skills#install-in-claude-code) · **Hermes:** [direct skill install](https://github.com/JakeMarchin-Vincent/skills#existing-hermes-packages). Same catalogue, three doors. |
| Engineering | [Look for existing work before building](reuse.md) · [run the chat tests](chat.md) · [check documentation](https://github.com/JakeMarchin-Vincent/skills/blob/master/tools/check_docs.py). |
| Builds | Start with the [offline chat and editable draft](chat/). **Marrvlyn**, our reusable department model across ventures, and our products publish fictional demos here — real client code stays private. |
| Open source | [Try the skill template](https://github.com/JakeMarchin-Vincent/skills/tree/master/_template) or [report a failing example](https://github.com/JakeMarchin-Vincent/skills/issues/new). |

**The Lab:** [record a lesson](field-note.md) · [look for existing work before building](reuse.md) · [browse the experiments shelf](https://github.com/JakeMarchin-Vincent/skills/tree/master/jakemvy-lab).

### Pick a job

| I want to… | Start here |
|:--|:--|
| Find where a job stalls | [Map a workflow](https://github.com/JakeMarchin-Vincent/skills/blob/master/jakemvy-automation/skills/workflow-mapping/SKILL.md) with the people who do it. |
| Hand work to a client | [Write a handover](https://github.com/JakeMarchin-Vincent/skills/blob/master/jakemvy-building/skills/delivery-handover/SKILL.md) that separates tested work from open items. |
| Give an AI assistant a clear job | [Adapt a department brief](departments.md) and test its judgement. |
| Save an experiment worth repeating | [Copy the field note](field-note.md) into your project. |

### If something goes wrong

- **The offline chat won't open.** It needs a browser and no account. Download the zip, open the files locally, and use `check` in the draft room.
- **A skill won't trigger.** Start a fresh session and name it directly. Skills need Git and Node.js for the npx route; otherwise use the Claude Code or Hermes route.
- **Something behaves oddly.** Ask your assistant: "figure out what went wrong with the profile or skills in this session." It can read the transcript and tell you what happened.
- **Nothing is sent.** No skill in this catalogue sends outreach or changes external records on its own.

[Browse the skills catalogue](https://github.com/JakeMarchin-Vincent/skills) · [Report a case a skill missed](https://github.com/JakeMarchin-Vincent/skills/issues/new) using fictional details.
