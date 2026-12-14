---
name: address-pr-comments
description: Read PR review comments or a review-full findings JSON file, validate each against code with symbol tracing, then apply fixes for confirmed valid issues
---

## Scope

One argument: a PR number or a findings JSON file from `review-full`.

**PR**: fetch the PR, its diff, and all three comment kinds with `--paginate` (inline `pulls/{pr}/comments`, review-level `pulls/{pr}/reviews`, general `issues/{pr}/comments`). Stop if `git rev-parse HEAD` differs from `headRefOid`.

**File**: each entry (`commit`, `path`, `line`, `summary`, `evidence`) is one comment. Don't call GitHub. Stop if HEAD differs from the entries' `commit`.

Then show a table of each comment's claim as you read it (`# | Author | File:Line | Claim`) and ask the user to correct misreads before tracing. If the caller says nobody is there to answer, skip this.

Mark a comment Skipped if it has no code reference or you can't interpret it.

## Validate

Trace each claim through its callers before judging it. Accept it only if it reaches a user-visible entry point (not only diagnostics, stats or logging) and you can state the inputs that trigger it. Reject it if it is handled elsewhere, purely stylistic, or rests on guessing an external schema you can't read in the repo.

## Fix

Apply the minimal fix for each accepted claim. No opportunistic cleanup, no new comments. Re-check call sites after editing.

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

**PR**: ask whether to delete the accepted comments. If yes, delete inline ones via `pulls/comments/{id}` and general ones via `issues/comments/{id}`. Review-level comments can't be deleted.
