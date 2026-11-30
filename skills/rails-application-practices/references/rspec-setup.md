# RSpec setup

Use this when writing or restructuring specs, factories, or database cleanup.

- Declare scenario data in the closest `context`. Use lazy `let` when the example or subject references the object, and `let!` when a persisted row must exist before the code under test queries for it. Keep the state transition under test visible in the example.
- Use FactoryBot factories for existing models. When the project adopts short factory calls, include `FactoryBot::Syntax::Methods` in shared RSpec configuration and use `create(:factory)` in examples.
- Load `rails_helper` from `.rspec` when the suite expects Rails on every run. Keep explicit requires when the repository also supports fast specs that run without booting Rails.
- For a mailer or job that calls an external service, add a spec that uses the production adapter, such as `ActionMailer::Base.delivery_method = :resend`, with the API stubbed by WebMock or a sanitized VCR cassette. Assert the request with `have_been_requested`. RSpec Rails mailer specs set `delivery_method` back to `:test` during setup, which runs inside `around` hooks, so set the adapter in a `before` hook.
- Prefer RSpec Rails transactional fixtures for changes covered by per-example rollback, including factory records. Verify isolation before adding Database Cleaner. When an example needs committed data visible to another process or connection, choose targeted cleanup for that group and verify the visibility and cleanup behavior.

[FactoryBot RSpec setup](https://github.com/thoughtbot/factory_bot/blob/main/GETTING_STARTED.md#rspec) · [Rails test transactions](https://guides.rubyonrails.org/testing.html#transactions)
