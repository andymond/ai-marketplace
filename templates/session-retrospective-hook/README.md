# Session retrospective hook for Claude Code

A Claude Code `SessionEnd` hook that reviews each substantial session with the
[session retrospective skill](../../skills/session-retrospective/SKILL.md). It
files up to three lessons per session as `session-lesson` issues on this
repository.

## What it does

1. When a session ends, the hook returns at once and runs the review in a
   detached process. It condenses the transcript to prompts, replies, tool
   calls, and errors, dropping successful tool output, and skips sessions with fewer than three
   prompts or no edits or commits. Tune `worth_reviewing` to change that rule.
2. A headless `claude -p` run returns lessons as JSON. It can read only the job
   folder and installed plugins, can't run commands or file issues, and stops
   at a $1 budget by default.
3. The script checks each lesson for private details. These include
   credentials and long tokens, email addresses, issue numbers, home paths, your login, the session's repository
   owner and name, its folder names, and any words in your denylist. A lesson
   with a match is saved to `~/.claude/session-retrospective/held/` and not
   filed. Every other lesson is filed as an issue, unless an open
   `session-lesson` issue already has the same title.

The condensed transcript is deleted after the review. Each session is reviewed
once, even if it's resumed later.

## Privacy

Filed issues are **public** on this repository. The private-detail check is a
denylist, not proof that a lesson is safe. Add the names of clients, products,
colleagues, and internal systems to `~/.claude/session-retrospective/denylist.txt`,
one or more per line. Review new `session-lesson` issues and edit or close any
that say too much. The condensed transcript goes to Claude through your
signed-in Claude Code account, the same as the session itself.

## Install

Use Python 3, the GitHub CLI signed in with permission to create issues here,
and the `ai-marketplace` plugin with the `session-retrospective` skill.

```sh
mkdir -p ~/.claude/hooks
cp templates/session-retrospective-hook/session_retrospective.py ~/.claude/hooks/
gh label create session-lesson --repo andymond/ai-marketplace \
  --description "Drafted by the session retrospective hook" --color c5def5
```

Merge this entry into `~/.claude/settings.json` to review sessions in every
project. Don't replace the file, because that drops its existing settings.

```json
{
  "hooks": {
    "SessionEnd": [
      { "hooks": [{ "type": "command", "command": "python3 \"$HOME/.claude/hooks/session_retrospective.py\"" }] }
    ]
  }
}
```

Restart Claude Code or open `/hooks` to load it. See the
[Claude Code hooks reference](https://code.claude.com/docs/en/hooks).

## Settings and troubleshooting

Set these in the environment Claude Code starts from:

| Variable | Effect |
| --- | --- |
| `SESSION_RETRO_DRY_RUN=1` | Print lessons to the log instead of filing them |
| `SESSION_RETRO_BUDGET_USD` | Spending cap for each review, `1` by default |
| `SESSION_RETRO_MODEL` | Model for the review, such as `sonnet` |
| `SESSION_RETRO_REPO` | Repository to file lessons on |
| `SESSION_RETRO_PLUGIN_DIR` | Load the skill from a marketplace checkout, to test unreleased changes |

Skipped sessions, held lessons, and errors are logged to
`~/.claude/session-retrospective/hook.log`. To rerun a review, pass its job file
to `python3 ~/.claude/hooks/session_retrospective.py --run <jobs/session.json>`.
