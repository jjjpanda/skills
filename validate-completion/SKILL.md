---
name: validate-completion
description: Verify that claimed task completion actually achieves the underlying goal
---

Check that the work does what the user asked. Run the tests, build or checks; don't just read the code.

Look for stubs, swallowed errors, mocks in real code, tests that skip the change, missing config or migrations, hardcoded secrets, bypassed validation, and wrong DB or API contracts.

Report APPROVED or REJECTED, then each real issue with `file:line` and a next step. Report only issues you verified; never invent one to fill the report.
