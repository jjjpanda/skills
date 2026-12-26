---
name: pr-review-loop
description: Drive a PR, local branch or uncommitted edits to a clean review — isolated review and fix agents alternate each round until no findings remain. Commits for a PR or branch; pushes only for a PR. Use when asked to keep reviewing and fixing until it passes.
---

Scopes: a PR number; `working-tree` for uncommitted edits; or `<base>..HEAD` for a local branch, which needs no PR. In one question, confirm the scope and the round cap (default 3). For `working-tree`, suggest staging current edits first, so unstaged changes are only the loop's fixes. For a range, resolve `<base>` to a SHA once, and stop if the range doesn't end at HEAD.

A caller may instead set the scope, the round cap and a command to run after each review. Then ask the user nothing.

Findings pass between agents as `review-full` JSON files. Post nothing to the PR.

## Ledger

The ledger is the rounds' findings JSON files, with the `verdict` and `reason` that `address-findings` writes into each entry. For each round, also note the commit. Match findings on path + claim, never on line, since each commit shifts lines.

Log every rejection to `review-rejects.jsonl` in the git common dir: `{"date", "pr": "number | null", "path", "kind", "summary", "reason", "by": "user | agent"}`. At the start, load the `user` entries that still apply into the ledger.

Never pass the ledger or another agent's trace to an agent.

## Each round

1. **Check**: for a PR, `headRefOid` equals local HEAD, HEAD is on the PR's branch (not detached), and the tree is clean. For a range, HEAD is on a branch and the tree is clean. For `working-tree`, there are edits. Otherwise stop.
2. **Review**: run a fresh foreground subagent on `review-full` with the scope (for a range, `<base SHA>..<HEAD SHA>`) and a new temp output path. Tell it nobody is there to answer. Stop if it fails or the head moved.
3. The review is clean if it replies `No findings.` and wrote no file. Otherwise stop as failed unless the file is a non-empty JSON array. Run the caller's command, if set, with the file path, or with no argument when clean. If it fails, first retry as the caller said, if they did; stop if it still fails. If clean, stop: success.
4. **Filter**: drop findings the ledger already marks rejected or skipped, keeping their old verdict and reason. If nothing is left, stop with `Re-raised only findings already rejected or skipped`. With a caller at the round cap, stop here, before any fix, and hand the rest back as open. HEAD stays at the reviewed commit.
5. **Conflicts**: ask the user about reversals of accepted fixes. Edit or drop findings accordingly, logging dismissals as `rejected` with reasons in the ledger. With a caller, set them aside as open instead. Stop if none remain.
6. **Fix**: write the rest to a new temp file. Run a fresh foreground subagent on `address-findings` with that path. Tell it nobody is there to answer and not to touch GitHub. Stop if any entry lacks a verdict or reason.
7. Stop if no fixes were applied. **Commit** (PR or range): check that the diff matches only the accepted fixes, otherwise stop. Make one commit with a one-line message. For a PR, push it, and stop if rejected. Never force.
8. Stop at the round cap.

## Output

```
## {PR #{pr} | working-tree | range} loop: {N} round(s)
- Round 1: {count} findings ({n} per kind) → {accepted}/{rejected}/{skipped} → commit {sha | none}
Result: <why it stopped, naming the round or file:line>
```

List the rejections, and any findings dropped because of the log.

For a conflict, show the two findings side by side.

On any stop, save the open findings, if any, to one temp JSON file and give its path. Open means no verdict or `skipped`, at the latest location and commit (PR or range). With a caller, also save the last review's rejected findings to a separate file, each with `"verdict": "rejected"` and its `reason`, and give that path. Also list fixes that never reached the PR or branch. If the cap hit right after a fix, say the result was not reviewed.

Then ask the user about the skipped findings, and log any they reject. With a caller, instead hand open conflicts and skipped findings back to it.
