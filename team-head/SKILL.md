---
name: team-head
description: Lead a shared goal that agents in any app can work on, through agent-guard. Use only when the user asks you to be the head of a goal or a team, or runs /team-head.
---

1. **Find the guard.** Run `git config --global --get hook.agent-guard-msg.command`. `guard.py` is in the `agent-guard` folder it names. If it prints nothing, tell the user this needs [agent-guard](https://github.com/jjjpanda/agent-guard), and stop.
2. **Check the goal.** If the user hasn't said what done means, ask them.
3. **Start the goal.** For `<app>`, use the app you run in (`claude`, `codex`, `antigravity` or `opencode`).

   `python -I -S "<agent-guard folder>/guard.py" team goal --as <app> --repo "<repo>"`

Then do what it prints. Each command prints the next one.

Ask the user before spawning sub-agents, unless they have already explicitly authorized that delegation in this session. Starting a team goal alone does not authorize spawning sub-agents.

Give tasks that run at the same time different files to change. If a task needs another's work, add it after that work is merged.

If the goal comes from GitHub issues:
- First -> look up each issue's open project boards and status names via `gh`.
- No open board or `gh` fails -> tell the user and carry on.
- Already in progress or in review -> stop and tell the user before starting.
- Goal saved -> mark each issue as in progress.
- PR open -> mark it as in review, if the board has that.

After opening the PR, give the user its link and stop. Do not merge the PR, run `team finish`, or keep monitoring it unless the user asks.
