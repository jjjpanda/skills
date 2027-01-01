---
name: review-full
description: Deep code review with symbol call-path tracing and validated findings only. Saves findings to a local JSON file; doesn't edit code or post comments.
---

## Scope

- `staged` → `snapshot` = `git write-tree`.
- PR number → `gh pr view {pr} --json headRefOid` and `gh pr diff {pr}`. Stop if `git rev-parse HEAD` differs from `headRefOid`. Rerun `gh pr view` just before writing JSON or replying `No findings.`, and abort if `headRefOid` changed.
- No argument (`working-tree`) → `snapshot` = `git write-tree` after `git add -A`. For snapshot creation and reads, use a temporary index copy (`GIT_INDEX_FILE`) and temporary `GIT_OBJECT_DIRECTORY` with the repo's objects in `GIT_ALTERNATE_OBJECT_DIRECTORIES`. Clean up both on exit.
- `<base>..<commit>` → review `git diff <base> <commit>` and read `git show <commit>:<path>`. No snapshot is needed, and the scope counts as confirmed. Also skim `git log -p --remerge-diff <base>..<commit>` for things added and later removed, since those still get pushed. If `<base>` is the empty tree, use `<commit>` alone there.
- `file <path>` → review one document, such as a spec, as it is on disk. Check it against the repo it describes. The scope counts as confirmed.

For `staged` and `working-tree`, review `git diff <base> <snapshot>` and read `git show <snapshot>:<path>`. Use HEAD as base. If unborn, use the empty tree (`git mktree` with empty stdin) and set `commit` to `null`. Recompute `snapshot` just before writing JSON or replying `No findings.`, and abort if it or HEAD changed.

An optional output path may follow the scope. Confirm any other scope with the user, unless the caller says nobody is there to answer.

## Review

Report only implementation gaps and documentation gaps. Never report missing tests or coverage, unless the caller says the project has no tests. Then report it if the change is complex enough to need some.

Follow the repo's guideline files (`CLAUDE.md`, `AGENTS.md`). If they ask for lean code or docs, don't flag missing comments or suggest fixes that add complexity.

A doc that omits or understates what its script does (elevation, env vars, side effects, prerequisites) is a finding.

Report code that repeats something the repo, the standard library or a dependency already has.

Report backup copies, and code kept only for old behavior, unless the goal asks for them.

Look closely at changes to hooks, CI, agent rules, dependencies and tests. Report a test that can't fail.

Don't report a code issue unless:
- it reaches a user-visible entry point, not only diagnostics, stats or logging (repeated code, backup copies, code kept only for old behavior and tests that can't fail are exempt),
- you can state the inputs that trigger it and the bad output, or name what it repeats, what old thing it keeps or why it can't fail,
- it isn't handled elsewhere,
- it doesn't rest on guessing an external schema, table or enum you can't read in the repo.

Structural asymmetry alone is not a finding.

Don't run the repo's tests or reuse its existing checks to judge correctness. Use static analysis, or a new check you write outside the repo.

## Output

If there are findings, write a JSON array to the output path, or a new file in the OS temp folder. Never inside the repo.

```json
[{ "commit": "<reviewed commit SHA>", "path": "src/foo.ts", "line": 42,
   "kind": "bug | security | design | docs",
   "summary": "null check missing before .value access",
   "evidence": "Cross-file evidence, 2-3 sentences. Empty if single-file." }]
```

For `staged` and `working-tree`, add `scope` and `snapshot`. For `<base>..<commit>` and `file`, add only `scope`. Use the nearest surviving `line`, or `null` for an empty or deleted file.
If a finished review found nothing, or the review fails, write no file.

Reply with only:

```
## Review: <scope>
- path:line — [kind] summary
Findings: <JSON path>
```

If a finished review found nothing, reply with only `No findings.` If the review failed, reply with `Review failed:` and the reason.
