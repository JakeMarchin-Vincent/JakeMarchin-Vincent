# Follow a message through the chat component

[Directory](README.md) / Platform / Chat

**Start with the demos:** [Harbour walk](chat/index.html) and the [draft room](chat/workspace.html) run offline in your browser. [Open the tests](chat/tests.html) and look for 11 passes followed by `DONE`.

A visitor types a message. The screen needs a reply to show them, and the next step may need a structured result. Those are two different outputs. Here's where to look in [chat.js](chat/chat.js) when one is wrong.

1. **Two bubbles or a missing message?** Find where the user message and the empty reply enter the conversation together around the send path. While the reply is pending, the visitor can keep typing: the next draft is held in `chat.draft`.
2. **No response?** The host supplies the reply: the `onSend` callback you pass to `mountChat`. It must return a non-empty string or reject. A retry reuses the same message ID so the host can treat it as a single request.
3. **Reply shows the wrong thing?** The component renders text only. Any parsing, assessment or formatting belongs to the host's `onSend` function.
4. **Wrong state after returning?** On a user or thread change, remove the previous element and mount a fresh one. Never move a pending request to a different account.

## What can travel to another product?

Both examples load the same [chat.js](chat/chat.js). Mount once on a fresh element with a height:

```html
<div id="thread" style="height:420px"></div>
<script src="chat.js"></script>
<script>
const chat = mountChat(document.querySelector('#thread'), {
  peer: 'Local echo',
  onSend: async ({id, text}) => `You wrote: ${text}`
});
</script>
```

Before doing real work, the server must check access, set a timeout, and handle repeated IDs for that user and conversation as a single request. Keep credentials off the page. Test two independent hosts with different data and permissions: send once, delay the reply, change threads, then switch users. The reply must stay with its original thread, the next user must see no draft, and a retry must never add a second copy. An editable workspace also needs its own edit, save, reopen and undo checks — the [draft room](chat/workspace.html) shows those working offline.

These are original browser examples with scripted replies, not extracts from a production product. No login, persistent chat history, rich canvas, live model or product integration is included.
