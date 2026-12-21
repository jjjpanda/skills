---
name: pr-review-loop
description: Drive a PR to a clean review — isolated review and fix agents alternate each round, committing and pushing, until no findings remain. Use when asked to keep reviewing and fixing a PR until it passes.
---

Takes a PR number. In one question, confirm the PR, and the round cap (default 3).

Findings pass between agents as `review-full` JSON files. Post nothing to the PR.

## Ledger

The ledger is the rounds' findings JSON files, with the `verdict` and `reason` that `address-findings` writes into each entry. For each round, also note the commit. Match findings on path + claim, never on line, since each commit shifts lines.

Log every rejection to `review-rejects.jsonl` in the git common dir: `{"date", "pr", "path", "kind", "summary", "reason", "by": "user | agent"}`. At the start, load the `user` entries that still apply into the ledger.

Never pass the ledger or another agent's trace to an agent.

## Each round

1. **Check**: the PR's `headRefOid` equals local HEAD, HEAD is on the PR's branch (not detached), and the tree is clean. Otherwise stop.
2. **Review**: run a fresh foreground subagent on `review-full` with the PR number and a new temp output path. Tell it nobody is there to answer. Stop if it fails or the head moved.
3. If it replies `No findings.` and wrote no file, stop: success. Otherwise stop as failed unless the file is a non-empty JSON array.
4. **Filter**: drop findings the ledger already marks rejected or skipped, keeping their old verdict. If nothing is left, stop with `Re-raised only findings already rejected or skipped`.
5. **Conflicts**: ask the user about reversals of accepted fixes. Edit or drop findings accordingly, logging dismissals as `rejected` with reasons in the ledger. Stop if none remain.
6. **Fix**: write the rest to a new file. Run a fresh foreground subagent on `address-findings` with that path. Tell it nobody is there to answer and not to touch GitHub. Stop if any entry lacks a verdict or reason.
7. **Commit**: if files changed, check that the diff matches only the accepted fixes, otherwise stop. Make one commit with a one-line message and push. If the push is rejected, stop. Never force. If no files changed, stop.
8. Stop at the round cap.

## Output

```
## PR #{pr} loop: {N} round(s)
- Round 1: {count} findings ({n} per kind) → {accepted}/{rejected}/{skipped} → commit {sha | none}
Result: <why it stopped, naming the round or file:line>
```

List the rejections, and any findings dropped because of the log.

For a conflict, show the two findings side by side.

On any stop, save the open findings, if any, to one temp JSON file and give its path. Open means no verdict or `skipped`, at the latest location and commit. Also list fixes that never reached the PR. If the cap hit right after a push, say the new head was not reviewed.

Then ask the user about the skipped findings, and log any they reject.
