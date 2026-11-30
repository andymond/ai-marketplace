---
name: clean-code-practices
description: Write or refactor code for simplicity and modularity. Make control flow and responsibilities clear with meaningful method and variable names, and remove redundant logic while preserving behavior.
---

# Clean code practices

Use this skill when writing or refactoring code for clarity and maintainability. It is informed by Robert C. Martin's [Clean Code](https://www.pearson.com/en-us/subject-catalog/p/clean-code-a-handbook-of-agile-software-craftsmanship-2nd-edition/P200000013239); apply its principles as judgment aids, not mechanical rules. Language-specific guidance lives in the language and framework skills, and testing guidance in spec-driven development.

## Make the normal path easy to read

- Start with direct code in the module that owns the behavior, readable from the entry point in execution order. Prefer positive conditions and short guards that keep the main path flat.
- Name a compound condition after the decision it represents: a local variable when the name helps at one site, a method when the operation has a coherent responsibility. Keep straightforward expressions inline.
- Remove branches, fallbacks, duplicate validation, and state that serve no distinct behavior. Handle cases together when they have the same result and caller action. Check missing, invalid, and previously persisted values before simplifying.
- Keep related reads and writes together, particularly when they share a transaction or lock. Extract work behind a focused interface when the caller can use it without knowing the details.

## Make names and data flow carry intent

- Use names and encapsulation to communicate purpose. If a comment explains what the next lines do, improve the names or structure first. Reserve comments for intent, constraints, or decisions the code cannot express.
- Follow each important value from the public signature to the branch that uses it, keeping the same domain name across layers when the meaning is the same. If a policy accepts only a user ID, call it `user_id` at the entry point and downstream.
- Make data flow and side effects visible. At a boundary, make clear who produced or validated a value and who consumes it. Avoid hidden state, surprising mutation, and functions that appear to answer a question while changing the system. Give a decision an explicit outcome and a separate reason when callers need both.
- Name predicates for the state they examine when several states coexist. Use named arguments when mapping several similar values into a value object.
- Handle errors where a useful decision can be made. Preserve context, avoid swallowing failures, and do not use exceptions or sentinel values for ordinary control flow.
- Keep each new layer accountable for a real responsibility. A forwarding wrapper, a flag with no consumer, or a catch-all configuration object adds work for readers. Use existing interfaces before introducing another abstraction, and do not copy a nearby pattern that contradicts a written project rule.

## Protect behavior while improving code

- Make one coherent change at a time, and keep unrelated cleanup out of a feature or fix.
- Treat small functions, low coupling, and no duplication as tradeoffs. A little duplication can be clearer than a premature abstraction; a small function can still have several inseparable steps.
- Before handing off, read the whole diff from its entry points through the tests, and fix unclear names, hidden assumptions, and unnecessary indirection while the change is still focused. Call out remaining tradeoffs rather than claiming a style rule makes the code objectively clean.
