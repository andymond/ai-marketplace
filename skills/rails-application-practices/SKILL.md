---
name: rails-application-practices
description: Implement or review Rails application changes involving domain placement, controller inputs, Active Record queries, migrations, authorization policy, RSpec setup, or Packwerk boundaries using the application's established conventions.
---

# Rails application practices

Use the Rails version, binstubs, and test runner the repository selects. Before adding a Rails mechanism, find the closest example in the application, and check the installed Rails source or guides for that version when behavior is unclear.

Load a reference when the change calls for it:

| Change | Reference |
| --- | --- |
| New workflow, change across packs, or readability review | [Rails design and review](references/design-and-review.md) |
| Bounded context, package API, or Packwerk enforcement | [Domain-driven design and Packwerk](references/domain-boundaries.md) |
| Credentials, boot-time settings, or a checked-in policy registry | [Fixed configuration](references/configuration.md) |
| Invitation, reset, or other issued tokens | [Issued secrets](references/issued-secrets.md) |
| Migrations, `db:prepare`, or deploy-time database tasks | [Database tasks and deploys](references/database-tasks.md) |
| RSpec setup, factories, or database cleanup | [RSpec setup](references/rspec-setup.md) |
| Browser sign-in, logout, or session storage | [Browser sessions](references/browser-sessions.md) |

## Model relationships and query from the owning record

- Start with Active Record associations and named scopes. Filter by ownership and record identity before loading rows. For a relationship with its own state, such as a tenant membership with a role and status, query that record by tenant and user. Use an association join when related state must be read in the same statement.
- Prefer Active Record query methods for joins, predicates, and projections. Consider Arel when Active Record cannot express the query clearly, and raw SQL only for a concrete database requirement the project permits.
- On a frequently invoked path, check the generated query and its index alignment. For authorization, preserve revocation behavior and any required snapshot consistency while simplifying a query.
- Keep records and query details inside their owning pack. Use public interfaces for dependencies declared in Packwerk. Keep test setup from widening a pack's production API or bypassing its privacy checks.

## Express policy and state explicitly

- Keep an outcome separate from its reason. Preserve relevant domain state across an interface and define predicates such as `blocked?` near that state.
- Put named classes and value objects, including `Data.define` results, in their own Zeitwerk-compatible files. Do not copy a nearby inline declaration that breaks this rule.
- Prefer `attr_reader`, `attr_writer`, or `attr_accessor` for instance state, and use them inside the class instead of `@instance_variable`. Keep accessors private when the state is internal. Reserve `unless` for a simple guard that reads naturally.

## Read controller inputs from their request source

- Rails `params` merges the query string, request body, and route segments, so a value can arrive from a source the API contract does not document. When the application names each source, such as `body_params` and `path_params` on its base controller, read inputs through those helpers. Introduce them once a second controller needs the same rule, with a comment stating why.
- Accept credentials, tokens, and state changes only from the request body. Query strings reach access logs, browser history, analytics, and `Referer` headers.
- Keep strong parameters at the point of use, as in `body_params.permit(:role)[:role]`. `permit` keeps only scalar values, so an array or hash becomes `nil` and follows the invalid-input path.
- Cover the source rule with request specs: send the value in the query string and as a non-scalar, and check that each gets the documented denial.

## Verify through Rails

- Use Rails generators for migrations. Use the configured test runner against the real database for constraints, tenant scoping, and persisted policy changes.
- Check both allow and denial paths. For tenant authorization, cover a different tenant, role changes, revocation, and precedence of tenant or account blocks.
- Run Zeitwerk and Packwerk checks when the project uses them, and read their exit status.

[Rails association guide](https://guides.rubyonrails.org/association_basics.html) · [Rails query guide](https://guides.rubyonrails.org/active_record_querying.html) · [Rails autoloading guide](https://guides.rubyonrails.org/autoloading_and_reloading_constants.html)
