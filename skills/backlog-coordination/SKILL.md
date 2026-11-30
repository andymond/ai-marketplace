---
name: backlog-coordination
description: Keep issues and project boards in step with the work. Use when starting or finishing work tied to a story, opening or merging a pull request, or reconciling a backlog against merged code and deployments.
---

# Backlog coordination

Use this skill when work has a tracking issue or should have one, and when someone asks whether the backlog reflects reality. The goal is a board that tells the next person, or agent, what is actually done, what someone is working on, and what comes next, without them having to rebuild it from Git history.

Follow the project's instructions for where stories live, which board and fields they use, and what each release or priority value means. This skill covers the parts that tend to drift.

## Before starting work

- Find the story the work delivers. Search open and closed issues in every repo involved, and the board, before creating one. If none exists, create it with observable acceptance criteria (see the spec-driven development skill) and add it to the board with the project's required fields, such as status and release. An issue that isn't on the board is invisible to whoever reviews the backlog next.
- Read the story's acceptance criteria and its latest comments. If an accepted decision has changed the plan since the story was written, update the story before building against it.
- Move the story to In Progress only when work is starting now. In Progress means someone is working on it. If work stalls or moves to another story, move the story back and leave a comment saying what is done.

## Link pull requests deliberately

- When stories and code live in different repositories, qualify every issue and PR reference (`owner/repo#N`, or a short repo name the team agrees on) in descriptions, comments, and chat. Numbers overlap across repositories, so a bare `#N` can point to the wrong item.
- On GitHub, a closing keyword such as `Closes owner/repo#N` links the PR to the issue and closes the issue when the PR merges into the default branch. It works across repositories. Use it only on the PR that completes the story's last acceptance criterion.
- When a PR delivers part of a story, reference the issue without a closing keyword (for example, `Part of owner/repo#N`) and comment on the issue with what this PR covers. Keywords only take effect on PRs that target the default branch, so a stacked PR needs the reference repeated on the PR that finally lands.
- Do not put closing keywords in commit messages when a story spans several PRs. They close the issue on merge without linking the PR.

## After a merge

- Tick each acceptance criterion the merge satisfied, and cite the evidence: the PR, a spec, a command's output, or a check against the running deployment. Don't tick a criterion just because a PR's title says it was done.
- Close the story only when every criterion has been verified. If the code has merged but a criterion can't be checked from the repo (a rollback rehearsal, a manual setup step, a production check), leave the story open. Comment on what is verified, what remains, and why the story wasn't closed automatically. Name the issue or check that will close it.
- When review or implementation changes the scope, move the deferred part into a new linked issue and say so on the original. Don't leave unchecked boxes with no explanation.
- Learn what the board's automations do. Some boards close an issue when its status is set to Done, or set Done when an issue closes or a PR merges. Before changing a field, know what else it will change, and correct any status an automation set wrongly.

## Reconcile a backlog

When asked to sync or reprioritize the backlog, compare these sources and treat the code and deployments as the source of truth:

1. **Board items:** status, release or priority fields, and linked PRs.
2. **Issues in every repo,** open and closed, including those that never reached the board.
3. **Pull requests in every repo,** merged, open, and closed without merging, and the issues they reference.
4. **The default branch and the running system:** routes, contracts, adapters, configuration, and health or status endpoints. A merged PR may be incomplete, superseded, or not yet deployed.

Then:

- Flag open work that has no story, stories marked In Progress that nobody is working on, closed stories with unverified criteria, and issue bodies a later decision has made out of date.
- Leave a comment on every issue you change, with the evidence. A status change with no comment is hard to review and easy to reverse by mistake.
- Order the backlog by what blocks the next release. Within a release, order by dependency, and put verification and release-checklist stories after the work they check.
- Report what changed, what you couldn't verify, and the decisions that belong to the user, such as scope cuts or release assignments.

Don't modify local checkouts that are on other branches or have uncommitted work. Read the remote default branch instead.

For GitHub Projects commands and pitfalls, see [GitHub Projects reference](references/github-projects.md).
