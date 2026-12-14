---
name: post-pr-comments
description: Post unfixed review findings from a JSON file as inline comments on a GitHub PR
---

Takes a PR number and a findings JSON file. Post every entry not marked `accepted`.

1. **Prepare.** Fetch the PR's head SHA, diff and existing inline comments (paginate). Re-check each claim against the head, and move shifted lines by matching the code. Skip claims that are already fixed or already posted. Confirm the PR and count with the user.
2. **Post** each one via `gh api repos/{owner}/{repo}/pulls/{pr}/comments` with `-f commit_id=<head>`, `-f path`, `-F line` (integer), `-f side=RIGHT` and `-f body` (summary plus evidence).
3. **On a 422**, retry once with `-f subject_type=file` instead of `line` and `side`, and put `(line N)` in the body.
4. **Report** posted, skipped and failed items. After a timeout, check whether it posted before retrying.
