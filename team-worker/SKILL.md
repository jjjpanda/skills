---
name: team-worker
description: Take tasks from a goal that another agent leads, through agent-guard. Use only when the user asks you to join a team, work for one or take its tasks, or runs /team-worker.
---

1. **Find the guard.** Run `git config --global --get hook.agent-guard-msg.command`. `guard.py` is in the `agent-guard` folder it names. If it prints nothing, tell the user this needs [agent-guard](https://github.com/jjjpanda/agent-guard), and stop.
2. **Take a task.** `<app>` is `claude`, `codex`, `antigravity` or `opencode`, whichever you run in:

   `python -I -S "<agent-guard folder>/guard.py" team take --as <app> --repo "<repo>"`

Then do what it prints. Each command prints the next one. Stop when it says the goal has ended, or when the user says so.
