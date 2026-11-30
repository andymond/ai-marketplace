---
name: architecture-research
description: Research a software architecture or dependency decision using project context and current authoritative sources, then recommend a proportionate option with tradeoffs.
---

# Architecture and dependency research

Use this skill when choosing a library, framework, service, integration, or system design. Ground the answer in the project's needs and the state of the technology at decision time.

## Frame the decision

- Start from the existing architecture and dependency manifests. Clarify the job to be done, scale, operating environment, team familiarity, compatibility needs, and cost or maintenance limits.
- Separate requirements from preferences and assumptions. Keep the option set small enough to decide.
- Include the status quo when it is viable. Count the cost and risk of migration, operations, and future upgrades, not only implementation convenience.

## Verify current claims

- Research facts that change: support status, API behavior, compatibility, licensing, security advisories, pricing, and release activity.
- Prefer primary sources: official documentation, release notes, source repositories, standards, and vendor terms. Corroborate consequential claims or real-world operational experience with independent sources.
- Cite direct links next to the claims they support. Distinguish verified facts from inference, with date or version context where it matters.
- Do not treat popularity, a benchmark, or a feature list as proof that an option fits the user's workload.

## Compare and recommend

- Compare only decision-relevant criteria, such as correctness, compatibility, effort, operational burden, performance for the stated workload, security, license, cost, ecosystem, and reversibility. Avoid numeric scores the evidence does not support.
- Make a clear recommendation tied to the stated constraints. Say when keeping the current design or delaying the decision fits best.
- If the choice hinges on an unresolved product or operational constraint, give the smallest useful set of options and ask for that decision.

## Implement only when asked

- A research request authorizes analysis and a recommendation, not installation, migration, account creation, or production changes.
- If implementation is requested, start with a small validation or migration path that tests the key assumptions, and keep rollback options where practical.
- Record sources, version context, tradeoffs, and assumptions clearly enough that the decision can be revisited.
