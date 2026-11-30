---
name: portfolio-maintenance
description: Update a personal software portfolio or career site while keeping its claims accurate, its design intentional, and its project documentation current.
---

# Portfolio maintenance

Use this skill when editing a personal or professional portfolio, résumé site, or career-history page. Keep the site grounded in the owner's current goals and verified experience.

## Work from the real source of truth

- Check the actual files and references. Do not assume the README describes the current implementation.
- Treat the owner's explicit corrections as authoritative. Compare résumé and site claims, and resolve conflicts before publishing rather than guessing.
- Describe contribution precisely: distinguish building or owning a system from participating in its design, operating it, or being familiar with it.
- Keep copy specific to the person's work and motivations. Avoid generic positioning, claims repeated across sections, and language that turns past assignments into personal preferences.
- Verify employment status, role progression, dates, and job-search status with the owner or current material before presenting them as current.

## Make focused site changes

- Learn the existing structure and design before introducing a framework, dependency, or redesign. For a static site, prefer semantic HTML and existing CSS when they meet the request.
- Use native elements such as `<details>` and `<summary>` for simple disclosure.
- Treat image placement and crop as design. Keep imagery proportionate to nearby content, preserve focal areas, set intrinsic dimensions and alt text, and lazy-load below-the-fold images.
- For visual changes, inspect the rendered page at relevant viewport sizes when preview tools exist, and revise mismatched crops, spacing, or hierarchy before calling it done.
- Keep keyboard access, contrast, responsive layout, and reduced-motion preferences intact.

## Keep documentation truthful

- After a change, compare the README with the actual pages, assets, tooling, preview steps, and publishing setup, and fix statements the change made inaccurate.
- Verify package or build claims from manifests and code references. A leftover vendored directory does not mean the site needs that package.
- Document stable workflows for the next editor: where content and styles live, how to preview, how résumé links are maintained, and what publishes the site. Leave temporary branch or PR details out.

## Review and delivery

- Read the final diff for factual drift, duplicated copy, unintended asset churn, and changes outside the request.
- Permission to edit locally is not permission to publish, merge, or make external changes.
