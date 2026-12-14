---
name: post-pr-comments
description: Post review findings from a review-full JSON file as inline comments on a GitHub PR
---

Takes a PR number and a findings JSON file. Post entries with no `verdict` or with `skipped`; leave out `accepted` and `rejected`.

## Prepare

For each entry:
- If its `commit` differs from the PR's `headRefOid`, find the same code at the head and move `line`. Skip it if the code is gone or already fixed.
- Skip it if an existing inline comment on that path makes the same claim.

Confirm the PR and the comment count with the user before posting.

## Post

One `gh api repos/{owner}/{repo}/pulls/{pr}/comments` call per entry, with `commit_id={headRefOid}`, `path`, `line`, `side=RIGHT`, and the body `summary`, a blank line, then `evidence`.

A 422 means the line isn't in the new file. Retry once with `subject_type=file` instead of `line` and `side`, and put `(line {line})` in the body. If a call times out, check the PR's comments before retrying.

## Output

```
## PR #{pr}: posted {n} of {total}
### Posted
### Skipped
### Failed
```

Each entry goes in exactly one section as `path:line — summary or reason`.
