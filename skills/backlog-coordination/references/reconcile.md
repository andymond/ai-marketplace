# Reconcile a backlog

Compare these sources and treat the code and deployments as the source of truth:

1. **Board items:** status, release or priority fields, and linked PRs.
2. **Issues in every repo,** open and closed, including those that never reached the board.
3. **Pull requests in every repo,** merged, open, and closed without merging, and the issues they reference.
4. **The default branch and the running system:** routes, contracts, adapters, configuration, and health or status endpoints. A merged PR may be incomplete, superseded, or not yet deployed.

Then:

- Flag open work that has no story, stories marked In Progress that nobody is working on, closed stories with unverified criteria, and issue bodies a later decision has made out of date.
- Leave a comment on every issue you change, with the evidence. A status change with no comment is hard to review and easy to reverse by mistake.
- Order the backlog by what blocks the next release. Within a release, order by dependency, and put verification and release-checklist stories after the work they check.
- Report what changed, what you couldn't verify, and the decisions that belong to the user, such as scope cuts or release assignments.

Don't modify local checkouts that are on other branches or have uncommitted work. Read the remote default branch instead.
