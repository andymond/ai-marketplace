# Database tasks and deploys

Use this when adding migrations or changing how a deploy prepares the database.

- Use Rails generators for migrations and `bin/rails db:prepare` for ordinary local and CI setup.
- Before relying on `db:prepare` or `db:migrate` in a production pre-deploy step, know what they do on an unexpected database. In Rails 8.1, both load the schema file when the database has no `schema_migrations` table. That schema's `create_table ... force: :cascade` drops existing tables with the same names, and neither task runs the protected-environment check.
- Guard against that state before the deploy runs them, for example with a task that aborts when the database has tables but no `schema_migrations`. Check the installed Rails version's database tasks rather than relying on this note.
