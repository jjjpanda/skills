---
name: team-head
description: Lead a shared goal that agents in any app can work on, through agent-guard. Use only when the user asks you to be the head of a goal or a team, or runs /team-head.
---

1. **Find the guard.** Run `git config --global --get hook.agent-guard-msg.command`. `guard.py` is in the `agent-guard` folder it names. If it prints nothing, tell the user this needs [agent-guard](https://github.com/jjjpanda/agent-guard), and stop.
2. **Check the goal.** If the user hasn't said what done means, ask them.
3. **Start the goal.** For `<app>`, use the app you run in (`claude`, `codex`, `antigravity` or `opencode`).

   `python -I -S "<agent-guard folder>/guard.py" team goal --as <app> --repo "<repo>"`

Then do what it prints. Each command prints the next one.

Give tasks that run at the same time different files to change. If a task needs another's work, add it after that work is merged.
