# Headless invocation

Run the other agent product non-interactively. First export each pull request into its own scratch directory, for example `git -C <repository> archive <ref> | tar -x -C <scratch>`. An export has no Git history, so save the diff next to it with `git diff <base>...<head>` or `gh pr diff <n>`, and point the brief at both. For a pull request from a fork, fetch `pull/<n>/head` from the base repository first. Pass the brief on stdin, and save its final report to a file you then read. Check `--help` on the installed version before relying on a flag: these were checked against Codex CLI 0.172.0 and Claude Code 2.1.337.

## Codex, from Claude

```sh
codex exec --sandbox workspace-write --skip-git-repo-check --ephemeral --cd <scratch> --output-last-message <report-file> < <brief-file>
```

- `--sandbox workspace-write` lets Codex write inside the scratch export, `/tmp`, and `$TMPDIR`, but not the checkout. `read-only` blocks every write, even to `/tmp`, so specs and throwaway databases can't run under it.
- `--skip-git-repo-check` is needed because the export isn't a Git repository, and `--ephemeral` keeps no session files.
- **The sandbox blocks network access**, so `gh` and `git fetch` fail. Fetch and export everything before invoking Codex, and point the brief at those paths.
- The sandbox can also refuse to start services. In one review it couldn't start PostgreSQL. Tell Codex to mark database findings PLAUSIBLE when it can't run them, and run those checks yourself while verifying.
- If Claude Code's Bash sandbox is on, `codex exec` can't reach its API or start its own sandbox. Run it outside only with the user's approval.
- Run it in the background when the harness allows it. A thorough review takes several minutes.

## Claude, from Codex

```sh
cd <scratch> && claude -p --restricted --strict-mcp-config \
  --permission-mode dontAsk --tools "Read,Grep,Glob,Bash" \
  --allowedTools "<commands>" --disallowedTools "Bash(git push *)" \
  --output-format text < <brief-file> > <report-file>
```

- `-p` prints the final response and exits.
- Claude has no `--cd` option, so start it in the scratch export.
- `--permission-mode dontAsk` denies any tool that isn't pre-approved, so the reviewer can't stop to wait for an approval nobody will give.
- `--restricted` ignores user, project, and local settings files, so hooks and allow rules the change adds can't run, and confines file tools to the working directories. `--strict-mcp-config` skips the export's MCP servers. `-p` skips the trust prompt, so both matter. The export's `CLAUDE.md` still loads; the brief's untrusted-content rule covers it.
- `--tools` removes Edit and Write, and `--disallowedTools` denies pushes even if an allow rule matches.
- Pre-approve only the commands the review needs, such as `Bash(gh pr view *)`, `Bash(gh pr diff *)`, and the project's commands for running specs or checks.
- Don't use `bypassPermissions` for a review.
- Codex's sandbox likely blocks this call: Claude needs network access and writes to `~/.claude`. Run it outside the sandbox with the user's approval, or use the paste route below. This is unconfirmed until a dry run.

## When the CLI isn't available

Give the user the brief to paste into the other product, and ask them to paste the report back. Say that its tool access may differ from what the brief assumes, and verify its findings the same way.
