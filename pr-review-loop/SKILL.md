---
name: pr-review-loop
description: Drive a PR to a clean review — isolated review and fix agents alternate each round, committing and pushing, until no findings remain. Use when asked to keep reviewing and fixing a PR until it passes.
---

## Scope

Requires a PR number argument.

- `gh repo view --json owner,name`
- `gh pr view {pr} --json number,headRefOid,baseRefName,headRepository,title`

Step 0 runs the HEAD-vs-`headRefOid` check every round, round 1 included, so there is no separate setup branch check.

**Before proceeding**, one call to your interactive question tool (`AskUserQuestion` / `ask_question`) covering all of:
- PR number + title, for confirmation
- Iteration cap (default 3)
- Authorization to auto-commit and auto-push every round for the rest of the loop

A yes covers every remaining round. It does not remove harness permission prompts — `git add/commit/push` are not allowlisted by default, so each round still prompts for the commit and the push. Allowlist those yourself for a hands-off run.

Findings travel between agents as JSON files (the `review-full` format), never as PR comments. The loop posts nothing to the PR.

---

## Decision ledger

This session (the orchestrator) keeps an in-memory ledger across rounds. Per finding: file path, the claim in one normalized phrase, the verdict (accepted / rejected / skipped) and its reason. Per round: round #, the findings file path, and the commit hash if one was made.

Key every finding on file path + claim, never on file:line. Each round's commit shifts line numbers, so a line-keyed ledger stops matching its own earlier entries after the first fix lands.

Never pass the ledger to either agent, and never pass the review agent's trace to the fix agent. Each round both agents start cold: the review agent sees only the current diff, the fix agent sees only the findings file.

The fix agent does read the findings the review agent wrote, so that much reasoning crosses over by design. What the separation actually buys is isolation between rounds — no agent inherits an earlier round's conclusions, so every round re-derives its position from the code. Only the orchestrator sees the full history.

---

## Loop

Repeat until a stop condition hits:

0. **Refresh head** — re-run `gh pr view {pr} --json headRefOid,headRefName`, `git rev-parse HEAD`, `git symbolic-ref -q HEAD`, and `git status --porcelain`. The two SHAs must match, `symbolic-ref` must resolve to the PR's branch, and the tree must be clean. Stop and report if any check fails.

   A SHA mismatch means the last push never landed, or someone else pushed to the branch. A detached HEAD passes the SHA check and then fails at step 7 with no upstream — after a full round of agent work has already run. Uncommitted changes would be reviewed but never pushed. Either way, stop — never review one tree and push another. Pass the refreshed value to the review agent.

1. **Review agent** — spawn a fresh isolated subagent with no memory of prior rounds:
   Use the harness's subagent tool, run in the foreground with the default model. Instruct it to follow the `review-full` skill with the PR number.
   Give it only: PR number, repo, current `headRefOid`, current diff, and a new output path in the OS temp folder (one per round, so rounds never overwrite each other). Instruct it to skip every interactive confirmation gate (`AskUserQuestion` / `ask_question`) in that skill — nobody is there to answer them.

   Stop and report if the agent fails, the PR head moved during the review, or the output file is missing or not a valid JSON array. `review-full` writes `[]` only after a finished review, so a missing file never counts as clean.

2. **Stop check** — if the file holds `[]`, exit the loop. Success.

3. **Repeat-verdict filter** — the orchestrator (never an agent) checks each new finding against the ledger, matching on file path + claim, not file:line. Earlier rounds' commits have moved the lines; a line match would miss the repeat and let it through. If a finding repeats one already marked Rejected or Skipped, carry the old verdict and reason over in the ledger and leave it out of the fix agent's file.

   Skipped counts the same as Rejected here. Neither verdict produces a fix, so neither changes the diff, so the next round's review agent raises the identical finding again. Filtering only on Rejected leaves Skipped findings cycling to the round cap with no commit and no progress.

   Write the remaining findings to a new file. If every finding this round was dropped this way, exit the loop and report `Re-raised only findings already rejected or skipped` — not `No findings.`, which would claim a clean review the code hasn't earned.

4. **Flip-flop check** — compare what's left against the ledger. If any finding contradicts a fix already applied in an earlier round (same file/area, opposite direction), halt before touching it. Use your interactive question tool (`AskUserQuestion` / `ask_question`) to show the user both the earlier accepted fix and the new contradicting finding, and get a ruling. Apply the ruling by editing or removing that entry in the filtered file before the fix agent runs, so the fix agent only ever sees an already-resolved finding.

5. **Fix agent** — spawn a second fresh isolated subagent, walled off from the review agent's trace:
   Use the harness's subagent tool, run in the foreground with the default model. Instruct it to follow the `address-pr-comments` skill with the filtered file's path.
   Give it only that path. Instruct it to skip every interactive confirmation gate (`AskUserQuestion` / `ask_question`) in that skill, and to not touch GitHub.

   In file mode that skill writes `verdict` and `reason` back into the file; that is where the ledger's verdicts come from. Stop and report if any entry lacks a verdict or reason.

6. **Record** — append this round's verdicts and reasons to the ledger.

7. **Commit and push** — if the fix agent made no changes this round (everything rejected or skipped), skip this step. Otherwise, check that the diff touches only what the accepted fixes describe; stop and report if it doesn't. Then: one commit, single-line message, then push. Already authorized in the setup gate — don't ask again.

   If the push is rejected (non-fast-forward, branch protection), stop the loop and report it. Never retry, never force. The commit stays local, so the next round would review a tree the PR head doesn't have.
8. **Round cap** — if the round count reaches the cap and the review hasn't cleared, stop. Report the ledger instead of starting another round.

9. Otherwise, go to step 0.

---

## Output

```
## PR #{pr} loop: {N} round(s)

- Round 1: {count} findings → {accepted}/{rejected}/{skipped} → commit {sha | no commit}
- Round 2: ...

Result: {one of}
  No findings.
  Re-raised only findings already rejected or skipped — {count} still open.
  Capped at {N} rounds.
  Halted — engineering conflict at file:line.
  Stopped — push rejected at round {N}.
  Stopped — local HEAD does not match PR head.
  Stopped — HEAD is detached, no branch to push.
  Stopped — checked-out branch is not the PR's branch.
  Stopped — working tree is not clean.
  Stopped — diff goes beyond the accepted fixes at round {N}.
  Stopped — review or fix agent failed at round {N}.
```

No prose beyond this. If halted on a conflict, show the two contradicting findings side by side.

On any stop other than `No findings.`, save the open findings (every entry with no verdict or `skipped`, at its latest location) as one JSON array in the OS temp folder, each keeping the `commit` of the round that last reported it, and give its path. If a push failed, also list the fixes that never reached the PR. If the cap hit right after a push, say the new head was not reviewed. The user can post the saved file with `post-pr-comments`.
