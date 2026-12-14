---
name: address-pr-comments
description: Validate PR review comments or a findings JSON file against the code, then fix the valid ones. Use for "address PR comments" or "fix review findings".
---

Takes a PR number or a findings JSON file.

1. **Gather.** For a PR, follow [GitHub collection](references/github.md) and confirm the title, number and comment count with the user. For a file, use only its entries and leave GitHub alone. Stop if HEAD differs from the entries' `commit`. Ask about unclear claims, or mark them skipped when running without prompts.
2. **Validate.** Trace each claim through definitions and callers to a user-visible entry point. Accept only a concrete trigger with a bad outcome. Check claimed missing schema fields against real definitions, not naming patterns.
3. **Fix** accepted items with the smallest change, then re-check the callers the fix touches.
4. **Report** one line per item. For a file, write back in place: keep every entry and field, and add `reason` and `verdict` (`accepted`, `rejected` or `skipped`).
5. **Clean up** (PR only). Ask before deleting fixed comments.
