---
name: review-full
description: Deep code review with symbol call-path tracing and validated findings only. Saves findings to a local JSON file; doesn't edit code or post comments.
---

## Scope

- `staged` → `git diff --cached`. Read files with `git show :path`, not the working tree.
- PR number → `gh pr view {pr} --json headRefOid` and `gh pr diff {pr}`. Stop if `git rev-parse HEAD` differs from `headRefOid`.
- no argument → `git diff HEAD` plus untracked files.

An optional output path may follow the scope. Confirm the scope with the user unless the caller says nobody is there to answer.

## Review

Report only implementation gaps and documentation gaps. Never report missing tests or coverage.

Follow the repo's guideline files (`CLAUDE.md`, `AGENTS.md`). If they ask for lean code or docs, don't flag missing comments or suggest fixes that add complexity.

**Claims → code**: treat the diff and PR description as behavioral claims and check each against the code. A removed guard or invariant with no replacement is a finding.

**Doc gaps**: when a changed doc describes a script, read the whole script. Flag what the doc omits or understates: required elevation, env vars, side effects (lingering processes, broad kills, files written elsewhere, network calls), and prerequisites the old doc listed but the new one dropped.

**Code → failures**: for each changed symbol, trace its callers before forming a claim. Report a finding only if:
- it reaches a user-visible entry point (not only diagnostics, stats or logging),
- you can state the inputs that trigger it and the bad output,
- it isn't handled elsewhere,
- it doesn't rest on guessing an external schema, table or enum you can't read in the repo.

Structural asymmetry alone is not a finding.

## Output

Write a JSON array to the output path, or a new file in the OS temp folder. Never inside the repo.

```json
[{ "commit": "<reviewed HEAD SHA>", "path": "src/foo.ts", "line": 42,
   "summary": "null check missing before .value access",
   "evidence": "Cross-file evidence, 2-3 sentences. Empty if single-file." }]
```

`line` is on the new side of the diff; for a removed guard, use the nearest surviving line. Write `[]` only after a finished review that found nothing. If the review fails, write nothing.

Reply with only:

```
## Review: <scope>
- path:line — summary
Findings: <JSON path>
```

Or `No findings.` plus the path. To post findings, use `post-pr-comments`. To fix them, use `address-pr-comments`.
