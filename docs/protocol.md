# A2A mapping

The server speaks A2A 1.0 and also serves v0.3 clients on the same endpoints. Its agent card is at `/.well-known/agent-card.json`; `a2acode card` prints it.

## What the caller receives

| The agent produces     | The A2A caller sees                                         |
| ---------------------- | ----------------------------------------------------------- |
| Answer text            | A streamed `response` artifact                              |
| Reasoning              | A separate `thinking` artifact                              |
| A plan                 | A `plan` artifact, replaced as steps progress               |
| A file edit            | A named artifact with the diff                              |
| A tool call            | A `working` status update                                   |
| A tool's outcome       | A `working` status update: `✓ Bash` or `✗ Bash: …`          |
| A permission request   | An [`input-required` pause](permissions.md)                 |
| The end of the run     | Cost, turns, usage, and stop reason on the completed task   |

## Follow-ups

Send the next message with the same `contextId` to continue a conversation:

```bash
uvx a2acode call "now add a test for it" --context <context-id>
```

If the agent cannot reload an earlier session (ACP's `session/load`), the turn may have to start a fresh one. The task says so in a status update.

## Attachments

Callers can attach files, images, and links to a message:

- Text files are added to the prompt. Long content is cut and marked as truncated.
- Images go to ACP agents that support them as image blocks.
- URLs are passed as links the agent can fetch.

## Long-running tasks

A caller can stream, poll with `tasks/get`, or register a webhook to receive status and artifact updates by HTTP POST. To keep tasks and webhooks across restarts, see [Deployment](deployment.md#keep-tasks-across-restarts).

## In the code

Backends emit normalized events and never import the A2A SDK. `executor.py` maps those events to A2A and never imports an agent SDK. Adding a backend does not touch the protocol mapping.
