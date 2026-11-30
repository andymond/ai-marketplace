---
name: kotlin-code-practices
description: Write, refactor, or review Kotlin code for readability and maintainability. Use for Kotlin control flow, nullability, collection pipelines, public APIs, Java interop, or coroutine changes.
---

# Kotlin code practices

Follow the module's Kotlin version, build, and lint configuration. Preserve caller-visible behavior during refactors, including ordering, exception behavior, mutation, and cancellation.

## Make the next reader's job easy

- Use named arguments for positional booleans and same-typed parameters whose meaning would otherwise be unclear.
- A short `map` or `filter` pipeline suits transformations. Use a loop when several exits, state updates, or effects need to stay visible. Check whether changing a pipeline changes evaluation order, allocation, or consumption of its input.
- Use each scope function for one clear job: `let` for a small nullable transformation, `apply` for configuring an object. Introduce a named local when nested receivers, `it`, or a long chain hide ownership. Add an extension when the receiver makes the call read more naturally.

## Make types and boundaries carry intent

- Model legitimate absence with nullable types and handle it where the policy belongs. Validate Java platform types and external input at the boundary. Reserve `requireNotNull` and `checkNotNull` for argument and state invariants. Avoid `!!`, unchecked casts, and fallback values that hide invalid input.
- Use a sealed result or a named domain type when callers must distinguish outcomes or easily confused values, with an exhaustive `when` where a new variant should force a caller decision.
- Prefer `val` and read-only collection interfaces. A read-only view can still share mutable backing data, so copy at an ownership boundary when the contract promises an independent snapshot.
- Keep implementation details private or internal. Give public library functions explicit return types. Review Kotlin and Java call sites, including overloads and default arguments, before changing a published API.

## Keep coroutine behavior visible

- Launch work in a scope owned by the operation or application lifecycle, with clear start and shutdown. A `suspend` function can still block a thread, so move blocking I/O to the right dispatcher at the boundary that owns it.
- Preserve cancellation when translating failures, including in broad catches and `runCatching` recovery. Rethrow `CancellationException`. Tie resource cleanup to ownership with `use` or `finally`.

## Verify the change

Run the configured Kotlin formatting or analysis tasks. Cover changed behavior at the call boundary, such as absent input, collection order, mutation of shared data, or cancellation. In review, show readability impact with a concrete call site.

[Kotlin coding conventions](https://kotlinlang.org/docs/coding-conventions.html) · [Scope functions](https://kotlinlang.org/docs/scope-functions.html) · [Collection types](https://kotlinlang.org/docs/collections-overview.html) · [Java interop](https://kotlinlang.org/docs/java-interop.html) · [API readability](https://kotlinlang.org/docs/api-guidelines-readability.html) · [API compatibility](https://kotlinlang.org/docs/api-guidelines-backward-compatibility.html) · [Coroutine cancellation](https://kotlinlang.org/docs/cancellation-and-timeouts.html)
