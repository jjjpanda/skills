---
name: post-pr-comments
description: Post review findings from a review-full JSON file as inline comments on a GitHub PR
---

## Scope

Requires a PR number and the path to a findings JSON file. Post every entry with no `verdict` or with `skipped`. Leave out `accepted` (already fixed) and `rejected` (judged invalid).

Run `gh repo view --json owner,name` to populate `{owner}` and `{repo}`, then in parallel:
- `gh pr view {pr} --json number,headRefOid,title`
- `gh pr diff {pr}`
- `gh api --paginate repos/{owner}/{repo}/pulls/{pr}/comments` — existing inline comments

## Prepare

The file may have been written against an older commit than the PR head. For each entry:

1. If its `commit` differs from `headRefOid`, re-read the file at the head and find the same code. Move `line` to where it now sits. If the code is gone or the issue is already fixed, skip the entry.
2. If an existing inline comment on the same path already makes the same claim, skip the entry.

**Before posting**, use your interactive question tool (`AskUserQuestion` / `ask_question`) to confirm the PR title, number, and how many comments will be posted.

## Post

One call per finding:

```bash
gh api repos/{owner}/{repo}/pulls/{pr}/comments \
  -f body="<summary>

<evidence — omit if empty>" \
  -f commit_id="{headRefOid}" \
  -f path="{path}" \
  -F line={line} \
  -f side="RIGHT"
```

**Fallback** — `side=RIGHT` only anchors to lines present in the new file, so a finding on a removed guard or on context outside a hunk returns 422. On 422, retry once as a file-level comment: drop `line` and `side`, add `subject_type`, and carry the line number in the body since the anchor no longer holds it.

```bash
gh api repos/{owner}/{repo}/pulls/{pr}/comments \
  -f body="<summary> (line {line})

<evidence — omit if empty>" \
  -f commit_id="{headRefOid}" \
  -f path="{path}" \
  -f subject_type="file"
```

If a call times out, list the PR's comments to check whether it posted before retrying.

## Output

```
## PR #{pr}: posted {n} of {total}

### Posted
- path:line — summary

### Skipped
- path:line — <already fixed / already posted / code gone>

### Failed
- path:line — <error>
```

Never drop a finding silently: every entry lands in exactly one section.
