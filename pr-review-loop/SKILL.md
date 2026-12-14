---
name: pr-review-loop
description: Drive a PR to a clean review — isolated review and fix agents alternate each round, committing and pushing, until no findings remain. Use when asked to keep reviewing and fixing a PR until it passes.
---

Takes a PR number. In one question, confirm the PR, the round cap (default 3), and permission to commit and push every round without asking again.

Findings pass between agents as `review-full` JSON files. Post nothing to the PR.

## Ledger

Keep a ledger in this session only. For each finding, store the path, the claim in one phrase, the verdict and the reason. For each round, store the findings file and the commit. Match findings on path + claim, never on line, since each commit shifts lines.

Agents get only the findings file, never the ledger or another agent's trace. Each agent starts cold every round.

## Each round

1. **Check**: the PR's `headRefOid` equals local HEAD, HEAD is on the PR's branch (not detached), and the tree is clean. Otherwise stop.
2. **Review**: run a fresh foreground subagent on `review-full` with the PR number and a new temp output path. Tell it nobody is there to answer. Stop if it fails, the head moved, or the output isn't a JSON array.
3. If the array is empty, stop: success.
4. **Filter**: drop findings the ledger already marks rejected or skipped, keeping their old verdict. If nothing is left, stop with `Re-raised only findings already rejected or skipped`.
5. **Conflicts**: if a finding reverses an earlier accepted fix, ask the user to rule. Edit the entry to match before the fix agent sees it.
6. **Fix**: write the rest to a new file. Run a fresh foreground subagent on `address-pr-comments` with that path. Tell it nobody is there to answer and not to touch GitHub. Stop if any entry lacks a verdict or reason. Record the verdicts.
7. **Commit**: if files changed, check that the diff matches only the accepted fixes, otherwise stop. Make one commit with a one-line message and push. If the push is rejected, stop. Never force.
8. Stop at the round cap.

## Output

```
## PR #{pr} loop: {N} round(s)
- Round 1: {count} findings → {accepted}/{rejected}/{skipped} → commit {sha | none}
Result: <why it stopped, naming the round or file:line>
```

For a conflict, show the two findings side by side.

On any stop other than success, save the open findings to one temp JSON file and give its path. Open means no verdict or `skipped`, at the latest location and commit. Also list fixes that never reached the PR. If the cap hit right after a push, say the new head was not reviewed. The user can post the file with `post-pr-comments`.
