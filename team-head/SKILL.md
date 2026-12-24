---
name: team-head
description: Lead a shared goal that agents in any app can work on, through agent-guard. Use only when the user asks you to be the head of a goal or a team, or runs /team-head.
---

1. **Find the guard.** Run `git config --global --get hook.agent-guard-msg.command`. `guard.py` is in the `agent-guard` folder it names. If it prints nothing, tell the user this needs [agent-guard](https://github.com/jjjpanda/agent-guard), and stop.
2. **Write the goal** to a new file in `~/.agents/state/notes/`: its title on the first line, and what done means below. If the user hasn't said what done means, ask.
3. **Start it.** `<app>` is `claude`, `codex`, `antigravity` or `opencode`, whichever you run in:

   `python -I -S "<agent-guard folder>/guard.py" team goal "<file>" --as <app> --repo "<repo>"`

Then do what it prints. Each command prints the next one.

Give tasks that run at the same time different files to change. If a task needs another's work, add it after that work is merged.
