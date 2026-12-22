# Follow a message through the audit chatbot

[Directory](README.md) / Platform / Chat

**Want the reusable component instead?** [Open the offline chat and editable draft](chat/). The audit application below uses its own implementation.

A visitor answers a question. The screen needs a reply to show them, and the next step needs a structured assessment. Those are two different outputs. Here’s where to look when one is wrong.

1. **Two bubbles or a missing message?** Start in [the screen](https://github.com/JakeMarchin-Vincent/emvy-audit-chatbot/blob/main/src/app/page.tsx). Search for `sendMessage`. Look at how the user message and the empty reply enter the conversation together.
2. **No response?** Follow `callChatApi` to [the server route](https://github.com/JakeMarchin-Vincent/emvy-audit-chatbot/blob/main/src/app/api/chat/route.ts). Keep model credentials on the server.
3. **The reply displays formatting or loses an answer?** Compare [the parser](https://github.com/JakeMarchin-Vincent/emvy-audit-chatbot/blob/main/src/lib/chat-parse.ts) with [its test cases](https://github.com/JakeMarchin-Vincent/emvy-audit-chatbot/blob/main/src/lib/chat-parse.test.ts). It separates the text a visitor reads from the assessment the application keeps.
4. **Wrong state after returning?** Compare [the store](https://github.com/JakeMarchin-Vincent/emvy-audit-chatbot/blob/main/src/lib/use-audit-store.ts) with [its tests](https://github.com/JakeMarchin-Vincent/emvy-audit-chatbot/blob/main/src/lib/use-audit-store.test.ts).

## Run just the parser tests

Use Node 22, Git, tar and a new working directory. This uses the tested revision and leaves the web build and its CSS plugins out of the test. No customer files, model key or live messages needed.

```sh
git clone https://github.com/JakeMarchin-Vincent/emvy-audit-chatbot.git
cd emvy-audit-chatbot
git checkout --detach 44da4293d5e3071744e777ca1edafa6ab6fc01ac
mkdir ../chat-check
git archive HEAD src/lib/agent.ts src/lib/chat-parse.ts src/lib/chat-parse.test.ts | tar -x -C ../chat-check
cd ../chat-check
npx --yes vitest@2.1.9 run src/lib/chat-parse.test.ts --maxWorkers=1 --minWorkers=1
```

Expected: **29 tests pass**. This checks how a response is read. It does not test the interface, a live model or saved sessions.

## What can travel to another product?

The assessment fields belong to the audit. Before sharing a composer, test two independent hosts with different data and permissions. Send once, delay the reply, change threads, then switch users. Check that the reply stays with its original thread, the next user sees no draft and a retry never adds a second copy. An editable workspace also needs its own edit, save, reopen and undo checks. The audit screen alone doesn’t provide that package.
