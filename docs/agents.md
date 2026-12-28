# Agents and backends

A backend is how a2acode drives the coding agent. Choose one with `--backend`:

| Backend         | What it does                                                    |
| --------------- | --------------------------------------------------------------- |
| `acp` (default) | Runs any ACP agent as a subprocess                              |
| `claude`        | Drives Claude Code through the Claude Agent SDK instead of ACP  |
| `echo`          | Repeats the prompt, with no dependencies, for tests and wiring  |

## ACP agents

`--agent` selects a preset:

| `--agent` | Launches                               | Credential                         |
| --------- | -------------------------------------- | ---------------------------------- |
| `claude`  | `npx -y @agentclientprotocol/claude-agent-acp` | Anthropic API key               |
| `codex`   | `npx -y @agentclientprotocol/codex-acp`     | OpenAI credential                  |
| `gemini`  | `npx -y @google/gemini-cli --acp`      | Code Assist Standard or Enterprise |
| `rovo`    | `rovo acp`                             | Rovo CLI sign-in                   |

The `npx` presets need Node.js, and the Claude adapter needs version 22 or later.

`--agent-command` runs any other ACP agent and overrides the preset:

```bash
uvx a2acode serve --agent-command "npx -y some-other-acp-agent"
```

The subprocess stays alive between turns of a conversation, so a follow-up does not launch the agent again.

### Rovo

Install [Atlassian Rovo CLI](https://community.atlassian.com/forums/discussion/3315222/introducing-rovo-cli-beta) on the server's `PATH`. Check that `rovo --help` lists `acp`, then run `rovo` as the server user to sign in if prompted.

### Gemini

Google stopped serving the Gemini CLI to consumer accounts (individual Code Assist and AI Pro/Ultra) on 18 June 2026. On those accounts a session fails with *"This client is no longer supported for Gemini Code Assist for individuals"*. Organization Code Assist Standard and Enterprise subscriptions still work.

## Claude SDK backend

Use `claude` for the SDK-native path, with no ACP adapter in between:

```bash
uvx --from 'a2acode[claude]' a2acode serve --backend claude --max-budget-usd 5
```

`--max-budget-usd` caps the cost of each run.

## Credentials

The agent uses its own login or API key, inherited from the server's environment. The `acp` backend passes that environment to the adapter (`ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, and so on). The `claude` backend uses whatever the Claude CLI is configured with.

When the server answers on behalf of other agents, a Claude credential has to be an Anthropic API key, or Bedrock or Vertex. Anthropic does not permit subscription credentials for third-party serving.
