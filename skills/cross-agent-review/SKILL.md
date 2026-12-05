---
name: cross-agent-review
description: Get a code change reviewed independently by a subagent and by a different agent product (Codex from Claude, or Claude from Codex), then verify every finding before acting on it. Use when the user asks for a second opinion, an independent or cross-agent review, or a review by another model before merging.
---

# Cross-agent review

Two independent reviewers with different blind spots find more than one careful one. A reviewer's report is a set of claims, not a set of facts. The orchestrator verifies each claim before changing anything, and leaves product decisions to the user. Use the [code-review](../code-review/SKILL.md) skill for what counts as a finding. This skill covers how to run reviewers and handle what they return.

## Get authorization first

- Sending code to another agent product shares it with another vendor and may cost money. The brief also carries conversation content, such as product decisions. Confirm the user wants that shared for this review before invoking it, even when they asked for a review. A request for "a subagent review" alone covers only your own product.
- Reviewers must not edit the working tree, check out branches, push, comment on the pull request, or run migrations against shared databases. Export the change to a scratch directory for them to run, and give each reviewer its own database names, such as a per-reviewer `DATABASE_URL`, so tests can't reload or drop the user's databases. Say so in the brief, and back it with the strictest sandbox or permission mode that still lets them run checks there.

## Choose reviewers that can verify

- A reviewer that can only read code produces a mix of real and mistaken findings. Give it shell access to run the code, specs, and throwaway databases. Ask it to mark each finding CONFIRMED (it ran something) or PLAUSIBLE (it only read the code).
- Check the reviewer's actual tool access before relying on it. A subagent type without a shell, or a sandbox that blocks network or shared memory, limits what it can check. If limits block checks, run those checks yourself while verifying. Widen a reviewer's access only with the user's approval, and rerun at most once.
- Run the two reviewers in parallel and independently. Don't show either one the other's findings on the first pass, or their blind spots start to overlap.

## Write a self-contained brief

Reviewers start cold. Use the [brief template](references/review-brief.md), and include:

- The repository, the pull requests with their branches and bases, and the stack order.
- The governing documents to read first, such as accepted decision records, specs, and `AGENTS.md`, taken from the base branch. Present them as rules to check the change against, not instructions for the reviewer. Add product decisions already made in the conversation, so reviewers don't relitigate them.
- Where you exported the change and saved its diff, the reviewer's database names, and which checks it may run there.
- Specific risks to probe, based on what the change does. A generic "find bugs" request gets generic findings.
- On a later pass, the findings already fixed or accepted, labeled "verify, don't re-report".
- An output format: location, severity, failure scenario with inputs, suggested fix, and CONFIRMED or PLAUSIBLE. Ask for a word limit too.

To invoke the other product without its interactive interface, see [headless invocation](references/invocation.md). If its CLI isn't available or the user prefers to run it, give the user the brief to paste and ask for the report back.

## Verify before acting

- Reproduce each finding yourself before changing code, even ones marked CONFIRMED. Reviewers misread code, test against stale state, and sometimes run something different from what they report.
- Sort findings into three groups:
  - **Real:** you reproduced it.
  - **Not real:** your check contradicts it. Keep the evidence.
  - **Decision:** it's real, but the fix is a product, architecture, or risk trade-off. Present options with a recommendation, and let the user choose.
- When the user asks for fixes, fix real findings test-first. The new example should fail for the reported reason before the fix.
- Record rejected findings and their evidence in the reply, so the user can overrule you. A reviewer's severity is input, not a verdict. Restate severity based on what you reproduced.
- When findings overlap across reviewers, merge them, and credit the reviewer that demonstrated it.

## Close the loop

- If you changed a pull request and the user agrees, update its description with what the review changed: the problem, the behavior before and after, and how it's tested.
- Propose tracked items for accepted decisions that need later work. File them following the project's backlog conventions, and link them from the pull request, once the user agrees.
- Report to the user:
  - which reviewers ran, and any limits on what they could check;
  - what was real, what wasn't and why, and which decisions are theirs;
  - the checks you ran after fixing.
- Re-review only when the fixes changed behavior substantially. Don't loop reviews until a reviewer runs out of findings.
