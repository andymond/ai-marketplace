# GitHub Projects reference

Commands for working with a GitHub Projects (v2) board using the `gh` CLI. They need the `project` token scope. Add it with `gh auth refresh -s project` if a command reports a missing scope.

## Read the board

```sh
gh project list --owner <org>                      # org boards; repeat for a user owner
gh project field-list <number> --owner <org> --format json
gh project item-list <number> --owner <org> --limit 500 --format json
```

- `item-list` returns 30 items by default. Always set `--limit` above the board size, or items go missing without any warning.
- Single-select values such as Status appear by name in `item-list`, but `item-edit` needs the field ID and the option ID from `field-list`.
- Draft items have no repository or number. Handle them separately when matching items to issues.

## Change items

```sh
gh project item-add <number> --owner <org> --url <issue-url> --format json -q .id
gh project item-edit --project-id <project-node-id> --id <item-id> \
  --field-id <field-id> --single-select-option-id <option-id>
```

- `item-add` returns the item ID, so you can set fields straight away.
- To rename or describe single-select options, use the GraphQL `updateProjectV2Field` mutation with `singleSelectOptions`, and pass each existing option's `id`. The list replaces every option, and an option sent without its `id` is created as a new option. Items that had the old option lose their value. Save each item's value first and compare afterwards.
- Automations run on these edits. Setting Status to Done can close the issue. Closing or reopening an issue can change Status. Read the board's workflow settings, or watch what happens on the first edit, before making many changes.

## Reorder items

There is no CLI command for this. Use the GraphQL mutation. Leave out `afterId` to move an item to the top:

```sh
gh api graphql -f query='mutation($p:ID!,$i:ID!,$a:ID!){
  updateProjectV2ItemPosition(input:{projectId:$p,itemId:$i,afterId:$a}){clientMutationId}}' \
  -f p=<project-node-id> -f i=<item-id> -f a=<previous-item-id>
```

It takes one call per item. A full board can take minutes, so run it in the background and confirm the order afterwards. The order shows in table views that aren't sorted by a field.

## Link pull requests

- Closing keywords (`close`, `fix`, `resolve` and their variants) in a PR description link and auto-close up to 10 issues, including issues in other repositories (`Closes owner/repo#N`). This only happens when the PR targets the default branch.
- A keyword in a commit message closes the issue on merge but doesn't link the PR.
- A keyword link can only be removed by editing the PR description.

Source: [Linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue).
