---
name: address-pr-comments
description: Read PR review comments or a review-full findings JSON file, validate each against code with symbol tracing, then apply fixes for confirmed valid issues
---

## Scope

Requires one argument: a PR number (e.g. `42`) or the path to a findings JSON file from `review-full`.

### PR number

Run `gh repo view --json owner,name` to populate `{owner}` and `{repo}`, then run in parallel:
- `gh pr view {pr} --json number,headRefOid,baseRefName,headRepository,title`
- `gh pr diff {pr}`
- `gh api --paginate repos/{owner}/{repo}/pulls/{pr}/comments` — inline review comments
- `gh api --paginate repos/{owner}/{repo}/pulls/{pr}/reviews` — review-level comments
- `gh api --paginate repos/{owner}/{repo}/issues/{pr}/comments` — general PR comments

`--paginate` on all three: each returns 30 per page by default, so the newest comments are missing without it.

**Branch check**: run `git rev-parse HEAD` and compare against `headRefOid` from the PR metadata. If they differ, stop and tell the user which branch/commit is checked out vs. what the PR expects — do not proceed until the working tree matches the PR source branch.

### Findings file

Read the JSON array. Each entry has `commit`, `path`, `line`, `summary` and `evidence`. Treat each entry as one comment. Do not call GitHub in this mode.

**Branch check**: if `git rev-parse HEAD` differs from the entries' `commit`, stop and tell the user — the lines may no longer match.

**Before proceeding** (either mode), use your interactive question tool (`AskUserQuestion` / `ask_question`) to confirm the source (PR title and number, or file path) and the total comment count with the user.

---

## Pre-Validation Discussion

Before any code tracing, for each comment extract the claimed issue and your interpretation of it, then present a summary table:

```
| # | Author | File:Line | Claim (your read) |
|---|--------|-----------|-------------------|
| 1 | alice  | foo.ts:42 | null check missing before .value access |
...
```

Use your interactive question tool (`AskUserQuestion` / `ask_question`): "Does this interpretation look right? Flag any misreads before I start tracing."

Incorporate any corrections, then proceed.

When the caller says nobody is there to answer, skip both confirmation gates. Mark any claim you cannot interpret as Skipped instead of guessing.

---

## Validation

For each confirmed comment (inline, review, general, or file entry):

**Explain first**: state your understanding of the claim and what a concrete failure would look like before tracing.

1. Read the full referenced file.
2. Locate the relevant symbol by inspecting declarations in the file.
3. Trace before accepting or rejecting the claim: search the workspace for usages, callers, and implementations, and read each definition and call site in full.
4. Trace callers up the full caller chain to a user-visible entry point. Code only reachable from diagnostics, stats collection, or logging paths does not qualify — reject it.
5. Accept the claim only if you can confirm a concrete, reproducible failure: specific inputs → specific bad output, reachable from a relevant entry point with user-visible impact. Structural asymmetry alone does not satisfy this bar.
6. For SQL, CUDA, or external schemas: do not assert absence of an external artifact (schema column, table field, enum value) based on pattern matching. If it cannot be verified by reading actual definitions in the repo, reject it.
7. Reject the claim if it's already handled elsewhere, if the concern is stylistic only, or if you cannot state exact conditions that trigger it.

---

## Fixes

For each accepted claim, apply the minimal correct fix:

- Edit only the code directly implicated — no opportunistic cleanup.
- Do not add comments.
- After edits, re-trace (workspace search + full-file reads) to confirm the fix doesn't break call sites or type contracts.

---

## Output

```
## PR #{pr}: {title}        (or: ## Findings: {file path})

### Accepted & Fixed
- comment #{id} ({author}) file/path.ts:{line} — <what was wrong> → <what was changed>

### Rejected
- comment #{id} ({author}) — <one-line reason: already handled / not reproducible / stylistic>

### Skipped (no code reference)
- comment #{id} ({author}) — <brief note>
```

For a file, use the entry's index as `#{id}` and leave out the author.

No prose. No positive feedback. If no comments: `No review comments found.`

**Findings file**: also write the verdicts back into the same file. Keep every entry and every existing field, and add `verdict` (`accepted`, `rejected` or `skipped`) and `reason` (the one-line reason above).

---

## Cleanup (PR only)

Use your interactive question tool (`AskUserQuestion` / `ask_question`) to ask: "Ready to delete the addressed comments?"

If confirmed, delete each accepted (fixed) comment by its source type:
- Inline review comment: `gh api -X DELETE repos/{owner}/{repo}/pulls/comments/{id}`
- General PR comment: `gh api -X DELETE repos/{owner}/{repo}/issues/comments/{id}`

Do not delete rejected or skipped comments. Review-level comments cannot be deleted.
