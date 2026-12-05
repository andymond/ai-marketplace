---
name: pull-request-hygiene
description: Plan, review, or prepare pull requests that are modular and small, targeting fewer than 250 changed lines and fewer than 7 changed files.
---

# Pull request hygiene

Aim for one cohesive purpose per PR: at most 249 added plus deleted lines and at most 6 changed files.

## Plan a reviewable change

- Define the behavior or maintenance outcome this PR owns. Keep unrelated refactors, formatting sweeps, generated churn, and opportunistic fixes out.
- Keep the tests, docs, and configuration needed to deliver that outcome in scope. Do not cut them to meet the size target.
- Estimate size early. If the work will exceed either limit, split it into coherent, independently reviewable steps before implementing.
- For dependent changes, stack PRs and target each at the branch it depends on. Explain the dependency and how to retarget after earlier PRs merge.

## Measure the whole PR

- Count the complete diff against the PR's actual base, not the latest commit: `git diff --shortstat <base>...HEAD`, and `--numstat` for per-file counts. Confirm the base is current. Binary and renamed files count toward the file limit.
- Recheck after each substantial update, including generated files and merge-base changes.
- Do not hide scope by dropping needed tests or splitting one logical change into misleading commits.

## Split when needed

- Choose boundaries that leave each PR understandable on its own: a prerequisite refactor, an isolated feature slice, or documentation that can be reviewed independently.
- Avoid splits that leave intermediate branches broken or make reviewers reconstruct the whole change. If no clean split exists, explain why and ask before exceeding the limits.
- When an existing PR already exceeds the limits, report the counts and offer a split plan instead of expanding it.

When a pull request already has review activity and needs splitting, or review fixes must flow through a stack, use the [review-preserving split example](references/review-preserving-splits.md).

## Prepare the review

- Self-review the full base diff. Trace public inputs through the changed behavior and specs, and fix concrete readability or convention issues before asking for review.
- Judge each check by its exit status, not the last line of its output. Some tools print a reassuring summary after reporting failures. Report what was and was not run.
- A passing check can still report findings, such as uncovered lines. When the project measures coverage, run its report for the changed lines before pushing, and read CI's annotations when it finishes. On GitHub, `gh run view <run-id>` lists them, while `gh pr checks` shows only pass or fail. Find the run id in the links from `gh pr checks --json name,link`, or with `gh run list --commit <head-sha>` for the head commit's run. A coverage app such as Codecov reports on its own check, not in `gh run view`. Fix findings on lines the PR changes, or explain why they stay.
- Write a title and description covering intent, scope, tests, and dependencies on other PRs. Link the story, using a closing keyword only when the PR completes it (see the backlog coordination skill). Do not merge unless the user asks.
