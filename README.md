<img src="https://raw.githubusercontent.com/kanywst/a2acode/main/assets/mascot.png" alt="a2acode mascot" width="150" align="right">

# a2acode

Let other agents call your coding agent. a2acode puts Claude Code, Codex, opencode, or any other [ACP](https://agentclientprotocol.com) agent behind the [A2A](https://a2aprotocol.ai/) protocol.

**[Quickstart](https://kanywst.github.io/a2acode/)**: from install to your first finished call, with no API key.

[![CI](https://github.com/kanywst/a2acode/actions/workflows/ci.yml/badge.svg)](https://github.com/kanywst/a2acode/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/a2acode.svg)](https://pypi.org/project/a2acode/)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![License: Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](https://github.com/kanywst/a2acode/blob/main/LICENSE)

![Your agent sends a task to a2acode over A2A; a2acode drives the coding agent over ACP and sends back progress, diffs, approval requests, the answer, and the cost](https://raw.githubusercontent.com/kanywst/a2acode/main/assets/overview.svg)

The caller gets more than the final text:

- **Progress**: tool calls and their outcomes, the plan, and the answer, streamed as they happen
- **Diffs**: each file edit as its own artifact
- **Approvals**: a permission prompt pauses the task until the caller answers
- **Cost**: price, turns, and token usage, when the agent reports them
- **Follow-ups**: the next message can continue the same conversation

![a2acode streaming a task, then pausing on a permission prompt](https://raw.githubusercontent.com/kanywst/a2acode/main/assets/demo.gif)

## Try it

You need [uv](https://docs.astral.sh/uv/). The `echo` backend repeats your prompt back, so this needs no API key:

```bash
uvx a2acode serve --backend echo
```

In another terminal:

```bash
uvx a2acode call "fix the failing test"
```

## Use a real agent

Stop the echo server, then start one in your project. Claude Code is the default and needs Node.js 22 or later:

```bash
export ANTHROPIC_API_KEY=...
uvx a2acode serve --cwd /path/to/project
```

```bash
uvx a2acode call "add a /health endpoint"
```

To use another agent, change the launch flag:

| Agent       | Flag                             |
| ----------- | -------------------------------- |
| Claude Code | `--agent claude` (default)       |
| Codex       | `--agent codex`                  |
| Gemini CLI  | `--agent gemini`                 |
| Rovo CLI    | `--agent rovo`                   |
| opencode    | `--agent-command "opencode acp"` |
| Any other   | `--agent-command "<command>"`    |

[Agents and backends](https://github.com/kanywst/a2acode/blob/main/docs/agents.md) covers credentials and per-agent requirements.

## Answer a permission prompt

When the agent asks for approval, the task pauses and `call` prints the command to reply with:

```text
[input-required] Permission requested for Bash: $ sudo reboot
  reply: a2acode call "allow" --task <id> --context <id> --request <id>
  (or "deny" to refuse)
```

`allow` approves. Any other sentence denies, so `no, run pytest -x instead` is a safe answer. See [Permissions](https://github.com/kanywst/a2acode/blob/main/docs/permissions.md) for the full rules.

## Before you expose it

- **Commands are not sandboxed.** An approved command runs as the server's user and can read whatever that user can.
- **There is no caller authentication by default.** The server listens on `127.0.0.1`. Set `--auth-token-file` before opening it to a network.

[Deployment](https://github.com/kanywst/a2acode/blob/main/docs/deployment.md) covers the container image and authentication.

## Documentation

| Guide | What it covers |
| ----- | -------------- |
| [Agents and backends](https://github.com/kanywst/a2acode/blob/main/docs/agents.md) | Presets, credentials, the Claude SDK backend |
| [Permissions](https://github.com/kanywst/a2acode/blob/main/docs/permissions.md) | Approving, denying, choosing options, answering questions |
| [Deployment](https://github.com/kanywst/a2acode/blob/main/docs/deployment.md) | Container, authentication, signed cards, saved tasks, tracing |
| [A2A mapping](https://github.com/kanywst/a2acode/blob/main/docs/protocol.md) | What callers receive, follow-ups, attachments, webhooks |

Run `a2acode serve --help` for every flag.

## Is this the right tool?

Use a2acode when the caller is another agent that speaks A2A and you want the run on your own machines. It is a small bridge: one Python package, with no sandbox or networking layer.

If you want those built in, look at [a2a-serve](https://github.com/a2aproject/a2a-serve) from the A2A project. It sandboxes the agent and adds access control, networking, and chat front ends.

## Contributing

See [CONTRIBUTING.md](https://github.com/kanywst/a2acode/blob/main/CONTRIBUTING.md) for the development setup.

## License

[Apache 2.0](https://github.com/kanywst/a2acode/blob/main/LICENSE)
