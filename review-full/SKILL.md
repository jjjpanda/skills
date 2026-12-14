---
name: review-full
description: Review a PR, staged changes or local diff for verified bugs and doc gaps. Saves findings as local JSON; doesn't edit code or post comments.
---

Scope, with an optional output path:

- **PR number:** `gh pr diff`. Stop if local HEAD isn't the PR head.
- **Staged:** `git diff --cached`. Read files with `git show :path`.
- **Default:** `git diff HEAD` plus untracked files from `git ls-files --others --exclude-standard`.

Follow the repo's `CLAUDE.md` or `AGENTS.md`. If they want lean code, don't ask for comments or add complexity.

1. **Find.** Check the diff's and PR description's claims against the code. Trace changed symbols through callers to user-visible entry points. Look for removed guards and wrong or missing docs. For documented commands, read the whole script and check that the doc mentions its permissions, environment variables, side effects and prerequisites.
2. **Prune.** Keep only findings with a concrete trigger and a user-visible bad outcome. Check claimed missing schema fields against real definitions. Drop style, missing-test and already-handled findings, and anything reachable only from logging or diagnostics.
3. **Save** a JSON array to the given path, or a new file in the OS temp folder. Each finding has `commit` (the reviewed SHA), `path` (repo-relative), `line` (integer), `summary` and `evidence`. Write `[]` only after a full review finds nothing. Report an unfinished review as an error.

Reply with `file:line — summary` per finding, or `No findings.`, plus the JSON path.
