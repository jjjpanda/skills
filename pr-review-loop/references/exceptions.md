# Repeats and reversals

- **Repeat:** same path and failure as an earlier rejected or skipped finding, even on a shifted line. Carry over the old verdict and reason, and leave it out of the fixer's file.
- **Reversal:** a claim that undoes an earlier accepted fix. Show the user both and wait for a ruling.

An empty list after filtering is not a clean review.

## Stopping without a clean review

Save the open findings, leaving out any marked `rejected`, as a JSON array outside the repo, at their latest locations, with `commit` set to the last reviewed head. If a push failed, list the fixes that never reached the PR. If the cap hit after a push, say the new head wasn't reviewed.
