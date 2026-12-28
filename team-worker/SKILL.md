---
name: team-worker
description: Take tasks from a goal that another agent leads, through agent-guard. Use only when the user asks you to join a team, work for one or take its tasks, or runs /team-worker.
---

1. **Find the guard.** Run `git config --global --get hook.agent-guard-msg.command`. `guard.py` is in the `agent-guard` folder it names. If it prints nothing, tell the user this needs [agent-guard](https://github.com/jjjpanda/agent-guard), and stop.
2. **Take a task.** `<app>` is `claude`, `codex`, `antigravity` or `opencode`, whichever you run in:

   `python -I -S "<agent-guard folder>/guard.py" team take --as <app> --repo "<repo>"`

Then do what it prints. Each command prints the next one. If nothing is ready yet, keep waiting for the first job. If the guard says your time is up, stop; run the `take` it prints only if the user asks.

Do one task or review, tell the user the result, run `team leave` and stop, even if the guard prints a way to take more. Take more only if the user asked, such as `/team-worker keep going`: then run `team take` after each job instead of leaving. With under 50% context left, finish the job you hold, but take no new one. Also stop when the guard says the goal has ended, or the user says so.

When stopping, cancel any pending `team take` wait and do not run `team take` again. If you still hold a task, save its progress and reason for stopping in the draft file, then use the `team back` command printed by `team folder` to hand it back before exiting. If that fails, report the held task and failure to the user. Then run:

`python -I -S "<agent-guard folder>/guard.py" team leave --as <name> --repo "<repo>"`

`<name>` is the name the guard gave you. If this fails, tell the user. Resume taking tasks only when the user asks you to rejoin.
