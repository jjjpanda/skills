---
name: post-pr-comments
description: Post review findings from a review-full JSON file as inline comments on a GitHub PR
---

Takes a PR number and a findings JSON file. Post entries with no `verdict` or with `skipped`; leave out `accepted` and `rejected`.

## Prepare

For each entry:
- Find its code at the PR head and move `line` to match. Skip it if the code is gone or already fixed.
- Skip it if an existing inline comment on that path makes the same claim.

Confirm the PR and the comment count with the user before posting.

## Post

One `gh api repos/{owner}/{repo}/pulls/{pr}/comments` call per entry, with `commit_id={headRefOid}`, `path`, `line`, `side=RIGHT`, and the body `summary`, a blank line, then `evidence`.

If the line can't be anchored, post a file-level comment instead, with `(line {line})` in the body.

## Output

```
## PR #{pr}: posted {n} of {total}
### Posted
### Skipped
### Failed
```

Each entry goes in exactly one section as `path:line — summary or reason`.
