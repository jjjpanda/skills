---
name: pr-review-loop
description: Review and fix a PR in rounds with isolated agents, committing and pushing each round, until the review is clean. Use for "keep reviewing and fixing this PR".
---

Confirm the PR, the round cap (default 3) and permission to commit and push each round.

Keep a private ledger of findings, verdicts, reasons and commits. Match findings by path and claim, since lines shift. Each round, use a new JSON path in the OS temp folder.

Spawn the reviewer and fixer fresh each round. Give the reviewer only the PR metadata, diff and output path. Give the fixer only the findings path.

1. **Check.** Stop if HEAD is detached, differs from the PR head, isn't the PR branch, or has uncommitted changes.
2. **Review.** The reviewer runs [review-full](../review-full/SKILL.md) on the PR. Stop on failure, a moved PR head, or missing or invalid output. Only `[]` from a finished review counts as clean.
3. **Filter** repeats and reversals per [exceptions](references/exceptions.md). Stop if nothing is left.
4. **Fix.** The fixer runs [address-pr-comments](../address-pr-comments/SKILL.md) on the file without prompts. Stop unless every finding has a verdict and reason, and something changed.
5. **Push.** Check the diff matches the accepted fixes. Commit and push once; never force. Stop on failure or at the cap; otherwise go to step 1.

Report each round's counts and commit, and why the loop stopped. On any unclean stop, [save the open findings](references/exceptions.md#stopping-without-a-clean-review) and give their path.
