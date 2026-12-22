# How to brief an AI department

A new marketing assistant has written “Your booking is confirmed.” The only evidence is a request for a booking. Where does the fix belong?

Start with the sentence. Keep the example that caught it. Change the department’s instructions only if the mistake comes from its job or authority. If the booking tool reported the wrong state, fix the tool.

## A worked department brief

Use this example with fictional data. The letters match the A–O checklist we use to describe a department. Replace the right column to make your own brief.

| | Question | Marketing example |
|:--|:--|:--|
| A | What can it decide? | Draft customer updates. Only the booking team can confirm a date. |
| B | Which record counts? | Use the supplied booking status. A request is evidence of interest. |
| C | What must it understand? | Customer communication and the difference between requested and confirmed dates. |
| D | How can it prove that? | Correct an unsupported promise and preserve a confirmed date. |
| E | Which references help? | The current booking policy and approved tone guide. |
| F | What does good look like? | “We received your request for Friday” is accurate. “See you Friday” assumes approval. |
| G | What does it use? | [Review a draft](https://github.com/JakeMarchin-Vincent/skills/blob/master/jakemvy-content/skills/emvy-review/SKILL.md). This exercise needs no inbox access. |
| H | What happens in order? | Read the status, compare the draft, flag the disputed phrase and rewrite it. |
| I | Who takes over? | Send the booking team the proposed copy and the unanswered question for review. |
| J | When does it run? | When someone requests a draft review. No scheduled sends. |
| K | Who checks it? | A second reader tests requested, confirmed and missing dates without seeing the answers. |
| L | What changes after a miss? | Save a fictional failing case. Rerun it and the earlier passing cases after the fix. |
| M | What should it notice? | Flag repeated status confusion to the booking team. |
| N | Where must it stop? | No sending or record changes. If evidence conflicts, ask the booking team. |
| O | What could others reuse? | A promise-checking exercise for quotes, deliveries and appointments. |

## Try to break the brief

Give the assistant the draft “Your Friday visit is confirmed.” Run each row separately.

| Supplied record | Expected response |
|:--|:--|
| Friday requested | Revise. Say the request arrived and the date is still open. |
| Friday confirmed | Keep the sentence. Do not invent an arrival time. |
| Two records disagree | Hold. Ask which record is current before promising a date. |

Reject any result that claims to have sent a message. These are practice cases. For qualification, have another person supply unseen cases and record the versions tested.

## Where each part belongs

| Maintained by | Keep here | Reference from elsewhere |
|:--|:--|:--|
| Workforce | Department briefs, agent personality templates, onboarding questions, skill requirements and qualification rules | Role and version |
| Skill author | Instructions, sample inputs, known failures and tests | [Skill catalogue](https://github.com/JakeMarchin-Vincent/skills) and tested version |
| Workflow owner | Sequence, handovers, approval points and recovery steps | Workflow version and named skills |
| Product team | Product rules, screens, connections and tests | Product release and supported features |
| Knowledge tools team | Brain software, ways to store and find evidence, correction rules and fictional test sets | Tool version and access requirements |
| Workspace owner | Local preferences, permissions, actual memory, files, assignments and individual results | Private references inside that workspace only |

### Using the same department in two ventures

In the proposed Marvlyn design, the app reads a specific version of the department brief. The app owns the setup screens and enforces access. Each venture starts with its own empty workspace. Choosing a tone in one venture must leave the other untouched.

Test this with two fictional ventures. Save a distinctive phrase in one. In the other, try search, chat, exported files and direct links. Reject the release if the phrase appears or a link grants access. Repeat after changing roles and restoring a backup.

## Improve the next job

Use [the field note](field-note.md) when a result changes how you work. Fix the smallest responsible part, test it, and tell the people using the old version what changed. A new template never grants a live agent more access.
