---
name: address-pr-comments
description: Read PR review comments or a findings JSON file, validate each, then apply fixes for confirmed valid issues
---

## Scope

One argument: a PR number or a findings JSON file.

**PR**: fetch the PR, its diff, and all three comment kinds with `--paginate` (inline `pulls/{pr}/comments`, review-level `pulls/{pr}/reviews`, general `issues/{pr}/comments`). Stop if `git rev-parse HEAD` differs from `headRefOid`.

**File**: each entry (`commit`, `path`, `line`, `summary`, `evidence`) is one comment. Don't call GitHub. Stop if HEAD differs from the entries' `commit`.

Mark a comment Skipped if you can't find what it refers to or can't interpret it.

## Validate

If a comment asks for a design or behavior change, ask the user before making it. If nobody is there to answer, mark it Skipped with the question as the reason.

Accept a defect claim only if all of these hold:
- it reaches a user-visible entry point, not only diagnostics, stats or logging,
- you can state the inputs that trigger it and the bad output,
- it isn't handled elsewhere,
- it doesn't rest on an external schema, table or enum you can't read in the repo.

Otherwise reject it. Also reject structural asymmetry alone and purely stylistic claims.

## Fix

Apply the minimal fix for each accepted claim. No opportunistic cleanup, no new comments.

## Output

```
## PR #{pr}: {title}        (or: ## Findings: {file})
### Accepted & Fixed
- #{id} ({author}) path:line — what was wrong → what changed
### Rejected
- #{id} ({author}) — reason
### Skipped
- #{id} ({author}) — reason
```

For a file, `#{id}` is the entry index and there is no author. If there are no comments: `No review comments found.`

**File**: also write `verdict` (`accepted` / `rejected` / `skipped`) and `reason` into each entry, keeping every existing field.

**PR**: ask whether to delete the accepted comments. If yes, delete inline ones via `pulls/comments/{id}` and general ones via `issues/comments/{id}`.
