---
name: team-worker
description: Take tasks from a goal that another agent leads, through agent-guard. Use only when the user asks you to join a team, work for one or take its tasks, or runs /team-worker.
---

1. **Find the guard.** Run `git config --global --get hook.agent-guard-msg.command`. `guard.py` is in the `agent-guard` folder it names. If it prints nothing, tell the user this needs [agent-guard](https://github.com/jjjpanda/agent-guard), and stop.
2. **Take a task.** `<app>` is `claude`, `codex`, `antigravity` or `opencode`, whichever you run in:

   `python -I -S "<agent-guard folder>/guard.py" team take --as <app> --repo "<repo>"`

3. **Do what it prints.** Each command prints the next one. If they clash, these rules win:

   - Nothing to do yet → keep waiting for your first job.
   - Job done → tell the user the result, then leave.
   - Job done, and the user asked for more, such as `/team-worker keep going` → run `team take` again instead of leaving.
   - Under 50% context left → finish the job you hold, then leave, even if the user asked for more.
   - Time is up, the goal has ended, or the user says stop → leave.

**To leave:**

1. Cancel any `team take` that is still waiting.
2. If you still hold a task → save your progress and why you stopped in the draft file. Then run the `team back` command that `team folder` printed.
3. Run this, with the name the guard gave you. Then stop:

   `python -I -S "<agent-guard folder>/guard.py" team leave --as <name> --repo "<repo>"`

- A step fails → tell the user, and name any task you still hold.
- After you leave → run `team take` again only if the user asks.
