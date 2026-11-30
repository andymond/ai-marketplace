# Fixed configuration

Use this when adding credentials, deployment settings, or policy that stays fixed for the life of a process.

## Choose the source and validate at boot

Choose the source and defaults in the Rails configuration layer. For example, load a provisioning allowlist from credentials, validate the whole list in an initializer, and expose the frozen result through application config. Workflows then read the resulting values. The provisioning operation can express eligibility as a membership check without repeating presence checks.

- Decide explicitly what a missing setting and an empty list mean in each environment. Put environment-specific defaults and intentional opt-outs in environment configuration instead of silently storing `nil` and discovering it on a request.
- If a setting is required, fail boot with the key and the expected format.
- Give absent, null, and malformed values one validation path when they need the same correction. Keep checks separate when they point to different fixes, such as a malformed credentials mapping and an invalid callback origin.

## Keep initializers focused

- Keep the initializer to boot wiring. If validation has several responsibilities, extract a namespaced module and require it explicitly from `lib/`, or use the application's autoload-once setup. Give distinct rules names such as `validate_origin!`.
- A bare method defined at the top level of an initializer becomes a private method on `Object`. Keep simple assignments inline.
- Keep the initializer independent of reloadable application classes.

## Checked-in policy registries

When fixed policy is easier to review as a checked-in registry, load it from a `Rails.root` path in an initializer, validate it at boot, and store normalized, frozen data in application configuration. Deny unknown roles and capabilities. Read changing state, such as membership and blocks, from the database. Consider database-backed grants only when runtime editing justifies an audit and cache-invalidation design.

## Verify

Verify configuration failures by booting Rails in the target environment. Use domain specs for accepted and denied operations once configuration has loaded. Keep data that changes while the process runs in its runtime source.
