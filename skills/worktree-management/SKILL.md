---
name: worktree-management
description: Manage parallel Git worktrees safely, including resource-aware setup for concurrent agents and cleanup after pull requests finish.
---

# Git worktree management

Use this skill when creating, coordinating, moving, or cleaning up linked Git worktrees. See the [official `git worktree` documentation](https://git-scm.com/docs/git-worktree) for version-specific behavior.

## Before adding parallel work

- Inspect `git worktree list --porcelain` and each relevant tree's branch and status before assigning work.
- Before starting several agents or parallel builds, check memory headroom and pressure with the host's tools (`free -h` or `/proc/meminfo` on Linux; `vm_stat`, `memory_pressure`, or `sysctl hw.memsize` on macOS). Use observed headroom and active workload, not a fixed RAM cutoff.
- Worktrees share Git objects, but builds, language servers, test processes, dependency installs, and agent contexts each add memory. Start with limited concurrency and add workers only while the machine stays responsive.
- If pressure is already high, swap is growing, or the workload is heavy, work sequentially. Do not launch a large batch and assume the machine will cope.

## Create and use worktrees

- Create a branch in a linked worktree with `git worktree add -b <branch> <path> <base>` from a current, intended base. For an existing branch, use `git worktree add <path> <branch>`. For disposable inspection, use `--detach <path> <commit>`.
- A branch normally cannot be checked out in two worktrees at once. Give each agent a distinct branch, scope, and deliverable, and confirm the tree with `git -C <path> status --short --branch` before handing it over.
- Relocate with `git worktree move`. If a tree was moved outside Git, run `git worktree repair`. Lock a worktree only when it is intentionally unavailable, with a reason.

## Clean up when a pull request is merged or closed

- Verify the PR's final state. A closed PR may be unmerged; closure is not proof that its commits are disposable.
- Before removal, check the tree's status, log, and diff against its base, and make sure wanted work is preserved on the branch or elsewhere.
- Remove a clean tree with `git worktree remove <path>`. It refuses modified or untracked content on purpose; do not bypass that with `--force` to save time.
- Delete a merged topic branch only after verifying it is merged and not checked out elsewhere. For a closed, unmerged PR, keep the branch and commits.
- If a worktree directory was deleted by hand, run `git worktree prune --dry-run` before `git worktree prune`. Prune removes stale records; it does not recover work.
- Never remove the main worktree as though it were a linked one.

Report the paths and branches created or removed, how unmerged work was preserved, and any concurrency limit chosen because of resource pressure.
