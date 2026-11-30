---
name: multi-repo-rfc-planning
description: Plan a software change across repositories by identifying shared contracts, scoping repository-specific decisions, and coordinating linked RFC reviews.
---

# Multi-repo RFC planning

Use this skill when a feature or epic spans repositories and needs architectural review. Read the accepted product spec, open stories, existing ADRs, and relevant PR discussions before drafting.

## Assign each decision an owner

- Put a decision in the shared docs when changing it would require another repository to change behavior, or when reviewers must approve an interface between repositories: API semantics, identity boundaries, event schemas, compatibility, rollout guarantees.
- Keep a decision with the implementing repo when that repo can change it while preserving the shared contract: library selection, internal storage schema, component structure, local test runners.
- Let the split follow the decisions. A feature with one contract and no substantial repo-specific choices may need one RFC. A feature that merely touches several repos may need only local implementation plans.
- Find the existing source of truth for each decision. Follow local ADR formats, numbering, and status transitions. Extend an active proposal when appropriate, and follow the supersession convention for accepted decisions.

## Draft and review

1. Capture the shared behavior, ownership, constraints, open choices, and how every consumer can verify the contract. Link the product spec and work items.
2. In each repo RFC, compare viable local options and describe the implementation, consequences, and acceptance checks. Link the shared RFC and reference its contract without copying it. Mark unresolved choices as proposals or spikes.
3. Show which decisions block implementation across repos and which can proceed independently. State the order for approving contracts, publishing them, and rolling them out, with a compatibility check when repos release at different times.
4. When opening reviews, reuse existing review PRs where possible to preserve discussion. Link companion reviews and name the decisions each owns. Read back files and verify PR destinations and links.

## Track decisions with PR labels

Where the project uses label-based review, treat the open PR as the RFC and the merged decision record as the ADR. Use one state label at a time, typically `rfc-review`, `rfc-changes-requested`, `rfc-accepted`, or `rfc-rejected`. Acceptance makes the PR eligible to merge once dependencies and checks pass. Close rejected proposals with their rationale in the review. Read PR state and labels together, and leave the document text stable on acceptance.

Supersede a merged decision with a new numbered record that links the earlier one and explains the change. Coordinate predecessor RFCs before dependent schema or implementation choices. If a review changes a shared interface, update the source decision first and reconcile companion RFCs before implementation.
