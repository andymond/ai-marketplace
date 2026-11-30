# Issued secrets

Use this when a workflow issues an invitation, reset, or other bearer token.

- Trace the token from generation through storage, returned objects, and delivery. Check every representation callers actually log or serialize. In Ruby, overriding a `Data` result's `inspect` can leave its default `to_s` exposing the value through interpolation. Verify both with a non-secret test value.
- Store a digest when later requests only need to verify a presented token.
- When issuing also writes other records, deliver after the transaction that owns the whole operation commits. A save callback can run before a later write fails, and a service returning from a nested savepoint leaves the outer transaction open, so trace the actual caller through that boundary.
- Decide what an operator or user can do when delivery fails after commit, and test that path along with the persisted outcome.
- Keep raw tokens out of ordinary logs and background job arguments.
