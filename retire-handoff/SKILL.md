---
name: retire-handoff
description: Hand off the session to a local markdown file and give a prompt to resume. Use only when the user asks to end, e.g. "wrap up the session" or "handoff to next session".
---

1. **Wrap up.** Let running work finish. Note anything still running or uncommitted.
2. **Hand off.** Write a uniquely named, untracked markdown file in the project folder. Cover the goal, current state, decisions, next steps, and links or SHAs, for a reader with no context. Open it with: verify the current state first, never stage or commit this file, and delete it once work resumes. No secrets.
3. **Reply** with what got done and a one-line prompt for the next session that gives the file's full path. Anything more belongs in the file.

Never commit, push or post to GitHub to hand off.
