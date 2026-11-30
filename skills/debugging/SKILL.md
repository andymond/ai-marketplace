---
name: debugging
description: Diagnose a software defect from a symptom or report by reproducing it, narrowing the cause with evidence, and making a focused fix.
---

# Debugging

Prefer a verified explanation and a small correction over speculative edits.

## Establish the failure

- Pin down expected behavior, observed behavior, and the triggering conditions. Reproduce with the narrowest safe steps, preserving the environment and input. Avoid actions that could damage user data or live systems.
- If it cannot be reproduced, say what is known and what evidence is missing. Do not present a hypothesis as the root cause.

## Narrow the cause

- Trace the failing path from its inputs through state and dependencies. Form a few testable hypotheses and choose checks that tell them apart.
- Change one variable at a time. Prefer existing logs, focused inspection, or a minimal reproduction over broad instrumentation or unrelated refactoring.
- When an exception follows a call with an external effect, such as sending an email, charging a card, or calling a webhook, check whether the effect happened before treating the call as failed. An error while parsing the response can come after delivery, and compensating logic such as a revoke or retry then acts on a false premise.
- Separate the root cause from its symptoms, and name assumptions about environment, timing, data, or permissions.

## Fix and verify

- Make the smallest change that corrects the cause. Add a regression test tied to the observed failure when the project has a suitable pattern.
- Do not claim resolution unless the original conditions were exercised.
- If the cause points to a broader design issue, or to fixes with different product consequences, explain the options and ask before expanding scope.

Report the trigger, root cause and evidence, the change, and what remains uncertain or unverified.
