---
name: review-full
description: Deep code review with symbol call-path tracing and validated findings only. Saves findings to a local JSON file; doesn't edit code or post comments.
---

## Scope

Three modes only:
- `staged` → `git diff --cached`. Read changed files with `git show :path`, so you review what is staged, not the working tree.
- PR number (e.g. `42`) → `gh pr view 42 --json number,headRefOid,baseRefName,headRepository`, then `gh pr diff 42`. If `git rev-parse HEAD` differs from `headRefOid`, stop and tell the user: the files you read would not match the diff.
- no argument → `git diff HEAD`, plus untracked files from `git ls-files --others --exclude-standard`.

An optional output path may follow the scope.

**Before proceeding**, use your interactive question tool (`AskUserQuestion` / `ask_question`) to show the detected scope and confirm with the user. Skip this only when the caller says nobody is there to answer.

---

## Review

Report only implementation gaps and documentation gaps. Disregard anything about missing tests or test coverage — never report it.

First read the repo's guideline files, such as `CLAUDE.md` or `AGENTS.md`. If they ask for simple code or lean docs:
- Do not flag missing comments, docstrings, or prose they discourage.
- Do not suggest fixes that add complexity.
- Still report every real bug and every misleading doc.

Two passes. Run both.

### Pass 1 — Claims → code

Read the diff (and PR description if available) as a list of behavioral claims: new guards, new branches, new constants, renamed semantics, changed invariants. For each claim:

- Trace the execution path from an entry point to the new code.
- Also scan for removed guards, validations, or invariants — their absence is a finding if no replacement exists.

**Doc gap check** — run only when the diff includes documentation files (READMEs, guides, `.md`/`.rst`/`.txt` docs):

For each doc section that describes a script or command, read the full script (not just changed lines) and extract its complete behavioral surface:
- Permissions/elevation required (UAC, sudo, admin rights)
- Env vars the script reads or requires
- Side effects users must know about (indefinitely-running processes, broad process kills beyond stated scope, files written outside the working directory, network calls)
- Implicit prerequisites (tools, config files, env vars) — especially ones the old doc mentioned that the new doc dropped

Flag any of these that the doc section omits or understates. A missing claim in the doc is a finding just like a false claim.

### Pass 2 — Code → failures

Skip Pass 2 for non-code files (`.md`, `.txt`, `.json`, `.yaml`, config files, etc.).

For each changed file (smallest → largest):

1. Read the full file.
2. Enumerate all symbols in the file by inspecting its declarations.
3. For each changed symbol, trace fully before forming any claim: search the workspace for usages, callers, and implementations, and read each definition and call site in full.
4. For every candidate issue that survives tracing:
   - Read every file involved in the call path.
   - Trace callers up the full caller chain to a user-visible entry point. Code only reachable from diagnostics, stats collection, or logging paths does not qualify — discard it.
   - Confirm a concrete, reproducible failure: specific inputs → specific bad output, reachable from a relevant entry point with user-visible impact. Structural asymmetry alone does not satisfy this bar.
   - Verify the issue isn't already handled elsewhere via workspace text search.
   - For SQL, CUDA, or external schemas: do not assert absence of an external artifact (schema column, table field, enum value) based on pattern matching. If it cannot be verified by reading actual definitions in the repo, discard it.
   - If you cannot state exact conditions that trigger it, discard it.
5. Only report findings that survive full validated tracing.

---

## Output

Write a JSON array to the output path, or to a new uniquely named file in the OS temp folder. Never write it inside the repo. One object per confirmed finding:

```json
[
  {
    "commit": "<reviewed HEAD SHA>",
    "path": "src/foo.ts",
    "line": 42,
    "summary": "null check missing before .value access",
    "evidence": "Cross-file evidence, 2-3 sentences max. Empty if single-file."
  }
]
```

- `path` is repo-relative. `line` is an integer on the new side of the diff when the line still exists; for a removed guard, use the nearest surviving line.
- Write `[]` only after both passes finished and found nothing. If the review could not finish, write nothing and report the error — an empty file must always mean a clean review.

Then reply with a flat list, confirmed findings only, plus the JSON path:

```
## Review: <scope description>

- file/path.ts:42 — description
- file/path.ts:88 — description

Findings: <path to JSON>
```

No severity tiers. No prose. No positive feedback. If nothing found: `No findings.` plus the path.

To post the findings on a PR, use the `post-pr-comments` skill. To fix them, use `address-pr-comments` with the JSON path.
