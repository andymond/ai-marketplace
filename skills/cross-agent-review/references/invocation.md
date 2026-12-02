# Headless invocation

Run the other agent product non-interactively. Pass the brief on stdin, and save its final report to a file you then read. Check `--help` on the installed version before relying on a flag: these were checked against Codex CLI 0.172.0 and Claude Code 2.1.334.

## Codex, from Claude

```sh
codex exec --sandbox read-only --cd <repository> --output-last-message <report-file> < <brief-file>
```

- `--sandbox read-only` lets Codex read and run commands without writing to the checkout.
- **The read-only sandbox blocks network access**, so `gh` and `git fetch` fail. Before invoking Codex, fetch the branches and export each pull request into a scratch directory, either with `git archive` or as a saved `gh pr diff`. Point the brief at those paths.
- The sandbox can also refuse to start services. In one review it couldn't start PostgreSQL. Tell Codex to mark database findings PLAUSIBLE when it can't run them, and run those checks yourself while verifying.
- Run it in the background when the harness allows it. A thorough review takes several minutes.

## Claude, from Codex

```sh
claude -p --permission-mode dontAsk --allowedTools "<tools>" --output-format text < <brief-file> > <report-file>
```

- `-p` prints the final response and exits.
- `--permission-mode dontAsk` denies any tool that isn't pre-approved, so the reviewer can't stop to wait for an approval nobody will give. Pre-approve only what the review needs. That's reading tools plus the specific commands to inspect and run the change, for example `Read Grep Glob Bash(git show:*) Bash(git archive:*) Bash(gh pr view:*) Bash(gh pr diff:*)`. Add the project's own commands for running specs or checks.
- Don't use `bypassPermissions` for a review. Nothing should need write access.
- Use `--add-dir` for a scratch directory outside the repository.

## When the CLI isn't available

Give the user the brief to paste into the other product, and ask them to paste the report back. Say that its tool access may differ from what the brief assumes, and verify its findings the same way.
