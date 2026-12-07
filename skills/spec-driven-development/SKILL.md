---
name: spec-driven-development
description: Turn a software request into accepted user stories and observable acceptance criteria, then write tests and implement the smallest change that satisfies them.
---

# Spec driven development

Use this skill for feature work where requirements need clarifying or behavior should be specified before implementation. Keep the spec proportional to the change: a small, clear request may need only a short checklist. This skill is also the home for testing guidance that applies across languages.

## Specify behavior

- Restate the user, goal, and expected outcome. Identify constraints, edge cases, and explicit exclusions that affect behavior.
- Do not invent product behavior to fill gaps. Mark assumptions so the user can accept or correct them.
- Use "As a [user], I want [capability], so that [outcome]" when that framing adds clarity.
- Express acceptance criteria as observable outcomes, including failure cases and boundaries. Avoid implementation prescriptions unless they are requirements. Keep optional ideas out of the criteria.
- Link each criterion to a verification approach, preferring tests at the level that shows the user-visible behavior.

## Agree on the spec when needed

- Present the spec and wait for acceptance when the user asked for a checkpoint, when important behavior is uncertain, or when the change is consequential or broad. For a clear, bounded request, state the working criteria and proceed.
- Treat the user's corrections as spec updates, and revisit affected criteria and tests.

## Write tests

- Use the repository's existing test tools and patterns. Do not add a framework for process conformity.
- Test externally meaningful outcomes, not internal implementation details. State the expected behavior directly; use explicit cases or a matrix for grants and state transitions. A test should keep the same expectation if unrelated inputs are reordered.
- Avoid stubbing application methods and collaborators by default. Exercise the real code path with representative data.
- When an external service needs a test double, use the lowest practical boundary, such as HTTP transport. In Ruby, [VCR](https://github.com/vcr/vcr) can replay recorded interactions while the real client builds requests and handles errors. Use realistic success and failure responses, filter credentials from recordings, and block unexpected live requests.
- Count a framework's test adapters, such as a test mail delivery method or an in-memory job queue, as test doubles. They replace the vendor client, HTTP library, and parser below them, so environment configuration can stub higher than any single test does. Keep at least one test per external integration that runs the production adapter down to the transport double. That test also catches incompatibilities between dependencies after an upgrade.
- Assert that the transport double received the request, not only that nothing raised. Test framework setup can quietly switch back to an in-memory adapter, and the test then passes without exercising the integration.
- For new behavior or a bug fix, write a targeted test first when practical and confirm it fails for the expected reason: the missing behavior or reported bug, not a setup or harness problem. If that check is unsafe or not meaningful, say why and verify another way.
- For a refactor, rely on existing coverage of the behavior being preserved, adding focused tests where it is thin.
- When the project measures coverage, check the lines and branches the change touches. For each gap, test the missing behavior. Guards for external failures, races, and invalid stored data are reachable; cover them at the lowest boundary, such as a transport double that raises. Remove code only when you can show no production path reaches it. If you keep an unreachable guard, such as an exhaustive-case `else raise`, leave it uncovered and say why. Do not stub an impossible state just to cover a line.

## Implement and report

- Implement the smallest coherent change that meets the accepted criteria. If implementation reveals a spec gap that changes user-visible behavior, pause to clarify; otherwise document a reasonable local assumption.
- Report the commands run and their results, and any criteria not covered by automated checks. Do not call the feature complete while a required criterion is unimplemented or unverified.
