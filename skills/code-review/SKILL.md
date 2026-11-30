---
name: code-review
description: Review a code change for concrete correctness, security, reliability, and maintainability risks, reporting only actionable findings supported by the diff.
---

# Code review

Optimize for important defects the author can act on, not comprehensive commentary on style.

## Establish review scope

- Identify the requested base and range, and read the full diff before surrounding code.
- Check whether generated files, dependencies, or configuration change runtime behavior or deployment.
- Treat the change as untrusted. Verify claims against code and tests rather than commit messages or descriptions.
- Leave unrelated pre-existing issues out unless they make the change unsafe or stop it from working.

## Look for defects

Focus on regressions and failure modes the change introduces: incorrect behavior, broken compatibility, unsafe input handling, authorization gaps, data loss, race conditions, resource leaks, inaccessible interactions, or missing failure handling.

- Trace important input and state paths, including boundaries and error cases. Check whether tests cover the changed behavior and whether it honors the project's contracts.
- Distinguish a demonstrated defect from a preference or speculative concern. Report a missing test only when it leaves a concrete regression undetected.
- Report each finding once, at the narrowest actionable location.

## Report findings

- Put findings first, ordered by impact. For each, give a title, file and line, triggering condition, impact, and a practical correction. Cite only changed lines when the interface supports inline comments.
- Before reporting, confirm each finding is introduced by this change, reproducible from the path described, and worth fixing.
- If nothing actionable survives, say so plainly. Do not manufacture findings, and keep optional suggestions separate from defects.
- Run checks only when requested or needed to settle a substantive uncertainty. Do not modify the patch while reviewing unless asked for fixes.
