---
name: post-pr-comments
description: Post review findings from a review-full JSON file as inline comments on a GitHub PR
---

Takes a PR number and a findings JSON file. Post only entries with no `verdict`. Entries with any verdict, `skipped` included, stay off the PR.

## Prepare

For each entry:
- Re-anchor `line` at PR head. Skip obsolete findings. Keep null `line` only for empty or deleted files.
- Skip it if an existing comment on that path makes the same claim.

Confirm the PR and the comment count with the user before posting.

## Post

Post each entry as an inline comment with `commit_id={headRefOid}`, `path`, `line`, `side=RIGHT`, and the body `summary`, a blank line, then `evidence`.

For null or unanchorable lines, post file-level instead. Include `(line {line})` only when known.

## Output

```
## PR #{pr}: posted {n} of {total}
### Posted
### Skipped
### Failed
```

Each entry goes in exactly one section as `path:line — summary or reason`.

If Skipped and Failed are both empty, ask whether to delete the findings file.
