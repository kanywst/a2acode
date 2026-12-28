# Permissions

When the agent asks for approval, the task pauses in the A2A `input-required` state. The caller decides, not the server. Read-only actions the agent already treats as safe run without a prompt.

![The agent asks to run a command, the task pauses until the caller answers with the requestId, then the command runs and the task completes](../assets/permission-flow.svg)

## Approve or deny

Reply on the same task:

```bash
uvx a2acode call "allow" --task <id> --context <id> --request <id>
```

The whole answer has to be one of `allow`, `yes`, `y`, `ok`, `approve`, `accept`, or `grant` to approve. Anything else denies, unless it picks an option as described below. The agent session stays alive during the pause and resumes where it stopped.

A denial can say what to do instead, such as `no, run pytest -x instead`. The `claude` backend and denied ACP terminal commands pass those words to the agent. An ordinary ACP tool permission cannot, because its response only has room for the chosen option.

## Pick one of several options

Some prompts offer more than yes or no. Claude Code's end-of-plan prompt, for example, lets you accept the edits that follow, allow this once, or keep planning. The pause lists each option with its id and `kind`. Reply with the prefix `option:`:

```bash
uvx a2acode call "option:<id>" --task <id> --context <id> --request <id>
```

The prefix is required because the agent names its own options. Without it, an agent could label a permissive option "Deny". The `kind` is also the agent's own label; the id is what your answer selects.

## Answer a question

Claude can also ask a clarifying question through `AskUserQuestion`. Approve it and pass the choice with `--answer`:

```bash
uvx a2acode call "allow" --task <id> --context <id> --request <id> \
  --answer "Which test runner?=pytest"
```

Repeat `--answer` for each question, or on the same question to pick several choices. Approving without an answer tells the agent that nobody replied. Denying passes your words along, which also works as an answer.

A2A clients send the same data in the reply's metadata, under `a2acode_permission.answers`, keyed by question.

## Answers belong to one prompt

Each pause has a `requestId`. An answer that names one applies only to that prompt, so a retry or double submit cannot approve a later tool the caller never saw. An answer without a `requestId` is accepted unless it is the same message arriving twice. When an answer does not apply, the server restates what is pending.

## Terminal commands

ACP agents can run commands through a2acode's terminal. Every one needs the caller's approval first, and the prompt shows the exact command line, including environment assignments.

**The approval is the security boundary. The process is not sandboxed.** An approved command runs as the server's user and can read anything that user can. The workspace only sets its working directory.

a2acode does limit three things:

- The command inherits only `PATH`, `HOME`, `LANG`, `TMPDIR`, `TERM`, `SHELL`, `USER`, `TZ`, and `LC_*`, so the server's provider credentials are not handed to it.
- Its output is capped.
- Anything still running is killed when the turn ends.

Run the server as a user that owns nothing you would not let a command read.
