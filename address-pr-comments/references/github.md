# Working from a PR number

Get the owner and repo from `gh repo view`, and the title and head SHA from `gh pr view`. If `git rev-parse HEAD` differs, stop before editing.

Read `gh pr diff`. Fetch all pages with `gh api --paginate repos/{owner}/{repo}/<path>`:

| Source | List | Delete |
| --- | --- | --- |
| Inline | `pulls/{pr}/comments` | `pulls/comments/{id}` |
| Review body | `pulls/{pr}/reviews` | never |
| General | `issues/{pr}/comments` | `issues/comments/{id}` |

Skip comments with no actionable claim. Delete only approved, fully fixed comments, with `gh api -X DELETE`.
