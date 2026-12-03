---
name: retire-handoff
description: Prepare for session end. Hand off context to GitHub issue/PR/comment or markdown file, then give a prompt for the next session to pick back up. Use only when the user asks to end the session, e.g. "wrap up the session", "prepare for retirement", "handoff to next session".
---

Follow the Communication section in the global rules file (`CLAUDE.md` / `AGENTS.md` / `GEMINI.md`).

1. **Wrap up.** Let running jobs and subagents finish naturally; note any still running and any uncommitted work.
2. **Hand off** to an existing GitHub issue/PR comment, else a uniquely named markdown file. If the project allows, make the file temporary and untracked. Write for a reader with no context: goal, state, next steps, decisions, learnings — with links and SHAs. No secrets. Start it with: verify current state first; if this file is temporary, delete it once work has resumed. The handoff is the single source of truth.
3. **Reply** with what got done and a next-session prompt in a code block, one short clause plus the handoff link, e.g. `look at <link>` or `your task is <link>`. If you want to add anything more, the handoff is incomplete: move it into the handoff.
