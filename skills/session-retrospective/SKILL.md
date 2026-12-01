---
name: session-retrospective
description: Review a finished or ending work session for lessons that should change this marketplace's skills, then propose sanitized, evidence-backed edits. Use at the end of a session, when asked what a session taught, or when the session-retrospective hook runs it on a transcript.
---

# Session retrospective

Find the few moments in a session that should change future guidance, and turn each into a specific edit to a marketplace skill. Zero lessons is a good result for a routine session.

## Find candidates

Look for moments where the outcome depended on something the skills did not say, or said wrongly:

- The user corrected an approach, rejected a plan, or restated a preference the agent should already have known.
- The agent retracted a confident claim, or a check passed for the wrong reason, such as a test that exercised nothing.
- A defect escaped existing practices, such as tests, review, or configuration checks, and the reason generalizes beyond this project.
- A tool, framework, or platform behaved in a non-obvious way that cost real time and will recur in other projects.

Skip project facts, such as a repository's commands, domain terms, or deploy steps. They belong in that project's instructions or memory, not here. Skip one-off mistakes that existing guidance already prevents when followed.

## Check against current guidance

- Read the skills each candidate touches. In this plugin they sit beside this skill's base directory, as `../<skill>/SKILL.md` and its `references/`.
- When the guidance already covers the case and was simply not followed, drop the candidate. When it covers the case vaguely, propose the sharper wording.
- Prefer a sentence or bullet in an existing skill over a new skill. Propose a new skill only for a repeatable task that no skill owns.
- Drop candidates that match an open lesson or issue you were given.

## Sanitize every lesson

Marketplace lessons are public. Write each one so it reads as general engineering guidance:

- Leave out people's names, emails, handles, organization and repository names, issue numbers, internal URLs, hostnames, file paths, and credentials.
- Describe the situation by technology and shape, for example "a Rails mailer sending through an HTTP email API", not by product or customer.
- Keep code to the smallest generic example that clarifies the guidance, using public library names only.
- If a lesson can't be told without private detail, leave it out.

## Write each lesson

Give each lesson:

- **title:** a short imperative, such as "Treat framework test adapters as test doubles".
- **skill:** the target skill folder, or `new:<name>` for a proposed skill.
- **change:** the exact text to add or replace, written in the target skill's voice and length.
- **why:** the general failure it prevents, in two or three sentences.
- **evidence:** what happened in the session, sanitized.

Return at most three lessons, the strongest first.

## Hand off the result

- **In a live session,** present the lessons and ask which to keep. File issues or open a marketplace pull request only when the user asks, following [pull request hygiene](../pull-request-hygiene/SKILL.md).
- **When run by the hook,** read only the files you are given and return the lessons in the requested JSON shape. Do not file anything yourself. The hook checks each lesson for private details before filing it.
