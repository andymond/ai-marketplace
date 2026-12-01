# Session retrospective hook

An agent `SessionEnd` hook that files up to three lessons per session from the
[session retrospective skill](../../skills/session-retrospective/SKILL.md) as
`session-lesson` issues here. Each agent adds a transcript reader to
`ENTRY_READERS` and a headless reviewer to `REVIEWERS`.

## What it does

1. When a session ends, the hook returns at once and runs the review in a
   detached process. It keeps prompts, replies, tool calls, and tool errors,
   and skips sessions that `worth_reviewing` rejects: under three prompts, or
   no edits or commits.
2. A headless reviewer, chosen by `SESSION_RETRO_REVIEWER`, returns lessons as
   JSON and can't file issues. Claude Code's reads only the job folder and
   plugins, runs no commands, and stops at a $1 budget.
3. The script holds any lesson with credentials, long tokens, emails, issue
   numbers, home paths, your login, the session's repository or folder names, or
   denylist words in `~/.session-retrospective/held/`. It files the rest, unless
   an open `session-lesson` issue has the same title.

## Privacy

Filed issues are **public**. The check is a denylist, not proof that a lesson is
safe. Add client, colleague, and system names to `~/.session-retrospective/denylist.txt`.
Review new issues and edit or close any that say too much. The condensed
transcript goes to the reviewer's provider through your signed-in CLI account,
and is deleted after the review. Each session is reviewed once.

## Install

Requires Python 3, a GitHub CLI that can create issues here, and the `session-retrospective` skill.

```sh
mkdir -p ~/.session-retrospective
cp templates/session-retrospective-hook/session_retrospective.py ~/.session-retrospective/
gh label create session-lesson --repo andymond/ai-marketplace \
  --description "Drafted by the session retrospective hook" --color c5def5
```

### Claude Code

Merge this into `~/.claude/settings.json` without replacing its other settings,
then restart or open `/hooks` ([hooks reference](https://code.claude.com/docs/en/hooks)).

```json
{ "hooks": { "SessionEnd": [{ "hooks": [{ "type": "command",
  "command": "python3 \"$HOME/.session-retrospective/session_retrospective.py\"" }] }] } }
```

### Codex

Merge this into `~/.codex/hooks.json`, then open `/hooks` in Codex to review and
trust it ([hooks guide](https://learn.chatgpt.com/docs/hooks)). Codex gives
`SessionEnd` hooks at most 3 seconds, so the script returns at once and reviews
in a separate process.

```json
{ "hooks": { "SessionEnd": [{ "hooks": [{ "type": "command", "timeout": 3, "command":
  "SESSION_RETRO_REVIEWER=codex python3 \"$HOME/.session-retrospective/session_retrospective.py\"" }] }] } }
```

The Codex reviewer runs `codex exec` in a read-only, ephemeral sandbox with no
network access. Unlike the Claude Code reviewer, it can still read files outside
the job folder, and it has no spending cap. The private-detail check still runs
before anything is filed. Codex tool output carries no error flag, so the Codex
transcript reader drops all tool output.

## Settings and troubleshooting

| Variable | Effect |
| --- | --- |
| `SESSION_RETRO_DRY_RUN=1` | Print lessons to the log instead of filing them |
| `SESSION_RETRO_REVIEWER` | Reviewer CLI, `claude` (default) or `codex` |
| `SESSION_RETRO_BUDGET_USD` | Spending cap for each Claude Code review, `1` by default |
| `SESSION_RETRO_MODEL` | Model for the review |
| `SESSION_RETRO_REPO` | Repository to file lessons on |
| `SESSION_RETRO_PLUGIN_DIR` | Load the skill from a marketplace checkout, to test unreleased changes |

Skipped sessions, held lessons, and errors are logged to
`~/.session-retrospective/hook.log`. To rerun a review, pass its job file to
`python3 ~/.session-retrospective/session_retrospective.py --run <jobs/session.json>`.
