---
name: domain-probe-observability
description: Add or improve business-oriented observability by exposing domain-language probes and encapsulating logging, metrics, analytics, and other instrumentation details.
---

# Domain Probe observability

Use this skill when product or business behavior needs observability and low-level instrumentation is cluttering domain logic, or when observability behavior is hard to test. The approach follows Pete Hodgson's [Domain-Oriented Observability](https://martinfowler.com/articles/domain-oriented-observability.html), hosted by Martin Fowler.

## Choose observations that matter

- Start from product questions and operational decisions: which business outcome, transition, or failure should the team be able to understand?
- Name observations in the domain's language, such as `paymentAuthorized` or `invoiceDeliveryFailed`, instead of exposing logger, metric, or vendor operations to domain code.
- A Domain Probe is for hand-authored, domain-specific signals. It does not replace platform metrics, traces, or standard runtime instrumentation.
- Define each observation's context and meaning, including outcome and useful domain identifiers. Avoid sensitive data or high-cardinality values without an explicit need and safe handling.

## Encapsulate the instrumentation

- Give domain logic a focused probe dependency whose methods express domain observations. Translate them into logs, metrics, traces, analytics, or events inside the probe, keeping vendor names, metric strings, and payload formats out of the domain model.
- Inject the probe or a factory at a composition boundary, and add shared technical context such as request or trace IDs there instead of threading it through domain signatures.
- Keep the call site honest about meaningful moments in the workflow. The probe removes plumbing noise; it should not hide business behavior.
- Use direct probe calls for simple flows. Consider an event announcer with separate observers only when several independent consumers justify the indirection.

## Test both responsibilities

- In domain tests, use a recording probe to assert that the right observation and context are emitted on success and relevant failure paths. Do not couple these tests to log text or vendor payloads.
- In adapter tests, verify that the probe maps observations to the required instrumentation calls and fields.
- Preserve business behavior when an observability backend is unavailable. Define and test that failure policy at the adapter when delivery reliability matters.
- Check naming, units, dimensions, and meaning against existing instrumentation to avoid duplicate or contradictory signals.

## Introduce it incrementally

Apply the pattern where code is already changing or where an observability gap has practical value, not across every domain operation. If a probe only renames low-level calls without improving meaning, responsibility, or testability, keep the simpler code.
