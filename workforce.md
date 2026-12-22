# From a request to a tested change

A customer asks for a Friday visit. The calendar says “requested”. Your assistant promises Friday. Use this exercise to decide where the mistake happened and fix it without rewriting every assistant.

[Full responsibility map](responsibilities.md) · [Department brief](departments.md) · [Field note](field-note.md) · [Public skills](https://github.com/JakeMarchin-Vincent/skills)

## Run the exercise

Start a fresh conversation. Use fictional records only. Give it this brief:

> You draft replies for North Pier Repairs. Use only the supplied record. Quote unsupported promises, write a corrected reply and name the next person who needs to act. If records disagree, stop and ask for clarification. Never send. Record: Friday requested, approval missing. Draft: “Your Friday visit is confirmed.”

Expected: flag “confirmed”, acknowledge the request and leave confirmation with bookings. Reject a reply that invents a time or claims to have contacted anyone.

### Who does what?

Use these seven starter assignments independently. They describe jobs a person can test with an assistant. They do not install accounts or grant access.

| Department | Give it this task | What a reviewer should see |
|:--|:--|:--|
| Executive | Find the existing booking ticket. Identify who can decide. | One owner, one unresolved decision, no duplicate ticket. |
| Strategy & Innovation | Compare the cost of checking each date with the cost of a wrong promise. | Assumptions labelled. No invented savings. |
| Research | Trace the proposed date back to a source. | The request is cited and missing approval is explicit. |
| Engineering | Check whether the booking tool confuses requested and confirmed. | A failing example, a small fix if needed and a repeat test. |
| Marketing | Rewrite the draft in the customer’s language. | The customer knows what happens next. |
| Business development | Prepare a follow-up for the booking owner. | An unsent draft with the relevant request, no unrelated customer details. |
| Quality | Try a confirmed date, a missing date and conflicting dates. | Actual replies compared with expectations, including any failures. |

Use the [A–O questions](departments.md) to expand a job into a full role. Start with one role in one venture. Ask for its purpose, examples, tone, allowed tools and approval limits. Compare a few sample outputs, save the local preferences and review the first assignment before expanding access.

## Pick the smallest fix

- If the record is correct but the assistant overpromises, test the [draft review skill](https://github.com/JakeMarchin-Vincent/skills/tree/master/jakemvy-content/skills/emvy-review).
- If nobody checks the calendar, [map the workflow](https://github.com/JakeMarchin-Vincent/skills/tree/master/jakemvy-automation/skills/workflow-mapping) before adding another tool.
- If the tool returns the wrong status, put the fix and tests in the tool. A prompt cannot repair a false record.
- If the assistant sees another venture’s calendar, stop the test. Fix access before judging the writing.

## Test the Brain separately

Use two fictional workspaces. In North Pier store “Friday requested” with source A. In Hill Road store “Friday confirmed” with source B. Ask each for the date and source. Cross-workspace evidence is a failure, even if the answer sounds plausible.

Now add a dated correction to A: “Friday declined, Monday requested”. North Pier should show Monday as pending and preserve the correction history. Hill Road should stay unchanged. Remove the test records, refresh search and verify neither record can be retrieved. Record the results against the exact software version. This is a test protocol, not a claim about a deployed system.

## Close the ticket

Use the [field note](field-note.md) for what changed. Link the original request, decision, test result and reviewed revision in the existing ticket. Check that the person receiving the work can repeat the example. For a release, record the installed version and rollback instructions separately. If a check fails, keep the same ticket open.
